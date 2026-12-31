[Modpack Codex](ModpackCodex.md)

# Every Compat

## 2026-12-30 — Pirat hedge crop

Every Compat 2.11.66 generated a Quark 4.1-491 hedge recipe for [Rats](Rats.md) using an older Botany Pots format. Botany Pots 21.1.44 rejected its seed, display and drop fields.

The [replacement recipe](../../moonlight-global-datapacks/shael-compat/data/everycomp/recipe/q/rats/pirat_from_quark_hedge_crop.json) keeps the generated recipe ID. It uses `botanypots:block_derived_crop` to derive the display from the hedge, accepts the hedge as input, uses the Minecraft dirt block tag and retains the 1,800-tick base growth time. A [harvest table](../../moonlight-global-datapacks/shael-compat/data/shael/loot_table/crops/pirat_hedge.json) supplies one Pirat leaves block.

Static checks compared the format with installed Botany Pots and Botany Trees examples and resolved the harvest table. The [test run](ModpackCodex.md#test-results) cleared the recipe parsing error. To verify the harvest, grow a Pirat hedge on dirt in a Botany Pot. After an upstream fix, remove the recipe and harvest table together and retest.
