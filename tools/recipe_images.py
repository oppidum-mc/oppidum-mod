#!/usr/bin/env python3
"""Draws the crafting recipe images of the wiki.

    python tools/recipe_images.py <mod> [item_id ...]

<mod> is a released Oppidum .jar, or a folder with the same content (assets/ and data/). Without item ids, every recipe
shown in a wiki page is drawn again.

For each item, writes wiki/assets/recipes/<item_id>.png. In the pages, the text grid under the image is updated too, so
that both always show the same recipe.

The items of the mod are drawn from its own models and textures. The ingredients that come from Minecraft are drawn from
tools/ingredients/, which holds our own drawings: never put Minecraft's textures there.

Needs Pillow (pip install pillow).
"""
import io
import json
import math
import re
import sys
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
OUTPUT = WIKI / "assets" / "recipes"
INGREDIENTS = Path(__file__).resolve().parent / "ingredients"

SCALE = 3  # Size of a drawn pixel in the final image.
ICON = 16  # Side of an item icon, in drawn pixels.
SLOT = 20
PADDING = 7
SMOOTHING = 4  # 3D icons are drawn this many times larger, then reduced.

PANEL, PANEL_LIGHT, PANEL_EDGE = (222, 205, 170), (238, 225, 196), (92, 66, 40)
SLOT_FILL, SLOT_DARK, SLOT_LIGHT = (190, 168, 128), (134, 108, 72), (244, 234, 210)
ARROW = (122, 84, 46)

# Names that are not simply the id in plain words.
NAMES = {"logs": "Log", "signs": "Sign", "coals": "Coal", "axes": "Axe", "hoes": "Hoe", "wooden_doors": "Door",
         "wooden_fences": "Fence", "wooden_slabs": "Slab", "stone_tool_materials": "Cobblestone"}

SHADES = {"up": 1.0, "down": 0.5, "north": 0.66, "south": 0.66, "east": 0.84, "west": 0.84}
CUBE = [{"from": [0, 0, 0], "to": [16, 16, 16], "faces": {side: {"texture": "#" + side} for side in SHADES}}]
SIDES = ("north", "south", "east", "west")


class Source:
    """The files of the mod: a .jar or a folder."""

    def __init__(self, path):
        self.folder = None if path.is_file() else path
        self.jar = zipfile.ZipFile(path) if path.is_file() else None

    def read(self, name):
        return self.jar.read(name) if self.jar else (self.folder / name).read_bytes()

    def json(self, name):
        return json.loads(self.read(name).decode("utf-8"))

    def texture(self, reference):
        space, _, path = reference.rpartition(":")
        if space == "drawn":
            data = (INGREDIENTS / "textures" / f"{path}.png").read_bytes()
        elif space == "oppidum":
            data = self.read(f"assets/oppidum/textures/{path}.png")
        else:
            raise LookupError(f"texture {reference} is not ours")
        image = Image.open(io.BytesIO(data)).convert("RGBA")
        return image.crop((0, 0, image.width, min(image.width, image.height)))  # First frame, if animated.

    def model(self, reference):
        """The model with its parents merged: textures, elements, and whether it is a flat icon."""
        space, _, path = reference.rpartition(":")
        if space in ("", "minecraft"):
            if path in ("item/generated", "item/handheld"):
                return {"textures": {}, "flat": True}
            if path == "block/block":
                return {"textures": {}}
            if path == "block/cube_all":
                return {"textures": {side: "#all" for side in SHADES}, "elements": CUBE}
            if path == "block/cube_bottom_top":
                return {"textures": {**{side: "#side" for side in SIDES}, "up": "#top", "down": "#bottom"},
                        "elements": CUBE}
            raise LookupError(f"unknown model {reference}")
        if space == "drawn":
            own = json.loads((INGREDIENTS / f"{path}.json").read_text(encoding="utf-8"))
        else:
            own = self.json(f"assets/oppidum/models/{path}.json")
        model = self.model(own["parent"]) if "parent" in own else {"textures": {}}
        model["textures"] = {**model["textures"], **own.get("textures", {})}
        if "elements" in own:
            model["elements"] = own["elements"]
        return model


def rotate(point, axis, degrees):
    x, y, z = point
    c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
    if axis == "x":
        return x, y * c - z * s, y * s + z * c
    if axis == "y":
        return x * c + z * s, y, z * c - x * s
    return x * c - y * s, x * s + y * c, z


def corners(side, a, b):
    """The four corners of a face, in the order its texture is applied."""
    (x1, y1, z1), (x2, y2, z2) = a, b
    return {"up": ((x1, y2, z1), (x1, y2, z2), (x2, y2, z2), (x2, y2, z1)),
            "down": ((x1, y1, z2), (x1, y1, z1), (x2, y1, z1), (x2, y1, z2)),
            "north": ((x2, y2, z1), (x2, y1, z1), (x1, y1, z1), (x1, y2, z1)),
            "south": ((x1, y2, z2), (x1, y1, z2), (x2, y1, z2), (x2, y2, z2)),
            "west": ((x1, y2, z1), (x1, y1, z1), (x1, y1, z2), (x1, y2, z2)),
            "east": ((x2, y2, z2), (x2, y1, z2), (x2, y1, z1), (x2, y2, z1))}[side]


