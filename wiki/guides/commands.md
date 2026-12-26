---
type: guide
id: commands
name: Commands
aliases: [command, slash commands, admin commands, operator, cheats]
category: General
status: available
summary: All the /oppidum commands, for players, for creative singleplayer and for server administrators.
source_commit: a076ca4
---

## Overview

All the mod's commands start with `/oppidum`. What you can use depends on who you are:

- **Player on a server**: only `/oppidum info`. You do not need any command to play.
- **Your own singleplayer world**: a few commands, most of them in Creative mode.
- **Operator**: all the commands of a server, with permission level 2 or higher. In singleplayer, you are an operator if
    commands (cheats) are allowed in the world.

When you open your world to LAN, your guests do not get the rights you have as its owner.

## For players

- `/oppidum info`: opens the "About Oppidum" window, with the version of the mod and what is new in it. Every player can
    use it, on any server. It is also in *Options > Oppidum*: see [Installation](installation.md).

Everything else is done in the game, without commands:

- **Order a building**: right-click with the **Building Stick**.
- **Go back to a placement in progress**: right-click with the **Building Stick** again, or press **B** ("Reopen
    placement" in the game's controls).
- **Manage the village**: right-click the [Town Hall](../buildings/town-hall.md).
- **Manage a building**: right-click its block.
- **Dissolve your village**: "Dissolve the village", on the **Settings** page of the
    [Town Hall](../buildings/town-hall.md). Only its ruler can do it.

## For operators and creative singleplayer

These commands are for operators, and for you in Creative mode in your own singleplayer world.

### Inhabitants

- `/oppidum inhabitant goto <inhabitant>`: teleports you to an inhabitant.
- `/oppidum inhabitant bring <inhabitant>`: teleports an inhabitant to you.

Give the inhabitant's name, in quotes if it has a space or an accent. If several share the name, use the identifier the
game suggests. Only inhabitants near a player can be found.

### Removing a building or a village

- `/oppidum building destroy <position>`: removes a whole building at once, whatever its state. What its chests hold
    drops on the ground. The scaffolding columns of its works go too, and are lost.
- `/oppidum village dissolve <position>`: dissolves the village whose [Town Hall](../buildings/town-hall.md) is at this
    position. Its buildings stay in the world, but its inhabitants no longer have a village. Stand near the
    [Town Hall](../buildings/town-hall.md) when you use it.

Both first say what will be removed, and do nothing until you click **[Confirm]**. There is no way back after that.

## For operators only

### Villages

- `/oppidum villages`: lists the villages of the world, with their rank, their ruler and the position of their
    [Town Hall](../buildings/town-hall.md).
- `/oppidum village link`: adds to the village you stand in the buildings of its zone that do not belong to it, such as
    those placed with `/oppidum plan paste`. A building must match its plan closely to be recognized.

### Building plans

- `/oppidum plans`: lists the building plans, with their identifier and their size.
- `/oppidum plan materials <plan>`: lists the materials of a plan.
- `/oppidum plan paste <plan> [rotation]`: places a plan at once, without a [Builder](../jobs/builder.md) or materials.
    You choose the spot first, as with the **Building Stick**.

For example, `/oppidum plan materials oppidum:industry/sawmill_level_1` lists the materials of a level 1
[Sawmill](../buildings/sawmill.md). Press Tab to see the identifiers.

## For creative singleplayer only

These commands create your own building plans: see [Your own building plans](your-own-building-plans.md). They only
work in your own singleplayer world, in Creative mode, even for operators.

1. `/oppidum plan create`: opens the "New Building Plan" window. Give the plan its name, category and level, then choose
    "Select Area".
2. With the **Surveyor's Line** you receive, left-click the first corner of the building, then right-click the second.
    The area can be up to 48 × 48 × 48 blocks.
3. `/oppidum plan validate`: checks the plan and saves it. It is available right away.

`/oppidum plan cancel` gives up the plan in progress.

To use your plans on a server, copy the files of your game's `oppidum/plans` folder to the same folder of the server, then
run `/reload`.

## Getting help with a bug

- `/oppidum debug`: gives you the **Oppidum Debug Stick**. Right-click an inhabitant, a building or the
    [Town Hall](../buildings/town-hall.md) with it to get a technical report, then click the report's title to copy it. Add
    it to your [bug report](https://github.com/oppidum-mc/oppidum-mod/issues/new/choose): it helps a lot.

This command is for operators, and for you in your own singleplayer world, in any game mode.

**On a server, other players cannot use it**: the command is refused, and so is the stick, even if someone hands them
one. Ask an operator to make the report for you.

## Good to know

- **Positions**: `<position>` is three coordinates, such as `120 64 -35`. Look at the block and press Tab to fill them
    in.
- **A command is missing or refused?** The game hides most of the commands you may not use. `/oppidum plan create` is
    always suggested, but only works in your own singleplayer world, in Creative mode.
- **Pasted buildings are only blocks**: until you run `/oppidum village link`, they belong to no village and nobody works
    there.
