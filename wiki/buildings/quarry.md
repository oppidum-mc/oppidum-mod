---
type: building
id: quarry
name: Quarry
aliases: [stone quarry, open pit, extraction zone, terracing, flattening]
category: Industry
status: available
max_level: 5
jobs: [quarryman]
unlock: A finished Builder's Hut in the village.
summary: Its Quarryman flattens an extraction zone you draw near the Quarry, layer by layer, and brings back the stone, dirt and ores.
source_commit: e21def0
---

## Overview

The Quarry supplies the village with stone, dirt, sand and gravel. Its worker, the [Quarryman](../jobs/quarryman.md),
flattens an **extraction zone** that you draw near the building: they remove everything above the level of the
Quarry's block, layer by layer, from the top down. They never dig below it.

The building is the Quarryman's lodge, where they store their tools and what they extract. The quarry itself is the
zone.

## How to get it

1. Craft the **Quarry** block:

    ![Quarry recipe](../assets/recipes/quarry_block.png)

    ```text
    Stone pickaxe |      -      | Stone shovel
     Cobblestone  | Cobblestone | Cobblestone
     Cobblestone  | Cobblestone | Cobblestone
    ```

    Any stone that makes stone tools will do instead of cobblestone.

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Quarry.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.
4. Once it is built, draw its extraction zone (see below).

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Quarry's window
(right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are upgrading
to.

## Workers

One [Quarryman](../jobs/quarryman.md), at every level.

## Levels

| Level | Largest extraction zone | Chests | Barrels |
|---|---|---|---|
| 1 | 16 × 16 | 1 | 1 |
| 2 | 24 × 24 | 2 | 1 |
| 3 | 32 × 32 | 2 | 2 |
| 4 | 40 × 40 | 3 | 2 |
| 5 | 48 × 48 | 4 | 2 |

## Production

### The extraction zone

On the **Zone** page, "Define zone" gives you **Zone Stakes**: left-click the first corner, then right-click the second.
The box is green if the zone would be accepted, red if not.

The zone must be within 8 blocks of the Quarry, inside the village zone, and must not cover the reserved space of the
[Town Hall](town-hall.md) or of a building.

The height of the Quarry's block is the zone's floor: once flattened, the zone is level with the block.

### Flattening

- The highest block first, and never a block under another one: layer by layer, like a quarry face. Hollows are never
    filled.
- A cliff too high to reach: the Quarryman cuts steps into it to climb, which disappear as the flattening goes on.
- Water and lava are plugged with stone that does not fall before the blocks under them are broken.
- Left in place: the reserved space of a building or of the [Town Hall](town-hall.md), what the tools cannot break, and a
    block holding back a liquid from outside the zone.
- Once the zone is flat, all members are told ("My extraction zone is flat.").

### The Deposit page

What the zone still holds above its floor, surveyed every 10 seconds: the floor's height, the number of blocks to
flatten, and the most common kinds. In red (✘), the blocks the Quarry's tools cannot extract. When nothing is left:
"Deposit exhausted". Draw another zone nearby, or move the Quarry.

### What it makes

Only what the zone holds: stone, dirt, sand, gravel, ores depending on the pickaxe, the wood of trees… Cobblestone,
dirt, gravel, sand, andesite, diorite, granite, cobbled deepslate, flint, coal, raw iron and raw copper are listed on the
**Stock** page from the start. Everything goes to the [Warehouse](warehouse.md) with the
[Couriers](../jobs/courier.md), beyond that minimum stock.

## Good to know

- **No zone, no work**: the [Quarryman](../jobs/quarryman.md) asks for one at most every 10 minutes ("I have no
    extraction zone: draw it from my quarry ("Zone" menu).").
- **Trees in the zone**: the Quarryman needs an axe for them. Without one, they stop flattening until the
    [Couriers](../jobs/courier.md) bring one.
- **The dark is allowed** in the extraction zone.
- **A better pickaxe** lets the Quarry extract harder ores, within what its level allows.
