# Reference — guardrails (full text; the short list is in SKILL.md)

## Guardrails

- Tokens (Storyblok Preview, Shopify Storefront) live only in that project's
  own local `.env`, gitignored by the template itself — never in the darwin
  repo, never in any tracked file. A Storefront token is public/read-only by
  design and safe to receive in chat; nothing else is.
- **Template-specific specifics stay in local memory, never in this tracked
  file** — which starter repo the operator uses, its exact files/bugs/fixes,
  and any CMS-seeding quirks are confidential to the operator's setup. This
  skill names none of them; it reads them from `memory.md` at run time.
- **Never create a CMS space that would render blank.** If the operator's
  template needs a space pre-seeded with matching component schemas, Darwin
  cannot produce that via a raw "create space" API call — a blank space fails
  silently (renders nothing, no error). Ask the operator to create/seed it and
  wait for confirmation. (Path B is different: the Storyblok CLI legitimately
  scaffolds a seeded space for its own boilerplate — fine, it's not blank.)
  On either path, once the space exists, retrieving its Preview token IS
  Darwin's job (step 6) — don't make the operator fetch and paste it.
- The render-verification gate is the **deployed URL**, not localhost — and it
  must be a real content check (text actually present), not just a 200 or "no
  crash," because an empty space renders cleanly with zero content. Skip
  launching/verifying localhost entirely (operator preference, 2026-07-24).
  Keep verification cheap: `get_page_text`/`innerText`, never
  `read_network_requests` (inlined base64 fonts). **Prefer DOM assertions over
  screenshots** — a `querySelectorAll` check of section order, headings and
  link hrefs is cheaper, more precise, and more reliable than an image.
  Screenshots repeatedly came back blank mid-session from paint timing; treat
  one blank frame as a rendering race, not evidence of breakage, and confirm
  with a text check before chasing a non-existent bug.
- **Publish, don't just save.** Once the frontend serves published content to
  normal visitors, anything created or updated via the API sits in draft and
  is invisible on the live URL, while looking perfect in the Visual Editor
  (which reads draft). Pass the publish flag on create/update, and before
  handing over, list the folder's stories and confirm none are still
  unpublished. Duplicated stories inherit the original's published state;
  folders themselves always read as unpublished, which is normal.
- **Reference galleries can belong to a different template.** A component
  screenshot gallery shipped with a replication skill was captured from an
  older, since-abandoned starter template, so it did not reflect how this
  template's components actually render. Treat such galleries as indicative
  only — **the authoritative answer is the component source in the repo being
  built**. Reading the Vue file is what revealed that one card component
  renders its image as a full-bleed background with overlaid white text,
  which no gallery PNG would have shown.
- **Read each message for which mode is active before assuming a default.**
  The operator has, in the same session, asked to type every command
  themselves *and* asked for direct edits/commits ("do it yourself") at
  different points — don't assume one mode holds for an entire session
  (2026-07-24).
- Treat "abort" / "NO NO" as an immediate hard stop — revert whatever's
  in-progress without a clarifying question first, then ask what to do next
  (2026-07-24).
- A Shopify Storefront token can read products/collections and drive a mock
  cart, but cannot create/edit them — that needs a separate Admin API token
  (or just creating products by hand in the Shopify admin UI, which needs no
  token and is fast enough for a dozen demo products). Don't conflate the two.
- Some templates drive certain content blocks from a **live** Shopify catalog
  via a custom CMS field plugin (an editor picks real products in the Visual
  Editor). Mocking product data in code silently breaks those blocks. If the
  operator's template has such blocks (tracked in local memory), use real
  Shopify products rather than mocks. Generic caveat here; specifics in memory.
- **Building a custom field plugin: use the official CLI, never hand-inject
  it via the Management API.** Scaffold with `npx @storyblok/field-plugin
  create`, build, and deploy it — the CLI registers `body`/`compiled_body`/
  `space_ids` correctly. Writing those fields directly onto a `field_type`
  via MAPI produces a plugin that silently never renders in the editor (the
  one build's custom picker plugin burned a long session exactly this way).
  A field plugin
  also **cannot be verified headlessly** — it only renders inside the open
  editor — so debugging needs the operator's editor console, and you keep a
  datasource-backed `options` fallback ready (see the picker stand-in above)
  so a residence/room choice is never lost while the plugin is in doubt.
