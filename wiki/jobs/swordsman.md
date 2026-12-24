---
type: job
id: swordsman
name: Swordsman
aliases: [guard, soldier, warrior, melee, sword, shield, fighter]
category: Military
status: available
building: watchtower
summary: The Watchtower's guard who fights with a sword and a shield. Keeps watch from the top, goes down to fight monsters, then climbs back.
source_commit: d195022
---

## Overview

The Swordsman is the first guard of the [Watchtower](../buildings/watchtower.md): 1 post at every level. They keep
watch from the top of the tower, day and night, sound the horn when a monster enters the village zone, and go down to
fight it.

With "Job assignment" set to "Automatic", the default, the nearest adults without a job take the posts as soon as the
building is finished. With "Chosen by the player", you pick who takes them on the Watchtower's **Guards** page.

## What they do

1. **Arming**: they take their sword, from their hands or the tower's chests, then fill their empty armor slots and take
    a shield. Without a sword, they wait at the tower.
2. **Watch**: they climb to a lookout at the top and follow the nearest monster with their eyes. When they spot one in
    the zone, they sound the horn: see the [Watchtower](../buildings/watchtower.md).
3. **Fighting**: they go down and fight a monster on the surface of the zone, or in a building of the village, then
    climb back to their post. Never beyond the zone, in caves or in the [Mine](../buildings/mine.md), unless detached
    there. They fight at night too.

### How they fight

- Like a player: the sword's damage depends on their Strength and its enchantments, at the sword's pace, with knockback
    and wear.
- Their shield is raised within 8 blocks of their target, lowered only to strike. Against a creeper, they strike and
    step back.
- **Nearest first**: twice a second, they turn on a monster closer than their target.
- **Never against too many**: they do not attack a group of more than 3 monsters, plus one per 5 points of armor they
    wear (4 in leather, 6 in iron, 7 in diamond), plus as many for each other Swordsman or player already fighting
    there. Once fighting, they accept one more. Beyond that, they go back up their tower.
- **Remedies**: they carry up to 2, and take one below half their health, without leaving the fight: see the
    [Watchtower](../buildings/watchtower.md).
- **Wounded**: under 40% of their health, they break off and do not go down again until they are back to 80%.
- **Going back**: wounded or outnumbered, they keep their sword in hand, run, and strike the monster that reaches them.

### Detached to the Mine

You can detach a Swordsman to a [Mine](../buildings/mine.md), from the Mine's **Worker** page. They stand at the foot of
the shaft, day and night, and fight the monsters that come into the Mine, without sounding the alarm. They keep their
post and their equipment at the tower, and go back there for remedies only once they have none left. "Recall" sends them
back.

### Mastery

Each monster killed earns one point of mastery. The Swordsman and the [Archer](archer.md) share the same mastery,
"Guard". [Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed for each level and what they bring.

## Tools and supplies

- **Sword**: needed, in their weapon slot, which only takes a sword for this post. The
    [Couriers](courier.md) bring one, and if no Warehouse has a sword, the [Forge](../buildings/forge.md) makes one.
- **Remedies**: 2 at most, from the tower's chests: Bandage, Honey Salve or Master's Balm, made at the
    [Infirmary](../buildings/infirmary.md). They do without if there are none.

## Equipment

The Swordsman has no outfit: they wear armor.

- **Armor**: before fighting or taking their post, they fill their empty armor slots, from what they carry, then from the
    tower's chests. They take the sturdiest piece, whatever the village's setting.
- **Better armor**: they replace a piece they wear by one from the tower's chests that protects more, quality included,
    and store the old one there. Never at the cost of an enchantment, and never a cursed piece.
- **Shield**: they take one if their left hand is empty.
- **Requests**: for an empty slot, they ask the [Couriers](courier.md) for a helmet, chestplate, leggings, boots or
    shield, after every other request, and only if a Warehouse has one, or if a [Forge](../buildings/forge.md) of the
    village can make one allowed by the tower's level.

The tower's level limits the material and enchantments of their sword and armor: see
[Jobs and mastery](../guides/jobs-and-mastery.md).

## Good to know

- **Steady at the top**: at the top of their tower, a blow or an explosion does not push them back, and nobody pushes
    them. In a fight, knockback works as for a player.
- **Meals**: no guard goes to eat while a monster threatens them, within 12 blocks.
- **Sick**: armed, they fight first while a monster threatens them, then stop keeping watch and lie down, first in the
    tower's bed.
- **Statistics**: the job trains Strength, and half as much Vitality, five times more than a worker's tasks do.
