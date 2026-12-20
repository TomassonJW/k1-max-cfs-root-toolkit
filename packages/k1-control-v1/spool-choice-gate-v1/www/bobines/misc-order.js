// The order of four switches in Mainsail's "Divers" panel (ADR-092).
//
// Mainsail 2.18 sorts them by name, which puts "Power" in the middle of the
// three switches of chained prints. Here they only change place on screen:
// a CSS order on the rows Mainsail drew, nothing moved, nothing renamed. If
// the panel is drawn otherwise one day, it just keeps Mainsail's own order.
export const WANTED = ["Power", "Garder Le Z", "Garder Le Filament", "Sans Purge"];

const PERIOD_MS = 500;

// The place of each row: its own, except the wanted ones, which share the
// places they already hold between them, in the wanted order.
export function places(labels) {
  const held = [];
  labels.forEach((label, index) => { if (WANTED.includes(label)) held.push(index); });
  const sorted = held.slice().sort((a, b) => WANTED.indexOf(labels[a]) - WANTED.indexOf(labels[b]));
  const result = labels.map((label, index) => index);
  sorted.forEach((row, rank) => { result[row] = held[rank]; });
  return result;
}

function labelOf(row) {
  const title = row.querySelector(".v-subheader > span:not(.v-icon)");
  return title ? title.textContent.trim() : "";
}

export function arrange(root) {
  for (const panel of root.querySelectorAll(".miscellaneous-panel")) {
    const title = [...panel.querySelectorAll(".v-subheader > span")]
      .find((node) => node.textContent.trim() === WANTED[1]);
    const container = title && title.closest(".container");
    const list = container && container.parentElement && container.parentElement.parentElement;
    if (!list || list === panel || !panel.contains(list)) continue;
    const rows = [...list.children];
    const order = places(rows.map(labelOf));
    if (list.style.display !== "flex") {
      list.style.display = "flex";
      list.style.flexDirection = "column";
    }
    rows.forEach((row, index) => {
      const wanted = String(order[index]);
      if (row.style.order !== wanted) row.style.order = wanted;
    });
  }
}

export function start() {
  let warned = false;
  const turn = () => {
    try {
      arrange(document);
    } catch (error) {
      if (!warned) console.warn("K1 Control: ordre des interrupteurs indisponible", error);
      warned = true;
    }
  };
  turn();
  return setInterval(turn, PERIOD_MS);
}
