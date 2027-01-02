# AGENTS Instruction File

<!--
## User Instructions for All Agents Section
1. Do not modify the following section.  This section is only for user rules and information for the project for the current operation agent to read.  All agent notes and other entries should go below this section.
-->
## User Instructions for All Agents

### Project Information

1. The files in this project constitute a minecraft version 1.21.1 neoforge system modpack.
2. This project has been turned into a local git repository so we can track our changes.


### Primary Agent Instructions

1. The git bash console is installed and you can use that to make file changes since shell scripting is much better at file manipulation than Powershell or windows cmd.
2. If a tool or command you need is missing from the git bash console environment, alert the user and the user will decide if it can be installed for you or if another route needs to be taken.
3. When working on this project, do NOT modify any files outside of the project folder unless specifically allowed by the user.
4. All AI agents should make notes about their actions or findings about the project in this file for later use.
    1. Record anything useful that could cost tokens to research again later.
    2. Agents should not record literally everything they do.  This file is for Agent notes to themselves for future use.

## Modpack Modification Instructions

### General Fix Rules

1. If attempting to fix an issue:
    1. Never modify, patch, recompile or redistribute modified mod JARs or mod source code. External configuration and datapack overrides using supported modding mechanisms are permitted.
    2. If the problem cannot be solved any other way than mod jar or source code modification, we will make note of the issues with that mod, but we will then have to wait for the mod maker to publish an update.
    3. All fixes must be done using KubeJS, mod config files, recipe modification, or through some other external means which does not risk mod copyright issues. 

### Ore Generation Modification Rules

#### Ore generation

**Special Rules:**
1. When adding mods to this modpack, always scan to check if the mod adds any ore generation. If the mod does contribute to ore generation:
    1. Check the rest of the ore generation rules and see if any of them apply.
    2. If no other rules apply, enforce the ore generation unification.
2. If suppressing the generation of an ore block:
    1. Check that the products of an ore do not have any special uses.  For example, In the Treasure2 mod, ruby gems come from ruby ore. Ruby gems are used in recipes, but they are also used in a special game mechanic involving wishing wells which the Treasure2 mod generates in the world.
       If ore products have special uses, ask the user how to proceed.
    2. Evaluate ore blocks and their products independently. Hide an entry from JEI only after:
        1. confirming it is redundant
        2. confirming it has no remaining acquisition methods or unique uses
        3. confirming it is no longer needed for player reference
        4. **Never remove its registry entry!**
3. Before suppressing any ore or unifying its products, determine whether the replacement resource is more abundant, more easily obtainable or renewable. If the change could undermine progression, rarity, exploration incentives or gameplay balance, obtain user approval before proceeding.


**Functional Compatibility:**
Audit suppressed resources for their involvement in:
1. Crafting recipes
2. Machine processing
3. Loot tables
4. Villager trades
5. Rituals
6. Structure interactions
7. Special item abilities
8. Mod-specific item tags


**Evaluate Resource Classification Policy:**

| Resource Classification                          | Unification Policy    |
|--------------------------------------------------|-----------------------|
| Standard industrial metals                       | Unify                 |
| Interchangeable crafting materials               | Unify                 |
| Functionally equivalent gemstones                | Unify                 |
| Progression-specific resources                   | Evaluate individually |
| Resources with unique gameplay mechanics         | Require user approval |
| Resources whose renewability affects progression | Require user approval |


**General Rules:**
1. Establish one preferred ore provider.
2. Suppress duplicate ore generation.
3. Preserve unique ores and specialized generation mechanics.

**Resource Unification:**
Establish preferred variants for:
1. Raw materials
2. Ingots
3. Nuggets
4. Gems
5. Dusts
6. Plates
7. Gears
8. Rods
9. Storage blocks

**JEI Cleanup:**
Once functional compatibility has been established, hide redundant items from JEI.

The goal is for players to encounter one consistent version of each material throughout normal gameplay.


<!--
Agent notes and other entries can be made below this comment.
-->

- ModpackDiff.md now uses a combined presence table and a Shael version table. Match top-level JARs by CurseForge filename and size. Get versions from a matching NeoForge launch by mod ID. Special mappings include Kotlin For Forge (kotlinforforge), MezzConfig (mezz_config), MoogsEndStructures (mes) and MoogsNetherStructures (mns).

- AllTheLeaks 2.0.0 at 13:02 on January 1 flagged 208 LevelChunks at 9,204 MB, then 13 at 8,577 MB at 13:06. Later sessions also recovered. Compare repeated post-exploration readings before assigning a leak to any mod. CurseForge profile allocation was 10,112 MB.

