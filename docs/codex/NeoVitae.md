[Modpack Codex](ModpackCodex.md)

# NeoVitae

## 2026-12-30 — Preserve base imperfect rituals

NeoVitae 1.1.62 and [Animus](Animus.md) contribute to the same data map. The [filter](../../moonlight-global-datapacks/shael-compat/pack.mcmeta) needed to exclude the invalid Animus contribution also hides NeoVitae's original entries. The [replacement map](../../moonlight-global-datapacks/shael-compat/data/neovitae/data_maps/neovitae/imperfect_ritual/imperfect_ritual_stats.json) restores all three base entries with their original settings.

| Ritual | Catalyst | Activation cost |
| --- | --- | ---: |
| Rain | Water | 5,000 |
| Resistance | Bedrock | 5,000 |
| Zombie | Coal block | 3,000 |

Static comparison confirmed all three entries match NeoVitae 1.1.62. The [test run](ModpackCodex.md#test-results) passed the loading check. Check these catalysts and costs in JEI and test the Zombie ritual with a coal block.

When updating NeoVitae or adding ritual integrations, check every contributor to this path. The filter can hide new or changed entries until the replacement map is refreshed.

## 2026-12-30 — Blood siphon sounds

NeoVitae 1.1.62 omitted underscores in three blood siphon sound references. The [client pack filter](../../resourcepacks/shael-client-fixes/pack.mcmeta) excludes the original sound list before Minecraft checks the missing files. The [replacement list](../../resourcepacks/shael-client-fixes/assets/neovitae/sounds.json) points variants 2–4 to the installed underscored filenames. No audio files were copied.

All four referenced files exist and the other 32 events match the original. The first test still reported three missing files because the client pack loaded before NeoVitae. The [release defaults](../../tools/options.txt) explicitly select `vanilla`, `mod_resources` and `file/shael-client-fixes` in that order.

**Loading verified.** The 16:05:26 reload placed the client pack after `mod/neovitae`. None of the three missing-file warnings returned. Audio playback remains untested.

Review the entire list after updates because the filter hides lower-priority NeoVitae sound lists. Retire the filter and list together when fixed upstream.
