[Modpack Codex](ModpackCodex.md) · [Ore generation](OreGeneration.md)

# Environmental Tech Void Miner

Environmental Tech 3.3.2 prefers Mekanism for osmium. Other drops select the first item in a tag or use their own provider lists. World generation rules do not control those selections.

Shael replaces [19 drop recipes](../../kubejs/data/envirotech/recipe/envirotech/void_miner_drops/ore) under their existing IDs. The 133 ore recipes are shared across tiers. Each override keeps the original programs, dimensions, focus colors, weights and item count.

- AllTheOres supplies aluminum, cinnabar, fluorite, iridium, lead, nickel, osmium, peridot, platinum, ruby, salt, sapphire, silver, sulfur, tin, uranium and zinc.
- The separate [yellorite](ExtremeReactors.md) roll also gives AllTheOres uranium. Yellow and green focus rolls keep their individual weights. Powah uraninite remains separate.
- Minecraft supplies copper. Neither gem override produces Treasure2 ore.

Run `python tools/shael_void_miner.py` to check the overrides. After an update, review new ore types and selectors before regenerating with `python tools/shael_void_miner.py --write`.

## Runtime checks pending

On December 31 at 13:21, KubeJS validated 48 data files (29 existing files and 19 miner overrides). Environmental Tech completed JEI recipe registration at 13:23 without a reported error. The logs do not list individual miner outputs.

The player confirmed JEI lists the Void Miner for AllTheOres osmium only. Actual drop checks are deferred to playtesting. In the Overworld, test Ore and Metallic Ore with and without light blue focus. Check Mineral Ore and Gemstone Ore for preferred outputs, including AllTheOres ruby and sapphire. Confirm both uranium focus colors still work.
