---
type: guide
id: your-own-building-plans
name: Your own building plans
aliases: [custom plans, custom plan, custom buildings, building plan, plan creation, share a plan, litematic, surveyor's line]
category: General
status: available
summary: How to design your own version of a building, save it as a plan, have your village build it, and share it with other players.
source_commit: bfb3cde
---

## Overview

Every building of the village is built from a **plan**, one per level. You can make your own: build a [Forge](../buildings/forge.md) the
way you like it, save it as a plan, and it joins the building catalog, next to the mod's Forge. The
[Blacksmith](../jobs/blacksmith.md) works in it just as well, as long as the plan holds the blocks the job uses:
[Blocks for each building](blocks-for-each-building.md) lists them, level by level.

Plans are made in your own singleplayer world, in Creative mode. They can then be used in all your worlds, given to other
players and installed on a server.

## The rules of a plan

The game checks these when you save a plan:

- **One building block**: the plan holds exactly one block such as **Forge** or **House**. It decides what the building
    is, whatever name you give it. In the **Miscellaneous** and **Decoration** categories, it is exactly one
    **Blueprint Sign** instead, and no building block.
- **Size**: 48 × 48 × 48 blocks at most.
- **A name of its own**: a plan cannot take the name and level of a plan that already exists in its category. Call your
    Forge "Dwarven Forge", for example, not "Forge".
- **Levels in order**: level 2 needs a level 1 with the same name, in the same category and with the same building block,
    and so on up to level 5.

**The game does not check the rest.** It saves a [Mine](../buildings/mine.md) without a pit or a
[Refectory](../buildings/refectory.md) without a smoker, but their workers will have nothing to work with. Check the list of [blocks for each building](blocks-for-each-building.md) before
saving.

## Building the model

Build it in the world as it should look once finished.

- **Ground**: put two layers of **Fill Block** (in the mod's Creative tab) under the whole building. They mean "any solid
    block": the [Builder](../jobs/builder.md) keeps the ground that is there and only fills the holes. The placement
    starts with these layers under the ground.
- **Empty space counts**: inside the area you select, the Builder clears everything your model leaves empty.
- **Room to work**: leave the inhabitants a way to the building's block, the chests and the workstations: doors,
    2 blocks of height, no dead end.
- **Survival blocks only**: the village must be able to get every block. Lava and fire are never placed, and cauldrons
    are built empty.
- **Only blocks are saved**: not what chests hold, nor the text of signs, nor item frames, paintings and armor stands.

### Higher levels

At every level, keep the building's block **at the same place, facing the same way**: the game lines the levels up on it.
Around it, the building can grow in any direction. The easiest way is to copy your level 1 next to it, then enlarge the
copy.

A building can only be upgraded up to the last level you made.

## Saving the plan

1. Run `/oppidum plan create`. In the "New Building Plan" window, give the name, the category, the level and, if you
    want, a description, then choose **Select Area**.
2. With the **Surveyor's Line** you receive, left-click one corner of the building, then right-click the opposite one,
    with the Fill Blocks inside. The box is green when the plan can be saved, and red when it cannot: the panel on the
    right says why.
3. Run `/oppidum plan validate`. The plan is saved and available right away.

`/oppidum plan cancel` gives up the plan in progress.

Take the same category as the mod's building, so that players find it where they expect it.

## Using it in a village

Your plan is in the catalog of the **Building Stick**, under its own name. It is ordered, built, upgraded and repaired
like any other building: see [Construction](construction.md). It counts as a building of its kind for the village: your
"Dwarven Forge" is a Forge.

Try it before sharing it: have it built in a test village, up to its last level, and watch its worker for a day.

## Sharing it

Each level is one `.litematic` file, in the game's folder:

```text
oppidum/plans/<category>/<name>.litematic
oppidum/plans/<category>/<name>_level_2.litematic
```

The category folder is `building`, `agriculture`, `industry`, `military`, `misc`, `decoration` or `other`.

- **To share a building**, give the files of all its levels, and say which folder they go in.
- **To install one**, put the files in the same folder of your own game, then restart the world or run `/reload`.
- **On a server**, only the server needs them, in the `oppidum/plans` folder of the server. Its players have nothing to
    install.
- **In a data pack**, they go in `data/<your pack>/oppidum/plans/<category>/`.

Do not rename the files: lowercase letters, digits and `_` only, and the end of the name gives the level. Do not remove
the files of a building that stands in a village either: the game would no longer find its plan.

## Good to know

- **Not possible**: your own [Town Hall](../buildings/town-hall.md), [Barracks](../buildings/barracks.md) or fields. A
    Farm of your own cannot have fields around it: keep the mod's [Farm](../buildings/farm.md).
- **Walls**: only the mod's [Wall and Gate](../buildings/wall-and-gate.md) counts for the rank of the village.
- **Blocks from other mods**: a player who does not have the mod gets the plan without these blocks.
- **Files made with Litematica** can be read too, but nothing is checked when they are loaded: the rules above are yours
    to follow.
