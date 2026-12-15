---
type: guide
id: deliveries-and-stock
name: Deliveries and stock
aliases: [deliveries, requests, stock page, storage page, minimum stock, pickup, collection]
category: General
status: available
summary: How the village's goods move between its buildings, what each building keeps, and how to read the Storage and Stock pages.
source_commit: e21def0
---

## Overview

Goods move between buildings by the hands of the [Couriers](../jobs/courier.md), who live at the
[Couriers' Relay](../buildings/couriers-relay.md). The [Warehouse](../buildings/warehouse.md) is the village's
storehouse: Couriers bring each building what it asks for from there, and carry back there what buildings do not need
to keep.

So a village needs a Warehouse and a Couriers' Relay early on: without them, nothing moves, construction sites
included.

## Requests

A building asks for what it is missing: materials for a construction site, food, a tool, supplies, its minimum stock.
The Couriers bring it from the Warehouse, or from a workshop that makes it. The **Deliveries** page of the relay, also
shown on the **Wax Tablet**, lists every request and its status. A red line needs you: see the
[Couriers' Relay](../buildings/couriers-relay.md).

- **Cheapest or most valuable**: when a request accepts several items, such as any axe, the Couriers bring the cheapest
    by default, by material then quality. "Brought first", on the **Settings** page of the
    [Town Hall](../buildings/town-hall.md), changes it. Workshops follow the same setting when they make the item.
- **Nobody complains in the chat** about a missing tool or material: look at the **Deliveries** page.

## Pickups

Everything a building has beyond what it must keep goes to the Warehouse: its harvest, its products, what its workers
picked up. A building keeps:

- its supplies and its **minimum stock** (see below);
- what its job keeps on site, as each building's page says: materials of construction sites at the
    [Builder's Hut](../buildings/builders-hut.md), the guards' equipment at the
    [Watchtower](../buildings/watchtower.md), meals at the [Refectory](../buildings/refectory.md), workshop ingredients;
- its workers' tools and weapons, never taken away unless they are too good for the building's level.

**Houses** ask for nothing and keep nothing: what their inhabitants without a job store there also goes to the
Warehouse, except tools and weapons.

## The Stock page

Most buildings with a job have a **Stock** page, "Stock to keep on site". Not the Warehouse, the Watchtower nor the
Couriers' Relay.

- The **minimum stock** is what the building keeps on site, **0 by default**: everything else goes to the Warehouse.
    Couriers never take anything below it, and if some is missing, they bring it from the Warehouse.
- The page lists the job's products from the start, then the items you add. Columns: **Item**, **To keep**, **On site**.
- Click a line to select it. The **Quantity** field applies with Enter; − and + change it by 1, by 16 with Shift.
- **Add held item** adds the item in your hand, with the quantity of the field (16 if empty). **Remove** removes the
    line: a product of the job goes back to 0.
- A workshop's minimum stock also serves the whole village's requests: see [Workshops](workshops.md).

## The Storage page

Every building with chests has a **Storage** page: what its chests and barrels hold, as icons with their total.

- Only the chests and barrels of the building's plan count, once the building is built.
- **Slots**: used slots out of the total, as a bar, red when everything is full.
- Damage does not matter: 12 worn iron pickaxes show as one icon.
- **Search…** keeps only the items whose name contains the text. The sort button switches between **Quantity**,
    **Name** and **Category**.
- **Click an item**: the window closes and the chests that hold it glow for ten seconds, seen through walls. You take
    and put items in the chests themselves.

## Good to know

- **Full Warehouse**: Couriers say so ("The warehouse is full"), at most every 5 minutes, and wait. Build another
    Warehouse, or upgrade it.
- **Several Warehouses**: each Courier serves one, the nearest to the relay by default: see the
    [Couriers' Relay](../buildings/couriers-relay.md).
- **Tidy**: when they have nothing else to do, Couriers gather each kind of item into the Warehouse chest that holds
    the most of it.
- **Buildings under works** ask for nothing and are not emptied.
