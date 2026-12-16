# custom-storyblok-demo — build checklist (copy into the task plan at kickoff)

Copy every line into the task plan (`update_plan`) at kickoff, plus one line
per module ticked at intake, and into the run sheet as beats. Nothing here is
optional unless the operator removes it in chat. `gate` = checked by
`demo-gate.py`; `hand` = checked by hand on the named surface.

## Always built (operator rules, 2026-12-15/16: "this should always be the
## case when we create a custom demo… make sure next time it's by default")

- [ ] Intake sent: research done, questions answered, operator asks batched — `phases/1-intake.md`
- [ ] Readiness check passed before agents start — `phases/3-parallel-build.md`
- [ ] Preview wired: space `domain` + first environment = Vercel URL, re-read (gate) — `phases/2-standup.md`
- [ ] Languages = agreed set; if Dimensions: the four code steps + language gate + switcher click (gate + hand) — `rules/language.md`
- [ ] Every section block has a named Layout, 2–3 real variants, first field of General (gate) — `rules/blocks-and-design.md` "Two tiers"
- [ ] Presets for every block, each with its own element screenshot, none default (gate) — `rules/blocks-and-design.md` "Every block ships presets"
- [ ] Block library page: every block × layout × main variant, `noindex`, kept current (gate) — `phases/4-close-out.md` "Component library page"
- [ ] Guided-contribution template folder: locked type, finished example, numbered empty steps (gate + hand) — `rules/standard-pieces.md`
- [ ] AI SEO and Analytics tabs on every page content type (gate) — `rules/standard-pieces.md` "App tabs"
- [ ] Asset library in folders from the first upload, "Preset previews" folder (gate) — `rules/blocks-and-design.md` "Content tree"
- [ ] Space set-up: Releases app, scheduling + approval workflow in the run sheet, A11Y run once, starter parked in `_starter-template` (hand) — `phases/2-standup.md`
- [ ] Fake experiment on the final home: control + one-change arm + whole-new-layout arm, sample-data results (gate + hand) — `rules/standard-pieces.md`
- [ ] Fake Ideation Room doc: body, shared, linked, 2–3 comments (gate) — `rules/standard-pieces.md`
- [ ] Commerce prospect: merchandising grid (pins + tiles) (gate + hand) — `rules/blocks-and-design.md` "Commerce prospect"
- [ ] Commerce prospect: product detail page from the mock catalogue (gallery, price, variants, add to bag, editable content below), product tiles link to it, and a commerce grid block driven by editor fields (category, sort, pins, sale only) (hand) — `phases/1-intake.md` module "Commerce data"
- [ ] Commerce prospect: shopper filter bar on the grid (category with counts, price, sale, in stock, sort) and marketing tiles placed inside the grid (hand) — `rules/blocks-and-design.md` "Commerce prospect"
- [ ] Commerce prospect: cart and my-account pages in every storefront, editable labels, editorial side column, marketing tiles between cart lines, customer variables (`{first_name}`, `{last_name}`, `{email}`, `{points}`…) in account copy (hand) — `rules/standard-pieces.md` "Cart and my account"
- [ ] Every master page has a published version in each market, and every storefront link stays in its storefront and matches the master (gate) — `rules/language.md`
- [ ] Clean for prospect access: no empty folders, no stray drafts, no starter links in site config, page body offers only the demo's blocks, editor language back to the master (gate + hand) — `phases/4-close-out.md` "Before the prospect gets access"
- [ ] Markets = one folder per real storefront from evidence, with their localized slugs (hand) — `rules/language.md` "Markets come from evidence"
- [ ] Responsive gate at 375 / 768 / 1024 on every page type and overlay (hand) — `phases/4-close-out.md`
- [ ] Independent reviewer: resemblance (or chosen design) per page type (hand) — `phases/4-close-out.md`
- [ ] Visual Editor checked by me: blank add, presets on hover, tabs (hand) — `phases/4-close-out.md`
- [ ] `demo-gate.py` passes with 0 FAIL; output pasted in the hand-over — `phases/4-close-out.md`
- [ ] Demo script follows the stations agreed at intake — `demo-script` skill
- [ ] `component-reuse` run — `phases/4-close-out.md`

## Modules (one line each when ticked at intake; recipes in `recipes.md`)

- [ ] Complete redesign (Claude Design → code), reviewer compares to the chosen design
- [ ] Layout redesign: `redesign` layout on every block + site-config header/footer + `home-redesign` (gate: `--layout-redesign`)
- [ ] Strata: catalogue stories, search page, "You might also like", lab with "How this request works" panels — `modules/strata.md`
- [ ] Figma file for paste-the-link / Flowmotion page generation
- [ ] Real Shopify development store (else mock catalogue)
- [ ] Flowmotion automations — `modules/strata.md` "Flowmotion set"
- [ ] App view (one content API for web, iOS, Android)
- [ ] Agentic content operations: two rehearsed prompts, drafts only

## Gate command

    python3 .claude/skills/custom-storyblok-demo/demo-gate.py --space <id> \
      --site https://<customer>-storyblok-demo.vercel.app/ --prefix <block-prefix> \
      --template-folder <slug> [--commerce] [--layout-redesign] [--markets fr,de] \
      [--library-slug <slug>] [--skip-layout <whole-page blocks>]

## Details of each always-built item (original wording)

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
A vague answer ("keep some", "cut what you need") is not that call: reply
with the lines as a multi-select and build every line until they pick. Any
line that does get cut is named in the next message, never dropped silently
(2026-12-16: "keep some" was read as licence to drop the product page and
commerce grid without saying so; the operator asked "why did you skip
this?").
