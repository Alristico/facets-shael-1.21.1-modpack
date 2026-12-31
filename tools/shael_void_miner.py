"""Check or regenerate Shael's Environmental Tech ore output overrides."""

import argparse
import json
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "data/envirotech/recipe/envirotech/void_miner_drops/ore/"
MATERIALS = """aluminum cinnabar fluorite iridium lead nickel osmium peridot
platinum ruby salt sapphire silver sulfur tin uranium zinc""".split()
OUTPUTS = {name: f"alltheores:{name}_ore" for name in MATERIALS}
OUTPUTS.update(copper="minecraft:copper_ore", yellorite=OUTPUTS["uranium"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="refresh managed recipes")
    args = parser.parse_args()
    tech, = (ROOT / "mods").glob("envirotech-*.jar")
    ores, = (ROOT / "mods").glob("alltheores-*.jar")
    recipes = {}
    found = set()
    with ZipFile(tech) as source, ZipFile(ores) as blocks:
        paths = [p for p in source.namelist() if p.startswith(PREFIX) and p.endswith(".json")]
        for path in paths:
            drop = json.loads(source.read(path))
            item = drop["item"]
            material = item.get("raw:item_tag", "").removeprefix("c:ores/")
            if material not in OUTPUTS:
                continue
            if (drop["type"] != "envirotech:void_miner_drops"
                    or item["raw:item_tag"] != f"c:ores/{material}"
                    or set(item) - {"raw:item_tag", "count", "selector"}
                    or Path(path).stem != material or material in found):
                raise ValueError(f"Review changed recipe {path}")
            output = OUTPUTS[material]
            if output.startswith("alltheores:"):
                blocks.getinfo(f"assets/alltheores/blockstates/{output.split(':')[1]}.json")
            found.add(material)
            drop["item"] = {"raw:item": output, "count": item["count"]}
            recipes[ROOT / "kubejs" / path] = drop

    if found != OUTPUTS.keys():
        raise ValueError(f"Missing ore recipes: {OUTPUTS.keys() - found}")
    for file, expected in recipes.items():
        if args.write:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(json.dumps(expected, indent=2) + "\n", encoding="utf-8")
        if json.loads(file.read_text(encoding="utf-8")) != expected:
            raise ValueError(f"Override differs from expected recipe: {file}")
    print(f"Checked {len(recipes)} overrides against {len(paths)} ore recipes in {tech.name}")


if __name__ == "__main__":
    main()
