---
type: job
id: sawyer
name: Sawyer
aliases: [woodworker, carpenter]
category: Industry
status: available
building: sawmill
summary: The Sawmill's worker. Saws logs into planks and makes the village's wooden pieces, tools and sword included.
source_commit: 8062d74
---

## Overview

The Sawyer works at the [Sawmill](../buildings/sawmill.md), one per building. They saw logs, assemble wooden pieces and
store them in its chests, making only what the village is missing.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

- **Sawing**: at the saws of the building (its stonecutters), for planks, sticks, slabs, stairs, pressure plates,
    buttons, wood blocks, beams, shingle roofs and trade signs.
- **Assembling**: at its crafting table, for everything else, such as doors, chests, boats, furniture and wooden
    tools.
- **Stripping**: at a saw, axe in hand, for stripped logs and stripped wood blocks. Each one wears the axe by one
    point.
- **Storing**: with nothing left to make, they put away what they produced.

They fetch at most 16 of each ingredient at a time, and never start a piece they cannot finish: they wait for the
[Couriers](courier.md) instead.

### Mastery

Each craft earns one point of mastery, even when it gives several items: four planks sawn from one log are one point.
[Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed for each level and what they bring.

## Tools and supplies

- **Axe**: their only tool, used for stripping only. They take one from the chests of the
    [Sawmill](../buildings/sawmill.md) and keep it. If there is none, the building asks the [Couriers](courier.md) for one.
- **Logs**: brought by the [Couriers](courier.md) from the [Warehouse](../buildings/warehouse.md), in the wood to saw.
    Stems for Nether wood, bamboo for bamboo.
- **Other ingredients**: for some of the mod's [building blocks](../guides/building-blocks.md), such as daub or string,
    also brought by the Couriers.

At level 1, only a wooden or stone axe without enchantments will do. Higher levels allow better ones: see
[Jobs and mastery](../guides/jobs-and-mastery.md).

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
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Sawyer puts them on.

## Good to know

- **Extra pieces**: their Dexterity also gives a chance of an extra piece, from 0% to 20%; the full outfit adds its 10%
    to it. Never for stripping, nor for items that do not stack, such as tools, swords and boats.
- **Piece quality**: the wooden tools and sword they make can be better than Common. The chance grows with their
    Dexterity and their mastery, and the level of the [Sawmill](../buildings/sawmill.md) sets the best quality possible. A
    Masterwork or a Masterpiece is announced to all members of the village.
- **Their axe is theirs**: it is never sent to the [Warehouse](../buildings/warehouse.md) or to another building, unlike
    the wooden axes they make for the village.
- **They do not use what they make**: a wooden tool or sword they craft goes to the chests, never into their hands.
