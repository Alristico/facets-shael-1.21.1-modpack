[Modpack Codex](ModpackCodex.md) · [Ore generation](OreGeneration.md)

# Immersive Engineering

## Excavator

The startup preference lists Immersive Engineering first. Tagged ore rolls could select blocks suppressed in terrain. To avoid changing unrelated processing, Shael uses explicit AllTheOres stone blocks for 11 rolls in six of 25 mineral mix definitions. The original recipe IDs, relative chances, spoils, weights, failure rates, biome filters and optional conditions remain intact.

| Mix | AllTheOres outputs |
|---|---|
| [Sphalerite](CreateAddition.md) | Zinc |
| Galena | Lead, silver |
| Laterite | Aluminum, nickel |
| Pentlandite | Nickel, platinum, osmium |
| Uraninite | Uranium, lead |
| Wolframite | Tin, only if the mix loads |

Wolframite still requires a nonempty tungsten ore tag. No installed JAR supplied that item tag. Do not enable the deposit just to test tin. Check active mixes in JEI and collect output from an existing deposit. Run `python tools/shael_excavator.py` to compare against installed mixes. Use `--write` only after reviewing upstream changes.

## Processing checks

The audit found 39 Crusher, 15 Arc Furnace and 15 hammer crushing definitions with ore tag inputs, including conditional recipes. No processing recipes or global material preferences changed. Compare these overlapping definitions in JEI and test which recipe runs with AllTheOres inputs. Record actual energy use, timing and output IDs before changing material groups.

| Input | Immersive Engineering definition | AllTheOres definition |
|---|---|---|
| Crusher, 1 osmium ore | 6,000 FE, 2 tagged osmium dust | 51,200 FE, 2 osmium dust plus 30% chance of iridium dust |
| Arc Furnace, 1 raw osmium | 25,600 FE, 100 ticks, 1 ingot plus 50% chance of another | 51,200 FE, 100 ticks, 2 ingots plus 50% chance of another |

These are recipe values. Confirm actual behavior before treating either yield as guaranteed.

## 2026-12-30 — Ore generation

Suppress bauxite, both nickel features, lead, silver and uranium. Preserve excavator mineral veins. Shael uses biome modifiers for consistency.

[Generated definitions](../../kubejs/data/immersiveengineering/neoforge/biome_modifier) follow the shared ore priority. Static checks and [fresh terrain checks](OreGeneration.md#saved-world-checks) passed in the sampled areas. Update the generator before changing these files.
