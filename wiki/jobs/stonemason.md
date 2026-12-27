---
type: job
id: stonemason
name: Stonemason
aliases: [mason, stone carver, stoneworker]
category: Industry
status: available
building: stonemasons-workshop
summary: The Stonemason's Workshop's worker. Cuts, assembles and fires the stone pieces the village is missing.
source_commit: 8062d74
---

## Overview

The Stonemason works at the [Stonemason's Workshop](../buildings/stonemasons-workshop.md), one per building. They make
only what the village is missing, and store it in the workshop's chests.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

- **Cutting**: at the stonecutters of the plan, with Minecraft's stonecutter recipes: a block gives a block, a stair,
    two slabs or a wall. Clay tile roofs, slate roofs and arches are cut there too.
- **Assembling**: at the crafting table, for what is not cut: sandstone, brick blocks, furnaces, clay blocks, stone
    pressure plates and buttons, flower pots, decorated pots, chimney pots, daub, large arches, quartz and prismarine
    blocks…
- **Firing**: at the furnaces of the plan, Minecraft does the firing, 10 seconds per block and per furnace. They take
    out what is fired, put in what is missing, no more, and add just the fuel needed.
- **Storing**: with nothing left to make, they put away what they produced.

For each piece, they use the nearest station still in place.

### Mastery

Each piece cut or taken out of a furnace earns one point of mastery, in-between pieces included. Each one also counts
towards working out the workshop's next family of recipes. [Jobs and mastery](../guides/jobs-and-mastery.md) gives the
points needed for each level and what they bring.

## Tools and supplies

No tool.

- **Stone**: brought by the [Couriers](courier.md) from the [Warehouse](../buildings/warehouse.md).
- **Fuel**: for the furnaces, as chosen on the workshop's **Fuel** page.

## Equipment

- ![Leather Cap](../assets/items/leather_cap.png) **Leather Cap**: +2% work and walking speed.

    ![Leather Cap recipe](../assets/recipes/leather_cap.png)

    ```text
     -   |    -    |  -
    Wool | Leather | Wool
     -   |    -    |  -
    ```

- ![Leather Apron](../assets/items/leather_apron.png) **Leather Apron**: +2% work and walking speed.

    ![Leather Apron recipe](../assets/recipes/leather_apron.png)

    ```text
    Wool |    -    | Wool
    Wool | Leather | Wool
     -   |    -    |  -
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

- **All 4 pieces**: +10% chance of an extra piece with each craft, on top of the +8% work and walking speed of the four
    pieces.

Craft the pieces yourself at a crafting table, with wool of any color, and put them in the
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Stonemason puts them on.

## Good to know

- **Extra pieces**: their Dexterity gives a chance of an extra piece with each craft, from 0% to 20%; the full outfit
    adds its 10% to it. Never for what is fired in a furnace.
- **Full chests**: they say so ("My workshop's chests are full: I can't store what I cut anymore.").
- **Statistics**: the job trains Strength, and half as much Dexterity.
