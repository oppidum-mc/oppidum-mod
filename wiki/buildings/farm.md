---
type: building
id: farm
name: Farm
aliases: [barn, fields, field, crops, wheat, pumpkins, sweet berries, dovecote, irrigation basin, manured soil, pigeon manure]
category: Agriculture
status: available
max_level: 5
jobs: [farmer]
unlock: A finished Builder's Hut in the village.
summary: A barn with up to three fields around it, each with the crop you choose. Its Farmer tills, plants, harvests and replants.
source_commit: a076ca4
---

## Overview

The Farm grows the village's wheat, carrots, potatoes, beetroots, pumpkins and sweet berries. Its building, the barn,
gets up to three **fields** around it, built one by one from its window, each with the crop you choose. Its worker, the
[Farmer](../jobs/farmer.md), tills, plants, harvests and replants.

A Farm is one of the conditions of the Village rank. See [Village and ranks](../guides/village-and-ranks.md).

## How to get it

1. Craft the **Farm** block, with any hoe and planks of any wood:

    ![Farm recipe](../assets/recipes/farm_block.png)

    ```text
      -    |     Hoe     |   -
    Planks | Wheat seeds | Planks
    Planks |    Planks   | Planks
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Farm.
3. Place its outline and confirm. Blue outlines show the space of its three fields, on each side of the barn: it is
    reserved from the start, and must be inside the village zone. The [Builder](../jobs/builder.md) constructs the
    barn.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Farm's window
(right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are upgrading
to.

## Workers

One [Farmer](../jobs/farmer.md), at every level.

## Levels

| Level | Fields | Fields up to | Chests | Barrels |
|---|---|---|---|---|
| 1 | 1 | Level 1 | 1 | 1 |
| 2 | 2 | Level 2: irrigation basin | 1 | 3 |
| 3 | 3 | Level 3: manured soil | 1 | 3 |
| 4 | 3 | Level 4: dovecote | 2 | 3 |
| 5 | 3 | Level 5: walled garden | 2 | 3 |

- **Fields**: how many fields the Farm allows.
- **Fields up to**: a field never goes above the level of its Farm.

## Production

### Fields

The **Fields** page shows the three sides of the barn, seen from its door: "On the left", "On the right" and "Behind".

- **Build a field**: on a free side, once the Farm is finished and not under works. The field is a construction site
    like any other: the [Builder](../jobs/builder.md) builds it, with its materials. Fields are not in the building
    catalog: they are only built from here.
- **Crop**: each click goes to the next one: none, wheat, carrots, potatoes, beetroots, pumpkins, sweet berries. A new
    field has none. Without a crop, the Farmer only harvests what ripens there. A new crop replaces the old one at its
    next harvest.
- **Upgrade** and **Demolish the field**: also from here only.

A field is 9 × 9 blocks of soil with water in the middle, fenced, with a gate facing the barn: 80 plots. The barn
itself has none.

### Pumpkins and sweet berries

These two grow differently: in 4 rows of 7 plants, 28 in all, with paths between the rows, and the plants stay in place
after a harvest.

- **Pumpkins** grow on the path, next to their stem. The Farmer picks them and leaves the stem.
- **Sweet berries** are picked from the bush, 2 or 3 at a time. The bushes grow on the bare soil, without tilling, and
    inhabitants never walk through them.
- **The first ones come from you**: the Farm needs 28 pumpkin seeds or 28 sweet berries for a whole field. Put them in
    the [Warehouse](warehouse.md) or in the Farm's chests. A pumpkin gives 4 seeds at a crafting table; the Farmer never
    does it for you.

### What each field level adds

- **Level 2, Irrigation Basin**: a stone basin replaces the water source in the middle. The field's crops grow 1.5
    times faster.
- **Level 3, Manured Soil**: the field's soil becomes Manured Soil. Each time the Farmer harvests a plant, they get one
    more crop, pumpkins and sweet berries included. The soil changes under the crops, which drop; the Farmer replants.
- **Level 4, Dovecote**: a dovecote in the corner opposite the gate. The Farmer feeds it seeds and it yields Pigeon
    Manure. With 40, the Farmer manures the field, which grows twice as fast for 10 minutes.
- **Level 5, walled garden**: stone walls replace the fence, and the field replants itself. The Farmer only harvests,
    and needs no more seeds for it.

### What it makes

Wheat and wheat seeds, carrots, potatoes (and poisonous potatoes), beetroots and beetroot seeds, pumpkins and sweet
berries. The harvest goes to the [Warehouse](warehouse.md) with the [Couriers](../jobs/courier.md), beyond the minimum
stock set on the **Storage** page. Wheat, pumpkins and sweet berries feed the [Bakery](bakery.md); the rest feeds the
village.

### Settings

"Bone meal on crops", off by default. When on, the Farmer uses bone meal on the growing crops when they have nothing
else to do, and the Farm asks the [Warehouse](warehouse.md) for 16.

## Good to know

- **The blocks of the fields**: you can craft them too.
    - **Irrigation Basin**: it waters farmland like a water source, but its water cannot be taken with a bucket and
      does not flow.

        ![Irrigation Basin recipe](../assets/recipes/irrigation_basin.png)

        ```text
        Stone bricks |      -       | Stone bricks
        Stone bricks |      -       | Stone bricks
        Stone bricks | Stone bricks | Stone bricks
        ```

    - **Manured Soil**, 8 at a time: it counts as dirt. Only the Farmer gets the extra harvest, not a player. The
      [Compost Yard](compost-yard.md) makes it for the fields' sites.

        ![Manured Soil recipe](../assets/recipes/manured_soil.png)

        ```text
        Dirt |    Dirt   | Dirt
        Dirt | Bone meal | Dirt
        Dirt |    Dirt   | Dirt
        ```

        ![Manured Farmland](../assets/items/manured_farmland.png) A hoe turns it into Manured Farmland.

    - **Dovecote**: it keeps up to 16 seeds (wheat or beetroot) and 64 Pigeon Manure. Right-click it with seeds to add
      some, or empty-handed to see what it holds.

        ![Dovecote recipe](../assets/recipes/dovecote.png)

        ```text
        Planks |   Planks  | Planks
        Planks | Hay block | Planks
        Planks |   Planks  | Planks
        ```

- **A Farm with fields cannot be moved.** Demolishing the Farm demolishes its fields too.
- **Fields stay in good shape** with tilled soil and crops on their plots: the [Builder](../jobs/builder.md) never pulls
    up crops when repairing them.
- **Crops on other soils**: a plot of podzol, mud, moss or other soil that takes no crop gets no seeds.