- Issue 19 Zeta and Test World 83 have different WorldGenSettings.seed values, verified from simplebackups ZIPs. Read the original level.dat from the archive to reproduce (13, 6). Zeta confirms both gate exemptions but has no nearby monument candidate. Retain overlap logging for the pending regression test.

- Issue 19 trial enables Structure Essentials 32-block global distance and logOverlaps. Seven exemptions include four exact gate IDs. Disable logging after validation. The Better Ocean Monuments set now excludes sgjourney:stargate_pedestal within eight chunks. See docs/codex/StargateJourney.md for the Test World 83 regression check. Option 3 remains deferred.

- Test World 83 registers nine SGJourney dimensions. Abydos desert joins minecraft:has_structure/village_desert, also used by explorify:supply_cache/desert. Rima joins the vanilla mineshaft tag but YUNG's disables vanilla mineshafts. No other external structure matches found in the static biome tag scan. Structure Essentials automatic biome compatibility is off. Its distance blacklist exempts structures without reserving future starts. WDA protection currently applies only to the six Treasure2 sets and Apotheosis towers.

- Test World 83 Terra Stargate belongs to sgjourney:stargate_pedestal, not sgjourney:buried_stargate. Both use custom unique placements. Common gate generation is off. Better Ocean Monuments 4.1.2 has a free exclusion slot. Issue 19 records the actual intersecting starts.

- Test World 83 at 12:24 loaded 50,511 recipes and JEI logged Apotheosis salvaging. Issue 20 concerns a separate Skyjade Axe affix category failure. Issue 19 has only a blocked tower candidate in 785 full chunks. Need actual towers in additional terrain.

- January 1 follow-up supersedes the pre-install osmium finding below. Two KubeJS overrides now change only the salvage output ID. Preserve all six Allthemodium family recipes pending Issue 4. Issue 19 now covers apotheosis:towers alongside six Treasure2 sets. Compare all seven exclusions against dungeons_arise:major_structures candidates in new terrain. See docs/codex/ApothicCompats.md and Apotheosis.md for checks.

- Pre-install review of Apothic Compats 0.2.6.1 (CurseForge file 9620253) found two apothic_compats:salvaging/mekanismtools/osmium_{armor,tools} recipes returning Mekanism ingots outside the Almost Unified allowlist. Check Allthemodium family gear loot and salvage for early progression if installed.
- January 1 12:03 confirmed Iron's Apothic 3.0.0 requires Iron's Spells 4.0.0+. Keep Iron's Apothic 2.2.9 with Iron's Spells 3.16.5 and Wizard Gear 1.2.0 until Quest Kill Task compatibility is resolved. Apotheosis 8.9.1 reached the title screen at 12:08. World reload still needed. Installed Apothic Compats 0.2.6.1 has 27 Pinnacle-only Allthemodium family affix entries and three pinnacle_melee sets. Salvage itself has no tier gate. Osmium output conflict confirmed, no recipe edits during evaluation.

- Ars Additions 21.4.0 supplies ars_additions:nexus_tower (structure and set). config/ars_additions-common.toml enables it. The bundled 80/20 grid becomes 112/28 under Sparse Structures 1.4. Experiment World 6 had no saved Nexus Tower starts in the 9,820-full-chunk sample.

- 2027-01-01 Issue 19 — Experiment World 6 uses a different major grid. For Inventory Pets 2.3.0 the six structure sets share IDs with their structures. All 209 observed starts matched Sparse Structures 1.4 using absolute Java string hashes of set IDs as salts. Nether and space placements remain unobserved.

### 2026-12-30

- Use `docs/codex/ModpackCodex.md` as the index for per-mod change records. Link related pages when a single override affects multiple mods.
- The December 31 save orders file/shael-compat before everycomp:dynamic_resources and ratlantis. Issue 14 replaces the Pirat-only files with kubejs/server_scripts/shael_hedges.js at the last data stage. Expect 104 pairs. Check the script count and game logs after updates.
- December 31 14:22 KubeJS counted 104 iterations but 103 legacy recipes failed. Only the first scripted ID (aether/crystal) disappeared from errors. Check distinct runtime IDs under Rhino before assuming a priority problem. Recipe count went from 49,683 to 49,684.
- The revised shael_hedges.js uses per-crop function scope. Look for four "Shael hedge crops submitted 104/104" lines. These count distinct submissions only. Check RecipeManager separately for legacy errors.
- December 31 14:41 confirmed all four 104/104 counts and 49,787 recipes (+103), zero hedge errors. Keep per-crop function scope. No pack reordering was needed for Issue 14.
- Issue 3 uses tools/shael_excavator.py for six mineral mixes including createaddition sphalerite. Seven Industrial Foregoing Laser Drill overrides use output.item, while IE uses output.id. Keep IE preferredOres and AU material groups unchanged pending the overlapping osmium processing tests documented in docs/codex/ImmersiveEngineering.md.
- December 31 14:55 JEI logged industrialforegoing:laser_ore, immersiveengineering:crusher and immersiveengineering:arc_furnace. No distinct IE Excavator category appeared in the debug log. Verify actual mined outputs separately.

