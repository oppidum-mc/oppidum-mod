---
type: building
id: infirmary
name: Infirmary
aliases: [hospital, sick bay, healing, medicine, remedy, remedies, bandage, honey syrup, medicinal charcoal, honey salve, poultice, dandelion tea, master's balm]
category: Building
status: available
max_level: 5
jobs: [nurse]
unlock: A finished Builder's Hut in the village.
summary: Where sick inhabitants rest in bed and heal faster, cared for by its Nurse, who also makes remedies for the sick and the guards. Needed for the Village rank.
source_commit: d195022
---

## Overview

The Infirmary cares for sick inhabitants. Its beds are for patients: a sick inhabitant comes to rest there and heals
faster than at home, while the [Nurse](../jobs/nurse.md) goes from bed to bed.

It is also a workshop: between two rounds, the Nurse makes seven **remedies**. Four treat the sicknesses, three give
health back to the guards of the [Watchtower](watchtower.md).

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

Each level keeps the remedies of the levels before it.

| Level | Patient beds | Healing time | New remedies | Stock of each remedy | Chests | Barrels |
|---|---|---|---|---|---|---|
| 1 | 3 | 1 day | Bandage, Honey Syrup | 8 | 1 | 0 |
| 2 | 5 | 0.9 day | Medicinal Charcoal | 16 | 2 | 1 |
| 3 | 10 | 0.75 day | Honey Salve, Poultice | 24 | 3 | 2 |
| 4 | 10 | 0.6 day | Dandelion Tea | 32 | 4 | 3 |
| 5 | 10 | 0.5 day | Master's Balm | 48 | 4 | 4 |

- **Healing time**: in game days (one day lasts 20 minutes), for a patient lying in their Infirmary bed during the
    Nurse's working hours. The Nurse's Intelligence makes it shorter or longer: from ×1.2 at Intelligence 1 to ×0.8 at
    Intelligence 100. The rest of the time, night included, the patient heals in 1 day. At home, it takes 2 days.
    The right remedy makes all these times a quarter shorter.
- **Stock of each remedy**: how many of each the Infirmary keeps at most.

## Production

### Patients

- A sick inhabitant goes to lie in the free bed nearest to the nearest open Infirmary. They keep that bed until they
    are healed, even when they get up to eat.
- A guard who finds no place in their [Watchtower](watchtower.md) also comes here.
- If the Infirmary closes, its patients go home.
- A bed they cannot reach is set aside for 5 minutes, and they take another one.

### The four sicknesses

The Infirmary heals them all: Fever, Flux, Infected wound and Sweating sickness. No sickness is ever deadly.

Each one has its remedy. The Nurse gives it to the patient at the bedside, **once per sickness**, as soon as the
Infirmary has one: the rest of the healing is then **a quarter shorter**, wherever the patient is. Without the remedy,
the patient still heals, at the usual pace.

A patient with the **Sweating sickness**, the epidemic, no longer passes it on while lying in their bed at an open
Infirmary. On the way, up to eat, or if the Infirmary is closed, they still do.

### The remedies

All the remedies of its level are known from the start: there is nothing to work out. You can also craft them yourself,
with the ingredients in any order.

- ![Bandage](../assets/items/bandage.png) **Bandage** (level 1), gives a guard 20% of their health back.

    ![Bandage recipe](../assets/recipes/bandage.png)

    ```text
    White wool | - | -
        -      | - | -
        -      | - | -
    ```

- ![Honey Syrup](../assets/items/honey_syrup.png) **Honey Syrup** (level 1), against the Fever.

    ![Honey Syrup recipe](../assets/recipes/honey_syrup.png)

    ```text
    Honey bottle | Sweet berries | Glass bottle
         -       |       -       |      -
         -       |       -       |      -
    ```

- ![Medicinal Charcoal](../assets/items/medicinal_charcoal.png) **Medicinal Charcoal** (level 2), against the Flux.

    ![Medicinal Charcoal recipe](../assets/recipes/medicinal_charcoal.png)

    ```text
    Charcoal | Bowl | -
       -     |  -   | -
       -     |  -   | -
    ```

- ![Honey Salve](../assets/items/honey_salve.png) **Honey Salve** (level 3), gives a guard 35% of their health back.

    ![Honey Salve recipe](../assets/recipes/honey_salve.png)

    ```text
    White wool | Honey bottle | -
        -      |      -       | -
        -      |      -       | -
    ```

- ![Poultice](../assets/items/poultice.png) **Poultice** (level 3), against an Infected wound.

    ![Poultice recipe](../assets/recipes/poultice.png)

    ```text
    White wool | Honey bottle | Beetroot
        -      |      -       |    -
        -      |      -       |    -
    ```

- ![Dandelion Tea](../assets/items/dandelion_tea.png) **Dandelion Tea** (level 4), against the Sweating sickness.

    ![Dandelion Tea recipe](../assets/recipes/dandelion_tea.png)

    ```text
    Dandelion | Glass bottle | -
        -     |      -       | -
        -     |      -       | -
    ```

- ![Master's Balm](../assets/items/master_balm.png) **Master's Balm** (level 5), gives a guard 50% of their health back.

    ![Master's Balm recipe](../assets/recipes/master_balm.png)

    ```text
    White wool | Honey bottle | Dandelion
       Egg     |      -       |     -
        -      |      -       |     -
    ```

The [Couriers](../jobs/courier.md) carry the guards' remedies to the towers: see the [Watchtower](watchtower.md).

### Stock and ingredients

- **On its own**: the Infirmary makes each remedy up to the stock of its level, without any setting. On its **Storage**
    page, you can lower **To keep**, down to 0 to stop making a remedy, but not go above the level's stock.
- **Only with what the village has**: it never asks for an ingredient the village lacks. Without honey, for example, it only
    makes the remedies that need none.
- **From the village**: white wool and eggs come from the [Ranch](ranch.md), beetroots and sweet berries from the
    [Farm](farm.md), bowls from the [Sawmill](sawmill.md).
- **From you**: no job gathers honey bottles, dandelions, charcoal or glass bottles. Bring some to the
    [Warehouse](warehouse.md).
- **Nothing wasted**: a honey bottle used in a remedy gives its glass bottle back. So do the Honey Syrup and the
    Dandelion Tea once taken, and the Medicinal Charcoal gives its bowl back.

How workshops work: [Workshops](../guides/workshops.md).

## Good to know

- **Patient beds are not homes**: the Infirmary's beds never count in the village's population.
- **What makes the healing faster**: the level, the Nurse's Intelligence, the time spent in bed and the remedy. The
    number of visits to the bedside does not matter.
- **Not for players**: the Infirmary does not heal you, and you cannot use a remedy.
- **Before the Village rank**, nobody falls ill: the Infirmary is still needed to reach that rank.
