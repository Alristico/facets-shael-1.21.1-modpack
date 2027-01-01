"""Check or regenerate Shael's Dungeons2 boss chest data overrides."""

import argparse
import gzip
import json
from pathlib import Path
import re
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
MARKER = "dungeons2:chest_marker"


def marker_rule(facing):
    state = {"Name": MARKER, "Properties": {"facing": facing}}
    return {
        "input_predicate": {"predicate_type": "minecraft:blockstate_match", "block_state": state},
        "location_predicate": {"predicate_type": "minecraft:always_true"},
        "output_state": state,
        "block_entity_modifier": {"type": "minecraft:append_static", "data": {"treasure": False}},
    }


def read_data(jar, path):
    # The bundled processor and pool files contain whole-line comments.
    raw = jar.read(path).decode("utf-8")
    return json.loads(re.sub(r"(?m)^[ \t]*//.*$", "", raw))


def overrides(jar):
    for size in ("small", "medium", "large"):
        key = f"classic_boss_weathering_{size}"
        room = f"end_rooms/classic/{size}_boss_1"
        pool = read_data(jar, f"data/dungeons2/worldgen/template_pool/end_rooms/classic/{size}/normal.json")
        entries = [row["element"] for row in pool["elements"]]
        if len(entries) != 1 or entries[0]["location"] != f"dungeons2:{room}" or entries[0]["processors"] != f"dungeons2:{key}":
            raise ValueError(f"Review changed pool for {size}")
        template = gzip.decompress(jar.read(f"data/dungeons2/structure/{room}.nbt"))
        if template.count(b"\x01\x00\x08treasure\x01") != 1 or b"\x01\x00\x04boss\x01" not in template:
            raise ValueError(f"Review changed chest markers in {room}")
        path = f"data/dungeons2/worldgen/processor_list/{key}.json"
        data = read_data(jar, path)
        processors = data["processors"]
        index, = (i for i, p in enumerate(processors) if p["processor_type"] == "dungeons2:chest")
        loot = f"chests/classic_boss_{size}"
        if processors[index]["boss_loot_table"] != f"dungeons2:{loot}":
            raise ValueError(f"Review boss loot in {path}")
        jar.getinfo(f"data/dungeons2/loot_table/{loot}.json")
        # Keep the marker and its boss flag so Dungeons2 handles loot and rotation.
        processors.insert(index, {
            "processor_type": "minecraft:rule",
            "rules": [marker_rule(side) for side in ("north", "east", "south", "west")],
        })
        yield ROOT / "kubejs" / path, data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="refresh the three boss processor lists")
    args = parser.parse_args()
    source, = (ROOT / "mods").glob("dungeons2-neoforge-*.jar")
    with ZipFile(source) as jar:
        expected = dict(overrides(jar))
    for path, data in expected.items():
        if args.write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        if json.loads(path.read_bytes()) != data:
            raise ValueError(f"Unexpected processor changes in {path}")
    print(f"Verified {len(expected)} boss processor lists against {source.name}")


if __name__ == "__main__":
    main()
