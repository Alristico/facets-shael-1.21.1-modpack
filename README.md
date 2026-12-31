# Facets Shael 1.21.1 Modpack

<!--
## AI Agent Instructions
For this file:
1. Do not make changes to this file unless explicitly instructed to by the user.
2. You may read this file for project information gathering.
3. Ensure you double-check any information acquired from this file, as the information may be outdated.
4. Keep section headers in this file succinct so table of contents entries are short.

For the Table Of Contents section:
1. If you edit this file, always update the Table Of Contents section.
2. Never include the "Table Of Contents" header in the table of contents.
3. Use spaces for indenting.
4. Indents are four spaces.
5. The table of contents entries should always use numbers.
5. Always ensure a horizontal line (the "----" line" follows the table of contents section.
-->
#### <ins>Table Of Contents</ins>

1. [Modpack Information](#modpack-information)
2. [Mods](#mods)
    1. [To Research](#to-research)
    2. [Maybe Remove](#maybe-remove)
    3. [To Be Configured](#to-be-configured)
3. [Ore Generation](#ore-generation)
    1. [Ore Precedence](#ore-precedence)
    2. [Ore Distribution](#ore-distribution)
    3. [Duplicate Generation](#duplicate-generation)
    4. [Treasure2 Exception](#treasure2-exception)
4. [Release Procedures](#release-procedures)
    1. [Set the Version](#set-the-version)
    2. [Build the ZIP](#build-the-zip)
    3. [Test and Publish](#test-and-publish)
5. [Modpack Codex](docs/codex/ModpackCodex.md)

----


## Modpack Information

Main modpack system versions.

| System    | Version  |
|-----------|----------|
| Minecraft | 1.21.1   |
| NeoForge  | 21.1.269 |


## Mods


### To Research
  
- AttributeFix
  Not sure we need this?
  
- FTB Quests
  Consider FTB Quests if Shael needs a quest system.

- Extra Hostile Neural Networks
  This might give us more late game options for generating loot?

- Mod Name Tooltip
  I think something else already adds mod names to tooltips?

- RightClickHarvest

- Leaves Be Gone

- Draconic Additions
  Might be a nice addon for Draconic. 
  
- Certain Questing Additions
  An addon for FTB Quests.  I might needs this when I add quests.

- Convenient Curios Container

- Structory

- Structory Towers


### Maybe Remove

- Overloaded Armor Bar
  The last update was in 2024. I can't imagine Neoforge and all the development since then didn't fix this already?


### To Be Configured

- No Hostiles Round Campfires


## Ore Generation

### Ore Precedence

Vanilla keeps its native ores. For interchangeable ores, the [ore generator](tools/shael_ores.py) selects the highest-ranked eligible provider when building the configuration. AllTheOres is the preferred source for 17 reviewed materials. [Treasure2 gemstones](#treasure2-exception) also generate separately. Adding a new provider requires reviewing and rebuilding the configuration.

| Priority | Mod                      |
|---------:|--------------------------|
|        1 | Minecraft                |
|        2 | AllTheOres               |
|        3 | AllTheModium             |
|        4 | KubeJS                   |
|        5 | Mekanism                 |
|        6 | Modern Industrialization |
|        7 | Occultism                |
|        8 | Industrial Foregoing     |
|        9 | PneumaticCraft           |
|       10 | Bigger Reactors          |
|       11 | Applied Energistics 2    |
|       12 | Ender IO                 |
|       13 | Utilitarian              |
|       14 | Actually Additions       |

### Ore Distribution

Shael adjusts vein sizes for ten ores. These values control generation in new chunks. Actual veins can contain fewer blocks.

| Ore      | AllTheOres default | Shael vein size |
|----------|-------------------:|----------------:|
| Cinnabar |                 27 |               6 |
| Iridium  |                 10 |               6 |
| Lead     |                 24 |              12 |
| Nickel   |                 24 |               6 |
| Osmium   |                 24 |              16 |
| Platinum |                 24 |               6 |
| Silver   |                 24 |              16 |
| Tin      |                 24 |              18 |
| Uranium  |                 24 |              18 |
| Zinc     |                 24 |              16 |

Aluminum, fluorite, peridot, ruby, salt, sapphire and sulfur retain their AllTheOres defaults.

### Duplicate Generation

Shael uses NeoForge biome modifiers to suppress these competing ore sources.

| Mod                   | Suppressed generation                                           |
|-----------------------|-----------------------------------------------------------------|
| Mekanism              | Fluorite, lead, osmium, salt, tin, uranium                      |
| Immersive Engineering | Aluminum (bauxite), nickel (both depths), lead, silver, uranium |
| Extreme Reactors      | Yellorite and deepslate yellorite                               |
| Ice and Fire          | Silver, sapphire                                                |
| XyCraft World         | Aluminum                                                        |
| Create                | Zinc                                                            |
| Silent Gems           | Overworld peridot, ruby, sapphire, silver                       |

Immersive Engineering's excavator deposits, Silent Gems' other gemstones and glowroses, and Create's striated terrain remain enabled.

### Treasure2 Exception

Shael keeps [Treasure2](docs/codex/Treasure2.md) ruby and sapphire ores alongside their AllTheOres counterparts. Both Treasure2 ores use their original Overworld settings of one placement attempt per chunk, a vein size of 3 and a height range of Y −50 to 6. Restoring generation affects newly generated chunks only.

Treasure2 rubies qualify for rare wishing well rewards and sapphires for epic rewards. Each key requires the matching Treasure2 gem. AllTheOres gems can be obtained through farming and conversion, so they do not qualify for these offerings or key recipes.

See the [Ore Generation Codex](docs/codex/OreGeneration.md) for per-mod changes, maintenance and testing.

## Release Procedures

Use Git Bash with Git and Python 3.11 or later. Open Git Bash in the project root, where [release.sh](release.sh) and [manifest.json](manifest.json) are located.

### Set the Version

Edit the **top-level `version` field in [manifest.json](manifest.json)**, directly below `"name": "Shael"`. For example, change `"version": "0.1.0"` to `"version": "0.1.1"`. Leave `minecraft.version`, the NeoForge loader ID and `manifestVersion` unchanged for a normal modpack release.

Use three numbers separated by periods. Select Alpha, Beta or Release on CurseForge. **Rebuilding the same version replaces its ZIP**, so preserve previously distributed archives and choose a new version before building.

### Build the ZIP

Choose one command. Each mode runs [the Python builder](tools/build.py) and creates a ZIP in `releases/`.

| Situation                                                   | Git Bash command                  |
|-------------------------------------------------------------|-----------------------------------|
| Build from the playable profile with unchanged mod versions | `bash release.sh`                 |
| Added, updated or removed mods in CurseForge                | `bash release.sh --refresh`       |
| Build from a Git checkout without installed mods            | `bash release.sh --from-manifest` |

After a mod change, review [ore generation](docs/codex/OreGeneration.md) before refreshing. The refresh command updates the manifest's project and file IDs and builds in one step. Review the manifest changes before committing. The Git checkout mode uses the existing pins and skips installed JAR and ore checks. Prefer a full profile build before publishing.

For version `0.1.1`, the output is `releases/Shael-1.21.1-0.1.1.zip`. Run `bash release.sh --help` for a summary. The script only builds locally.

### Test and Publish

1. Import the ZIP into a separate CurseForge profile. Follow the [clean import checklist](docs/alpha.md#clean-import) and review [open issues](docs/Issues.md).
2. Run `git status --short -uall`. The builder includes new, non-ignored overrides even before staging. Stage the manifest and all intended project changes, then review `git diff --cached --stat` and `git diff --cached -- manifest.json`. Keep the ZIP and local profile data out of Git.
3. Commit and push the tested source to GitHub. For example, use `git commit -m "Release Shael 1.21.1 v0.1.1"` and `git push origin main` with the actual release version and branch.
4. Upload the tested ZIP from `releases/` to the CurseForge project. Select Minecraft 1.21.1, NeoForge and the intended release type. Include the changes and known issues in the release notes.

