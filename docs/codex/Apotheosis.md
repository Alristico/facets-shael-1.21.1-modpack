[Modpack Codex](ModpackCodex.md) · [Sparse Structures](SparseStructures.md) · [Apothic Compats](ApothicCompats.md)

# Apotheosis

## 2027-01-01 — When Dungeons Arise protection

The [tower set override](../../kubejs/data/apotheosis/worldgen/structure_set/towers.json) prevents tower starts within eight chunks on both horizontal axes of a `dungeons_arise:major_structures` candidate. Priority runs one way. Major candidates reserve space even when biome checks reject them. Pieces extending beyond the buffer can still intersect.

Compared with Apotheosis 8.9.1, only the exclusion changed. The four equally weighted variants are `tower_leaf`, `tower_main`, `tower_sand` and `tower_spruce`. They share one grid. Sparse Structures scales spacing and separation from 26/18 to 36/25 chunks, about one candidate per 1,296 chunks before exclusions and terrain checks. Boss dungeons and rogue spawners are separate features.

Validate newly generated terrain under [Issue 19](../Issues.md#19-when-dungeons-arise-placement). Existing terrain retains its original structures.
