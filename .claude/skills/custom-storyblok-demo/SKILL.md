---
name: custom-storyblok-demo
description: >
  Trigger: "let's create a custom [demo] for [customer]" AND they need a
  customer-specific frontend (clone/scaffold a repo, change how blocks
  render, deploy). The word "custom" is NOT enough on its own — if they
  only want to rebrand, restructure folders, or author pages in an
  existing space on the unchanged starter frontend, that is
  `storyblok-content`, not this skill. Distinct from `demo-setup`
  (writes the planning script). End-to-end pipeline: Path A duplicates a
  starter template repo the operator already uses; Path B scaffolds via
  the Storyblok CLI. Then both: clone+own a private repo, apply known
  template fixes, deploy to Vercel, wire preview URLs. Template-specific
  specifics live in local memory, never in this file.
---

# custom-storyblok-demo

## Storyblok agent skills — load first

Before any Storyblok operation in this skill, invoke
`storyblok:storyblok-use-storyblok` (CLAUDE.md, "Storyblok agent skills
first"), then the skill it routes to:

| Work in this skill | Storyblok skill |
|---|---|
| Blocks, content types, fields, datasources | `storyblok-model-content` |
| Frontend components that render blocks | `storyblok-build-frontend` |
| Figma design → blocks + components | `storyblok-implement-figma` |
| Custom field input, editor panel, integration | `storyblok-build-plugin` |
| Bulk pull/push, schema-as-code, migrations, scaffolding | `storyblok-use-cli` |
| Any Storyblok MCP call (operation names, payload shapes) | `storyblok-use-mcp` |

This skill stays the workflow (gates, defaults, close-out). Where a Storyblok
skill contradicts a rule here, this file's rule wins and the conflict is
flagged to the operator.

## What it does

Turns "let's create a custom for [customer]" into a deployed, CMS-wired demo
**with its own frontend**, end to end and mostly hands-off. Distinct from
`demo-setup` (planning/script) and `storyblok-content` (CMS content only —
no repo, no Vue/React, no Vercel). First real run 2026-07-24; reworked
leaner the same day — see "Efficiency notes".

## Fork first — custom frontend vs content-only

"Custom demo" is ambiguous. **Ask this before Path A/B**, in the same
batched turn as the other human-gated questions:

- **Custom frontend (this skill):** they need a customer-specific site —
  duplicate or scaffold a repo, change how components render (new blocks,
  layouts the starter cannot draw), deploy that frontend. Words that
  belong here: custom site, custom frontend, clone the template, a hero
  / layout / component the starter does not have.
- **Content-only (`storyblok-content`):** same starter frontend, different
  CMS payload — rebrand, folders, site-config, Dimensions clones, pages
  built from existing blocks, fake experiment results. **Stop this skill
  and run `storyblok-content`.** Do not clone a repo.
- **Frontend already cloned, more code work:** stay in that demo repo.
  Do not re-run this standup pipeline. Do not try to invent a renderer
  by writing CMS content.
  **First, audit the existing blocks against the current component contract
  below.** Rules added after a demo was built do not apply themselves: a demo
  built in September still had plain-text, character-limited descriptions in
  November, and the operator hit the limit in front of a workshop (2026-11-04).
  Fix the gap across the whole block library in one pass (schema + renderer +
  in-place content migration, drafts saved as drafts), not in the one block
  the operator happened to open.

The shape: **the human-gated bits go up front** (a starter template choice
and, if that template needs a pre-seeded CMS space, its creation — Darwin
can't seed one that renders), then everything after runs without hand-holding:
clone+own the repo, apply any known fixes, deploy to Vercel via CLI, set env
vars via CLI, wire both preview URLs into the CMS.

> **Template-specific details are local-only.** Which starter repo the
> operator uses, its known bugs/fixes, and any CMS-seeding quirks are
> confidential to the operator's setup and live in `memory.md` (gitignored) —
> **never** name a specific private repo, its files, or its fix list in this
> tracked skill. This file stays a generic process; memory supplies the
> specifics at run time.

## Intake — Darwin runs it at trigger, the operator never has to remember

The operator should not have to list what a custom demo needs. When this
skill triggers, Darwin researches first, then asks ONE round of questions
with a recommendation on each, then builds straight through. (2026-12-16,
retrospective on a retail build where the operator asked for ten standard
pieces one by one, the last ones on demo day: "I don't wanna have to ask all
of that next time, you're supposed to remind me.")

**A. Research before asking (no questions yet, ~10 minutes)**
- **Discovery calls:** pull them from Gong yourself (connector names vary;
  discover them). List, with timestamps, what the prospect asked to see,
  who decides, the attendees and their roles, and the tools they named.
  Never wait for the operator to paste a transcript.
- **Their live site** at 1440 and 375 (home, one listing/detail, one
  editorial page): the resemblance delta (First five minutes, step 5) AND
  the **localisation check** in `recipes.md` (folder vs field level).
- **The space** via the MCP: example/demo mode, languages,
  `use_translated_stories`, installed apps, Strata status, existing stories.
- **Reuse:** which earlier demo already has each piece (registry).

**B. One intake message, then build.** Use `AskUserQuestion` (max 4
questions per card, so two cards at most) for the choices, and plain text
for the evidence. Every question carries Darwin's recommendation, first
and marked. Ask:
1. **Audience and stations:** who attends (developers / marketing / both),
   the demo date and slot, and the stations (default: the operator's standard
   three, mapped to what discovery asked for).
2. **Design approach** (one of):
   - **Mirror their site:** custom chrome, home, listing, detail, judged
     side by side against the live site (resemblance gate).
   - **Complete redesign:** do not clone their site. Claude Design
     generates a redesign from their brand (logo, colours, type, photos),
     the operator picks a direction, Claude Code codes it as the demo's
     blocks. The resemblance gate is replaced by "matches the chosen
     design" (recipe "Complete redesign").
   - Branded starter (rare: content-only demos belong to `storyblok-content`).
   Plus which page types.
3. **Locale model:** the localisation finding and the recommendation
   (field level / market folders / both), and which languages stay for an
   AI-translation beat.
4. **Optional modules** (multi-select, pre-tick what discovery supports;
   each has a recipe in `recipes.md`):
   - Commerce data: mock catalogue in Storefront format, or a real Shopify
     development store.
   - Merchandising grid (commerce only, ticked by default for commerce).
   - Strata: search page + "You might also like" + "shop this page" + lab
     page with "How this request works" panels; optional cited assistant.
   - Figma → page: a Figma file built from the demo's blocks, for pasting
     the link into Claude or running the Flowmotion page generator.
   - Flowmotion automations.
   - App view (one content API for web, iOS, Android).
   - Agentic content operations (MCP prompts rehearsed, drafts only).
   - **Layout redesign** (with a mirror build): every block gets an extra
     "Redesign" layout value designed with Claude Design, and a
     `home-redesign` story built from those layouts shows what a redesign
     of their home would look like with the same blocks and content (recipe
     "Layout redesign").
5. **Pace:** build straight through and stop only at the resemblance gate
   (default), or stop after each step.

**C. Operator-only actions, all asked in that same message** (never one at
a time later): create the space and turn example mode off; log the browser
pane into Storyblok; request Strata activation if Strata is ticked; ask the
owner of the shared analytics plugin to share it with the space; add an
Anthropic key to Vercel if an assistant is ticked; pick the Flowmotion
credential; approve creating a Shopify development store or Figma file if
ticked.

**D. Never asked, always built:** the "Default build plan" list under the
kickoff checklist. Say in the intake message that it is included.

**E. Readiness check, then launch the parallel agents.** Once the plan is
agreed, check the space has everything the plan needs before splitting the
work (see "Parallel build: readiness check, then agents").

**F. Write the answers** into `accounts/<customer>/handoff.md` (stations,
modules, locale model, pace) and turn them into the task plan, the run sheet
beats and later the demo script, so the script follows the agreed stations
from the start.

## Parallel build: readiness check, then agents

Once the intake answers are in and the plan is written down, run the build
as parallel agents instead of one long thread (operator decision,
2026-12-16). On a retail build, two agents splitting the block layouts
saved real time; starting parallel before the foundations existed would
have produced conflicts.

**1. Readiness check (blocking, before any agent starts).** Check with the
MCP and the repo, and list what is missing as operator asks in one message:
- Space: example mode off; `domain` and environments on the Vercel URL
  (re-read); languages as agreed (if Dimensions is installed or market
  folders exist, the four Dimensions steps under "Language" are done and the
  language gate passes); apps the plan needs installed (Releases,
  AI SEO, analytics plugin shared, AI translation, Strata enabled and
  indexing); approval workflow present; asset folders created.
- Access: browser pane logged into Storyblok; Vercel env vars set; any
  Anthropic key, Flowmotion credential, Shopify store or Figma file the
  modules need.
- Repo: deployed and rendering, schema scripts runnable, shared wrapper
  (Style/Visibility tabs, layout modifier, theme roles) and site chrome
  committed. Agents copy these; they must exist first.
- Research: resemblance delta (or chosen design), catalogue data, discovery
  facts written in the handoff, so briefs carry facts, not guesses.

**2. Foundations stay in this thread** (about the first hour): repo and
deploy, space settings, shared wrapper and theme, header/footer, the first
reference block. Everything else depends on them.

**3. Then launch 3–5 agents at once**, each with a disjoint file list, one
reference block to copy, the component contract, and what "done" means:
e.g. listing + detail pages; home blocks; Strata (product stories, search,
lab); Figma file; redesign layouts or design; presets and screenshots.
Run the independent reviewer, the responsive gate and the Visual Editor
checks as separate agents that built nothing.

**4. Keep the single writers with the main thread:** Storyblok schema
pushes, preset writes and deploys. Agents hand back schema specs; the main
thread pushes them one at a time (parallel pushes overwrite each other's
fields). Commit when agents finish (see "Parallel builder agents").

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

**Default build plan, written into the kickoff message every time.** These
are not options to offer; they are in every plan unless the operator removes
one (operator rule, 2026-12-15: "this should always be the case when we
create a custom demo… make sure next time it's by default"):
- [ ] **Presets for every block created**, each with its own element
  screenshot as the picker picture (items shot alone, no shared pictures,
  no `preset_id`). See "Every block ships presets".
- [ ] **Fake experiment** on the final homepage, results labelled sample
  data. See "Fake experiment on the homepage".
- [ ] **Fake Ideation Room doc** for the demo's campaign beat, body typed in
  the Writing Room, 2–3 inline comments. See "Fake Ideation Room doc".
- [ ] **Commerce prospect only: merchandising grid** on the listing (pinned
  products with a badge, in-grid marketing tiles with position, width and
  dates). See "Commerce prospect → the merchandising grid".
- [ ] **Guided-contribution template folder:** a locked campaign/landing
  content type, a folder restricted to it, one finished example story from
  the prospect's real content, numbered empty-state steps in the editor.
  See "Guided contribution: template folder".
- [ ] **Asset library sorted into folders from the first upload:**
  brand → Site and brand / per page or use (Home, Listing…) / Campaigns /
  Preset previews, plus "Unused, safe to delete" for orphans. Nothing at the
  root, nothing loose in a parent folder. Upload scripts take the target
  folder; a re-runnable sort script fixes drift.
- [ ] **A named Layout choice on every section block**, first field of
  General, 2–3 real variants each (e.g. full width / inside the page width /
  short strip; rail / grid / featured product; picture beside text),
  default = the prospect's own look, each one designed at 375–1440. Not just
  colours: the shape changes. See "Two tiers" (Simple).
- [ ] **AI SEO and Analytics tabs on every page content type** (the home's
  type, plus any landing/campaign type): fields `aiseo` (field type
  `sb-ai-seo`) and `analytics` (the shared mock-analytics field plugin) on
  their own tabs "AI SEO" and "Analytics". See "App tabs on page types".
- [ ] **Block library page**, always: one `noindex` page with every block
  and each of its layouts and main variants under numbered dividers, built
  as soon as the blocks exist and updated with every new block or layout.
  It doubles as the source for preset screenshots and as the reviewer's and
  responsive gate's checklist. See "Component library page" under Close-out.
- [ ] **Space set-up:** Releases app installed (release preview checked in
  the editor), scheduling and the approval workflow shown in the run sheet,
  the A11Y check run once on the home, the starter's sample pages parked in
  a `_starter-template` folder so the top level holds only the demo.
- [ ] **Experiment arms that are obviously different:** one arm changes one
  thing near the top of the page, and one arm is a whole different layout
  (other hero, other block layouts, other section order), to show that a
  variant can be a new experience, not a tweak.
Copy this list into the task plan as build steps and into the run sheet as
beats. Leaving one out is the operator's call, said in chat, never Darwin's.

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
     build (default plan above); ask which page type it should be (campaign,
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
     `<lang>/<full_slug>` (the language gate under Close-out, scripted).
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
   before handing over** (it is a close-out gate, see below); (3) if it
   reverted, re-PUT and re-read; and tell the operator not to save the
   space Settings page from a tab opened before the change.

## Standing build defaults — never make the operator ask for these

Two full retail builds (a jewellery storefront, then a two-brand toy
retailer) each needed the operator to restate the same expectations mid-build
("style tabs on every component", "deploy and push", "don't leave locales
pending", "page.liquid again", "no session 2"). They are defaults now; apply
them without being asked and say in the plan that they are applied.

**Scope and cadence**
- Build the whole agreed scope before the demo. Do not split work into a
  "session 2" or "P2 if there's time" unless the operator proposes it — one
  build was re-planned mid-night because the split was Darwin's idea, not
  theirs.
- After every change: commit, `git push`, `vercel deploy --prod`, verify on
  the deployed URL. A repo with no remote is a defect — create the private
  GitHub repo at standup (one earlier demo lived only on one laptop, with no
  remote, and its previous copy was lost).
- Shared working trees: other sessions may commit in the same repo. Stage
  only your own paths (never `git add -A`), `git pull --rebase` before every
  push, and flag any file you did not write instead of committing it.

**Component contract (every block Darwin builds)**
- **Two tiers. Default to the simple one for anything marketers will edit,
  and name the tier in the kickoff message.** The operator judged the full
  tier "too complex for non-technical people" and asked for something fresh
  and simpler (2026-10-24).
  - **Simple (default):** General with a named **Layout** option first
    (in every block, never skipped for a resemblance build: a retail build
    mirrored the prospect's blocks so closely it shipped with no layout
    choice at all, and the operator asked on demo day, 2026-12-15)
    ("Text with image beside it", not `split`); **Style** = background as a
    colour *role* (cream / sand / purple / orange / navy / image; text colour
    is derived from it, so no colour pickers and nothing unreadable),
    space above / below, width, alignment, headline size and style;
    **Visibility** = hide on mobile / desktop, show from / until, anchor.
    Fields that only matter in one case are hidden with `conditional_settings`
    (`validated_object` + `equals` / `not_equals`), e.g. the background image
    only appears when Background = Image. Every block also gets a display
    name, description, icon and colour, plus a block-picker preview image
    captured from the component library page. Set that image on the block's
    **preset** (`image`) as well as the component: the picker's hover preview
    shows the preset image, so a component-only image never appears
    (verified in the editor, 2026-10-24).
    **The picture is an element screenshot, not a page crop:** the block's
    own element at 1280 wide, device scale 1, PNG, capped around 1100 px
    tall, editor badges hidden and marquees paused. Keep a sticky header `position: relative` with a z-index for the shots, never `static`: static drops it under the hero, so hover panels (mega menu items) get painted behind it. Each item preset (card,
    quote, FAQ item, button) gets a shot of that item alone, found inside
    its parent example. Never reuse the parent section's picture. Upload the
    pictures into their own "Preset previews" asset folder, not the root.
    (2026-12-10: page crops at 0.6 scale, cut at 1000 px, with items reusing
    the section's shot; the operator asked for "real images like on the
    Virgin space", which used element screenshots.)
  - **Full (on request, or for a technical audience):** General, **Style**
    (background colour/custom/image/video with overlay, text colour, inner
    and **outer spacing**, alignment, width, shape, title size), **Mobile**
    (hide, spacing, alignment, title size; mobile-only, never changes
    desktop), **Planning** (visible from / until). All brand tokens.
- One shared wrapper renders the Style/Mobile tabs; one shared composable
  renders Planning: hidden on the live site outside its window, always visible
  with a dated badge in the Visual Editor, `?preview_date=` to simulate "now".
- Nested blocks accepted by several hosts (a marketing tile in a catalogue
  grid AND in a home collection) must honour their fields in **every** host —
  a tile's Position/Width worked in one grid and was silently ignored in the
  other until the operator hit it in the editor.
- **The focal point must steer every crop, including the browser's.** The
  image service only uses `focal()` when it crops (a height in `/m/WxH`).
  Full-bleed pictures (hero backgrounds, banners) are cropped by CSS
  `object-fit: cover`, which ignores the focal point unless the component
  also sets `object-position` from the asset's `focus` (centre of the box as a
  percentage of the original size). The original size comes from the
  `/WxH/` in the asset URL. A script upload that sends an empty `size` gets
  no `/WxH/`, and replacing the file later keeps the URL, so send the real
  size at upload and fall back to reading it from the file's header bytes.
  Demo it on a full-bleed banner with a portrait photo that has two
  subjects. (2026-12-10: the operator asked where to show the focal point,
  and it had no visible effect anywhere on the site.)
- **Body copy is rich text.** Descriptions, intros, answers and paragraphs
  use a `richtext` field with a trimmed toolbar (bold, italic, link, lists).
  The `toolbar` list only applies with `customize_toolbar: true` on the same
  field; without it the editor shows every button. Set it in the schema
  writer itself, for every richtext field that has a toolbar (2026-12-14: a
  whole retail library shipped full toolbars, seen only in the editor).
  Titles, labels and one-liners stay `text`. Render through one shared
  wrapper that also accepts a legacy plain string, and migrate existing
  content in place rather than re-seeding it (operator preference, 2026-10-06).
  No `textarea` with a `max_length` for copy: the editor shows "Character
  limit reached" mid-sentence. Every block with an intro next to a grid or
  list also gets a **Largeur du texte / Text width** option (auto, 50 %,
  66 %, 100 %) driven by one CSS variable from the shared wrapper
  (operator correction 2026-11-04, on a retail demo built before this rule).
- **Media fields take image or video** (`filetypes: images, videos`), rendered
  by one shared component. Vue sets `muted` as a property, so autoplay needs
  `el.muted = true` and an explicit `play()` on mount and on asset change.
- **Fields that only apply to some variants are never `required`.** Hide
  them with `conditional_settings` instead: a required field is enforced on
  API writes even when hidden, so a Choices field required on every form
  field blocked saving plain text fields (2026-10-27).
- **Every page template renders a visible empty state** for missing media,
  bio or video ("Add a video in Storyblok", a silhouette with "Photo coming
  soon"), never a blank area. A page created from a preset must look like it
  is waiting for content, not broken.
- **Editors never type an identifier.** Any field whose value must match
  something in another system (a collection handle, SKU, facet attribute,
  category, store, slug) is an `option`/`options` field fed by a datasource
  that a build script syncs FROM that system, labelled for humans
  ("Swift · Roller blinds (48)"), with empty = a stated default. A text field
  with "e.g. roller" in the help text is a defect (operator, 2026-10-29: "no
  one is going to know values by heart"). Free text is only for real content
  (copy, discount codes the marketer invents).
- **Governance fields default to the unapproved state, and the renderer
  hides anything not explicitly approved.** A status/approval field
  (validated, approved, live, ready) starts on its "to review" or "draft"
  value, never on the approved one. The site, search and any assistant show
  or cite an item only when the field holds the approved value (empty may be
  treated as approved, for legacy content only); every other value is hidden,
  not just an explicit "withdrawn". Seed scripts set the approved value
  explicitly on content that should show. (2026-12-07: a governed-proof demo
  defaulted status to "validated" and still rendered "to review", so a proof
  created live during the "validate" beat was approved before anyone
  reviewed it. Found by an editor-side audit, not by any page check.)
- **Every section shows something readable in the editor's block list.** Set
  `preview_field` to the block's title (or a `preview_tmpl` when it has no
  text field, e.g. a block that only references a story); otherwise
  Storyblok shows the first field, which is often a layout value ("cards")
  or a raw story UUID.
- **`conditional_settings` on a boolean did not work** (2026-10-29: a
  `not_equals true` rule left the dependent field visible). Drive
  conditionals from an `option` field, or show the field with help text
  saying when it applies; never ship a conditional you have not watched
  hide and show in the editor.
- **Every block ships presets, and none is the default.** Presets (real copy
  and brand imagery) are offered in the block picker, but adding a block
  gives a BLANK one, so editors can always start from scratch: leave the
  component's `preset_id` empty, and make the schema script clear it on every
  run. Consequence: every block must render sensibly with only `component` +
  `_uid` (empty states, catalogue defaults), so test the blank add, not only
  the preset. (Operator rule, 2026-10-29: "I want to select presets but also
  have the possibility to create from scratch." Earlier builds set a default
  preset on every block.)
  Never NAME a preset "default" / "par défaut" either: a preset called
  "Brand (par défaut)" reads as a default in the picker even with
  `preset_id` empty, and drew the same correction again (2026-10-29). Name
  it "Modèle <brand>" or after its variant ("Accueil : tuiles produits").
  Check with the MCP that every component's `preset_id` is null, starter
  blocks included.
  **"Every block" means every block you created, with no exceptions:** page
  blocks (a text/legal page block) and the site-config items (strip message,
  menu item, footer column, social link…) included, and each item preset gets
  its own element shot, never its parent's picture. Close-out check: list the
  build's components with the MCP and fail on any with no preset, no `image`,
  or a preset picture whose file is shared with another block (2026-12-15: a
  retail build left the text page and six site-config items without presets,
  and the hero slide reused the slider's picture; the operator asked).
- **Every block is designed mobile-first, not squeezed after.** A block is
  not done until it looks intentional at 375, 768 and 1024, not merely
  "doesn't overflow". Write its phone rules in the same commit as the block,
  using brand tokens (`min(var(--radius-card), 28px)`, never a hard radius
  that overrides the second brand's look). Defaults that held up:
  - **Header:** any nav hidden below a breakpoint gets a burger at that same
    breakpoint (a `<details>` panel needs no JS). Hiding the nav with nothing
    in its place is a defect.
  - **Columns:** grids drop to 2 then 1; split/hero panels stack with
    padding ~28/20 and radius ≤ 24; stat rows become value + label rows
    (values on one line), not a tall single column of giant numbers.
  - **Scrollers:** card carousels and chip/tab rows scroll sideways with
    `scroll-padding-inline` equal to the gutter, so the first card sits on
    the page margin; chip rows never stack into a tall list.
  - **Overlays:** an assistant or modal is a full-screen sheet below 640
    (`100dvh`, safe-area padding, 16px inputs so iOS does not zoom).
  - **Fixed elements:** a sticky bar and a floating launcher must not
    overlap at ANY width; measure their rects at 375, 768, 1024, 1280.
  - **Footer and chrome:** footer logo above columns, columns 2-up; the
    space reserved for a sticky bar goes on the footer's own background,
    never as white page padding below it.
  - **Type:** `text-wrap: balance` on titles (no lone "?" on its own line
    in French), headline sizes via `clamp()`, body ≥ 15px.
  - **One class name per shared wrapper.** When porting a component from
    another demo, grep that the class it renders is the class the CSS
    targets: a ported wrapper rendering `<old-prefix>-rich` against `.<new-prefix>-rich` styles silently
    dropped paragraph and list spacing on every page (2026-12-08).
- **Theme tokens are colour roles, not fixed colours.** Before calling a
  themed library done, render every block × every theme on a throwaway draft
  page and measure text contrast against its real background (AA: 4.5, or
  3 for 24px+), then delete the page. One audit found an invisible primary
  button, an invisible quote and an invisible highlight that way.
- **Unlayered CSS beats Tailwind 4 utilities.** A custom class that sets
  `display` (a button) silently overrides `hidden` / `md:inline-flex`.
  Put component classes in `@layer components`, and check the page
  width equals the viewport at 375px.
- **Global resets go in at zero specificity.** A layout-wide reset such as
  `.site a { color: inherit }` (0,1,1) out-ranks every single-class
  component colour, so link-based buttons and tiles silently lose their
  text colour (dark text on a brand-colour button, 2.94 contrast, found
  only by the contrast matrix, 2026-10-28). Write resets as
  `.site :where(a)`. The same trap hits spacing: `.rich p { margin: 0 }` (0,1,1)
  beat `.rich > * + *` (0,1,0) and flattened every paragraph in every
  rich-text block of a two-brand library (2026-10-28, second occurrence
  the same day: fix resets at the source, not per component).
- **No opacity-based scroll reveals.** An `animation-timeline: view()`
  fade that starts at `opacity: 0` leaves everything below the fold
  blank in full-page captures and in any frame that never scrolls (the
  editor iframe, thumbnails). Premium polish = hover states, shadows,
  spacing, never content that starts hidden.
- **Fullscreen sections are not cards.** Keep their viewport edges square.
  In nested sticky layouts, apply the fixed-header offset exactly once: if
  the parent panel already sticks below the header, its sticky child uses
  `top: 0`, not the header height again. Include a short-desktop gate around
  1024×500 and measure that the full copy and CTA remain inside the viewport;
  a standard laptop screenshot does not catch this class of clipping.
- **Pages accept nested blocks and atoms too**, not only sections (operator
  preference, 2026-10-23): the flexible page's body whitelists the sections,
  items and atoms groups, items render in a page-level frame, and site-config
  items live in their own group so they never show in a page's picker.
- Equal-size cards by default; "featured" layouts only when there are more
  items than columns.
- Schema scripts are the single source of truth. Never patch a schema by hand
  outside the script — re-running it silently reverts the patch (a font
  option added ad hoc disappeared on the next run).

**Language**
- Lock the locale model at kickoff and finish it. If an AI-translation beat is
  plausible, keep the languages in the space and mark copy fields
  `translatable` from day one — languages removed "for simplicity" had to be
  re-added and 180 fields flipped the night before a demo.
- Do not pre-fill translations, and do not pre-build the page a live beat
  will create (AI page generation, live translation). Those are the operator's
  moves in the room; a pre-made copy spoils the beat and leaves the same page
  twice in the tree. Prepare the brief/prompt instead, and verify the
  mechanism on a throwaway you remove afterwards (2026-10-06).
- **Installing Dimensions (or creating market folders) is a code change, not
  only a space setting.** The task that installs it also, in the same step:
  1. makes the router read `<lang>/<market>/<page>` as "the `<lang>`
     translation of `<market>/<page>`" (and `<market>/<page>` as the
     default language), honouring `_storyblok_lang`;
  2. makes the field-level language switcher build its links as
     `/<lang>/<market>/<page>` on folder pages (never `/<lang>/<page>`,
     never `/<market>/<lang>/…`), and keep the current page;
  3. strips the language prefix Storyblok already adds to resolved links
     (no `/de/de/fr`) and derives market and language lists from the space,
     not a hardcoded array;
  4. re-runs the language gate below, draft AND published, and clicks the
     switcher once per language on one folder page in the deployed site.
  The task is not done until step 4 passes. (Operator, 2026-12-16: "it often
  happens that after installing Dimensions you forget to make the code
  changes … the language switcher (field level) … gets you a 404". Third
  report after 2026-10-06 and 2026-12-03, so it is tied to the install now.)
- **Market folders AND field-level translation in one space** (Dimensions
  folders `fr/ de/ es/` whose pages also get translated field by field): the
  Visual Editor previews a translation as `<lang>/<full_slug>`, e.g.
  `de/fr/landing-pages/x`. A router that reads the first segment only as a
  market folder looks for `de/fr/...` and 404s. Read a language code followed
  by a market folder as "translation of that page", honour `_storyblok_lang`,
  and strip the `de/` that Storyblok already adds to resolved links, or nav
  links come out as `/de/de/fr` (2026-10-06).
- Field-level translation needs `use_translated_stories` **off** (on: both
  `?language=` and `<lang>/<slug>` 404). Not universal: on 2026-12-08 a space
  with it ON served `?language=` on folder stories with 200. Test the CDN
  call with the preview token instead of assuming either way. Internal links must carry the
  language prefix; brand/folder roots derived from `full_slug` must strip it.

**Design and content**
- **Content tree: everything a brand owns lives under its brand folder.**
  Shared proofs and FAQs, internal/hub content, campaign briefs and demo tools
  are subfolders of the brand (`<brand>/partage`, `<brand>/interne`, …), not
  root siblings sorted by usage. The root holds brands only (plus the parked
  starter). Code that guards internal or tool content checks a
  **brand-relative** path (strip language and brand prefix, then test
  `interne/`), so the folders can move without reopening a leak; keep public
  URLs brand-relative so a move does not change them. The **asset library gets
  the same shape at build time** (brand → Produits / Preuves / Site et marque;
  one folder per other brand), never a flat list: a flat library undercuts any
  "DAM / owner per visual" beat. (2026-12-07: a two-brand demo put one brand's
  content in four root folders "by usage" and left 20 assets unsorted; the
  operator saw it two days before the demo, and the move meant re-checking
  routing, guards, flows and search.)
- Pull the real brand tokens (colours, fonts, SVG logo) from the prospect's
  live site before designing. Then show 3–4 visual directions as a quick
  inline mockup and let the operator pick or write their own — design
  direction is the operator's call, and "ugly" came back twice when it wasn't
  checked.
- Never use campaign banners with text baked into the image as hero/tile
  visuals — they look pasted-in and low-res. Use product packshots in a framed
  "product box" treatment, or clean imagery, with real editable copy.
- Commerce listing pages: filters in a sticky left sidebar (collapsible groups,
  counts, active chips, mobile drawer), not a pill bar above the grid.
- **Commerce prospect → the merchandising grid is standard, not optional.**
  The listing block must show how easily a marketer manipulates commerce
  data: pinned (boosted) products picked from the catalogue datasource and
  shown first with a badge, marketing tiles placed at a grid position with a
  width (and Planning dates), editor-chosen filters and default sort, on top
  of a collection. Port it from the reuse registry (#1) instead of
  rebuilding, and plan a live beat (pin a product, drop a campaign tile into
  the grid). A listing with facets only is not this. (2026-12-15: a retail
  build shipped facets + sort only; the operator asked for "the grid like
  the one for" an earlier toy-retail demo.)
- No real catalogue → a mock PIM: a JSON file of the prospect's own public
  products + API routes + datasources synced for editor pickers. Verify each
  product fact against its source page (an age range was wrong until checked).
- Location/segment content (a store, a region) → a personalisation wrapper
  with one variant per segment, a fallback ("choose your store") or hide mode,
  and an editor preview switcher.

**Surfaces and drafts**
- Ask at kickoff (with the other human-gated asks) for the operator to log the
  browser pane into the CMS, so the Visual Editor can actually be checked
  (guardrail 12). Two builds shipped with "not verified in the editor".
- **Blocking:** that login ask goes in the kickoff message, every build,
  not "when needed". A third build (2026-10-27) shipped schema tabs, presets
  and the A11y tab unchecked in the editor because the ask was never made.
- If the browser pane refuses the deploy domain (it refuses `*.vercel.app`),
  verify the live site in Claude in Chrome. Never report localhost as the
  live check.
- Before any write, check `unpublished_changes`. If the operator has a draft in
  progress, patch only the target block inside that draft, save without
  publishing, and say so — never overwrite or publish their draft.

**Fake experiment on the homepage (every custom demo, only once the home is final)**
Part of the standard build, not an optional extra, and listed in the kickoff
plan as the last build step (operator rule, 2026-12-08). Built and proven on
four demos (Oct–Dec 2026); the scripts are in those demos' `demo-build/`
folders (paths in the local reuse registry).
- **Wait for a final homepage.** Storyblok creates each variant as a COPY of
  the home story when the variant is added, and later edits to the home do not
  reach the copies. Start only when the home has passed the resemblance and
  responsive gates and the operator has stopped changing it; if the home
  changes afterwards, re-create the variants, do not patch them by hand.
- **Make it about the prospect.** One hypothesis tied to something they said
  in discovery (a launch message, a segment, a section order), named in their
  language. 2 arms (A/B), or up to 4 when the story is personalisation by
  segment (control + one arm per audience). Each variant changes one visible
  thing (the hero copy, or the order of two sections) with existing blocks and
  the prospect's public content only. **The change must show on the first
  screen or one short scroll, and look different, not just move:** swapping
  two look-alike carousels in the third section was invisible to the
  operator in the switcher (2026-12-15). Put the changed section right under
  the hero and give it a distinct title or visual.
- **Create it through the Management API** (MCP-gaps row "Experiments"):
  an idempotent `demo-build/NN_home_experiment.py` with `setup` (experiment +
  arms + variant stories), `variants` (edit the copies; the MCP is fine for
  this part) and `launch` (start it, then push results). Traffic split even.
- **Fake results, clearly fake.** Push 14–17 panels (max 20) through
  `POST /experiments/:id/results` (bar, line and text only); see
  `storyblok-content` for the panel mix. `started_at` is set by the server and
  cannot be backdated, so the fake period (e.g. "21 jours, du … au …", ending
  the day before the demo) is written inside the text panels, and the first
  and last panels say SAMPLE DATA in the prospect's language. Numbers are
  internally consistent (visitors × rate = conversions, arms with plausible
  gaps), and no winner is ever selected.
- **Serving variants on the site is a separate decision.** Default: the
  variants show through the editor's variant switcher and the Results tab
  only, with no frontend code. Ask the operator before wiring the frontend to
  serve arms (a segment parameter or cookie).
- **Verify in the Visual Editor:** the experiment shows as running, each
  variant renders in the switcher, and the Results tab shows every panel.
  A 200 from the results POST is not the check (guardrail 12).

**Fake Ideation Room doc (every custom demo, alongside the experiment)**
Standard build step, listed in the kickoff plan next to the experiment
(operator, 2026-12-15: "did you create a fake experiments and a fake ideation
room doc?"; built on several earlier demos, never written down as standard).
- One idea in the prospect's language: a campaign or content brief tied to a
  beat of the demo (the page built live, a seasonal campaign), with goal,
  audience, key messages, pages/blocks to use, owner and dates, plus 2–3
  inline comments as a reviewer would leave them. No invented figures:
  targets are labelled as examples.
- Create it through the Management API (`POST /ideas`, MCP has no idea ops;
  status `in_review` works, `in_progress` is rejected), public, linked to the
  related story with `story_ids` (a private idea cannot show linked
  stories). Write the body in the Writing Room itself (the API body does not
  show there, see `storyblok-content`), then reload to confirm it persisted.
  Typing markdown there does not convert (`##` and `-` stay literal); a
  `ClipboardEvent('paste')` carrying `text/html` on the body's ProseMirror
  element gives real headings and lists in one go. Inline comments need a
  real mouse selection (double-click a word, shift-click the end) with the
  Comments panel already open; a scripted selection shows no bubble.

**App tabs on page types: AI SEO and Analytics (every custom demo)**
Every page content type an editor opens (home's type, landing/campaign
types) carries two app tabs, as on the earlier demos (operator rule,
2026-12-15, after a build shipped without them):
- **Install the apps at kickoff** via `POST /app_provisions {"app_id": …}`
  (no MCP op): AI SEO (`storyblok-gmbh@ai-seo`, app_id 29540, provides
  field type `sb-ai-seo`) and Google Analytics - Space
  (`storyblok-gmbh@mock-ga-space`, app_id 156656370769883). Space AI must be
  on for AI SEO to generate (Settings → AI).
- **The Analytics field is a separate shared field plugin** owned by a
  colleague (exact name and id in local memory), shared per space through
  its `space_ids`. Installing the GA app does NOT make it available: a schema
  write with it returns 422 "field-type plugin(s) are not available in this
  space". Only the plugin's owner can share it: the operator's token gets
  404 on `PUT /field_types/<id>` (tried with the operator's OK, 2026-12-15).
  So at kickoff, ask the operator to request it from the owner (name in local
  memory), giving the space id; it arrives later, and re-running the tabs
  script adds the Analytics tab then.
- **Schema:** `aiseo` (`type: custom`, `field_type: sb-ai-seo`) +
  `tab-aiseo`, `analytics` + `tab-analytics`, the same keys on every demo.
  Write them from one idempotent script that adds only these keys, and make
  any script that rewrites a page type carry them over (code mode: in the
  schema files, registered with `defineFieldPlugin`). The script adds the
  Analytics pair only once the plugin is shared, so re-running it later
  completes the setup.
- **Check in the editor:** open the home, the AI SEO tab shows the Google
  preview and "AI generate SEO"; the Analytics tab renders its panel.

**Guided contribution: template folder (every custom demo)**
Shows the other half of "marketing autonomy": beside the free page builder,
a page type whose structure the developer fixes and the editor only fills
in. Operator rule 2026-12-15 ("have a folder with a template page so I can
show guided contribution with a template"). First built on a menswear
retail demo; the script is in that demo's `demo-build/` (registry).
- **Content type, not a block:** `is_root: true`, `is_nestable: false`,
  fields named "1 · …", "2 · …" in page order. Each slot is a `bloks` field
  with `restrict_components` + a one-block `component_whitelist` +
  `maximum`, reusing the demo's own blocks (hero slide, product carousel,
  banner), so presets still work inside the slots. Copy fields are rich text;
  an "Offer ends" datetime that flips the page to "This offer has ended";
  an SEO tab whose title falls back to "<name> | <brand>".
- **Renderer fixes the order** (the editor cannot reorder or add other
  blocks). An empty slot shows a numbered dashed placeholder ("Step 2 · Hero
  slides — add 1 to 3…") in the Visual Editor only, nothing on the live site.
  No default preset on the content type: a new story starts blank and the
  steps guide it.
- **Folder:** `default_root: <type>` and folder `content`
  `{"content_types": [<type>], "lock_subfolders_content_types": true}` via
  MAPI. Result in the editor: "Create new → Story" in that folder preselects
  the template and offers nothing else (checked 2026-12-15).
- **One finished example** in the folder ("<name> (template example)"),
  built by copying real blocks from the home/listing with fresh `_uid`s, no
  invented offer. Do not pre-build the page the live beat creates.
- **Run sheet beat:** create a new story in the folder live, fill steps 1–5,
  contrast with the free page builder beat. Reset: delete that story.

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
- **Independent visual reviewer before hand-over (blocking, see
  "Resemblance gate" in the first five minutes).** A subagent that did not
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

## Governed-knowledge demos with Strata — start here, not from scratch

For a prospect who asks "one platform for pages + visuals + knowledge, and an
AI assistant that cites its source" (first built 2026-12, two-brand B2B
software prospect). The reference repo is in the local reuse registry
(`resources/component-reuse/registry.md`, entry "Strata governed-knowledge
kit"): copy its lib, routes, content script and flow exports, strip the brand.

**Strata facts the demo depends on (checked Dec 2026; re-check, it is in preview)**
- Retrieval only: returns ranked `excerpt`, `score`, `story {id, slug, name}`;
  it writes no answer. The answer layer is yours (or theirs: Copilot, ChatGPT).
- CDN `GET /v2/cdn/strata/search` (`q`, `version`, `limit`, `starts_with`,
  `content_type`); MAPI `GET /v1/spaces/:id/strata/search`. One
  `content_type` per call: run one call per type and merge by score.
- Indexes **stories only, default language**; assets, PDFs, datasources are
  not indexed. A Spanish or English question still matches French content.
- Index refreshes daily; manual reindex in Settings → Strata. Run it after
  the last content edit and after any folder move (old slugs linger).
- Preview allows about one Strata space per org: request activation on the
  demo space on day 1 (support ticket); it is the critical dependency.

**Content model (governed types, text stories, nothing in PDFs)**
- Feature/message, customer proof (owner from a datasource, status
  default "to review", valid until, markets, public source URL), FAQ
  (with an "internal" audience), knowledge article, release note (draft),
  battle card, campaign brief, AI page request. Every proof/FAQ links its
  public source; no invented figures.
- A governed **pricing FAQ** in public wording with no figure, pointing to
  sales: it makes the "answer you can trace" contrast with their own bot.
- Internal content in `<brand>/interne/`, never a root folder (see the
  content-tree rule above).

**Architecture: one guard, five routes**
- `lib/strata.js` holds ONE `excludeReason(story, {lang, brand, allowInternal})`
  used by search, assistant, hub, sources and the Strata lab: unpublished,
  internal, tool/search page, other brand, proof not approved / withdrawn /
  expired, other market. Every hit is re-fetched live from the CDN before it
  is shown or cited, which is what makes withdrawal immediate even though
  the index is a day old.
- `/api/search` (public, published), `/api/assistant` (Strata → live check →
  Claude with citations on document blocks, low effort, 3–5 s; no source →
  "no validated source" + sales handoff), `/api/hub` (draft + internal types,
  drafts labelled "not validated"), `/api/sources` (the validated set, for
  Flowmotion's compliance agent), `/api/strata-lab` (keyword search vs Strata
  side by side with scores and ms, plus the assistant's governance trace; no
  LLM call, so it costs nothing to rehearse).
- The `ANTHROPIC_API_KEY` is the operator's, added to Vercel by them; keep
  test calls few.
- **Every Strata lab result has a "How this request works" panel** (default,
  collapsed `<details>` under each column header), for the developer half of
  the room: the exact request URL(s) with the token shown as `YOUR_TOKEN`
  ("N requests, sent in parallel" when one call per content type), a
  Param / Value / What it does table, and "After the response" bullets
  (hits returned, dedup/grouping, score cut-offs, how a hit maps to what is
  rendered, why keyword search returned nothing). The API route builds this
  `explain` object next to the real params it sends, so the panel can never
  drift from the call. Check the page source for `token=` other than
  `YOUR_TOKEN`. (2026-12-15: a retail Strata lab shipped without it and the
  operator asked for it, pointing at an earlier lab that had it.)

**Strata for commerce (search, suggested products, shop this page)**
- Strata indexes stories only, so a catalogue held in JSON or a commerce
  platform gets one published story per product (title, brand, type,
  colour, description, catalogue ID) in its own locked folder; hits map back
  to the product card through the ID. Reindex after creating them.
- Search page wired to the header search box; "You might also like" on the
  PDP with q = the product's name + type + description (exclude itself);
  "shop this page" with q = a page's titles and copy.
- Pick example searches from what the catalogue actually stocks; a mostly
  T-shirt catalogue makes "warm coat" return tracksuits.

**Gotchas that cost time on the first build**
- A story fetched with `language=es` comes back as `es/<path>`: judge
  internal/brand on `default_full_slug`, brand-relative, or internal content
  leaks into translated answers.
- The search page itself ranks in Strata results: exclude tool and search
  pages explicitly.
- FAQs can outrank the feature for "need" queries: log 10 test questions with
  their expected top hit (FR, second market, internal, no-answer, pricing,
  withdrawn proof) before rehearsal.

**Flowmotion set (exports in the reference repo)**
- F1 feature published → campaign brief created/updated and published.
- F2 proof unpublished / not approved / expired → briefs paused + Storyblok
  discussions on brief and proof (HTTP node with the predefined Storyblok
  credential). F3 form → draft knowledge article in `interne/`.
- F4 AI page generator: a webhook flow lists Figma frames as the request
  form's external-source dropdown; the generator flow reads the frame's
  named layers + a PNG render (or an image, or a brief), then Orchestrator →
  Writer + Compliance agents against `/api/sources`, drafts a page tagged
  `ai-page-draft`, and writes status, result link and removed claims back on
  the request. Plant one **unsourced stat in the Figma frame**: the
  compliance agent removing it is the demo moment.
- Flowmotion gotchas: the Storyblok node's `createStory`/`updateStory`
  ignore `publish: true` (add a publish step); MAPI's 6 req/s limit (retry
  on every node); webhooks land 4–30 s late; `listStories` has no content
  (get each story); a workflow is only publishable if it contains a
  Storyblok node; the SDK parser rejects arrow functions and spreads in
  workflow code (strings of jsCode are fine); `get_workflow_details`
  redacts credentials, so you cannot copy another flow's credential. There
  may be no Anthropic credential of the operator's own: ask which one to use,
  never take a colleague's silently; an auto-assigned one may be invalid.
- The model writes URL links from paths; convert every link to a known
  story into a story link in post-processing, or editors see opaque URLs.

**Demo beats that worked, and one to avoid**
- Withdrawal: unpublish the proof → site block gone, brief paused with
  comments, assistant stops citing it on the next question; honest line on
  index refresh. Reset order: republish the proof, then the feature.
- MCP moment: one read question (proofs, owner, status, expiry) and one
  build prompt (draft page from the brand's blocks citing a validated proof
  by reference). Say the page stays a draft; claim workflow approval only for
  types actually on the workflow.
- Avoid "create the other brand's version" unless that brand has governed
  content of its own: the AI would have to invent it.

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

## Visual fidelity on high design-language-gap sites

When the ask is "make it look like their live site" (high design-language gap),
the expensive failure mode is **inventing a coherent aesthetic** (e.g. a dark
editorial blog) and polishing brand hex on top — then learning from the
operator's side-by-side screenshots that the source was light all along.

**Before any Vue/React restyle of a marketing surface:**
1. Open source + demo at the **same viewport**.
2. Write a **≤5-row structural delta table** (page/section bg, chrome, meta
   row, sidebar, body invert / typography role). **Dark vs light is
   first-class**, not a color tweak.
3. Change only those deltas. Do **not** ship a "match brand colors" commit
   on a surface that failed the structure compare — accurate tokens on the
   wrong layout make fiction look intentional.
4. **One surface to PASS** before the next (home → listing → detail → LP).
   Scope sprawl without a lock is what turns a short CSS job into a day.

Prefer the team `replicate-site` / `replicate-section` quality gate
(screenshot → reviewer) when the operator invoked it. Freehand restyles
still owe the delta table.

**Hard ban — content-swap is not fidelity.** When design-language gap is
HIGH (or the operator asked for the live site look), do **not** ship a
"real" marketing surface by pasting prospect copy into the starter
showcase blocks (`hero-section`, `image-text-section`, sparkle frames,
Brand New Day layouts). That fails the structure compare even if the
words match. Build `sw-*` (or equivalent) Vue that mirrors the source
layout, or run `/replicate-section` section-by-section. Operator
correction 2026-10-26 (Succession home).

**Assets:** lock **one** delivery path at kickoff (prefer the CMS asset
library / Storyblok CDN for demos). Do not mid-flight hop through a
third-party image host and back — each hop forces re-wire, re-publish,
and re-check. If a third-party URL must be used temporarily, never leave
Cloudinary-style `f_auto` / `q_auto` transforms on **SVG** logos (they
corrupt or 404); strip transforms or re-host the SVG on the CMS CDN.


## Guardrails

- Tokens (Storyblok Preview, Shopify Storefront) live only in that project's
  own local `.env`, gitignored by the template itself — never in the darwin
  repo, never in any tracked file. A Storefront token is public/read-only by
  design and safe to receive in chat; nothing else is.
- **Template-specific specifics stay in local memory, never in this tracked
  file** — which starter repo the operator uses, its exact files/bugs/fixes,
  and any CMS-seeding quirks are confidential to the operator's setup. This
  skill names none of them; it reads them from `memory.md` at run time.
- **Never create a CMS space that would render blank.** If the operator's
  template needs a space pre-seeded with matching component schemas, Darwin
  cannot produce that via a raw "create space" API call — a blank space fails
  silently (renders nothing, no error). Ask the operator to create/seed it and
  wait for confirmation. (Path B is different: the Storyblok CLI legitimately
  scaffolds a seeded space for its own boilerplate — fine, it's not blank.)
  On either path, once the space exists, retrieving its Preview token IS
  Darwin's job (step 6) — don't make the operator fetch and paste it.
- The render-verification gate is the **deployed URL**, not localhost — and it
  must be a real content check (text actually present), not just a 200 or "no
  crash," because an empty space renders cleanly with zero content. Skip
  launching/verifying localhost entirely (operator preference, 2026-07-24).
  Keep verification cheap: `get_page_text`/`innerText`, never
  `read_network_requests` (inlined base64 fonts). **Prefer DOM assertions over
  screenshots** — a `querySelectorAll` check of section order, headings and
  link hrefs is cheaper, more precise, and more reliable than an image.
  Screenshots repeatedly came back blank mid-session from paint timing; treat
  one blank frame as a rendering race, not evidence of breakage, and confirm
  with a text check before chasing a non-existent bug.
- **Publish, don't just save.** Once the frontend serves published content to
  normal visitors, anything created or updated via the API sits in draft and
  is invisible on the live URL, while looking perfect in the Visual Editor
  (which reads draft). Pass the publish flag on create/update, and before
  handing over, list the folder's stories and confirm none are still
  unpublished. Duplicated stories inherit the original's published state;
  folders themselves always read as unpublished, which is normal.
- **Reference galleries can belong to a different template.** A component
  screenshot gallery shipped with a replication skill was captured from an
  older, since-abandoned starter template, so it did not reflect how this
  template's components actually render. Treat such galleries as indicative
  only — **the authoritative answer is the component source in the repo being
  built**. Reading the Vue file is what revealed that one card component
  renders its image as a full-bleed background with overlaid white text,
  which no gallery PNG would have shown.
- **Read each message for which mode is active before assuming a default.**
  The operator has, in the same session, asked to type every command
  themselves *and* asked for direct edits/commits ("do it yourself") at
  different points — don't assume one mode holds for an entire session
  (2026-07-24).
- Treat "abort" / "NO NO" as an immediate hard stop — revert whatever's
  in-progress without a clarifying question first, then ask what to do next
  (2026-07-24).
- A Shopify Storefront token can read products/collections and drive a mock
  cart, but cannot create/edit them — that needs a separate Admin API token
  (or just creating products by hand in the Shopify admin UI, which needs no
  token and is fast enough for a dozen demo products). Don't conflate the two.
- Some templates drive certain content blocks from a **live** Shopify catalog
  via a custom CMS field plugin (an editor picks real products in the Visual
  Editor). Mocking product data in code silently breaks those blocks. If the
  operator's template has such blocks (tracked in local memory), use real
  Shopify products rather than mocks. Generic caveat here; specifics in memory.
- **Building a custom field plugin: use the official CLI, never hand-inject
  it via the Management API.** Scaffold with `npx @storyblok/field-plugin
  create`, build, and deploy it — the CLI registers `body`/`compiled_body`/
  `space_ids` correctly. Writing those fields directly onto a `field_type`
  via MAPI produces a plugin that silently never renders in the editor (the
  one build's custom picker plugin burned a long session exactly this way).
  A field plugin
  also **cannot be verified headlessly** — it only renders inside the open
  editor — so debugging needs the operator's editor console, and you keep a
  datasource-backed `options` fallback ready (see the picker stand-in above)
  so a residence/room choice is never lost while the plugin is in doubt.