- All seven original loading errors cleared. Gameplay checks are tracked in docs/Issues.md. The failed NeoVitae ritual data map comes from the Animus JAR. The Ratlantis fishing table is inside Rats' bundled datapack.
- The first launch failed while Prickle created `config/runelic.json`. The generated JSON parsed successfully and the crash did not recur on relaunch. Preserve the file when testing fresh installs.
- Moonlight loads `moonlight-global-datapacks/shael-compat` for Siren Pole biome tags and imperfect rituals. Its exact-path filter hides all lower-priority contributions to `neovitae:data_maps/neovitae/imperfect_ritual/imperfect_ritual_stats.json`. Recheck contributors after updates or adding Malum. The replacement preserves 3 NeoVitae and 10 Animus entries and omits only Soul Stained Blood. The 15:50 test loaded shael-compat automatically. All four high/medium loading errors cleared and JEI created 13 imperfect ritual recipes. Gameplay checks remain.
- The rabbit food filter in shael-compat shadows vanilla and Pam's Trees as well as Crops. Recheck all 59 entries after contributor changes. The client pack file/shael-client-fixes is selected in options.txt and filters NeoVitae sounds.json. Review its 33 events after updates and remove both branch fallbacks if adding Dynamic Trees.
- The run ending at 16:00 cleared the rabbit food parse error. Client fixes still failed. The resource reload listed file/shael-client-fixes before mod_resources and the individual mods, so the original three sound warnings and two Dynamic Trees model errors persisted. Moved the branch models to kubejs/assets/animusnv/models/block and explicitly ordered vanilla, mod_resources, file/shael-client-fixes in options.txt. The following restart confirmed the fix.
- The 16:05:26 reload placed file/shael-client-fixes after mod/neovitae and KubeJS file assets after mod/animusnv. Startup completed at 16:06:30 without any of the five client messages. Rabbit food was verified during the preceding world load.

- Ore policy and checks live in docs/codex/OreGeneration.md. Scan new mods for ore providers and update tools/shael_ores.py before regenerating managed KubeJS data. ATM10 disables Almost Unified worldgen. Shael uses NeoForge biome modifiers. Fresh-world validation passed in the sampled terrain.

### 2026-12-31

- Dungeons2 3.0.2 and Treasure2 5.2.2 crashed generating chunk (33, -50). Check tools/shael_boss_chests.py and Issue 18. The three boss marker overrides set treasure=false before dungeons2:chest. Removing treasure_rarities alone would still invoke Treasure2.
- January 1 restart passed data loading. Check r.1.-2.mca for chunks (33, -50) and (35, -51) after revisiting. Both slots were empty during the initial check. The medium boss template at (-36, 6) predates this fix.
- January 1 08:26 teleport confirmed both chunks full and a large boss room with the rule at index 9 before the chest processor at 10. Lootr chest (564, -20, -799) retained the large boss loot table. Opening and other room sizes remain unverified.

- Treasure2 ruby and sapphire are intentional exceptions. Preserve native ores alongside AllTheOres. Keep farmable gems out of Treasure2 key recipes and wishing well tags. The generator now manages 29 files.
- See docs/codex/OreAudit.md before hiding suppressed ores. Mekanism validItemFilters includes c:ores/ and c:raw_materials/. Check nested tags and conversion routes. Almost Unified now targets 20 tin and osmium ingot recipes. Run python -B tools/check_industrial.py and review docs/codex/IndustrialRecipes.md before expanding. Automatic hiding remains off.
- December 31 launch verified in logs/almostunified/almostunified.log. Keep the regenerated duplicates.json with its full rule fields and .* exclusion. Ore generation verification passed across all three dimensions. See docs/codex/OreGeneration.md for sample sizes and the sand-only salt rule.
- Keep the Oredictionificator and its current filters for player conversions when ore or ingot variants must remain. See docs/codex/Mekanism.md.

