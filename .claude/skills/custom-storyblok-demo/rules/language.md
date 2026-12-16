# Rules — languages, Dimensions, translation (read before any locale or routing work)

**Markets come from evidence, one per real storefront**
- List the prospect's real storefronts before modelling anything: hreflang
  tags, locale prefixes in their URLs, the channel/site list of their current
  CMS. Each storefront is a market folder (its own slugs, nav, site-config,
  linked to the master as an alternate). Never add a market as a demo device
  ("Belgium shows two languages in one market") without evidence it exists,
  and never fold a real storefront into a field-level translation of
  another. If you want to show a pattern they don't have yet (a two-language
  market), present it as the "add a market" beat, labelled as such.
- If their asks mention localized URLs, SEO-safe URLs or redirects, carry
  their real localized slugs over (`/de/schmuck`, `/fr/bijoux`). That is in
  scope from the first plan, never an optional extra.
- (2026-12-16: built "NL master + an invented Belgium folder" while their five
  storefronts sat as field translations; the operator asked "why only nl and
  be? where is uk? france?" and "did they ask for translated slugs?". They
  had, twice.)

**Language**
- Lock the locale model at kickoff and finish it. If an AI-translation beat is
  plausible, keep the languages in the space and mark copy fields
  `translatable` from day one — languages removed "for simplicity" had to be
  re-added and 180 fields flipped the night before a demo.
- Do not pre-fill translations, and do not pre-build the page a live beat
  will create (AI page generation, live translation). Those are the operator's
  moves in the room; a pre-made copy spoils the beat and leaves the same page
  twice in the tree. Prepare the brief/prompt instead, and verify the
  mechanism on a throwaway you remove afterwards (2026-10-06).
- **Installing Dimensions (or creating market folders) is a code change, not
  only a space setting.** The task that installs it also, in the same step:
  1. makes the router read `<lang>/<market>/<page>` as "the `<lang>`
     translation of `<market>/<page>`" (and `<market>/<page>` as the
     default language), honouring `_storyblok_lang`;
  2. makes the field-level language switcher build its links as
     `/<lang>/<market>/<page>` on folder pages (never `/<lang>/<page>`,
     never `/<market>/<lang>/…`), and keep the current page;
  3. strips the language prefix Storyblok already adds to resolved links
     (no `/de/de/fr`) and derives market and language lists from the space,
     not a hardcoded array;
  4. re-runs the language gate below, draft AND published, and clicks the
     switcher once per language on one folder page in the deployed site.
  The task is not done until step 4 passes. (Operator, 2026-12-16: "it often
  happens that after installing Dimensions you forget to make the code
  changes … the language switcher (field level) … gets you a 404". Third
  report after 2026-10-06 and 2026-12-03, so it is tied to the install now.)
- **Market folders AND field-level translation in one space** (Dimensions
  folders `fr/ de/ es/` whose pages also get translated field by field): the
  Visual Editor previews a translation as `<lang>/<full_slug>`, e.g.
  `de/fr/landing-pages/x`. A router that reads the first segment only as a
  market folder looks for `de/fr/...` and 404s. Read a language code followed
  by a market folder as "translation of that page", honour `_storyblok_lang`,
  and strip the `de/` that Storyblok already adds to resolved links, or nav
  links come out as `/de/de/fr` (2026-10-06).
- **A Dimensions clone keeps its internal links pointing at the master's
  stories.** "Clone and translate with AI" translates the text, but every
  story link still holds the master's uuid, so a cloned German page links
  back into the Dutch storefront. Resolve story links to the alternate in the
  current folder (same `group_id`, built once from a cdn stories listing)
  before falling back to the linked story's own slug. Check it on one AI
  clone: every chip and button stays in that storefront (2026-12-16).
- **On a master page, the editor's language menu previews field
  translations, not the storefront.** With one folder per storefront AND
  space languages kept for AI translation, picking Deutsch on `nl/home`
  previews `de/nl/home`: the master's German fields, a second German version
  next to `de/home`. Show it inside that storefront's header and footer
  (load `<lang>/site-config`), and print an editor-only line saying the live
  German page is the `de/` story, opened from the Dimensions tab. Never
  leave Dutch chrome around German body text (2026-12-16).
- Field-level translation needs `use_translated_stories` **off** (on: both
  `?language=` and `<lang>/<slug>` 404). Not universal: on 2026-12-08 a space
  with it ON served `?language=` on folder stories with 200. Test the CDN
  call with the preview token instead of assuming either way. Internal links must carry the
  language prefix; brand/folder roots derived from `full_slug` must strip it.
