// The sixteen places in four tours, and what is open. Each tour takes you farther from home; its last place is its big finish.
// A place counts as built as soon as ROOMS in match.js has it. The ones that are missing are pencil frames on the map.
import { save, keep } from './save.js'; import { ROOMS } from './rooms.js';
export const TOURS = [
  { id: 'house', name: 'The House', rooms: ['living', 'kitchen', 'bathroom', 'bedroom'], yours: 'The house is yours', wins: 'wins the house' },
  { id: 'around', name: 'Around the House', rooms: ['yard', 'attic', 'garage', 'street'], yours: 'The block is yours', wins: 'wins the block' },
  { id: 'night', name: 'A Night Out', rooms: ['bowling', 'laundromat', 'theater', 'arcade'], yours: 'The night is yours', wins: 'wins the night' },
  { id: 'far', name: 'Far from Home', rooms: ['toystore', 'museum', 'airport', 'longway'], yours: 'The world is yours', wins: 'wins the world' }];
const LATER = { yard: 'Backyard', attic: 'Attic', garage: 'Garage', street: 'Over the Street', laundromat: 'Laundromat', theater: 'Movie theater', toystore: 'Toy store', museum: 'Museum', airport: 'Airport', longway: 'The Long Way Home' };
// where the photos lie on a panel of the paper map, as parts of its width and height: bake/tourmap.py laid the tape road through the same points. Panels two and four are driven upwards.
const DOWN = [[.36, .20], [.64, .385], [.36, .57], [.64, .755]]; export const stops = i => i % 2 ? [...DOWN].reverse() : DOWN;
export const tour = id => TOURS.find(t => t.id === id) || null, built = t => t.rooms.filter(r => ROOMS[r]), placeName = r => ROOMS[r] ? ROOMS[r].name : LATER[r] || r, tourWith = r => TOURS.find(t => t.rooms.includes(r)) || null;
// two places make a tour; with fewer there is nothing to add up yet
export const ready = t => built(t).length > 1, done = t => !!save.tours[t.id];
// A tour opens when the one before it is finished, in whatever place. One that can't be raced yet is stepped over. What was open once stays open, also when maps are added in front of it.
export function isOpen(t) { if (done(t) || save.open.includes(t.id)) return true; for (let i = TOURS.indexOf(t) - 1; i >= 0; i--) if (ready(TOURS[i])) return done(TOURS[i]); return true; }
export const roomOpen = r => { const t = tourWith(r); return !!ROOMS[r] && (!t || isOpen(t) || save.open.includes(r) || !!save.best[r]); };
export const before = t => { for (let i = TOURS.indexOf(t) - 1; i >= 0; i--) if (ready(TOURS[i]) && !done(TOURS[i])) return TOURS[i]; return null; };
export const note = () => { let n = 0; for (const t of TOURS) if (built(t).length && isOpen(t) && !save.open.includes(t.id)) { save.open.push(t.id); n++; } return n; };
// open, but the cover has not been lifted in front of the player yet
export const news = () => TOURS.filter((t, i) => i && built(t).length && isOpen(t) && !save.seen['map_' + t.id]);
export const current = () => TOURS.find(t => ready(t) && isOpen(t) && !done(t)) || [...TOURS].reverse().find(t => ready(t) && isOpen(t)) || TOURS[0];
// the end of a tour: your place in the table; the best one is kept
export function finished(id, place) { const t = tour(id); if (!t || !(place > 0)) return null; const old = save.tours[id]; if (!old || place < old) save.tours[id] = place; note(); return { t, place, first: !old, better: !old || place < old }; }
// Saves from before the tours: every place that was live then could be raced by anybody, and stays so. A won cup was the tour of the house; whoever has driven a lap in all its four rooms has been round it too (9: finished, nobody wrote down how).
const WAS = ['bowling', 'arcade', 'yard'], HOUSE = TOURS[0].rooms;
export function older(s) { if (s.seen.tours) return false; s.seen.tours = 1; if (!(s.races > 0 || Object.keys(s.best).length)) return false; for (const r of WAS) if (!s.open.includes(r)) s.open.push(r); if (!s.tours.house) { if (s.cups > 0) s.tours.house = 1; else if (HOUSE.every(r => s.best[r])) s.tours.house = 9; } return true; }
if (older(save) || !save.races) keep(); note();
