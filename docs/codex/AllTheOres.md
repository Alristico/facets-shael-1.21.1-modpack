[Modpack Codex](ModpackCodex.md) · [Ore generation](OreGeneration.md)

# AllTheOres

## Fluorite mining yields

The [Lens of the Miner](ActuallyAdditions.md) now produces AllTheOres fluorite ore. To retain Mekanism’s yield, the [five block loot tables](../../kubejs/data/alltheores/loot_table/blocks) roll 2–4 AllTheOres gems before Fortune for stone, deepslate, Nether, End and Other ores. This also raises the average unenchanted yield from naturally generated ore from one to three gems.

Static comparison confirmed that the gem drop functions match Mekanism. Silk Touch still returns the original block variant. Explosion decay, world generation and machine recipes are unchanged. In-game verification is tracked in Issue 12.

## 2026-12-30 — Ore generation

Shael adjusts ten vein sizes. The seven other materials keep their defaults. Placement heights, counts, host blocks and raw block rules come from Shael’s installed AllTheOres 3.2.0.

[Generated definitions](../../kubejs/data/alltheores/worldgen/configured_feature) follow the shared ore priority. Static checks and [fresh terrain checks](OreGeneration.md#saved-world-checks) passed in the sampled areas. Update the generator before changing these files.
