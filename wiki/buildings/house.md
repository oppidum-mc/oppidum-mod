---
type: building
id: house
name: House
aliases: [home, beds, housing, dwelling, cottage]
category: Building
status: available
max_level: 5
jobs: []
unlock: A finished Builder's Hut in the village.
summary: Where the inhabitants sleep. The beds of the village's Houses set how many inhabitants it can have.
source_commit: e21def0
---

## Overview

The House lodges the inhabitants. Its beds make the village's population: no new settler arrives and no child is born
without a free bed. At night, every inhabitant walks back to their bed and sleeps there until dawn.

It has no job.

## How to get it

1. Craft the **House** block, with planks and a wooden door of any wood:

    ![House recipe](../assets/recipes/house_block.png)

    ```text
    Planks |  Door  | Planks
    Planks | Planks | Planks
      -    |   -    |   -
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the House.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the House's window
(right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are upgrading
to.

## Levels

| Level | Beds | Chests | Barrels |
|---|---|---|---|
| 1 | 1 | 0 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 3 | 2 |
| 4 | 4 | 4 | 3 |
| 5 | 6 | 5 | 3 |

## Production

### Beds

- Every 5 seconds, each inhabitant without a bed, children included, gets a free bed. All members read who moves into
    which House.
- Inhabitants have a bed, not a house of their own: their bed can be in any House of the village, far from their work,
    and a couple does not always sleep under the same roof.
- Only the beds of the plan count, and only those in place. A broken bed is not a bed: the House needs repairs, and
    nobody sleeps there until the bed is back.
- The window of each inhabitant shows their House, and the [Town Hall](town-hall.md) shows the beds taken out of the
    total.

### Chests

The House has chests from level 2. Inhabitants without a job put there what they pick up from the ground.
[Couriers](../jobs/courier.md) carry it all to the [Warehouse](warehouse.md), except tools: a House keeps nothing else,
and asks for nothing.

## Good to know

- **Upgrading a House**: each inhabitant keeps their bed during the works, as long as it stays in place. A bed the
    [Builder](../jobs/builder.md) takes down is freed, and its sleeper spends the next nights without a bed. The House
    takes in nobody new until the works are done.
- **A sleeper wakes up** when a monster comes within 8 blocks, or when hit. Hunger does not wake them.
- **No sleep without a bed**: an inhabitant whose bed is missing, broken, or taken by a player waits for the day where
    they are.
- **A dark House is fine**: inhabitants are not afraid of the dark inside the finished buildings of their village.
- **More beds, more inhabitants**: after the first settlers, the village grows by births, and each baby needs a free
    bed. See [Inhabitants](../guides/inhabitants.md).
