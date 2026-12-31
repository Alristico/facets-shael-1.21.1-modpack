[Modpack Codex](ModpackCodex.md)

# Rats – Unofficial Fixed

## 2026-12-30 — Ratlantis fishing

Rats 8.3.0 bundles a Ratlantis fishing table whose three nested loot references use the obsolete field `name`. Minecraft 1.21.1 rejected the parent table because it expected `value`.

The [fishing override](../../moonlight-global-datapacks/shael-compat/data/rats/loot_table/gameplay/fishing/ratlantis.json) changes only those three keys. Static comparison verified that all child tables exist, the junk, treasure and fish weights remain 10, 5 and 85, and treasure still requires open water.

The [test run](ModpackCodex.md#test-results) cleared the Ratlantis fishing table error. Test fishing in open water in Ratlantis. Remove the override once the bundled table works independently.

## 2026-12-30 — Pirat leaves

The [Every Compat crop](EveryCompat.md) uses a [dedicated harvest table](../../moonlight-global-datapacks/shael-compat/data/shael/loot_table/crops/pirat_hedge.json) to yield one Pirat leaves block per base harvest. This leaves ordinary hedge block drops unchanged.
