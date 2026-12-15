---
type: job
id: compost-maker
name: Compost Maker
aliases: [composter, compost worker, manure maker]
category: Agriculture
status: available
building: compost-yard
summary: The Compost Yard's worker. Composts the village's useless leftovers into bone meal, and makes Manured Soil and bone blocks.
source_commit: e21def0
---

## Overview

The Compost Maker works at the [Compost Yard](../buildings/compost-yard.md), one per building. They compost the
village's useless leftovers into bone meal, and make the Manured Soil and bone blocks the village is missing.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

By day:

1. **Making**: when the village is missing Manured Soil or bone blocks and they have what it takes, they make them at
    the Compost Yard's block, 3 seconds per recipe at normal speed.
2. **Composting**, one armful at a time:
    1. they take the bone meal out of a ready composter;
    2. they pour the leftovers they carry into the nearest composter that takes them, one item at a time;
    3. they take from the chests an armful of leftovers, up to 32, those the chests have the most of;
    4. they store the bone meal in the Compost Yard's chests.

With nothing to compost, they wait, without a word.

### Mastery

Each leftover poured earns one point of mastery, and so does each recipe made.
[Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed for each level and what they bring.

## Tools and supplies

No tool.

- **Leftovers**: seeds, poisonous potatoes and saplings, brought by the [Couriers](courier.md) from the
    [Warehouse](../buildings/warehouse.md).
- **Dirt and bone meal**: for Manured Soil and bone blocks.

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
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Compost Maker puts them on.

## Good to know

- **A composter out of reach**: they say so and try again later.
- **Full chests**: they tell all members every 5 minutes that they cannot store bone meal or Manured Soil anymore.
- **Statistics**: the job trains Endurance, and half as much Action speed.
