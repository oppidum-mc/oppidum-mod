---
type: guide
id: inhabitants
name: Inhabitants
aliases: [inhabitant, villagers, statistics, stats, hunger, food, sleep, couples, births, sickness, fever, flux, infected wound, sweating sickness, inventory, outfit, experience, xp, bottle o' enchanting]
category: General
status: available
summary: Who the inhabitants are, their eight statistics, and how they eat, sleep, form couples, raise children, fall sick and carry things.
source_commit: 8062d74
---

## Overview

Inhabitants look like players, each with a name, a sex and an appearance of their own. They never vanish at random,
even far from players. Look at one to read their name and job; right-click them, as a member of the village, to open
their window: **Situation**, **Statistics** and **Inventory**.

When an inhabitant dies, they drop everything they carry, intact, like a player, and the members are told. Their post
and their bed are freed.

## Icons above their heads

An icon above an inhabitant's head shows what they are doing. You see it within 24 blocks, without looking straight at
them, but not through walls. Every player sees them, whether they are members of the village or not.

| Icon | Meaning |
|---|---|
| Zzz | Asleep |
| The icon of their job | At work |
| Food | Eating |
| Clock | On a break |
| Goat horn | Taking shelter after an alarm |
| Book | At school |
| Red bed | Sick in bed |
| Red **!** | Fleeing |
| Red **?** | Stuck |
| An item crossed out in red | Missing that item to work |
| An item followed by a red **!** | Something keeps them from working, or eating |

No icon: they are wandering about, with nothing to report. The items followed by a red **!** are:

- **Apple**: hungry, with nothing to eat in the village. It comes before any other icon, even asleep;
- **Chest**: the chests of their building are full, or the [Warehouse](../buildings/warehouse.md) for a
    [Courier](../jobs/courier.md);
- **Map**: no work zone; draw one;
- **Water bucket**: no water to fish in;
- **Spawn eggs**: no pen with a species at the [Ranch](../buildings/ranch.md), or no pair of animals in one of them;
- **Stone**: nothing left to extract.

"Inhabitant Icons", in *Options > Oppidum*, shows all of them (default), only the problems, or none.

## Statistics

Each inhabitant has eight statistics, from 1 to 100. Each one has an **innate value**, drawn when they arrive or are
born, plus what **work** adds to it. The **Statistics** page shows them as bars: "23 (15 + 8)" means 15 innate and 8
gained.

| Statistic | What it does |
|---|---|
| Strength | How much they carry: from 2 to 9 slots in their hotbar, from 1 to 36 in their bag. Sword damage, for a guard |
| Dexterity | In workshops, a chance of one extra piece, from 0% to 20%, and the quality of the Forge's and the Sawmill's pieces. The Archer's aim |
| Endurance | How long they work before a 30-second break: from 2 minutes to 10 minutes |
| Vitality | Their health: 5 hearts at 1, 10 hearts at 50, 15 hearts at 100 |
| Movement speed | Their walking speed: from ×0.8 to ×1.2 |
| Action speed | Their work speed: from ×0.7 to ×1.3. The Archer's rate of fire |
| Intelligence | How fast they train. The Copyist's writing speed, the Nurse's patients' healing, the Mage's spells |
| Mana | The Mage's Mana pool |

### Where the values come from

- **The first settler** of a village: between 1 and 15 in each statistic.
- **A newcomer**: the village's average, give or take 5 points.
- **A child**: the average of their two parents, give or take 5 points. Days at the [School](../buildings/school.md)
    raise their innate Intelligence and Dexterity.

So the village improves from one generation to the next.

### Training

Each task that earns mastery also trains the two statistics of the job: one point of training for the main one, half
for the second, more with a high Intelligence. Guards train five times faster. Each new point costs more than the last,
and a statistic never goes beyond its innate value + 25, nor beyond 100. The job pages give the statistics each job
trains; mastery itself is explained in [Jobs and mastery](jobs-and-mastery.md).

## Experience

Apart from mastery, inhabitants earn experience points from what would give some to a player, directly and without orbs:
ores they mine, what they take out of a furnace, fish they catch, animals they breed, monsters a guard kills. As for a
player, iron, copper and gold give some when smelted, not when mined. The **Statistics** page shows their points: 100 at
most, except for the two jobs that spend levels (see below).

- **Filling bottles**: from 50 points, a worker's building asks the [Couriers](../jobs/courier.md) for empty glass
    bottles, if a [Warehouse](../buildings/warehouse.md) has some. Each time the worker is at the building's chests, they
    turn them into Bottles o' Enchanting, 7 points each, and the Couriers take those to the Warehouse. So keep glass
    bottles there. A [Miner](../jobs/miner.md) can also fill them at the minecarts.
- **Spending levels**: the [Enchanter](../jobs/enchanter-job.md) and the [Blacksmith](../jobs/blacksmith.md) never fill
    bottles. They throw Bottles o' Enchanting at themselves to gain levels, up to level 30, and spend them on their work.
- **Death**: all the experience of an inhabitant drops as orbs.

## Food

Inhabitants have a food bar of 20 points, like a player. It goes down over the day, faster when they walk, run or work.

- **Meals**: at 12 or less, they go and eat at the nearest [Refectory](../buildings/refectory.md) in service or open
    [Tavern](../buildings/tavern.md) that has food, or else at the reserve of the [Town Hall](../buildings/town-hall.md).
    They eat there, one piece at a time, a prepared dish before a carrot or an apple, until they are above 12, and bring
    back what is left, such as an empty bowl.
- **Only what they take there**: they never eat what they carry, such as the Farmer's harvest or the Baker's bread. The
    one exception is the Meat Pie: see the [Bakery](../buildings/bakery.md).
- **Healthy food only**: never rotten flesh, raw chicken, pufferfish or spider eyes, except as a last resort (see
    "Sickness" below).
- **Healing**: well fed (18 or more), they heal 1 health every 4 seconds. Under 40% of their health, they go and sit at
    their meal place, and stay there, eating when needed, until they are back to 80%.
- **Complaints**: at 6 or less, if the village has nothing to eat, they say so in the chat ("I'm hungry and the town
    hall's reserve is empty!"), at most every 5 minutes.
- **Famine**: after a whole game day at 0, they announce it and **leave the village** for good, after bringing back
    their job's tools.

## Sleep

Night runs from nightfall, when a player can sleep, until dawn. At night, inhabitants neither work nor wander: each one
sleeps in their bed in a [House](../buildings/house.md), or waits for the day where they are if they have none. They
can still eat, flee a monster or the dark. While they sleep, their hunger does not go down.

The guards of the [Watchtower](../buildings/watchtower.md) never sleep.

## Couples and children

- A man and a woman, both adults and single, form a couple on their own ("... and ... are now a couple."). The ruler has
    no say.
- Each couple has **a child every 3 to 7 game days**, if there is a free bed for the baby and the village is under its
    population limit. With more couples than free beds, couples wait their turn. Both parents must be present for the
    birth.
- The **Overview** page of the Town Hall's window says on its "Births" line what is holding births back, or when the
    next one is due.
- A child takes no job, forms no couple, and picks nothing up. They grow up in **3 game days**. On school days, they go
    to the nearest [School](../buildings/school.md) where a class is held.

## Sickness

Inhabitants only fall sick once the village has first reached the Village rank: see
[Village and ranks](village-and-ranks.md). After that, it never stops, even if the rank is lost. A sickness is never
deadly, and an inhabitant has only one at a time.

| Sickness | How they catch it |
|---|---|
| Fever | A night without a bed of their own: 1 chance in 4 in the morning. Rain or snow: 1 chance in 50 for each game hour outside under it |
| Flux | Eating raw chicken, a poisonous potato or rotten flesh, as a last resort, at 0 food with no healthy food in reach |
| Infected wound | A blow from a monster that wounds them: 1 chance in 10 for a zombie of any kind, 1 in 20 for another monster. Explosions and magic do not count |
| Sweating sickness | An epidemic: 1 chance in 100 each day in a village of 10 inhabitants or more, then 1 chance in 10 for each game hour spent within 3 blocks of a sick inhabitant |

- **Bedridden**: a sick inhabitant stops working, walks slowly to a bed and lies down, day and night: first a free bed
    of the nearest open [Infirmary](../buildings/infirmary.md), otherwise their own bed at home. They still get up to
    eat.
- **Healing**: 2 game days at home; faster in the Infirmary, where the [Nurse](../jobs/nurse.md) looks after them. The
    remedy for their sickness, given by the Nurse, makes the rest of the healing a quarter shorter.
- **Sweating sickness**: only one epidemic at a time. A patient is contagious, except lying in their Infirmary bed.
    Once healed, they are immune to it for 3 game days.
- Each inhabitant says when they fall sick and why, and when they are well again. Their **Situation** page shows their
    sickness and how far along their healing is.

## Inventory

Like a player, an inhabitant wears armor, holds a shield in their left hand and a tool in their right. They also have:

- a **hotbar** of 2 to 9 slots, and a **bag** of 1 to 36 slots, depending on their Strength;
- a **tool belt** of 4 slots, for tools only, whatever their Strength;
- a **weapon slot**, for guards only;
- a **food slot**, for a Meat Pie.

The [Courier](../jobs/courier.md) has neither hotbar nor belt, and a smaller bag of their own.

The **Inventory** page of their window, within 8 blocks, shows everything they carry: you can take and give what you
want. Slots beyond their Strength are locked.

### Picking things up

In passing, like a player, inhabitants pick up any item on the ground within 1 block of them, never what a player has
thrown. Workers store it at their building; inhabitants without a job store it in a chest of their house, or else at
the nearest [Warehouse](../buildings/warehouse.md). Couriers and children pick nothing up.

### Outfits

Every job but the guards has an outfit of four pieces, which gives work and walking speed: see
[Jobs and mastery](jobs-and-mastery.md) and each job's page. The outfit belongs to the village: an inhabitant who
changes job gives back the pieces that do not fit the new one.

## Good to know

- **Fleeing**: inhabitants do not fight. They flee monsters they see within 8 blocks; only the guards fight.
- **Alarm**: when a guard sounds the horn, inhabitants outside take shelter: see the
    [Watchtower](../buildings/watchtower.md).
- **Without a village**: an inhabitant whose village was dissolved leaves after a game day, unless a village is founded
    within 64 blocks.