def default_uv(side, a, b):
    (x1, y1, z1), (x2, y2, z2) = a, b
    return {"up": (x1, z1, x2, z2), "down": (x1, 16 - z2, x2, 16 - z1), "north": (16 - x2, 16 - y2, 16 - x1, 16 - y1),
            "south": (x1, 16 - y2, x2, 16 - y1), "west": (z1, 16 - y2, z2, 16 - y1),
            "east": (16 - z2, 16 - y2, 16 - z1, 16 - y1)}[side]


def draw_model(source, model):
    """A 3D model seen as items are in an inventory."""
    size = ICON * SCALE * SMOOTHING
    unit = size / 16 * 0.625
    pixels, depths, textures = {}, {}, {}

    def texture(name):
        while name.startswith("#"):
            name = model["textures"][name[1:]]
        if name not in textures:
            textures[name] = source.texture(name)
        return textures[name]

    for element in model["elements"]:
        a, b, turn = element["from"], element["to"], element.get("rotation")
        for side, face in element["faces"].items():
            image = texture(face["texture"])
            texels = image.load()
            u1, v1, u2, v2 = face.get("uv") or default_uv(side, a, b)
            shift = face.get("rotation", 0) // 90
            points = []
            for x, y, z in corners(side, a, b):
                if turn:
                    ox, oy, oz = turn["origin"]
                    x, y, z = rotate((x - ox, y - oy, z - oz), turn["axis"], turn["angle"])
                    x, y, z = x + ox, y + oy, z + oz
                x, y, z = rotate(rotate((x - 8, y - 8, z - 8), "y", 225), "x", 30)
                points.append((size / 2 + x * unit, size / 2 - y * unit, z))
            texture_points = [(u1 if (i + shift) % 4 in (0, 1) else u2, v1 if (i + shift) % 4 in (0, 3) else v2)
                              for i in range(4)]
            # The view has no perspective: one corner and two edges are enough to place the whole face.
            (px, py, pz), (qx, qy, qz), (rx, ry, rz) = points[0], points[1], points[3]
            ax, ay, bx, by = qx - px, qy - py, rx - px, ry - py
            area = ax * by - ay * bx
            if area >= -1e-6:
                continue  # Seen from behind, or edge-on.
            tu, tv = texture_points[0]
            du, dv = texture_points[1][0] - tu, texture_points[1][1] - tv
            eu, ev = texture_points[3][0] - tu, texture_points[3][1] - tv
            xs, ys = [p[0] for p in points], [p[1] for p in points]
            for sy in range(max(0, math.floor(min(ys))), min(size, math.ceil(max(ys)))):
                for sx in range(max(0, math.floor(min(xs))), min(size, math.ceil(max(xs)))):
                    dx, dy = sx + 0.5 - px, sy + 0.5 - py
                    s, t = (dx * by - dy * bx) / area, (ax * dy - ay * dx) / area
                    if not (0 <= s <= 1 and 0 <= t <= 1):
                        continue
                    depth = pz + s * (qz - pz) + t * (rz - pz)
                    if depth <= depths.get((sx, sy), -1e9):
                        continue
                    u, v = (tu + s * du + t * eu) / 16, (tv + s * dv + t * ev) / 16
                    color = texels[min(image.width - 1, max(0, int(u * image.width))),
                                   min(image.height - 1, max(0, int(v * image.height)))]
                    if color[3] < 26:
                        continue
                    depths[sx, sy] = depth
                    pixels[sx, sy] = tuple(round(c * SHADES[side]) for c in color[:3]) + (255,)
    canvas = Image.new("RGBA", (size, size))
    target = canvas.load()
    for position, color in pixels.items():
        target[position] = color
    return canvas.resize((ICON * SCALE, ICON * SCALE), Image.Resampling.BOX)


def draw_icon(source, reference):
    model = source.model(reference)
    if "elements" in model:
        return draw_model(source, model)
    icon = Image.new("RGBA", (ICON * SCALE, ICON * SCALE))
    for layer in sorted(key for key in model["textures"] if key.startswith("layer")):
        image = source.texture(model["textures"][layer])
        icon.alpha_composite(image.resize(icon.size, Image.Resampling.NEAREST))
    return icon


def first(ingredient):
    """An ingredient that accepts several items is shown by the first one."""
    ingredient = ingredient[0] if isinstance(ingredient, list) else ingredient
    return ingredient.get("item") or ingredient["tag"]


