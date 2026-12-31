# Industrial recipe review

[Open issues](../Issues.md) · [Almost Unified](AlmostUnified.md)

## First batch

Only the tin and osmium ingot tags are active. The [policy](../../config/almostunified/unification/materials.json) selects ten existing outputs per metal. It excludes all other recipe IDs and types. None of the selected recipes takes an ingot as input. Both ingot variants already share a common tag and can be made from the same material. No new source of metal is added.

| Input per metal | Method | Expected AllTheOres ingots |
|---|---|---:|
| Nine nuggets with a Mekanism center | Craft | 1 |
| One Mekanism storage block | Craft | 9 |
| One Mekanism raw item, dust or ore | Smelt or blast | 1 |
| One Create crushed raw item | Smelt or blast | 1 |

Check with `python -B tools/check_industrial.py`. It validates installed recipe paths, output counts, tags and the selection rules. It cannot run NeoForge conditions. Existing AllTheOres tag recipes overlap some specific inputs. Keep duplicate removal off. Check both recipe displays and actual furnace output before expanding scope. Mekanism XP differs from AllTheOres XP for overlapping recipes. Do not collapse them without review.

## Runtime verification

On December 31 at 12:55:43, Almost Unified reported exactly the 20 expected IDs. Comparing original and transformed JSON showed only result ID changes to AllTheOres tin and osmium ingots. The batch included four crafting, eight smelting and eight blasting recipes. All counts, inputs, XP and cooking times were preserved.

The main Almost Unified log reported 59,338 recipes before and after. The debug overview reported 59,340 after. Duplicate detection was disabled, so its zero count cannot rule out overlapping displays. Check JEI and actual crafting and furnace behavior before expanding.

## Candidate groups

This inventory groups the installed mods' shared item tags from standard JSON resources, including nested tags. It does not resolve runtime conditions or generated recipes. The preferred output column is a proposal unless marked active. Preserve means keep distinct outputs until equivalence is established. Single-provider forms keep their current output.

