"""Check the initial industrial recipe scope against local JARs without changing them."""
from pathlib import Path
from zipfile import ZipFile
import json
import re

root = Path(__file__).resolve().parents[1]
config = root / "config/almostunified"
policy = json.loads((config / "unification/materials.json").read_bytes())


def require(test, message):
    if not test:
        raise ValueError(message)


def included(value, key):
    return not any(re.fullmatch(pattern, value) for pattern in policy[key])


metals = ("tin", "osmium")
tags = {"c:ingots/" + metal: set() for metal in metals}
require(set(policy["tags"]) == tags.keys(), "Review changed material groups")
require(not policy["loot_unification"] and not policy["recipe_viewer_hiding"], "Review hiding or loot")
require(not json.loads((config / "startup.json").read_bytes())["world_gen_unification"], "Review worldgen")
require(".*" in json.loads((config / "duplicates.json").read_bytes())["ignored_recipe_types"], "Review duplicates")
expected = {}
for metal in metals:
    base = f"mekanism:processing/{metal}/ingot/from_"
    expected[base + "block"] = metal, "crafting_shapeless", 9
    expected[base + "nuggets"] = metal, "crafting_shaped", 1
    for method in ("smelting", "blasting"):
        for source in ("raw", "dust", "ore"):
            expected[base + source + "_" + method] = metal, method, 1
        expected[f"create:{method}/ingot_{metal}_compat_mekanism"] = metal, method, 1

seen = set()
checked = 0
for jar in (root / "mods").glob("*.jar"):
    with ZipFile(jar) as mod:
        for name in mod.namelist():
            if name in ("data/c/tags/item/ingots/tin.json", "data/c/tags/item/ingots/osmium.json"):
                tags["c:ingots/" + Path(name).stem].update(json.loads(mod.read(name))["values"])
            match = re.fullmatch(r"data/([^/]+)/recipe/(.+)\.json", name)
            if not match:
                continue
            checked += 1
            rid = ":".join(match.groups())
            if not included(rid, "ignored_recipe_ids"):
                continue
            require(rid in expected and rid not in seen, rid)
            recipe = json.loads(mod.read(name))
            metal, method, count = expected[rid]
            require(recipe["type"] == "minecraft:" + method and included(recipe["type"], "ignored_recipe_types"), rid)
            result = recipe.pop("result")
            require(result.get("count", 1) == count and result["id"] == "mekanism:ingot_" + metal, rid)
            require("ingot_" + metal not in str(recipe) and "ingots/" + metal not in str(recipe), rid)
            if method == "crafting_shaped":
                require(sum(len(row.strip()) for row in recipe["pattern"]) == 9, rid)
                require(all("nugget" in str(v) for v in recipe["key"].values()), rid)
            if method == "crafting_shapeless":
                require(recipe["ingredients"] == [{"item": "mekanism:block_" + metal}], rid)
            seen.add(rid)
require(seen == expected.keys(), str(expected.keys() - seen))
for metal in metals:
    tag = "c:ingots/" + metal
    require(tags[tag] == {"mekanism:ingot_" + metal, "alltheores:" + metal + "_ingot"}, tag)
    order = policy["mod_priorities"]
    require(order.index("alltheores") < order.index("mekanism"), tag)
    require(policy["priority_overrides"].get(tag, "alltheores") == "alltheores", tag)
print(f"Static check passed: {len(seen)} reviewed recipes across {checked} recipe paths.")
