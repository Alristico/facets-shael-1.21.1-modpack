[Modpack Codex](ModpackCodex.md) · [Stargate Journey](StargateJourney.md)

# Better Ocean Monuments

## 2027-01-01 — Terra Stargate exclusion

The [structure set override](../../kubejs/data/betteroceanmonuments/worldgen/structure_set/ocean_monument.json) excludes monument candidates within eight chunks on both axes of a `sgjourney:stargate_pedestal` candidate. A rejected monument can leave an empty area. The gate retains its own placement rules.

The remaining fields match YUNG's Better Ocean Monuments 4.1.2. Sparse Structures scales the original spacing and separation of 50/20 to 70/28. The Test World 83 starts differed by one chunk east and two south, inside the exclusion. Verify in fresh terrain under [Issue 19](../Issues.md#19-when-dungeons-arise-placement).
