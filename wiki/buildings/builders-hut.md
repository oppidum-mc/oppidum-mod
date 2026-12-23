---
type: building
id: builders-hut
name: Builder's Hut
aliases: [builder hut, builders hut, construction hut, workbench]
category: Building
status: available
max_level: 5
jobs: [builder]
unlock: Nothing, it is the first building of a new village.
summary: The home of the Builder, who constructs, repairs, upgrades, demolishes and moves every building of the village.
source_commit: a076ca4
---

## Overview

The Builder's Hut is where every village starts. Its worker, the [Builder](../jobs/builder.md), builds all the other
buildings from their plans, block by block, and later repairs, upgrades, demolishes and moves them.

It is the only building you can order without a Builder's Hut already in the village. Order it first.

## How to get it

1. Craft the **Builder's Hut** block, with planks of any wood:

    ![Builder's Hut recipe](../assets/recipes/builder_workbench.png)

    ```text
      -    |     Paper      |   -
    Planks | Crafting table | Planks
    Planks |     Planks     | Planks
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Builder's Hut.
3. Place its outline and confirm.

Its post opens as soon as the construction site does: the Builder starts by building their own hut. The materials of
this first site go into the hut's block, the only place to store them until the hut is finished.

Higher levels are upgrades, started from the **Building** page of its window (right-click its block). Only its own
Builder works on a Builder's Hut: no other Builder constructs, upgrades, repairs or moves it.

## Workers

One [Builder](../jobs/builder.md), at every level.

## Levels

| Level | Builds up to | Chests | Barrels | Size |
|---|---|---|---|---|
| 1 | Level 1 | 2 | 4 | 9 × 9 × 9 |
| 2 | Level 2 | 4 | 5 | 9 × 12 × 9 |
| 3 | Level 3 | 7 | 8 | 17 × 12 × 9 |
| 4 | Level 4 | 8 | 9 | 17 × 14 × 9 |
| 5 | Level 5 | 9 | 11 | 17 × 14 × 15 |

- **Builds up to**: the highest level the Builder works on. With a level 2 hut, they construct, repair, upgrade,
    demolish and move buildings up to level 2. To upgrade another building to level N, you need a Builder's Hut of at
    least level N. The hut itself is the exception: its Builder can always upgrade it.
- **Chests** and **Barrels**: those of its plan, usable once the hut is built. The hut's block also holds 27 slots,
    like a chest.

## Production

The Builder's Hut makes nothing. It stores what its construction sites need:

- the materials of its current site;
- the blocks of a building it takes down to move it;
- the scaffolding of its sites, and that of a cancelled site, which its Builder takes down before the next one;
- the stock you ask it to keep, on its **Storage** page.

Everything else goes to the [Warehouse](warehouse.md) with the [Couriers](../jobs/courier.md).

### The Construction site page

This page shows the hut's current site: the building, where it is and how far along it is. A line says whether
everything is on site, on its way, or missing. The **Materials** list gives, for each material, the quantity on site
out of what is needed, and its state, as on the **Deliveries** page of the
[Couriers' Relay](couriers-relay.md). What blocks the site comes first, in red.

It also counts the other sites waiting, and shows in red those above the hut's level.

### Several huts

Each hut with a Builder takes one site at a time, never shared: the one it already has until it is finished, otherwise
its own hut if it is under works, otherwise the oldest free site it is allowed to work on. More huts means more sites
built at once.

## Good to know

- **Scaffolding**: for sites taller than a player can reach, the hut asks the [Couriers](../jobs/courier.md) for
    Minecraft's scaffolding. Without any in the village, the site goes on, more slowly, as long as the Builder finds a
    spot to work from. See [Builder](../jobs/builder.md).
- **No Builder, no site**: a hut without a Builder takes no site. With "Job assignment" on "Chosen by the player", give
    it a Builder on its **Worker** page.
- **Demolishing or moving it** needs a [Warehouse](warehouse.md) in service: the Builder carries what they take down
    there. While the hut is being moved, the other sites wait.
- **Its block keeps its content**: if you remove a Builder's Hut block that belongs to no building, what it holds drops
    on the ground.
