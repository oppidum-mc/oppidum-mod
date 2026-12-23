---
type: job
id: baker
name: Baker
aliases: [breadmaker, pastry cook]
category: Industry
status: available
building: bakery
summary: The Bakery's worker. Bakes bread at the crafting table from wheat, then Meat Pies, pumpkin pies, cakes, Fruit Tarts and hay bales.
source_commit: a076ca4
---

## Overview

The Baker works at the [Bakery](../buildings/bakery.md), one per building. They make the bread the village is missing,
and the other recipes the Bakery has worked out.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

Every 5 seconds without a task, they look at what the village is missing.

- **Fetching**: they take 16 wheat at a time from the Bakery's chests, and the other ingredients of the recipe.
- **Baking**: at the crafting table of the plan, like a player: 3 wheat for a bread.
- **Storing**: they put what they made in the Bakery's chests when they have nothing left to do or no more room.

When nothing is missing, they do nothing. When something is missing but not its ingredients, they wait, without a
word: the Bakery asks the [Couriers](courier.md) for them.

### Mastery

Each piece made earns one point of mastery: bread, Meat Pie, pumpkin pie, cake, Fruit Tart or hay bale. Each one also
counts towards working out the Bakery's next recipe. [Jobs and mastery](../guides/jobs-and-mastery.md) gives the points
needed for each level and what they bring.

## Tools and supplies

No tool.

- **Wheat**, from the [Farm](../buildings/farm.md).
- **Raw meat**, for Meat Pies: the [Couriers](courier.md) bring the one the [Warehouse](../buildings/warehouse.md) has
    the most of.
- **Pumpkins, sugar, eggs and milk**, for pies and cakes. You supply the sugar: see the
    [Bakery](../buildings/bakery.md).
- **Apples or sweet berries**, for Fruit Tarts, from the [Lumberjack's Hut](../buildings/lumberjacks-hut.md) and the
    [Farm](../buildings/farm.md).

## Equipment

- ![White Coif](../assets/items/white_coif.png) **White Coif**: +2% work and walking speed.

    ![White Coif recipe](../assets/recipes/white_coif.png)

    ```text
     -   |  -   |  -
    Wool | Bowl | Wool
     -   |  -   |  -
    ```

- ![White Apron](../assets/items/white_apron.png) **White Apron**: +2% work and walking speed.

    ![White Apron recipe](../assets/recipes/white_apron.png)

    ```text
    Wool |  -   | Wool
    Wool | Bowl | Wool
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

- **All 4 pieces**: +10% chance of an extra piece with each craft, on top of the +8% work and walking speed of the four
    pieces.

Craft the pieces yourself at a crafting table, with wool of any color, and put them in the
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Baker puts them on.

## Good to know

- **Full chests**: they say so ("My bakery's chests are full: I can't store my bread anymore."), at most every 5
    minutes, and try again later.
- **Extra pieces**: their Dexterity gives a chance of an extra piece with each craft, from 0% to 20%; the full outfit
    adds its 10% to it. Never for cakes, which do not stack.
- **They do not eat the bread they carry**.
- **Statistics**: the job trains Dexterity, and half as much Action speed.
