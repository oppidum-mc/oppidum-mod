---
type: job
id: farmer
name: Farmer
aliases: [peasant, grower, crop farmer]
category: Agriculture
status: available
building: farm
summary: The Farm's worker. Tills, plants, harvests and replants the crops of its fields, and feeds the dovecotes.
source_commit: a076ca4
---

## Overview

The Farmer works at the [Farm](../buildings/farm.md), one per building. They grow the crops of its fields: wheat,
carrots, potatoes, beetroots, pumpkins and sweet berries.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

By day, they always work on the plot nearest to them, in this order of importance:

1. **Harvesting**: they break ripe crops by hand, like a player, and replant the chosen crop at once, with a seed from
    the harvest. Pumpkins and sweet berries are picked without pulling up the plant. In a walled garden (level 5 field),
    the field replants itself.
2. **Picking up**: their harvest and seeds on the ground, around the barn and its fields.
3. **Tilling**: with their hoe, they till an empty plot that has a crop chosen, when they carry its seed, and plant it
    at once. Each plot tilled wears the hoe by one point. Sweet berries need no tilling.
4. **Planting**: on an empty and well-lit plot, tilled unless it is for sweet berries. Without seeds on them, they fetch
    some from the Farm's chests.
5. **Dovecotes** (level 4 fields): they bring their spare seeds, and with 40 Pigeon Manure, they manure the field.
6. **Bone meal**, if the Farm's setting is on: on the nearest growing crop, until it is ripe. Never on a full-grown
    pumpkin stem.
7. **Storing**: they put in the Farm's chests everything they do not need.

Before tilling or planting, they clear what covers the plot, such as snow, grass or a flower. They work on plots up to 4
blocks away that they can see, never through the fence or wall of a field. They open the field's gate and close it
behind them.

### Mastery

Each harvest earns one point of mastery. [Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed for
each level and what they bring.

## Tools and supplies

- **Hoe**: needed for everything, harvest included. They take the best one from the Farm's chests and keep it. Without
    one, they wait at the Farm, and the Farm asks the [Couriers](courier.md) for one.
- **Seeds**: one per empty plot with a chosen crop, except in walled gardens. The first pumpkin seeds and sweet berries
    come from you: see the [Farm](../buildings/farm.md).
- **Bone meal**: 16, only if "Bone meal on crops" is on.

They keep on them their best hoe, the seeds they need, the seeds for the dovecotes and the bone meal. Everything else
goes to the Farm's chests.

At level 1, only a wooden or stone hoe without enchantments will do. Higher levels allow better ones: see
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
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Farmer puts them on.

## Good to know

- **Full chests**: they say so ("My farm's chests are full: I can't store my harvest anymore."), every 5 minutes,
    and try again later.
- **Changing crop**: they pull up the stems and bushes of the old crop, and plant the new one.
- **Manured soil**: on a level 3 field, each harvest by the Farmer gives one more crop. What does not fit in their
    pockets drops, and they pick it up.
- **Untouched plots**: a plot covered by something else, such as a block, is left alone.
- **Statistics**: the job trains Endurance, and half as much Action speed.
