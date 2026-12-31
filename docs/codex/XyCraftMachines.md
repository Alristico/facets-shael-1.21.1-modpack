[Modpack Codex](ModpackCodex.md) · [XyCraft World](XyCraftWorld.md)

# XyCraft Machines

## Ore production

The 159 installed XyCraft Machines recipe definitions include five Ore Tap recipes. None directly outputs a suppressed ore block. The ore slurry route uses a geyser to produce 100 mB in 100 ticks. The refinery takes 100 mB of slurry and 100 mB of a second fluid for 100 ticks.

| Second fluid tag | Output |
|---|---|
| `c:nitrogens` | 1 XyCraft World aluminum ingot |
| `c:water` | 1 vanilla raw copper |
| `c:sulfuric_acids` | 1 vanilla raw gold |
| `c:steam` | 1 vanilla raw iron |

Check these against the running machines. Aluminum ingots remain under the [industrial review](IndustrialRecipes.md). The separate Combiner integration was the direct source of competing aluminum ore blocks.

## Combiner

XyCraft Machines supplies both aluminum recipes for the [Mekanism Combiner](Mekanism.md#combiner). The [two overrides](../../kubejs/data/xycraft_machines/recipe/compat/mek/processing/aluminum/ore) replace XyCraft World aluminum with the matching AllTheOres stone or deepslate ore. They retain the Mekanism loading condition, eight raw aluminum from the shared tag and one matching cobblestone base.