| Tag | Preferred output | Status or reason to wait |
|---|---|---|
| `c:dusts/aluminum` | `alltheores:aluminum_dust` | Test IE machine outputs first |
| `c:dusts/bronze` | `alltheores:bronze_dust` | Review processing and exact item requirements |
| `c:dusts/coal` | `mekanism:dust_coal` | Review processing and exact item requirements |
| `c:dusts/constantan` | `alltheores:constantan_dust` | Test IE machine outputs first |
| `c:dusts/copper` | `alltheores:copper_dust` | Test IE machine outputs first |
| `c:dusts/diamond` | Preserve | Review special uses, fuel or renewability |
| `c:dusts/electrum` | `alltheores:electrum_dust` | Test IE machine outputs first |
| `c:dusts/fluorite` | Preserve | Review special uses, fuel or renewability |
| `c:dusts/gold` | `alltheores:gold_dust` | Test IE machine outputs first |
| `c:dusts/iron` | `alltheores:iron_dust` | Test IE machine outputs first |
| `c:dusts/lapis` | `mekanism:dust_lapis_lazuli` | Review processing and exact item requirements |
| `c:dusts/lead` | `alltheores:lead_dust` | Test IE machine outputs first |
| `c:dusts/netherite` | Preserve | Review special uses, fuel or renewability |
| `c:dusts/nickel` | `alltheores:nickel_dust` | Test IE machine outputs first |
| `c:dusts/obsidian` | Preserve | Mixed, decorative or functional variants |
| `c:dusts/osmium` | `alltheores:osmium_dust` | Review processing and exact item requirements |
| `c:dusts/quartz` | `mekanism:dust_quartz` | Review processing and exact item requirements |
| `c:dusts/salt` | Preserve | Review special uses, fuel or renewability |
| `c:dusts/saltpeter` | Preserve | Review special uses, fuel or renewability |
| `c:dusts/silver` | `alltheores:silver_dust` | Test IE machine outputs first |
| `c:dusts/steel` | `alltheores:steel_dust` | Test IE machine outputs first |
| `c:dusts/sulfur` | Preserve | Review special uses, fuel or renewability |
| `c:dusts/tin` | `alltheores:tin_dust` | Review processing and exact item requirements |
| `c:dusts/uranium` | Preserve | Review special uses, fuel or renewability |
| `c:dusts/wood` | `mekanism:sawdust` | Test IE machine outputs first |
| `c:gears/diamond` | Preserve | Review special uses, fuel or renewability |
| `c:gears/gold` | `alltheores:gold_gear` | Review processing and exact item requirements |
| `c:gears/iron` | `alltheores:iron_gear` | Review processing and exact item requirements |
| `c:gems/aquamarine` | Preserve | Review special uses, fuel or renewability |
| `c:gems/fluorite` | Preserve | Review special uses, fuel or renewability |
| `c:gems/garnet` | Preserve | Review special uses, fuel or renewability |
| `c:gems/peridot` | Preserve | Review special uses, fuel or renewability |
| `c:gems/ruby` | Preserve | Review special uses, fuel or renewability |
| `c:gems/sapphire` | Preserve | Review special uses, fuel or renewability |
| `c:gems/topaz` | Preserve | Review special uses, fuel or renewability |
| `c:gems/xychorium` | Preserve | Mixed, decorative or functional variants |
| `c:ingots/aluminum` | `alltheores:aluminum_ingot` | Test IE machine outputs first |
| `c:ingots/brass` | `alltheores:brass_ingot` | Review processing and exact item requirements |
| `c:ingots/bronze` | `alltheores:bronze_ingot` | Review processing and exact item requirements |
| `c:ingots/constantan` | `alltheores:constantan_ingot` | Test IE machine outputs first |
| `c:ingots/electrum` | `alltheores:electrum_ingot` | Test IE machine outputs first |
| `c:ingots/lead` | `alltheores:lead_ingot` | Test IE machine outputs first |
| `c:ingots/nickel` | `alltheores:nickel_ingot` | Test IE machine outputs first |
| `c:ingots/osmium` | `alltheores:osmium_ingot` | Active for the first batch |
| `c:ingots/silver` | `alltheores:silver_ingot` | Test IE machine outputs first |
| `c:ingots/steel` | `alltheores:steel_ingot` | Test IE machine outputs first |
| `c:ingots/tin` | `alltheores:tin_ingot` | Active for the first batch |
| `c:ingots/uranium` | Preserve | Review special uses, fuel or renewability |
| `c:ingots/zinc` | `alltheores:zinc_ingot` | Review processing and exact item requirements |
| `c:nuggets/aluminum` | `alltheores:aluminum_nugget` | Test IE machine outputs first |
| `c:nuggets/brass` | `alltheores:brass_nugget` | Check both conversion directions and quantities |
| `c:nuggets/brass_like` | Preserve | Mixed, decorative or functional variants |
| `c:nuggets/bronze` | `alltheores:bronze_nugget` | Check both conversion directions and quantities |
| `c:nuggets/constantan` | `alltheores:constantan_nugget` | Test IE machine outputs first |
| `c:nuggets/copper` | `alltheores:copper_nugget` | Test IE machine outputs first |
| `c:nuggets/electrum` | `alltheores:electrum_nugget` | Test IE machine outputs first |
| `c:nuggets/lead` | `alltheores:lead_nugget` | Test IE machine outputs first |
| `c:nuggets/netherite` | Preserve | Review special uses, fuel or renewability |
| `c:nuggets/nickel` | `alltheores:nickel_nugget` | Test IE machine outputs first |
| `c:nuggets/osmium` | `alltheores:osmium_nugget` | Check both conversion directions and quantities |
| `c:nuggets/silver` | `alltheores:silver_nugget` | Test IE machine outputs first |
| `c:nuggets/steel` | `alltheores:steel_nugget` | Test IE machine outputs first |
| `c:nuggets/tin` | `alltheores:tin_nugget` | Check both conversion directions and quantities |
| `c:nuggets/uranium` | Preserve | Review special uses, fuel or renewability |
| `c:nuggets/zinc` | `alltheores:zinc_nugget` | Check both conversion directions and quantities |
| `c:plates/aluminum` | `alltheores:aluminum_plate` | Test IE machine outputs first |
| `c:plates/brass` | `alltheores:brass_plate` | Review processing and exact item requirements |
| `c:plates/constantan` | `alltheores:constantan_plate` | Test IE machine outputs first |
| `c:plates/copper` | `alltheores:copper_plate` | Test IE machine outputs first |
| `c:plates/electrum` | `alltheores:electrum_plate` | Test IE machine outputs first |
| `c:plates/gold` | `alltheores:gold_plate` | Test IE machine outputs first |
| `c:plates/iron` | `alltheores:iron_plate` | Test IE machine outputs first |
| `c:plates/lead` | `alltheores:lead_plate` | Test IE machine outputs first |
| `c:plates/nickel` | `alltheores:nickel_plate` | Test IE machine outputs first |
| `c:plates/obsidian` | Preserve | Mixed, decorative or functional variants |
| `c:plates/silver` | `alltheores:silver_plate` | Test IE machine outputs first |
| `c:plates/steel` | `alltheores:steel_plate` | Test IE machine outputs first |
| `c:plates/uranium` | Preserve | Review special uses, fuel or renewability |
| `c:plates/zinc` | `alltheores:zinc_plate` | Review processing and exact item requirements |
| `c:raw_materials/aluminum` | `alltheores:raw_aluminum` | Test IE machine outputs first |
| `c:raw_materials/lead` | `alltheores:raw_lead` | Test IE machine outputs first |
| `c:raw_materials/nickel` | `alltheores:raw_nickel` | Test IE machine outputs first |
| `c:raw_materials/osmium` | `alltheores:raw_osmium` | Check both conversion directions and quantities |
| `c:raw_materials/silver` | `alltheores:raw_silver` | Test IE machine outputs first |
| `c:raw_materials/tin` | `alltheores:raw_tin` | Check both conversion directions and quantities |
| `c:raw_materials/uranium` | Preserve | Review special uses, fuel or renewability |
| `c:raw_materials/zinc` | `alltheores:raw_zinc` | Check both conversion directions and quantities |
| `c:rods/all_metal` | Preserve | Mixed, decorative or functional variants |
| `c:rods/aluminum` | `alltheores:aluminum_rod` | Test IE machine outputs first |
| `c:rods/brass` | `alltheores:brass_rod` | Review processing and exact item requirements |
| `c:rods/copper` | `alltheores:copper_rod` | Review processing and exact item requirements |
| `c:rods/electrum` | `alltheores:electrum_rod` | Review processing and exact item requirements |
| `c:rods/gold` | `alltheores:gold_rod` | Review processing and exact item requirements |
| `c:rods/iron` | `alltheores:iron_rod` | Test IE machine outputs first |
| `c:rods/netherite` | Preserve | Review special uses, fuel or renewability |
| `c:rods/silver` | `alltheores:silver_rod` | Review processing and exact item requirements |
| `c:rods/steel` | `alltheores:steel_rod` | Test IE machine outputs first |
| `c:rods/stone` | Preserve | Mixed, decorative or functional variants |
| `c:rods/wooden` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/aluminum` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/brass` | `alltheores:brass_block` | Check both conversion directions and quantities |
| `c:storage_blocks/bronze` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/charcoal` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/cobalt` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/constantan` | `alltheores:constantan_block` | Test IE machine outputs first |
| `c:storage_blocks/copper` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/diamond` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/electrum` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/emerald` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/ender_pearl` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/flint` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/fluorite` | Preserve | Review special uses, fuel or renewability |
| `c:storage_blocks/gold` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/invar` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/iron` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/lapis` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/lead` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/nickel` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/osmium` | `alltheores:osmium_block` | Check both conversion directions and quantities |
| `c:storage_blocks/peridot` | Preserve | Review special uses, fuel or renewability |
| `c:storage_blocks/platinum` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/raw_aluminum` | `alltheores:raw_aluminum_block` | Test IE machine outputs first |
| `c:storage_blocks/raw_lead` | `alltheores:raw_lead_block` | Test IE machine outputs first |
| `c:storage_blocks/raw_nickel` | `alltheores:raw_nickel_block` | Test IE machine outputs first |
| `c:storage_blocks/raw_osmium` | `alltheores:raw_osmium_block` | Check both conversion directions and quantities |
| `c:storage_blocks/raw_silver` | `alltheores:raw_silver_block` | Test IE machine outputs first |
| `c:storage_blocks/raw_tin` | `alltheores:raw_tin_block` | Check both conversion directions and quantities |
| `c:storage_blocks/raw_uranium` | Preserve | Review special uses, fuel or renewability |
| `c:storage_blocks/raw_zinc` | `alltheores:raw_zinc_block` | Check both conversion directions and quantities |
| `c:storage_blocks/redstone` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/ruby` | Preserve | Review special uses, fuel or renewability |
| `c:storage_blocks/sapphire` | Preserve | Review special uses, fuel or renewability |
| `c:storage_blocks/silver` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/steel` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/tin` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/uranium` | Preserve | Mixed, decorative or functional variants |
| `c:storage_blocks/zinc` | `alltheores:zinc_block` | Check both conversion directions and quantities |
