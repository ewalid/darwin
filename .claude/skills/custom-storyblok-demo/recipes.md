# custom-storyblok-demo — recipes for intake modules

Short procedures for the optional modules the intake offers, plus the
localisation check the intake always runs. The main SKILL.md keeps the
gates and defaults; each recipe here says what to build, what the operator
must do, and how to check it. Real prospect and demo names stay out of this
file (local registry and memory only).

## Localisation check (always, during intake research)

Decide the locale model from evidence on the prospect's live site, not from
the starter's defaults. (2026-12-15: a retail build kept the starter's
languages without checking the prospect, and every translated page returned
a 500 error, found on demo day.)

Look at:
- `<link rel="alternate" hreflang>` tags on the home and one product page:
  which locales exist, and whether each points at the same path or a
  different one.
- URL shape: path prefix (`/fr/`), subdomain (`fr.`), or a separate country
  domain (`.fr`, `.de`).
- Translated slugs: is the French product page `/fr/produit/…` or
  `/fr/product/…`?
- What changes between markets: only the wording (same pages, same order),
  or also the content (different campaigns, ranges, prices, currency,
  legal pages, delivery promises)?
- The language/country switcher: does it keep you on the same page, or send
  you to the market's home?
- How much the other markets matter (discovery call: share of revenue,
  plans).

Rule of thumb:
- Same pages, translated wording → **field-level translation** (one tree,
  `translatable` fields, AI translation beat).
- Different content per market → **market folders** (one folder per
  market, Dimensions-style).
- Both → folders per market AND field translation inside them; build the
  router for both axes anyway (SKILL.md, Locale model).

Then, on day 1, test the chosen paths on the PUBLISHED site with the preview
token (`?language=xx` and `<lang>/<slug>`), and keep only the languages the
intake agreed. Unused starter languages are removed or kept on purpose,
never left by accident.

## Strata (search, suggested products, lab)

Follow SKILL.md "Governed-knowledge demos with Strata" and "Strata for
commerce". Intake checklist:
- Operator: request Strata activation for the space (preview: about one
  Strata space per org).
- Products held in JSON or a commerce platform become one published story
  per product in a locked catalogue folder; reindex in Settings → Strata
  after creating them (the index otherwise refreshes daily).
- Default set: search page behind the header search box, "You might also
  like" on the detail page, a lab page with three tabs (keyword vs Strata,
  suggested products, shop this page), each result with a "How this request
  works" panel.
- Example queries come from what the catalogue really stocks; log ten test
  queries with their expected top result before rehearsal.

## Figma → page (paste the link in Claude, or Flowmotion)

Goal: the operator shows a designer's Figma frame becoming a Storyblok page,
either by pasting the Figma link into Claude (Figma MCP + Storyblok MCP), or
by running the Flowmotion AI page generator (SKILL.md, Flowmotion set, F4).

Build:
- Load the Figma skills first (`/figma-use` before any `use_figma` call;
  `storyblok:storyblok-implement-figma` for the Figma → blocks side).
- Create ONE Figma file in the operator's drafts (ask first: it is created in
  their account), named "<Prospect> — campaign page (demo)".
- One desktop frame (1440) for a page the demo does not have yet (e.g. a
  campaign landing page), drawn from the demo's own blocks in the prospect's
  brand: hero, product rail, banner, text. Name every layer after the block
  and field it maps to ("ml-hero-slide / title"), so the mapping is
  readable on screen.
- Use real prospect imagery and copy, plus **one deliberately unsourced
  claim** (a statistic) for the compliance moment in the Flowmotion path.
- Do not build the page itself: that is the live beat. Verify the mechanism
  once on a throwaway story, then delete it.

Run sheet: (a) paste the link in Claude with a one-line prompt that names the
folder and says "draft, don't publish"; (b) trigger the Flowmotion request
form and pick the frame. Both end with the draft opened in the Visual Editor.

## Fake Shopify store (commerce prospects)

Default is the mock catalogue (the prospect's public products in Storefront
API format, served by the demo's own API routes): no account, no tokens,
same shape as Shopify. Offer a real store only when discovery says Shopify
matters to them (replatforming to Shopify, a Shopify question in the room).

Real store:
- Ask the operator to create a Shopify development store (Partner account or
  a dev store) and install a custom app with Storefront API read scopes; the
  operator creates it and pastes nothing in chat: tokens go into the demo
  `.env` and Vercel env only.
- Products: 20–40 of the prospect's public products, created through the
  Admin API (a separate token from the Storefront one) or imported as a CSV
  in the Shopify admin. Collections named like the prospect's.
- Point the demo's catalogue adapter at the store instead of the mock JSON;
  the editor pickers (datasources synced from collections) stay the same.
- Say in the demo that it is a demo store with their public products.

## Complete redesign (instead of mirroring)

Goal: show the prospect a site that could be theirs after a replatform,
not a copy of today's. Claude Design designs, Claude Code builds.
- Claude Design now lives inside Claude (a Design artifact via the
  artifacts guide, intent "design"); standalone claude.ai/design closed in
  Dec 2026, so do not send the operator there.
- Inputs: their real logo, colours, typography, photography and content,
  plus what discovery asked for. No invented claims, offers or prices.
- Generate 2–3 directions for the home (desktop and phone); the operator
  picks one (design direction is their call). Then the other page types in
  the chosen direction.
- Code it as the demo's blocks with the normal contract (layouts, Style /
  Visibility tabs, presets, responsive gate). The resemblance gate becomes
  "matches the chosen design": the independent reviewer compares the build
  to the Claude Design frames at 1440 and 375.

## Layout redesign (next to a mirror build)

Goal: in a mirror build, show what a redesign of their home would look like
with the same blocks and the same content, so "redesign" reads as a layout
choice, not a rebuild.
- Design one "Redesign" direction with Claude Design from their brand.
- Add a **Redesign** value to every section block's Layout field (hero,
  rails, banners, tiles, posts, SEO text, header if useful), coded as a
  `block--layout-redesign` modifier, designed at 375–1440, with presets and
  picker screenshots like every other layout.
- **The site chrome too:** the header and footer live in site-config, so
  give their blocks (strip, menu, header bar, footer columns) a Redesign
  layout as well, plus a page-level **Site chrome** option (Default /
  Redesign) that the layout reads, so only pages set to Redesign show the
  redesigned header and footer. A home in a new layout under the old header
  is not a redesign.
- Create a `home-redesign` story: a copy of the final home with every
  block switched to its Redesign layout and Site chrome = Redesign (no
  content changes). Publish it, `noindex`.
- Show it side by side with the home, and optionally as an experiment arm
  ("redesign vs current").
- Add every Redesign layout, header and footer included, to the block
  library page, and check the redesigned header's phone menu at 375.

## Agentic content operations

- Two rehearsed prompts: one read (list the blocks and what they are for),
  one write (create a draft story from the template in a named folder, with
  one named block, "don't publish").
- Run both once before the call, then delete the draft so the beat works in
  the room.
- Never let the agent publish during a demo.
