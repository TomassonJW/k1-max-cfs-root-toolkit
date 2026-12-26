// What a print will still take, spool by spool, pure part: no DOM, no network,
// exercised by forecast.test.mjs. The start window and the Bobines window both
// call it, so they never tell two different stories.
//
// It rests on two estimates, the slicer's figures and the library's count, and
// knows nothing of the CFS purges: every figure it gives is shown with "~".
import { gramsLabel, MARGIN, NAMES, normaliseHex, plannedGrams } from "./logic.js";

const TRUSTED = ["ok", "en_attente_cfs"];
const SMALL_G = 0.05;

function gpmOf(fiche) {
  return plannedGrams({ mm: 1000 }, fiche) || 0;
}

// Material and colour as the firmware pairs spools for its automatic refill:
// same material id, same colour. "" pairs with nothing.
function keyOf(material, colour) {
  return material ? material + "|" + normaliseHex(colour) : "";
}

function slotKey(known) {
  const seen = (known && known.observed) || {};
  return seen.present === true ? keyOf(seen.material, seen.colour) : "";
}

function ficheKey(fiche) {
  return fiche && fiche.creality_id ? keyOf("0" + fiche.creality_id, fiche.colour) : "";
}

function trusted(known) {
  return Boolean(known && known.spool && TRUSTED.includes(known.status));
}

// The slots the firmware could turn to when `slot` runs out.
export function relaysOf(slot, slots) {
  const key = slotKey(slots[slot]);
  if (!key) return [];
  return NAMES.filter((name) => name !== slot && slots[name] && slotKey(slots[name]) === key);
}

// The filaments a file really uses, from what the slicer planned.
export function plannedFilaments(items) {
  return (Array.isArray(items) ? items : [])
    .map((item, index) => ({ index, logical: NAMES[index], item }))
    .filter((entry) => entry.logical && entry.item && (Number(entry.item.g) > 0 || Number(entry.item.mm) > 0));
}

// Where each filament draws now. The firmware's table follows its automatic
// refills; a lone filament follows the engaged slot, which is a fact.
export function currentSlots(filaments, table, route) {
  const out = {};
  for (const entry of filaments) out[entry.logical] = (table && table[entry.logical]) || entry.logical;
  if (filaments.length === 1 && route) out[filaments[0].logical] = route;
  return out;
}

// Millimetres already taken, given to the filament they were printed for: the
// slot it draws from now, the one it started on, else a spool of its pair.
function sharedOut(filaments, assignments, started, slots, fiches, live) {
  const done = {};
  for (const entry of filaments) done[entry.logical] = { mm: 0, g: 0 };
  for (const draw of live && Array.isArray(live.spools) ? live.spools : []) {
    const mm = Number(draw && draw.mm);
    if (!(mm > 0)) continue;
    const fiche = fiches[draw.spool] || null;
    const key = ficheKey(fiche);
    const owner = filaments.find((entry) => assignments[entry.logical] === draw.slot)
      || filaments.find((entry) => started && started[entry.logical] === draw.slot)
      || filaments.find((entry) => key && slotKey(slots[assignments[entry.logical]]) === key)
      || (filaments.length === 1 ? filaments[0] : null);
    if (!owner) continue;
    done[owner.logical].mm += mm;
    done[owner.logical].g += mm / 1000 * gpmOf(fiche);
  }
  return done;
}

// How far the printer is in the file, null when it does not say. filament_used
// is in the file's own millimetres: it leaves the flow setting out, and it goes
// on through the objects taken off the print, which the extruder never pushes.
export function progressOf(status) {
  const seen = status || {}, pushed = Number(seen.print_stats && seen.print_stats.filament_used);
  if (!(pushed > 0)) return null;
  const flow = Number(seen.gcode_move && seen.gcode_move.extrude_factor);
  const gone = seen.exclude_object && seen.exclude_object.excluded_objects;
  return { pushed_mm: pushed, flow: flow > 0 ? flow : 1, excluded: Array.isArray(gone) ? gone.length : 0 };
}

