---
type: guide
id: construction
name: Construction
aliases: [building stick, catalog, variant, variants, building designs, placement, ghost, construction site, build, upgrade, upgrades, repair, needs repair, demolish, demolition, move, relocation]
category: General
status: available
summary: How to order a building with the Building Stick, how the Builder builds it, and how to upgrade, repair, demolish or move it.
source_commit: 8062d74
---

## Overview

You never build the village's buildings yourself: you choose a building and its place, and the
[Builder](../jobs/builder.md) of the [Builder's Hut](../buildings/builders-hut.md) builds it, block by block, with
materials the [Couriers](../jobs/courier.md) bring. Everything starts with the **Building Stick**.

## The Building Stick

![Building Stick](../assets/items/building_stick.png)

The ruler receives it when founding the village. You can also craft it, with a stick and paper:

![Building Stick recipe](../assets/recipes/building_stick.png)

```text
Stick | Paper | -
  -   |   -   | -
  -   |   -   | -
```

Right-click with it, in the air or on a block, to open the **building catalog**, or to reopen a placement in progress.
The **Reopen placement** key (B by default, in Minecraft's Controls, Oppidum category) also reopens a placement.

While you hold it, you see the village borders.

## Ordering a building

### The catalog

The catalog, "Buildings to construct", lists the buildings by category: Building, Agriculture, Industry, Military,
Miscellaneous. For each one: its level 1, the block to craft, its size, and the space it will take at its maximum
level.

A building is greyed out, with the reason, when it cannot be placed now: no Builder's Hut available, its block missing
from your inventory, "Coming soon", or a rule of its own (the [Couriers' Relay](../buildings/couriers-relay.md) needs a
Warehouse, the [Watchtower](../buildings/watchtower.md) a limit). The Farm's fields and the Ranch's pens are not in the
catalog: they are built from the [Farm](../buildings/farm.md) and the [Ranch](../buildings/ranch.md).

You can add buildings made by other players to the catalog, or your own:
see [Your own building plans](your-own-building-plans.md).

### Placing the outline

Click a building: its ghost appears at your feet, green if it can be placed, red if not. The panel moves it:
**Forward**, **Back**, **Left**, **Right**, **Up**, **Down**, **Here** (back to your feet), **Rotate** (a quarter
turn), then **Confirm** or cancel. Shift + click moves it by 5 blocks.

- You can walk with the panel open. **Escape** closes the panel without erasing the ghost, so you can look around;
    right-click with the Building Stick, or press B, to resume.
- **◀ Level N / M ▶** shows the ghost of another level, placed as the upgrade will place it. Only level 1 is ordered.
- **◀ Variant 1/4 ▶**, for a building that has several designs: the ghost changes in place. The designs only differ by
    their look: same job, same levels, same equipment. For now, the [Forge](../buildings/forge.md) has four and the
    [Ranch](../buildings/ranch.md) three. A building keeps its design for good, upgrades included.
- A **blue** outline shows the space reserved for the building up to its maximum level. **Orange** warns that it will
    go beyond the village zone at its maximum level; **red** shows what it overlaps.
- The status line says in red what is wrong: "Outside the village zone", or that it overlaps another building or a
    work zone.

The building must be entirely inside the village zone (only a Watchtower may go 1 chunk beyond), and its reserved space
must not overlap another building's, the Town Hall's or a work zone.

### Confirming

On **Confirm**, the building's block is taken from your inventory and placed at its spot in the plan, and every member
reads that the construction site is open. Nothing else appears: the Builder does the rest.

A building's block is its reference point: it stays at the same place at every level. It cannot be broken by anyone.
Right-click it to open the building's window.

## The construction site

The Builder works in a strict order:

1. **Clearing**: every block in the way that is not in the plan is removed, top to bottom. Chests and barrels are
    emptied first, and nothing spills on the ground.
2. **Building**, bottom to top: solid blocks first, then the rest (stairs, slabs, doors, lanterns…), then water. Within
    a layer, the Builder first places what they can reach without moving.

Each block takes its shape from its neighbors, as if a player had placed it. Where the plan has grass, the Builder lays
dirt, and the grass spreads by itself. Lava and fire are never placed.

When the site is finished, every member is told ("... is finished!"), and a green wave of light rises along the
building's walls.

Progress and missing materials show in the building's window, on the **Buildings** and **Construction sites** pages of
the [Town Hall](../buildings/town-hall.md), and on the Builder's Hut's site page.

**Cancelling** a site, from the **Construction sites** page, removes the building from the village. The blocks already
placed stay; to have them removed too, demolish the building instead. The Builder takes down the scaffolding of a
cancelled site before starting the next one.

## Upgrades

Only level 1 is ordered. Higher levels, up to 5, are **upgrades**.

1. On the **Building** page of the building's window, the "Next level" section lists what prevents the upgrade, in
    red, and what the level brings, in green, line by line: more posts, more storage, better tools…
2. Click **Upgrade to level N**: the window closes, and the ghost of the next level appears in place, only the blocks
    that change.
3. Click **Start the work**.

An upgrade needs:

- the building in good shape, with no site in progress, and inside the border;
- a Builder's Hut of at least the level you are upgrading to;
- room for the larger building inside the zone.

During the works, the building is **closed**: beds, posts and storage. Its workers wait. When the works are over,
every member reads "The building ... has reached level N!".

An upgrade cancelled from the **Construction sites** page goes back to the old level: the Builder restores it.

## Repairs

Every 10 seconds, each building is compared with its plan. A missing, wrong or extra block makes it **Needs repair**,
and the members are told. Put the block back yourself and it is fine again.

Click **Start the repair** on the **Building** page of its window: the Builder puts back every block of the plan and
removes what was added. The building stays in use during the repair.

Some changes are tolerated: grass on dirt, flowers, tilled soil, the crops of the fields, frozen water, oxidized copper,
a chipped or damaged anvil, a gate turned by a player, and any block where the plan has a fill block.

## Demolishing

On the **Building** page: **Demolish**, then **Confirm the demolition**. The building becomes a demolition site,
closed. The Builder takes it apart exactly in reverse, top to bottom, so that nothing attached falls. Blocks are
recovered as a player would (glass breaks) and stored in the Builder's Hut; the Couriers take them to the
[Warehouse](../buildings/warehouse.md). The ground around, filler blocks and liquids stay.

**Cancel the demolition** at any time: the building stays, and needs repair.

The Town Hall can never be demolished. Some buildings have rules of their own: the Watchtower warns about lost chunks,
and a Farm's fields or a Ranch's pens are demolished with it.

## Moving

On the **Building** page: **Move**, next to **Demolish**, with the same conditions. A building with a Blueprint Sign,
a Farm with fields and a Ranch with pens cannot be moved.

1. The ghost starts at the building's place: same plan, same level, rotation allowed. The new place may overlap the old
    one. Confirm.
2. The building's block moves at once to its new place, with its contents.
3. **Dismantling**: the Builder takes the old building apart and keeps the blocks in the hut. Until then,
    **Cancel the move** brings everything back.
4. **Rebuilding**: an ordinary site at the new place. What is missing, such as broken glass, is asked for like any
    material. This step cannot be cancelled.

During the whole move, the building is closed. Its settings and work zone are kept. At the end: "The building ... has
been moved.".

## Good to know

- **One site at a time per Builder's Hut**: see the [Builder's Hut](../buildings/builders-hut.md) for how sites are
    shared.
- **Fill block**: where a plan needs a block of any kind, the Builder places the one chosen on the **Settings** page of
    the [Town Hall](../buildings/town-hall.md): Dirt (default), Grass Block or Stone.
- **Outside the border**: a building whose block ends up outside the village zone is closed until a Watchtower covers
    it again: see [Village and ranks](village-and-ranks.md).
