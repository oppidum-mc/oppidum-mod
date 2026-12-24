---
type: job
id: nurse
name: Nurse
aliases: [doctor, healer, medic, physician]
category: Building
status: available
building: infirmary
summary: The Infirmary's worker. Goes from bed to bed caring for the sick, gives them remedies and makes more between two rounds.
source_commit: d195022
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
- **The remedy**: if the patient has not had the remedy for their sickness yet and the Infirmary has one, the Nurse takes
    it from the chest first, holds it during the care and gives it at the end. Otherwise they care for the patient
    without it, and look again at the next visit.
- **Making remedies**: patients come first. After each full round of the beds, they make remedies for 30 seconds, at the
    Infirmary's block. Without patients, they go on until one arrives. An interrupted piece is finished later.
- **With nothing else to do**: they put away in the Infirmary's chests what they picked up, then wait near the block and
    check the beds every 2 seconds.
- **At night**, they sleep.

### Healing

The number of visits does not change the healing. Two things do:

- **The remedy**, once per sickness: the rest of the healing is a quarter shorter.
- **The Nurse's Intelligence**: during their working hours, the healing time of the Infirmary's level is multiplied by
    ×1.2 at Intelligence 1, ×1 around 50, down to ×0.8 at Intelligence 100.

### Mastery

Each visit to a bedside and each remedy made earns one point of mastery.
[Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed for each level and what they bring.

## Tools and supplies

No tool.

- **Ingredients of the remedies**: white wool, honey bottles, sweet berries, glass bottles, charcoal, bowls, beetroots,
    dandelions and eggs, depending on the Infirmary's level. The [Couriers](courier.md) bring what the village has. The
    [Infirmary](../buildings/infirmary.md) page gives the recipes, and what you must supply yourself.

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
