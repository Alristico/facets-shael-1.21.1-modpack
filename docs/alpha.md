# Shael 1.21.1 release guide

The first candidate is 0.1.0 Alpha for Minecraft 1.21.1 and NeoForge 21.1.269. Use a numeric version in [manifest.json](../manifest.json). Select Alpha when uploading the candidate. Confirm the project name, author and next unused version before distribution.

## Build

Use Git and Python 3.11 or later from the repository root. No extra Python packages are needed.

| Command | Purpose |
|---|---|
| `python -B tools/build.py` | Check the installed CurseForge profile, JAR sizes and SHA-1 values, ore overrides and package contents. |
| `python -B tools/build.py --refresh` | Refresh manifest pins after reviewing mod changes, then build. Inspect the resulting manifest diff. |
| `python -B tools/build.py --from-manifest` | Build from a clean Git checkout using existing pins. This skips local JAR and ore regeneration checks. |

The builder replaces the matching ZIP in `releases/`. Preserve previously distributed builds and increment the manifest version before the next release. The ZIP contains the manifest and overrides. CurseForge resolves mod files using project and file IDs. Local verification cannot establish remote availability.

## Git review

Run `git status --short -uall` and `git diff --cached --stat`. The builder also sees new non-ignored files. Review new configs for personal data before staging. Confirm the branch and destination with `git branch -vv` and `git remote -v`. The intended repository is `Alristico/facets-shael-1.21.1-modpack` on GitHub.

Keep saves, logs, JARs, caches, release ZIPs, launcher metadata and live client options local. Maintain the [Draconic Evolution defaults](../tools/DraconicEvolution.cfg) and [resource pack selection](../tools/options.txt) independently of local preferences. Review new ore providers against the [ore policy](codex/OreGeneration.md) before refreshing the manifest.

## Clean import

1. Import the generated ZIP into a separate CurseForge profile. Check the loader, mod count and downloads. Never overwrite the development instance for this test.
2. Launch twice. Check Runelic, KubeJS, Almost Unified and the client resource order. Verify Jade and the Bloodwood and NeoVitae fixes.
3. Create a fresh world. Check `/datapack list enabled` for `shael-compat`, verify the 13 imperfect rituals in JEI and sample fresh terrain. Record results in [Issues](Issues.md).
4. Review the [submission guidance](https://support.curseforge.com/support/solutions/articles/9000197908) and the [open issues](Issues.md). Upload the tested ZIP with release notes. A GitHub source archive is not the import package.
