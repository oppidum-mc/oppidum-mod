---
type: building
id: refectory
name: Refectory
aliases: [canteen, kitchen, dining hall, meals, food hall]
category: Building
status: available
max_level: 5
jobs: [cook]
unlock: A finished Builder's Hut in the village.
summary: The village's kitchen and dining hall. Its Cook smokes meat and fish and makes soups, and hungry inhabitants come to eat at its chests.
source_commit: a076ca4
---

## Overview

The Refectory cooks and serves the village's meals. Its worker, the [Cook](../jobs/cook.md), cooks meat, fish and
potatoes in the building's smokers, then makes soups and stews at its crafting table. Hungry inhabitants come to its
chests to eat.

Until a Refectory serves meals, the village eats from the reserve of the [Town Hall](town-hall.md).

## How to get it

1. Craft the **Refectory** block, with planks of any wood:

    ![Refectory recipe](../assets/recipes/refectory_block.png)

    ```text
      -    |  Bowl  |   -
    Planks | Smoker | Planks
    Planks | Planks | Planks
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Refectory.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Refectory's
window (right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are
upgrading to.

## Workers

One [Cook](../jobs/cook.md), at every level. Without a Cook, the Refectory is closed: it serves nothing and asks for no
food.

## Levels

Each level keeps the recipes of the levels before it.

| Level | Smokers | Crafting tables | Chests | Barrels | To work out |
|---|---|---|---|---|---|
| 1 | 2 | 1 | 1 | 2 | Dried kelp block |
| 2 | 3 | 1 | 2 | 3 | Beetroot soup |
| 3 | 3 | 2 | 3 | 7 | Mushroom stew |
| 4 | 3 | 2 | 4 | 10 | Rabbit stew |
| 5 | 3 | 2 | 4 | 11 | Fish Soup |

- **Smokers**: the smokers of the plan, the only ones the Cook uses. The furnace, cauldron and campfire of the plans
    are decoration.
- **To work out**: what the Refectory learns by working, one at a time. Each one takes 64 dishes, smoked dishes
    included. The smoker dishes are known from level 1. The dried kelp block always comes last, after the soups and stews
    its level allows.

## Production

### What it makes

- **At the smokers**, known from level 1: cooked beef, porkchop, chicken, mutton, rabbit, cod and salmon, baked
    potatoes and dried kelp.
- **At the crafting table**, once worked out: beetroot soup, mushroom stew, rabbit stew, Fish Soup and dried kelp
    blocks.
- **Fish Soup**, a food of the mod: a cooked cod or salmon, a carrot, a beetroot and a bowl. It is as filling as a
    rabbit stew, and gives the bowl back.

    ![Fish Soup](../assets/items/fish_soup.png)

    ![Fish Soup recipe](../assets/recipes/fish_soup.png)

    ```text
    Cooked cod | Carrot | Beetroot
       Bowl    |   -    |    -
        -      |   -    |    -
    ```

It only cooks what the meals are missing. The **Recipes** page shows each recipe as "Known", "Lv. N" or
"Undiscovered", with the progress of the next one.

### The menu

The **Menu** page lists 24 foods, each one served (✔) or not (✘); a click switches it. Everything is served by default.

The menu decides what inhabitants take, what the Cook cooks, and what the Refectory asks for and keeps: the eight smoker
dishes, bread, cookies, meat pie, pumpkin pie, Fruit Tart, mushroom stew, beetroot soup, rabbit stew, Fish Soup,
carrots, apples, beetroots, melon slices, sweet berries, glow berries and dried kelp.

Raw meat, raw fish and raw potatoes are never served at the Refectory: they are for the Cook.

### Meals

- A hungry inhabitant goes to the nearest chest that has a served food, among all the Refectories and open
    [Taverns](tavern.md). They take one food, a prepared dish before a raw one such as a carrot, eat it there and put
    back the leftovers, such as the empty bowl.
- The Refectory asks the [Couriers](../jobs/courier.md) for its share: 3 served foods per inhabitant who eats there,
    plus one [Meat Pie](bakery.md) to take away per worker. Each inhabitant counts for the place to eat nearest to their
    bed.
- What is ready comes first, here or in the [Warehouse](warehouse.md). The rest is made or brought, in this order:
    elaborate dishes (soups, stews, pumpkin pies and Fruit Tarts), from the highest level down; foods served as they
    are, such as carrots; then bread and smoked dishes. The ingredients of the elaborate dishes are set aside for them.
    When the village does not have enough for all its meals, it follows the order of the menu instead.
- Smoked dishes, soups and stews are made by the Cook, those of the [Taverns](tavern.md) too; bread, pies and tarts by
    the [Bakery](bakery.md).
- It also asks for the raw food, bowls and fuel the Cook needs. Bowls come from the [Sawmill](sawmill.md).

## Good to know

- **Fuel**: the **Fuel** page chooses what the smokers burn. See [Workshops](../guides/workshops.md).
- **Kelp**: no job gathers kelp. Bring it yourself.
- **Closed without its Cook**: the village eats at another Refectory, at an open [Tavern](tavern.md), or from the
    [Town Hall](town-hall.md)'s reserve, which is supplied again. The Refectory's window says so in red.
- **Closed during an upgrade**: the village eats elsewhere until the works are done.
- **Settlers need food**: no settler arrives unless there is something to eat, at a Refectory or in the reserve.
