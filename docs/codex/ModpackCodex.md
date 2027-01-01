# Shael Modpack Codex

This index tracks changes to individual mods in Shael for Minecraft 1.21.1 and NeoForge 21.1.269. Add future changes to the relevant mod page, with the date, reason, affected files and verification results.

[Open issues and playtests](../Issues.md) · [Resolved issues](../ResolvedIssues.md)

## Mod records

[Stargate Journey](StargateJourney.md) · [Better Ocean Monuments](BetterOceanMonuments.md) · [Structure Essentials](StructureEssentials.md)

[Apotheosis tower placement](Apotheosis.md) · [Apothic Compats salvage and progression](ApothicCompats.md)

[Sparse Structures and When Dungeons Arise placement](SparseStructures.md)

[Dungeons2 boss chest compatibility](Dungeons2.md) · [Treasure2](Treasure2.md)

| Mod | Change on 2026-12-30 | Verification |
| --- | --- | --- |
| [Animus](Animus.md) | Omit the Malum-only ritual so the other ten imperfect rituals can load. | Loaded without the original error, gameplay test pending |
| [Every Compat](EveryCompat.md) | Generate 104 Botany Pots hedge crops and matching harvest tables through KubeJS. | All 104 passed loading checks, harvest test pending |
| [NeoVitae](NeoVitae.md) | Preserve three base rituals in the shared replacement data map. | Loaded without the original error, gameplay test pending |
| [Pam's HarvestCraft 2 – Crops](PamsHarvestCraft2Crops.md) | Repair rabbit food identifiers while preserving vanilla and Trees entries. | Rabbit food tag loaded, feeding untested |
| [NeoVitae](NeoVitae.md) | Correct three blood siphon sound paths. | Three warnings cleared, playback untested |
| [Animus](Animus.md) | Supply two static Bloodwood branch models. | Both model errors cleared, appearance unverified |
| [Rats](Rats.md) | Repair Ratlantis fishing references and supply the Pirat hedge harvest. | Pirat crop loads, Ratlantis fishing remains open under Issue 17 |
| [Siren Head](SirenHead.md) | Update the Siren Pole biome tag for NeoForge. | Loaded without the original error, gameplay test pending |

## Test results

On December 30, 2026, Minecraft automatically loaded the pack at 15:50:31. The player joined at 15:51:09. At 15:51:29 NeoVitae reported all 13 imperfect rituals in JEI. The Siren Pole biome, Ratlantis fishing and Pirat hedge parsing errors did not recur. Structure placement, ritual activation, fishing and harvesting still need gameplay checks.

The test world opened without the rabbit food error in the session ending at 16:00. After the client pack order and model location changed, the 16:05:26 reload confirmed the intended priority. Startup finished at 16:06:30 without the three sound warnings or either branch model error.

## Shared datapack

Server data fixes use [shael-compat](../../moonlight-global-datapacks/shael-compat/pack.mcmeta), a global datapack in the folder configured by [Moonlight](../../config/moonlight-common.toml). The original mod JARs are unchanged. Before testing individual changes, use `/datapack list enabled` in a test world to confirm that the pack is active.

## Client resource pack

[shael-client-fixes](../../resourcepacks/shael-client-fixes/pack.mcmeta) handles NeoVitae sounds and must load after Mod Resources. The [Animus branch models](Animus.md) load separately through KubeJS assets. Include the folder and enable it on each client when distributing the pack. Check for both resource packs and datapacks separately when testing.

## Industrial recipes

[Material candidates, recipe scope and verification](IndustrialRecipes.md)

## Ore generation

[Ore and JEI audit](OreAudit.md) · [Almost Unified](AlmostUnified.md) · [AU: Immersive Engineering](AlmostUnifiedIE.md)

[Provider rules, vein sizes and testing](OreGeneration.md)

[Environmental Tech Void Miner](EnvironmentalTech.md) · [Actually Additions Lens of the Miner](ActuallyAdditions.md) · [Mekanism Combiner](Mekanism.md#combiner) · [XyCraft Machines](XyCraftMachines.md)

[Excavator](ImmersiveEngineering.md#excavator) · [Create Crafts & Additions](CreateAddition.md) · [Industrial Foregoing](IndustrialForegoing.md)

[AllTheOres](AllTheOres.md) · [Mekanism](Mekanism.md) · [Immersive Engineering](ImmersiveEngineering.md) · [Extreme Reactors](ExtremeReactors.md) · [Ice and Fire](IceAndFire.md) · [XyCraft World](XyCraftWorld.md) · [Create](Create.md) · [Silent Gems](SilentGems.md) · [Treasure2](Treasure2.md)
