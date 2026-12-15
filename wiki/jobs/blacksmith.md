---
type: job
id: blacksmith
name: Blacksmith
aliases: [smith, armorer, weaponsmith, toolsmith]
category: Industry
status: available
building: forge
summary: The Forge's worker. Makes tools, swords, armor, shields and ironwork at the anvil, and their quality grows with skill.
source_commit: e21def0
---

## Overview

The Blacksmith works at the [Forge](../buildings/forge.md), one per building. They make only what the village is
missing, and store it in the Forge's chests.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

- **Forging**: at the nearest anvil of the plan, or at the Forge's block, with Minecraft's crafting recipes: 3 seconds
    per piece at normal speed, with the sound of the anvil. A chipped or damaged anvil still works, and is not worn.
- **Storing**: what they make goes into the Forge's chests. They never use it themselves.

### Mastery

Each piece earns one point of mastery. Each one also counts towards working out the Forge's next family of recipes.
[Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed for each level and what they bring.

## Tools and supplies

No tool.

- **Ingots and nuggets**: from the [Smeltery](../buildings/smeltery.md), or the
    [Warehouse](../buildings/warehouse.md).
- **Planks, sticks and chests**: from the [Sawmill](../buildings/sawmill.md).
- **Diamonds, leather, cobblestone and torches**: from the [Warehouse](../buildings/warehouse.md).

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
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Blacksmith puts them on.

## Good to know

- **Piece quality**: each tool, weapon, piece of armor, shield, pair of shears or Mage Staff they make gets a quality,
    from Common to Masterpiece. The chance grows with their Dexterity and their mastery, and the level of the
    [Forge](../buildings/forge.md) sets the best quality possible. A Masterwork or a Masterpiece is announced to all
    members.
- **Extra pieces**: their Dexterity gives a chance of an extra piece for buckets, chains, iron bars, lanterns and rails.
    Never for tools, weapons, armor, shields, shears or minecarts, which do not stack.
- **Full chests**: they say so ("My forge's chests are full: I can't store what I forge anymore.").
- **Statistics**: the job trains Strength, and half as much Dexterity.
