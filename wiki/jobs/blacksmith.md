---
type: job
id: blacksmith
name: Blacksmith
aliases: [smith, armorer, weaponsmith, toolsmith]
category: Industry
status: available
building: forge
summary: The Forge's worker. Makes tools, swords, armor, shields and ironwork at the anvil, better with skill, and fuses enchanted books onto them.
source_commit: a076ca4
---

## Overview

The Blacksmith works at the [Forge](../buildings/forge.md), one per building. They make only what the village is
missing, and store it in the Forge's chests. They also spend experience levels to fuse enchanted books onto the pieces
they have just forged.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

- **Forging**: at the nearest anvil of the plan, or at the Forge's block, with Minecraft's crafting recipes: 3 seconds
    per piece at normal speed, with the sound of the anvil. Forging costs no experience and never wears the anvil.
- **Fusing a book**: onto a piece they have just forged, if the Forge has an enchanted book that fits (see below).
- **Storing**: what they make goes into the Forge's chests. They never use it themselves.

### Fusing enchanted books

After each piece forged at an anvil, they look for an enchanted book that fits it in the Forge's chests. If there is
one, they take it with the Bottles o' Enchanting they need, throw the bottles at themselves, one per second, until they
reach the price, then fuse the book onto the piece.

A book fits when:

- **all its enchantments** can go on the piece;
- its **price** is level 30 at most. It is the price a player would pay at an anvil: 3 levels for Unbreaking III, 5 for
    Efficiency V, 6 for Fortune III;
- the **number of enchantments** stays within what the quality of the piece and the level of the building that waits for
    it allow: see [Jobs and mastery](../guides/jobs-and-mastery.md). So a piece for a level 1 or 2 building never gets
    any, and neither does a piece made for the Forge's own stock.

Among several books, they choose the one that gives the most enchantments, then the most expensive one.

- **Levels**: they gain them from Bottles o' Enchanting, like a player, up to level 30. The **Statistics** page of their
    window shows "Level 12", for example. They never fill bottles themselves.
- **Never waiting**: without enough levels and bottles, or without an anvil, the piece leaves without a book, which
    stays for the next one.
- **The anvil wears out**: each fusion has a 12% chance to wear it, until it breaks: see the
    [Forge](../buildings/forge.md).

### Mastery

Each piece earns one point of mastery. Each one also counts towards working out the Forge's next family of recipes.
[Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed for each level and what they bring.

## Tools and supplies

No tool.

- **Ingots and nuggets**: from the [Smeltery](../buildings/smeltery.md), or the
    [Warehouse](../buildings/warehouse.md).
- **Planks, sticks and chests**: from the [Sawmill](../buildings/sawmill.md).
- **Diamonds, leather, cobblestone and torches**: from the [Warehouse](../buildings/warehouse.md).
- **Enchanted books**: made at the [Enchanter](../buildings/enchanter.md), or put in the Forge's chests by you.
- **Bottles o' Enchanting**: filled by the village's other workers, see [Inhabitants](../guides/inhabitants.md).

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
- **Tools already in use** never come back to the Forge to be enchanted: only new pieces are.
- **When they die**, all their experience drops as orbs.
- **Full chests**: they say so ("My forge's chests are full: I can't store what I forge anymore.").
- **Statistics**: the job trains Strength, and half as much Dexterity.
