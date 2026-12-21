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

## How this skill is enforced (read once)

Rules written here get skimmed, and context summaries drop them. So the parts
that matter most don't depend on me remembering them (2026-12-21, operator:
"why do I have to remind you?"):

- **Demo state + hooks.** At trigger, start the state:
  `python3 .claude/hooks/demo_state.py start --account <slug> --space <id>
  --site <vercel url> --prefix <x-> --repo <abs path> --modules <a,b>
  [--gate-arg=--commerce] [--gate-arg=--template-folder=<slug>]`, then
  `install-repo` once the repo exists (hooks, agents and an `AGENTS.md` rule
  block for Cursor). Move it with `demo_state.py phase <name>` at each phase
  change; `phase done` (or `stop`) after hand-over. While a demo is active,
  hooks put the phase, its files and the open gate FAILs into every prompt,
  re-inject this file and `checklist.md` after a context summary, refresh the
  gate in the background while building, and in phase `handover` block the
  turn from ending while the gate FAILs.
- **Agents carry the rules.** Builders are `demo-builder` agents (the block
  contract lives in the agent definition, so a brief can't drop it); the
  close-out check is a `demo-verifier` agent that built nothing.
- **The gate is the plan.** `demo_state.py gate` FAIL lines are what is left.

## Phases

**Read the phase files in full at the start of each phase, every time.**

| Phase (`demo_state.py phase …`) | Read in full |
|---|---|
| `intake` — at trigger, before the first message | `phases/1-intake.md`, `recipes.md` |
| `standup` — before touching code or the space | `phases/2-standup.md`, `reference/storyblok-api.md` |
| `build` — once the plan is agreed | `phases/3-parallel-build.md`, `rules/blocks-and-design.md`, `rules/language.md`, `rules/standard-pieces.md`, the module files |
| `closeout` → `handover` — before the hand-over message | `phases/4-close-out.md` |
| any time | `reference/guardrails.md` |

## The non-negotiables (one screen)

1. **Intake first.** Research (Gong, their live site incl. how it is
   localised, the space), then ONE round of questions with recommendations,
   operator-only asks batched in the same message, always with the modules
   multi-select from `phases/1-intake.md` step 4. Never make the operator
   list what a demo needs.
2. **The task plan is `checklist.md`**, copied line for line into
   `update_plan` at kickoff. Only the operator removes a line, in chat; a
   deadline never cuts one and lines are never offered as cuts.
3. **Readiness check, then parallel `demo-builder` agents.** Foundations
   (repo, deploy, space settings, shared wrapper, chrome, a reference block)
   in the main thread; then 3–5 builders with disjoint files, briefed with
   `agent-brief.md`. Schema pushes, preset writes and deploys stay in the
   main thread. Run the gate after each wave.
4. **Preview wired in the first five minutes** (space `domain` +
   environments to the predicted Vercel URL); tell the operator about example
   mode and the editor's location dropdown.
5. **Installing Dimensions is a code change:** router, field-level switcher
   links, link prefix, then the language gate draft + published and a
   switcher click (`rules/language.md`).
6. **Every block:** Simple tier, named Layout first, presets with their own
   element screenshot and no default, rich text, image-or-video, blank add
   renders, designed mobile-first.
7. **Verify on the surface the operator uses** (CLAUDE.md guardrail 12):
   deployed site with a cache-buster, the Visual Editor, published content.
8. **Hand-over** (`phase handover`) only with gate 0 FAIL, every CHECK line
   done, and the `demo-verifier` report. Paste both. Never list a standard
   piece as "not done".
9. After every change: commit (own paths only), push, `vercel deploy --prod`,
   verify. Customer specifics stay in local files, never in this skill.

## Building in another tool

Cursor and Cowork get no skills or hooks. `install-repo` writes the rules
and gate command into the demo repo's `AGENTS.md`; a hand-off prompt to
another tool also pastes the open checklist lines and the gate command.

## Files

- `checklist.md` — the build plan.
- `agent-brief.md` — the task brief for each `demo-builder` / `demo-verifier`.
- `demo-gate.py` — scripted gate (space + published content).
- `../../hooks/demo_state.py` — demo state, hooks, `install-repo`.
- `../../agents/demo-builder.md`, `../../agents/demo-verifier.md`.
- `recipes.md`, `phases/`, `rules/`, `modules/strata.md`, `reference/`.

When adding a lesson, prefer the strongest form that fits: a `demo-gate.py`
check (if a script can see it) > a line in `checklist.md` (if it is something
built) > a sentence in the phase or rules file where it is used. When a gate
check covers a prose rule, shorten the prose. Keep this file under ~130 lines.
