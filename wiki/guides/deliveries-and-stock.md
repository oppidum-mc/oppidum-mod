---
type: guide
id: deliveries-and-stock
name: Deliveries and stock
aliases: [deliveries, requests, stock page, storage page, minimum stock, pickup, collection]
category: General
status: available
summary: How the village's goods move between its buildings, what each building keeps, and how to use the Storage page.
source_commit: d195022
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

## The Storage page

Every building with chests has a **Storage** page: what its chests and barrels hold, as icons with their total. It also
sets what the building keeps on site.

- Only the chests and barrels of the building's plan count, once the building is built.
- **Slots**: used slots out of the total, as a bar, red when everything is full.
- Damage does not matter: 12 worn iron pickaxes show as one icon.
- **Search…** keeps only the items whose name contains the text. The sort button switches between **Quantity**,
    **Name** and **Category**.
- **Click an item** to select it. A bar shows how many are **On site**, and how many **To keep**. **Show chests** closes
    the window, and the chests that hold the item glow for ten seconds, seen through walls. You take and put items in
    the chests themselves.

### What a building keeps on site

The **minimum stock** is what the building keeps on site, **0 by default**: everything else goes to the Warehouse.
Couriers never take anything below it, and if some is missing, they bring it from the Warehouse. Every building with
storage has one, except the [Warehouse](../buildings/warehouse.md), where everything starts from.

The remedies of the [Infirmary](../buildings/infirmary.md) are the one exception to the 0: it keeps some from the start,
as many as its level allows. You can lower that number, not raise it.

- **Set it**: select an item, then change **To keep** with − and +, by 1, or by 16 with Shift, or type a number and
    press Enter. 0 stops keeping the item.
- **Add held item**, at the top right, keeps 16 of the item in your hand and selects it.
- **What it shows**: the kept items come first, even when none are left (faded icon), on a green background when there
    are enough, red when some are missing. The other items follow, under a line.
- **Items shown from the start**: buildings with a job also list first what the job uses, such as wheat at the
    [Bakery](../buildings/bakery.md) or bone meal at the [Farm](../buildings/farm.md), with 0 to keep. Some appear with
    the building's level.
- A workshop's minimum stock also serves the whole village's requests: see [Workshops](workshops.md).

## Good to know

- **Full Warehouse**: Couriers say so ("The warehouse is full"), at most every 5 minutes, and wait. Build another
    Warehouse, or upgrade it.
- **Several Warehouses**: each Courier serves one, the nearest to the relay by default: see the
    [Couriers' Relay](../buildings/couriers-relay.md).
- **Tidy**: when they have nothing else to do, Couriers gather each kind of item into the Warehouse chest that holds
    the most of it.
- **Buildings under works** ask for nothing and are not emptied.
