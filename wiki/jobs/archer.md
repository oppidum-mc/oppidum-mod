---
type: job
id: archer
name: Archer
aliases: [bowman, bow, arrows, ranged, shooter]
category: Military
status: available
building: watchtower
summary: The Watchtower's guard who shoots with a bow, from level 3. Stays at the top and shoots monsters up to 32 blocks away.
source_commit: d195022
---

## Overview

The Archer is the second guard of the [Watchtower](../buildings/watchtower.md): 1 post from level 3. They keep watch
from the top of the tower, day and night, sound the horn when a monster enters the village zone, and shoot it without
leaving the top.

With "Job assignment" set to "Automatic", the default, the nearest adults without a job take the posts as soon as the
building is finished. With "Chosen by the player", you pick who takes them on the Watchtower's **Guards** page.

## What they do

1. **Arming**: they take their bow, from their hands or the tower's chests, and their armor.
2. **Watch**: they climb to a lookout at the top. When they spot a monster in the zone, they sound the horn: see the
    [Watchtower](../buildings/watchtower.md).
3. **Shooting**: they shoot monsters up to 32 blocks away, creepers included, the same ones a
    [Swordsman](swordsman.md) would fight. Never beyond the zone, in caves or in the [Mine](../buildings/mine.md).

### How they shoot

- Each arrow leaves at full power, enchanted by the bow. Their aim depends on their Dexterity.
- **Rate of fire**: from one shot every 2.1 seconds to one every 1.15 seconds, depending on their Action speed.
- One arrow per shot, unless the bow has Infinity. The bow wears out.
- They aim at whatever part of a spotted monster sticks out: a single visible part of its body is enough.
- **Never through a friend**: they never shoot if an inhabitant or a player is in the way.
- **No clear shot**: they move to the nearest window from which they would have one. With no monster for 5 seconds,
    they go back to their post.
- **Wounded**: they stay at their post and heal there. Below half their health, they take the remedy they carry: see the
    [Watchtower](../buildings/watchtower.md).

### Without a bow

No building makes bows. As long as there is no bow on them or in the tower's chests, the Archer takes a sword and fights
like a [Swordsman](swordsman.md). They ask the [Couriers](courier.md) for a bow; when it arrives, they store the sword
at the tower and take the bow.

### Mastery

Each monster killed earns one point of mastery. The Archer and the [Swordsman](swordsman.md) share the same mastery,
"Guard". [Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed for each level and what they bring.

## Tools and supplies

- **Bow**: needed, in their weapon slot, which only takes a bow for this post. Put one in the tower's chests or in a
    [Warehouse](../buildings/warehouse.md).
- **Arrows**: they keep 64, refill from the tower's chests, and the [Couriers](courier.md) bring more.
- **Remedy**: 1 at most, from the tower's chests, once the [Swordsman](swordsman.md) has theirs: Bandage, Honey Salve or
    Master's Balm, made at the [Infirmary](../buildings/infirmary.md). They do without if there is none.

## Equipment

The Archer has no outfit: they wear light armor.

- **Armor**: leather or chainmail only, at every level of the tower. They take the least or the most precious first,
    according to the village's setting, and never replace a piece they wear.
- **Heavier armor**: if they wear heavier armor (you put it on them, or they used to be a Swordsman), they take it off,
    go down and store it at the tower, except a piece that a curse keeps on.
- **Requests**: for an empty slot, they ask the [Couriers](courier.md) for a leather or chainmail piece, after every
    other request, and only if a Warehouse has one, or if a [Forge](../buildings/forge.md) of the village can make one.

## Good to know

- **Blind spot**: from the top, they cannot see the ground right at the foot of the tower: the
    [Swordsman](swordsman.md) handles it.
- **Statistics**: the job trains Dexterity, and half as much Action speed, five times more than a worker's tasks do.
