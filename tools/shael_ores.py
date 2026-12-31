"""Build or check Shael's ore overrides from the installed Shael mods only."""
import argparse
import json
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "kubejs/data"
PRIORITY = """minecraft alltheores allthemodium kubejs mekanism modern_industrialization
occultism industrialforegoing pneumaticcraft biggerreactors ae2 enderio utilitarian
actuallyadditions""".split()
SIZES = dict(cinnabar=6, iridium=6, nickel=6, platinum=6, lead=12,
             osmium=16, silver=16, zinc=16, tin=18, uranium=18)
# Each entry groups dedicated biome modifiers by the resource they supply.
GROUPS = {
    "mekanism": {k: [k] for k in "fluorite lead osmium salt tin uranium".split()},
    "immersiveengineering": dict(aluminum=["bauxite"], nickel=["nickel", "deep_nickel"],
                                  lead=["lead"], silver=["silver"], uranium=["uranium"]),
    "bigreactors": dict(uranium=["yellorite", "yellorite_deepslate"]),
    "xycraft_world": dict(aluminum=["ore_aluminum"]),
    "iceandfire": dict(silver=["silver_ore"], sapphire=["sapphire_ore"]),
    "create": dict(zinc=["zinc_ore"]),
    # Treasure2 gems gate wishing wells and keys. Keep their native ores separate.
}


def build():
    files = {}
    for jar in (ROOT / "mods").glob("*.jar"):
        with ZipFile(jar) as z:
            for path in z.namelist():
                if not path.startswith("data/") or not path.endswith(".json"):
                    continue
                if ("/neoforge/biome_modifier/" in path or
                        path.startswith("data/alltheores/worldgen/")):
                    files[path[5:]] = z.read(path)
    result = {}
    def modifier(mod, name):
        return f"{mod}/neoforge/biome_modifier/{name}.json"

    def read(path):
        return json.loads(files[path])

    providers = {}
    for mod, ores in GROUPS.items():
        for ore, names in ores.items():
            paths = [modifier(mod, name) for name in names]
            if not all(p in files for p in paths):
                raise ValueError(f"Review changed or missing modifiers: {paths}")
            providers.setdefault(ore, {})[mod] = paths
    shared = modifier("silentgems", "overworld_features")
    gems = read(shared)
    remove = []
    for ore in ("ruby", "sapphire", "silver", "peridot"):
        providers.setdefault(ore, {})["silentgems"] = []
    for ore in sorted(set(providers) | set(SIZES) | {"sulfur"}):
        choices = providers.get(ore, {})
        primary = modifier("alltheores", ore + "_overworld")
        if primary in files:
            feature = read(primary)["features"].split(":")[1]
            placed = read(f"alltheores/worldgen/placed_feature/{feature}.json")
            name = placed["feature"].split(":")[1]
            path = f"alltheores/worldgen/configured_feature/{name}.json"
            definition = read(path)
            if name != "ore_" + ore or definition["type"] != "minecraft:ore":
                raise ValueError(f"Review {path}")
            choices["alltheores"] = [primary]
            if ore in SIZES:
                definition["config"]["size"] = SIZES[ore]
                result[path] = definition
        winner = next((m for m in PRIORITY if m in choices), None)
        if winner is None:
            if len(choices) != 1:
                raise ValueError(f"No unambiguous priority for {ore}: {list(choices)}")
            winner = next(iter(choices))
        print(ore, winner)
        for mod, paths in choices.items():
            if mod == winner:
                continue
            for path in paths:
                result[path] = {"type": "neoforge:none"}
            if mod == "silentgems":
                feature = f"silentgems:overworld/{ore}_ore"
                if feature not in gems["features"]:
                    raise ValueError(feature)
                remove.append(feature)
    if remove:
        result[modifier("shael", "shared_gem_ores")] = dict(
            type="neoforge:remove_features", biomes=gems["biomes"],
            features=remove, steps=[gems["step"]])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    generated = build()
    manifest = ROOT / "tools/shael_ore_files.json"
    if manifest.exists():
        obsolete = set(json.loads(manifest.read_bytes())) - generated.keys()
        stale = [name for name in obsolete if (OUTPUT / name).exists()]
        if stale:
            raise SystemExit(f"Review obsolete overrides before regenerating: {stale}")
    if args.write:
        manifest.write_text(json.dumps(sorted(generated), indent=2) + "\n", encoding="utf8")
    for name, data in generated.items():
        path = OUTPUT / name
        if args.write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf8")
        if not path.exists() or json.loads(path.read_bytes()) != data:
            raise SystemExit(f"Missing or outdated: {path}")
    print(f"Verified {len(generated)} files")
