[Modpack Codex](ModpackCodex.md) · [Ore generation](OreGeneration.md)

# Mekanism

## 2027-01-01 — Osmium equipment salvage

[Apothic Compats](ApothicCompats.md) now targets AllTheOres osmium ingots for both Mekanism Tools salvage recipes. Verify the Salvaging Table separately from Almost Unified's industrial outputs.

## Combiner

Of 84 installed Combiner recipes, 12 returned competing ore blocks. The [Mekanism overrides](../../kubejs/data/mekanism/recipe/processing) and [XyCraft Machines aluminum overrides](XyCraftMachines.md) change only the output ID. Each uses one normal cobblestone or one cobbled deepslate from the original tags and returns one matching AllTheOres block. Vanilla outputs remain unchanged.

| Material | Input per block | Providers in the shared item tag |
|---|---|---|
| Osmium, tin | 8 raw | AllTheOres, Mekanism |
| Lead | 8 raw | AllTheOres, Immersive Engineering, Mekanism |
| Uranium | 8 raw | AllTheOres, Extreme Reactors (raw yellorium), Immersive Engineering, Mekanism |
| Aluminum | 8 raw | AllTheOres, Immersive Engineering, XyCraft World |
| Fluorite | 14 dust | AllTheOres, Mekanism |

The tags accept a stack from any listed provider. The Combiner has one main input slot, so test each provider separately. Static comparison verified all 12 overrides against the installed recipes and matched their output IDs to AllTheOres blockstates and loot tables. On December 31, JEI registered the Combiner category at 13:49 and the player confirmed the ore recipe listings. Actual machine checks are deferred to playtesting under Issue 13.

## Oredictionificator

Keep the Oredictionificator available to players. When a mod still supplies an ore or ingot that Shael cannot safely remove, players can use the machine to convert it into a compatible variant accepted by their equipment or recipes.

Retain the [existing conversion filters](../../config/Mekanism/general.toml), including `c:ores/`, `c:ingots/` and `c:raw_materials/`. Check selectable outputs in game before hiding any candidate in JEI. Record confirmed conversions in the [ore audit](OreAudit.md).

## 2026-12-30 — Ore generation

Suppress fluorite, lead, osmium, salt, tin and uranium. Retrogen remains off.

[Generated definitions](../../kubejs/data/mekanism/neoforge/biome_modifier) follow the shared ore priority. Static checks and [fresh terrain checks](OreGeneration.md#saved-world-checks) passed in the sampled areas. Update the generator before changing these files.
