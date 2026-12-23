# Phase 1 — Intake (read at trigger)

Part of `custom-storyblok-demo`. Read in full before the first message to the operator.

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
  **The known template-fix list in local `memory.md` is part of that audit.**
  A fix added to the list after a demo was built does not reach that demo: a
  dead-href Button bug was on the list from 2026-11-30 and still live in a
  September demo on 2026-12-23. Grep the repo for each listed bug and apply
  every one that still reproduces, in that pass.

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
4. **Optional modules** — always asked, also under time pressure (multi-select, pre-tick what discovery supports;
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

**D. Never asked, always built:** everything under "Always built" in
`../checklist.md`. Say in the intake message that it is included.

**E. Readiness check, then launch the parallel agents.** Once the plan is
agreed, check the space has everything the plan needs before splitting the
work (see "Parallel build: readiness check, then agents").

**F. Write the answers** into `accounts/<customer>/handoff.md` (stations,
modules, locale model, pace) and turn them into the task plan, the run sheet
beats and later the demo script, so the script follows the agreed stations
from the start.


**When the demo is close (same day).** Say what can be ready by when and
plan more parallel agents. Do not offer the "Always built" lines of
`checklist.md` as cuts in the intake questions; only the operator removes a
line, unprompted, in chat. Modules are the only thing time trims, and the
operator picks which.
