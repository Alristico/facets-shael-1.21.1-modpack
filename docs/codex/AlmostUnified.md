[Modpack Codex](ModpackCodex.md) · [Ore audit](OreAudit.md)

# Almost Unified

## 2026-12-31 — Staged configuration

Version 1.5.1 supplies a unification modifier and no new ore deposits. Shael keeps its explicit NeoForge rules. The [startup config](../../config/almostunified/startup.json) disables a second pass that could remove dimension-specific variants. The [materials config](../../config/almostunified/unification/materials.json) starts with an empty allowlist and disables automatic recipe viewer hiding, recipe rewriting and loot replacement. [Duplicate detection](../../config/almostunified/duplicates.json) excludes all recipe types during this audit.

The [December 31 launch](../ResolvedIssues.md) passed. Almost Unified rebuilt the incomplete duplicate configuration, preserved the exclusion for all recipe types and accepted it on reload. Both passes retained 59,338 recipes. For future recipe work, review each proposed tag, remove the blanket recipe exclusion only after choosing safe types and preserve the Treasure2 exemption. See [unification settings](https://docs.almostreliable.com/almostunified/config/unification.html).
