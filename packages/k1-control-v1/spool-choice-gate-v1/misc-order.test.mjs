// node --test packages/k1-control-v1/spool-choice-gate-v1/misc-order.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import { WANTED, arrange, places } from "./www/bobines/misc-order.js";

// As Mainsail 2.18.2 drew the panel on the printer, 20 December 2026.
const DRAWN = ["Fan0", "Fan1", "Fan2", "LED", "Garder Le Filament", "Garder Le Z", "Power",
  "Sans Purge", "Hotend Fan", "Filament Sensor", "Filament Sensor 2"];
const seen = (labels) => {
  const order = places(labels);
  return labels.map((label, i) => [order[i], label]).sort((a, b) => a[0] - b[0]).map((x) => x[1]);
};

test("power, then the three switches in their order; nothing else moves", () => {
  assert.deepEqual(seen(DRAWN), ["Fan0", "Fan1", "Fan2", "LED", "Power", "Garder Le Z",
    "Garder Le Filament", "Sans Purge", "Hotend Fan", "Filament Sensor", "Filament Sensor 2"]);
  assert.deepEqual(WANTED, ["Power", "Garder Le Z", "Garder Le Filament", "Sans Purge"]);
});

test("a switch that is missing or another row between them breaks nothing", () => {
  assert.deepEqual(seen(["Garder Le Filament", "Garder Le Z", "Pump", "Sans Purge"]),
    ["Garder Le Z", "Garder Le Filament", "Pump", "Sans Purge"]);
  assert.deepEqual(seen(["LED", "Power"]), ["LED", "Power"]);
  assert.deepEqual(places([]), []);
});

// A fake of the little DOM arrange() reads.
function panel(labels) {
  const list = { style: {}, children: [], parentElement: null };
  const root = { contains: (node) => node === list };
  const titles = labels.map((label) => {
    const row = { style: {}, parentElement: list };
    const container = { parentElement: row };
    const title = { textContent: ` ${label} `, closest: () => container };
    row.querySelector = () => title;
    list.children.push(row);
    return title;
  });
  root.querySelectorAll = () => titles;
  return { list, root, document: { querySelectorAll: () => [root] } };
}

test("the rows get an order, and only what changed is written again", () => {
  const { list, document } = panel(DRAWN);
  arrange(document);
  assert.equal(list.style.display, "flex");
  assert.deepEqual(list.children.map((row) => row.style.order),
    ["0", "1", "2", "3", "6", "5", "4", "7", "8", "9", "10"]);
  let writes = 0;
  for (const row of list.children) {
    const order = row.style.order;
    Object.defineProperty(row.style, "order", { get: () => order, set: () => { writes += 1; } });
  }
  arrange(document);
  assert.equal(writes, 0);
});

test("a panel without the switches, or drawn otherwise, is left alone", () => {
  const { list, document } = panel(["LED", "Power"]);
  arrange(document);
  assert.deepEqual(list.style, {});
  arrange({ querySelectorAll: () => [] });
});
