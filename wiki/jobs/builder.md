---
type: job
id: builder
name: Builder
aliases: [construction worker, mason builder, constructor]
category: Building
status: available
building: builders-hut
summary: The Builder's Hut's worker. Clears the ground and places every block of the village's buildings, then repairs, upgrades, demolishes and moves them.
source_commit: 8062d74
---

## Overview

The Builder works at the [Builder's Hut](../buildings/builders-hut.md), one per hut. They build every building of the
village from its plan, then repair, upgrade, demolish and move them. Their post opens as soon as their hut's
construction site does, because they build their own hut first.

With "Job assignment" set to "Automatic", the default, the nearest adult without a job takes the post. With "Chosen by
the player", you pick who takes it on the hut's **Worker** page.

## What they do

They work by day, and look for their site every 5 seconds. When they start a site, they tell the village.

- **Clearing**: every block of the site that does not match the plan is broken, from top to bottom, like a player
    would: it takes the time to mine it, with the right tool. A chest or a barrel is emptied before it is broken. What
    they clear goes into their pockets, then into the hut's chests.
- **Building**: they place the blocks from the bottom up, solid blocks first, then stairs, slabs, doors, lanterns and
    the rest, and water last. Within a layer, they finish what they can reach before moving. Each block takes its shape
    from its neighbors, as if a player had placed it.
- **Fetching materials**: when a material runs out in their pockets, they take more from the hut's chests. When it is
    nowhere, they wait at their hut until the [Couriers](courier.md) bring it.
- **Finishing**: they take down their scaffolding, tell the village the site is done, and put back what is left in
    their hut. A green light wave rises along the building at the end of a construction or an upgrade.

### Scaffolding

They use Minecraft's scaffolding, like a player. When a block is out of reach, they build a column of scaffolding, climb
it and work from the top. While building, they put it where they can reach the most blocks left to place: one column can
serve several walls. Columns stay until the end of the site, then they take them down from top to
bottom, which takes an axe. A column that stands on a block to clear is taken down first, and so are those of a
cancelled site, before the next site.

Without scaffolding, they work on blocks up to 8 blocks away, then walk to a spot from where they see the block within
16 blocks. It is slower, but the site goes on. If there is no such spot, they come back to the block later; if there is
still none, they wait at the hut and ask for scaffolding in the chat, every 5 minutes ("I need scaffolding to reach the
block at …"). Bring some, or place or break the block yourself.

### Safety

- They never place a block that would leave them no way out of the building. They do it from below or from another
    spot instead.
- They never place a block where someone stands, inhabitant, player or animal. They wait a few seconds, then come
    back to it later.
- Grass from the plans is placed as dirt, and the grass spreads over it by itself. Crops from the plans are planted
    young. Water is poured with a bucket.

### Speed

An average Builder places one block per second. Their Action speed, their mastery and their outfit make them faster or
slower: see [Jobs and mastery](../guides/jobs-and-mastery.md).

### Mastery

Each block placed earns one point of mastery. Breaking blocks earns none.

## Tools and supplies

- **Pickaxe, axe, shovel or hoe**: whatever the block to break needs, as for a player. If the hut's chests hold a
    better one, they fetch it first. Without the right tool, they wait at the hut and the hut asks the
    [Couriers](courier.md) for one. If the village has no Courier, the Builder asks you in the chat, every 5 minutes.
- **Materials**: brought by the [Couriers](courier.md) to the hut. What is missing shows on the **Construction site**
    page of the hut and on the **Deliveries** page of the [Couriers' Relay](../buildings/couriers-relay.md).
- **Scaffolding**: asked for when a site is too tall to reach from the ground. You have to bring it to the
    [Warehouse](../buildings/warehouse.md): no building makes it.

At level 1, only wooden or stone tools without enchantments will do. Higher levels allow better ones: see
[Jobs and mastery](../guides/jobs-and-mastery.md).

## Equipment

- ![Leather Cap](../assets/items/leather_cap.png) **Leather Cap**: +2% work and walking speed.

    ![Leather Cap recipe](../assets/recipes/leather_cap.png)

    ```text
     -   |    -    |  -
    Wool | Leather | Wool
     -   |    -    |  -
    ```

- ![Leather Apron](../assets/items/leather_apron.png) **Leather Apron**: +2% work and walking speed.

    ![Leather Apron recipe](../assets/recipes/leather_apron.png)

    ```text
    Wool |    -    | Wool
    Wool | Leather | Wool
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
[Warehouse](../buildings/warehouse.md): the [Couriers](courier.md) deliver them and the Builder puts them on.

## Good to know

- **The hut's level limits the sites**: a Builder never works on a site above the level of their hut, except their own
    hut.
- **One site per Builder**: to build faster, build more [Builder's Huts](../buildings/builders-hut.md).
- **A site seems stuck?** Open the **Construction site** page of the hut: a material shown in red is nowhere in the
    village. Put some in the [Warehouse](../buildings/warehouse.md), or in the hut's chests.
- **Nothing is dropped on the ground**: when their pockets and the hut's chests are full, the Builder waits at the hut
    and asks you to make room, every 5 minutes.
- **Statistics**: the job trains Strength, and half as much Action speed.
