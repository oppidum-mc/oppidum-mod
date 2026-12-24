---
type: building
id: couriers-relay
name: Couriers' Relay
aliases: [courier relay, couriers relay, delivery post, post office, logistics]
category: Building
status: available
max_level: 5
jobs: [courier]
unlock: A finished Builder's Hut and a finished Warehouse in the village.
summary: The home of the Couriers, who carry everything between the Warehouse and the other buildings.
source_commit: d195022
---

## Overview

The Couriers' Relay lodges the [Couriers](../jobs/courier.md). They bring each building what it asks for, from the
[Warehouse](warehouse.md), and carry back to the Warehouse what buildings have in excess. Without them, nothing moves
between buildings, construction sites included.

Its **Deliveries** page shows everything the Couriers bring and take away in the village, and what is missing.

## How to get it

1. Craft the **Couriers' Relay** block, with planks of any wood:

    ![Couriers' Relay recipe](../assets/recipes/courier_block.png)

    ```text
      -    | Leather |   -
    Planks |  Paper  | Planks
    Planks |  Planks | Planks
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Couriers' Relay. It stays greyed out until the village has a finished [Warehouse](warehouse.md).
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the relay's window
(right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are upgrading
to.

## Workers

1 [Courier](../jobs/courier.md), 2 from level 3, 3 at level 5.

During an upgrade, a demolition or a move of the relay, its Couriers keep working: otherwise nobody would bring its
materials.

## Levels

| Level | Couriers | Slots per Courier |
|---|---|---|
| 1 | 1 | 2 |
| 2 | 1 | 4 |
| 3 | 2 | 6 |
| 4 | 2 | 8 |
| 5 | 3 | 9 |

- **Slots per Courier**: the most a Courier can carry. Their Strength sets their own number of slots, from 2 to 9;
    the relay's level caps it.

The relay has no chests: no **Storage** page.

## Production

### The Couriers page

One line per post: the Courier, what they are doing, their mastery, their work speed and the Warehouse they serve.
Click a post, then an inhabitant, to give them the post.

Each Courier serves one [Warehouse](warehouse.md): the nearest to the relay by default. Their button on the right picks
another one, in order of distance; Shift + click goes back to the previous choice.

### The Deliveries page

**Deliveries and pickups** lists, most urgent first, what each building asks for and what goes back to the Warehouse.
Each line has the item, its quantity, its route ("Warehouse → Builder's Hut", or through a workshop: "Warehouse →
Sawmill → Builder's Hut") and its status. Hover a line for details: for whom, where, and where each part of the
quantity is.

Lines in red need you, and come first with a red **!**:

- **Not found**: no Warehouse served by the relay has it, and no workshop can make it. Put some in a
    [Warehouse](warehouse.md).
- **Not found: *ingredient***: a workshop could make it, but an ingredient is missing.
- **No courier**: the village has no Courier at work.

Other statuses, from the least to the most advanced: "To make", "To collect", "On the way to the warehouse",
"Waiting", "Ready", and "On the way" in green.

The **Wax Tablet** shows the same page, from anywhere.

### What is asked first

1. **Construction sites**: the materials and scaffolding of each [Builder](../jobs/builder.md)'s site.
2. **Food**: 3 healthy foods per inhabitant, for the [Town Hall](town-hall.md)'s reserve until a
    [Refectory](refectory.md) serves meals, then for the Refectories and [Taverns](tavern.md).
3. **Supplies**: what each job needs to work: a missing tool, saplings, seeds, fuel, mine supplies, Bottles o'
    Enchanting…
4. **Stock**: the minimum stock of each building, set on its **Storage** page.
5. **Equipment**: armor and remedies for the guards, pieces of job outfits, and empty glass bottles for the workers
    who have experience to put in them, when a Warehouse has some.

The rules shared by all buildings, such as the **Storage** page, are in
[Deliveries and stock](../guides/deliveries-and-stock.md).

## Good to know

- **No Warehouse, no Couriers**: without a [Warehouse](warehouse.md) in service, the Couriers wait at the relay.
- **Cheapest or most valuable**: when a building asks for any axe or any pickaxe, Couriers bring the cheapest one by
    default. "Brought first", on the **Settings** page of the [Town Hall](town-hall.md), changes it.
- **Nobody asks in the chat**: workers do not complain in the chat about a missing tool or material, except the
    [Builder](../jobs/builder.md) when only scaffolding can unblock them. Look at the **Deliveries** page.
- **A building under works** asks for nothing and is not emptied, except the [Builder's Hut](builders-hut.md) and a
    Warehouse being demolished or moved.
