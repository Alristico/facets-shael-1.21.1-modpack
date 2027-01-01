[Modpack Codex](ModpackCodex.md) · [Ore generation](OreGeneration.md)

# Treasure2

## 2027-01-01 — When Dungeons Arise protection

Experiment World 6 had 9,077 fully generated Overworld chunks at inspection. All 99 saved Treasure2 starts (40 in full chunks) matched their grids and cleared the eight-chunk buffer. The model placed 15 candidate rolls inside protected areas in full chunks. None produced a Treasure2 start. No Treasure2 piece intersected a When Dungeons Arise piece in full terrain. The original Coliseum and Sanctuary coordinates were outside this world's major placement grid.

All six Treasure2 placement sets exclude starts within eight chunks along both horizontal axes of a `dungeons_arise:major_structures` candidate. The restriction is one-way. It covers the Coliseum and Kisegi Sanctuary, but leaves the minor and Seven Seas sets alone. It checks possible starts before biome selection, so it can reserve space even when no structure generates. Large structures can still extend beyond the buffer.

The tables below describe the placement grids before exclusions. With the global factor at 1.5, the test seed model excluded 2,238 of 45,843 Treasure2 candidates in a 2,048 × 2,048 chunk square. With the global factor at 1.4 and When Dungeons Arise held at 1.5, it excluded 2,263 of 46,020. Five Treasure2 sets use custom factors and only aquatic ruins inherit the global value. See [Issue 19](../Issues.md#19-when-dungeons-arise-placement) for the fresh terrain check.

## Current structure generation

Treasure2 5.2.2 has 11 enabled structures across six placement sets. Shael keeps surface treasure in the [original land set](../../kubejs/data/treasure2/worldgen/structure_set/terranean_treasures_set.json) and gives [ruins, dungeons and wither trees](../../kubejs/data/shael/worldgen/structure_set) independent placement grids. The [Sparse Structures configuration](../../config/sparsestructures.json5) sets separate factors for those four sets and wishing wells. Aquatic ruins inherit the global factor of 1.4.

| Treasure2 structure ID | Effective spacing | Approximate density |
|---|---:|---:|
| `treasure2:dungeon/general` | 32 chunks | 1 per 1,024 chunks |
| `treasure2:ruins/ruins` | 24 chunks | 1 per 1,152 chunks |
| `treasure2:ruins/desert/ruins` | 24 chunks | 1 per 1,152 chunks |
| `treasure2:surface/general` | 12 chunks | 1 per 192 chunks |
| `treasure2:surface/temperate` | 12 chunks | 1 per 576 chunks |
| `treasure2:wither_tree/wither_tree` | 40 chunks | 1 per 1,600 chunks |
| `treasure2:ruins/aquatic/ruins` | 56 chunks | 1 per 3,136 chunks |
| `treasure2:well/wishing_well` | 53 chunks | 1 per 11,236 chunks |
| `treasure2:well/desert/wishing_well` | 53 chunks | 1 per 11,236 chunks |
| `treasure2:well/forest/wishing_well` | 53 chunks | 1 per 11,236 chunks |
| `treasure2:well/jungle/wishing_well` | 53 chunks | 1 per 11,236 chunks |

### Combined structure set densities

| Structure set ID | Effective spacing | Approximate density |
|---|---:|---:|
| `treasure2:terranean_treasures_set` | 12 chunks | 1 per 144 chunks |
| `shael:treasure2_ruins` | 24 chunks | 1 per 576 chunks |
| `shael:treasure2_dungeons` | 32 chunks | 1 per 1,024 chunks |
| `shael:treasure2_wither_trees` | 40 chunks | 1 per 1,600 chunks |
| `treasure2:wishing_well_set` | 53 chunks | 1 per 2,809 chunks |
| `treasure2:aquatic_treasures_set` | 56 chunks | 1 per 3,136 chunks |

Each set has one candidate location per square of the listed spacing. Structures in the same set share those locations. The first table estimates how often each structure is selected first, based on its relative weight. Biome restrictions, terrain, placement retries and internal probability checks affect how many structures and chests actually generate.

## 2026-12-31 — Dungeon boss chests

The [Dungeons2 processor overrides](Dungeons2.md) bypass Treasure2 chest creation in classic boss rooms. Treasure2 structure placement, wishing wells and gem requirements remain unchanged.

## 2026-12-31 — Separate gemstones

Removed the two ore suppressions and both alternate key recipes introduced on December 30. The generator no longer creates them. Treasure2 and AllTheOres can both generate ruby and sapphire in new chunks. Existing chunks retain their previous distribution.

Treasure2 rubies qualify for rare wishes and sapphires for epic wishes. Keep the original item requirements for both wells and keys because farmable gems can be converted into AllTheOres gems. No well tags or loot tables were changed.

The [Overworld sample](OreGeneration.md#saved-world-checks) confirmed both ore families. Key crafting and wishing well tests remain in [Issue 4](../Issues.md#4-check-loot-and-special-uses).
