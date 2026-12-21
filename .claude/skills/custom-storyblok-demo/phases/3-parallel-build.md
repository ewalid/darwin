# Phase 3 — Parallel build (read once the plan is agreed)

Part of `custom-storyblok-demo`. Builders are `demo-builder` agents (the block contract is in their definition); brief them with `../agent-brief.md`.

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
Builders are `demo-builder` agents. Run the independent checks (resemblance,
responsive, Visual Editor, every `hand` checklist line) as a `demo-verifier`
agent that built nothing, after each wave that finishes a page type and at
close-out. Run `demo_state.py gate` after every wave.

**4. Keep the single writers with the main thread:** Storyblok schema
pushes, preset writes and deploys. Agents hand back schema specs; the main
thread pushes them one at a time (parallel pushes overwrite each other's
fields). Commit when agents finish (see "Parallel builder agents").
