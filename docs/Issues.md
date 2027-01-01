# Shael open issues

The [ore generation rules](codex/OreGeneration.md) are in place. The [initial audit](codex/OreAudit.md) covers 39 suppressed block variants and 20 direct products. All 59 entries remain visible in JEI. A shared tag suggests a possible conversion, but only an in-game test can confirm which outputs a player can select.

[Resolved issues](ResolvedIssues.md)

## 1. Verify Oredictionificator conversions

**Deferred to playtesting.** Test conversions in both directions where possible. Confirm Treasure2 gems cannot be selected through the ruby and sapphire filters.

- [ ] Test the Mekanism Oredictionificator with the 38 block variants and 13 direct products identified as potential conversions. Record selectable outputs in the [20-filter checklist](codex/OreAudit.md#conversion-tests), including those reached through nested tags.
- [x] Keep the [Mekanism Oredictionificator](codex/Mekanism.md#oredictionificator) and its current filters so players can convert compatible ores and ingots that must remain in the pack.

## 2. Unify industrial recipes

- [x] Verified both [osmium salvage overrides](codex/ApothicCompats.md) against the installed recipes. Only the output ID changed.
- [x] Test World 83 loaded without salvage recipe errors. JEI logged the Apotheosis salvaging category. Almost Unified still recorded 20 transformations.
- [ ] Check both JEI entries and salvage Mekanism Tools osmium armor and tools at the Salvaging Table. Expect 1–3 and 0–1 AllTheOres osmium ingots respectively. Repeat tools until a nonzero roll.

- [x] Inventory all nine categories. The [industrial recipe review](codex/IndustrialRecipes.md) lists 137 candidate groups, proposed outputs and exceptions.
- [ ] Check rarity, renewability, compression and decompression routes before changing outputs. Ask for approval when special uses or progression could be affected. Preserve the [Treasure2 exemption](codex/Treasure2.md).
- [x] Configure the first tin and osmium ingot batch. Static checks matched the 20 intended recipe IDs.
- [x] Load the test world and compare all 20 [runtime transformations](codex/IndustrialRecipes.md#runtime-verification). Only the intended ingot IDs changed.
- [ ] Verify the [first batch](codex/IndustrialRecipes.md#first-batch) in JEI and at the crafting table, furnace and blast furnace. Check yields, XP, missing recipes and duplicate displays. Reconcile the two-recipe reporting difference.
- [ ] Expand only after the batch passes and the relevant machine and special-use checks are complete.

### Ars Unification

- [x] Verified the December 31 19:58 world load with Ars Unification 1.2.23. Almost Unified still changed only the 10 tin and 10 osmium ingot outputs. JEI registered Crush and Cut without new errors.
- [ ] Cast Ars Nouveau’s Crush spell on AllTheOres osmium, tin and aluminum ingots separately. Check for `alltheores:osmium_dust`, `alltheores:tin_dust` and `alltheores:aluminum_dust` respectively. Compare JEI with actual drops and record item IDs, quantities and byproducts.
- [ ] Repeat for the other eight ingot tags with competing dust recipes — bronze, copper, gold, iron, lead, netherite, steel and uranium. Compare results with the [industrial recipe review](codex/IndustrialRecipes.md) before changing priorities or exclusions.
- [ ] Investigate why the installed Ender IO SAG Mill logged no Ars Unification processing despite priority 110 in [the server configuration](../config/ars_unification-server.toml). Check whether an eligible SAG Mill recipe appears under Crush and works in game.

## 3. Verify machine and mining outputs

- [x] Audited [XyCraft Machines](codex/XyCraftMachines.md) and [suppressed block outputs](codex/OreAudit.md#machine-output-review). Mekanism salt block crafting and storage remain intact. Track the [Void Miner](#11-environmental-tech-void-miner), [Lens of the Miner](#12-actually-additions-lens-of-the-miner) and [Combiner](#13-mekanism-combiner) separately.
- [x] Pinned 11 ore rolls in six [Excavator mixes](codex/ImmersiveEngineering.md#excavator) and seven [Laser Drill recipes](codex/IndustrialForegoing.md). Static comparisons verified all other recipe fields.
- [x] December 31 at 14:53–14:55, KubeJS validated 85 files and Minecraft loaded 49,787 recipes. No errors implicated the 13 overrides. JEI logged Laser Ore, Crusher and Arc Furnace registration, but no separate Excavator category.
- [ ] Verify Laser Drill listings in JEI and actual Excavator and Laser Drill outputs. Test XyCraft slurry refining. Verify quantities, item IDs and costs against the codex.
- [ ] Test overlapping [Crusher and Arc Furnace recipes](codex/ImmersiveEngineering.md#processing-checks) before enabling IE material groups. Retest after each change.

## 4. Check loot and special uses

- [ ] During progression testing, compare [Allthemodium family gear](codex/ApothicCompats.md) before and at Pinnacle. Record dimension, tier and source for loot and invader drops, including The Other. Check whether repeated salvage bypasses intended mining milestones or makes Unobtainium readily renewable. Preserve all six recipes pending review.

- [ ] Check Create zinc in village structures and Ice and Fire sapphires in dragon cave loot. Review loot replacements individually before enabling them.
- [ ] Check Silent Gems crops, other dimension variants and beacon payments. Test villager trades, rituals, structure interactions, special abilities and mod-specific tags for affected items.
- [ ] Confirm that Treasure2 keys and wishing wells still require their own gemstones and reject farmable substitutes. Verify rare ruby rewards and epic sapphire rewards.

## 5. Clean up JEI

- [ ] Revisit all 59 entries individually. Keep any entry with a remaining acquisition method, unique use, player reference value or unresolved test.
- [ ] Hide only confirmed redundant entries from JEI. Keep registry entries intact. Verify searches, recipes and uses for both preferred items and retained exceptions.
- [ ] Record decisions and test results in the [Modpack Codex](codex/ModpackCodex.md) and update the [ore audit](codex/OreAudit.md).

## 6. Soul Elytra boost

- [ ] Check [Elytra Slot and Deeper and Darker compatibility](../README.md#soul-elytra-boost). Reproduce a boost with the Soul Elytra in its slot. Check for compatible releases and verify that boosting works without a server-side `NoSuchFieldError` for `soulElytraCooldown`.

## 7. Gameplay checks after loading fixes

The [seven loading errors cleared](codex/ModpackCodex.md#test-results). These checks cover behavior that the startup logs cannot confirm.

- [ ] [Siren Head](codex/SirenHead.md) — Run `/locate structure siren_head:siren_pole` and inspect a naturally generated pole in fresh terrain.
- [ ] [Animus](codex/Animus.md) — Activate Hunger with a bone block.
- [ ] [NeoVitae](codex/NeoVitae.md) — Compare the three base ritual catalysts and costs in JEI with the codex. Activate Zombie with a coal block.
- [ ] [Rats](codex/Rats.md) — After [Issue 17](#17-ratlantis-fishing-regression) clears, fish in open water in Ratlantis and verify fish, junk and treasure drops.
- [ ] [Every Compat](codex/EveryCompat.md) — Grow a Pirat hedge on dirt in a Botany Pot. Verify one Pirat leaves block per base harvest.
- [ ] [Pam's HarvestCraft](codex/PamsHarvestCraft2Crops.md) — Test rabbit feeding with carrots, apples, blackberries and melon slices.
- [ ] [NeoVitae](codex/NeoVitae.md) — Trigger the blood siphon event repeatedly and check playback of the corrected variants.
- [ ] [Animus](codex/Animus.md) — Inspect normal and stripped Bloodwood branches for missing textures if accessible. Otherwise record that the models are unused in this configuration.

## 8. Structure file checks

The [ore audit](codex/OreAudit.md) found five compressed files that warrant investigation. No in-game failure has been confirmed. Check the relevant logs and test placement in a disposable world where available.

- [ ] Botany Pots — Check whether `8000_pots.nbt` is used in play and whether its checksum error affects loading.
- [ ] MineColonies — Check the Desert Oasis structures `residenceluxuryred1.nbt` and `residenceluxuryred2.nbt` for loading errors from trailing data.
- [ ] Twilight Forest — Check the Lich Tower structures `grave.nbt` and `grave_open.nbt` for the same issue.

## 9. Fresh install checks

- [ ] Preserve `config/runelic.json` in the distribution and verify a clean first launch without the previous Prickle file creation conflict.
- [ ] Verify [pack activation](codex/ModpackCodex.md#shared-datapack) on a fresh instance. Check `/datapack list enabled` for `shael-compat`, confirm `shael-client-fixes` loads after Mod Resources and verify KubeJS assets load after Animus.

## 10. Undergarden JEI integration

- [ ] Investigate the December 31 12:56:35 recipe class mismatch for `undergarden:infusing` in UGJEIPlugin. Verify whether infusing recipes appear in JEI. None of the 20 industrial transformations targeted this category.

## 11. Environmental Tech Void Miner

JEI showed the Void Miner as a source of Mekanism osmium ore. Clicking AllTheOres osmium ore showed no acquisition recipe.

- [x] Audited the shared ore recipes and verified [19 Environmental Tech overrides](codex/EnvironmentalTech.md) against the installed recipes. All four ore programs retain their original weights, quantities and dimension rules.
- [x] December 31 startup validated all 48 KubeJS data files, including the 19 miner overrides. Environmental Tech completed JEI recipe registration without a reported error.
- [x] Player confirmed the Void Miner appears under AllTheOres osmium ore in JEI and no longer appears under Mekanism osmium ore.
- [ ] Deferred to playtesting. Confirm actual miner drops using the [in-world checks](codex/EnvironmentalTech.md#runtime-checks-pending).

## 12. Actually Additions Lens of the Miner

- [x] Audited [45 lens recipes](codex/ActuallyAdditions.md) and redirected six metal outputs to AllTheOres. Verified the original weights, host tags, counts and mod conditions.
- [x] Redirected the fluorite roll to AllTheOres and matched [all five fluorite loot tables](codex/AllTheOres.md#fluorite-mining-yields) to Mekanism’s gem yield.
- [x] December 31 at 13:36–13:39, KubeJS validated 60 data files and JEI registered the mining lens category. No Lens or fluorite errors appeared.
- [x] **JEI fixed.** The player verified the Lens of the Miner entries in the running game.
- [ ] Deferred to playtesting. Check actual lens outputs on stone, deepslate and netherrack. Verify fluorite drops 2–4 gems without enchantments, receives Fortune bonuses and returns the matching block with Silk Touch.

## 13. Mekanism Combiner

- [x] Audited 84 recipes and verified [12 Combiner overrides](codex/Mekanism.md#combiner) for both bases. Only the output IDs changed. Aluminum, lead, osmium, tin and uranium retain shared raw material tags. Fluorite retains its shared dust tag.
- [x] December 31 at 13:47–13:49, KubeJS validated 72 data files and JEI registered the Combiner category without reported Combiner errors. The player confirmed the correct recipes appear when left-clicking ores in JEI.
- [ ] Deferred to playtesting. Run the Combiner with Mekanism and AllTheOres raw osmium separately, each with cobblestone and cobbled deepslate. Confirm eight raw items and one base produce one matching AllTheOres ore. Repeat for the other metals and use 14 dust for fluorite.

## 15. Other cross-mod recipe loading errors

The December 31 13:22 world load rejected four cross-mod recipes. Check each reference against the installed mods, correct valid integrations and disable only inapplicable recipes. Verify all four errors clear on reload.

- [ ] **Missing items** — Botany Pots ancient soulberries (`botanypots:allthemodium/crop/ancient_soulberries`) references `allthemodium:ancient_cavevines_plant`. Just Enough Breeding’s `justenoughbreeding:breeding/iceandfire/lightning_dragon` references `iceandfire:dragonegg_amythest`.
- [ ] **Missing recipe types and conditions** — `factory_blocks:mason_table_old` requires the `chipped:mason_table` serializer. `sgearmetalworks:pbees/uru_metal_bee` requires the `productivebees:bee_exists` condition and `productivebees:advanced_beehive` serializer.

## 16. Create Enchantment Industry and Iron’s Jewelry loot tables

The December 31 13:38 world load rejected seven loot tables with invalid references.

- [ ] **Create Enchantment Industry (6)** — Check missing item IDs for `affix_augmentor`, `creative_bookshelf`, `gem_cutter`, `brass_bookshelf` and `infuser`. Check the missing `stored_entities` component in `ender_woven_bag`. Verify all six block tables load and enabled blocks retain their drops.
- [ ] **Iron’s Jewelry (1)** — Investigate why `irons_jewelry:generate_jewelry_test_materials` treats `#irons_jewelry:gem` as a resource location. Check whether gameplay uses this test table and confirm the parsing error clears.

## 17. Ratlantis fishing regression

The eighth loot table failure on December 31 was `rats:gameplay/fishing/ratlantis`. The loader found nested entries using `name` where it requires `value`. The [earlier fix](codex/Rats.md) had passed a previous load.

- [ ] Check whether `shael-compat` is enabled and takes priority over the bundled Ratlantis datapack. Compare the [Pirat hedge regression](ResolvedIssues.md#14-every-compat-hedge-crops-in-botany-pots) before changing either override.
- [ ] Confirm the table loads without errors after restart. Issue 7 tracks the fishing test.

## 18. Dungeons2 boss chest generation crash

- [x] Applied [boss room overrides](codex/Dungeons2.md) and checked all three processor lists against Dungeons2 3.0.2.
- [x] January 1 restart validated 88 KubeJS data files. The world loaded without reported processor errors. Neither crash-related chunk had a saved entry at the time of inspection.
- [x] January 1 at 08:26, both (33, -50) and (35, -51) saved at full status. The large boss room generated with the override and its intended loot table. The crash did not recur.
- [x] The player opened the large Lootr chest at (564, -20, -799) and confirmed the original rewards.
- [x] The player verified the Relics or Artifacts bonus in the large boss loot table.
- [ ] Verify small and medium boss rooms and their loot during playtesting.

## 19. When Dungeons Arise placement

### Stargate protection

- [x] Test World Zeta confirmed both gate exemptions, Stargate and DHD block entities at both sites, and no gate intersections. See [the saved-world check](codex/StargateJourney.md#test-world-zeta). The archived seeds differ, so the original monument collision still needs a same-seed test.

- [x] Added [Better Ocean Monuments protection](codex/BetterOceanMonuments.md) for the Terra Stargate and enabled [Structure Essentials](codex/StructureEssentials.md) distance checks. Verified the four gate IDs against Stargate Journey 0.6.56.
- [ ] Restart and create a fresh world with the recovered Test World 83 seed `-6317908217256374169` (include the minus sign). Generate terrain around all three chunk coordinates. Verify the Terra Stargate at (14, 8), no monument start at (13, 6), and the buried gate at (31, 63). Check both gates and dialing devices for accessibility. Compare overlap logs, generation time and density with the original. Check for unintended effects in other dimensions. Turn off overlap logging after testing.
- [ ] Option 3, deferred. Investigate a dedicated NeoForge 1.21.1 mod supporting multiple exclusion targets and per-structure priority. Require compatibility with Stargate Journey's unique placements and the existing When Dungeons Arise exclusions. Test whether it protects gates regardless of generation order.

### When Dungeons Arise and tower checks

- [x] Added the eight-chunk major structure exclusion to [all four Apotheosis towers](codex/Apotheosis.md). Verified the placement settings and weights against 8.9.1.
- [x] Test World 83 had 785 full chunks. The only tower candidate in full terrain (3, 9) fell within the Illager Windmill buffer (6, 3). No tower started there. All eight saved Treasure2 starts cleared the buffer.
- [ ] Sample more terrain for actual Apotheosis tower starts outside the buffer. Check their footprints.
- [x] The player accepted the Test World 83 overlaps except for Stargate Journey. No boat or windmill corrections requested.

- [x] Added [one-way exclusions](codex/Treasure2.md#2027-01-01--when-dungeons-arise-protection) to all six Treasure2 sets. The seed model at 1.5 blocked the known Coliseum and Kisegi Sanctuary intersections.
- [x] Experiment World 6 passed the [Treasure2 exclusion check](codex/Treasure2.md#2027-01-01--when-dungeons-arise-protection). All 99 saved starts respected the buffer. Other mods intersected Thornborn Towers and Greenwood Pub.
- [ ] The new placement grid differs from the original. On the original seed, check Coliseum (3, 3) and Sanctuary (-71, 4) against the former ruins (4, 4) and wither tree (-74, 11). Coordinates are chunks.
- [x] Enabled the 32-block check with both Dungeons Arise namespaces and vanilla strongholds exempt. Runtime evaluation is tracked above.

## 20. Apothic Compats Skyjade Axe

- [ ] Test World 83 logged two failures for the same affix loot entry, `apothic_compats:deep_aether/skyjade_axe`. Apotheosis rejected the item's loot category. Check the appropriate axe category and verify Ascent and Summit loot in the Aether after correction.