// What of each filament's plan is still ahead, as a share of it. The count per
// spool says it, unless objects were taken off or the flow was changed: then
// what was pushed is no longer what the file has gone through. A lone filament
// always follows the file; several share the file's advance between them.
function sharesAhead(filaments, done, progress) {
  const plan = filaments.map((entry) => Number(entry.item && entry.item.mm));
  const shares = plan.map((mm, at) => (mm > 0 ? Math.max(0, 1 - done[filaments[at].logical].mm / mm) : null));
  if (!progress || shares.includes(null)) return shares;
  const total = plan.reduce((sum, mm) => sum + mm, 0);
  const ahead = Math.max(0, total - progress.pushed_mm);
  if (plan.length === 1) return [ahead / total * progress.flow];
  if (!progress.excluded && progress.flow === 1) return shares;
  const counted = plan.reduce((sum, mm, at) => sum + mm * shares[at], 0);
  return shares.map((share) => (counted > 0 ? Math.min(1, share * ahead / counted) * progress.flow : 0));
}

// filaments   plannedFilaments(), or the start window's own list
// assignments {logical: slot} now, `started` the same at the launch
// slots       spoolSlots(status).slots
// left        {spool id: net grams left now}; missing or null = unknown
// fiches      {spool id: fiche}
// live        the running count, null before a start
// refill      true, false, or null when the printer does not say
// progress    progressOf(status), null before a start
export function forecast({ filaments, assignments, started, slots, left, fiches, live, refill, progress }) {
  const done = sharedOut(filaments, assignments, started, slots, fiches || {}, live);
  const ahead = sharesAhead(filaments, done, progress);
  const stock = {};
  const out = { filaments: [], spools: {}, slots: {}, total_g: 0, done_g: 0, coming_g: 0, missing_g: 0, complete: true };

  const rows = filaments.map((entry, at) => {
    const slot = assignments[entry.logical] || "";
    const known = slots[slot] || null;
    const need = plannedGrams(entry.item, known ? known.fiche : null);
    const spent = done[entry.logical];
    let coming = null;
    if (need != null) coming = ahead[at] != null ? need * ahead[at] : Math.max(0, need - spent.g);
    if (coming != null && coming < SMALL_G) coming = 0;
    return { logical: entry.logical, index: entry.index, slot, need_g: need, done_g: spent.g, coming_g: coming,
      takes: [], relays: [], missing_g: 0, open: coming || 0 };
  });

  const take = (row, slot, relay) => {
    const known = slots[slot];
    const spool = trusted(known) ? known.spool : null;
    const has = spool && typeof left[spool.id] === "number" && Number.isFinite(left[spool.id]);
    if (has && stock[spool.id] == null) stock[spool.id] = Math.max(0, left[spool.id]);
    // A spool whose content is unknown is taken to hold what is asked.
    const grams = has ? Math.min(row.open, stock[spool.id]) : row.open;
    row.open = Math.max(0, row.open - grams);
    if (row.open < SMALL_G) row.open = 0;
    if (has) stock[spool.id] -= grams;
    if (relay && !(grams > 0)) return;
    row.takes.push({ slot, spool: spool ? spool.id : "", g: grams, relay });
    const at = out.slots[slot] || (out.slots[slot] = { g: 0, relay: true });
    at.g += grams;
    at.relay = at.relay && relay;
    if (spool) {
      const sum = out.spools[spool.id] || (out.spools[spool.id] = { g: 0, end_g: null, exhausted: false, relay: true });
      sum.g += grams;
      sum.relay = sum.relay && relay;
    }
  };

  // Every filament first draws from its own spool; what is short then goes to
  // the pairs, so a pair already printing another filament keeps its share.
  for (const row of rows) if (row.slot && row.coming_g != null) take(row, row.slot, false);
  for (const row of rows) {
    row.relays = row.slot ? relaysOf(row.slot, slots) : [];
    if (row.open > 0 && refill !== false) {
      for (const slot of row.relays) if (row.open > 0) take(row, slot, true);
    }
    row.missing_g = row.slot ? row.open : 0;
    if (row.need_g == null || !row.slot) out.complete = false;
    out.total_g += row.need_g || 0;
    out.done_g += row.done_g;
    out.coming_g += row.coming_g || 0;
    out.missing_g += row.missing_g;
    delete row.open;
    out.filaments.push(row);
  }
  for (const id of Object.keys(out.spools)) {
    const sum = out.spools[id];
    if (stock[id] == null) continue;
    sum.end_g = stock[id] < SMALL_G ? 0 : stock[id];
    sum.exhausted = sum.end_g === 0 && sum.g > 0;
  }
  return out;
}

