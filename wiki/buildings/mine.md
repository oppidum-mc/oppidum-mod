---
type: building
id: mine
name: Mine
aliases: [mineshaft, shaft, mining, ores, galleries, floors, minecart]
category: Industry
status: available
max_level: 5
jobs: [miner, hauler]
unlock: A finished Builder's Hut in the village.
summary: A shaft goes down from its pit, floor by floor, with galleries on each floor. Its Miners dig and bring up ores and stone.
source_commit: e21def0
---

## Overview

The Mine digs for ores and stone under the village. A **shaft** goes down from the pit of its plan, floor by floor, and
each floor has its **galleries**. Its [Miners](../jobs/miner.md) dig, and from level 3 its
[Hauler](../jobs/hauler.md) brings the minecarts up.

Each level opens deeper floors. At level 5, the shaft goes down to the bedrock.

## How to get it

1. Craft the **Mine** block, with planks of any wood:

    ![Mine recipe](../assets/recipes/mine_block.png)

    ```text
      -    | Stone pickaxe |   -
    Planks |    Lantern    | Planks
    Planks |     Planks    | Planks
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Mine.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the surface building and its pit: a 5 ×
    5 pit, 3 blocks deep, fenced, with a gate and ladders.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Mine's window
(right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are upgrading
to.

## Workers

- 1 [Miner](../jobs/miner.md), 2 from level 4.
- 1 [Hauler](../jobs/hauler.md) from level 3.

The **Worker** page shows one line per post, with its job.

### Detached guard

From level 1, one [Swordsman](../jobs/swordsman.md) of a [Watchtower](watchtower.md) can guard the Mine. On the
**Worker** page, select the "Detached guard" line, then click a Swordsman. They keep their post and equipment at the
tower, but stand at the foot of the shaft, day and night, and fight the monsters that come into the Mine. "Recall" sends
them back to their tower.

## Levels

| Level | Miners | Hauler | Floors open | Chests | Barrels |
|---|---|---|---|---|---|
| 1 | 1 | - | First fifth | 1 | 1 |
| 2 | 1 | - | Two fifths | 1 | 2 |
| 3 | 1 | 1 | Three fifths | 1 | 2 |
| 4 | 2 | 1 | Four fifths | 2 | 3 |
| 5 | 2 | 1 | All, down to the bedrock | 3 | 7 |

- **Floors open**: the first floor is 8 blocks below the Mine's block, then there is one floor every 6 blocks, down to
    6 blocks above the bottom of the world. Each level opens a fifth of them. With its block at y 67, a Mine has 20
    floors: 4 per level.

## Production

### The shaft

The shaft has the 5 × 5 section of the pit, with a ladder down one side. The Miner digs it layer by layer, placing the
ladder as they go: they never dig more than one layer below the last ladder. Each floor gets a landing of oak slabs,
with a fence post and a lantern in the middle.

The shaft always comes first: until it reaches the deepest floor the level allows, the Miners dig no gallery. After an
upgrade, they leave the galleries and the shaft goes down again.

### Galleries

- Up to 3 main galleries per floor, one on each side of the shaft without the ladder: 3 × 3, straight, with an oak frame
    every 8 slices (every 4 in loose ground) and a lantern.
- Every 4 slices, two **branches** face to face, 1 × 2 and up to 12 blocks long, with a torch at the end.
- A gallery has no fixed length. It stops at the village's border, before breaking out into the open air, 2 blocks
    before sculk, or in front of a rock the Miner's tools cannot break.
- Every ore the Miner sees and reaches from a gallery is taken. They never dig through rock to get further.
- Caves cut by a gallery or the shaft are walled up with stone that does not fall, so that nothing comes in.

### The working floor

"Working floor", on the **Settings** page: "Deepest" by default, the deepest floor that is not worked out, so galleries
are dug from the bottom up. Each click picks another open floor. Once a chosen floor is worked out, the setting goes back
to "Deepest".

### What it makes

All the stone comes up: cobblestone, cobbled deepslate, dirt, gravel, andesite, diorite, granite, tuff… and every ore,
coal, flint, raw iron, copper and gold, redstone, lapis lazuli, diamonds and emeralds. They are listed on the **Stock**
page from the start, and go to the [Warehouse](warehouse.md) with the [Couriers](../jobs/courier.md).

### The Floors page

One line per floor: its height, its state (**worked out**, **open**, **being dug**, **to open**) and the ores extracted.
Click a floor to see its galleries, its ores and, for the working floor, what the Hauler is doing.

### Supplies

The Mine asks the [Couriers](../jobs/courier.md) for a pickaxe and a shovel per Miner who has none, ladders for the
shaft, slabs, fences and lanterns for the landings, oak logs, fences and lanterns for the frames, torches for the
branches, cobblestone to wall up caves and plug water or lava, and from level 3, rails and minecarts with chests.

## Good to know

- **Sculk stops the shaft**: the shaft never goes within 2 blocks of sculk. If sculk lies under the pit, the Miner does
    not dig at all; remove it, or move the Mine.
- **Monsters**: when a worker of the Mine sees a monster in it, everyone drops everything, climbs up the shaft and waits
    near the Mine's block, until no monster is left inside. Guards of the Watchtowers do not fight in the Mine: a detached
    guard does.
- **Full chests**: for 2 minutes, the Miner uses the stone they carry to fill an open branch, then tries again.
- **A block the tools cannot break**, such as bedrock or obsidian with a stone pickaxe, is left. Give the Mine a better
    pickaxe, or upgrade it if its level does not allow one.
- **The dark is allowed** in the shaft and on the open floors.
