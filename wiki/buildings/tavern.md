---
type: building
id: tavern
name: Tavern
aliases: [inn, pub, alehouse]
category: Building
status: available
max_level: 5
jobs: [innkeeper]
unlock: A finished Builder's Hut in the village.
summary: A second place to eat, open by day. Its Innkeeper keeps the counter and inhabitants eat there seated, from dishes made by the Refectory.
source_commit: a076ca4
---

## Overview

The Tavern is a place to eat besides the [Refectory](refectory.md). It serves without cooking: its
[Innkeeper](../jobs/innkeeper.md) keeps the counter, and inhabitants come to eat there, seated. Its dishes are made by
the [Cook](../jobs/cook.md) of the Refectory and its bread by the [Bakery](bakery.md).

## How to get it

1. Craft the **Tavern** block, with a log of any wood:

    ![Tavern recipe](../assets/recipes/tavern_block.png)

    ```text
    - |  Bowl  | -
    - | Barrel | -
    - |  Log   | -
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Tavern.
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Tavern's window
(right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are upgrading
to.

## Workers

One [Innkeeper](../jobs/innkeeper.md), at every level. Without an Innkeeper, the Tavern is closed: it serves no meals,
and asks for and keeps nothing.

## Levels

| Level | Chairs | Chests | Barrels |
|---|---|---|---|
| 1 | 6 | 1 | 9 |
| 2 | 10 | 1 | 14 |
| 3 | 10 | 3 | 15 |
| 4 | 10 | 5 | 21 |
| 5 | 10 | 5 | 23 |

- **Chairs**: the stairs on the ground floor of the room of the Tavern's block. The four benches of the terrace, at
    level 5, are outside and do not count.

The beds, smoker, crafting table and campfire of its plans are decoration.

## Production

### Open or closed

The Tavern is **open** while its Innkeeper is at the counter: inside, awake and not sick. At night, in the morning
before they arrive, or when they step out, it is closed, and the village eats at the [Refectory](refectory.md) or from
the [Town Hall](town-hall.md)'s reserve.

### Meals

- A hungry inhabitant goes to the nearest chest with a served food, among the Refectories in service and the open
    Taverns.
- At the Tavern, they take their dish from its chests, then eat it seated on the nearest free chair, facing the table.
    All chairs taken: they eat standing at the chest.
- Afterwards, they put back the leftovers, such as the empty bowl, and take another dish if they are still hungry.

### The menu

The **Menu** page lists the same 24 foods as the Refectory, each one served (✔) or not (✘); a click switches it.
Everything is served by default. It decides what inhabitants take here, and what the Tavern asks for and keeps.

### Supplies

The Tavern asks the [Couriers](../jobs/courier.md) for its share: 3 served foods per inhabitant who eats there, plus one
Meat Pie to take away per worker. Each inhabitant counts for the place to eat nearest to their bed.

Foods the [Warehouse](warehouse.md) has come first. The rest is made by the [Refectory](refectory.md)'s Cook, on top of
its own dishes, and by the [Bakery](bakery.md) for bread, pies and tarts, and delivered straight to the Tavern.
Elaborate dishes come before the others, as at the Refectory.

## Good to know

- **It does not replace the reserve**: as long as no [Refectory](refectory.md) serves meals, the
    [Town Hall](town-hall.md)'s reserve stays supplied, because the Tavern closes at night and guards on watch still need
    to eat.
- **No Refectory, no dishes**: without a Refectory and its Cook, the Tavern only gets what the [Warehouse](warehouse.md)
    has, and what the [Bakery](bakery.md) makes.
- **A closed Tavern** does not count when the village checks whether there is food, for new settlers or for hungry
    inhabitants.
