---
type: building
id: ranch
name: Ranch
aliases: [sheepfold, pen, pens, livestock, animals, sheep, cows, pigs, chickens, breeding]
category: Agriculture
status: available
max_level: 5
jobs: [breeder]
unlock: A finished Builder's Hut in the village.
summary: Up to three pens of sheep, cows, pigs or chickens, one species each. Its Breeder tends them for wool, milk, meat, leather, eggs and feathers.
source_commit: 8062d74
---

## Overview

The Ranch raises **sheep** (wool, mutton), **cows** (milk, leather, beef), **pigs** (porkchops) and **chickens** (eggs,
feathers, chicken). They live in up to three **pens** around its building, built one by one from its window, each with
the species you choose. Its worker, the [Breeder](../jobs/breeder.md), takes care of them, breeds them and slaughters
the extra ones.

No animal appears by itself: bring the first pair of each pen yourself.

## How to get it

1. Craft the **Ranch** block, with a fence and a log of any wood:

    ![Ranch recipe](../assets/recipes/ranch_block.png)

    ```text
    - |   Fence   | -
    - | Hay block | -
    - |    Log    | -
    ```

2. With the block in your inventory, right-click with the **Building Stick** to open the building catalog and choose
    the Ranch.
3. Choose one of its three designs with **◀ Variant ▶** (see below), place its outline and confirm. Blue outlines show
    the space of its three pens: it is reserved from the start, and must be inside the village zone. The
    [Builder](../jobs/builder.md) constructs the building.
4. Once it is built, build a pen from its **Pens** page, choose the pen's species, and bring two animals of that species
    into it, on a lead.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Ranch's window
(right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are upgrading
to.

### Designs

Three designs, with the same storage and the same job. A Ranch keeps its design at every level.

- **Variant 1**: an aisled hall.
- **Variant 2**: a stone longhouse.
- **Variant 3**: a rotunda, with a round thatched roof.

## Workers

One [Breeder](../jobs/breeder.md), at every level. Without a Breeder, nobody tends the pens.

## Levels

| Level | Pens | Pens up to | Chests | Barrels |
|---|---|---|---|---|
| 1 | 1 | Level 1: 4 animals | 1 | 0 |
| 2 | 2 | Level 2: 6 animals | 1 | 2 |
| 3 | 3 | Level 3: 8 animals | 2 | 2 |
| 4 | 3 | Level 4: 10 animals | 3 | 2 |
| 5 | 3 | Level 5: 12 animals | 3 | 2 |

- **Pens**: how many pens the Ranch allows.
- **Pens up to**: a pen never goes above the level of its Ranch. The number is the most animals of its species a pen of
    that level holds, babies included.

The looms and beds of its plans are decoration.

## Production

### Pens

The **Pens** page shows the three sides of the Ranch, seen from its door: on the left, on the right and behind.

- **Build a pen**: on a free side, once the Ranch is finished and not under works. The pen is a construction site like
    any other: the [Builder](../jobs/builder.md) builds it, with its materials. Pens are not in the building catalog:
    they are only built from here.
- **Species**: each click goes to the next one: none, sheep, cow, pig, chicken. A new pen has none, and the Breeder does
    nothing there until you choose. Several pens can have the same species.
- **Upgrade** and **Demolish the pen**: also from here only. A pen is closed during these works.

A pen takes 11 × 11 blocks, with a gate facing the Ranch. From level 2, it has a small shelter.

Changing the species removes no animal: those of the old one stay, but nobody tends them and they no longer count. Take
them out on a lead.

### The herd

- The animals of a pen are those of its species standing in it.
- **They do not try to leave**: they ignore the gates and doors, even open ones. On a lead, they follow you out. An
    animal pushed through an open gate can still end up outside.
- **Strays are brought back**: the [Breeder](../jobs/breeder.md) fetches them with a lead, from up to 48 blocks away.
- Below the limit, the Breeder breeds a pair whenever the baby has room.
- At the limit, with more than one pair of adults, one more baby is born and an adult is slaughtered: the herd renews
    itself. A full pen gives meat, leather and feathers all the time, and more at a higher level.
- Never below a pair of adults, never a baby, and never an animal that is named, on a lead, saddled or ridden.

### What it makes

White wool, raw mutton, leather, raw beef, milk buckets, eggs, raw chicken, raw porkchops and feathers. They go to the
[Warehouse](warehouse.md) with the [Couriers](../jobs/courier.md), beyond the minimum stock set on the **Storage** page.

### Milk

The Breeder only milks for the milk the village is missing: the stock of milk buckets you set on the **Storage** page (0
by default: no milking), minus what the Ranch and the [Warehouses](warehouse.md) already have.

### Supplies

The Ranch asks the [Couriers](../jobs/courier.md) for:

- 8 wheat for each pen of sheep or cows;
- 8 vegetables for each pen of pigs: carrots, potatoes or beetroots;
- 8 seeds for each pen of chickens: wheat, beetroot, pumpkin or melon seeds;
- 16 bone meal, if it has sheep;
- one empty bucket per milk bucket to make;
- an axe and shears, if the Breeder has none;
- one lead, as soon as a pen has a species.

The [Forge](forge.md) makes buckets and shears from its level 2. **No workshop makes leads**: put one in the Ranch's
chests or in a [Warehouse](warehouse.md).

## Good to know

- **No pair, no herd**: until a pen holds two animals of its species, the [Breeder](../jobs/breeder.md) says so every
    10 minutes ("One of my pens has no pair (Sheep): bring two of them in on a lead, and I'll breed them.").
- **Four species?** A Ranch has three pens at most: build a second Ranch for the fourth.
- **Keep a pet**: name an animal with a name tag, and it is never slaughtered nor brought back.
- **A new pen starts as bare dirt**: the [Builder](../jobs/builder.md) lays dirt where the plan has grass. Sheared sheep
    only grow their wool back once the grass has spread.
- **A Ranch with pens cannot be moved.** Demolishing the Ranch demolishes its pens too.
- **Building materials**: every design uses the mod's [building blocks](../guides/building-blocks.md), such as roofs and
    crates. Some are made by no workshop: grain sacks in all three, thatch roofs in the rotunda, leaded glass panes from
    level 3.
- **Grass for the sheep**: when sheared sheep wait for their wool and their pen lacks grass, the Breeder spreads bone
    meal on bare grass blocks.
- **Eggs** are laid by the chickens on their own, as in Minecraft, and picked up by the Breeder.
