[Modpack Codex](ModpackCodex.md)

# Pam's HarvestCraft 2 – Crops

## 2026-12-30 — Rabbit food

Crops 1.0.9 supplied a space before blackberryitem and uppercase paths for melon, sweet berries and glow berries. Minecraft rejected all 25 entries. The [replacement tag](../../moonlight-global-datapacks/shael-compat/data/minecraft/tags/item/rabbit_food.json) uses valid lowercase IDs. We chose the edible melon slice because the original MELON entry was ambiguous.

The [filter](../../moonlight-global-datapacks/shael-compat/pack.mcmeta) prevents the malformed file from being parsed. It also hides lower-priority copies of this exact tag. The replacement includes all three vanilla foods, 31 entries from Pam's Trees 1.0.9 and 25 corrected Crops entries. All 59 are unique and have installed item models.

**Loading verified.** The test world opened without the `minecraft:rabbit_food` parsing error in the session ending at 16:00. Feeding rabbits carrots, apples, blackberries and melon slices remains untested.

Recheck contributors after updates. Remove the rabbit filter and replacement together when the upstream tag works.
