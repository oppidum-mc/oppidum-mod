---
type: job
id: hauler
name: Hauler
aliases: [trammer, cart pusher, minecart]
category: Industry
status: available
building: mine
summary: The Mine's second job, from level 3. Parks the minecarts at the foot of the shaft, brings the Miners' material down and their extraction up.
source_commit: a076ca4
---

## Overview

The Hauler works at the [Mine](../buildings/mine.md), from its level 3: one post. They run the minecarts with chests at
the foot of the shaft, so the [Miners](miner.md) no longer climb up each time their pockets are full.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post. With "Chosen by
the player", you pick who takes it on the Mine's **Worker** page.

## What they do

By day, in this order:

1. **Storing**: they put in the Mine's chests what they brought up, and take what must go down.
2. **Moving**: a minecart parked on another floor than the working floor is emptied, taken up with its rail, and parked
    on the working floor.
3. **Parking and laying the track**: one minecart per main gallery of the working floor, parked on a rail in a corner
    of the shaft, then a rail along the middle of each main gallery, up to the front.
4. **Bringing the material down**: logs, fences, lanterns, torches and cobblestone the Miners are missing, into the
    minecarts, and the empty glass bottles the Miners fill there with their experience: see
    [Inhabitants](../guides/inhabitants.md).
5. **Bringing the minecarts up**: when one is half full of what the Miners extracted, and one last time before night,
    the fullest first, as many trips as it takes.

The minecarts never roll: they stay parked, and nothing pushes them.

### Mastery

Each minecart parked, each rail laid, each delivery of material into a minecart and each load taken from one earns one
point of mastery. Storing in the chests and moving a minecart earn none.
[Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed for each level and what they bring.

## Tools and supplies

No tool.

- **Rails and minecarts with chests**: asked by the Mine from the [Couriers](courier.md). The Mine only has one set of
    minecarts.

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

- **All 4 pieces**: +10% walking speed, on top of the +8% work and walking speed of the four pieces.

Craft the pieces yourself at a crafting table, with wool of any color and coal or charcoal, and put them in the
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Hauler puts them on.

## Good to know

- **No minecart on the working floor**: the Hauler stores the Miners' material in the chests instead.
- **Monsters**: during an alert in the Mine, the Hauler does not go down.
- **Full chests**: they say so and try again.
- **Statistics**: the job trains Strength, and half as much Movement speed.