- Oredictionificator testing is deferred to playtesting and covers 38 ore blocks and 13 raw products across 20 filters. Record runtime results in docs/codex/OreAudit.md under Conversion tests.
- See docs/alpha.md for Git and CurseForge builds. Refresh manifest pins after mod changes. Keep live options and Draconic Evolution server IDs out of Git. Maintain the two sanitized release templates in tools.
- Keep player lists, personal JEI hiding settings and generated Papyrus defaults local. Use named KubeJS scripts because the three generated main.js greetings are ignored. Review any intentional SGJourney changes separately before distributing a sanitized config.
- December 31 industrial test matched all 20 tin and osmium output changes. See docs/codex/IndustrialRecipes.md for the report count discrepancy. JEI separately flagged Undergarden infusing recipes.
- Environmental Tech 3.3.2 uses its own raw:item_tag selectors for Void Miner drops. Check the 19 same-ID raw:item overrides with tools/shael_void_miner.py. Keep the two uranium output rolls separate for yellow and green focus.
- December 31 at 13:22 the Pirat error recurred among 104 Every Compat hedge crop errors. See Issue 14 before relying on the earlier successful test.
- December 31 at 13:38 the Ratlantis fishing loot table also failed again. Check shael-compat activation and priority alongside the Pirat regression.
- Issue 13 covers 10 Mekanism and 2 XyCraft Machines combining overrides. Aluminum belongs under xycraft_machines/recipe/compat/mek. The original shared tags already accept alternate inputs. Fluorite uses 14 dust, metals use 8 raw.
- Actually Additions 1.3.26 has 33 active mining_lens recipes and 12 inactive integrations. Preserve the mininglens/xycraft path despite the xycraft_world condition. Seven overrides include fluorite. Five AllTheOres block loot overrides intentionally match Mekanism’s 2–4 gems before Fortune across all sources.
- December 31 17:38 crash — Quest Kill Task 0.4.2 references io.redspace.ironsspellbooks.api.events.SpellHealEvent. Iron's Spells 'n Spellbooks 4.0.0 moved it to io.redspace.ironsspellbooks.events. Check the first mod construction error in latest.log if Rechiseled reports a null OPEN_CHISEL_KEY. NeoForge skipped RegisterKeyMappingsEvent after Quest Kill Task failed.
- All the Wizard Gear 2.0.0 requires Iron's Spells 4.x. Rolling back only Iron's Spells failed dependency checks at 17:43. The 17:49 launch reached the world and JEI with Iron's Spells 3.16.5, All the Wizard Gear 1.2.0, Quest Kill Task 0.4.2 and Iron's Lib 2.5.1. Verify Quest Kill Task compatibility before upgrading the pair to 4.x/2.x again.
- Refresh docs/devnotes/ModpackDiff.md from actual mods/*.jar files matched to minecraftinstance.json installedAddons by filename and size. Compare addonID for projects and installedFile.id for releases. The ATM10 profile included five extra metadata entries outside the installed JAR set.
- Ars Unification 1.2.23 has no bundled data resources. December 31 19:58 world load logged Mekanism, IE and Actually Additions crushers and Mekanism and IE sawmills. Ender IO SAG Mill was configured but did not log processing. JEI registered Crush and Cut. Almost Unified changed only 10 tin and 10 osmium ingot outputs. Eleven Mekanism ingot tags have competing dust outputs. Test actual Crush outputs before changing config/ars_unification-server.toml. Processor priorities do not identify the winning recipe within a single machine type.
- The player verified both the original large boss loot and the new 50/50 Artifacts or Relics bonus. Compare the original four pools and retest after Dungeons2 updates.
- Treasure2 placement split documented in docs/codex/Treasure2.md. The terranean_treasures_set override holds only surface treasure. Three shael sets hold ruins, dungeons and wither trees. Sparse Structures targets 12, 24, 32 and 40 chunks respectively. Aquatic inherits 1.4. Wells use 1.06 for 53 chunks, approximately twice the previous density per variant.
- Issue 19 adds eight-chunk exclusions from dungeons_arise:major_structures on all six Treasure2 grids, including aquatic and wells. Global 1.4 is active in config with all 12 When Dungeons Arise, Seven Seas and Ice and Fire sets pinned to 1.5. Recheck new sets after updates. Test new terrain before enabling Structure Essentials distance checks. Exclusions affect candidate starts, not full footprints.
