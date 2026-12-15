#!/usr/bin/env python3
"""Draws the icon of each building of the wiki: its block, as the game shows it in the inventory.

    python tools/building_icons.py <mod>

<mod> is a released Oppidum .jar, or a folder with the same content (assets/ and data/). Writes
wiki/assets/buildings/<id>.png for every building block of the mod, <id> being the id its wiki page has or will have:
the English name in lowercase, without apostrophes, with `-` for spaces.

Needs Pillow (pip install pillow).
"""
import re
import sys
from pathlib import Path

from recipe_images import WIKI, Source, draw_icon

OUTPUT = WIKI / "assets" / "buildings"

# Blocks that are buildings, besides those whose id ends in "_block".
BUILDINGS = {"town_hall", "builder_workbench", "dovecote"}


def page_id(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower().replace("'", "")).strip("-")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    source = Source(Path(sys.argv[1]))
    names = source.json("assets/oppidum/lang/en_us.json")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    failed = False
    for key, name in sorted(names.items()):
        block = key.removeprefix("block.oppidum.")
        if block == key or not (block.endswith("_block") and block != "fill_block" or block in BUILDINGS):
            continue
        try:
            icon = draw_icon(source, f"oppidum:item/{block}")
        except (LookupError, FileNotFoundError, KeyError) as error:
            print(f"{block}: {error}", file=sys.stderr)
            failed = True
            continue
        icon.save(OUTPUT / f"{page_id(name)}.png", optimize=True)
        print("drew", page_id(name))
    sys.exit(failed)


if __name__ == "__main__":
    main()
