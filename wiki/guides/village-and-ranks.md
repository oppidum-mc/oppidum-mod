---
type: guide
id: village-and-ranks
name: Village and ranks
aliases: [founding, found a village, ruler, rank, ranks, charter, census, bonuses, hamlet, market town, town, city, zone, dissolve]
category: General
status: available
summary: How to found a village, how far its zone reaches, how its population grows, and the five ranks with their conditions and bonuses.
source_commit: e21def0
---

## Overview

A village starts when you place a [Town Hall](../buildings/town-hall.md) block. You become its **ruler**, its zone is
marked out around the Town Hall, and its first settler arrives. As it grows, the village climbs five **ranks**, from
Hamlet to City, and each rank gives its members bonuses.

## Founding a village

Placing the Town Hall block founds the village ("You founded ...! You are now its ruler."). You receive the
**Building Stick**, to order buildings, and a **Wax Tablet** already linked to the village. The village takes the name
you gave the Town Hall block at an anvil, or else "Steve's Village" for a player named Steve.

The founding is refused:

- outside the Overworld (Nether, End);
- if you already rule a village;
- more than 12 blocks below the surface;
- within 128 blocks of another village's Town Hall;
- if the starting zone would overlap another village's zone.

The Town Hall cannot be broken, by anyone, in creative mode or not, and resists explosions and pistons. Hitting it
tells you how to dissolve the village.

### Ruler and members

The ruler leads the village, and a player rules only one village. For now, the ruler is the village's only member:
other players have no control over it. Every message about the village goes to its members.

## The village zone

- **Starting zone**: a square of 4 × 4 chunks (64 × 64 blocks) around the Town Hall. Its size is a world option: see
    [Installation](installation.md).
- **Watchtowers** add the chunks around their own: see the [Watchtower](../buildings/watchtower.md). Two villages'
    zones never overlap. Chunks gained or lost are announced to the members.
- Buildings are placed inside the zone. A building whose block ends up outside it (its tower demolished) is **closed**:
    no post, no bed, no request, and the [Builder](../jobs/builder.md) no longer works there. It comes back when a new
    tower covers its chunk.

### Active only with a member nearby

While a member is in the zone, or within 32 blocks of it, **the whole zone stays loaded and alive**, even beyond your
simulation distance. A visitor who is not a member does not load it.

**30 seconds after the last member leaves, the village falls asleep**: its inhabitants are taken out of the world and
kept, frozen, as they were. When a member comes back, each one reappears where they were. A sleeping village does not
progress and does not catch up.

## Population

- **Arrivals**: after the founder, at most **one settler per game day**, if a finished [House](../buildings/house.md)
    has a free bed and there is food: a [Refectory](../buildings/refectory.md) in service, an open
    [Tavern](../buildings/tavern.md) with food, or healthy food in the Town Hall's reserve.
- Settlers only arrive **while the village has fewer than 4 adults**, or no possible couple. Each settler is of the
    sex the adults have fewer of, so that the second forms a couple with the founder. After that, the village grows by
    births: see [Inhabitants](inhabitants.md).
- **Empty village**: if its last inhabitant dies or leaves, a settler arrives at once, without bed or food.
- **Maximum population**: the number of beds in finished Houses. A world option can also set a limit: see
    [Installation](installation.md).
- New arrivals appear away from players, at least 24 blocks away when possible, then walk to the Town Hall.

## Ranks

Every second, a village that meets all the conditions of the next rank rises to it at once ("... rises to the rank of
...!"). Each rank also needs the Town Hall at the same level: level 2 for Village, up to level 5 for City.

| Rank | Inhabitants | Buildings built | Town Hall | Own condition |
|---|---|---|---|---|
| Hamlet | - | - | - | At the founding |
| Village | 5 | 6 | Level 2 | A [Farm](../buildings/farm.md) and an [Infirmary](../buildings/infirmary.md) |
| Market Town | 20 | 12, 3 of them at level 3 or higher | Level 3 | A [Market](../buildings/market.md) |
| Town | 40 | 25, 6 of them at level 3 or higher | Level 4 | 4 [Wall and Gate](../buildings/wall-and-gate.md), one gate per side, and 3 [Watchtowers](../buildings/watchtower.md) |
| City | 80 | 40, 10 of them at level 4 or higher | Level 5 | A [School](../buildings/school.md), a [Library](../buildings/library.md) and the [Barracks](../buildings/barracks.md) |

- **Own conditions add up**: each rank also needs those of the ranks before it.
- **Inhabitants**: all of them, children included.
- **Buildings built**: finished, needing repair, being repaired, upgraded or moved, inside the border. Not counted:
    construction sites, demolitions, the Town Hall, the Farm's fields, the Wall and Gate sections and the roads. The level
    counted is the one reached: during an upgrade, the level before.
- **One gate per side**: see the [Wall and Gate](../buildings/wall-and-gate.md).
- **City**: the Barracks are not available yet, so no village can reach the City rank for now.
- **Sickness**: once the village first reaches the Village rank, its inhabitants can fall sick, for good. See
    [Inhabitants](inhabitants.md).

### Losing a rank

As soon as a condition of the current rank is missing, every member reads what is missing, and that the rank will be
lost **in one day** (20 minutes) if nothing changes. The day only runs while the village is awake. If everything is
back in time, the village keeps its rank. Otherwise, it falls back to the highest rank whose conditions it meets, and
loses the bonuses of the ranks above. The Hamlet is never lost.

### Bonuses

Bonuses are for the village's members only, never for other players nor the inhabitants. A rank keeps the bonuses of
the ranks before it; Speed II replaces Speed I.

| Rank | Bonus |
|---|---|
| Hamlet | **Village borders**: you see the chunks of the zone while holding the Building Stick, placing a building, drawing a work zone or previewing an upgrade |
| Village | **Map**: a "Map" tab in the Town Hall's window, with the chunks seen from above, the borders, the inhabitants live and the building zones |
| Market Town | **Speed I** inside the village borders. A "Diplomacy" tab is planned, not available yet |
| Town | **Saturation**: inside the borders, when your hunger drops below 6 drumsticks, it fills back up to 6 |
| City | **Speed II** and **Strength I** inside the borders |

The effects work only inside your village's borders, like a beacon's, and fade within 2 seconds when you leave. They
never remove a potion's effect.

## The Charter and the Census

The Town Hall's window has two pages about the village as a whole:

- **Charter**: the rank and its bonuses, the conditions of the next rank with your progress on each ("Inhabitants:
    4 / 5"), in green when met, in red when not, and the next rank's bonuses. A rank at risk shows, in red, what is
    missing and how many minutes are left.
- **Census**, from Town Hall level 2: population (adults, men, women, children, couples), the number of adults in each
    job, and the births, arrivals, deaths and departures of the last 7 days and since the founding.

## Dissolving a village

Dissolving removes the Town Hall, with no way back. The buildings stay in the world but no longer belong to the
village, and the contents of the reserve spill on the ground. The inhabitants are left without a village: after a game
day, they leave, unless a village is founded within 64 blocks, which they then join.

- **The ruler**: "Dissolve the village", at the top right of the **Settings** page of the Town Hall's window, then
    "Dissolve for good". You must be within 8 blocks of the Town Hall, and you get its block back.
- **An operator**: the `/oppidum village dissolve` command: see [Commands](commands.md).

## Minecraft's own villages

By default, Minecraft's villages no longer generate in new chunks, no villager appears anymore, and neither does the
wandering trader. A zombie villager can no longer be cured. Three world options bring them back: see
[Installation](installation.md).
