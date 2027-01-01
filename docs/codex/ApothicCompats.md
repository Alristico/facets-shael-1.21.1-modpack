[Modpack Codex](ModpackCodex.md) · [Apotheosis](Apotheosis.md) · [Mekanism](Mekanism.md)

# Apothic Compats

## 2027-01-01 — Osmium salvage

The [armor](../../kubejs/data/apothic_compats/recipe/salvaging/mekanismtools/osmium_armor.json) and [tool](../../kubejs/data/apothic_compats/recipe/salvaging/mekanismtools/osmium_tools.json) overrides replace `mekanism:ingot_osmium` with `alltheores:osmium_ingot`. These recipes fall outside the [Almost Unified](AlmostUnified.md) selection.

Compared both files with 0.2.6.1. The Mekanism Tools loading condition, four armor inputs, five tool inputs and original yields of 1–3 and 0–1 ingots respectively are unchanged. Runtime checks remain in [Issue 2](../Issues.md#2-unify-industrial-recipes).

## Progression testing

Preserve all six Allthemodium, Vibranium and Unobtainium recipes. The 27 affixed loot entries and three melee gear sets target Pinnacle. Salvaging itself has no tier check and returns 2–3 ingots per armor piece or 1–2 per tool. Gear obtained elsewhere could bypass mining requirements. Test loot and repeated invader drops under [Issue 4](../Issues.md#4-check-loot-and-special-uses) before changing yields or availability.
