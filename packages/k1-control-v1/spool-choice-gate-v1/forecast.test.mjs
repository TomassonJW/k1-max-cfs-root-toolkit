import test from "node:test";
import assert from "node:assert/strict";
import { comingShare, currentSlots, forecast, forecastNotes, plannedFilaments, refillOf, relaysOf, totalsText }
  from "./www/bobines/forecast.js";

const near = (got, want, slack = 0.2) => assert.ok(Math.abs(got - want) <= slack, got + " != " + want);

// 3 g per metre, so millimetres and grams are easy to follow.
const RADIUS = 1.75 / 2;
const DENSITY = 3 / (Math.PI * RADIUS * RADIUS);
const fiche = (id = "01001", colour = "FFFFFF") => ({ creality_id: id, colour, density: DENSITY, diameter_mm: 1.75 });
const slot = (id, over = {}) => Object.assign({
  status: "ok", observed: { present: true, material: "001001", colour: "FFFFFF", connected: true },
  spool: { id, initial_net_g: 1000 }, fiche: fiche(),
}, over);
const black = { observed: { present: true, material: "001001", colour: "000000" }, fiche: fiche("01001", "000000") };
const planned = (...list) => plannedFilaments(list.map((g) => ({ g, mm: g / 3 * 1000 })));
const run = (over) => {
  const input = Object.assign({ filaments: planned(120), assignments: { T1A: "T1A" }, started: {}, live: null, refill: true }, over);
  input.fiches = Object.fromEntries(Object.values(input.slots).filter((k) => k.spool).map((k) => [k.spool.id, k.fiche]));
  return forecast(input);
};

test("l'exemple de Thomas : la bobine se vide, la relève donne le reste", () => {
  const got = run({ slots: { T1A: slot("a"), T1C: slot("c") }, left: { a: 80, c: 600 } });
  near(got.spools.a.end_g, 0);
  assert.equal(got.spools.a.exhausted, true);
  near(got.spools.c.g, 40);
  near(got.spools.c.end_g, 560);
  assert.equal(got.spools.c.relay, true);
  assert.equal(got.missing_g, 0);
  const notes = forecastNotes(got, true);
  assert.equal(notes.length, 1);
  assert.equal(notes[0].text, "T1A sera vide avant la fin : relais automatique vers T1C (~40 g)");
});

test("une bobine suffisante : rien à signaler", () => {
  const got = run({ slots: { T1A: slot("a") }, left: { a: 600 } });
  near(got.spools.a.end_g, 480);
  assert.deepEqual(forecastNotes(got, true), []);
  assert.equal(totalsText(got), "Prévu ~120 g · consommé ~0 g · encore ~120 g");
});

test("ce qui est déjà pris sort du reste à prendre", () => {
  const got = run({ slots: { T1A: slot("a") }, left: { a: 300 }, live: { spools: [{ slot: "T1A", spool: "a", mm: 20000 }] } });
  near(got.done_g, 60);
  near(got.coming_g, 60);
  near(got.spools.a.end_g, 240);
});

test("après la relève, ce que la première bobine a donné compte encore", () => {
  const live = { spools: [{ slot: "T1A", spool: "a", mm: 26667 }, { slot: "T1C", spool: "c", mm: 3333 }] };
  const empty = slot("a", { status: "attendue", observed: { present: false, material: "", colour: "" } });
  for (const started of [{ T1A: "T1A" }, {}]) {
    const got = run({ slots: { T1A: empty, T1C: slot("c") }, left: { a: 0, c: 590 }, assignments: { T1A: "T1C" }, started, live });
    near(got.coming_g, 30);
    near(got.spools.c.end_g, 560);
    assert.equal(got.spools.a, undefined);
  }
});

test("sans relève possible, le manque est annoncé", () => {
  const got = run({ slots: { T1A: slot("a"), T1B: slot("b", black) }, left: { a: 80, b: 900 } });
  near(got.missing_g, 40);
  assert.equal(got.spools.b, undefined);
  assert.match(forecastNotes(got, true)[0].text, /^T1A : il manquera ~40 g, aucune bobine de même matière/);
});

test("relais coupé : la jumelle est citée, rien ne lui est pris", () => {
  const got = run({ slots: { T1A: slot("a"), T1C: slot("c") }, left: { a: 80, c: 600 }, refill: false });
  near(got.missing_g, 40);
  assert.equal(got.spools.c, undefined);
  assert.equal(forecastNotes(got, false)[0].text, "T1A : il manquera ~40 g, le relais automatique est coupé (T1C irait)");
});

