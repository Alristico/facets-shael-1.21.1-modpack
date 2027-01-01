[Modpack Codex](ModpackCodex.md) · [Stargate Journey](StargateJourney.md) · [Sparse Structures](SparseStructures.md)

# Structure Essentials

## 2027-01-01 — Minimum distance trial

Enabled the global 32-block minimum distance and temporary overlap logging in [structureessentials.json](../../config/structureessentials.json). Retained the stronghold exemption and added `dungeons_arise:*`, `dungeons_arise_seven_seas:*` and four exact Stargate Journey structure IDs.

- `sgjourney:stargate/milky_way/terra_stargate`
- `sgjourney:stargate/milky_way/buried/buried_stargate`
- `sgjourney:stargate/milky_way/buried/buried_stargate_desert`
- `sgjourney:stargate/milky_way/buried/buried_stargate_badlands`

Exemptions prevent this check from vetoing those structures. They do not reserve a future gate location or settle conflicts between exempt structures. The distance check can suppress unrelated structures in any dimension. Keep automatic biome compatibility disabled. Review generation cost and overlap logs under [Issue 19](../Issues.md#19-when-dungeons-arise-placement).
