[Modpack Codex](ModpackCodex.md) · [Ore generation](OreGeneration.md)

# Mekanism

## Oredictionificator

Keep the Oredictionificator available to players. When a mod still supplies an ore or ingot that Shael cannot safely remove, players can use the machine to convert it into a compatible variant accepted by their equipment or recipes.

Retain the [existing conversion filters](../../config/Mekanism/general.toml), including `c:ores/`, `c:ingots/` and `c:raw_materials/`. Check selectable outputs in game before hiding any candidate in JEI. Record confirmed conversions in the [ore audit](OreAudit.md).

## 2026-12-30 — Ore generation

Suppress fluorite, lead, osmium, salt, tin and uranium. Retrogen remains off.

[Generated definitions](../../kubejs/data/mekanism/neoforge/biome_modifier) follow the shared ore priority. Static checks and [fresh terrain checks](OreGeneration.md#saved-world-checks) passed in the sampled areas. Update the generator before changing these files.