def grid(recipe):
    """The nine slots, placed as the game does: a single row goes in the middle."""
    slots = [[None] * 3 for _ in range(3)]
    if recipe["type"] == "minecraft:crafting_shapeless":
        for index, ingredient in enumerate(recipe["ingredients"]):
            slots[index // 3][index % 3] = first(ingredient)
        return slots
    if recipe["type"] != "minecraft:crafting_shaped":
        raise LookupError(f"recipe type {recipe['type']} is not supported")
    pattern = recipe["pattern"]
    top, left = int(len(pattern) == 1), int(len(pattern[0]) == 1)
    for y, row in enumerate(pattern):
        for x, key in enumerate(row):
            if key != " ":
                slots[top + y][left + x] = first(recipe["key"][key])
    return slots


def name(ingredient):
    path = ingredient.rpartition(":")[2]
    return NAMES.get(path) or path.replace("_", " ").capitalize()


def text_grid(slots):
    rows = [[name(slot) if slot else "-" for slot in row] for row in slots]
    widths = [max(len(row[x]) for row in rows) for x in range(3)]
    return "\n".join(" | ".join(cell.center(width) for cell, width in zip(row, widths)).rstrip() for row in rows)


def draw_recipe(source, recipe):
    slots = grid(recipe)
    arrow, result_slot = 24, 26
    width = PADDING * 2 + SLOT * 3 + arrow + result_slot
    height = PADDING * 2 + SLOT * 3
    image = Image.new("RGBA", (width, height))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((0, 0, width - 1, height - 1), 4, PANEL_EDGE)
    draw.rounded_rectangle((1, 1, width - 2, height - 2), 3, PANEL_LIGHT)
    draw.rounded_rectangle((2, 2, width - 2, height - 2), 3, PANEL)

    def slot(x, y, side):
        draw.rectangle((x, y, x + side - 1, y + side - 1), SLOT_LIGHT)
        draw.rectangle((x, y, x + side - 2, y + side - 2), SLOT_DARK)
        draw.rectangle((x + 1, y + 1, x + side - 2, y + side - 2), SLOT_FILL)

    for y in range(3):
        for x in range(3):
            slot(PADDING + x * SLOT, PADDING + y * SLOT, SLOT - 1)
    result_x, result_y = width - PADDING - result_slot, (height - result_slot) // 2
    slot(result_x, result_y, result_slot)
    middle, start = height // 2, PADDING + SLOT * 3 + 4
    draw.rectangle((start, middle - 1, start + 8, middle + 1), ARROW)
    for step in range(6):
        draw.line((start + 9 + step, middle - 5 + step, start + 9 + step, middle + 5 - step), ARROW)

    image = image.resize((width * SCALE, height * SCALE), Image.Resampling.NEAREST)
    icons = {}
    for y in range(3):
        for x in range(3):
            if slots[y][x]:
                if slots[y][x] not in icons:
                    space, _, path = slots[y][x].rpartition(":")
                    reference = f"oppidum:item/{path}" if space == "oppidum" else f"drawn:{path}"
                    icons[slots[y][x]] = draw_icon(source, reference)
                offset = (SLOT - 1 - ICON) / 2
                image.alpha_composite(icons[slots[y][x]], (round((PADDING + x * SLOT + offset) * SCALE),
                                                           round((PADDING + y * SLOT + offset) * SCALE)))
    result = recipe["result"]
    if result.get("count", 1) != 1:
        raise LookupError("a recipe that gives several items needs its number drawn")
    icon = draw_icon(source, "oppidum:item/" + result["id"].partition(":")[2])
    offset = (result_slot - ICON) // 2
    image.alpha_composite(icon, ((result_x + offset) * SCALE, (result_y + offset) * SCALE))
    return image, slots


def update_pages(item, slots):
    """Rewrites the text grid that follows the image of this recipe, in every page."""
    block = re.compile(r"(?m)^(?P<indent> *)(?P<image>!\[[^\]]*\]\(\.\./assets/recipes/" + re.escape(item)
                       + r"\.png\))\n\n(?P=indent)```text\n.*?^(?P=indent)```$", re.S)
    for page in sorted(WIKI.glob("*/*.md")):
        text = page.read_text(encoding="utf-8")
        new = block.sub(lambda match: "\n".join((match["indent"] + line).rstrip() for line in (
            match["image"], "", "```text", *text_grid(slots).split("\n"), "```")), text)
        if new != text:
            page.write_text(new, encoding="utf-8", newline="\n")
            print("updated", page.relative_to(ROOT).as_posix())


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    source = Source(Path(sys.argv[1]))
    shown = {match for page in WIKI.glob("*/*.md")
             for match in re.findall(r"\.\./assets/recipes/(\w+)\.png", page.read_text(encoding="utf-8"))}
    OUTPUT.mkdir(parents=True, exist_ok=True)
    failed = False
    for item in sys.argv[2:] or sorted(shown):
        try:
            image, slots = draw_recipe(source, source.json(f"data/oppidum/recipe/{item}.json"))
        except (LookupError, FileNotFoundError) as error:
            print(f"{item}: {error}", file=sys.stderr)
            failed = True
            continue
        image.save(OUTPUT / f"{item}.png", optimize=True)
        update_pages(item, slots)
        print("drew", item)
    sys.exit(failed)


if __name__ == "__main__":
    main()
