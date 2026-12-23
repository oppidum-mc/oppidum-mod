---
type: job
id: lumberjack
name: Lumberjack
aliases: [woodcutter, forester, logger, woodsman]
category: Agriculture
status: available
building: lumberjacks-hut
summary: The Lumberjack's Hut's worker. Fells the trees of its felling zone, picks up what falls, and replants saplings.
source_commit: a076ca4
---

## Overview

The Lumberjack works at the [Lumberjack's Hut](../buildings/lumberjacks-hut.md), one per building. They fell the trees
of the hut's felling zone, from trunk to leaves, and replant.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

By day, in this order of importance:

1. **Finishing the tree they started**, even after a night, a restart of the game or a change of worker, and taking down
    their scaffolding.
2. **Picking up** what has been on the ground for more than 3 minutes, before Minecraft makes it disappear.
3. **Replanting**: each foot of a tree they cut waits for a sapling of the same species; four for a 2 × 2 trunk. In
    water, a mangrove propagule is planted waterlogged.
4. **Bone meal** on the saplings they planted, if the hut's setting is on.
5. **Picking up** logs, saplings, sticks and apples, in the zone and up to 4 blocks around.
6. **Felling a new tree**: the nearest one.
7. **Storing** in the hut's chests what they do not need.

### Felling

They cut the trunks first, then, with "Break them", the leaves from the bottom up. Each block breaks like for a player:
logs with the axe, leaves by hand.

- **With scaffolding**, they cut the logs within a player's reach: from the ground first, then from the top of a column
    of scaffolding they build in place of the trunk and climb. For a branch that is too far, they build another column
    beside the tree, never on the space of a building. They take their columns down before the leaves and before
    replanting.
- **Without scaffolding**, or where no column fits, they cut the logs from the ground, up to 5 blocks away and at any
    height.
- **Leaves** are always broken from the ground, up to 5 blocks away and at any height.

They must see the block: leaves and trunks do not hide it, but a hill does. Even with "Let them fall", they clear the
low leaves that bar the way to the trunk.

### Mastery

Each log cut earns one point of mastery. Leaves earn none. [Jobs and mastery](../guides/jobs-and-mastery.md) gives the
points needed for each level and what they bring.

## Tools and supplies

- **Axe**: needed. They take the best one, the fastest on a log, from the hut's chests. Without one, they wait at the
    hut, and the hut asks the [Couriers](courier.md) for one.
- **Scaffolding**, optional: the hut keeps up to 64. No building makes it: put some in the
    [Warehouse](../buildings/warehouse.md).
- **Saplings**: one per foot to replant, if "Replant saplings" is on.
- **Bone meal**: 16, if "Bone meal on saplings" is on.

At level 1, only a wooden or stone axe without enchantments will do. Higher levels allow better ones: see
[Jobs and mastery](../guides/jobs-and-mastery.md).

## Equipment

- ![Woolen Hood](../assets/items/wool_hood.png) **Woolen Hood**: +2% work and walking speed.

    ![Woolen Hood recipe](../assets/recipes/wool_hood.png)

    ```text
     -   |  -   |  -
    Wool | Coal | Wool
     -   |  -   |  -
    ```

- ![Woolen Surcoat](../assets/items/wool_surcoat.png) **Woolen Surcoat**: +2% work and walking speed.

    ![Woolen Surcoat recipe](../assets/recipes/wool_surcoat.png)

    ```text
    Wool |  -   | Wool
    Wool | Coal | Wool
     -   |  -   |  -
    ```

- ![Hose](../assets/items/hose.png) **Hose**: +2% work and walking speed.

    ![Hose recipe](../assets/recipes/hose.png)

    ```text
     -   | Wool |  -
    Wool |  -   | Wool
     -   |  -   |  -
    ```

- ![Shoes](../assets/items/shoes.png) **Shoes**: +2% work and walking speed.

    ![Shoes recipe](../assets/recipes/shoes.png)

    ```text
       -    | - |    -
    Leather | - | Leather
       -    | - |    -
    ```

- **All 4 pieces**: half as many breaks, on top of the +8% work and walking speed of the four pieces.

Craft the pieces yourself at a crafting table, with wool of any color and coal or charcoal, and put them in the
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Lumberjack puts them on.

## Good to know

- **Allowed in the dark** inside their felling zone, unlike most jobs.
- **Full chests**: they say so ("My hut's chests are full: I can't store my wood anymore."), every 5 minutes.
- **A tree they cannot reach** before cutting its first block is set aside for 5 minutes.
- **Never what a player threw**: they do not pick up items a player dropped.
- **Statistics**: the job trains Strength, and half as much Endurance.
