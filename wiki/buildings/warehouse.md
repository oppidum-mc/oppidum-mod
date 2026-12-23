---
type: building
id: warehouse
name: Warehouse
aliases: [storage, storehouse, depot, shared storage]
category: Building
status: available
max_level: 5
jobs: []
unlock: A finished Builder's Hut in the village.
summary: The village's shared storage. Couriers store there what buildings make and bring from there what they need.
source_commit: a076ca4
---

## Overview

The Warehouse is the village's shared storage. [Couriers](../jobs/courier.md) bring there what buildings have in excess,
and take from there what buildings ask for. Nothing leaves it for a building except through a Courier.

It has no job of its own. You need one before you can order a [Couriers' Relay](couriers-relay.md).

## How to get it

1. Craft the **Warehouse** block, with planks of any wood:

    ![Warehouse recipe](../assets/recipes/warehouse_block.png)

    ```text
      -    |  Book  |   -
    Planks | Chest  | Planks
    Planks | Planks | Planks
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Warehouse.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Warehouse's
window (right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are
upgrading to.

## Levels

| Level | Chests | Barrels |
|---|---|---|
| 1 | 8 | 8 |
| 2 | 8 | 26 |
| 3 | 8 | 40 |
| 4 | 8 | 51 |
| 5 | 12 | 60 |

The level only changes the plan: more chests and barrels.

## Production

### What goes in

- What [Couriers](../jobs/courier.md) collect: the production of the buildings, and what inhabitants left in the chests
    of their House.
- What an inhabitant without a job picks up from the ground, when their House has no room left.
- The blocks of a [Builder's Hut](builders-hut.md) that its [Builder](../jobs/builder.md) takes down.

You can of course put anything in it yourself. It is the place to bring what the village needs and cannot make: a
[Courier](../jobs/courier.md) will deliver it.

### Storage page

The **Storage** page of its window shows its content: slots used out of the total, with a red bar when it is full, and a
search and sort. Click an item, then **Show chests**, to see which chests hold it. The Warehouse has no minimum stock to
set, unlike the other buildings: everything starts from it. See
[Deliveries and stock](../guides/deliveries-and-stock.md).

### How Couriers store

- A Courier first fills a chest that already holds the same kind of item and still has room, otherwise the first chest
    with room. Variants go together: a worn or enchanted pickaxe with the other pickaxes, and all the enchanted books in
    the same place.
- With nothing to deliver or collect, Couriers tidy up: they gather each kind of item in the chest that holds the most
    of it.
- When there is no room left, a Courier says so ("The warehouse is full: I can't put anything away…") at most every 5 minutes, then
    waits near its block.

### Several Warehouses

Each Courier serves one Warehouse only: the one you chose for them on the **Couriers** page of the
[Couriers' Relay](couriers-relay.md), otherwise the one closest to the relay. They only take from it and store in it.

## Good to know

- **Only chests of the plan count**: a chest you add to the building is not part of its storage.
- **Demolishing or moving it** is only possible if the village has another Warehouse in service. When it is
    demolished, all the Couriers empty it into their own Warehouse first, before any delivery. When it is moved, it is
    rebuilt empty.
- **Closed during an upgrade or a move**: its Couriers serve the nearest other Warehouse meanwhile, and come back after
    the works.
- **"Not found" on the Deliveries page** only looks at the Warehouses served by the relay's Couriers.
