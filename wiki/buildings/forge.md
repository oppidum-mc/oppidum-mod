---
type: building
id: forge
name: Forge
aliases: [smithy, blacksmith shop, anvil, tools, armor, weapons]
category: Industry
status: available
max_level: 5
jobs: [blacksmith]
unlock: A finished Builder's Hut in the village.
summary: The village's smithy. Its Blacksmith makes tools, swords, armor, shields and ironwork at the anvil, only what the village is missing.
source_commit: e21def0
---

## Overview

The Forge works metal. Its worker, the [Blacksmith](../jobs/blacksmith.md), makes at the anvil the tools, swords, armor
and shields of the inhabitants, the ironwork of the buildings and the anvil itself. Wooden tools and swords come from
the [Sawmill](sawmill.md).

It only makes what the village is missing. How workshops work: [Workshops](../guides/workshops.md).

## How to get it

1. Craft the **Forge** block, with a log of any wood:

    ![Forge recipe](../assets/recipes/forge_block.png)

    ```text
    - | Iron ingot | -
    - |   Anvil    | -
    - |    Log     | -
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Forge.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Forge's window
(right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are upgrading
to.

## Workers

One [Blacksmith](../jobs/blacksmith.md), at every level.

## Levels

Each level keeps the recipes of the levels before it.

| Level | Anvils | Chests | Barrels | Known | To work out | Best piece quality |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 0 | Stone tools and sword | Leather armor | Common |
| 2 | 2 | 2 | 1 | - | Iron tools and sword, iron armor, shields, iron items, gold tools, sword and armor, ironwork | Good Work |
| 3 | 2 | 4 | 3 | - | Anvil | Excellent Work |
| 4 | 2 | 5 | 3 | - | Diamond tools and sword, diamond armor, Mage Staffs | Masterwork |
| 5 | 3 | 5 | 4 | - | - | Masterpiece |

- **To work out**: what the Forge learns by working, one family at a time, in this order. Each one takes only 16
    pieces, against 64 in the other workshops.
- **Iron items**: buckets, shears, chains, iron bars, lanterns, rails, minecarts and minecarts with chests.
- **Ironwork**: iron and copper doors and trapdoors, heavy and light weighted pressure plates, lightning rods and
    cauldrons.
- **Best piece quality**: for the tools, weapons, armor, shields, shears and Mage Staffs it makes.

The blast furnaces, smithing tables, grindstones and cauldrons of its plans are decoration: the Forge smelts nothing.

## Production

### What it makes first

1. What construction sites and other jobs are missing, such as the lanterns, rails and minecarts of the [Mine](mine.md),
    and the minimum stock of other buildings.
2. **A tool or a weapon of any kind**, when a worker needs one and the village has none. The village picks one among
    what its workshops can make: the cheapest by default, never gold if there is another choice. A stone pickaxe, when
    the village has no [Sawmill](sawmill.md) at work.
3. **Armor for the guards** of the [Watchtowers](watchtower.md), when the Forge knows a piece the tower's level allows.
4. Its own stock to keep, set on its **Stock** page. Nothing is listed from the start.

A piece made for a building is delivered straight from the Forge by a [Courier](../jobs/courier.md).

### Materials

- Ingots and nuggets from the [Smeltery](smeltery.md), and planks, sticks and chests from the [Sawmill](sawmill.md),
    carried straight to the Forge.
- Diamonds, leather, cobblestone and torches, from the [Warehouse](warehouse.md).

### Mage Staff

The weapon of the [Mage](../jobs/mage.md) of the [Watchtower](watchtower.md), who asks for one. 250 uses, like an iron
sword. You can also craft it yourself:

![Mage Staff](../assets/items/mage_staff.png)

![Mage Staff recipe](../assets/recipes/mage_staff.png)

```text
  -   |     -      | Lapis lazuli
  -   | Gold ingot |      -
Stick |     -      |      -
```

## Good to know

- **Not made here**: netherite (it needs a smithing table), chainmail (no recipe in Minecraft), bows, arrows, soul
    lanterns, powered, detector and activator rails, and other minecarts.
- **Masterworks and Masterpieces** are announced to all members.
- **Not the Blacksmith's tools**: what the Forge makes is never kept by its Blacksmith. It goes to the building that
    asked for it, or to the [Warehouse](warehouse.md).
- **No worker, no production**: an empty or paused Forge makes nothing.
