---
type: building
id: bakery
name: Bakery
aliases: [bakehouse, bread, baking, oven, meat pie]
category: Industry
status: available
max_level: 5
jobs: [baker]
unlock: A finished Builder's Hut in the village.
summary: The village's bakehouse. Its Baker turns wheat into bread, then meat pies, pumpkin pies, cakes and hay bales.
source_commit: e21def0
---

## Overview

The Bakery bakes for the village. Its worker, the [Baker](../jobs/baker.md), makes bread from the [Farm](farm.md)'s
wheat, then learns the Meat Pie, the pumpkin pie and the cake. Its bread feeds the [Refectories](refectory.md), the
[Taverns](tavern.md) and the [Town Hall](town-hall.md)'s reserve.

It only makes what the village is missing. How workshops work: [Workshops](../guides/workshops.md).

## How to get it

1. Craft the **Bakery** block, with planks of any wood:

    ![Bakery recipe](../assets/recipes/bakery_block.png)

    ```text
      -    |  Wheat  |   -
    Planks | Furnace | Planks
    Planks |  Planks | Planks
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Bakery.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Bakery's window
(right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are upgrading
to.

## Workers

One [Baker](../jobs/baker.md), at every level.

## Levels

Each level keeps the recipes of the levels before it.

| Level | Chests | Barrels | Known | To work out |
|---|---|---|---|---|
| 1 | 1 | 1 | Bread | Hay bale |
| 2 | 1 | 3 | - | Meat Pie |
| 3 | 2 | 6 | - | Pumpkin pie |
| 4 | 3 | 8 | - | Cake |
| 5 | 3 | 9 | - | - |

- **To work out**: what the Bakery learns by working, one at a time. Each one takes 64 pieces. The hay bale always
    comes last, after the foods its level allows.

The Baker works at the crafting table of the plan. The furnace and smokers of its plans are decoration.

## Production

### What it makes

- **Bread**: 3 wheat.
- **Hay bale**: 9 wheat. The Bakery never undoes a hay bale.
- **Meat Pie**, a food of the mod: 2 wheat and one raw beef, porkchop, mutton or chicken, from the [Ranch](ranch.md).
    It is as filling as a steak, and it is the food workers take with them.

    ![Meat Pie](../assets/items/meat_pie.png)

    ![Meat Pie recipe](../assets/recipes/meat_pie.png)

    ```text
      -   |  -   |   -
    Wheat | Beef | Wheat
      -   |  -   |   -
    ```

- **Pumpkin pie**: a pumpkin, sugar and an egg.
- **Cake**: 3 milk buckets, 2 sugar, an egg and 3 wheat. Never served at the Refectory: inhabitants do not eat cake.

### What it makes first

1. The bread the meals of the [Refectories](refectory.md) and [Taverns](tavern.md), and the [Town Hall](town-hall.md)'s
    reserve, are missing.
2. The minimum stock of other buildings.
3. Its own stock, set on its **Stock** page. Bread and wheat are listed from the start.

What it makes for a Refectory or the reserve stays in its chests, and a [Courier](../jobs/courier.md) delivers it
straight there.

## Good to know

- **Pumpkins and sugar**: no job gathers them, so you supply them. For pumpkin pies and cakes, bring them to the
    [Warehouse](warehouse.md).
- **Milk**: from the [Warehouses](warehouse.md), brought by you or milked by the [Ranch](ranch.md) for its own stock.
- **Eggs** come from the [Ranch](ranch.md)'s chickens.
- **No worker, no bread**: an empty or paused Bakery makes nothing.
