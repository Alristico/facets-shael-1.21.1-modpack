[Modpack Codex](ModpackCodex.md)

# Siren Head

## 2026-12-30 — Siren Pole biomes

Siren Head 1.1.4 uses four missing Forge tags in `siren_head:has_structure/siren_pole_biomes`. Minecraft rejected the entire biome list during world creation, leaving the Siren Pole structure without a usable biome selection.

The [biome override](../../moonlight-global-datapacks/shael-compat/data/siren_head/tags/worldgen/biome/has_structure/siren_pole_biomes.json) sets `replace` to `true` so the missing references are discarded. It retains `#minecraft:is_forest` and makes these substitutions.

| Original | Replacement |
| --- | --- |
| `#forge:is_plains` | `#c:is_plains` |
| `#forge:is_desert` | `#c:is_desert` |
| `#forge:is_mountain` | `#c:is_mountain` |
| `#forge:is_coniferous` | `#c:is_tree/coniferous` |

All four replacements exist in NeoForge 21.1.269. The [test run](ModpackCodex.md#test-results) passed the loading check. Use `/locate structure siren_head:siren_pole` to find and inspect a pole in newly generated terrain.

After a Siren Head update, compare the upstream biome list with this override. Remove the override if the upstream list works on its own, so future biome additions can take effect.
