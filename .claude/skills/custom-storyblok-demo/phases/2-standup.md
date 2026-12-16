# Phase 2 — Standup: space, repo, deploy, kickoff (read before touching code)

Part of `custom-storyblok-demo`. The default build plan that used to sit in the kickoff checklist now lives in `../checklist.md`.

## First five minutes — before anything else

Two failures repeat across builds and both happen in the first minutes, so this
block runs before the kickoff checklist, in this order:

1. **Invoke this skill through the Skill tool**, visibly. Reading the SKILL.md
   and following it silently is what the operator called "you didn't use the
   skills" (2026-10-23).
2. **Inspect the space with the Storyblok MCP** (`getSpace`, `listStories`,
   `listManagementComponents`), not curl. See "MCP gaps" below for the few
   things that need the Management API.
3. **Point the editor at the frontend NOW, not at step 9.** Pick the Vercel
   project name at once (`<customer>-storyblok-demo`, URL
   `https://<customer>-storyblok-demo.vercel.app/`) and PUT the space `domain`
   + environments to that predicted URL immediately, before any code exists.
   A 404 there is harmless; the Shopify stub is not. Five builds hit
   `page.liquid is missing` (2026-09 to 2026-10-23) because the domain was set
   hours in, after the operator had already opened the Visual Editor on the
   stub and the editor had remembered that location.
4. **Tell the operator, in the kickoff message:** "If you already opened the
   Visual Editor, pick 'Vercel' in its location dropdown (next to the
   desktop/mobile icons) and hard-refresh." And ask them to log in **inside
   the browser pane** (it has its own session, separate from their browser),
   so the editor can actually be checked (guardrail 12).
   **Also say, in the same message, whether the space is in demo/example mode.**
   A space created from the demo-environment flow opens the editor with a
   "You are in a demo space" banner (`isDemoSpace=true`), and while that mode
   is on the preview iframe is forced onto the shared starter frontend
   (`token` + `path` in its URL), whatever `domain` and `environments` say. No
   location dropdown appears, and custom blocks 500 there. The operator turns
   it off in the space settings (local memory has the exact menu); ask at
   kickoff, because it surfaces only at Visual Editor verification otherwise
   (2026-11-30: domain and environments re-read correct, editor still on the
   shared frontend). **Turning example mode off resets the space settings to
   their seeded values** (domain back to the `*.me.storyblok.com` stub,
   environments emptied, seeded languages and `use_translated_stories` back).
   So when the operator says it is off: re-PUT domain, environments and
   languages, wait ~60s, re-read, republish one story for the CDN cache, and
   only then open the editor.
5. **Resemblance gate: look at their site before choosing a single block.**
   Open the prospect's home, one product/detail page and one editorial page
   at 1440 and 375 in Claude in Chrome (headless screenshot scripts hit
   Cloudflare CAPTCHAs on retail sites). Write the structural delta table
   (chrome, section order, card anatomy, page background, typography role)
   and decide, per page type, whether the starter's blocks can draw it. For
   a retail or commerce prospect the answer is almost always no: plan
   customer-specific blocks (header, hero carousel, product rails, product
   cards, PDP) from the start. Brand colours and font on starter showcase
   blocks are NOT "mirroring their site", whatever the kickoff message
   promised. **Hand-over is blocked** until each page type has a
   prospect-vs-demo pair at the same width, compared by an independent
   reviewer, and the pair is shown to the operator. (2026-12-02: a retail
   demo shipped as tokens-on-starter-blocks after the kickoff said "mirror
   their chrome"; the operator saw it 3.5 hours before the call. Second
   occurrence after 2026-10-26, so it is a gate now, not a guideline.)

## Kickoff checklist — one message, then build

A full same-day build (2026-10-06) was fast but still lost its time in the
same places: decisions Darwin made alone that were the operator's, a router
built for one locale axis, a field contract applied after the fact, and a
hero rebuilt instead of reused. Do these up front:



1. **Ask the operator-owned decisions in ONE early message, and keep building
   whatever doesn't depend on them while waiting.** Never "lock" these alone,
   even under time pressure. Give the evidence and a recommendation, then let
   the operator choose:
   - **Locale model:** field-level translation, market folders (Dimensions),
     or both. **Whatever the answer, build the router for both axes from
     day one** (`/de/...` = folder, `/de/fr/...` = translation of an `fr/` page,
     `_storyblok_lang`). It is cheap, and switching later rewrites the tree and
     the router.
   - **Page types:** the guided-contribution template folder is in every
     build (`../checklist.md`); ask which page type it should be (campaign,
     landing, store page…) and whether any other folder is locked. Home and
     the free-layout pages stay on the flexible page type.
   - **Design direction and site chrome:** mirror the prospect's live chrome
     (announcement bar, nav, footer). Add no chrome they don't have (e.g. a
     language switcher) unless asked.
   - **Browser pane logged into the CMS,** so the Visual Editor can actually
     be checked (guardrail 12).
2. **Use the Storyblok MCP for every CMS operation it covers** (inspecting the
   space, folders, stories, workflows, workflow stage changes, assets). Fall
   back to Management API scripts only for what the MCP lacks: space settings
   (`domain`, environments, languages), space roles, and the idempotent
   schema / preset / datasource scripts. Say which path you used and why. The
   operator corrected a build that inspected the space with curl while the MCP
   was connected (2026-10-23).
   **Announce reuse before porting it.** When you take plumbing from a previous
   demo, say in the kickoff message which demo and which parts (router,
   wrapper, hero, scripts), and that its brand, copy and content scripts get
   stripped. Porting silently reads as "why are you using another customer's
   stuff?" (2026-10-23).
3. **Start from proven components, not a blank file.** Check the local
   reuse registry (`resources/component-reuse/registry.md`) for the hero,
   image/video media, rich-text body, locale router, landing-page template,
   announcement bar and build scripts. The operator names past demos as the
   reference ("like we did for X"); the registry says where X lives.
