---
type: job
id: mage
name: Mage
aliases: [wizard, spells, magic, mana, staff, mage staff]
category: Military
status: available
building: watchtower
summary: The Watchtower's guard who casts spells with a Mage Staff, at level 5. Heals and protects the village's fighters, and strikes monsters from the top.
source_commit: d195022
---

## Overview

The Mage is the third guard of the [Watchtower](../buildings/watchtower.md): 1 post at level 5. They keep watch from the
top of the tower, day and night, sound the horn when a monster enters the village zone, and cast spells without leaving
the top: they heal, protect, and strike.

With "Job assignment" set to "Automatic", the default, the nearest adults without a job take the posts as soon as the
building is finished. With "Chosen by the player", you pick who takes them on the Watchtower's **Guards** page, where
the list shows each inhabitant's Mana, the highest first.

## What they do

1. **Arming**: they take their Mage Staff, from their hands or the tower's chests. Once they have it, they take off any
    armor and store it at the tower.
2. **Watch**: they climb to a lookout at the top. When they spot a monster in the zone, they sound the horn: see the
    [Watchtower](../buildings/watchtower.md).
3. **Spells**: they raise their staff for a second and cast. In this order: first stop a creeper close to a friend,
    then heal, then protect, then defend the foot of the tower, otherwise attack.

Their attacks only hit monsters, never outside the zone nor in caves. No spell uses Minecraft's lightning, real fire or
explosions: no block ever changes and nothing burns. Each spell wears the staff by one point.

### Spells

The game does not name the spells: the names below are the wiki's.

| Spell | Known from | Mana | Every | What it does |
|---|---|---|---|---|
| Ray of Grace | the start | 2 | 3 s | Heals 4 health to a friend under half health, the worst off first |
| Chain of Arcs | the start | 4 | 8 s | A blue arc jumps from monster to monster, 5 at most: 5, 4, 3, 2 then 1 damage |
| Seal of the Tower | the start | 4 | 12 s | A shockwave hits every monster at the foot of the tower for 5 damage and throws them back |
| Aegis | mastery level 1 | 3 | 10 s | A crystal bubble around an inhabitant fighting with a sword absorbs 4 damage, for 30 s at most |
| Frost Breath | mastery level 1 | 3 | 12 s | Monsters within 5 blocks of a sword fighter take 2 damage and are 60% slower for 6 s |
| Thorns | mastery level 2 | 4 | 15 s | Roots hold a creeper and the monsters near it in place for 4 s, 1 damage a second |
| Blades of Light | mastery level 2 | 5 | 12 s | One sword of light per monster in sight, 5 at most, 4 damage each |
| Rune Circle | mastery level 3 | 5 | 20 s | A circle on the ground heals 1 health, 6 times, to every friend standing in it |
| Starfall | mastery level 3 | 8 | 20 s | A flaming rock falls on a group of 3 or more: 8 damage at the center, 4 at the edge |

The amounts are for an average Intelligence: from ×0.8 to ×1.2 depending on the Mage's Intelligence.

- **Friends**: the inhabitants and the players who are members of the village, and the Mage themselves. The Ray of
    Grace reaches them up to 32 blocks away, if the Mage can see them, even with no monster around.
- **Rune Circle** instead of the Ray of Grace, when the wounded friend has another friend under half health within
    4 blocks. The circle does not move: a friend who leaves it is no longer healed.
- **Thorns**: against a creeper within 12 blocks of a friend. **A creeper held by the roots does not explode**, unless
    lit with flint and steel. When the creeper is 6 blocks or less from a friend, Thorns comes before any other spell.
- **Seal of the Tower**: as soon as a monster is 5 blocks or less from the walls, even out of sight. The Mage chants for
    3 seconds without moving; interrupted, the spell fades and costs nothing.
- **Chain of Arcs**: armor does not protect from it. A witch resists it, as she resists all magic in Minecraft.
- **Starfall**: never with a friend within 5 blocks of the target, nor under a roof or leaves.
- **Attack**: Starfall as soon as a group allows it; otherwise the Chain of Arcs and the Blades of Light in turn.

### Mana

Their Mana pool is their Mana statistic **+ 5**. It refills by one point every 2 seconds, and is full when the world
loads. They always keep 2 Mana for a Ray of Grace. Out of Mana, they wait.

### Mastery

Each monster killed, and each friend healed or protected (not themselves), earns one point of mastery. The Mage has
their own mastery, "Mage", which also teaches new spells: level 1 at 50 points, level 2 at 150, level 3 at 300.
[Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed for each level and what they bring.

## Tools and supplies

- **Mage Staff**: needed, in their weapon slot, which only takes a staff for this post. Only the Mage can use it. If no
    Warehouse has one, the [Forge](../buildings/forge.md) makes one. You can also craft it:

    ![Mage Staff recipe](../assets/recipes/mage_staff.png)

    ```text
      -   |     -      | Lapis lazuli
      -   | Gold ingot |      -
    Stick |     -      |      -
    ```

- **Remedy**: 1 at most, from the tower's chests, once the [Swordsman](swordsman.md) has theirs: Bandage, Honey Salve or
    Master's Balm, made at the [Infirmary](../buildings/infirmary.md). They do without if there is none.

## Equipment

The Mage has no outfit and wears no armor.

## Good to know

- **Without a staff**: as long as there is no Mage Staff on them or in the tower's chests, the Mage takes a sword and
    fights like a [Swordsman](swordsman.md), and keeps their armor. They ask the [Couriers](courier.md) for a staff.
- **Wounded**: they stay at their post and heal there. Below half their health, they take the remedy they carry: see the
    [Watchtower](../buildings/watchtower.md).
- **Statistics**: the job trains Mana, and half as much Intelligence, five times more than a worker's tasks do.
