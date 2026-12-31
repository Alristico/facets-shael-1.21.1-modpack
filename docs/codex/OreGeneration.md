[Modpack Codex](ModpackCodex.md)

# Ore generation

## Saved world checks

[Ore generation verification](../ResolvedIssues.md) passed in the New World save. The Overworld sample covered 743 full chunk palettes, all 17 preferred materials and both Treasure2 gems. Immersive Engineering recorded 53 mineral deposits.

The Nether and End checks decoded saved block states to confirm that ores were placed. Both dimensions contained all 16 respective AllTheOres variants. Salt replaces sand and has no dedicated dimension variant. No blocks from the 39 suppressed IDs appeared in either sample.

| Dimension | Full chunks | Additional ores confirmed |
|---|---:|---|
| Nether | 1,657 | Benitoite and vibranium |
| End | 2,265 | Anglesite and unobtainium |

These checks establish presence in sampled terrain. They do not measure expected yields or rule out structure placements elsewhere.

## 2026-12-30 — Provider selection

Shael uses the priority order below to resolve overlapping ore sources. Vanilla keeps its ores. AllTheOres supplies all 17 reviewed materials. Other single-source ores and dimension-specific variants keep their generators.

Priority from highest to lowest is minecraft → alltheores → allthemodium → kubejs → mekanism → modern_industrialization → occultism → industrialforegoing → pneumaticcraft → biggerreactors → ae2 → enderio → utilitarian → actuallyadditions. A provider must have a matching generation feature. Unranked ties require review.

The [generator](../../tools/shael_ores.py) reads only Shael JARs. KubeJS loads the resulting JSON. [NeoForge biome modifiers](https://docs.neoforged.net/docs/1.21.1/worldgen/biomemodifier/) disable dedicated duplicates and remove individual features from shared lists. [Almost Unified](https://docs.almostreliable.com/almostunified/features/world_gen.html) is an alternative for standard ores but does not cover custom deposits. No additional mod is required.

## Vein sizes

| Size parameter | Materials |
| --- | --- |
| 6 | Cinnabar, iridium, nickel, platinum |
| 12 | Lead |
| 16 | Osmium, silver, zinc |
| 18 | Tin, uranium |
| Mod default | Aluminum, fluorite, peridot, ruby, salt, sapphire, sulfur |

## Mod records

- [AllTheOres](AllTheOres.md) — Shael adjusts ten vein sizes. The seven other materials keep their defaults. Placement heights, counts, host blocks and raw block rules come from Shael’s installed AllTheOres 3.2.0.
- [Mekanism](Mekanism.md) — Suppress fluorite, lead, osmium, salt, tin and uranium. Retrogen remains off.
- [Immersive Engineering](ImmersiveEngineering.md) — Suppress bauxite, both nickel features, lead, silver and uranium. Preserve excavator mineral veins. Shael uses biome modifiers for consistency.
- [Extreme Reactors](ExtremeReactors.md) — Suppress both yellorite features in favor of AllTheOres uranium. Preserve anglesite and benitoite.
- [Ice and Fire](IceAndFire.md) — Suppress silver and sapphire. Leave structures and other features intact.
- [XyCraft World](XyCraftWorld.md) — Suppress aluminum. Preserve Kivi and all Xychorium colors.
- [Create](Create.md) — Suppress dedicated zinc generation to enforce the requested priority. Preserve striated terrain. This is an additional Shael rule.
- [Silent Gems](SilentGems.md) — Remove only Overworld peridot, ruby, sapphire and silver features from the shared list. Preserve other gems and glowroses.
- [Treasure2](Treasure2.md) — Preserve native ruby and sapphire generation alongside AllTheOres. Only Treasure2 gems qualify for its corresponding keys and well offerings.

## Maintenance and testing

Run `python -B tools/shael_ores.py` from the instance root to compare all 29 outputs with the current rules. After adding or updating mods, inspect ore tags, custom deposits and biome modifiers. Update the provider groups and run with `--write` after reviewing the [managed paths](../../tools/shael_ore_files.json). Selection happens during generation of these files. Newly installed mods require an audit. Changes to these shared configured features can affect other dimensions that reference them.

Static checks and the [saved world checks](#saved-world-checks) passed. Both Treasure2 keys still need crafting tests. Existing chunks are unchanged. This does not unify general recipe outputs or loot.
