# custom-storyblok-demo — brief template for parallel agents

Agents never read this skill. Everything they must follow goes in the brief.
Fill every section; paste the rule text, don't just name the file.

```
GOAL: <one sentence: what exists when you are done>
REPO: <absolute path>   SPACE: <id>   SITE: <Vercel URL>
YOUR FILES (only these; do not edit anything else): <list>
COPY THIS REFERENCE BLOCK: <component file + schema script section>
FACTS (from the handoff, not guesses): <prospect, pages, products, copy source>

RULES (pasted from the skill):
- Component contract, Simple tier: <paste "Two tiers" Simple paragraph>
- Layout: named Layout option first in General; modifier class
  `block--layout-<value>` (double dash); default = prospect's look.
- Every field read with optional chaining; blank add (only `component` +
  `_uid`) renders an empty state, never a 500.
- Rich text for body copy; image-or-video media; help text on options;
  conditional fields via `conditional_settings` on option fields.
- Mobile-first: designed at 375, 768, 1024, 1440; no horizontal scroll.
- Assert every scripted edit matched; write generated files in lint format.
- <any rule specific to this agent's area: Strata, language, presets…>

YOU DO NOT: push schemas to Storyblok, write presets, deploy, commit with
`git add -A`. Hand back a schema spec (fields, options, help text) and the
list of files changed; the main thread pushes and deploys.

DONE MEANS: <exact checks, e.g. "lint passes; each layout value renders
on the block library page at 375 and 1440 with no overflow; screenshots
attached">
REPORT: files changed, schema spec, what you checked and how, what you
did not check.
```

Reviewer and checker agents get the opposite brief: they built nothing,
compare against the source (live site or chosen design) or run the
responsive / Visual Editor checks, and return scored findings with
measurements.
