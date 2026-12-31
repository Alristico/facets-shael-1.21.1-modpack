[Modpack Codex](ModpackCodex.md)

# Every Compat

## 2026-12-31 — Quark hedge crops

Every Compat 2.11.66 generated 104 Quark hedge recipes across 11 mods using an older Botany Pots format. Botany Pots 21.1.44 rejected the seed, display and drop fields. The December 31 save listed `everycomp:dynamic_resources` after `file/shael-compat`, overriding the earlier [Rats](Rats.md) Pirat fix.

The [KubeJS script](../../kubejs/server_scripts/shael_hedges.js) replaces the two Pirat-only files. It generates recipes under the original IDs in the last data stage. Each `botanypots:block_derived_crop` uses its hedge as input and display, requires dirt-tagged soil and grows in 1,800 base ticks. Its dedicated harvest table returns one matching leaves block. Missing items cause a logged skip.

An offline script test matched every pair to the failed recipe IDs and outputs. During the December 31 14:22 world load, KubeJS reported 104 pairs but Minecraft still parsed the legacy format for 103 IDs. The first scripted entry, Aether crystal, was the only one absent from the failures. No missing Shael harvest tables were reported. The log does not establish that all 104 tables registered.

The revised generator calls a separate function for each crop to test whether Rhino reused loop variables. It checks for duplicates and counts distinct recipe paths, loot table paths, inputs and outputs submitted to KubeJS. All four counts reached 104 in Node.js. Check the counts under Rhino and inspect Minecraft’s parsing errors separately to confirm which recipes took effect.

The December 31 14:41 world load passed all four checks under Rhino. Minecraft loaded 49,787 recipes, up by exactly 103. Neither log reported a hedge crop or Shael harvest table error. The function scope change resolved Issue 14 without changing pack priority. Issue 7 tracks the Pirat harvest test.

After Every Compat updates, retest without the script to detect an upstream fix. Review the release requirement in `tools/build.py` if retiring it.
