# custom-storyblok-demo — build checklist

This is the build plan. At kickoff, copy every "Always built" line plus one
line per ticked module into the task plan (`update_plan`) and into the run
sheet as beats. `gate` = checked by `demo-gate.py`; `hand` = checked by hand
on the named surface (the `demo-verifier` agent does this at close-out).

**Who decides scope.** Only the operator removes a line, in chat. A deadline
changes the order and the number of agents, never the list, and never turn
lines into a question about what to cut. A vague answer ("keep some", "cut
what you need") is not a removal: reply with the lines as a multi-select and
build every line until they pick. A line that does get cut is named in the
next message. (Operator rules 2026-12-15/16: "this should always be the case
when we create a custom demo… make sure next time it's by default"; a 4-hour
build offered pieces as cuts and the operator finished them in another tool.)

## Always built

Process
- [ ] Intake sent: research done, one round of questions incl. the modules multi-select, operator asks batched — `phases/1-intake.md`
- [ ] Demo state started (`.claude/hooks/demo_state.py start …`, then `install-repo`) and phase kept current — `SKILL.md`
- [ ] Readiness check passed before agents start — `phases/3-parallel-build.md`
- [ ] Preview wired in the first five minutes: space `domain` + first environment = Vercel URL, re-read (gate) — `phases/2-standup.md`

Space and markets
- [ ] Markets = one folder per real storefront from evidence, with their localized slugs (hand) — `rules/language.md`
- [ ] Languages = agreed set; if Dimensions: the four code steps + language gate + switcher click (gate + hand) — `rules/language.md`
- [ ] Every master page has a published version in each market; storefront links stay in their storefront and match the master (gate) — `rules/language.md`
- [ ] Space set-up: Releases app installed (release preview checked in the editor), scheduling + approval workflow in the run sheet, A11Y check run once on the home, starter sample pages parked in `_starter-template` so the top level holds only the demo (hand) — `phases/2-standup.md`
- [ ] Asset library in folders from the first upload: brand → Site and brand / per page or use / Campaigns / Preset previews, plus "Unused, safe to delete"; nothing at the root or loose in a parent; upload scripts take the folder, a re-runnable sort script fixes drift (gate) — `rules/blocks-and-design.md` "Content tree"

Blocks
- [ ] Every section block has a named Layout, first field of General, 2–3 real variants that change the shape, default = the prospect's look, each designed at 375–1440 (gate) — `rules/blocks-and-design.md` "Two tiers"
- [ ] Presets for every block, each with its own element screenshot (items shot alone), none default, none named "default" (gate) — `rules/blocks-and-design.md` "Every block ships presets"
- [ ] Block library page: every block × layout × main variant under numbered dividers, `noindex`, built as soon as blocks exist and kept current; source for preset shots and the reviewer (gate) — `phases/4-close-out.md`
- [ ] AI SEO and Analytics tabs on every page content type (gate) — `rules/standard-pieces.md` "App tabs"

Standard beats
- [ ] Guided-contribution template folder: locked content type, folder restricted to it, one finished example from real content, numbered empty-state steps in the editor (gate + hand) — `rules/standard-pieces.md`
- [ ] Fake experiment on the final home: control + one arm that changes one thing near the top + one arm that is a whole different layout; sample-data results (gate + hand) — `rules/standard-pieces.md`
- [ ] Fake Ideation Room doc: body typed in the Writing Room, shared, linked, 2–3 comments (gate) — `rules/standard-pieces.md`

Commerce prospect
- [ ] Merchandising grid: pinned products with a badge, in-grid marketing tiles with position, width and dates (gate + hand) — `rules/blocks-and-design.md` "Commerce prospect"
- [ ] Product detail page from the mock catalogue (gallery, price, variants, add to bag, editable content below); product tiles link to it; commerce grid block driven by editor fields (category, sort, pins, sale only) (hand) — `phases/1-intake.md` "Commerce data"
- [ ] Shopper filter bar (category with counts, price, sale, in stock, sort) and marketing tiles inside the grid (hand) — `rules/blocks-and-design.md` "Commerce prospect"
- [ ] Cart and my-account pages in every storefront: editable labels, editorial side column, tiles between cart lines, customer variables (`{first_name}`, `{points}`…) (hand) — `rules/standard-pieces.md` "Cart and my account"

Close-out
- [ ] Clean for prospect access, built clean from the start: no empty folders, stray drafts or starter links in site config; page body offers only the demo's blocks; editor language back to the master (gate + hand) — `phases/4-close-out.md`
- [ ] Responsive pass at 375 / 768 / 1024 on every page type and overlay (hand) — `phases/4-close-out.md`
- [ ] `demo-verifier` agent report: resemblance (or chosen design) per page type, every `hand` line, Visual Editor (blank add, preset pictures on hover, tabs) — `.claude/agents/demo-verifier.md`
- [ ] `demo-gate.py` 0 FAIL; output pasted in the hand-over — `phases/4-close-out.md`
- [ ] Demo script follows the stations agreed at intake — `demo-script` skill
- [ ] `component-reuse` run — `phases/4-close-out.md`

## Modules (one line each when ticked at intake; recipes in `recipes.md`)

- [ ] Complete redesign (Claude Design → code); the verifier compares to the chosen design
- [ ] Layout redesign: `redesign` layout on every block + site-config header/footer + `home-redesign` (gate: `--layout-redesign`)
- [ ] Strata: catalogue stories, search page, "You might also like", lab with "How this request works" panels — `modules/strata.md`
- [ ] Figma file for paste-the-link / Flowmotion page generation
- [ ] Real Shopify development store (else mock catalogue)
- [ ] Flowmotion automations — `modules/strata.md` "Flowmotion set"
- [ ] App view (one content API for web, iOS, Android): read `modules/app-view.md`
- [ ] Agentic content operations: two rehearsed prompts, drafts only

## Gate

Once the demo state is started, `python3 .claude/hooks/demo_state.py gate`
runs it with the stored arguments. Direct form:

    python3 .claude/skills/custom-storyblok-demo/demo-gate.py --space <id> \
      --site https://<customer>-storyblok-demo.vercel.app/ --prefix <block-prefix> \
      --template-folder <slug> [--commerce] [--layout-redesign] [--markets fr,de] \
      [--library-slug <slug>] [--skip-layout <whole-page blocks>]
