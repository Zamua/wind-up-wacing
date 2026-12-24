// What is remembered of the open story, on this device: at: the place you are in, by: the opening you came in by, k: how far you are in each place, f: flags, have: what you carry, open: locked spots you have opened, seen: locked spots you have come across, found: lost toys that are home again, birds: perches you know, fog: what the drawn map shows of each place.
import { save, keep } from '../save.js';
const fresh = () => ({ v: 1, at: 'button', by: null, k: {}, f: {}, have: [], open: [], seen: [], found: [], birds: [], fog: {} });
export const log = () => {
  if (!save.trip) { save.trip = fresh(); if (save.hood) { const t = save.trip; t.k.button = save.hood; if (save.hoodWon) t.f.won_button = 1; if (save.hoodPost) t.f.post = 1; if (save.fog) t.fog.button = save.fog; if (save.hood >= 5) t.have.push('cap'); } for (const k of ['hood', 'hoodWon', 'hoodPost', 'fog']) delete save[k]; }   // from the first version, which only knew the street
  const t = save.trip; if (!t.found) Object.assign(t, { seen: t.seen || [], found: [] }); return t;
};
export const note = () => keep(), anew = () => { log(); save.trip = fresh(); keep(); }, been = () => Object.keys(log().k).length > 0;
