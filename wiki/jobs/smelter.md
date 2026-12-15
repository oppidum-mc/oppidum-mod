---
type: job
id: smelter
name: Smelter
aliases: [founder, foundryman, metalworker]
category: Industry
status: available
building: smeltery
summary: The Smeltery's worker. Smelts ore into ingots at the blast furnaces, and makes metal blocks, nuggets, cut copper and netherite.
source_commit: e21def0
---

## Overview

The Smelter works at the [Smeltery](../buildings/smeltery.md), one per building. They make only the metal the village is
missing, and store it in the Smeltery's chests.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

- **Smelting**: at the blast furnaces of the plan, Minecraft does the smelting, 5 seconds per ingot and per blast
    furnace. They take out what is ready, put in what is missing, no more, shared between the blast furnaces, and add
    just the fuel needed.
- **Assembling**: at the Smeltery's block, blocks, nuggets, raw ore blocks, mineral blocks and netherite.
- **Cutting copper**: at the stonecutter of the plan, from level 3.
- **Storing**: with nothing left to make, they put away what they produced.

At the same priority, smelting comes before assembling. They smelt the ingots a block needs first, without going
through the [Warehouse](../buildings/warehouse.md).

### Mastery

Each ingot taken out of a blast furnace earns one point of mastery, and so does each piece assembled or cut. Each one
also counts towards working out the Smeltery's next family of recipes.
[Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed for each level and what they bring.

## Tools and supplies

No tool.

- **Ore**: brought by the [Couriers](courier.md) from the [Warehouse](../buildings/warehouse.md).
- **Fuel**: for the blast furnaces, as chosen on the Smeltery's **Fuel** page.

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

- **All 4 pieces**: half as many breaks, on top of the +8% work and walking speed of the four pieces.

Craft the pieces yourself at a crafting table, with wool of any color, and put them in the
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Smelter puts them on.

## Good to know

- **Extra pieces**: their Dexterity sometimes gives an extra piece when assembling, never at the blast furnace.
- **Full chests**: they say so ("My smeltery's chests are full: I can't store what I smelt anymore.").
- **Statistics**: the job trains Strength, and half as much Endurance.
