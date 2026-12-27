// The Items page: the list, its filters, and the recipes of each item. Its data is items.json (tools/items_page.py).
(async () => {
  const page = document.getElementById("items-page");
  const { assets, root } = page.dataset;
  const STATIONS = {
    crafting: "Crafting table", stonecutting: "Stonecutter", smelting: "Furnace", blasting: "Blast furnace",
    smoking: "Smoker", campfire: "Campfire", smithing: "Smithing table", axe: "With an axe, on the placed block",
  };
  const ICON = 32;

  const make = (tag, className, ...children) => {
    const element = document.createElement(tag);
    if (className) element.className = className;
    element.append(...children);
    return element;
  };
  const link = (path, text) => Object.assign(make("a", "", text), { href: root + path });
  const plain = text => text.toLowerCase().replace(/[^0-9a-z]+/g, " ").trim();

  let data;
  try {
    const response = await fetch(assets + "items.json");
    if (!response.ok) throw new Error(response.status);
    data = await response.json();
  } catch {
    page.append(make("p", "", "The list could not be loaded. Reload the page to try again."));
    return;
  }

  const recipesOf = new Map();
  for (const [result, count, stations, slots, village] of data.recipes) {
    if (!recipesOf.has(result)) recipesOf.set(result, []);
    recipesOf.get(result).push({ result, count, stations, slots, village });
  }
  const items = data.items.map(([id, name, icon], number) => {
    const [job, level, known] = data.makers[number] ?? [];
    return { number, id, name, icon, mod: id.startsWith("oppidum:"), place: data.workplaces[job], level, known,
             words: ` ${plain(name)} ${plain(id.replace("oppidum:", ""))}` };
  });
  const byId = new Map(items.map(item => [item.id, item]));

  function icon(item) {
    const element = make("span", "items-icon");
    if (item.icon >= 0) {
      const x = item.icon % data.columns * ICON, y = Math.floor(item.icon / data.columns) * ICON;
      element.style.background = `url("${assets}icons.webp") -${x}px -${y}px`;
    }
    return element;
  }

  // A slot that accepts several items shows them in turn, as the game does.
  const turning = new Set();
  setInterval(() => {
    for (const slot of turning) {
      if (!slot.element.isConnected) turning.delete(slot);
      else if (!slot.element.matches(":hover, :focus")) slot.show(slot.shown + 1);
    }
  }, 1500);

  function slotOf(choice) {
    if (choice < 0) return make("span", "items-slot");
    const accepted = data.choices[choice].map(number => items[number]);
    const element = Object.assign(make("button", "items-slot"), { type: "button" });
    const slot = { element, shown: 0, show(index) {
      slot.shown = index % accepted.length;
      const item = accepted[slot.shown];
      element.replaceChildren(icon(item));
      element.title = item.name;
      element.setAttribute("aria-label", item.name);
    } };
    slot.show(0);
    element.addEventListener("click", () => { location.hash = accepted[slot.shown].id; });
    if (accepted.length > 1 && !matchMedia("(prefers-reduced-motion: reduce)").matches) turning.add(slot);
    return element;
  }

  // The ingredients in words: "6 × Oak Planks", or the first ones of a long list.
  function needs(slots) {
    const counts = new Map();
    for (const choice of slots) if (choice >= 0) counts.set(choice, (counts.get(choice) ?? 0) + 1);
    return make("ul", "items-needs", ...[...counts].map(([choice, count]) => {
      const names = data.choices[choice].map(number => items[number].name);
      const text = names.length > 4 ? `${names.slice(0, 3).join(", ")} or ${names.length - 3} others` : names.join(" or ");
      return make("li", "", `${count} × ${text}`);
    }));
  }

  function recipeCard(item, recipe) {
    const card = make("div", "items-recipe" + (recipe.village ? " items-recipe--village" : ""),
      make("div", "items-recipe__title", recipe.stations.map(station => STATIONS[station]).join(", ")));
    if (item.place) {
      card.append(make("div", "items-recipe__note",
        recipe.village ? `Used by the ${item.place.job_name}` : "Not used by the village"));
    }
    const result = make("span", "items-slot", icon(item));
    result.title = item.name;
    if (recipe.count > 1) result.append(make("span", "items-slot__count", String(recipe.count)));
    card.append(make("div", "items-recipe__row",
      make("div", "items-grid" + (recipe.slots.length === 1 ? " items-grid--1" : ""), ...recipe.slots.map(slotOf)),
      make("span", "items-arrow", "→"), result), needs(recipe.slots));
    return card;
  }

  function fill(item, body) {
    const recipes = recipesOf.get(item.number) ?? [];
    const made = make("p");
    if (item.place) {
      made.append("Made in the village by the ", link(`jobs/${item.place.job}/`, item.place.job_name), " of the ",
        link(`buildings/${item.place.building}/`, item.place.building_name), `, from level ${item.level}`,
        item.known ? "." : ", once the recipe is worked out.");
    } else {
      made.append(recipes.length ? "No workshop of the village makes it: craft it yourself."
        : "No recipe, and no workshop of the village makes it.");
    }
    body.replaceChildren(made, make("div", "items-recipes", ...recipes.map(recipe => recipeCard(item, recipe))));
  }

  for (const item of items) {
    const body = make("div", "items-body");
    item.row = make("details", "",
      make("summary", "", icon(item), make("span", "items-name", item.name),
        make("span", "items-maker", item.place?.building_name ?? ""),
        make("span", "items-origin" + (item.mod ? " items-origin--mod" : ""), item.mod ? "Oppidum" : "Minecraft")),
      body);
    item.row.addEventListener("toggle", () => {
      if (item.row.open) fill(item, body);
      else body.replaceChildren();
    });
  }

  const search = Object.assign(make("input"), { type: "search", placeholder: "Oak door, roof…", autocomplete: "off" });
  const select = options => make("select", "", ...options.map(([value, text]) => new Option(text, value)));
  const origin = select([["", "All"], ["minecraft", "Minecraft"], ["oppidum", "Oppidum"]]);
  const places = Object.values(data.workplaces).sort((a, b) => a.building_name.localeCompare(b.building_name));
  const maker = select([["", "All"], ["any", "Any workshop"], ["none", "No workshop"],
    ...places.map(place => [place.building, `${place.building_name} (${place.job_name})`])]);
  const count = make("p", "items-count");
  count.setAttribute("role", "status");

  function filter() {
    const words = plain(search.value).split(" ").filter(Boolean);
    let shown = 0;
    for (const item of items) {
      const fits = words.every(word => item.words.includes(" " + word))
        && (!origin.value || (origin.value === "oppidum") === item.mod)
        && (!maker.value || (maker.value === "any" ? item.place : maker.value === "none" ? !item.place
          : item.place?.building === maker.value));
      item.row.hidden = !fits;
      shown += fits ? 1 : 0;
    }
    count.textContent = shown === 0 ? "No item matches these filters." : shown === 1 ? "1 item" : `${shown} items`;
  }

  // items/#oak_door opens an item: the address to share, and what a click on an ingredient does.
  function openLinked() {
    const item = byId.get(decodeURIComponent(location.hash.slice(1)));
    if (!item) return;
    if (item.row.hidden) {
      search.value = origin.value = maker.value = "";
      filter();
    }
    item.row.open = true;
    item.row.querySelector("summary").focus({ preventScroll: true });
    item.row.scrollIntoView({ block: "center" });
  }

  for (const control of [search, origin, maker]) control.addEventListener("input", filter);
  page.replaceChildren(
    make("div", "items-filters", make("label", "", "Name", search), make("label", "", "Origin", origin),
      make("label", "", "Made by", maker)),
    count, make("div", "items-list", ...items.map(item => item.row)));
  filter();
  openLinked();
  addEventListener("hashchange", openLinked);
})();
