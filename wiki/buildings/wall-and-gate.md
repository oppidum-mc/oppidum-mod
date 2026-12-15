---
type: building
id: wall-and-gate
name: Wall and Gate
aliases: [wall, gate, rampart, walls, enclosure, fortification, door, blueprint sign]
category: Miscellaneous
status: available
max_level: 5
jobs: []
unlock: A finished Builder's Hut in the village.
summary: A section of stone wall with a gate. Four of them, one on each side of the Town Hall, are a condition of the Town rank.
source_commit: e21def0
---

## Overview

The Wall and Gate is a section of stone brick wall, 12 blocks wide, with a double door through it and a walkway on top,
reached by ladders. It has no worker.

Four of them, one on each side of the [Town Hall](town-hall.md), are a condition of the Town rank: see
[Village and ranks](../guides/village-and-ranks.md).

## How to get it

1. Craft a **Blueprint Sign**, with a sign of any wood and paper:

    ![Blueprint Sign recipe](../assets/recipes/plan_sign.png)

    ```text
    Sign | Paper | -
     -   |   -   | -
     -   |   -   | -
    ```

2. With the sign in your inventory, right-click with the **Building Stick** to open the building catalog and choose the
    Wall and Gate, in the Miscellaneous category.
3. Place its outline and confirm: the Blueprint Sign is placed at once, and the [Builder](../jobs/builder.md)
    constructs the rest.

The Blueprint Sign plays the part of a building's block: right-click it to open the window of the Wall and Gate, and
start its upgrades and repairs from there. Like a building's block, it cannot be broken.

Higher levels are upgrades. An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are upgrading
to.

## Workers

None.

## Levels

| Level | Size (width × height × depth) | Lanterns | Iron bars |
|---|---|---|---|
| 1 | 12 × 10 × 3 | 2 | - |
| 2 | 12 × 10 × 4 | 4 | - |
| 3 | 12 × 11 × 5 | 4 | - |
| 4 | 12 × 13 × 6 | 4 | 4 |
| 5 | 12 × 16 × 7 | 6 | 12 |

Each level is thicker and taller, all in stone bricks.

## Production

None: the Wall and Gate makes nothing.

## Good to know

- **One gate per side**: for the Town rank, each Wall and Gate counts for the side of the Town Hall it is farthest
    from: north, south, east or west. A Wall and Gate 30 blocks east and 10 blocks north of the Town Hall counts for the
    east. The rank needs all four sides.
- **Not an ordinary building**: Wall and Gate sections only count for the Town rank, never in the number of buildings
    the ranks ask for.
- **Sign missing**: if the Blueprint Sign is gone, the Wall and Gate needs repair. Start the repair from the
    **Buildings** page of the [Town Hall](town-hall.md)'s window: the Builder puts a new sign back.
