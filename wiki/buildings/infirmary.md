---
type: building
id: infirmary
name: Infirmary
aliases: [hospital, sick bay, healing, sickness, medicine]
category: Building
status: available
max_level: 5
jobs: [nurse]
unlock: A finished Builder's Hut in the village.
summary: Where sick inhabitants rest in bed and heal faster, cared for by its Nurse. Needed for the Village rank.
source_commit: e21def0
---

## Overview

The Infirmary cares for sick inhabitants. Its beds are for patients: a sick inhabitant comes to rest there and heals
faster than at home, while the [Nurse](../jobs/nurse.md) goes from bed to bed.

Inhabitants can only fall ill once the village has reached the Village rank, and the Infirmary is one of the conditions
of that rank. See [Inhabitants](../guides/inhabitants.md) for the four sicknesses and
[Village and ranks](../guides/village-and-ranks.md) for the ranks.

## How to get it

1. Craft the **Infirmary** block:

    ![Infirmary recipe](../assets/recipes/infirmary_block.png)

    ```text
    - | Glass bottle | -
    - |  White wool  | -
    - |     Log      | -
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Infirmary.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Infirmary's
window (right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are
upgrading to.

## Workers

One [Nurse](../jobs/nurse.md), at every level. The Infirmary is only open with its Nurse at work, not sick themselves,
and the building neither paused nor under works.

## Levels

| Level | Patient beds | Healing time | Chests | Barrels |
|---|---|---|---|---|
| 1 | 3 | 1 day | 1 | 0 |
| 2 | 5 | 0.9 day | 2 | 1 |
| 3 | 10 | 0.75 day | 3 | 2 |
| 4 | 10 | 0.6 day | 4 | 3 |
| 5 | 10 | 0.5 day | 4 | 4 |

- **Healing time**: in game days (one day lasts 20 minutes), for a patient lying in their Infirmary bed during the
    Nurse's working hours. The Nurse's Intelligence makes it shorter or longer: from ×1.2 at Intelligence 1 to ×0.8 at
    Intelligence 100. The rest of the time, night included, the patient heals in 1 day. At home, it takes 2 days.

## Production

### Patients

- A sick inhabitant goes to lie in the free bed nearest to the nearest open Infirmary. They keep that bed until they
    are healed, even when they get up to eat.
- A guard who finds no place in their [Watchtower](watchtower.md) also comes here.
- If the Infirmary closes, its patients go home.
- A bed they cannot reach is set aside for 5 minutes, and they take another one.

### The four sicknesses

The Infirmary heals them all, the same way: Fever, Flux, Infected wound and Sweating sickness. No sickness is ever
deadly.

A patient with the **Sweating sickness**, the epidemic, no longer passes it on while lying in their bed at an open
Infirmary. On the way, up to eat, or if the Infirmary is closed, they still do.

## Good to know

- **Patient beds are not homes**: the Infirmary's beds never count in the village's population.
- **The Nurse's round does not change the healing**: only the level, the Nurse's Intelligence and the time spent in bed
    do.
- **Before the Village rank**, nobody falls ill: the Infirmary is still needed to reach that rank.
