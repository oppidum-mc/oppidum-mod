---
type: building
id: ranch
name: Ranch
aliases: [sheepfold, pen, livestock, animals, sheep, cows, pigs, chickens, breeding]
category: Agriculture
status: available
max_level: 5
jobs: [breeder]
unlock: A finished Builder's Hut in the village.
summary: A pen for sheep, cows, pigs and chickens. Its Breeder shears, milks, breeds and slaughters, for wool, meat, leather, eggs and feathers.
source_commit: e21def0
---

## Overview

The Ranch raises animals in the pen of its plan: **sheep** (wool, mutton), **cows** (milk, leather, beef), **pigs**
(porkchops) and **chickens** (eggs, feathers, chicken). Its worker, the [Breeder](../jobs/breeder.md), takes care of
them, breeds them and slaughters the extra ones.

No animal appears by itself: bring the first pair yourself.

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
3. Place its outline and confirm. The [Builder](../jobs/builder.md) constructs the rest.
4. Once it is built, bring two animals of the same species into the pen, on a lead.

Only level 1 is ordered this way. Higher levels are upgrades, started from the **Building** page of the Ranch's window
(right-click its block). An upgrade needs a [Builder's Hut](builders-hut.md) of at least the level you are upgrading
to.

## Workers

One [Breeder](../jobs/breeder.md), at every level. Without a Breeder, nothing happens in the pen.

## Levels

| Level | Animals of each species | Pen | Chests | Barrels |
|---|---|---|---|---|
| 1 | 3 | 36 grass blocks | 1 | 0 |
| 2 | 4 | 71 grass blocks | 1 | 2 |
| 3 | 5 | 68 grass blocks | 2 | 2 |
| 4 | 6 | 63 grass blocks | 3 | 2 |
| 5 | 8 | 91 grass blocks | 3 | 2 |

- **Animals of each species**: babies included. Sheep, cows, pigs and chickens share the pen, each species under this
    limit.
- **Pen**: the grass inside the fences of the plan. At level 5, the plan's two pens make one.

The loom and beds of its plans are decoration.

## Production

### The herd

- The Ranch's animals are those standing in the pen. An animal that leaves it is no longer counted or cared for.
- Below the limit, the [Breeder](../jobs/breeder.md) breeds a pair whenever the baby has room.
- At the limit, with more than one pair of adults, one more baby is born and an adult is slaughtered: the herd renews
    itself. A full pen gives meat, leather and feathers all the time: for each species, about one animal every 20 minutes
    at level 1, up to six at level 5.
- Never below a pair of adults, never a baby, and never an animal that is named, on a lead, saddled or ridden.

### What it makes

White wool, raw mutton, leather, raw beef, milk buckets, eggs, raw chicken, raw porkchops and feathers are listed on the
**Stock** page from the start. They go to the [Warehouse](warehouse.md) with the [Couriers](../jobs/courier.md), beyond
that minimum stock.

### Milk

The Breeder only milks for the milk the village is missing: the stock of milk buckets you set on the **Stock** page (0
by default: no milking), minus what the Ranch and the [Warehouses](warehouse.md) already have.

### Supplies

The Ranch asks the [Couriers](../jobs/courier.md) for:

- 8 wheat for sheep and 8 for cows;
- 8 vegetables for pigs: carrots, potatoes or beetroots;
- 8 seeds for chickens: wheat, beetroot, pumpkin or melon seeds;
- 16 bone meal;
- one empty bucket per milk bucket to make;
- an axe and shears, if the Breeder has none.

The [Forge](forge.md) makes buckets and shears from its level 2.

## Good to know

- **No pair, no herd**: until the pen holds two animals of one species, the [Breeder](../jobs/breeder.md) says so every
    10 minutes ("My pen has no pair of animals: bring two sheep, two cows, two pigs or two chickens into it on a lead…").
- **Keep a pet**: name an animal with a name tag, and it is never slaughtered.
- **Grass for the sheep**: when sheared sheep wait for their wool and the pen lacks grass, the Breeder spreads bone
    meal on bare grass blocks.
- **Eggs** are laid by the chickens on their own, as in Minecraft, and picked up by the Breeder.
