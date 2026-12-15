---
type: building
id: fishermans-hut
name: Fisherman's Hut
aliases: [fisherman hut, fishermans hut, fishing hut, fishing, pier, fish]
category: Agriculture
status: available
max_level: 5
jobs: [fisherman]
unlock: A finished Builder's Hut in the village.
summary: A hut with a pier, built by the water. Its Fisherman fishes with a rod, like a player, for cod, salmon and more.
source_commit: e21def0
---

## Overview

The Fisherman's Hut stands at the water's edge, with a pier. Its worker, the [Fisherman](../jobs/fisherman.md), fishes
with a rod like a player: fish, but also junk and, in open water, treasure.

## How to get it

1. Craft the **Fisherman's Hut** block, with planks of any wood:

    ![Fisherman's Hut recipe](../assets/recipes/fisherman_block.png)

    ```text
      -    | Fishing rod |   -
    Planks |    Barrel   | Planks
    Planks |    Planks   | Planks
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Fisherman's Hut.
3. Place its outline at the edge of a lake, a river or the sea, its pier over the water, and confirm. The
    [Builder](../jobs/builder.md) constructs the rest.

The plans have no water: the water under the pier stays in place during the works.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the hut's window
(right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are upgrading
to.

## Workers

One [Fisherman](../jobs/fisherman.md), at every level.

## Levels

| Level | Catch wait | Fishing rod | Pier | Chests | Barrels |
|---|---|---|---|---|---|
| 1 | - | No enchantment | Short | 1 | 3 |
| 2 | 2.5 s shorter | No enchantment | 9 blocks out | 2 | 6 |
| 3 | 5 s shorter | Up to 1 enchantment | 9 blocks out | 3 | 7 |
| 4 | 7.5 s shorter | Up to 2 enchantments | 9 blocks out | 4 | 9 |
| 5 | 10 s shorter | No limit | 13 blocks out | 4 | 11 |

- **Catch wait**: Minecraft's wait before a fish bites, 5 to 30 seconds, is shorter at each level, as with the Lure
    enchantment. Never under 3 seconds.
- **Pier**: from the hut's block to the end of the pier, on stilts from level 2.

## Production

### What it makes

Minecraft's fishing loot, Luck of the Sea included: about 85% fish, 10% junk and 5% treasure without enchantment.
Treasure only comes in open water, as for a player: a 5 × 5 square of water around the bobber, with only air or lily
pads above.

The four fish (cod, salmon, tropical fish and pufferfish) are listed on the **Stock** page from the start. The catch
goes to the [Warehouse](warehouse.md) with the [Couriers](../jobs/courier.md), beyond that minimum stock.

### Where it fishes

Within 8 blocks of the hut, counted from the whole building, pier included: a surface water source, between 4 blocks
below the hut's block and 1 block above.

## Good to know

- **No water, no fishing**: the [Fisherman](../jobs/fisherman.md) says so every 5 minutes ("I can't find anywhere to
    fish: I need water within 8 blocks of my hut, and somewhere to stand.") and looks again every 30 seconds.
- **No bed**: like every building but the [House](house.md), the hut lodges nobody.
- **Cooking the fish**: the [Cook](../jobs/cook.md) of the [Refectory](refectory.md) smokes cod and salmon for the
    village's meals.
