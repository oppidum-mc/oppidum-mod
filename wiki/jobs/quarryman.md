---
type: job
id: quarryman
name: Quarryman
aliases: [quarrier, stone cutter, digger]
category: Industry
status: available
building: quarry
summary: The Quarry's worker. Flattens its extraction zone layer by layer, from the top down, and stores what they extract.
source_commit: e21def0
---

## Overview

The Quarryman works at the [Quarry](../buildings/quarry.md), one per building. They flatten its extraction zone down to
the level of the Quarry's block, and never dig below it.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

By day, in the extraction zone:

- **Plugging** first: each water or lava source in the zone, then each flow coming in from outside, with stone that does
    not fall.
- **Flattening**: the highest block first, like a player, with the best tool they carry, within 5 blocks of their eyes.
- **Cutting steps**: a block too high to reach, at least 2 blocks above their feet, gets a straight staircase cut
    towards it, one block wide.
- **Picking up** what fell in the zone and up to 4 blocks around, before Minecraft makes it disappear. Never what a
    player threw.
- **Storing**: when the next block would not fit in their pockets, or when there is nothing left to do, they put
    everything but their tools in the Quarry's chests.

A block they cannot reach is left for 2 minutes, then tried again.

### Mastery

Each block extracted earns one point of mastery. [Jobs and mastery](../guides/jobs-and-mastery.md) gives the points
needed for each level and what they bring.

## Tools and supplies

- **Pickaxe and shovel**: both needed, for rock and ores, and for dirt, sand and gravel. Without one, they wait near the
    Quarry, and the Quarry asks the [Couriers](courier.md) for it.
- **Axe**: only while a tree stands in the zone.
- **Cobblestone**: up to 8, to plug liquids, taken from the Quarry's chests or asked from the [Couriers](courier.md).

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
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Quarryman puts them on.

## Good to know

- **Too steep**: when only unreachable blocks are left, they say so ("I can't reach part of my extraction zone (slope
    too steep?): I'll try again in a while.").
- **Full chests**: they say so; they keep working while they have a free slot.
- **Hungry work**: breaking rock makes them hungry faster.
- **Statistics**: the job trains Strength, and half as much Endurance.
