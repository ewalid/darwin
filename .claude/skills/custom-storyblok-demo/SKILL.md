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

Turns "let's create a custom demo for [customer]" into a deployed,
CMS-wired demo **with its own frontend**, end to end. Distinct from
`demo-setup` (planning script) and `storyblok-content` (CMS content only, no
repo, no deploy). If the ask is content-only, stop and use
`storyblok-content` (`phases/1-intake.md`, "Fork first").

## How to use this skill (read this whole file; it is short on purpose)

This file is the map. The rules live in the files below. **Read the file
for a phase in full at the start of that phase, every time, even if you
think you know it.** Long builds lose rules that were read once at the top
(2026-12-16: the skill had grown to 1,640 lines and rules in the middle were
skipped; the operator asked for this structure).

| Phase | When | Read in full |
|---|---|---|
| 1. Intake | at trigger, before the first message | `phases/1-intake.md`, `recipes.md` (localisation check + ticked modules) |
| 2. Standup | before touching code or the space | `phases/2-standup.md`, `reference/storyblok-api.md` (MCP gaps) |
| 3. Build | once the plan is agreed | `phases/3-parallel-build.md`, `rules/blocks-and-design.md`, `rules/language.md`, `rules/standard-pieces.md`, the module files |
| 4. Close-out | before the hand-over message | `phases/4-close-out.md`, then run `demo-gate.py` |
| Always | any time | `reference/guardrails.md` |

## The non-negotiables (one screen)

1. **Intake first.** Research (Gong, their live site incl. how it is
   localised, the space), then ONE round of questions with recommendations,
   operator-only asks batched in the same message. Never make the operator
   list what a demo needs. That round always carries the modules
   multi-select from `phases/1-intake.md` step 4 (Strata, Figma, app view…),
   even when time is short (2026-12-16: skipped, Strata built last-minute).
2. **The task plan is `checklist.md`.** Copy every "Always built" line plus
   one line per ticked module into `update_plan` at kickoff. A line leaves
   the plan only when the operator says so in chat.
   **A short deadline never cuts a line.** It changes the order and the
   number of agents, nothing else. Never put checklist lines in a question
   as things to cut ("cut them for today?"): that turns the operator's call
   into my proposal. Say what fits by when, then build all of it.
   (2026-12-16: a 4-hour build offered presets, template folder, block
   library and Ideation doc as a cut, and the operator finished them in
   another tool before the demo.)
   **Run `demo-gate.py` early, not only at hand-over:** at the end of
   standup, after each agent wave, and after every context summary. Its
   FAIL lines are the remaining plan; re-read `checklist.md` at the same
   moments, since a summary keeps the plan but not the rules behind it.
3. **Readiness check, then parallel agents.** Foundations (repo, deploy,
   space settings, shared wrapper, chrome, a reference block) in the main
   thread; then 3–5 agents, each briefed with `agent-brief.md`. Schema
   pushes, preset writes and deploys stay in the main thread.
4. **Preview wired in the first five minutes** (space `domain` +
   environments to the predicted Vercel URL), and the operator told about
   example mode and the editor's location dropdown.
5. **Installing Dimensions is a code change:** router, field-level switcher
   links, link prefix, then the language gate draft + published and a
   switcher click (`rules/language.md`).
6. **Every block:** Simple tier, named Layout first, presets with their own
   element screenshot and no default, rich text, image-or-video, blank add
   renders, designed mobile-first.
7. **Verify on the surface the operator uses** (CLAUDE.md guardrail 12):
   deployed site with a cache-buster, the Visual Editor, published content.
8. **Hand-over is blocked** until `demo-gate.py` shows 0 FAIL, every CHECK
   line is done by hand, and the independent reviewer and responsive gate
   have run. Paste the gate output in the hand-over; never list a standard
   piece as "not done".
9. After every change: commit (own paths only), push, `vercel deploy --prod`,
   verify. Customer specifics stay in local files, never in this skill.

## Files

- `checklist.md` — the task plan and the gate command.
- `agent-brief.md` — the brief every parallel agent gets.
- `demo-gate.py` — scripted hand-over gate (space + published content).
- `recipes.md` — localisation check and the intake modules (redesigns,
  Strata, Figma, Shopify, agentic ops).
- `phases/` — the four phases. `rules/` — blocks and design, language,
  standard pieces. `modules/strata.md`. `reference/` — Storyblok API / MCP
  notes, full guardrails.

When adding a lesson: put the rule in the phase or rules file where it is
used, add a gate check to `demo-gate.py` if a script can check it, and a line
to `checklist.md` if it is something built. Keep this file under ~120 lines.
