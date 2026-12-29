# Reference — Management API / MCP, efficiency notes

## Working with the Storyblok Management API / MCP

**MCP gaps (checked 2026-10-23): the only reasons to use the Management API.**
Everything else (stories, folders, publish, duplicate, workflows and stage
changes, assets, components read) goes through the MCP.

| Need | MCP | Use |
|---|---|---|
| Space settings write (`domain`, environments, languages, `use_translated_stories`) | read only (`getSpace`) | MAPI `PUT /spaces/<id>` |
| Space API keys (Preview token) | none | MAPI `GET /spaces/<id>/api_keys` |
| Space roles | none | MAPI `/space_roles` (script) |
| Experiments: create, activate, results | none | MAPI `/experiments` (script); results accept `bar`, `line`, `text` only |
| Bulk component schemas + presets | per-call only | idempotent schema script (single source of truth) |

Say in one line which row applies when you use the Management API.

Mechanics learned the hard way — none of these are obvious from the tool
descriptions.

- **`page.liquid is missing` = wrong space `domain`, not a Liquid bug.**
  SE demo spaces default `domain` to `*.me.storyblok.com` (Shopify stub).
  Custom frontends must overwrite `domain` to the Vercel URL in the same
  PUT as `environments` (step 9). Environments alone leave VE on the stub.

- **Placeholder images must be uploaded as real CMS assets.** Frontends that
  run images through an image-service helper append a transform suffix
  (`/m/1200x0/filters:...`) to whatever URL they're given, which produces a
  broken image for any external host (`placehold.co` and friends). Generate
  simple placeholders locally and upload them: create the asset record, POST
  the file to the returned signed S3 URL, then finalize. Scripting that loop
  directly against the Management API is far faster than one MCP call per
  step per image.
- **Bulk writes get rate-limited (HTTP 429).** Anything looping over more than
  a handful of records (datasource entries, stories, assets) needs a small
  delay (~0.35s) plus retry-with-backoff on 429. Write the loop to be
  **idempotent and resumable** — check what already exists first — so a
  mid-run 429 can simply be re-run rather than creating duplicates.
- **`/components/` ignores paging.** It returns every component on every
  page, so a generic "fetch until a page has < 100 items" helper loops
  forever once a space passes 100 components (schema push and validator
  both hung silently, 2026-10-28). Stop paging when a page brings no new
  ids.
