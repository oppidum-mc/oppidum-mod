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
summary: The village's smithy. Its Blacksmith makes the tools, swords, armor, shields and ironwork the village is missing, and enchants some with books.
source_commit: 8062d74
---

## Overview

The Forge works metal. Its worker, the [Blacksmith](../jobs/blacksmith.md), makes at the anvil the tools, swords, armor
and shields of the inhabitants, the ironwork of the buildings and the anvil itself. Wooden tools and swords come from
the [Sawmill](sawmill.md). The Blacksmith also fuses enchanted books onto some of the pieces they forge.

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
3. Choose one of its four designs with **◀ Variant ▶** (see below), place its outline and confirm. The
    [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Forge's window
(right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are upgrading
to.

### Designs

Four designs, with the same equipment and the same job. A Forge keeps its design at every level.

- **Variant 1**: industrial.
- **Variant 2**: octagonal.
- **Variant 3**: an open hall.
- **Variant 4**: a water mill. The water of its wheel comes with level 5: it needs no river.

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
- **Ironwork**: iron and copper doors and trapdoors, heavy and light weighted pressure plates, lightning rods,
    cauldrons, lantern brackets, hanging pots and rope hooks.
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
4. Its own stock to keep, set on its **Storage** page: add the pieces you want with "Add held item".

A piece made for a building is delivered straight from the Forge by a [Courier](../jobs/courier.md).

### Materials

- Ingots and nuggets from the [Smeltery](smeltery.md), and planks, sticks and chests from the [Sawmill](sawmill.md),
    carried straight to the Forge.
- Ropes from the [Sawmill](sawmill.md), for rope hooks.
- Diamonds, leather, cobblestone and torches, from the [Warehouse](warehouse.md).

### Enchanted books

The [Blacksmith](../jobs/blacksmith.md) fuses an enchanted book onto a piece they have just forged, at an anvil, at the
same price in levels as for a player. The page of the job gives the rules. What the Forge does for it:

- **Books you bring**: put enchanted books in the Forge's chests, and they stay there until a piece fits.
- **Books it asks for**: for each piece it forges for a building of level 3 or higher, the Forge asks the
    [Couriers](../jobs/courier.md) for one enchanted book that fits it, with a single enchantment, if a
    [Warehouse](warehouse.md) has one. They bring the most powerful. The **Deliveries** page shows it as "Enchanted book
    (Iron Pickaxe)", for example. The [Enchanter](enchanter.md) makes such books.
- **Bottles o' Enchanting**: the Forge asks for those the Blacksmith needs to reach the price of its most expensive
    book. They come from the village's other workers: see [Inhabitants](../guides/inhabitants.md).

The Forge never waits for a book, a bottle or a level: without them, the piece leaves as it is, and a book that arrives
late waits for the next piece.

### Worn anvils

Forging never wears an anvil, but each fusion has a 12% chance to wear it, as for a player: chipped, then damaged, then
broken. A chipped or damaged anvil still works, and the Forge stays in good shape. A broken one puts the Forge in "Needs
repair": start the repair, and the [Builder](../jobs/builder.md) places a new anvil. Meanwhile, the Blacksmith uses
another anvil of the Forge. Without any anvil left, they forge at the Forge's block, without fusing books.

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
- **Building materials**: every design uses the mod's [building blocks](../guides/building-blocks.md), such as shingle
    roofs, from level 1. Leaded glass panes, arched windows and grain sacks are made by no workshop: craft them
    yourself.
