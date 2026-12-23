---
type: building
id: compost-yard
name: Compost Yard
aliases: [compost, composting, compost heap, bone meal, bone block]
category: Agriculture
status: available
max_level: 5
jobs: [compost-maker]
unlock: A finished Builder's Hut in the village.
summary: Turns the village's useless leftovers into bone meal, and makes the Manured Soil and bone blocks the village needs.
source_commit: a076ca4
---

## Overview

The Compost Yard puts the village's useless leftovers to use. Its worker, the [Compost Maker](../jobs/compost-maker.md),
composts the extra seeds, poisonous potatoes and saplings of the [Warehouses](warehouse.md) into **bone meal**. It is
also a workshop: it makes the **Manured Soil** of the [Farm](farm.md)'s fields and **bone blocks**.

## How to get it

1. Craft the **Compost Yard** block, with a log of any wood:

    ![Compost Yard recipe](../assets/recipes/compost_yard_block.png)

    ```text
    - | Wooden shovel | -
    - |   Composter   | -
    - |      Log      | -
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Compost Yard.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Compost Yard's
window (right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are
upgrading to.

## Workers

One [Compost Maker](../jobs/compost-maker.md), at every level. Without one, or when paused, the Compost Yard asks for no
leftovers, keeps nothing and makes nothing.

## Levels

| Level | Composters | Chests | Barrels |
|---|---|---|---|
| 1 | 2 | 1 | 1 |
| 2 | 3 | 2 | 1 |
| 3 | 4 | 2 | 3 |
| 4 | 5 | 4 | 5 |
| 5 | 6 | 4 | 5 |

The manure pit, straw and lanterns of its plans are decoration.

## Production

### Leftovers

Only useless leftovers, nothing else: wheat, beetroot, pumpkin and melon seeds, poisonous potatoes, and the saplings of
the eight tree species of the [Lumberjack's Hut](lumberjacks-hut.md).

What is in excess is what the [Warehouses](warehouse.md) have, minus what other buildings ask for (the Farmer's seeds,
the chickens' seeds, the Lumberjack's saplings, a minimum stock…), minus a reserve of 16 left in the Warehouse. Poisonous
potatoes have no reserve: all those nobody asks for are composted.

The Compost Yard asks the [Couriers](../jobs/courier.md) for what is in excess, one stack of each at most.

### Composting

At the composters of the plan, Minecraft does the composting: each seed or sapling has a 30% chance to raise the
composter by one step. The Compost Maker also composts poisonous potatoes, at 65%, which Minecraft does not allow for a
player.

The bone meal goes to the [Warehouse](warehouse.md) with the [Couriers](../jobs/courier.md), except what the Compost
Yard keeps for its own recipes.

### Recipes

Both are known from the start: there is nothing to work out.

- **Manured Soil**, 8 at a time: 8 dirt around a bone meal. Only the Compost Yard makes it in the village, for the
    construction sites that need it (level 3 fields of the [Farm](farm.md)), for other buildings, then for its own stock.
- **Bone block**: 9 bone meal. It never undoes a bone block into bone meal.

Bone meal comes from its own compost first, then from the [Warehouses](warehouse.md). Dirt comes from the Warehouses:
the [Quarry](quarry.md) and the [Mine](mine.md) bring some back. The **Storage** page lists dirt and bone meal from the
start, to keep some on site.

## Good to know

- **Making comes first**: when the village needs Manured Soil or bone blocks and the Compost Yard has what it takes, the
    Compost Maker makes them before composting.
- **Never a meal**: no leftover is a food the meals need.
- **Two Compost Yards** never share the same leftovers.
- **The [Library](library.md)** never studies the Compost Yard: it has nothing to work out.