function listed(names) {
  return names.length < 2 ? names.join("") : names.slice(0, -1).join(", ") + " et " + names[names.length - 1];
}

function grams(value) {
  return "~" + gramsLabel(value) + " g";
}

// What deserves a word, most pressing first: a print that will run short, a
// change of spool on the way, a spool that ends with little margin.
export function forecastNotes(result, refill) {
  const short = [], relay = [], tight = [];
  for (const row of result.filaments) {
    const next = row.takes.filter((item) => item.relay);
    const names = next.map((item) => item.slot);
    if (row.missing_g > 0) {
      let text = row.slot + " : il manquera " + grams(row.missing_g);
      if (names.length) text += " même avec le relais de " + listed(names);
      else if (!row.relays.length) text += ", aucune bobine de même matière et même couleur pour prendre le relais";
      else if (refill === false) text += ", le relais automatique est coupé (" + listed(row.relays) + " irait)";
      else text += ", " + listed(row.relays) + " n'a plus rien à donner";
      short.push({ slot: row.slot, level: "short", text });
    } else if (next.length) {
      relay.push({ slot: row.slot, level: "relay", text: row.slot + " sera vide avant la fin : "
        + (refill === true ? "relais automatique vers " : "relais possible vers ")
        + listed(next.map((item) => item.slot + " (" + grams(item.g) + ")"))
        + (refill === true ? "" : ", à vérifier : l'imprimante ne dit pas si le relais est allumé") });
    } else if (row.takes.length && row.coming_g > 0) {
      const sum = result.spools[row.takes[0].spool];
      if (sum && sum.end_g != null && sum.end_g < sum.g * MARGIN) {
        tight.push({ slot: row.slot, level: "tight",
          text: row.slot + " : marge faible, il ne restera que " + grams(sum.end_g) + " à la fin" });
      }
    }
  }
  return short.concat(relay, tight);
}

// box.auto_refill as the printer publishes it, null when it does not.
export function refillOf(box) {
  const value = box ? box.auto_refill : null;
  if (value === true || Number(value) === 1) return true;
  if (value === false || (value != null && value !== "" && Number(value) === 0)) return false;
  return null;
}

// Said once objects were taken off: the slicer gives no figure per object, so
// the plan still counts them, and those not reached yet are still ahead.
export function excludedNote(progress) {
  const count = progress ? progress.excluded : 0;
  if (!count) return "";
  return (count > 1 ? count + " objets exclus" : "1 objet exclu")
    + " : « Prévu » " + (count > 1 ? "les" : "le") + " compte encore, « encore » est un maximum";
}

// The three figures of the whole print.
export function totalsText(result) {
  return "Prévu " + grams(result.total_g) + " · consommé " + grams(result.done_g) + " · encore " + grams(result.coming_g);
}

// The share of the gauge, in percent of the net held new, that the print will
// still take, out of what is left.
export function comingShare(spool, sum, leftPercent) {
  const initial = Number(spool && spool.initial_net_g);
  if (!(initial > 0) || !sum || !(sum.g > 0)) return 0;
  if (sum.exhausted) return leftPercent;
  return Math.min(leftPercent, Math.round(sum.g / initial * 1000) / 10);
}