4. **Apply the component contract on the FIRST schema push,** not after
   feedback: rich-text body copy, image-or-video media, presets (never
   set as the block's default),
   help text on every option, theme colour roles (see "Standing build
   defaults").
   **On Path A this covers the starter blocks the demo leans on, not only
   the blocks you build.** List the starter blocks the seeded pages use
   (hero, banner, image + text…) and check each against the contract in the
   same push: one image-or-video `media` field (additive, old fields kept as
   a labelled fallback, existing content copied in), rich text, help text.
   (2026-12-02: the new blocks met the contract, but the starter banner kept
   separate image and video fields and the hero took images only, until the
   operator asked on demo day.)
5. **Verification mechanics:**
   - Navigate with a cache-buster (`?v=n`) after each deploy. A stale bundle
     looks exactly like a failed fix.
   - Run the URL matrix for routing, including the editor's translation path
     `<lang>/<full_slug>` (the language gate in `../phases/4-close-out.md`, scripted).
   - Run the block × theme contrast matrix and the responsive gate (Close-out).
   - **Layout modifier classes use `block--layout` (double dash), never
     `block-layout`.** A single-dash modifier can equal an inner element's
     class (layout `text` → `ex-hero-text`, which was also the hero's text
     column), and every layout rule then leaks into every instance: all heroes
     got centred buttons. It bit twice in one build (before/after table, hero)
     before being fixed at the root. At close-out, scan every rendered page of
     the component library for a class that is on a section AND on an element
     inside a section; the result must be empty.
   - **Scripted `schema push` must pass `--no-migrations`.** Removing or
     renaming a field is a "breaking change", and the CLI then asks
     interactively whether to scaffold migrations. Without a TTY it exits
     having pushed nothing while printing a normal-looking summary. Follow
     every scripted push with a `--dry-run` and check nothing is left to
     update.
   - **Carry the operator's UI fields over before a type switch or a code
     push.** The operator adds things in the Block library during a build
     (app field plugins such as AI SEO or Analytics tabs, an extra field).
     Before moving stories to a new code-defined content type, or pushing a
     schema that replaces a type, read the live schema of every type in play
     (`getComponent`) and diff it against the repo. Anything the repo doesn't
     have goes into the code schema first (custom fields: `type: 'custom'`,
     `field_type`), with a comment saying the operator added it. Then check
     it in the editor. (2026-12-09: the operator's AI SEO and Analytics tabs
     lived on the starter page type; the demo pages moved to a new page type
     without them, and the operator asked why they had been erased.)
     **Make the push refuse, don't rely on remembering (second occurrence,
     2026-12-10).** A code push replaces each component's whole field list, so
     every field, tab or rich-text toolbar the operator added in the UI since
     the last push disappears on the next one. The manual diff above was
     skipped once and the operator had to say "stop removing my AI SEO and my
     Analytics tab". So the repo's `schema:push` script runs a guard first:
     read the remote components, compare each against the `after` schema of
     the last changeset in `.storyblok/schema/changesets/` (ignore `id`, `pos`
     and `component_group_whitelist`), and exit non-zero naming every field
     added, removed or changed in the UI, with an explicit override env var.
     Wire it in at standup (`"schema:push": "node scripts/schema-guard.mjs &&
     storyblok schema push …"`). App field plugins carried into code
     (`type: 'custom'`, `field_type`) must also be registered with
     `defineFieldPlugin` in `defineSchema({ fieldPlugins })`, or validation
     fails with `unresolved_field_plugin`. Keep the UI-generated keys (e.g.
     `tab-<uuid>`) so the push updates them in place.
   - Re-read the space settings at the end.
   - Run `vercel deploy` with a 5-minute timeout or in the background (the
     2-minute default cuts it off).
6. **Brief research agents with facts, not guesses.** Read the space name
   and the prospect's site before describing the prospect in a subagent
   prompt.
7. **Parallel builder agents: give each a disjoint file list** (blocks +
   their schema modules), one reference block to copy, and the contract.
   Two traps from a build that ran three agents at once (2026-10-23):
   - **Renaming a ported prefix:** never blanket-`sed` a short prefix that
     collides with Tailwind utilities (`pl-` is also padding-left). Match
     the identifier forms explicitly (`Pl[A-Z]`, `pl-<component>`,
     `--pl-`), then lint.
   - **The starter's pre-commit hook lints the whole working tree,**
     including agents' unfinished files. Commit when agents finish. If you
     must commit mid-flight, lint only your staged files, commit with
     `--no-verify`, say so, and let the final commit go through the hook.
   - **Assert every scripted edit matched.** The starter's `eslint --fix`
     reformats CSS and Vue files, one-line rules included, so a later
     `str.replace` against the text you originally wrote silently does
     nothing. Files a script GENERATES into the repo (catalogue JSON, manifests)
     must be written in the lint format (indent 2, trailing newline), or
     every re-run breaks the commit hook (hit twice in one build). Check the match count (`assert s.count(old) == 1`, or `re.subn`
     and check `n`), or use the Edit tool, which fails loudly. In regex
     replacement strings, never escape `.`: `"\\.bt-wrap {"` writes a
     literal backslash into the selector. (2026-10-24: three edits no-op'd
     and one wiped the mobile gutter before a deployed check caught it.)

## Two template paths — decide this FIRST

- **Path A — the operator has a starter/template repo they duplicate for
  demos.** Ask which one (the operator's usual default may be recorded in
  local `memory.md` — check there first; if found, confirm rather than
  re-ask). Use it as the base in step 3. Any template-specific fixes or a
  required pre-seeded CMS space are properties of *that* template — pull those
  from local memory, don't hardcode them here.
- **Path B — no such template, or the operator can't access one.** Ask which
  **framework/language** they want (Next.js, Nuxt, Astro, SvelteKit, etc.),
  then scaffold with the **Storyblok CLI** (see step 3, Path B). This produces
  a different boilerplate each time, so any Path-A fix list does NOT apply —
  verify what actually reproduces rather than editing files that may not exist.

Confirm which path applies before step 3. If the operator's memory records a
default template, that settles it (Path A); otherwise ask.

## Prerequisites

- GitHub CLI (`gh`) authenticated as the operator's own account.
- Vercel CLI authenticated (`npx vercel whoami`) — the deploy is done via CLI,
  not the dashboard.
- **Path A:** access to whatever starter template repo the operator names.
  **Path B:** the Storyblok CLI — npm package `storyblok` (`npm i -g storyblok`,
  or `npx storyblok`); `storyblok create` scaffolds a framework project and can
  seed a matching space.
- Storyblok Management API token in `storyblok.env` (`STORYBLOK_MANAGEMENT_TOKEN`),
  and/or the official Storyblok MCP connector (now permanently configured —
  HTTP server at `https://mcp.labs.storyblok.com/mcp`, registered via
  `claude mcp add --transport http --scope user`; it needs a **Personal Access
  Token**, not the space Management token, in the Bearer header, and its tools
  only load after a session restart following the add). The MCP has `getSpace`
  (read) but **no space-settings write op** — environments/preview URLs must be
  set via Management API curl regardless (see step 9).

## Steps

The human-gated step (1) goes first, so anything the operator must do resolves
while Darwin works — by the time the token is needed (step 6), it's ready.

1. **FIRST, get the human-gated answers up front** — in one batched turn,
   before touching code.
   - **Path A: ask which starter template repo** to duplicate (check
     `memory.md` for a recorded default first and just confirm it). If that
     template needs a pre-seeded CMS space that Darwin can't create itself
     (see the space guardrail), **ask the operator to create it** and to do
     any one-time space setup their process requires; don't block on their
     confirmation until step 6.
   - **Path B: ask which framework/language** instead — the Storyblok CLI's
     `storyblok create` scaffolds and seeds the space itself in step 3, so no
     separate manual space-creation ask is needed.
   - (The intake above already asked these; do not ask twice.)
   - **Both paths: ask which Shopify store** — reuse the shared SE-demo
     sandbox used elsewhere, or a customer-specific one? (The shared sandbox
     is a generic multi-tenant store with no vertical-specific catalog — fine
     as a placeholder, but confirm it suits the demo.) Batch every applicable
     ask into one turn, don't drip them out.

2. **Resolve the customer's local working directory.** Check `~/dev/accounts/`
   for a folder that's already a variant of the customer's name — different
   casing, spacing, or an abbreviation (that directory already has
   inconsistent naming: accented vs unaccented spellings, a bare `Group`,
   and per-site suffixes as separate folders for one account). If something
   matches, use it. Only
   create `~/dev/accounts/<Customer>/` if genuinely nothing matches — **ask
   the operator to confirm** on any ambiguity. Never silently create a second
   folder for the same customer under a different spelling. The
   same discipline covers the whole build: **one demo = one repo + one space
   + one deploy.** Don't start a second, parallel build of the same demo on a
   different space/repo/Vercel URL — one demo ran as two overlapping
   builds on two deploys, never reconciled, and the duplication was a top
   token sink. If a second one already exists, stop and reconcile to one
   before continuing.

3. **Get the code into an owned private repo** — path-dependent:

   **Path A (duplicate the operator's starter template).** Clone it straight
   into the working dir, drop the template remote, create+push the private
   repo in one `gh` call — one clone, no scratchpad, no re-clone:
   ```
   git clone <template-repo-the-operator-named> \
     ~/dev/accounts/<Customer>/<customer>-storyblok-demo
   cd <that dir>
   git remote remove origin
   gh repo create <customer>-storyblok-demo --private --source=. \
     --remote=origin --push
   ```
   `--push` creates AND pushes in one step, and the working dir is already the
   clone — the first run's scratchpad + re-clone was pure waste.

   **Path B (Storyblok CLI scaffold).** Scaffold with the CLI in the framework
   the operator chose (step 1), then own it the same way:
   ```
   npx storyblok create ~/dev/accounts/<Customer>/<customer>-storyblok-demo \
     --template <framework>          # verify current flags: storyblok create --help
   cd <that dir>
   git init && git add -A && git commit -m "Initial scaffold"   # if create didn't
   gh repo create <customer>-storyblok-demo --private --source=. \
     --remote=origin --push
   ```
   `storyblok create` also scaffolds/links a Storyblok space for that
   boilerplate — so on Path B the space is handled here. CLI flags change
   across versions (the `--token`/`--skip-space` flags are recent) — check
   `storyblok create --help` rather than trusting the syntax above verbatim.

   **Both paths:** never use GitHub's native Fork — it defaults to public and
   carries visible "forked from …" lineage, wrong for a client demo repo
   (operator decision, 2026-07-24: "a private repo, so I can work on it
   without touching the team's template"). Repo name: lowercase-kebab,
   `<customer>-storyblok-demo`.

4. **Apply known template fixes, then audit the component library.** If the
   operator's starter template has recurring boot-breaking bugs, the fix list
   lives in local `memory.md` (Darwin loads it each session) — apply those
   fixes fresh on every new customer repo, and **re-verify each still
   reproduces** before editing (the upstream template may have been patched).
   On Path B skip the known list — a fresh boilerplate won't have those files.

   **Then run these three audits on either path, before authoring any content.**
   Both problems are invisible until an editor hits them live, which is the
   worst time to find out:

   a. **Unguarded field access → editor 500s.** Grep the component library for
      fields read without optional chaining:
      ```
      grep -rnE "blok\.[a-zA-Z_]+\.(length|filename|alt|items)" \
        --include="*.vue" <components-dirs> | grep -v "?\."
      ```
      A block added in the Visual Editor arrives with **only `component` and
      `_uid`** — every array and asset field is undefined — so
      `blok.cards.length` throws and takes down the whole preview with a 500.
      The effect is that a marketer cannot add those blocks at all, which
      breaks the "non-technical staff can edit this" pitch the demo exists to
      make. Fix with optional chaining across the library (a mechanical
      regex pass), then `npm run build` to confirm nothing broke. Watch for
      half-guards the regex leaves behind, e.g. `blok.form?.items[0].id`
      still throws — it needs `?.items?.[0]?.id`.

   b. **Hardcoded root paths → multi-site breakage.** If the space uses a
      folder per brand, grep for route/story lookups that assume a
      single-site space at the root (product routes, template lookups,
      internal links). Anything comparing `slug[0]` to a fixed folder name,
      or fetching `<folder>/<story>` from the root, resolves to the wrong
      place — or nothing — once content lives under `<brand>/...`. Resolve
      the folder from the current route instead, in one shared composable
      that every call site uses. That includes the brand's own site-config: resolve it
      from the **story path**, not the URL folder. At a brand root
      (`/brand` → story `brand/home`) the URL has no folder at all, so a
      URL-based walk falls back to the default brand and the second brand
      renders in the first brand's header and theme (2026-10-28).

      **Same trap on the locale axis, and it is the expensive one.** A
      folder-per-locale (Dimensions) site whose frontend hardcodes the
      locale list (`LOCALE_FOLDERS = ['en-us','en-gb']`) 404s the moment an
      editor adds a locale folder from the CMS — the demo's own "add a
      market yourself" pitch breaks at the worst moment. Derive the locale
      list dynamically (space `language_codes` via `cdn/spaces/me`, or the
      top-level folders) so a CMS-only locale add needs zero frontend code.
      And **lock the locale model before building the frontend**:
      folder-per-locale (Dimensions) vs field-level i18n couples directly to
      the routing, so switching after the frontend exists rewrites both the
      tree and the router — the single biggest time sink on one custom build,
      which decided the model twice.

   c. **Asset & interactive rendering — components must honour the editor's
      own controls.** Whenever a component renders a Storyblok `asset`/
      `multiasset` or a dynamic element, check three things — each was a real,
      separately-shipped bug in one build:
      - **Focus point must drive the image.** With `object-cover`, never
        hardcode `object-position`. Convert the asset's `image.focus`
        ("x1xy1:x2xy2", original pixels) into a CSS `object-position` computed
        from the image's natural size, recomputed on `@load` and on a `watch`
        of the focus. Otherwise the editor's focus-point control silently does
        nothing — a "why doesn't this work" the operator hits every time.
      - **Images need a height or they collapse.** An `<img class="h-full">`
        in a wrapper with no defined height renders ~80px tall. Give the
        wrapper an explicit/responsive height (e.g. `h-72 md:h-[500px]`) or an
        aspect ratio; don't rely on `h-full` alone.
      - **Dynamic `:is` needs a resolved component, not a string.**
        `<component :is="'NuxtLink'">` renders a dead `<nuxtlink>` tag with no
        `href`. Import it: `import { NuxtLink } from '#components'` and pass
        that object (or use real `<NuxtLink>` / `<div>` branches).
        `resolveComponent('NuxtLink')` is NOT enough in a Nuxt build with
        lazily auto-imported components: it returned the string and five
        blocks shipped dead `<nuxtlink>` tags (2026-12-02). After any `:is`
        switch, check the deployed DOM: `document.querySelectorAll('nuxtlink')`
        must be empty.
      - **YouTube behind content needs cropping.** Even with `controls=0`, an
        autoplaying embed shows its title bar, play/skip buttons and logo for
        the first seconds. Size the iframe to cover its box (container
        query units: `max(100cqw, 177.78cqh)` × `max(100cqh, 56.25cqw)`),
        then oversize it ~1.3× inside an `overflow: hidden` box, add
        `pointer-events: none`, and judge it on a screenshot taken ~9s after
        load, not 2s. Accept a link or a bare ID (parse `watch?v=`,
        `youtu.be/`, `/embed/`, `/shorts/`).
      After any such change, verify on the DEPLOYED page that the rendered
      `object-position` / height / `href` actually reflect the intent — a
      successful build is not proof (guardrail 12).

   d. **Components you BUILD yourself — test every option/variant they expose,
      on the real surface.** A component with a variant field (`media_type`
      image/video/youtube, `layout`, `card_style`, columns…) is only as done
      as the combination you actually tried; wiring and verifying one path is
      not the component. Enumerate the field's values and click each on the
      DEPLOYED page — especially the headline use. Real miss (an FR retail demo,
      2026-08-26): a `page-hero` media picker was tested only as YouTube on an
      *inline* featured block, so the **full-bg + video/youtube** path was
      never wired and the hero's own primary use silently rendered nothing
      until the operator hit it. Build a quick matrix (layout × media_type,
      light/dark bg, empty vs filled) and run it before declaring done. And
      **before inventing a pattern the operator judges on feel** (a media/
      header picker, a hero), check prior demo repos first — the operator
      pointed at an earlier demo's media header as the reference; a proven
      pattern they already liked beats a fresh invention
      (`~/dev/accounts/*/` and prior demo repos).

   e. **Components someone else built (another agent, a parallel session,
      a Cursor build) — audit field by field before the dry-run.** Inherited
      work looks finished in the CMS and can be dead on the page. One demo
      morning (2026-10-27) found a form whose `width` field the renderer never
      read, an invisible submit button, a `required` Choices field that made
      every text field unsaveable, and page templates that rendered blank when
      empty. Three checks:
      - **Every schema field is read by its renderer.** Grep each field name
        of the component's schema in its Vue file; a field nobody reads is a
        control that silently does nothing. (The schema-vs-content validator
        only checks the other direction.)
      - **Theme tokens never resolve to `undefined`.** If the layout copies
        CMS colours into CSS variables, each one falls back to the default
        when the CMS value is empty (`?.color || defaults[key]`), or every
        section on that colour turns transparent. Check with
        `getComputedStyle(document.documentElement).getPropertyValue('--x')`.
        Fix it once in the layout, never per component.
      - **Change each field and watch the page change**, per block, on the
        real surface (audit d, applied to code you didn't write).

   Commit and push the fixes.

5. **`npm install`, then check `git diff` before committing.** Benign lockfile
   metadata churn (stale `peer`/`extraneous` flags, the package-name field) is
   fine to commit — but watch for silent dependency *version* bumps (an
   install once bumped `swiper` to a new major). Revert
   `package.json`/`package-lock.json` if the diff includes version changes that
   weren't the intent; commit if it's only metadata.

6. **Once the space exists, retrieve its Preview token yourself** — don't make
   the operator hunt for it. Via Management API:
   `GET /v1/spaces` to find the space by name → `GET /v1/spaces/<id>/api_keys/`
   → the token whose `access` is `"private"` is the draft-capable Preview
   token (verify if unsure: it can fetch `?version=draft`; the `public` one
   returns Unauthorized on draft). Then write `.env` in the project root:
   - `STORYBLOK_TOKEN` = that private/Preview token.
   - `SHOPIFY_DOMAIN` / `SHOPIFY_TOKEN` = per the step-1 answer.
   - Leave any optional integration vars (analytics/personalization SDKs, PIM
     connectors, etc.) commented out unless that station is part of the demo.
   Confirm `.env` is gitignored (`git check-ignore -v .env`).

7. **Deploy to Vercel via CLI — not the dashboard.** The CLI path is fully
   automatable and is the default now (operator, 2026-07-24: "could have
   deployed yourself and add the variable yourself"). Netlify remains an
   untried fallback — only offer it if the operator asks. Sequence:
   ```
   npx vercel link --yes --project <customer>-storyblok-demo --scope <team>
   # add all vars to all three environments, non-interactively:
   for ENV in production preview development; do
     npx vercel env add STORYBLOK_TOKEN  "$ENV" --value "<token>"  --yes
     npx vercel env add SHOPIFY_DOMAIN   "$ENV" --value "<domain>" --yes
     npx vercel env add SHOPIFY_TOKEN    "$ENV" --value "<token>"  --yes
   done
   npx vercel --prod --yes    # builds WITH the env vars already set
   ```
   Doing env-vars-before-first-`--prod` avoids the dashboard flow's
   "redeploy needed after adding vars" gotcha entirely. If a project already
   exists, `vercel link` finds it; if `link` prints a `next[]` hint asking for
   `--scope`, re-run with the scope it names. The final `--prod` output gives
   both the deployment URL and the aliased
   `https://<customer>-storyblok-demo.vercel.app`.

8. **Verify the DEPLOYED URL renders real content — cheaply. Skip localhost
   entirely** (operator, 2026-07-24: "don't run it... you don't have to check
   that it works"). The deployed check is the real gate and it also confirms
   the space isn't empty. Do it with ONE lightweight check: `get_page_text`,
   or a single `innerText.includes('...')` via the JS tool. **Never use
   `read_network_requests`** on a Nuxt/Vite frontend like this — it inlines
   fonts as base64 `data:` URIs and the dump is enormous (the big token sink
   on the first run). Avoid screenshots unless a text check is ambiguous; a
   first "blank" check is usually a paint-timing race — re-check text.

9. **Re-assert the space `domain` AND both preview environments** (first set
   in "First five minutes", step 3) via Management
   API (the MCP has no space-settings write op). Solutions Demo spaces ship
   with `domain` = `https://<hash>.me.storyblok.com/` — that host is a
   Shopify theme stub and the Visual Editor iframe shows
   **`page.liquid is missing`**. Setting `environments` alone is NOT enough:
   VE still defaults to `domain` (hit on two demo builds,
   2026-09-08 and 2026-09-15). Always PUT both in one call, Vercel first:
   `PUT /v1/spaces/<id>` with
   `{"space":{"domain":"https://<customer>-storyblok-demo.vercel.app/",
     "environments":[
     {"name":"Vercel","location":"https://<customer>-storyblok-demo.vercel.app/"},
     {"name":"dev","location":"https://localhost:3000/"}]}}`.
   Plain URLs, nothing appended — a `?token=...&path=...` query-param token
   *overrides* the env-var fallback, so pasting the wrong one there (e.g. a
   Shopify token by mistake) silently breaks auth (happened 2026-07-24).
   localhost is wired as "dev" for convenience but is NOT launched or
   verified by this skill. After the PUT: hard-refresh VE and confirm the
   location dropdown shows Vercel, not `me.storyblok.com`.

   **The PUT response is not proof — the setting can silently revert.**
   On a freshly provisioned Solutions Demo space the whole settings object
   (`domain`, `environments`, `languages`) came back to its original values
   about an hour after a PUT that returned 200 with the new values: the
   provisioning job finishing late, or a Settings page opened earlier and
   saved afterwards with a stale form. The operator then opened the VE on
   `page.liquid is missing` — the third build to hit it (2026-10-06).
   **Second cause, same symptom: the editor remembers its preview location
   per space in the browser.** If the operator opened the Visual Editor
   before the PUT, the editor keeps showing the old `me.storyblok.com`
   location even though `domain` and `environments` are correct server-side
   (confirmed 2026-10-23: settings untouched in the audit log, fixed by
   picking "Vercel" in the editor's location dropdown). Before re-PUTting,
   read the space via the MCP (`getSpace` + `listActivities` type Space): if
   the settings are right and unchanged, tell the operator to pick the Vercel
   location in the dropdown and hard-refresh. Say this proactively in the
   hand-over, because the space is usually opened before the domain is set.
   So: (1) wait ~60s after the PUT and **GET the space again** — `domain`,
   `environments`, `options.languages`; (2) **re-GET it once more right
   before handing over** (it is a close-out gate, `4-close-out.md`); (3) if it
   reverted, re-PUT and re-read; and tell the operator not to save the
   space Settings page from a tab opened before the change.
