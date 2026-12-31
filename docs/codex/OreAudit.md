[Modpack Codex](ModpackCodex.md) · [Generation rules](OreGeneration.md)

# Ore and JEI audit

## 2026-12-31

The 18 dedicated biome modifier overrides and four feature removals affect 39 block IDs. The 20 direct drop IDs are listed separately. All remain visible. Nothing was unregistered. Treasure2 is exempt.

The installed [Mekanism filters](../../config/Mekanism/general.toml) allow ore and raw material tags. The table lists candidate Oredictionificator paths shared with AllTheOres, including nested tags. Confirm output selection in game. Other evidence includes Mekanism combining, Actually Additions mining lenses, Create zinc in village structures, and XyCraft Machines combining. The tag path alone warrants retaining an entry pending a runtime test.

Static review covered installed data definitions, structure palettes, recipes, loot, tags and pack scripts. Dynamic trades, code-driven abilities and actual machine outputs have not been exhaustively tested. One Botany Pots structure failed its gzip checksum. Four MineColonies and Twilight Forest files had trailing data after the gzip stream. [Runtime verification](../Issues.md#8-structure-file-checks) remains open. Their decompressed payloads had no matching IDs. No blanket tag removal or new suppression is authorized by this audit.

## Machine output review

After applying the KubeJS replacements, a scan of common JSON recipe output fields found only one of the 39 suppressed block IDs as a direct result. Four salt dust in a square still craft one `mekanism:block_salt`. The [Excavator](ImmersiveEngineering.md#excavator) and [Laser Drill](IndustrialForegoing.md) now have explicit outputs for reviewed ore rolls. [XyCraft Machines](XyCraftMachines.md) produces no competing ore blocks in its own recipe types.

This check excludes runtime-generated outputs and player-selected tag conversions. Keep the Oredictionificator available and retain JEI entries until the conversion, loot and special-use checks are complete.

## Suppressed blocks

| Registry ID | Reason to retain in JEI |
|---|---|
| `mekanism:lead_ore` | Shared conversion tag c:ores/lead |
| `mekanism:deepslate_lead_ore` | Shared conversion tag c:ores/lead |
| `mekanism:osmium_ore` | Shared conversion tag c:ores/osmium |
| `mekanism:deepslate_osmium_ore` | Shared conversion tag c:ores/osmium |
| `mekanism:tin_ore` | Shared conversion tag c:ores/tin |
| `mekanism:deepslate_tin_ore` | Shared conversion tag c:ores/tin |
| `mekanism:uranium_ore` | Shared conversion tag c:ores/uranium |
| `mekanism:deepslate_uranium_ore` | Shared conversion tag c:ores/uranium |
| `mekanism:fluorite_ore` | Shared conversion tag c:ores/fluorite |
| `mekanism:deepslate_fluorite_ore` | Shared conversion tag c:ores/fluorite |
| `create:zinc_ore` | Shared conversion tag c:ores/zinc |
| `create:deepslate_zinc_ore` | Shared conversion tag c:ores/zinc |
| `immersiveengineering:ore_aluminum` | Shared conversion tag c:ores/aluminum |
| `immersiveengineering:deepslate_ore_aluminum` | Shared conversion tag c:ores/aluminum |
| `immersiveengineering:ore_lead` | Shared conversion tag c:ores/lead |
| `immersiveengineering:deepslate_ore_lead` | Shared conversion tag c:ores/lead |
| `immersiveengineering:ore_nickel` | Shared conversion tag c:ores/nickel |
| `immersiveengineering:deepslate_ore_nickel` | Shared conversion tag c:ores/nickel |
| `immersiveengineering:ore_silver` | Shared conversion tag c:ores/silver |
| `immersiveengineering:deepslate_ore_silver` | Shared conversion tag c:ores/silver |
| `immersiveengineering:ore_uranium` | Shared conversion tag c:ores/uranium |
| `immersiveengineering:deepslate_ore_uranium` | Shared conversion tag c:ores/uranium |
| `bigreactors:yellorite_ore` | Shared conversion tag c:ores/uranium |
| `bigreactors:deepslate_yellorite_ore` | Shared conversion tag c:ores/uranium |
| `silentgems:ruby_ore` | Shared conversion tag c:ores/ruby |
| `silentgems:deepslate_ruby_ore` | Shared conversion tag c:ores/ruby |
| `silentgems:sapphire_ore` | Shared conversion tag c:ores/sapphire |
| `silentgems:deepslate_sapphire_ore` | Shared conversion tag c:ores/sapphire |
| `silentgems:silver_ore` | Shared conversion tag c:ores/silver |
| `silentgems:deepslate_silver_ore` | Shared conversion tag c:ores/silver |
| `silentgems:peridot_ore` | Shared conversion tag c:ores/peridot |
| `silentgems:deepslate_peridot_ore` | Shared conversion tag c:ores/peridot |
| `iceandfire:silver_ore` | Shared conversion tag c:ores/silver |
| `iceandfire:deepslate_silver_ore` | Shared conversion tag c:ores/silver |
| `iceandfire:sapphire_ore` | Shared conversion tag c:ores/sapphire |
| `xycraft_world:aluminum_ore_stone` | Shared conversion tag c:ores/aluminum |
| `xycraft_world:aluminum_ore_deepslate` | Shared conversion tag c:ores/aluminum |
| `xycraft_world:aluminum_ore_kivi` | Shared conversion tag c:ores/aluminum |
| `mekanism:block_salt` | Craftable salt storage block |

## Direct products

| Registry ID | Reason to retain in JEI |
|---|---|
| `bigreactors:raw_yellorium` | Shared conversion tag c:raw_materials/uranium |
| `create:raw_zinc` | Shared conversion tag c:raw_materials/zinc |
| `iceandfire:raw_silver` | Shared conversion tag c:raw_materials/silver |
| `iceandfire:sapphire_gem` | Ice dragon cave loot |
| `immersiveengineering:raw_aluminum` | Shared conversion tag c:raw_materials/aluminum |
| `immersiveengineering:raw_lead` | Shared conversion tag c:raw_materials/lead |
| `immersiveengineering:raw_nickel` | Shared conversion tag c:raw_materials/nickel |
| `immersiveengineering:raw_silver` | Shared conversion tag c:raw_materials/silver |
| `immersiveengineering:raw_uranium` | Shared conversion tag c:raw_materials/uranium |
| `mekanism:fluorite_gem` | Mekanism fluorite ore drops and processing |
| `mekanism:raw_lead` | Shared conversion tag c:raw_materials/lead |
| `mekanism:raw_osmium` | Shared conversion tag c:raw_materials/osmium |
| `mekanism:raw_tin` | Shared conversion tag c:raw_materials/tin |
| `mekanism:raw_uranium` | Shared conversion tag c:raw_materials/uranium |
| `mekanism:salt` | Storage block and enriching recipes |
| `silentgems:peridot` | Gem crop output or ore drops, beacon payment tag |
| `silentgems:raw_silver` | Dropped by the convertible silver ores and used in smelting |
| `silentgems:ruby` | Gem crop output or ore drops, beacon payment tag |
| `silentgems:sapphire` | Gem crop output or ore drops, beacon payment tag |
| `xycraft_world:raw_aluminum` | Shared conversion tag c:raw_materials/aluminum |


## Conversion tests

Use a Creative test world. Test one filter at a time. Enter the exact tag, cycle through all output choices and compare the registry IDs with the candidates below. The list covers the audit candidates only. Record any missing or additional outputs. Verify an actual conversion to the preferred AllTheOres variant and back where possible. Check off a row once the result is recorded, even if the machine rejects a candidate.

For ruby and sapphire, verify that Treasure2 items cannot be selected or converted through these filters. Keep all JEI entries visible until the other acquisition checks are complete.

| Tested | Filter | Candidate outputs | Observed result |
|---|---|---|---|
| ☐ | `c:ores/aluminum` | `immersiveengineering:ore_aluminum`, `immersiveengineering:deepslate_ore_aluminum`, `xycraft_world:aluminum_ore_stone`, `xycraft_world:aluminum_ore_deepslate`, `xycraft_world:aluminum_ore_kivi` | Pending |
| ☐ | `c:ores/fluorite` | `mekanism:fluorite_ore`, `mekanism:deepslate_fluorite_ore` | Pending |
| ☐ | `c:ores/lead` | `mekanism:lead_ore`, `mekanism:deepslate_lead_ore`, `immersiveengineering:ore_lead`, `immersiveengineering:deepslate_ore_lead` | Pending |
| ☐ | `c:ores/nickel` | `immersiveengineering:ore_nickel`, `immersiveengineering:deepslate_ore_nickel` | Pending |
| ☐ | `c:ores/osmium` | `mekanism:osmium_ore`, `mekanism:deepslate_osmium_ore` | Pending |
| ☐ | `c:ores/peridot` | `silentgems:peridot_ore`, `silentgems:deepslate_peridot_ore` | Pending |
| ☐ | `c:ores/ruby` | `silentgems:ruby_ore`, `silentgems:deepslate_ruby_ore` | Pending |
| ☐ | `c:ores/sapphire` | `silentgems:sapphire_ore`, `silentgems:deepslate_sapphire_ore`, `iceandfire:sapphire_ore` | Pending |
| ☐ | `c:ores/silver` | `immersiveengineering:ore_silver`, `immersiveengineering:deepslate_ore_silver`, `silentgems:silver_ore`, `silentgems:deepslate_silver_ore`, `iceandfire:silver_ore`, `iceandfire:deepslate_silver_ore` | Pending |
| ☐ | `c:ores/tin` | `mekanism:tin_ore`, `mekanism:deepslate_tin_ore` | Pending |
| ☐ | `c:ores/uranium` | `mekanism:uranium_ore`, `mekanism:deepslate_uranium_ore`, `immersiveengineering:ore_uranium`, `immersiveengineering:deepslate_ore_uranium`, `bigreactors:yellorite_ore`, `bigreactors:deepslate_yellorite_ore` | Pending |
| ☐ | `c:ores/zinc` | `create:zinc_ore`, `create:deepslate_zinc_ore` | Pending |
| ☐ | `c:raw_materials/aluminum` | `immersiveengineering:raw_aluminum`, `xycraft_world:raw_aluminum` | Pending |
| ☐ | `c:raw_materials/lead` | `immersiveengineering:raw_lead`, `mekanism:raw_lead` | Pending |
| ☐ | `c:raw_materials/nickel` | `immersiveengineering:raw_nickel` | Pending |
| ☐ | `c:raw_materials/osmium` | `mekanism:raw_osmium` | Pending |
| ☐ | `c:raw_materials/silver` | `iceandfire:raw_silver`, `immersiveengineering:raw_silver` | Pending |
| ☐ | `c:raw_materials/tin` | `mekanism:raw_tin` | Pending |
| ☐ | `c:raw_materials/uranium` | `bigreactors:raw_yellorium`, `immersiveengineering:raw_uranium`, `mekanism:raw_uranium` | Pending |
| ☐ | `c:raw_materials/zinc` | `create:raw_zinc` | Pending |
