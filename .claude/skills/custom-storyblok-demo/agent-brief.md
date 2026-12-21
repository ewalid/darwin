# custom-storyblok-demo — briefs for parallel agents

Builders are `demo-builder` agents and the close-out check is a
`demo-verifier` agent (`.claude/agents/`). Their definitions carry the block
contract and the verification rules, so the brief only carries the task.
Facts come from the handoff, never guesses. Fill every field.

## Builder (`subagent_type: demo-builder`)

```
GOAL: <one sentence: what exists when you are done>
REPO: <absolute path>   SPACE: <id>   SITE: <Vercel URL>   PREFIX: <x->
YOUR FILES (only these): <list>
COPY THIS REFERENCE BLOCK: <component file + schema script section>
FACTS: <prospect, pages, products, copy source, live URLs to mirror>
AREA RULES: <only what this slice needs beyond the contract: Strata,
  language/markets, commerce grid… paste the rule text, don't name a file>
DONE MEANS: <exact checks, e.g. "each layout renders on the block library
  page at 375 and 1440 with no overflow; blank add renders">
```

## Verifier (`subagent_type: demo-verifier`)

```
ACCOUNT / SPACE / SITE / PREFIX / REPO: <values>
MODULES TICKED: <list>
PROSPECT PAGES TO COMPARE: <page type → live URL → demo URL>
CHOSEN DESIGN (if redesign module): <link>
KNOWN LIMITS: <e.g. editor not logged in in the pane>
```

The verifier returns READY / NOT READY with a table. Fix its FAIL lines in
one batch, redeploy, and run it again; never edit its findings into PASS.
