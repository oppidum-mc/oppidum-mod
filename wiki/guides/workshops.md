---
type: guide
id: workshops
name: Workshops
aliases: [workshop, crafting, craftsman, artisan, recipes, recipe discovery, families, fuel, quality, good work, masterwork, masterpiece]
category: General
status: available
summary: How workshops decide what to make, how their craftsmen work out new recipes, how they choose their fuel, and the quality of the pieces they make.
source_commit: 8062d74
---

## Overview

Workshops are the buildings whose worker makes things: the [Sawmill](../buildings/sawmill.md), the
[Stonemason's Workshop](../buildings/stonemasons-workshop.md), the [Bakery](../buildings/bakery.md), the
[Refectory](../buildings/refectory.md), the [Smeltery](../buildings/smeltery.md), the [Forge](../buildings/forge.md) and
the [Compost Yard](../buildings/compost-yard.md). The [Infirmary](../buildings/infirmary.md) is one too: its
[Nurse](../jobs/nurse.md) makes remedies between two rounds of the patients. Each one works its own material, and an
item is only ever made by one kind of workshop: doors come from the Sawmill only.

They all follow the same rules, given here. What each one makes is on its own page.

## Only what is missing

A workshop never makes things for nothing. It makes what the village is missing and it knows how to make, when neither
the [Warehouses](../buildings/warehouse.md), nor the deliveries on the way, nor what it has already made cover it. In
order of urgency:

1. the **construction sites** of the [Builder's Huts](../buildings/builders-hut.md);
2. the **supplies** of the jobs, such as the Mine's slabs, ladders and fences;
3. the **minimum stock** of the other buildings, set on their **Storage** page;
4. its **own stock to keep**, on its own **Storage** page. The Infirmary's is set from the start, and it only makes
    remedies the village has the ingredients for.

It also makes the tools, weapons and armor that equip a worker, and the ingredients other workshops ask for. What two
workshops of the same kind already have counts too: two Sawmills do not make the same thing twice.

A workshop without its worker makes nothing, and asks for nothing. What it has already made is still delivered.

### Chains between workshops

A request can go through several workshops. Example: the Miner has no pickaxe, and the Warehouse has neither iron
ingots nor sticks. The Forge chooses an iron pickaxe and asks for 3 ingots and 2 sticks; the Sawmill makes the sticks,
the Smeltery the ingots; a [Courier](../jobs/courier.md) carries them to the Forge, which makes the pickaxe, and a
Courier carries it to the Mine.

The **Deliveries** page of the [Couriers' Relay](../buildings/couriers-relay.md) shows these routes: "Warehouse →
Sawmill → Builder's Hut".

### Using up what is there first

For each ingredient, the workshop uses what it has, then what the Warehouses have, then what its worker can make, and
only then the raw material: planks from the Warehouse come before logs to saw. Each request asks for 64 of a thing at
most.

The worker never starts a piece they could not finish: they wait for the Courier and say so. They take at most 16 of
each ingredient at a time, and make the intermediate pieces themselves (door ← planks ← logs).

### Any pickaxe, any sword

When a worker needs "any pickaxe" or a weapon, a fitting piece that already exists is brought, even a stone pickaxe from
the Warehouse. Otherwise the village chooses one among those its workshops can make: the cheapest, or the most valuable,
depending on "Brought first" on the **Settings** page of the [Town Hall](../buildings/town-hall.md). Never a gold piece
if there is another choice. A weapon is a sword.

## Recipes

### Families

Recipes come in **families**, such as "the doors", for every kind of wood. Each family is unlocked by a level of the
building. The basic families are known from the start; the master craftsman works out the others while working.

**Every 64 pieces** made since the last discovery, intermediate pieces included, the next family unlocked and not yet
known is worked out, and every member is told ("... has worked out a new recipe, ...: the bakery can now make it."). At
the [Forge](../buildings/forge.md), it takes 16 pieces. The [Infirmary](../buildings/infirmary.md) has nothing to work
out: it knows all the remedies of its level.

- **The knowledge belongs to the village**, job by job: it stays if the craftsman changes job or disappears.
- **Treatises** from the [Library](../buildings/library.md) each add a quarter of the way to the next family: 16 pieces,
    or 4 at the Forge.

### The Recipes page

Each workshop's window has a **Recipes** page: "What this building can make". One line per recipe, whose icon and
name cycle through the materials each second (the doors of every wood). A family of several groups has a header line,
with its lines below.

Each line shows its state: **Known**, **Lv. N** (unlocked at building level N) or **Undiscovered**, and the progress
towards the next family ("23/64"). Click a line to see its recipe drawn on the right, and the station it is made at:
crafting table, stonecutter, furnace, anvil…

The **Wax Tablet** shows these pages for the whole village.

### Which recipes

Workshops use Minecraft's recipes, and each one makes every Minecraft recipe made only of its material: wood for the
Sawmill, stone for the Stonemason's Workshop, metal for the Smeltery and the Forge, and so on. The Sawmill, the
Stonemason's Workshop and the Forge also make most of the mod's [building blocks](building-blocks.md). The stonecutter's
recipe comes first when there is one; otherwise the crafting table's. When an item has several recipes, the worker
prefers the one whose ingredients the workshop or the Warehouses have. At the crafting table, they can use them all to
make enough: Fruit Tarts with the village's apples, then others with its sweet berries.

## Fuel

Every workshop that cooks (furnaces, smokers, blast furnaces) has a **Fuel** page with two fuels: **Coal or charcoal**
and **Logs (fuel)**. Click one to allow it (✔) or not (✘); ▲ moves it up. Under each, what the building and the
Warehouses have.

The workshop asks for and burns the first allowed fuel that it or the Warehouses have. By default, coal first, then
logs. The last allowed fuel cannot be unchecked. Fuel already in a furnace burns, even if no longer allowed.

One piece of coal cooks 8 items; one log, 1.5.

## Quality

Tools, swords, Mage Staffs, armor and shields made by the village's craftsmen have a **quality**. Only two workshops
make such pieces: the [Forge](../buildings/forge.md), and the [Sawmill](../buildings/sawmill.md) for wooden tools and
swords. Anything else is Common, whether you craft it, find it, trade for it or a monster drops it.

| Quality | Durability | Tool speed | Weapon damage, armor protection |
|---|---|---|---|
| Common | - | - | - |
| Good Work | +25% | +10% | +5% |
| Excellent Work | +50% | +20% | +10% |
| Masterwork | +100% | +30% | +15% |
| Masterpiece | +200% | +50% | +25% |

- Tool speed only counts where the tool is already faster than the hand: a pickaxe on stone, not on planks.
- Damage and protection are a percentage of what the item adds: a Masterpiece diamond sword deals 8.5 instead of 7.
- A Mage Staff's quality strengthens the Mage's spells by the same percentage.
- The quality also limits how many enchantments a worker accepts on the piece: see
    [Jobs and mastery](jobs-and-mastery.md).

### How a piece gets its quality

Each piece has a chance to rise one quality: 10%, plus 0.2% per point of the craftsman's Dexterity and 2% per level of
mastery, rolled again as long as it succeeds. The workshop's level caps it:

| Workshop level | Best quality |
|---|---|
| 1 | Common |
| 2 | Good Work |
| 3 | Excellent Work |
| 4 | Masterwork |
| 5 | Masterpiece |

At a level 5 workshop, a beginner (Dexterity 10, no mastery) makes 88% Common pieces, 11% Good Work and 1% Excellent
Work. A master (Dexterity 100, mastery 10) makes 50% Common, 25% Good Work, 12% Excellent Work, 6% Masterwork and 6%
Masterpieces.

## Extra pieces

At the Sawmill, the Stonemason's Workshop, the Bakery, the Refectory, the Smeltery, the Forge, the Compost Yard and the
Infirmary, each item made at the worker's station has a chance of one extra piece: from 0% to 20% depending on the
worker's Dexterity. Never for an item that does not stack (soup, tool, weapon, armor), and not for what cooks in a
furnace, smoker or blast furnace. A full outfit adds 10% more for the Sawyer, the Stonemason and the Baker.
