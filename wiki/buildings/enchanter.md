---
type: building
id: enchanter
name: Enchanter
aliases: [enchanting, enchanting table, enchanted books, enchantments, bookshelves]
category: Building
status: available
max_level: 5
jobs: [enchanter-job]
unlock: A finished Builder's Hut in the village.
summary: An enchanting table and its bookshelves, where the village's enchanter turns books into enchanted books, as a player would.
source_commit: a076ca4
---

## Overview

The Enchanter is the building where the village enchants books. Its worker, also called the
[Enchanter](../jobs/enchanter-job.md), uses the enchanting table as a player would, with experience levels, lapis
lazuli and the bookshelves around it. The [Couriers](../jobs/courier.md) take the enchanted books to the
[Warehouse](warehouse.md).

Each level of the building adds bookshelves, and so stronger enchantments, up to level 30.

## How to get it

1. Craft the **Enchanter** block, with planks of any wood:

    ![Enchanter recipe](../assets/recipes/enchanter_block.png)

    ```text
      -    | Lapis lazuli |   -
    Planks |     Book     | Planks
    Planks |    Planks    | Planks
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Enchanter.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Enchanter's
window (right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are
upgrading to.

The enchanting table is part of the construction, from level 1: craft one yourself and put it in the
[Warehouse](warehouse.md). No building makes books either, so from level 2, the bookshelves depend on you too.

## Workers

One [Enchanter](../jobs/enchanter-job.md), at every level.

## Levels

| Level | Bookshelves | Strongest offer of the table | Chests | Barrels |
|---|---|---|---|---|
| 1 | 0 | Level 1 to 8 | 1 | 0 |
| 2 | 4 | Level 8 to 14 | 2 | 0 |
| 3 | 8 | Level 16 to 20 | 2 | 1 |
| 4 | 12 | Level 24 to 26 | 2 | 2 |
| 5 | 15 | Level 30 | 2 | 2 |

- **Bookshelves**: in total, placed where the enchanting table counts them. They are counted in the world, as for a
    player: a missing or blocked bookshelf lowers the offers.
- **Strongest offer of the table**: the experience level the Enchanter must reach to take it. The higher it is, the
    better the enchantments.

## Production

### Enchanted books

One book at a time, always with the strongest of the table's three offers. The enchantments are drawn at random, as at
any enchanting table: you cannot choose them. How it is done: [Enchanter](../jobs/enchanter-job.md).

The enchanted books are for you to use at an anvil, and for the [Blacksmith](../jobs/blacksmith.md), who fuses them onto
some of the pieces they forge.

### Supplies

For the next book, the building asks the [Couriers](../jobs/courier.md) for:

- **Bottles o' Enchanting**, as many as the Enchanter needs to reach the level of the offer. The village's other workers
    fill them: see [Inhabitants](../guides/inhabitants.md).
- **A book**: no building makes them. Put some in the [Warehouse](warehouse.md) yourself.
- **Lapis lazuli**, 1 to 3: from the [Mine](mine.md), or from you.

## Good to know

- **The bottles stay here**: the [Couriers](../jobs/courier.md) never carry Bottles o' Enchanting back to the
    [Warehouse](warehouse.md).
- **No enchanting table, no enchanting**: if it is broken, the building needs repair, and the Enchanter waits until the
    table is back.
