# Rules — the standard pieces every demo gets (experiment, Ideation Room, app tabs, template folder)

The list of what is always built is `../checklist.md`; this file says how.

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

## Cart and my account (commerce prospects, always built)

Cart and account pages exist in every storefront from the first build, not
on request (2026-12-16: asked for after the demo, when the prospect already
had access). Both are blocks with a Layout and presets, every label a field.
- **Cart:** lines from a mock cart in local storage (seeded with two
  products, "add to bag" on every tile and the product page, count badge in
  the header), quantity and remove, free-shipping progress, totals, a side
  column that takes editorial blocks, marketing tiles placed between lines
  by position, and a product rail below.
- **My account:** rich text and tiles accept customer variables
  (`{first_name} {last_name} {full_name} {email} {city} {points}
  {member_since} {order_count}`), listed under the field; one mock customer
  per storefront; orders, favourites and details from mock data with
  toggles; editorial blocks around them.

## Live migration beat

The script that imports a page from the prospect's current CMS writes into a
`migration/` folder by default and never overwrites a demo page. A `--write`
mode that targets the real pages is for set-up only, never run on stage
(2026-12-16: the home import would have wiped the experiment and the grid
from the demo home). Rehearse into a throwaway slug and delete it after.
