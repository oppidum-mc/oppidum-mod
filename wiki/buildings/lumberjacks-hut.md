---
type: building
id: lumberjacks-hut
name: Lumberjack's Hut
aliases: [lumberjack hut, lumberjacks hut, logging, trees, wood, felling zone]
category: Agriculture
status: available
max_level: 5
jobs: [lumberjack]
unlock: A finished Builder's Hut in the village.
summary: Its Lumberjack fells the trees of a felling zone you draw, picks up what falls and replants saplings.
source_commit: a076ca4
---

## Overview

The Lumberjack's Hut supplies the village with wood. Its worker, the [Lumberjack](../jobs/lumberjack.md), fells the
trees of a **felling zone** that you draw, picks up logs, saplings, sticks and apples, and replants.

## How to get it

1. Craft the **Lumberjack's Hut** block, with any axe, a log and planks of any wood:

    ![Lumberjack's Hut recipe](../assets/recipes/lumberjack_block.png)

    ```text
      -    |  Axe   |   -
    Planks |  Log   | Planks
    Planks | Planks | Planks
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Lumberjack's Hut.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.
4. Once it is built, draw its felling zone (see below).

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the hut's window
(right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are upgrading
to.

## Workers

One [Lumberjack](../jobs/lumberjack.md), at every level.

## Levels

| Level | Largest felling zone | Chests | Barrels |
|---|---|---|---|
| 1 | 24 × 24 | 1 | 1 |
| 2 | 32 × 32 | 2 | 3 |
| 3 | 40 × 40 | 3 | 4 |
| 4 | 48 × 48 | 5 | 7 |
| 5 | 56 × 56 | 5 | 7 |

## Production

### The felling zone

On the **Zone** page, "Define zone" gives you **Zone Stakes**:

1. Left-click the first corner.
2. The box then follows the block you aim at: green if the zone would be accepted, red if not.
3. Right-click the second corner to confirm.

The zone must fit inside the village zone, and must not cover the reserved space of the [Town Hall](town-hall.md) or of
a building. It counts on the whole height. Without a zone, the Lumberjack cuts nothing.

### Trees

- A tree is a trunk of a chosen species standing on soil, with its branches and its natural leaves. A tree whose foot is
    in the zone is cut whole, even the branches outside the zone.
- Leaves placed by a player are never touched, and neither are trunks on the reserved space of the
    [Town Hall](town-hall.md) or of a building.
- Azaleas count as oaks.

### Settings

On the **Settings** page:

- **Leaves**: "Break them" (default) or "Let them fall". With "Let them fall", the Lumberjack only cuts trunks, and
    picks up what the leaves drop as they decay.
- **Replant saplings**: yes by default.
- **Bone meal on saplings**: no by default. When on, the Lumberjack uses bone meal on the saplings they plant, until
    they grow.
- **Species to cut**: oak, spruce, birch, jungle, acacia, dark oak, mangrove and cherry, all chosen by default. A click
    chooses or removes one.

### What it makes

Logs and saplings of the eight species (propagules for mangrove), sticks and apples. They go to the
[Warehouse](warehouse.md) with the [Couriers](../jobs/courier.md), beyond the minimum stock set on the **Storage** page.
The [Sawmill](sawmill.md) turns the wood into planks and wooden pieces, and the apples go into the Fruit Tarts of the
[Bakery](bakery.md).

## Good to know

- **No zone**: the [Lumberjack](../jobs/lumberjack.md) says so every 10 minutes ("I have no felling zone: draw it from my hut…").
- **Bamboo and Nether wood**: the Lumberjack does not gather bamboo, crimson stems or warped stems.
- **Scaffolding**: with some, the [Lumberjack](../jobs/lumberjack.md) climbs the tall trees. The hut keeps up to 64, and
    asks for them only when a [Warehouse](warehouse.md) has some. No building makes it: craft it yourself.
- **Demolishing the hut**: the [Builder](../jobs/builder.md) also takes down the scaffolding the Lumberjack left
    standing in a tree.
- **After an upgrade**, you can draw a larger zone.
