---
type: job
id: nurse
name: Nurse
aliases: [doctor, healer, medic, physician]
category: Building
status: available
building: infirmary
summary: The Infirmary's worker. Goes from bed to bed caring for the sick, and their Intelligence shortens the healing.
source_commit: e21def0
---

## Overview

The Nurse works at the [Infirmary](../buildings/infirmary.md), one per building. Without a Nurse at work, the Infirmary
is closed and no patient goes there.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

- **The round**: by day, they go from one patient in bed to the next, in the order of the beds, then start again from
    the first. At the bedside, they turn to the patient, make a gesture of care, stay for 5 seconds (less with a better
    work speed), then go on.
- **Without patients**: they put away in the Infirmary's chests what they picked up, then wait near the block and
    check the beds every 2 seconds.
- **At night**, they sleep.

### Healing

The round itself does not change the healing. What counts is the Nurse's **Intelligence**: during their working hours,
the healing time of the Infirmary's level is multiplied by ×1.2 at Intelligence 1, ×1 around 50, down to ×0.8 at
Intelligence 100.

### Mastery

Each round at a bedside earns one point of mastery. [Jobs and mastery](../guides/jobs-and-mastery.md) gives the points
needed for each level and what they bring.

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

- **All 4 pieces**: half as many breaks, on top of the +8% work and walking speed of the four pieces.

Craft the pieces yourself at a crafting table, with wool of any color, and put them in the
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Nurse puts them on.

## Good to know

- **A sick Nurse closes the Infirmary**: the patients go home until the Nurse is well again. A second Infirmary avoids
    it.
- **Statistics**: the job trains Intelligence, and half as much Dexterity. The higher their Intelligence, the faster
    the patients heal.
