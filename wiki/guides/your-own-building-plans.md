---
type: guide
id: your-own-building-plans
name: Your own building plans
aliases: [install a plan, import a plan, add a plan, download a plan, custom plans, custom plan, custom buildings, building plan, plan creation, share a plan, litematic, surveyor's line]
category: General
status: available
summary: How to install a building plan another player gave you, and how to design, save and share your own.
source_commit: 8062d74
---

## Overview

Every building of the village is built from a **plan**, one per level. You can make your own: build a [Forge](../buildings/forge.md) the
way you like it, save it as a plan, and it joins the building catalog, next to the mod's Forge. The
[Blacksmith](../jobs/blacksmith.md) works in it just as well, as long as the plan holds the blocks the job uses:
[Blocks for each building](blocks-for-each-building.md) lists them, level by level.

Plans are made in your own singleplayer world, in Creative mode, or [with Litematica](#with-litematica). They can then be used in all your worlds, given to other
players and installed on a server.

You only want to use a plan you downloaded? Read [Installing a plan](#installing-a-plan): the rest of the page is for
those who make them.

## Installing a plan

A plan is a `.litematic` file. A building with several levels has one file per level: take them all. You do not need the
Litematica mod.

1. **Open your game folder**, the one that holds `mods` and `saves`. In Minecraft, *Options > Resource Packs > Open Pack
    Folder* opens a folder inside it: go up one level.
2. **Open the folder `oppidum`, then `plans`.** If they do not exist yet, create them.
3. **Put the files in the folder of their category**, which you create if it is missing: `building`, `agriculture`,
    `industry`, `military`, `misc`, `decoration` or `other`. The author of the plan should tell you which one. For
    example:

    ```text
    oppidum/plans/industry/dwarven_forge.litematic
    oppidum/plans/industry/dwarven_forge_level_2.litematic
    ```

4. **Load them**: leave your world and open it again. If commands are allowed in your world, `/reload` is enough.
5. **Order the building**: right-click with the **Building Stick**. The plan is in the catalog, under the name its author
    gave it. As for any building, you need its block in your inventory: see [Construction](construction.md).

The plan is then available in all your worlds.

**On a server**, the administrator does the same in the folder of the server, then restarts it or runs `/reload`. The
players have nothing to install, and a plan in a player's own folder does nothing there.

### The plan is not in the catalog

- **The file name**: only lowercase letters, digits, `_`, `-` and `.`. A file with a space, a capital letter or an accent
    is ignored.
- **The file type**: it must end in `.litematic`. Extract it first if you downloaded a `.zip`.
- **Level 1 is missing**: the catalog only shows level 1. The other levels are upgrades.
- **The folder**: check that it is the game folder you really play with. Many launchers have one per profile.

A plan in the catalog but greyed out is installed: the catalog says what is missing to order it.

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
- **Medieval blocks**: the mod has its own roofs, timber framing, arches and furniture: see
    [Building blocks](building-blocks.md).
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

## With Litematica

If you already use the Litematica mod, you do not have to go through `/oppidum plan create`: Oppidum reads the
`.litematic` files it saves. Oppidum must be installed while you build, for the building's block and the Fill Blocks.

The [rules of a plan](#the-rules-of-a-plan) are the same, but **the game does not check them for you**, and you do by hand
what the "New Building Plan" window does:

- **Name**: the name saved inside the schematic, not the file name, is the name of the building. Give **exactly the same
    name to all its levels**, or the game takes them for different buildings and cannot upgrade one to the next. It must
    also differ from the names of the mod's buildings: "Dwarven Forge", not "Forge".
- **Level**: it is the end of the file name: `dwarven_forge.litematic` for level 1, then
    `dwarven_forge_level_2.litematic`, up to 5. Use lowercase letters, without spaces.
- **Category**: it is the folder where you put the file, such as `industry`.
- **Building's block**: exactly one, at the same place at every level.

Then put the files in the `oppidum/plans` folder, as in [Installing a plan](#installing-a-plan).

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

- **To share a building**, give the files of all its levels, say which category folder they go in, and send players to
    [Installing a plan](#installing-a-plan).
- **In a data pack**, they go in `data/<your pack>/oppidum/plans/<category>/`.

Do not rename the files: lowercase letters, digits and `_` only, and the end of the name gives the level. Do not remove
the files of a building that stands in a village either: the game would no longer find its plan.

## Good to know

- **Not possible**: your own [Town Hall](../buildings/town-hall.md), [Barracks](../buildings/barracks.md), fields or
    pens. A Farm of your own cannot have fields around it, nor a Ranch of your own pens: keep the mod's
    [Farm](../buildings/farm.md) and [Ranch](../buildings/ranch.md).
- **Not a variant**: a plan of your own does not join the designs of the mod's building, under **◀ Variant ▶**. It has
    its own line in the catalog.
- **Walls**: only the mod's [Wall and Gate](../buildings/wall-and-gate.md) counts for the rank of the village.
- **Blocks from other mods**: a player who does not have the mod gets the plan without these blocks.
- **A set with its own style**, such as Japanese or Far West: a plan of your own cannot be given a style. Put it in the
    names instead: "Japanese Forge", "Japanese Bakery". They appear in the catalog next to the mod's buildings.
