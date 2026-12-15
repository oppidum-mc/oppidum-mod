---
type: job
id: copyist
name: Copyist
aliases: [scribe, writer, monk]
category: Building
status: available
building: library
summary: The Library's worker. Copies treatises that help a workshop of the village work out its recipes faster.
source_commit: e21def0
---

## Overview

The Copyist works at the [Library](../buildings/library.md): 1 post, 2 from level 3, 3 at level 5. They copy treatises
on the craft of one workshop of the village, chosen on the Library's **Settings** page.

With "Job assignment" set to "Automatic", the default, the nearest adults without a job take the posts as soon as the
building is finished. With "Chosen by the player", you pick who takes them on the Library's **Copyists** page.

## What they do

By day, in this order:

1. **Storing**: a treatise they have just finished goes into the Library's chests.
2. **Getting ready**: they write with the book and quill they carry. Without one, they make one from a book, an ink sac
    and a feather they carry, or take what they need from the Library's chests. Without anything, they wait: the Library
    asks the [Couriers](courier.md) for it.
3. **Writing**: within 2 blocks of the Library's block, book and quill in hand, turning a page every 3 seconds. A
    treatise takes a quarter of a working day, shortened by their work speed and their Intelligence.

What they have written is kept when they stop for a meal or the night, but lost if the server restarts.

The finished book becomes a **treatise**, such as "Treatise — Sawyer", signed by the Copyist. Its page names the craft,
the Copyist, the Library's village, and the family of recipes it will help work out.

### What a treatise does

Each treatise adds a quarter of what the studied workshop needs to work out its next family of recipes: 16 crafts at
the [Sawmill](../buildings/sawmill.md), 4 at the [Forge](../buildings/forge.md). It never goes beyond that threshold.

### Mastery

Each treatise earns one point of mastery. [Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed for
each level and what they bring.

## Tools and supplies

- **Book, ink sac and feather**: one set per treatise, brought by the [Couriers](courier.md) from the
    [Warehouse](../buildings/warehouse.md). A book and quill works too. No building makes books: bring them yourself.

## Equipment

- ![Scholar's Cap](../assets/items/scholar_cap.png) **Scholar's Cap**: +2% work and walking speed.

    ![Scholar's Cap recipe](../assets/recipes/scholar_cap.png)

    ```text
     -   |    -    |  -
    Wool | Feather | Wool
     -   |    -    |  -
    ```

- ![Long Dark Robe](../assets/items/dark_robe.png) **Long Dark Robe**: +2% work and walking speed.

    ![Long Dark Robe recipe](../assets/recipes/dark_robe.png)

    ```text
    Wool |    -    | Wool
    Wool | Feather | Wool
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
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Copyist puts them on.

## Good to know

- **Nothing to copy**: when no workshop has a family of recipes left to work out at its level, they say so and wait at
    the Library.
- **Full chests**: when the Library's chests are full, they say they cannot put their treatise away.
- **Statistics**: the job trains Intelligence, and half as much Dexterity.
