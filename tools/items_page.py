#!/usr/bin/env python3
"""Makes the data of the website's Items page: every item of the game, its recipes, and who makes it in the village.

    python tools/items_page.py <export.json> <mod> <minecraft.jar>

<export.json> is an export of the running game (Minecraft with Oppidum): its items, its recipes with their ingredients,
and what each workshop of a village makes, with which recipes and from which level. <mod> is an Oppidum .jar or a folder
with the same content, and <minecraft.jar> the client of Minecraft 1.21.1, both for names, models and textures.

Writes site/items/items.json and site/items/icons.webp, with the icon of every item. site/hooks.py makes the page from
these files.

Needs Pillow and PyYAML (pip install pillow pyyaml).
"""
import json
import os
import re
import sys
import zipfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import yaml
from PIL import Image

import recipe_images

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "site" / "items"
COLUMNS = 40  # Icons per row of icons.webp.
recipe_images.SCALE = 2  # Icons of 32 x 32 pixels.

DYES = {"white": 0xF9FFFE, "orange": 0xF9801D, "magenta": 0xC74EBD, "light_blue": 0x3AB3DA, "yellow": 0xFED83D,
        "lime": 0x80C71F, "pink": 0xF38BAA, "gray": 0x474F52, "light_gray": 0x9D9D97, "cyan": 0x169C9C,
        "purple": 0x8932B8, "blue": 0x3C44AA, "brown": 0x835432, "green": 0x5E7C16, "red": 0xB02E26, "black": 0x1D1D21}
GRASS, LEAVES, WATER, LEATHER = 0x7CBD6B, 0x48B518, 0x385DC6, 0xA06540
# The colors the game gives by code to gray textures: for a flat icon, the layer and its color; for a block, the color
# of the faces its model says to tint. The spawn eggs' colors come from the export.
TINTS = {**{f"leather_{piece}": {"layer0": LEATHER} for piece in ("helmet", "chestplate", "leggings", "boots",
                                                                "horse_armor")},
         **{item: {"layer0": GRASS} for item in ("short_grass", "fern", "tall_grass", "large_fern")},
         **{item: {"layer0": WATER} for item in ("potion", "splash_potion", "lingering_potion", "tipped_arrow")},
         "vine": {"layer0": LEAVES}, "lily_pad": {"layer0": 0x71C35C}, "filled_map": {"layer1": 0x46402E},
         "firework_star": {"layer1": 0x8A8A8A}}
BLOCK_TINTS = {"grass_block": GRASS, "spruce_leaves": 0x619961, "birch_leaves": 0x80A755, "mangrove_leaves": 0x92C648,
               **{f"{wood}_leaves": LEAVES for wood in ("oak", "jungle", "acacia", "dark_oak")}}
# Items the game draws by code: their model in tools/ingredients/, and its textures when they are not the model's own.
OWN_MODELS = {"chest": ("chest", {}), "trapped_chest": ("chest", {"chest": "minecraft:entity/chest/trapped"}),
              "ender_chest": ("chest", {"chest": "minecraft:entity/chest/ender"}),
              **{item: (item, {}) for item in ("shulker_box", "conduit", "creeper_head", "wither_skeleton_skull",
                                               "skeleton_skull", "zombie_head", "player_head", "piglin_head",
                                               "dragon_head", "decorated_pot", "shield")},
              **{f"{dye}_shulker_box": ("shulker_box", {"box": f"minecraft:entity/shulker/shulker_{dye}"})
                 for dye in DYES},
              **{f"{dye}_bed": ("bed", {"bed": f"minecraft:entity/bed/{dye}"}) for dye in DYES},
              **{f"{dye}_banner": ("banner", {"cloth": f"tint={color}:entity/banner_base"})
                 for dye, color in DYES.items()}}
# Where a recipe is made, in the order the page names them. "axe": stripping a log by hand.
STATIONS = {"minecraft:crafting": "crafting", "minecraft:stonecutting": "stonecutting", "minecraft:smelting": "smelting",
            "minecraft:blasting": "blasting", "minecraft:smoking": "smoking",
            "minecraft:campfire_cooking": "campfire", "minecraft:smithing": "smithing"}
ORDER = [*STATIONS.values(), "axe"]
COOKING = {"smelting", "blasting", "smoking", "campfire"}


