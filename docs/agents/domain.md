<!-- managed by bakefile; run `bake mc view <path>` to see what you may edit -->

# Domain Docs

How the engineering skills should consume this repo's domain documentation when exploring the codebase.

## Before exploring, read these

- **`GLOSSARY-MAP.md`** at the repo root, and every glossary it lists.
- **`docs/adr/`**: read ADRs that touch the area you're about to work in.

If a glossary doesn't exist, or `docs/adr/` holds no ADR yet, **proceed silently**. Don't flag the absence; don't suggest writing one upfront. The `/domain-modeling` skill (reached via `/grill-with-docs` and `/improve-codebase-architecture`) writes a glossary or an ADR when terms or decisions actually get resolved. `docs/adr/` always exists: bake keeps it with a `.gitkeep`.

## File structure

`GLOSSARY-MAP.md` at the root lists every glossary this repo uses, each with its path.

- **A Shared glossary**, when the map lists one (`docs/reference/SHARED-GLOSSARY.md`): terms this repo shares with other repos. bake writes it, so never edit it or add terms to it; `bake mc sync` reverts any change.
- **This repo's own glossaries**: every other entry in the map, wherever the map says they live. New terms go in one of these.

```
/
├── GLOSSARY-MAP.md                      ← where every glossary lives
├── GLOSSARY.md                          ← this repo's own terms
├── docs/adr/
│   ├── 0001-event-sourced-orders.md
│   └── 0002-postgres-for-write-model.md
└── src/
```

## Use the glossary's vocabulary

When your output names a domain concept (in an issue title, a refactor proposal, a hypothesis, a test name), use the term as defined in the glossaries `GLOSSARY-MAP.md` lists. Don't drift to synonyms a glossary explicitly avoids.

If the concept you need isn't in any of them yet, that's a signal: either you're inventing language the project doesn't use (reconsider) or there's a real gap (note it for `/domain-modeling`, which adds it to this repo's own glossary, never to a Shared glossary).

## Flag ADR conflicts

If your output contradicts an existing ADR, surface it explicitly rather than silently overriding:

> _Contradicts ADR-0007 (event-sourced orders), but worth reopening because…_
