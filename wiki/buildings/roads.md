---
type: building
id: roads
name: Roads
aliases: [road, straight road, road turn, crossroads, sloped road, path, street, waymark]
category: Miscellaneous
status: available
max_level: 3
jobs: []
unlock: A finished Builder's Hut in the village.
summary: Four road sections, placed end to end, that the Builder lays. Inhabitants prefer roads for their longer trips.
source_commit: e21def0
---

## Overview

A road is made of **sections**, placed one after the other like buildings: the **Straight Road**, the **Road Turn**,
the **Crossroads** and the **Sloped Road**. The [Builder](../jobs/builder.md) lays each one, and the inhabitants follow
the roads, like people, rather than cutting across everything.

Each road is 3 blocks wide, with a 1-block verge on the side of its Blueprint Sign.

## How to get it

1. Craft a **Blueprint Sign**, with a sign of any wood and paper. Each section needs one:

    ![Blueprint Sign recipe](../assets/recipes/plan_sign.png)

    ```text
    Sign | Paper | -
     -   |   -   | -
     -   |   -   | -
    ```

2. With the sign in your inventory, right-click with the **Building Stick** to open the building catalog and choose a
    section, in the Miscellaneous category.
3. Place its outline and confirm: the Blueprint Sign is placed at once, and the Builder lays the rest.

The Blueprint Sign plays the part of a building's block: right-click it to open the section's window, and start its
upgrades and repairs from there. Like a building's block, it cannot be broken.

### Placing sections end to end

When you open the placement, or press **Here**, the outline of a section attaches itself to the nearest free end of a
road section of the village, up to 16 blocks from you, built or under construction: road against road, at the same
height, with no gap. The panel says in blue which section it is attached to ("Attached to: Straight Road").

While attached, **Rotate** goes through the ways of attaching to that end: the sign on one side or the other for a
Straight Road, turning left or right for a Road Turn, the sign at one of the four corners for a Crossroads, going up or
down for a Sloped Road. Forward, Back, Left, Right, Up and Down detach it.

## Workers

None.

## Levels

| Section | Size | Ends |
|---|---|---|
| Straight Road | 3 wide, 16 long | 2 |
| Road Turn | 3 × 3, joining two neighboring sides | 2 |
| Crossroads | 5 × 5, open on all four sides | 4 |
| Sloped Road | 3 wide, 9 long, 4 blocks up | 2, at the bottom and at the top |

Each section has 3 levels:

| Level | Middle | Edges | Steps of the Sloped Road |
|---|---|---|---|
| 1 | Dirt path | Dirt path | Spruce slabs |
| 2 | Gravel | Cobblestone | Cobblestone slabs |
| 3 | Cobblestone | Stone bricks | Cobblestone slabs in the middle, stone bricks at the edges |

The Builder lays dirt paths with dirt, and asks for dirt.

## Production

None: roads make nothing, but the inhabitants walk them.

- **Trips along the road**: for a trip of more than 24 blocks, an inhabitant takes the road if it is shorter for them.
    On the road, each block counts as only two thirds of its length, so they accept a detour of up to 50% to follow it.
- ![Waymark](../assets/items/waymark.png) **Waymarks**: with each section, the Builder places invisible markers,
    called waymarks, without any material. They are what the inhabitants follow. A missing waymark makes the section
    need repair, and the Builder puts it back.
- **Sloped roads**: on uneven ground, chain Sloped Roads to climb higher, with Straight Roads in between to soften the
    climb. Small bumps are flattened under Straight Roads.

## Good to know

- **Not ordinary buildings**: road sections never count in the number of buildings the ranks ask for.
- **Clearing**: the Builder clears 3 blocks of air above the road, grass, flowers and low branches included. In a hill,
    a Sloped Road becomes a cutting.
- **Repairs**: a section that no longer matches its plan needs repair, like any building, and the Builder puts back
    what is missing.
