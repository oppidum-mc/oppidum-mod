---
type: job
id: enchanter-job
name: Enchanter (job)
aliases: [enchantress, book enchanter]
category: Building
status: available
building: enchanter
summary: The Enchanter building's worker. Gains levels with Bottles o' Enchanting, then spends them at the table to enchant books.
source_commit: a076ca4
---

## Overview

The Enchanter works at the building of the same name, the [Enchanter](../buildings/enchanter.md), one per building. They
enchant books at its enchanting table, by the same rules as a player.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

They always aim for the strongest of the table's three offers, however long it takes to reach its level. By day:

1. **Storing**: a book they have just enchanted goes into the building's chests.
2. **Gaining levels**: below the level of the offer, they throw Bottles o' Enchanting at themselves next to the
    building's block, one per second. Each one gives 3 to 11 experience points, as for a player.
3. **Enchanting**: once at that level, with a book and the lapis lazuli, they go to the table. A book takes 5 seconds at
    normal speed.

When something is missing, they take it from the building's chests, or wait there until the [Couriers](courier.md) bring
it.

### Levels

The Enchanter gains experience levels like a player, up to level 30. The **Statistics** page of their window shows
"Level 12", for example, with a bar towards the next one.

Each book costs 1 to 3 levels and as much lapis lazuli, depending on the place of the offer: 3 for the third one. The
table then makes new offers.

From nothing, level 30 takes about 200 bottles. After that, going back from level 27 to level 30 takes about 44.

### Mastery

Each enchanted book earns one point of mastery. [Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed
for each level and what they bring.

## Tools and supplies

No tool. The [Couriers](courier.md) bring everything from the [Warehouse](../buildings/warehouse.md):

- **Bottles o' Enchanting**: filled by the village's other workers, see [Inhabitants](../guides/inhabitants.md).
- **Books**: one at a time. No building makes them: bring them yourself.
- **Lapis lazuli**: 1 to 3 per book, from the [Mine](../buildings/mine.md) or from you.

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
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Enchanter puts them on.

## Good to know

- **An icon crossed out in red** above their head shows what they are waiting for: a Bottle o' Enchanting, a book or
    lapis lazuli. They say nothing in the chat about it.
- **Full chests**: when the building's chests are full, they say they cannot put their enchanted book away.
- **When they die**, all their experience drops as orbs.
- **Statistics**: the job trains Intelligence, and half as much Dexterity.
