# Shael open issues

The [ore generation rules](codex/OreGeneration.md) are in place. The [initial audit](codex/OreAudit.md) covers 39 suppressed block variants and 20 direct products. All 59 entries remain visible in JEI. A shared tag suggests a possible conversion, but only an in-game test can confirm which outputs a player can select.

[Resolved issues](ResolvedIssues.md)

## 1. Verify Oredictionificator conversions

**Deferred to playtesting.** Test conversions in both directions where possible. Confirm Treasure2 gems cannot be selected through the ruby and sapphire filters.

- [ ] Test the Mekanism Oredictionificator with the 38 block variants and 13 direct products identified as potential conversions. Record selectable outputs in the [20-filter checklist](codex/OreAudit.md#conversion-tests), including those reached through nested tags.
- [x] Keep the [Mekanism Oredictionificator](codex/Mekanism.md#oredictionificator) and its current filters so players can convert compatible ores and ingots that must remain in the pack.

## 2. Unify industrial recipes

- [ ] Review raw materials, ingots, nuggets, gems, dusts, plates, gears, rods and storage blocks. Choose a preferred output for each interchangeable group using the [provider priorities](codex/OreGeneration.md).
- [ ] Check rarity, renewability, compression and decompression routes before changing outputs. Ask for approval when special uses or progression could be affected. Preserve the [Treasure2 exemption](codex/Treasure2.md).
- [ ] Enable reviewed tags and recipe types incrementally in Almost Unified. Test crafting, smelting and blasting results before expanding coverage. Check for lost recipes or unintended duplicates.

## 3. Verify machine and mining outputs

- [ ] Test Immersive Engineering processing and excavator outputs before enabling its material groups. Retest after each change.
- [ ] Check Mekanism Combiner recipes, Actually Additions Mining Lens outputs and XyCraft Machines ore production. Record which suppressed blocks remain obtainable.
- [ ] Unify approved machine and mining outputs. Verify the resulting item IDs, quantities and processing costs. Preserve Mekanism salt block crafting and storage.

## 4. Check loot and special uses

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
- [ ] [Rats](codex/Rats.md) — Fish in open water in Ratlantis and verify fish, junk and treasure drops.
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
