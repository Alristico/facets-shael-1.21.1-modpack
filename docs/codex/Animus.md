[Modpack Codex](ModpackCodex.md)

# Animus

## 2026-12-30 — Imperfect rituals without Malum

Animus 5.2.27 requires `malum:block_of_hallowed_gold` for `animusnv:ritual_soul_stained_blood`. Malum is absent from Shael. The unknown block caused NeoVitae to reject the Animus data map, and JEI skipped ten other rituals because their statistics and catalysts were missing.

The [datapack filter](../../moonlight-global-datapacks/shael-compat/pack.mcmeta) blocks lower-priority copies of the exact ritual map path. This prevents the invalid entry from being parsed alongside the corrected data. The [replacement map](../../moonlight-global-datapacks/shael-compat/data/neovitae/data_maps/neovitae/imperfect_ritual/imperfect_ritual_stats.json) omits only Soul Stained Blood and preserves the ten other Animus entries and [three NeoVitae entries](NeoVitae.md).

Static comparison confirmed that all 13 retained entries match the installed versions. The [test run](ModpackCodex.md#test-results) passed the loading check. JEI registered all 13 imperfect rituals. Test Hunger with a bone block.

Revisit this change if Malum is added or Animus is updated. If the upstream data loads correctly, remove the ritual filter and replacement map together. Keep the shared pack metadata and [Siren Head override](SirenHead.md).

## 2026-12-30 — Bloodwood branch models

Animus 5.2.27 references an unavailable Dynamic Trees loader. The KubeJS file resource pack supplies static vanilla column models for [Bloodwood](../../kubejs/assets/animusnv/models/block/bloodwood_branch.json) and [stripped Bloodwood](../../kubejs/assets/animusnv/models/block/stripped_bloodwood_branch.json). Both use the original bark and end textures by reference. They do not simulate dynamic branch connections.

The original client pack loaded before Animus, so both model errors persisted. Moving the two models to KubeJS assets gave them priority over the bundled models. All four textures and the parent model exist.

**Loading verified.** The 16:05:26 reload placed KubeJS file assets after `mod/animusnv`. Neither branch model produced a loading error. Visual appearance remains unverified. Remove both overrides before adding Dynamic Trees or after an upstream fix.
