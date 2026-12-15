---
type: building
id: smeltery
name: Smeltery
aliases: [foundry, smelter, smelting, ingots, blast furnace, metal]
category: Industry
status: available
max_level: 5
jobs: [smelter]
unlock: A finished Builder's Hut in the village.
summary: The village's metal workshop. Its Smelter smelts ore into ingots in blast furnaces, and makes metal blocks, nuggets, cut copper and netherite.
source_commit: e21def0
---

## Overview

The Smeltery turns ore into metal. Its worker, the [Smelter](../jobs/smelter.md), smelts ingots from ore in the blast
furnaces of the plan, then makes blocks, nuggets, raw ore blocks, mineral blocks, cut copper and netherite.

Its ingots feed the [Forge](forge.md). It only makes what the village is missing. How workshops work:
[Workshops](../guides/workshops.md).

## How to get it

1. Craft the **Smeltery** block:

    ![Smeltery recipe](../assets/recipes/foundry_block.png)

    ```text
         -      |   Iron ingot  |      -
    Cobblestone | Blast furnace | Cobblestone
    Cobblestone |  Cobblestone  | Cobblestone
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Smeltery.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Smeltery's
window (right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are
upgrading to.

## Workers

One [Smelter](../jobs/smelter.md), at every level.

## Levels

Each level keeps the recipes of the levels before it.

| Level | Blast furnaces | Stonecutters | Chests | Barrels | Known | To work out |
|---|---|---|---|---|---|---|
| 1 | 2 | 0 | 1 | 0 | Iron and copper ingots | Iron and copper blocks, iron nuggets, raw iron and raw copper blocks |
| 2 | 4 | 0 | 2 | 1 | - | Gold ingots, then gold blocks, nuggets and raw gold blocks |
| 3 | 4 | 1 | 4 | 2 | - | Cut copper, its slab and stairs, chiseled copper, copper grates |
| 4 | 6 | 1 | 4 | 2 | - | Mineral blocks: coal, redstone, lapis lazuli, diamond, emerald |
| 5 | 6 | 1 | 5 | 3 | - | Netherite scrap, then netherite ingots and blocks |

- **To work out**: what the Smeltery learns by working, one family at a time, in this order. Each one takes 64 pieces.

The furnace, smithing table and cauldrons of its plans are decoration.

## Production

### What it makes

- **Ingots**, at the blast furnaces, from ore only: raw ore first (what the [Mine](mine.md) and the [Quarry](quarry.md) bring back), then ore
    blocks, then deepslate ores. Never from nuggets, blocks, or melted tools.
- **Blocks and nuggets**, at its block: 9 ingots for a block, 9 nuggets from an ingot. Also raw ore blocks, mineral
    blocks, netherite ingots (4 netherite scrap and 4 gold ingots) and netherite blocks. It never undoes a block.
- **Cut copper** and its pieces, at the stonecutter, from copper blocks. Never weathered or waxed copper.
- Not compasses, clocks, blue dye, nor recipes that mix metal with something else.

### What it makes first

1. What construction sites and other jobs are missing, and the minimum stock of other buildings.
2. Its own stock, set on its **Stock** page. Iron and copper ingots are listed from the start.
3. The ingots and nuggets the [Forge](forge.md) needs: a [Courier](../jobs/courier.md) carries them straight there.

### Materials

- Raw iron, copper and gold, from the [Mine](mine.md), which brings back the most, the [Quarry](quarry.md), or you.
- Ancient debris, for netherite: bring it yourself from the Nether.
- Fuel for the blast furnaces, chosen on the **Fuel** page.

## Good to know

- **Ore blocks**: mined with Silk Touch, they are smelted too.
- **No worker, no production**: an empty or paused Smeltery makes nothing.
- **Closed during an upgrade**: its post and its storage are unavailable until the works are done.
