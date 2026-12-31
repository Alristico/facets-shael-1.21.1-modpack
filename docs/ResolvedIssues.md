# Resolved issues

[Open issues](Issues.md)

## 1. Verify the new mods (complete)

- [x] Verify [Almost Unified](codex/AlmostUnified.md) and [AU: Immersive Engineering](codex/AlmostUnifiedIE.md) loaded. The December 31 log lists both plugins. Almost Unified rebuilt the incomplete duplicate config and accepted it on reload.
- [x] Verify the [configuration](../config/almostunified) selects no material groups and disables automatic world generation changes, recipe rewriting, duplicate removal, loot replacement and JEI hiding. Both recipe passes retained 59,338 recipes.
- [x] Check Overworld generation. The December 31 sample of 743 full chunk palettes contained all 17 AllTheOres materials, both Treasure2 gemstones and none of the 39 suppressed block IDs. Immersive Engineering recorded 53 mineral deposits.
- [x] Verify dimension-specific ores. Across 1,657 full Nether chunks and 2,265 full End chunks, each dimension contained its 16 AllTheOres variants and none of the 39 suppressed blocks. Salt targets sand and has no dedicated Nether or End variant. See the [saved-world checks](codex/OreGeneration.md#saved-world-checks).

## 2. Startup and resource loading

- [x] Runelic loaded successfully on relaunch with the generated configuration. Fresh installation testing remains open.
- [x] The [December 30 tests](codex/ModpackCodex.md#test-results) cleared the Siren Pole biome tag, Animus ritual map, Ratlantis fishing table, Pirat hedge recipe and rabbit food tag errors. JEI registered all 13 expected imperfect rituals.
- [x] The three missing NeoVitae sound warnings and two Animus model errors cleared after correcting resource priority. [Gameplay checks](Issues.md#7-gameplay-checks-after-loading-fixes) remain open.
