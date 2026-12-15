---
type: job
id: fisherman
name: Fisherman
aliases: [angler, fisher]
category: Agriculture
status: available
building: fishermans-hut
summary: The Fisherman's Hut's worker. Fishes with a rod like a player, from the end of the pier or the shore.
source_commit: e21def0
---

## Overview

The Fisherman works at the [Fisherman's Hut](../buildings/fishermans-hut.md), one per building. They fish with a rod,
exactly like a player, within 8 blocks of the hut.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

- **Finding a spot**: a dry place to stand, 2 to 5 blocks from where the line falls and 1 to 4 blocks above the water,
    with nothing solid between them and the bobber. They prefer the pier in open water, then the pier, then the shore
    in open water, then the shore. On the pier, they go all the way to the end.
- **Casting**: rod in hand, the bobber flies to the water and floats; a line goes from the rod to the bobber.
- **Waiting**: Minecraft's wait, 5 to 30 seconds, shorter in the rain, with Lure, and at each level of the hut.
    Then the ripples come, the bobber dips, and they strike. Their work speed does not change it.
- **Catching**: the catch flies out of the water into their pockets. Nobody can pick it up on the way.
- **Storing**: every 8 catches, or sooner if their pockets are full, they put everything but their best rod in the
    hut's chests.

When interrupted, by a meal or the night, they reel in their line and keep their spot for later.

### Mastery

Each catch earns one point of mastery. [Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed for
each level and what they bring.

## Tools and supplies

- **Fishing rod**: needed. They fish with their best one: the most enchanted with Lure and Luck of the Sea, then the
    least worn. Each catch wears it by one point. Without a rod, they wait at the hut, and the hut asks the
    [Couriers](courier.md) for one.

A fishing rod has no material: the hut's level only limits its enchantments. None at levels 1 and 2, then 1, 2, and no
limit at level 5. See [Jobs and mastery](../guides/jobs-and-mastery.md).

## Equipment

- ![Straw Hat](../assets/items/straw_hat.png) **Straw Hat**: +2% work and walking speed.

    ![Straw Hat recipe](../assets/recipes/straw_hat.png)

    ```text
     -   |   -   |  -
    Wool | Wheat | Wool
     -   |   -   |  -
    ```

- ![Peasant Tunic](../assets/items/peasant_tunic.png) **Peasant Tunic**: +2% work and walking speed.

    ![Peasant Tunic recipe](../assets/recipes/peasant_tunic.png)

    ```text
    Wool |   -   | Wool
    Wool | Wheat | Wool
     -   |   -   |  -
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

Craft the pieces yourself at a crafting table, with wool of any color, and put them in the
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Fisherman puts them on.

## Good to know

- **Full chests**: they say so every 5 minutes. With room left on them, they keep fishing; otherwise they wait.
- **Never through a wall**: a spot with a block between their eyes and the bobber is never used.
- **A spot they cannot reach** is avoided for 5 minutes.
- **Statistics**: the job trains Dexterity, and half as much Endurance.
