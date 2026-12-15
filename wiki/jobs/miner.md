---
type: job
id: miner
name: Miner
aliases: [digger, pitman, collier]
category: Industry
status: available
building: mine
summary: The Mine's digger. Sinks the shaft floor by floor, digs the galleries and their branches, and takes every ore in sight.
source_commit: e21def0
---

## Overview

The Miner works at the [Mine](../buildings/mine.md): 1 post, 2 from level 4. They dig the shaft, then the galleries of
the working floor, and bring up everything they extract.

With "Job assignment" set to "Automatic", the default, the nearest adults without a job take the posts as soon as the
building is finished. With "Chosen by the player", you pick who takes them on the Mine's **Worker** page.

## What they do

By day, in this order:

1. **Plugging** water and lava that touch the shaft or a gallery, with stone that does not fall.
2. **Walling up caves** that the shaft or a gallery cuts into.
3. **The shaft**: placing its ladder, digging it layer by layer, and laying the landing of each floor. The shaft always
    comes before the galleries.
4. **Galleries**: a slice of the main gallery, then its two branches, then the next slice. A frame of oak logs and
    fences, with a lantern, holds the roof.
5. **Ores in sight**: every ore they see and reach within 5 blocks, from 2 blocks below the floor to 2 blocks above the
    roof. A hole left in the floor is filled again.
6. **Picking up** what lies on the ground in the Mine.

When their pockets are full, or when there is nothing left to do, they climb up and store everything in the Mine's
chests. From level 3, with a [Hauler](hauler.md), they empty their pockets into the minecarts at the foot of the shaft
instead.

### Two Miners

At levels 4 and 5, each Miner keeps their own gallery as long as there is work left in it, then takes the least
advanced free one. Both work on the shaft together.

### Mastery

Each block extracted earns one point of mastery. [Jobs and mastery](../guides/jobs-and-mastery.md) gives the points
needed for each level and what they bring.

## Tools and supplies

- **Pickaxe and shovel**: both needed, taken from the Mine's chests. Without one, they wait near the Mine's block, and
    the Mine asks the [Couriers](courier.md) for it.
- **Material**: ladders, oak slabs, fences, logs and lanterns, torches and cobblestone, taken from the chests, or from
    the minecarts where the [Hauler](hauler.md) brought them.

At level 1, only wooden or stone tools without enchantments will do. Higher levels allow better ones: see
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
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Miner puts them on.

## Good to know

- **Like a player**: they break and place what they see and reach, within 5 blocks. A block out of reach is left for 2
    minutes, then tried again.
- **Monsters**: when they see a monster in the Mine, they drop everything, climb up and wait near the Mine's block until
    the Mine is clear.
- **Never sculk**: they never break sculk, and stop 2 blocks before it.
- **Hungry work**: breaking rock makes them hungry faster.
- **Statistics**: the job trains Strength, and half as much Endurance.
