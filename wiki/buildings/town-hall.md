---
type: building
id: town-hall
name: Town Hall
aliases: [townhall, village hall, village management, reserve, village reserve]
category: Building
status: available
max_level: 5
jobs: []
unlock: Placing its block founds the village. Its building is ordered from its window, with a finished Builder's Hut.
summary: The block that founds your village. It holds the village's food reserve and opens the window to manage the whole village.
source_commit: 8062d74
---

## Overview

The Town Hall is where your village begins: placing its block founds the village, and you become its ruler. It holds the
village's food **reserve** and opens the village's management window.

At first it is only a block. You can later order its building, which the [Builder](../jobs/builder.md) constructs
around the block. Its level is a condition of the village's ranks: see [Village and ranks](../guides/village-and-ranks.md).

## How to get it

1. Craft the **Town Hall** block, with a sign and planks of any wood:

    ![Town Hall recipe](../assets/recipes/town_hall.png)

    ```text
      -    |      Sign      |   -
    Planks | Crafting table | Planks
    Planks |     Planks     | Planks
    ```

2. Place it where you want your village. You become its ruler, and receive a **Building Stick**, to order buildings,
    and a **Wax Tablet** linked to the village.

Founding is refused in the Nether and the End, more than 12 blocks below the surface, within 128 blocks of another
village's Town Hall, if the new zone would overlap another village, or if you already rule a village.

### Its building

The Town Hall's building is not in the building catalog. Open the Town Hall's window, go to its **Building** page and
choose **Order its building**. You need a finished [Builder's Hut](builders-hut.md). The
[Builder](../jobs/builder.md) builds it around the block, which stays in place at every level.

The Town Hall stays open during its works: its reserve, its window, the arrivals and the meals go on. Its upgrades and
repairs are also started from its **Building** page. It can never be demolished or moved.

## Levels

| Level | Chests | Barrels | Unlocks |
|---|---|---|---|
| Block only | - | - | - |
| 1 | 2 | 0 | - |
| 2 | 5 | 3 | Census page; needed for the Village rank |
| 3 | 7 | 4 | Activity page; needed for the Market Town rank |
| 4 | 7 | 4 | Needed for the Town rank |
| 5 | 10 | 6 | Needed for the City rank |

- **Chests** and **Barrels**: those of its plan. They add to the reserve, on top of the 27 slots of the block.

## Production

### The reserve

The block holds 27 slots, like a chest, plus the chests and barrels of its building once it is built.

- **Meals**: when no [Refectory](refectory.md) serves meals and no [Tavern](tavern.md) is open, or when they have run
    out of food, hungry inhabitants eat here. They take the first healthy food, raw food included, and never eat rotten
    flesh, raw chicken, spider eyes and other unsafe food.
- **Deliveries**: until a [Refectory](refectory.md) serves meals, the [Couriers](../jobs/courier.md) keep 3 healthy
    foods per inhabitant here. After that, they stop, and what is left is a fallback. A [Tavern](tavern.md) alone does not
    replace the reserve, because it closes at night.
- **Your access**: open it from the **Reserve** page of the window, within 8 blocks of the Town Hall. The block does
    not open like a chest; the chests of its building do.

### The management window

Right-click the Town Hall to open the village's window. Only members can open it; a visitor reads the village's public
information in the chat instead.

- **Overview**: ruler, rank, founding day, population, beds, posts, arrivals, births, food in the reserve, and the
    number of buildings in service or under works.
- **Building**: the Town Hall's own building: order it, upgrade it, repair it.
- **Inhabitants**: every inhabitant with their job, home, hunger and activity. Click one to see their details.
- **Buildings**: every building with its type, level, state and position. Click one to see its details.
- **Construction sites**: every site in progress, with its materials. A site can be cancelled from here.
- **Map**: a map of the village, from the Village rank.
- **Reserve**: the reserve's 27 slots and your inventory.
- **Charter**: the village's rank, its bonuses, and the conditions of the next rank.
- **Census**: population, jobs, births, arrivals, deaths and departures. From Town Hall level 2.
- **Activity**: what the whole village has done. From Town Hall level 3. See
    [Village and ranks](../guides/village-and-ranks.md).
- **Settings**: the village's settings, and "Dissolve the village".

### Village settings

- **Window theme**: medieval (default) or classic.
- **Job assignment**: "Automatic" or "Chosen by the player". See [Jobs and mastery](../guides/jobs-and-mastery.md).
- **Brought first**: when a building asks for any axe or any pickaxe, Couriers bring "The cheapest" (default) or
    "The most valuable".
- **Fill block**: what the [Builder](../jobs/builder.md) places where plans need a block of any kind: Dirt (default),
    Grass Block or Stone.

## Good to know

- **Unbreakable**: nobody can break the Town Hall, not even its ruler, an operator or an explosion.
- **Dissolving the village**: only the ruler can, with "Dissolve the village" on the **Settings** page, within 8 blocks
    of the Town Hall. Its buildings stay in the world but no longer belong to it, its inhabitants are left without a
    village, and the reserve drops on the ground. There is no way back.
- **Reserved space**: from the founding, the space of its future building, mostly in front of its face, is reserved.
    Nothing else can be built there, and no work zone can cover it.
- **Settlers need food**: no settler arrives unless there is something to eat in the reserve or at a
    [Refectory](refectory.md).
