---
type: building
id: sawmill
name: Sawmill
aliases: [saw mill, wood workshop, woodworking]
category: Industry
status: available
max_level: 5
jobs: [sawyer]
unlock: A finished Builder's Hut in the village.
summary: The village's wood workshop. Its Sawyer turns logs into planks, sticks and every all-wood piece the village is missing.
source_commit: 8062d74
---

## Overview

The Sawmill is the workshop for wood. Its worker, the [Sawyer](../jobs/sawyer.md), makes planks, sticks and wooden
pieces such as stairs, doors, chests and boats.

It only makes what the village is missing: pieces for construction sites, supplies for other buildings, then the
stock you ask it to keep. It never fills chests with pieces nobody needs.

## How to get it

1. Craft the **Sawmill** block, with logs and planks of any wood:

    ![Sawmill recipe](../assets/recipes/sawmill_block.png)

    ```text
      -    |     Log     |   -
    Planks | Stonecutter | Planks
    Planks |    Planks   | Planks
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Sawmill.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Sawmill's
window (right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are
upgrading to.

## Workers

One [Sawyer](../jobs/sawyer.md), at every level.

## Levels

Each level keeps the recipes of the levels before it.

| Level | Saws | Crafting tables | Chests | Barrels | Known | To work out | Best piece quality |
|---|---|---|---|---|---|---|---|
| 1 | 2 | 1 | 1 | 1 | Planks, bamboo blocks, sticks, pressure plates, composters, stripped logs, wooden tools and sword | Slabs, stairs, bowls | Common |
| 2 | 3 | 1 | 2 | 1 | - | Fences, fence gates, ladders, timber framing pieces, ropes | Good Work |
| 3 | 3 | 2 | 4 | 4 | - | Doors, trapdoors, buttons, shingle roofs, timber-framed daub, great doors, pulleys and winches | Excellent Work |
| 4 | 3 | 2 | 5 | 5 | - | Chests, barrels, crafting tables, boats, boats with chest, furniture and crates | Masterwork |
| 5 | 3 | 2 | 5 | 5 | - | Wood blocks, stripped wood blocks, signs, trade signs, chiseled bookshelves, bamboo mosaic pieces | Masterpiece |

- **Saws**: the stonecutters of the building.
- **Known**: what the Sawmill can make right away.
- **To work out**: what it learns by working (see "Working out recipes" below).
- **Timber framing pieces**: beams, ceiling beams, brackets and shutters.
- **Furniture**: tables, benches, chairs, shelves and window boxes.
- **Best piece quality**: for the wooden tools and sword it makes.

## Production

### What it makes

- Everything Minecraft crafts from wood alone, for all eleven woods: oak, spruce, birch, jungle, acacia, dark oak,
    mangrove, cherry, bamboo, crimson and warped.
- Not charcoal, and not Minecraft's recipes that mix wood with something else, such as bookshelves, looms, hanging signs
    or scaffolding.
- A recipe family covers every wood: once doors are known, the Sawmill makes doors of all woods.
- Most of the mod's wooden [building blocks](../guides/building-blocks.md), in oak, birch, spruce and dark oak: timber
    framing, shingle roofs, timber-framed daub, great doors and furniture. Some take more than wood, which the
    [Couriers](../jobs/courier.md) bring: daub from the [Stonemason's Workshop](stonemasons-workshop.md), string for
    ropes, iron nuggets for pulleys, flowers and dirt for window boxes, flower pots, glass bottles and bread for
    shelves.

### What it makes first

In this order:

1. What construction sites are missing.
2. Supplies other buildings need for their work, such as ladders and fences for the [Mine](mine.md).
3. The minimum stock other buildings ask for.
4. Its own stock to keep, set on its **Storage** page: add a piece by holding it and choosing "Add held item".

It also makes the wooden ingredients other workshops are missing, such as bowls for the [Refectory](refectory.md), or
planks, sticks and chests for the [Forge](forge.md). [Couriers](../jobs/courier.md) carry them straight to the workshop
that waits for them.

Pieces that are already in a [Warehouse](warehouse.md), or already being delivered, are not made again. Two Sawmills
share the work instead of making the same pieces twice.

### Working out recipes

The recipes to work out are learned one family at a time, in the order of the table above, among those the Sawmill's
level allows. Each one takes 64 crafts. A craft counts once, even when it gives several items: four planks sawn from
one log are one craft.

The **Recipes** page shows each family as "Known", "Lv. N" or "Undiscovered", with the progress of the next one.

What has been worked out belongs to the village: it stays if the [Sawyer](../jobs/sawyer.md) changes job or leaves.
Each treatise copied for the Sawmill at the [Library](library.md) is worth 16 crafts.

### Wooden tools and sword

When a building needs a tool of any kind and the village has none, the village picks which one to make: a pickaxe for
the [Mine](mine.md), an axe for the [Lumberjack's Hut](lumberjacks-hut.md), a hoe for the [Farm](farm.md), a weapon for
a guard of the [Watchtower](watchtower.md). By default it picks the least valuable, so the Sawmill makes it in wood.

## Good to know

- **Bamboo and Nether wood**: no building gathers bamboo, crimson stems or warped stems. Bring them yourself.
- **Planks come from raw logs only**: stripped logs and wood blocks are never sawn into planks. If the
    [Warehouse](warehouse.md) only holds those, the Sawmill asks for logs.
- **Stripping needs an axe**: without one, the Sawmill still makes everything else. It asks the
    [Couriers](../jobs/courier.md) for an axe, and can make a wooden one itself.
- **Full chests**: when the Sawmill's chests are full, the [Sawyer](../jobs/sawyer.md) says so and stops storing.
    [Couriers](../jobs/courier.md) carry surplus pieces to the [Warehouse](warehouse.md).
- **No worker, no production**: an empty or paused Sawmill makes nothing, but what it has already made is still
    delivered.
- **Closed during an upgrade**: its post and its storage are unavailable until the works are done.
