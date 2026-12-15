---
type: job
id: courier
name: Courier
aliases: [carrier, porter, delivery, transporter]
category: Building
status: available
building: couriers-relay
summary: The Couriers' Relay's worker. Carries what buildings ask for from the Warehouse, and brings back what they have in excess.
source_commit: e21def0
---

## Overview

The Courier works at the [Couriers' Relay](../buildings/couriers-relay.md): 1 post, 2 from level 3, 3 at level 5. They
carry resources between the [Warehouse](../buildings/warehouse.md) and the rest of the village, for every building.

With "Job assignment" set to "Automatic", the default, the nearest adults without a job take the posts as soon as the
building is finished. With "Chosen by the player", you pick who takes them on the relay's **Couriers** page.

## What they do

Every 2 seconds, when they have nothing to do, they pick their next round, in this order:

1. **Unload**: they first bring back to their Warehouse everything they carry, except their food.
2. **Empty a Warehouse being demolished**: all Couriers help, before any delivery.
3. **Deliver**: the most urgent request they can serve, minus what other Couriers already bring. They take it from
    their Warehouse, or straight from the workshop that made it, then add the other requests going to the same place,
    as much as they can carry.
4. **Collect**: the building with the most items to take away, that no other Courier is already emptying.
5. **Tidy up the Warehouse**: they gather each kind of item in the chest that holds the most of it.

Two Couriers never serve the same request. A delivery interrupted by a meal, the night or a restart is picked up again.

### What they take away

Everything a building has beyond what it must keep: its supplies, its minimum stock and what its job needs. Never the
tools and weapons of its workers, except those too good for the building's level.

From Houses, they take everything except tools.

### Mastery

Each delivery dropped off earns one point of mastery, and so does each collection brought back to the Warehouse.
Tidying up earns none.

## Tools and supplies

None. A Courier carries no tool, and has no hotbar: only the food slot every worker has, and a bag.

- **Bag**: from 2 slots at Strength 1 to 9 slots at Strength 100, capped by the level of the relay (2, 4, 6, 8 then 9
    slots). The job trains Strength, so the bag grows with practice.
- **Warehouse**: they serve one only, the one chosen for them on the **Couriers** page, otherwise the nearest to the
    relay.

## Equipment

- ![Felt Hat](../assets/items/felt_hat.png) **Felt Hat**: +2% work and walking speed.

    ![Felt Hat recipe](../assets/recipes/felt_hat.png)

    ```text
     -   |   -   |  -
    Wool | Paper | Wool
     -   |   -   |  -
    ```

- ![Shoulder Satchel](../assets/items/shoulder_bag.png) **Shoulder Satchel**: +2% work and walking speed.

    ![Shoulder Satchel recipe](../assets/recipes/shoulder_bag.png)

    ```text
    Wool |   -   | Wool
    Wool | Paper | Wool
     -   |   -   |  -
    ```

- ![Hose](../assets/items/hose.png) **Hose**: +2% work and walking speed.

    ![Hose recipe](../assets/recipes/hose.png)

    ```text
     -   | Wool |  -
    Wool |  -   | Wool
     -   |  -   |  -
    ```

- ![Shoes](../assets/items/shoes.png) **Shoes**: +2% work and walking speed.

    ![Shoes recipe](../assets/recipes/shoes.png)

    ```text
       -    | - |    -
    Leather | - | Leather
       -    | - |    -
    ```

- **All 4 pieces**: +10% walking speed, on top of the +8% work and walking speed of the four pieces.

Craft the pieces yourself at a crafting table, with wool of any color, and put them in the
[Warehouse](../buildings/warehouse.md): the Couriers deliver them and put them on.

## Good to know

- **They do not pick up items from the ground**, unlike inhabitants without a job.
- **Warehouse full**: they say so ("The warehouse is full: I can't put anything away…") at most every 5 minutes, wait
    near the Warehouse and try again every 5 seconds.
- **No Warehouse in service**: they wait near the relay, without a word in the chat.
- **They keep working during the relay's works**, unlike the workers of other buildings.
- **Statistics**: the job trains Movement speed, and half as much Endurance and Strength.
