---
type: building
id: library
name: Library
aliases: [scriptorium, books, treatise, treatises, research]
category: Building
status: available
max_level: 5
jobs: [copyist]
unlock: A finished Builder's Hut in the village.
summary: Its Copyists write treatises on the craft of a workshop of the village, which help that workshop work out its recipes faster.
source_commit: e21def0
---

## Overview

The Library helps the village's workshops learn. Its [Copyists](../jobs/copyist.md) copy treatises on the craft of one
workshop, and each treatise brings that workshop closer to working out its next family of recipes.

It is also one of the conditions of the City rank, and it makes a day at the [School](school.md) worth more. See
[Village and ranks](../guides/village-and-ranks.md).

## How to get it

1. Craft the **Library** block, with planks of any wood:

    ![Library recipe](../assets/recipes/library_block.png)

    ```text
      -    | Candle |   -
    Planks |  Book  | Planks
    Planks | Planks | Planks
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Library.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Library's
window (right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are
upgrading to.

## Workers

1 [Copyist](../jobs/copyist.md), 2 from level 3, 3 at level 5. They are listed on the **Copyists** page of its window.

## Levels

| Level | Copyists | Chests | Barrels |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 1 | 2 | 0 |
| 3 | 2 | 2 | 0 |
| 4 | 2 | 2 | 1 |
| 5 | 3 | 3 | 3 |

## Production

### Treatises

Each treatise is a written book, "Treatise — Sawyer" for example, signed by its Copyist. It adds a quarter of what a
workshop needs to work out its next family of recipes: 4 treatises make a family.

- At the [Sawmill](sawmill.md), where a family takes 64 crafts, a treatise is worth 16 crafts.
- At the [Forge](forge.md), where a family takes 16 crafts, a treatise is worth 4.

A treatise never unlocks a family the workshop's level does not allow yet. Once the threshold is reached, the master
artisan works out the family with their next piece. How workshops learn: [Workshops](../guides/workshops.md).

### The studied craft

"Studied craft", on the **Settings** page, chooses the workshop the treatises are for. Each click goes to the next
choice:

- **Automatic**, the default: the workshop whose next family is the furthest from being worked out, compared to what
    it needs.
- The job of each workshop built in the village: [Sawyer](../jobs/sawyer.md), [Stonemason](../jobs/stonemason.md),
    [Baker](../jobs/baker.md), [Cook](../jobs/cook.md), [Smelter](../jobs/smelter.md),
    [Blacksmith](../jobs/blacksmith.md).

A chosen craft is only studied while it still has a family to work out at its workshop's level; otherwise, the
automatic choice applies. The **Copyists** page shows the studied craft and its progress, such as "Sawyer — doors
(23/64)", or "Nothing to copy".

### Supplies

For each Copyist at work, the Library asks the [Couriers](../jobs/courier.md) for a book, an ink sac and a feather.
No building makes paper, and so books: put some in the [Warehouse](warehouse.md) yourself.

## Good to know

- **Nothing to copy**: when no workshop of the village has a family left to work out at its level, the Copyists wait
    at the Library.
- **Treatises stay at the Library**: they are never carried to the [Warehouse](warehouse.md), and neither are books and
    quills.
- **The [Compost Yard](compost-yard.md)** has no recipe to work out, so it is never studied.
