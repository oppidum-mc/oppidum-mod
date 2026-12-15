---
type: job
id: innkeeper
name: Innkeeper
aliases: [barkeeper, tavern keeper, host, bartender]
category: Building
status: available
building: tavern
summary: The Tavern's worker. Keeps the counter by day, so the Tavern is open, and greets each guest who comes to eat.
source_commit: e21def0
---

## Overview

The Innkeeper works at the [Tavern](../buildings/tavern.md), one per building. The Tavern is only open while they keep
its counter. They do not cook: the dishes come from the [Refectory](../buildings/refectory.md).

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

- **Keeping the counter**: by day, they stand at their place behind the counter, next to the Tavern's block, facing the
    room.
- **Storing**: they first put in the Tavern's chests what they carry. The [Couriers](courier.md) bring the dishes to
    those chests.
- **Greeting**: when a guest takes the first dish of their meal, the Innkeeper turns to them and waves. With several
    guests at once, each one gets their turn.
- **At night**, they sleep, and the Tavern closes.

### Mastery

Each guest greeted earns one point of mastery, once per meal. [Jobs and mastery](../guides/jobs-and-mastery.md) gives
the points needed for each level and what they bring.

## Tools and supplies

None.

## Equipment

- ![White Coif](../assets/items/white_coif.png) **White Coif**: +2% work and walking speed.

    ![White Coif recipe](../assets/recipes/white_coif.png)

    ```text
     -   |  -   |  -
    Wool | Bowl | Wool
     -   |  -   |  -
    ```

- ![White Apron](../assets/items/white_apron.png) **White Apron**: +2% work and walking speed.

    ![White Apron recipe](../assets/recipes/white_apron.png)

    ```text
    Wool |  -   | Wool
    Wool | Bowl | Wool
     -   |  -   |  -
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

- **All 4 pieces**: +10% walking speed, on top of the +8% work and walking speed of the four pieces.

Craft the pieces yourself at a crafting table, with wool of any color, and put them in the
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Innkeeper puts them on.

## Good to know

- **Away from the counter, the Tavern closes**: when the Innkeeper leaves to eat or is sick, guests eat elsewhere.
- **Full chests**: they keep what they carry and try again 5 minutes later.
- **Statistics**: the job trains Endurance, and half as much Action speed.
