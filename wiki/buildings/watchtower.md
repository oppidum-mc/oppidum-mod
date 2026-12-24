---
type: building
id: watchtower
name: Watchtower
aliases: [tower, guard tower, guards, defense, chunks, border, alarm, horn, brazier]
category: Military
status: available
max_level: 5
jobs: [swordsman, archer, mage]
unlock: A finished Builder's Hut in the village.
summary: A stone tower that enlarges the village zone and houses its guards, who keep watch day and night, sound the horn and fight monsters.
source_commit: d195022
---

## Overview

The Watchtower has two roles. It **enlarges the village zone**, by adding the chunks around its own, and it **houses
the guards** who defend that zone: a [Swordsman](../jobs/swordsman.md), then an [Archer](../jobs/archer.md) and a
[Mage](../jobs/mage.md).

Its block is a brazier, which gives as much light as a campfire. A Watchtower is one of the conditions of the Town rank:
see [Village and ranks](../guides/village-and-ranks.md).

## How to get it

1. Craft the **Watchtower** block, with planks of any wood:

    ![Watchtower recipe](../assets/recipes/watchtower_block.png)

    ```text
      -    |    Bone    |   -
    Planks | Iron ingot | Planks
    Planks |   Planks   | Planks
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Watchtower.
3. Place its outline and confirm. Unlike every other building, a Watchtower may stand **up to 1 chunk beyond the
    village border**, never on a chunk of another village. The [Builder](../jobs/builder.md) constructs it.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Watchtower's
window (right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are
upgrading to.

There is no limit to the number of Watchtowers, unless the world options set one: see
[Installation](../guides/installation.md).

## Workers

Each post has its class, shown on the **Guards** page of the window:

- 1 [Swordsman](../jobs/swordsman.md) at every level;
- 1 [Archer](../jobs/archer.md) from level 3;
- 1 [Mage](../jobs/mage.md) at level 5. For this post, the list of inhabitants shows their Mana instead of their speed,
    and puts the highest first.

## Levels

| Level | Zone added | Swordsman | Archer | Mage | Chests | Barrels | Bed |
|---|---|---|---|---|---|---|---|
| 1 | 3 × 3 chunks | 1 | - | - | 1 | 0 | - |
| 2 | 3 × 3 chunks | 1 | - | - | 2 | 1 | - |
| 3 | 5 × 5 chunks | 1 | 1 | - | 3 | 3 | 1 |
| 4 | 5 × 5 chunks | 1 | 1 | - | 3 | 4 | 1 |
| 5 | 7 × 7 chunks | 1 | 1 | 1 | 3 | 4 | 1 |

The zone is centered on the tower's own chunk, and grows when each upgrade is finished. Levels 2 and 4 add neither zone
nor post, on purpose: think before you upgrade. They still allow better weapons and armor (iron at level 2, diamond at
level 4): see [Jobs and mastery](../guides/jobs-and-mastery.md).

Levels 1 to 3 are built of cobblestone; levels 4 and 5 of stone bricks, so the upgrade to level 4 replaces all the
masonry.

## Production

### The village zone

- **Finished**: the tower adds to the zone the chunks around its own, never a chunk of another village. Borders and
    loaded chunks are updated at once, and the members are told ("The watchtower enlarges the village zone").
- **Needing repair**: the tower keeps its chunks.
- **Demolished**: the chunks it covered, and that no other tower nor the Town Hall covers, are lost, and the buildings
    on them end up outside the border. The first click on **Demolish** lists the chunks and buildings concerned. A
    neighboring village whose own tower covers those chunks takes them at once.
- **Moved**: the old square stays in the zone during the whole move, and the zone switches at the end. The first
    **Confirm** warns if chunks would be lost.

### The guards

- **On duty day and night**: guards never sleep. They leave their post only to eat or to fetch a weapon, and take their
    breaks like any worker.
- **Watch**: they climb the ladder to a lookout at the top. The first guard takes the place that sees the most ground,
    the next ones the places that see the most new ground. They watch for hostile monsters in the village zone: an
    enderman or a zombified piglin only when angry.
- **Seeing a monster**: a guard spots it when they can see at least two of its legs, middle and head. Never
    underground in a cave, nor in the [Mine](mine.md): that is the Miner's business, and the detached guard's.
- **Alarm**: a guard who spots a monster in the zone sounds the horn, heard 256 blocks away, and the village is told
    ("Alarm! ... sounds the horn"). Inhabitants outside stop what they are doing and go back near their bed, or else to
    the nearest building, or else to the [Town Hall](town-hall.md). Those under a roof carry on. The alarm ends
    30 seconds after the last monster was seen.
- **Fighting**: the [Swordsman](../jobs/swordsman.md) goes down to fight on the surface of the zone, the
    [Archer](../jobs/archer.md) shoots and the [Mage](../jobs/mage.md) casts spells from the top. Their pages say how.

### Equipment

The guards' weapons, shields, arrows and armor stay at the tower: they never go to the
[Warehouse](warehouse.md), except a piece too good for the tower's level, which a guard takes off and a
[Courier](../jobs/courier.md) carries away. A guard who leaves their post stores all of it in the tower's chests.

Put weapons and armor in the tower's chests, or in the Warehouse: the Couriers bring the guards what they ask for. If no
Warehouse has a sword or a Mage Staff, the [Forge](forge.md) makes one. No building makes bows.

### Remedies

Three remedies made at the [Infirmary](infirmary.md) give health back to the guards, little by little over 10 seconds:
the **Bandage** 20% of their health, the **Honey Salve** 35%, the **Master's Balm** 50%.

- **Carried**: 2 by a [Swordsman](../jobs/swordsman.md), 1 by an [Archer](../jobs/archer.md) or a
    [Mage](../jobs/mage.md). They take them from the tower's chests, the strongest first, and the Swordsman is served
    first.
- **Taken**: below half their health, a guard uses the strongest one they carry, without leaving the fight, then waits at
    least 30 seconds before the next.
- **Delivered**: the tower asks the [Couriers](../jobs/courier.md) for what its guards lack, only if a
    [Warehouse](warehouse.md) or an Infirmary has some. The Swordsmen of all the towers come first.

### Spare equipment

To keep spare arrows or armor at the tower, add them on its **Storage** page: see
[Deliveries and stock](../guides/deliveries-and-stock.md).

## Good to know

- **Blind spot**: from the top, guards see the ground only from about 5 blocks from the wall at level 1, and about 10
    at level 5. The Archer cannot shoot there: the Swordsman goes down, and the Mage casts the Seal of the Tower.
- **Too many monsters**: a Swordsman never charges a group too large for them. Without an Archer or a Mage, the monsters
    at the foot of the tower stay there until daylight burns the zombies.
- **Works**: during an upgrade, a demolition or a move, the guards come down and stop keeping watch until the end. The
    village is less protected meanwhile.
- **Stuck at the top**: a guard who cannot come down tries again every 10 seconds, and calls for help in the chat after a
    minute.
- **Sick guards**: from level 3, a sick guard lies down in the tower's bed first, before the
    [Infirmary](infirmary.md) or their home.
- **Death**: a guard's equipment drops, their post is freed and the village is told.
- **Detached guard**: a [Swordsman](../jobs/swordsman.md) can be detached to a [Mine](mine.md), from the Mine's
    **Worker** page.