test("relais inconnu : la prévision ne l'affirme pas", () => {
  const got = run({ slots: { T1A: slot("a"), T1C: slot("c") }, left: { a: 80, c: 600 }, refill: null });
  assert.match(forecastNotes(got, null)[0].text, /relais possible vers T1C .* ne dit pas/);
});

test("relève trop courte : le manque est ce qui reste après elle", () => {
  const got = run({ slots: { T1A: slot("a"), T1C: slot("c") }, left: { a: 80, c: 10 } });
  near(got.missing_g, 30);
  assert.equal(forecastNotes(got, true)[0].text, "T1A : il manquera ~30 g même avec le relais de T1C");
});

test("jumelle vide au décompte", () => {
  const got = run({ slots: { T1A: slot("a"), T1C: slot("c") }, left: { a: 80, c: 0 } });
  assert.match(forecastNotes(got, true)[0].text, /T1C n'a plus rien à donner/);
});

test("multicolore : chaque filament sur sa bobine, la jumelle garde d'abord sa part", () => {
  const got = run({
    filaments: planned(120, 50, 0, 20), assignments: { T1A: "T1A", T1B: "T1C", T1D: "T1B" },
    slots: { T1A: slot("a"), T1B: slot("b", black), T1C: slot("c") }, left: { a: 80, b: 500, c: 70 },
  });
  near(got.total_g, 190);
  near(got.spools.b.end_g, 480);
  near(got.spools.c.g, 70);
  near(got.missing_g, 20);
  assert.equal(got.spools.c.relay, false);
});

test("reste inconnu : la prise est connue, la fin ne l'est pas", () => {
  const got = run({ slots: { T1A: slot("a") }, left: { a: null } });
  near(got.spools.a.g, 120);
  assert.equal(got.spools.a.end_g, null);
  assert.equal(got.missing_g, 0);
});

test("la bobine attendue n'est pas celle que voit le CFS : rien ne lui est pris", () => {
  const got = run({ slots: { T1A: slot("a", { status: "a_verifier" }) }, left: { a: 500 } });
  assert.deepEqual(got.spools, {});
  near(got.slots.T1A.g, 120);
});

test("consommé au-delà du prévu : plus rien à prendre, jamais de négatif", () => {
  const got = run({ slots: { T1A: slot("a") }, left: { a: 300 }, live: { spools: [{ slot: "T1A", spool: "a", mm: 45000 }] } });
  assert.equal(got.coming_g, 0);
  near(got.spools.a.end_g, 300);
  assert.deepEqual(forecastNotes(got, true), []);
});

test("marge faible", () => {
  const got = run({ slots: { T1A: slot("a") }, left: { a: 125 } });
  assert.equal(forecastNotes(got, true)[0].text, "T1A : marge faible, il ne restera que ~5 g à la fin");
});

test("une bobine sans identité n'a pas de jumelle", () => {
  const blank = { observed: { present: true, material: "", colour: "" } };
  assert.deepEqual(relaysOf("T1A", { T1A: slot("a", blank), T1B: slot("b", blank) }), []);
});

test("où tire chaque filament", () => {
  const one = planned(120);
  assert.deepEqual(currentSlots(one, {}, ""), { T1A: "T1A" });
  assert.deepEqual(currentSlots(one, { T1A: "T1B" }, ""), { T1A: "T1B" });
  assert.deepEqual(currentSlots(one, { T1A: "T1B" }, "T2C"), { T1A: "T2C" });
  assert.deepEqual(currentSlots(planned(1, 1), { T1A: "T1B" }, "T2C"), { T1A: "T1B", T1B: "T1B" });
});

test("fichier sans prévision, relais publié, part de jauge", () => {
  assert.deepEqual(plannedFilaments([]), []);
  assert.deepEqual(plannedFilaments(null), []);
  assert.equal(refillOf({ auto_refill: 1 }), true);
  assert.equal(refillOf({ auto_refill: 0 }), false);
  assert.equal(refillOf({}), null);
  assert.equal(refillOf(null), null);
  const spool = { initial_net_g: 1000 };
  assert.equal(comingShare(spool, { g: 120, exhausted: false }, 60), 12);
  assert.equal(comingShare(spool, { g: 79.9, exhausted: true }, 8), 8);
  assert.equal(comingShare(spool, null, 60), 0);
  assert.equal(comingShare({}, { g: 5 }, 60), 0);
});
