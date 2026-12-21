# Phase 4 — Close-out gates (read before the hand-over message)

- **Before the prospect gets access** (the operator may share the space at any
  point, so build it clean, not clean it at the end): the gate's market and
  cleanliness checks pass; the page body offers only the demo's own blocks;
  site config holds no starter links or buttons; unused starter fields are
  removed from page types; the editor language is set back to the master;
  no rehearsal drafts outside `migration/`; workflow stages set by someone
  else are left alone and named in the hand-over (2026-12-16: two passes of
  clean-up after access was given, each finding starter leftovers).

Part of `custom-storyblok-demo`. Set `demo_state.py phase closeout`, run `demo_state.py gate` (it scripts the checks marked (gate) below), then the `demo-verifier` agent. Set `phase handover` only when both are clean: from then on the Stop hook blocks while the gate FAILs.

**Close-out**
- **Standard pieces gate (blocking, before the hand-over message).** Check
  each item of the default build plan on the real surface and list the
  result in the hand-over: every created block has presets and its own
  picture (script check: no component without `image`, no preset without
  `image`, no picture hash used twice, every `preset_id` null); the
  experiment runs and its Results tab shows the panels; the Ideation Room
  doc shows its body and comments after a reload; for a commerce prospect, a
  pin and a tile visibly move in the listing preview; in the template folder
  "Create new → Story" offers only the template and a blank story shows the
  numbered steps (create a throwaway, check, delete it); the asset library
  has no file at the root or loose in a parent folder (script count per
  folder path) and the tree shows in the Assets page; every page content
  type has the AI SEO and Analytics tabs and both render on the home in the
  editor; every section block has a `layout` option with at least two values,
  and switching it on a throwaway visibly changes the block's shape on the
  deployed page. Anything missing is
  built before hand-over, not listed as "not done". (2026-12-15: a commerce
  build reached the demo-script step with no grid, no Ideation Room doc and
  7 blocks without presets; the operator found it by asking.)
- **Hand-over block (always in the final message):** live URLs; "In the
  Visual Editor, the location dropdown must show 'Vercel' (pick it and
  hard-refresh if you see `page.liquid is missing`)"; what was verified on
  which surface; what was NOT verified (say "Visual Editor not checked by me"
  if the pane was never logged in); live beats left for the operator.
- **Independent visual reviewer before hand-over = the `demo-verifier` agent** (blocking, see
  "Resemblance gate" in phases/2-standup.md, First five minutes).** A subagent that did not
  build anything compares each page type (home, detail, editorial) to the
  live site at 1440 and 375 and scores it; fix its high/medium items in one batch and re-measure. On the
  2026-10-23 build it caught the mobile and header gaps (6/10 → fixed).
- **Responsive gate (blocking, every build and every new block).** On the
  deployed site, in a viewport that really emulates the width (browser pane
  `resize_window` preset mobile/tablet, or same-origin iframes at fixed
  widths; a hidden pane reports `innerWidth: 0`, guardrail 12): every page
  type, the component library page, and every overlay opened (menu,
  assistant), at 375, 768 and 1024. Pass = `scrollWidth` equals the width,
  nav reachable, no fixed elements overlapping, and a scrolled screenshot
  per page that a reviewer would call designed, not just "fits". Fix in one
  batch, redeploy, re-check. (2026-12-08: a two-brand demo passed every
  functional check and still had no mobile menu, an assistant boxed in a
  glass frame on phones, a sticky bar under the chat button at tablet width
  and broken rich-text spacing; the operator asked the day before the demo.
  A "375px width check" line had been in this skill since October: a check
  that only looks for overflow is not this gate.)
- **Component library page** per site (and one in the group/master folder):
  every block with its main variants under numbered dividers, `noindex`. The
  operator uses it to see the whole kit quickly; build it once, duplicate it
  with the MCP's `duplicateStory`.
- Re-read the space settings (`GET /v1/spaces/<id>`) as the last step before
  handing over: `domain` and the first environment must be the Vercel URL,
  and the languages must be the locked set. Never report "preview wired"
  from the PUT response alone (step 9).
- Run a schema-vs-content validator before calling content done (undeclared
  fields, `max_length`, required, bloks whitelists, publish state) — a script
  for this lives in the latest demo's build folder (path in local memory).
  Re-run it after every content write, not once at the end: it is what
  catches a block placed in a locked template's list that the template's
  own whitelist forbids (renders fine, cannot be added in the editor).
- **Language gate (blocking, scripted, re-run whenever the locale model or
  the space languages change).** Read `language_codes` from `cdn/spaces/me`.
  If it is non-empty, every market folder × every language must answer 200 on
  the editor's own preview path, with the H1 present:
  ```
  for f in <market folders>; do for l in <language_codes>; do
    curl -s -o /dev/null -w "%{http_code} /$l/$f/<page>\n" \
      "$SITE/$l/$f/<page>?_storyblok=1&_storyblok_lang=$l"; done; done
  ```
  Run it on the **published** site too (no `_storyblok` params): with
  `use_translated_stories` on, draft calls in another language answer 200 but
  published ones 301 to a 404, so the editor looks fine while every
  translated page on the live site 500s (2026-12-15: the space came back from
  example mode with it on; found only when a translation station was added).
  Prose was not enough: the "router for both axes" rule and the matching
  gotcha below were in this skill since 2026-10-06, and a later build still
  shipped a folder-only router after Dimensions was chosen mid-build. The
  editor's language switch 404'd on every page, live in front of the prospect
  (2026-12-03, reported 2026-12-08). The router that passes this gate is in the
  reuse registry (locale router).
- Run the URL matrix with **one page of every content type**, articles
  included, after the content exists. Page-level code that walks
  `story.content` must check `Array.isArray`: the same field name is a
  block list on one root type and rich text on another (`body`), and a
  spread over the rich-text doc took down every article page with a 500
  (2026-10-28).
- Finish every custom build by running **`component-reuse`**: log what this
  build created that recurs across demos, and update the plans. Plan only;
  never a PR or merge on the SE team repo.
