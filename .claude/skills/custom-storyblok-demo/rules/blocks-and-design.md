# Rules — blocks, design, surfaces (read before writing any block, and paste the relevant part into agent briefs)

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
    the section's shot; the operator asked for "real images like on an earlier
    demo space", which used element screenshots.)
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

- **Migrated media: check each file against its slot.** After importing the
  prospect's media, open every video and image slot at 375 and 1440 and read
  the file's own size: a portrait mobile file on the desktop hero looks like
  low quality, not like a wrong file (2026-12-16: the operator asked for a
  "high-quality download" when the desktop hero was playing the 760×1140
  mobile file).
