---
type: guide
id: installation
name: Installation
aliases: [install, setup, download, requirements, fabric, server setup, config, world options, in-game wiki, about oppidum, options]
category: General
status: available
summary: How to install Oppidum for singleplayer or on a server, the options of each world, the in-game wiki and the game's Oppidum options.
source_commit: a076ca4
---

## Overview

Oppidum is a Fabric mod for Minecraft **1.21.1**, Java Edition. The same file goes in the game and on the server. To join
a server that runs Oppidum, every player needs the mod too.

Oppidum is still in development: the download will be available with the first release.

## What you need

- **Minecraft: Java Edition 1.21.1**.
- **Fabric Loader** 0.20.1 or newer: [for the game](https://fabricmc.net/use/installer/) or
    [for a server](https://fabricmc.net/use/server/).
- **[Fabric API](https://modrinth.com/mod/fabric-api)** for Minecraft 1.21.1.
- **Oppidum**: the `.jar` file of the latest version, from its
    [official page](https://github.com/oppidum-mc/oppidum-mod/releases).
- **Java 21**: the Minecraft launcher already comes with it. Install it yourself on a server.

No other mod is needed.

## For players

Follow these steps to play in singleplayer or to join a server.

1. Run the Fabric installer, choose Minecraft 1.21.1 and install it. It adds a Fabric profile to the Minecraft launcher.
2. Open the `mods` folder of your game, or create it if it does not exist:
    - Windows: `%appdata%\.minecraft\mods`
    - macOS: `~/Library/Application Support/minecraft/mods`
    - Linux: `~/.minecraft/mods`
3. Put the Fabric API file and the Oppidum file in it.
4. Start the game with the Fabric profile.

To check that it works, open the options: an **Oppidum** button is there. In Creative mode, the mod also has its own
**Oppidum** tab.

## On a server

1. Install a Fabric server for Minecraft 1.21.1, with Java 21.
2. Start it once, then accept the Minecraft EULA in `eula.txt`.
3. Put the Fabric API file and the Oppidum file in the server's `mods` folder.
4. Start the server again.
5. Ask every player to install Fabric, Fabric API and the same version of Oppidum.

Oppidum needs a Fabric server. It does not run on Paper, Spigot or other plugin servers.

The commands for administrators are in [Commands](commands.md).

## World options

Each world has its own options, in a file named `oppidum.json`, created the first time the world loads:

- Singleplayer: `saves/<world>/oppidum.json`, in the game folder.
- Server: `oppidum.json`, in the world folder (`world` by default).

Close the world or stop the server before you edit it: the file is read when the world loads.

- `job_assignment`: who takes the free posts of new villages. `automatic` (default) or `player`. Each village can change
    it later: see [Jobs and mastery](jobs-and-mastery.md).
- `max_watchtowers_per_village`: `0` (default) for no limit, `-1` for none, or a number.
- `max_population_per_village`: `0` (default) for no limit, `-1` for no inhabitants at all, or a number. Beyond it, nobody
    arrives and no child is born.
- `starting_zone_chunks`: the side of a new village's zone, in chunks, from `1` to `32`. `4` by default, which is 64 × 64
    blocks. Existing villages keep their zone.
- `vanilla_villages`: `true` to let Minecraft's own villages generate in new chunks. `false` by default.
- `vanilla_villagers`: `true` to let new Minecraft villagers appear. `false` by default.
- `vanilla_wandering_trader`: `true` to let the wandering trader appear. `false` by default.

## In the game

### The in-game wiki

Press **H** to open this wiki without leaving the game, even offline. The key can be changed in Minecraft's Controls,
Oppidum category ("Open the wiki").

- **Look at a building's block or at an inhabitant** and press H: the wiki opens at the page of the building, or of the
    inhabitant's job. Otherwise, it opens at the list of guides.
- **Guides**, **Buildings** and **Jobs** list the pages, and the search looks through the whole wiki.
- Links lead from page to page, and **← Back** returns to the previous one. H or Escape closes the wiki.

The pages are the same as on the website, in English, as they were when your version of the mod came out.

### About Oppidum

The "About Oppidum" window shows the version you have, the server's in multiplayer, and what is new in it, with links to
the Discord server, GitHub, the bug reports and the wiki. Open it from *Options > Oppidum*, or with `/oppidum info`.

A message in the chat links to it the first time you play, then once after each update of the mod.

### Options

*Options > Oppidum* holds your own options, the same in every world:

- **Inhabitant Icons**: the icons above the inhabitants' heads. "All" (default), "Problems Only" or "None". See
    [Inhabitants](inhabitants.md).
- **Discord status**: off by default (see "Good to know").

## Updating

1. Back up your worlds.
2. Replace the old Oppidum file in the `mods` folder with the new one. Never keep both.
3. On a server, update the server and all its players to the same version.

## Good to know

- **No Minecraft villages?** It is on purpose: by default, Minecraft's villages, villagers and wandering trader no longer
    appear. Those already in the world stay. The world options above bring them back.
- **Back up before removing the mod**: without it, Minecraft cannot load its blocks, items and inhabitants, and they are
    lost.
- **Sharper textures**: the mod comes with optional 32×32, 64×64 and 128×128 textures for its blocks. Turn one on in
    *Options > Resource Packs*.
- **No Internet connection by default**: two options, both off by default, change that. The update check asks GitHub
    for the latest version of Oppidum: GitHub sees your IP address, as with any website, and nothing else is sent. The
    Discord status only talks to the Discord app on your computer.
- **A problem?** Check the versions first: Minecraft 1.21.1, with Fabric API for that same version. If it still fails,
    [report it](https://github.com/oppidum-mc/oppidum-mod/issues/new/choose) with the `logs/latest.log` file.
