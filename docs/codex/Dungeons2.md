[Modpack Codex](ModpackCodex.md) · [Treasure2](Treasure2.md)

# Dungeons2

## 2026-12-31 — Boss chest generation

While generating Overworld chunk (33, -50), Dungeons2 3.0.2 called Treasure2 5.2.2 to create a chest. Its biome lookup requested chunk (35, -51) beyond the permitted generation range.

The [three processor lists](../../kubejs/data/dungeons2/worldgen/processor_list) insert a vanilla rule immediately before the Dungeons2 chest processor. It sets the chest marker’s `treasure` flag to false, preserving its facing and separate `boss` flag. Dungeons2 should supply its normal size-specific boss loot without the extra Treasure2 rewards. Independent Treasure2 structures and wishing wells are unchanged.

Run `python -B tools/shael_boss_chests.py` after updates. Review changes to boss pools, templates and marker handling before regenerating with `--write`. Remove the overrides when upstream chest generation is safe.

Static checks matched all three marker orientations and verified the original processors and loot references. On January 1 at 08:26, the two crash-related chunks reached full status. The saved large boss room contains the marker rule immediately before the chest processor. The player opened the Lootr chest at (564, -20, -799) and confirmed its original rewards.

## 2027-01-01 — Large boss bonus

The [large boss loot table](../../kubejs/data/dungeons2/loot_table/chests/classic_boss_large.json) keeps all four original pools and adds one roll. A 50% chance selects the built-in `artifacts:artifact` table with its own weights and eligibility rules. Otherwise one member of `#relics:relic` is chosen uniformly. Small and medium loot tables are unchanged. Compare the original pools after Dungeons2 updates.

Static checks verified both references. The player confirmed the bonus in game. To retest after updates, use `/loot give @s loot dungeons2:chests/classic_boss_large`.
