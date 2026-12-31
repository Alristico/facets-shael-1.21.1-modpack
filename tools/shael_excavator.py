"""Validate the Excavator overrides against installed mineral mixes."""

import argparse
import json
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
MIXES = {
    "createaddition/recipe/compat/immersiveengineering/sphalerite": ["zinc"],
    "immersiveengineering/recipe/mineral/galena": ["lead", "silver"],
    "immersiveengineering/recipe/mineral/laterite": ["aluminum", "nickel"],
    "immersiveengineering/recipe/mineral/pentlandite": ["nickel", "platinum", "osmium"],
    "immersiveengineering/recipe/mineral/uraninite": ["uranium", "lead"],
    "immersiveengineering/recipe/mineral/wolframite": ["tin"],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the reviewed mixes")
    args = parser.parse_args()
    expected = {}
    sources = {f"data/{key}.json": metals for key, metals in MIXES.items()}
    ores, = (ROOT / "mods").glob("alltheores-*.jar")
    with ZipFile(ores) as jar:
        blocks = set(jar.namelist())
    for mod in (ROOT / "mods").glob("*.jar"):
        with ZipFile(mod) as jar:
            for name in sources.keys() & set(jar.namelist()):
                recipe = json.loads(jar.read(name))
                if name in expected or recipe["type"] != "immersiveengineering:mineral_mix":
                    raise ValueError(f"Review conflicting recipe {name}")
                changed = []
                for roll in recipe["ores"]:
                    for metal in sources[name]:
                        if roll["output"] != {"tag": f"c:ores/{metal}"}:
                            continue
                        if f"assets/alltheores/blockstates/{metal}_ore.json" not in blocks:
                            raise ValueError(f"Missing AllTheOres block for {metal}")
                        roll["output"] = {"id": f"alltheores:{metal}_ore"}
                        changed.append(metal)
                if changed != sources[name]:
                    raise ValueError(f"Review changed ore rolls in {name}")
                expected[name] = recipe
    if sources.keys() != expected.keys():
        raise ValueError(f"Missing mineral mixes: {sources.keys() - expected.keys()}")
    for name, recipe in expected.items():
        file = ROOT / "kubejs" / name
        if args.write:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(json.dumps(recipe, indent=2) + "\n", encoding="utf-8")
        if json.loads(file.read_bytes()) != recipe:
            raise ValueError(f"Unexpected mineral mix changes in {file}")
    print(f"Verified {len(expected)} mixes and {sum(map(len, sources.values()))} ore rolls")


if __name__ == "__main__":
    main()
