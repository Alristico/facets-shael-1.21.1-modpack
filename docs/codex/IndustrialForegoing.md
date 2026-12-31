[Modpack Codex](ModpackCodex.md) · [Ore generation](OreGeneration.md)

# Industrial Foregoing

Seven of 43 Laser Drill recipe definitions use shared ore tags for unified materials. The [overrides](../../kubejs/data/industrialforegoing/recipe/laser_drill_ore/ores) return one AllTheOres ore block for cinnabar, fluorite, peridot, ruby, sapphire and sulfur. The existing yellorite roll returns one AllTheOres uranium ore, consistent with the [Void Miner](EnvironmentalTech.md). Ruby and sapphire cannot select Treasure2 blocks through these recipes.

Static comparison verified that the original tag conditions, lenses, dimension filters, biome restrictions, depth ranges and weights remain intact. No raw material outputs or power settings changed. Check JEI and the Ore Laser Base with the relevant lenses. For example, fluorite uses a light gray lens and retains weight 6 at depths 15–30 and weight 1 at depths 0–255, excluding the End.
