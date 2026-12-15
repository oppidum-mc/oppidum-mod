---
type: job
id: schoolmaster
name: Schoolmaster
aliases: [teacher, schoolteacher, master, tutor]
category: Building
status: available
building: school
summary: The School's worker. Holds class for the children, who gain Intelligence and Dexterity from each school day.
source_commit: e21def0
---

## Overview

The Schoolmaster works at the [School](../buildings/school.md), one per building. The class is only held while they are
in the School: without them, the children do not study.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post as soon as the
building is finished. With "Chosen by the player", you pick who takes it on the building's **Worker** page.

## What they do

- **Teaching**: by day, they stand at their place behind their desk, next to the School's block, facing the class.
    With at least one pupil seated, they make the gesture of a lesson now and then, with the sound of a page turned.
- **Without pupils**: they put away in the School's chests what they picked up, then wait at their place.
- **At night**, they sleep.

Their own Intelligence and Dexterity do not change what the children gain: only the School's level, and a
[Library](../buildings/library.md) in the village, do.

### Mastery

Each hour of class given, with at least one pupil seated, earns one point of mastery.
[Jobs and mastery](../guides/jobs-and-mastery.md) gives the points needed for each level and what they bring.

## Tools and supplies

None.

## Equipment

- ![Scholar's Cap](../assets/items/scholar_cap.png) **Scholar's Cap**: +2% work and walking speed.

    ![Scholar's Cap recipe](../assets/recipes/scholar_cap.png)

    ```text
     -   |    -    |  -
    Wool | Feather | Wool
     -   |    -    |  -
    ```

- ![Long Dark Robe](../assets/items/dark_robe.png) **Long Dark Robe**: +2% work and walking speed.

    ![Long Dark Robe recipe](../assets/recipes/dark_robe.png)

    ```text
    Wool |    -    | Wool
    Wool | Feather | Wool
     -   |    -    |  -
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
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Schoolmaster puts them on.

## Good to know

- **No class without them**: when the Schoolmaster leaves to eat, or is sick, the pupils get up and wander until they
    come back. A sick Schoolmaster closes the School.
- **Statistics**: the job trains Intelligence, and half as much Dexterity.
