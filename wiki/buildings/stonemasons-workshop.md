---
type: building
id: stonemasons-workshop
name: Stonemason's Workshop
aliases: [stonemason workshop, stonemasons workshop, masonry, stone workshop, stonecutting]
category: Industry
status: available
max_level: 5
jobs: [stonemason]
unlock: A finished Builder's Hut in the village.
summary: The village's stone workshop. Its Stonemason cuts and fires every stone piece the village is missing, from bricks to slabs and stairs.
source_commit: 8062d74
---

## Overview

The Stonemason's Workshop is the [Sawmill](sawmill.md) of stone. Its worker, the [Stonemason](../jobs/stonemason.md),
cuts stone at the stonecutters, assembles at the crafting table and fires at the furnaces: stone bricks, polished
stone, slabs, stairs, walls, bricks, sandstone and many more.

It only makes what the village is missing. How workshops work: [Workshops](../guides/workshops.md).

## How to get it

1. Craft the **Stonemason's Workshop** block:

    ![Stonemason's Workshop recipe](../assets/recipes/stonemason_block.png)

    ```text
         -      | Stone bricks |      -
    Cobblestone | Stonecutter  | Cobblestone
    Cobblestone | Cobblestone  | Cobblestone
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Stonemason's Workshop.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the workshop's
window (right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are
upgrading to.

## Workers

One [Stonemason](../jobs/stonemason.md), at every level.

## Levels

Each level keeps the recipes of the levels before it.

| Level | Stonecutters | Furnaces | Chests | Barrels | Known | To work out |
|---|---|---|---|---|---|---|
| 1 | 2 | 1 | 1 | 0 | Stone, stone bricks, polished andesite, diorite and granite, bricks, brick blocks, furnaces | Slabs, stairs |
| 2 | 3 | 1 | 2 | 0 | - | Smooth stone, walls, chiseled stone bricks, cracked stone bricks, stone pressure plates and buttons, clay blocks, terracotta, flower pots and decorated pots, chimney pots, daub |
| 3 | 4 | 2 | 4 | 1 | - | Sandstone, smooth sandstone, dripstone and amethyst blocks, clay tile roofs, arches and large arches |
| 4 | 5 | 2 | 5 | 1 | - | Deepslate, cracked deepslate, slate roofs, Nether bricks, blackstone, cracked Nether bricks, basalt, quartz, smooth quartz |
| 5 | 5 | 3 | 6 | 1 | - | Tuff, End stone bricks, prismarine |

- **Known**: what the workshop can make right away.
- **To work out**: what it learns by working, one family at a time, in this order. Each one takes 64 pieces.

The grindstones of its plans are decoration.

## Production

### What it makes

- Everything Minecraft makes from stone alone, at the stonecutter, the crafting table or the furnace: 143 items in
    Minecraft 1.21.1.
- Not glass, and not recipes that mix stone with something else, such as mossy stone, purpur, levers or pistons.
- A family covers every stone: once slabs are known, the workshop makes the slabs of all its stones.
- The mod's stone and clay [building blocks](../guides/building-blocks.md): chimney pots, daub, clay tile roofs, slate
    roofs, arches and large arches. The [Sawmill](sawmill.md) asks for daub, for its timber-framed daub.

### What it makes first

1. What construction sites are missing.
2. The minimum stock other buildings ask for.
3. Its own stock to keep, set on its **Storage** page: add a piece by holding it and choosing "Add held item".

It makes the in-between pieces itself: for stone bricks, it fires cobblestone into stone first, without going through
the [Warehouse](warehouse.md).

### Materials

- Cobblestone, andesite, diorite, granite, sand, red sand, cobbled deepslate and tuff: from the [Quarry](quarry.md), the
    [Mine](mine.md) or you.
- Clay balls, pointed dripstone and amethyst shards: no job gathers them. Bring them yourself.
- Wheat, for daub: from the [Farm](farm.md).
- Netherrack, blackstone, basalt, Nether quartz, End stone and prismarine shards: out of the village's reach. Bring them
    yourself.
- Fuel for the furnaces, chosen on the **Fuel** page.

The **Recipes** page shows each family as "Known", "Lv. N" or "Undiscovered", with the progress of the next one.

## Good to know

- **The most worked first**: when a piece can be cut from several stones, the Stonemason uses the most worked one first:
    a stone brick slab from stone bricks before stone.
- **No worker, no production**: an empty or paused workshop makes nothing.
- **Closed during an upgrade**: its post and its storage are unavailable until the works are done.
