---
type: job
id: breeder
name: Breeder
aliases: [shepherd, herder, rancher, stockman, butcher]
category: Agriculture
status: available
building: ranch
summary: The Ranch's worker. Goes from pen to pen to shear, milk, breed and slaughter the animals, and brings back those that got out.
source_commit: 8062d74
---

## Overview

The Breeder works at the [Ranch](../buildings/ranch.md), one per building. They go from pen to pen, and in each one look
after the species you chose for it: sheep, cows, pigs or chickens.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

By day, every 5 seconds or as soon as a task is done, they choose, in this order of importance:

1. **Storing** a tool too good for the Ranch's level, or what no longer fits in their pockets.
2. **Picking up** what fell in a pen or within 2 blocks: wool, meat, leather, milk, eggs and feathers.
3. **Bringing back** an animal that got out of its pen, on a lead.
4. **Caring**: shearing the nearest sheep with its wool, with shears, or milking a cow when milk is needed.
5. **Slaughtering**, with an axe, beyond the pen's limit.
6. **Breeding**, while a baby has room.
7. **Bone meal**, when the sheep lack grass.
8. **Storing** in the Ranch's chests what they carry in excess.

Tasks 4 to 6 go pen by pen, in the order they were built.

### Their gestures

Like a player: they come within 2 blocks of the animal, get ready, take the right item in hand and do it. Their work
speed shortens the wait, from 1 second down to 0.25.

- **Breeding**: they feed an adult what Minecraft accepts for its species, then a second one; Minecraft brings them
    together and the baby is born. Wheat for sheep and cows, a carrot, potato or beetroot for pigs, seeds for chickens.
- **Slaughtering**: axe blows like a player's, with the axe's damage and enchantments. They prefer an animal that is
    not in love, then a sheared one, then the nearest.
- **Milking**: an empty bucket becomes a milk bucket.

An animal they cannot reach, or have chased for 30 seconds, is left alone for a minute.

### Bringing back strays

They put the animal on their lead, walk it back, wait for it when it lags behind, hold the gate open and let it go at
the far end of the pen. One animal at a time, up to 48 blocks from the pen. They stop for meals and for the night, and
resume afterwards.

They only fetch animals of the pen's species they have **already seen in the pen**. Never a wild animal, one with a
name, or one on a lead, held by you or tied to a fence. So to keep an animal of the pen outside, name it, tie it up or
take it farther away.

### Mastery

Each successful gesture earns one point of mastery: shearing, milking, breeding, slaughtering or bringing back a stray.
[Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed for each level and what they bring.

## Tools and supplies

- **Shears**: to shear the sheep.
- **Axe**: to slaughter. Each blow wears it by 2 points.
- **Empty buckets**: one per milk bucket to make.
- **Lead**: a single one, to bring back strays. They keep it and reuse it. No workshop makes leads: put one in the
    Ranch's chests or in a [Warehouse](../buildings/warehouse.md). Without it, strays stay outside.
- **Feed**: 8 wheat for each pen of sheep or cows, 8 vegetables for each pen of pigs and 8 seeds for each pen of
    chickens.
- **Bone meal**: 16, when a pen of sheep lacks grass.

When something is missing, they say nothing and do the rest: the Ranch asks the [Couriers](courier.md) for it.

At level 1, only a wooden or stone axe without enchantments will do. Higher levels allow better ones: see
[Jobs and mastery](../guides/jobs-and-mastery.md).

## Equipment

- ![Straw Hat](../assets/items/straw_hat.png) **Straw Hat**: +2% work and walking speed.

    ![Straw Hat recipe](../assets/recipes/straw_hat.png)

    ```text
     -   |   -   |  -
    Wool | Wheat | Wool
     -   |   -   |  -
    ```

- ![Peasant Tunic](../assets/items/peasant_tunic.png) **Peasant Tunic**: +2% work and walking speed.

    ![Peasant Tunic recipe](../assets/recipes/peasant_tunic.png)

    ```text
    Wool |   -   | Wool
    Wool | Wheat | Wool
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

- **All 4 pieces**: half as many breaks, on top of the +8% work and walking speed of the four pieces.

Craft the pieces yourself at a crafting table, with wool of any color, and put them in the
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Breeder puts them on.

## Good to know

- **No pen to work in**: without a pen that has a species, they say so ("I have no pen to work in: build one from the
    "Pens" page of the ranch and choose its species.").
- **Gates and doors**: they open and close the pens' gates behind them, and never close one on an animal standing in it.
- **Full chests**: they say so ("My ranch's chests are full: I can't store what my animals give anymore.").
- **Statistics**: the job trains Endurance, and half as much Action speed.
