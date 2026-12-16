# Module — Strata (governed knowledge, commerce search)

See also `../recipes.md` § Strata.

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

## Empty answers

Strata can answer with no hits for a while after a burst of publishes (it
re-indexes on publish). The server route retries once after ~700 ms when it
gets zero hits, and the lab shows "No products found" only after that
(2026-12-16: every suggestion came back empty right after a bulk clean-up).
Do bulk publishing before rehearsing Strata, not between rehearsal and demo.
