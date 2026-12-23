---
type: job
id: cook
name: Cook
aliases: [chef, kitchen worker]
category: Building
status: available
building: refectory
summary: The Refectory's worker. Smokes meat, fish and potatoes, and makes soups and stews for the village's meals.
source_commit: a076ca4
---

## Overview

The Cook works at the [Refectory](../buildings/refectory.md), one per building. They cook what the village's meals are
missing, in the smokers of the building, and make soups and stews at its crafting table. Without a Cook, the Refectory
serves no meals.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

- **Smoking**: at the smokers of the plan, Minecraft does the cooking. In front of a smoker, the Cook takes out what is
    cooked, puts in the raw food of a dish the meals are missing, and adds just the fuel needed, no more. One coal cooks
    8 items.
- **Soups and stews**: at the crafting table, once the Refectory has worked them out: beetroot soup (6 beetroots and a
    bowl), mushroom stew (a red and a brown mushroom, a bowl), rabbit stew (cooked rabbit, a carrot, a baked potato, a
    mushroom and a bowl), Fish Soup (cooked cod or salmon, a carrot, a beetroot and a bowl). For a rabbit stew, they
    smoke the rabbit and the potato first; for a Fish Soup, the fish.
- **Dried kelp blocks**: 9 dried kelp at the crafting table, once worked out.
- **Storing**: they keep their dishes on them while they work at the smokers, then put them in the Refectory's chests
    and take the raw food and fuel for what is left to cook.

With nothing missing from the meals and nothing to store, they wait, and check again every 5 seconds.

### Mastery

Each dish taken out of a smoker earns one point of mastery, and so does each soup, stew or block made. Each one also
counts towards working out the next recipe of the Refectory. [Jobs and mastery](../guides/jobs-and-mastery.md) gives
the points needed for each level and what they bring.

## Tools and supplies

No tool.

- **Raw food**: raw meat, cod, salmon, potatoes and kelp, for the dishes the meals are missing, brought by the
    [Couriers](courier.md) from the [Warehouse](../buildings/warehouse.md).
- **Soup ingredients**: beetroots, mushrooms, carrots, and bowls made by the [Sawmill](../buildings/sawmill.md).
- **Fuel**: coal or wood, as chosen on the Refectory's **Fuel** page.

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

- **All 4 pieces**: half as many breaks, on top of the +8% work and walking speed of the four pieces.

Craft the pieces yourself at a crafting table, with wool of any color, and put them in the
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Cook puts them on.

## Good to know

- **Full chests**: when the Refectory's chests are full, the Cook says so, at most every 5 minutes.
- **No complaints about ingredients**: a missing ingredient or fuel shows on the **Deliveries** page of the
    [Couriers' Relay](../buildings/couriers-relay.md), not in the chat.
- **Never a kelp block undone**: the Cook never turns a dried kelp block back into dried kelp, and the smokers never
    burn it.
- **Statistics**: the job trains Dexterity, and half as much Action speed.
