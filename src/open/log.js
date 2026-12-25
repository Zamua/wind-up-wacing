// What is remembered of the open story. carry.js takes it to your other devices, all of it, so it must stay plain JSON. g: the name of this trip, gone: trips it took the place of, hi: how far it has been, at: the place you are in, by: the opening you came in by, k: how far you are in each place, f: flags, have: what you carry, open: locked spots you have opened, seen: locked spots you have come across, found: lost toys that are home again, birds: perches you know, cogs: the loose ones you have picked up, up: what your car is better at by now (tune.js), fog: what the drawn map shows of each place.
import { save, keep } from '../save.js';
const name = () => Math.random().toString(36).slice(2, 12), fresh = () => ({ v: 1, g: name(), gone: [], at: 'button', by: null, k: {}, f: {}, have: [], open: [], seen: [], found: [], birds: [], cogs: [], up: {}, fog: {} });
export const log = () => {
  if (!save.trip) { save.trip = fresh(); if (save.hood) { const t = save.trip; t.k.button = save.hood; if (save.hoodWon) t.f.won_button = 1; if (save.hoodPost) t.f.post = 1; if (save.fog) t.fog.button = save.fog; if (save.hood >= 5) t.have.push('cap'); } for (const k of ['hood', 'hoodWon', 'hoodPost', 'fog']) delete save[k]; }   // from the first version, which only knew the street
  const t = save.trip; if (!t.found) Object.assign(t, { seen: t.seen || [], found: [] }); t.cogs ||= []; t.up ||= {}; if (!t.g) { t.g = name(); t.gone = []; } return t;
};
export const note = () => keep(), anew = () => { const t = log(), old = been() ? [t.g] : []; save.trip = fresh(); save.trip.gone = [...new Set([...t.gone, ...old, ...live.known()])]; keep(); }, been = () => Object.keys(log().k).length > 0;
// on: somebody is on the way. ended: called when they no longer are. known: the trips that starting over puts an end to (cloud.js)
export const live = { on: false, ended: null, known: () => [] };
