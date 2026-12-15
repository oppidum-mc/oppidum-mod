---
type: building
id: school
name: School
aliases: [classroom, education, children, pupils]
category: Building
status: available
max_level: 5
jobs: [schoolmaster]
unlock: A finished Builder's Hut in the village.
summary: Children spend their school days there and gain Intelligence and Dexterity for life. Needed for the City rank.
source_commit: e21def0
---

## Overview

The School teaches the village's children. A child who sits in class for a whole school day gains Intelligence and
Dexterity, added to what they were born with. Each child gets up to 3 school days, the days of their childhood.

It is also one of the conditions of the City rank. See [Village and ranks](../guides/village-and-ranks.md).

## How to get it

1. Craft the **School** block, with a wooden slab and a log of any wood:

    ![School recipe](../assets/recipes/school_block.png)

    ```text
    - | Book | -
    - | Slab | -
    - | Log  | -
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the School.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the School's window
(right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are upgrading
to.

## Workers

One [Schoolmaster](../jobs/schoolmaster.md), at every level. The School is only open with its Schoolmaster at work, not
sick themselves, and the building neither paused nor under works.

## Levels

| Level | Pupil seats | A school day gives | With a Library | Over 3 days | Over 3 days, with a Library |
|---|---|---|---|---|---|
| 1 | 12 | +1 | +1.5 | +3 | +4 |
| 2 | 16 | +2 | +3 | +6 | +9 |
| 3 | 16 | +3 | +4.5 | +9 | +13 |
| 4 | 16 | +4 | +6 | +12 | +18 |
| 5 | 16 | +5 | +7.5 | +15 | +22 |

- **Pupil seats**: the stairs on the ground floor of the classroom, the room of the School's block.
- **A school day gives**: points of Intelligence and of Dexterity, both. Fractions add up, and are rounded down once:
    at level 1 with a [Library](library.md), a child gets +1, then +2, then +1.
- **With a Library**: when the village has a [Library](library.md) in service.

## Production

### Class

The class is held when the School is open and the [Schoolmaster](../jobs/schoolmaster.md) is in it, awake. Without
them, the pupils do not sit, or get up and wander until they come back.

During class hours, from dawn to nightfall, a healthy child who has not had their 3 school days goes to the nearest
School holding class with a free seat, and sits there, facing the Schoolmaster. They get up to eat, to flee a monster
or to take shelter, then come back to their seat.

### A school day

A child who spends at least 40% of the class hours seated, with the class held, has a school day. It counts in the
evening, at the end of class hours. The bonus is that of the best School they sat in that day.

Each evening, all members read one sentence for the village: "The school day is over: Ada, Yann, Zoe made progress in
Intelligence and Dexterity."

### What it brings

The bonus is added to the child's innate value, never beyond 100. A higher innate value also raises how far work can
train these statistics later. The **Situation** page of a child's window shows their school days and what they gained.
See [Inhabitants](../guides/inhabitants.md).

## Good to know

- **Children only**: adults never go to school. A child who becomes an adult in the middle of a day gets that day if
    they had sat long enough.
- **A broken stair** is a seat that no longer counts.
- **Seats outside the classroom** do not count: the chair of the next room (levels 4 and 5) and the benches of the yard
    (level 5) are decoration.
