---
type: guide
id: jobs-and-mastery
name: Jobs and mastery
aliases: [jobs, mastery, job assignment, work speed, tool limits, breaks, outfits]
category: General
status: available
summary: How inhabitants get a job, when they work, how they get better at it, and which tools they may use.
source_commit: a076ca4
---

## Overview

Every adult in the village can hold one job. Jobs come from buildings: a finished
[Sawmill](../buildings/sawmill.md), for example, opens a post for a [Sawyer](../jobs/sawyer.md). Workers then get better
with practice, and a better building lets them use better tools.

This page gives the rules shared by all jobs. What is special about a job is on its own page.

## Getting a job

### Posts

A building opens its posts once it is finished. The [Builder's Hut](../buildings/builders-hut.md) opens its post as soon
as its construction starts, because its [Builder](../jobs/builder.md) builds it.

Buildings with a job have one post at every level, except:

- [Couriers' Relay](../buildings/couriers-relay.md): 1 [Courier](../jobs/courier.md), 2 from level 3, 3 at level 5.
- [Library](../buildings/library.md): 1 [Copyist](../jobs/copyist.md), 2 from level 3, 3 at level 5.
- [Mine](../buildings/mine.md): 1 [Miner](../jobs/miner.md), 2 from level 4; plus 1 [Hauler](../jobs/hauler.md) from
    level 3.
- [Watchtower](../buildings/watchtower.md): 1 [Swordsman](../jobs/swordsman.md); plus 1 [Archer](../jobs/archer.md) from
    level 3 and 1 [Mage](../jobs/mage.md) at level 5.

### Who takes a free post

"Job assignment", on the **Settings** page of the [Town Hall](../buildings/town-hall.md), decides who takes a free post:

- **Automatic**, the default: the nearest adult without a job takes it.
- **Chosen by the player**: it stays free until you pick someone.

Children never take a job.

### Changing a worker

Open the building's window, then its **Worker** page. It is called **Couriers**, **Copyists** or **Guards** in the
buildings that have several of them.

- **Give the post**: click any adult of the village. The list shows their current job, their mastery and their work
    speed for this post, the fastest first. Their old post becomes free, and the previous worker is left without a job.
- **Dismiss**: the worker loses their job. With "Automatic", someone else takes the post, never the one you dismissed,
    unless you give it back to them yourself.
- **Pause**: the whole building stops, but its workers keep their posts. "Resume" puts them back to work.

### Losing a job

Besides a dismissal, a worker loses their job when their building is demolished or ends up outside the village borders.

## At work

- **Hours**: workers work by day and sleep at night. Only the guards of the [Watchtower](../buildings/watchtower.md) keep
    watch day and night.
- **Building under works**: during an upgrade, a move or a demolition, workers keep their post but wait. The
    [Builder](../jobs/builder.md) and the [Couriers](../jobs/courier.md) go on working on their own building.
- **Missing tool or materials**: the worker waits next to the block of their building, with the missing item crossed out
    in red above their head. See the icons in [Inhabitants](inhabitants.md).
- **Breaks**: after 2 to 10 minutes of work without a stop, a worker rests for 30 seconds. The higher their Endurance,
    the longer they last. A meal or a night's sleep counts as a rest.
- **Not at work**: a worker who is sick, stuck or caught in the dark stops working until it is over.

## Mastery

Mastery is what an inhabitant has learned of a job, from level 0 to level 10. Practice raises it: pieces made, blocks
placed, logs cut, deliveries… The page of each job says what earns points.

| Level | Total points | Work speed |
|---|---|---|
| 1 | 50 | +2.5% |
| 2 | 150 | +5% |
| 3 | 300 | +7.5% |
| 4 | 500 | +10% |
| 5 | 750 | +12.5% |
| 6 | 1,050 | +15% |
| 7 | 1,400 | +17.5% |
| 8 | 1,800 | +20% |
| 9 | 2,250 | +22.5% |
| 10 | 2,750 | +25% |

- **One mastery per job**: an inhabitant who changes job starts the new one from what they know of it, and keeps the
    mastery of the old one for later.
- **Guards**: the [Swordsman](../jobs/swordsman.md) and the [Archer](../jobs/archer.md) share the same mastery, called
    "Guard". The [Mage](../jobs/mage.md) has their own.
- **Training**: practice also slowly raises the statistics the job relies on, even once mastery is at its highest.

### Work speed

Three things multiply to give a worker's speed:

- their Action speed statistic: from 70% to 130%;
- their mastery: up to +25%;
- their outfit: +2% per piece, up to +8%.

## Tools, weapons and armor

### What the building's level allows

The level of their building decides what workers may use:

| Level | Tools and weapons | Armor (guards) | Enchantments |
|---|---|---|---|
| 1 | Wood, stone | Leather, chainmail | None |
| 2 | Wood, stone, iron, gold | Leather, chainmail, iron, gold, turtle shell | None |
| 3 | Wood, stone, iron, gold | Leather, chainmail, iron, gold, turtle shell | Up to 1 |
| 4 | All but netherite | All but netherite | Up to 2 |
| 5 | All | All | No limit |

- During an upgrade, the level before the upgrade counts.
- Fishing rods, bows and shields have no material: only their enchantments are limited.
- The [Archer](../jobs/archer.md) only wears leather or chainmail, and the [Mage](../jobs/mage.md) wears no armor, at any
    level.

### What the piece's quality allows

Tools, swords, armor and shields also have a limit of their own, set by their quality:

- Common: 1 enchantment
- Good Work: 2
- Excellent Work: 3
- Masterwork: 4
- Masterpiece: no limit

The stricter of the two limits applies. A Common pickaxe with two enchantments is never used, even at level 5.

Enchantments are counted, not their levels: Efficiency V is one enchantment. Curses do not count.

### A piece that is too good

Workers never use it. They put it in the chests of their building, and a [Courier](../jobs/courier.md) takes it back to
the [Warehouse](../buildings/warehouse.md). These limits are for inhabitants only: you can use anything.

## Outfits

Every job except the guards has an outfit of four pieces: a hat, a top, the Hose and the Shoes. The page of each job
shows its pieces, how to craft them and what the full set adds.

- **Getting dressed**: put the pieces in the [Warehouse](../buildings/warehouse.md). [Couriers](../jobs/courier.md)
    deliver them after everything else, and workers put them on. You can also dress a worker yourself, on the
    **Inventory** page of their window.
- **Changing job**: workers give back the pieces that do not suit their new job. The Hose and the Shoes suit every job
    but the guards.
- **No protection, no wear**: an outfit does not replace armor, and it never wears out. Without one, workers work as
    usual.

## Good to know

- **A post stays empty?** Check that the village has an adult without a job, that "Job assignment" is on "Automatic",
    and that the building is neither paused nor under works.
- **A worker ignores the tool you gave them?** It is probably too good for the level of their building, or has too many
    enchantments for its quality.
- **Upgrading pays twice**: besides its own advantages, a higher level lets workers use better tools.