class Source(recipe_images.Source):
    """The files of the mod, and textures with a tint: "tint=<color>:<path>"."""

    def texture(self, reference):
        space, _, path = reference.rpartition(":")
        if not space.startswith("tint="):
            return super().texture(reference)
        color = int(space[5:])
        image = super().texture("minecraft:" + path)
        channels = image.split()
        tinted = [channel.point(lambda value, part=color >> shift & 255: value * part // 255)
                  for channel, shift in zip(channels, (16, 8, 0))]
        return Image.merge("RGBA", (*tinted, channels[3]))

    def model(self, reference):
        if isinstance(reference, dict):
            return reference  # Already read, and tinted.
        model = super().model(reference)
        for element in model.get("elements", []):
            for face in element["faces"].values():
                if face["texture"] in model["textures"]:  # The heavy core's model leaves out the "#".
                    face["texture"] = "#" + face["texture"]
        return model


def open_sources(mod, minecraft, egg_colors):
    global source, eggs
    eggs = egg_colors
    source = Source(Path(mod))
    jar = zipfile.ZipFile(minecraft)

    def vanilla(path):
        try:
            return jar.read("assets/minecraft/" + path)
        except KeyError:
            raise LookupError(f"{path} is not in Minecraft's files")
    recipe_images.vanilla = vanilla


def icon(item):
    space, _, path = item.partition(":")
    try:
        if space == "minecraft" and path in OWN_MODELS:
            name, textures = OWN_MODELS[path]
            model = source.model(f"own:{name}")
            model["textures"].update(textures)
            return recipe_images.draw_model(source, model), None
        return tinted_icon(item, path), None
    except (LookupError, FileNotFoundError) as error:
        return None, f"{item}: {error}"


def tinted_icon(item, path):
    model = source.model(f"{item.partition(':')[0]}:item/{path}")
    textures = model["textures"]
    layers = TINTS.get(path, {}) if item.startswith("minecraft:") else {}
    if item in eggs:
        layers = {"layer0": eggs[item][0], "layer1": eggs[item][1]}
    for layer, color in layers.items():
        textures[layer] = f"tint={color}:{textures[layer].rpartition(':')[2]}"
    if item == "minecraft:wolf_armor":
        del textures["layer1"]  # Only shown once dyed.
    if item.startswith("minecraft:") and path in BLOCK_TINTS:
        for face in (face for element in model["elements"] for face in element["faces"].values()):
            if "tintindex" in face:
                name = face["texture"]
                while name.startswith("#"):
                    name = textures[name[1:]]
                face["texture"] = f"tint={BLOCK_TINTS[path]}:{name.rpartition(':')[2]}"
    return recipe_images.draw_icon(source, model)


def names(export, mod, minecraft):
    """The English name of each item, and what tells apart those that share one (a music disc: its song)."""
    text = json.loads(zipfile.ZipFile(minecraft).read("assets/minecraft/lang/en_us.json"))
    text.update(Source(Path(mod)).json("assets/oppidum/lang/en_us.json"))
    named = {item["id"]: text[item["key"]] for item in export["items"] if item["id"] != "minecraft:air"}
    both = [(item.partition(":")[0], name) for item, name in named.items()]  # The page shows each item's origin.
    shared = {pair for pair in both if both.count(pair) > 1}
    details = {}
    for item, name in named.items():
        if (item.partition(":")[0], name) not in shared:
            continue
        path = item.partition(":")[2]
        trim = re.fullmatch(r"(\w+)_armor_trim_smithing_template", path)
        detail = (text.get(f"trim_pattern.minecraft.{trim[1]}") if trim else text.get(f"item.minecraft.{path}.desc")
                  or text.get(f"upgrade.minecraft.{path.removesuffix('_smithing_template')}"))
        details[item] = detail or path.replace("_", " ").capitalize()
    return {item: f"{name} ({details[item]})" if item in details else name for item, name in named.items()}, text


def workplaces(text):
    """Each workshop's job in the game's files: the ids and names of its job and building in the wiki."""
    def pages(folder):
        for page in (ROOT / "wiki" / folder).glob("*.md"):
            yield yaml.safe_load(page.read_text(encoding="utf-8").split("\n---", 1)[0][3:])
    buildings = {page["id"]: page["name"] for page in pages("buildings")}
    jobs = {page["name"]: page for page in pages("jobs")}
    found = {}
    for key, name in text.items():
        page = jobs.get(name) if key.startswith("job.oppidum.") else None
        if page:
            found[key.rpartition(".")[2]] = {"building": page["building"], "building_name": buildings[page["building"]],
                                             "job": page["id"], "job_name": name}
    return found


def nine(recipe):
    """The slots of a recipe, as in the crafting grid; a single row or column goes in the middle, as the game does."""
    slots = recipe["slots"]
    if "width" not in recipe:
        return slots
    width, height = recipe["width"], recipe["height"]
    grid = [[] for _ in range(9)]
    for index, slot in enumerate(slots):
        x, y = index % width + (width == 1), index // width + (height == 1)
        grid[y * 3 + x] = slot
    return grid


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    export = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    mod, minecraft = sys.argv[2:]
    named, text = names(export, mod, minecraft)
    places = workplaces(text)
    order = sorted(named, key=lambda item: (named[item].lower(), item))
    number = {item: index for index, item in enumerate(order)}

    recipes, by_id = {}, {}

    def add(recipe, station):
        slots = nine(recipe)
        content = json.dumps([slots, recipe["result"], recipe["count"]])
        kind = "cooking" if station in COOKING else station  # The same dish in a furnace or a smoker: one recipe.
        entry = recipes.setdefault((kind, content), {"stations": set(), "slots": slots, "result": recipe["result"],
                                                     "count": recipe["count"], "village": 0})
        entry["stations"].add(station)
        return entry

    jar = zipfile.ZipFile(minecraft)
    for recipe in sorted(export["recipes"], key=lambda recipe: recipe["id"]):
        if recipe["serializer"] == "minecraft:smithing_transform":  # Its three slots are only in the game's files.
            data = json.loads(jar.read(f"data/minecraft/recipe/{recipe['id'].partition(':')[2]}.json"))
            recipe["slots"] = [[data[slot]["item"]] for slot in ("template", "base", "addition")]
        if recipe["result"] and recipe["slots"]:  # Not the recipes the game works out by code, such as dyeing armor.
            by_id[recipe["id"]] = add(recipe, STATIONS[recipe["type"]])
    makers = {}
    for maker in export["makers"]:
        makers[number[maker["item"]]] = [maker["job"], maker["level"], int(maker["known"])]
        for rank, recipe in enumerate(maker["recipes"], 1):  # The one the village prefers first.
            entry = by_id.get(recipe["id"]) or add(recipe, "axe")
            entry["village"] = rank

    colors = {item["id"]: item["colors"] for item in export["items"] if "colors" in item}
    with ProcessPoolExecutor(max(1, (os.cpu_count() or 2) // 2), initializer=open_sources,
                             initargs=(mod, minecraft, colors)) as pool:
        icons = list(pool.map(icon, order, chunksize=16))
    side = recipe_images.ICON * recipe_images.SCALE
    sheet = Image.new("RGBA", (COLUMNS * side, -(-len(order) // COLUMNS) * side))
    place, problems = {}, []
    for index, (item, (image, problem)) in enumerate(zip(order, icons)):
        if problem:
            problems.append(problem)
            continue
        sheet.paste(image, (index % COLUMNS * side, index // COLUMNS * side))
        place[item] = index
    OUTPUT.mkdir(parents=True, exist_ok=True)
    sheet.save(OUTPUT / "icons.webp", lossless=True, method=6)

    choices = {}  # Each list of items a slot accepts, once.

    def choice(slot):
        key = tuple(number[item] for item in slot)
        return choices.setdefault(key, len(choices))

    lines = [[number[entry["result"]], entry["count"], sorted(entry["stations"], key=ORDER.index),
              [choice(slot) if slot else -1 for slot in entry["slots"]], int(entry["village"] > 0)]
             for entry in sorted(recipes.values(), key=lambda entry: (number[entry["result"]], entry["village"] or 99))]
    data = {
        "columns": COLUMNS,
        "workplaces": {job: places[job] for job in sorted({maker[0] for maker in makers.values()})},
        "items": [[item if item.startswith("oppidum:") else item.partition(":")[2], named[item], place.get(item, -1)]
                  for item in order],
        "choices": [list(key) for key in choices],
        "recipes": lines,
        "makers": makers,
    }
    # One line per item and per recipe: a new version of the game shows what it changed.
    parts = [f'"{key}": ' + ("[\n" + ",\n".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) for row in value)
                             + "\n]" if isinstance(value, list) else json.dumps(value, ensure_ascii=False,
                                                                                separators=(",", ":")))
             for key, value in data.items()]
    (OUTPUT / "items.json").write_text("{\n" + ",\n".join(parts) + "\n}\n", encoding="utf-8", newline="\n")
    print(f"{len(order)} items, {len(lines)} recipes, {len(makers)} made by the village, {len(place)} icons")
    for problem in problems:
        print(problem, file=sys.stderr)
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()