- **Some move operations report failure but succeed.** `moveStory` /
  `bulkMoveStories` have returned an error ("Body is unusable: Body has
  already been read") while the move actually completed server-side. Don't
  retry blindly and don't assume failure — **re-read the affected stories and
  check their `full_slug`/`parent_id`** before doing anything else.
- **Check staleness cheaply before an update-in-place.** `updateStory`
  replaces `content` in full, so the re-fetch rule matters — but a full
  re-fetch is expensive. Read just `story.updated_at` with field selection
  and compare it to the timestamp the last write returned. Match → the held
  copy is current. Differ → someone edited in the editor, so re-fetch the
  whole thing and merge. This caught a real conflict twice in one session
  (an operator edit, and products added via the picker).
- **Content through the MCP means full-story rewrites.** `updateStory` has
  no partial patch, so every later fix resends the whole page. Run the
  independent visual review and the validator on the FIRST content pass,
  then batch all fixes for a story into one write; don't trickle small
  edits (an SEO title, one block) into separate rewrites.
- **Content written by API bypasses editor-side validation.** Component
  whitelists and required fields aren't enforced, so a page can render
  perfectly while being un-addable or un-editable in the UI. After authoring,
  open the page in the Visual Editor at least once — rendering correctly is
  not evidence that it is editable. The inverse also happens: a field can
  exist in a story's content while the component schema never declared it, so
  it renders and the editor shows no field for it at all. `storyblok-content`
  carries the full list of schema semantics that produce this signature —
  read it before authoring, not after the operator finds an empty picker.
- **A datasource-backed `options` field is a reliable stand-in for a flaky
  picker app.** If a commerce picker plugin only loads part of the catalog
  (so recently-added products can't be found), sync the catalog into a
  datasource as name/value pairs and point a native multi-select at it. The
  editor gets real search over everything, in a chosen order. Say plainly
  that the datasource is a snapshot needing re-sync, and that a
  collection/category-driven field avoids the staleness entirely.

- **Folders and start pages.** Creating a folder with `default_root` can
  auto-create an empty `<folder>/<folder>` start-page story — list the folder
  after creating it and remove empties. Setting `is_startpage` on a `home`
  story renames its `full_slug` to `<folder>/` and breaks any route that fetches
  `<folder>/home`.
- **MAPI/MCP write validation is partial and type-strict.** Story writes
  reject empty required fields (so a "block added empty" test page can only
  hold blocks without required fields; presets cover the rest), `number`
  fields must be sent as strings (`"8"`, not `8`), and a story inside a
  workflow can't be published via API until it reaches a stage that allows
  publishing (move it with `createWorkflowStageChange` first). The MCP's
  `updateStory` also takes `ai_translate_language`, a backup path for a
  live AI-translation beat.
- **Schema before content, and stop on failure.** A schema script writes
  and re-fetches the schema first, and exits if any schema write failed,
  before it writes stories. One run wrote a story after its schema update
  returned 422 and left a half-written, unpublished draft behind
  (2026-10-27).
- **Asset filenames are lowercased** on upload — look assets up
  case-insensitively.
- **Space languages: send them top-level, then re-read.** `PUT /spaces/<id>`
  with `{"space":{"options":{"languages":[...],"use_translated_stories":false}}}`
  returns 200 and changes nothing. The working shapes are
  `{"space":{"languages":[{"code":"de","name":"German"}]}}` and
  `{"space":{"use_translated_stories":false}}`. Check `options.languages`
  in the response, not the status code (2026-10-27).
- **A market folder named like a language code is read as a language.** The
  starter's `getLanguage` treats the first URL segment as a language when it
  matches a space language code, so `es/home` becomes "home in Spanish" and
  404s. Before building market folders (`fr/`, `es/`, `de/`), remove those
  codes from the space languages, or name the folders differently.
- **Space-setting changes and the CDN cache.** After changing a space setting
  (languages, translated stories), cached 404s keep being served until the
  cache version bumps — republish any clean story to force it.
- **Bynder field (`storyblok-bynder`) written by API.** Two things the editor
  needs that the site does not: the field option `assetTypes` must be a JSON
  array string (`["IMAGE"]`, or empty for all) — `image` shows "Invalid
  Option" on every Bynder field; and each stored asset needs
  `files.thumbnail.url` (the webImage URL works) next to `webImage` and
  `transformBaseUrl`, or the field shows a blank file icon instead of the
  photo. The site renders fine either way, so check it in the editor
  (2026-12-17).

## Efficiency notes (what changed after the first run, and why)

- **Human-gated asks go first** so they overlap the code work instead of
  blocking at the end.
- **One clone, no scratchpad** (`gh repo create --source=. --push`) — the
  first run cloned twice.
- **Vercel via CLI**, env-vars-before-first-deploy — no dashboard, no
  Netlify-vs-Vercel question, no post-hoc redeploy.
- **No localhost run/verify** — the deployed URL is the single render gate.
- **Cheap verification only**: `get_page_text`/`innerText`, never
  `read_network_requests` (base64 fonts) and rarely a screenshot.
- **Don't churn MCP `search`** for the rows in the MCP-gaps table; go straight
  to the Management API for exactly those, and use the MCP for everything else.

- **Bulk publish meets workflow stages.** A story in a stage without
  publish rights returns 422 "not allowed to publish at this workflow stage".
  Save it as a draft, never move the stage in a script, and name it in the
  hand-over: someone may have set it on purpose (2026-12-16).

- **FlowMotion flows that touch Storyblok (2026-12-29).** Three traps:
  - Credentials pinned by id: `newCredential('Name', '<id>')`, then read the
    flow back. With a name alone the platform attaches any Storyblok
    credential it can see, including a colleague's. HTTP Request nodes get
    none: set theirs with `setNodeCredential`.
  - No node-level retry on a step that writes several items. Items run in
    parallel, the API allows about 6 requests per second, and the retry
    repeats the whole batch: "slug already taken", or duplicate comments. Use
    a loop of one with retry inside, or HTTP batching without retry. Test
    every variant more than once: this fails at random.
  - The Storyblok list node returns 25 results and has no paging option. Use
    an HTTP Request with `per_page=100` when more are possible.
  - Clear a flow's comment with `DELETE /discussions/<id>/comments/<id>`
    (no `/stories/` in the path). Ship a reset script with each flow demo.
