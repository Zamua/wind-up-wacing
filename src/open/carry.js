// The trip on all your devices: what log.js remembers, as a record for hearthsync (cloud.js).
// Every trip has an id of its own (g), because two devices may each have begun one before they knew of each other. The record keeps them all, and the one that is furthest along is yours, so a fresh one never takes the place of a long one. "From the start" begins a new trip and strikes out those it knew of (over). hi: how far a trip has ever been. The fog is laid over each other, everything else comes whole from one device, or things would be yours twice or not at all.
import { canon, gsetFrom, gsetAdd, gsetMerge, isObj } from '../../vendor/hearthsync/index.ts'; import { save } from '../save.js'; import { log, been, live } from './log.js';
const ID = /^[a-z0-9]{1,16}$/, ARR = ['have', 'open', 'seen', 'found', 'birds'], num = v => Number.isSafeInteger(v) && v >= 0, sorted = o => Object.fromEntries(Object.keys(o).sort().map(k => [k, o[k]])), J = x => JSON.parse(JSON.stringify(x));
// two sheets of fog, each spot as well known as on the better one: two bits a spot (map.js)
const bytes = s => { try { return atob(s); } catch { return ''; } }, over2 = (a, b) => { if (a === b) return a; const x = bytes(a), y = bytes(b); let s = ''; for (let i = 0; i < Math.max(x.length, y.length); i++) { const p = x.charCodeAt(i) || 0, q = y.charCodeAt(i) || 0; let v = 0; for (let j = 0; j < 8; j += 2) v |= Math.max(p >> j & 3, q >> j & 3) << j; s += String.fromCharCode(v); } return btoa(s); };
const fogs = (a, b) => { const r = { ...a }; for (const k in b) r[k] = k in r ? over2(r[k], b[k]) : b[k]; return sorted(r); };
const after = (a, b) => a.hi - b.hi || a.t - b.t || (canon(a.s) < canon(b.s) ? -1 : 1), both = (a, b) => { const q = after(a, b) >= 0 ? a : b; return { hi: q.hi, t: q.t, s: q.s, fog: fogs(a.fog, b.fog) }; };
const kept = (games, over) => sorted(Object.fromEntries(Object.entries(games).filter(([g]) => !(g in over))));
const one = raw => { if (!isObj(raw) || !num(raw.hi) || !num(raw.t) || !isObj(raw.s) || !isObj(raw.s.k) || !isObj(raw.s.f) || ARR.some(k => !Array.isArray(raw.s[k]))) return null; const fog = {}; if (isObj(raw.fog)) for (const k in raw.fog) if (typeof raw.fog[k] === 'string' && raw.fog[k].length < 2e4) fog[k] = over2(raw.fog[k], ''); return { hi: raw.hi, t: raw.t, s: J(raw.s), fog: sorted(fog) }; };
export const trips = {
  from(raw) { if (!isObj(raw)) return null; const over = gsetFrom(raw.over), games = {}; if (isObj(raw.games)) for (const g in raw.games) { const o = ID.test(g) && one(raw.games[g]); if (o) games[g] = o; } return { v: 1, over, games: kept(games, over) }; },
  merge(a, b) { const over = gsetMerge(a.over, b.over), games = { ...a.games }; for (const g in b.games) games[g] = g in games ? both(games[g], b.games[g]) : b.games[g]; return { v: 1, over, games: kept(games, over) }; },
  stamp: r => Math.max(0, ...Object.values(r.over), ...Object.values(r.games).map(o => o.t)),
};
// how far along: steps count most, then whom you helped and what you found
export const far = t => Object.values(t.k).reduce((n, k) => n + 20 * (k + 1), 0) + 5 * Object.values(t.f).filter(Boolean).length + 5 * (t.open.length + t.found.length + t.birds.length) + t.seen.length + t.have.length + (t.cogs || []).length + Object.values(t.up || {}).reduce((n, v) => n + v, 0);
export const best = r => Object.entries(r.games).sort(([g, a], [h, b]) => b.hi - a.hi || b.t - a.t || (g < h ? -1 : 1))[0] || null;
// the trip t into the record h, at stamp now. h itself when there is nothing new
export const pack = (t, h, now) => { t.hi = Math.max(t.hi || 0, far(t)); const { g, hi, fog, gone, ...s } = J(t), was = h && h.games[g], same = was && was.hi === hi && canon(was.s) === canon(s), mine = { v: 1, over: gsetAdd({}, (gone || []).filter(q => q !== g), now), games: { [g]: { hi, t: same ? was.t : now, s, fog: fogs({}, fog) } } }; if (h) for (const q in mine.over) if (q in h.over) mine.over[q] = h.over[q]; const r = h ? trips.merge(h, mine) : trips.from(mine); return h && canon(r) === canon(h) ? h : r; };
export const unpack = r => { const b = best(r); if (!b) return null; const [g, o] = b; return { ...J(o.s), fog: { ...o.fog }, g, hi: o.hi, gone: Object.keys(r.over) }; };
// ---- on this device. Nothing is taken over while somebody is on the way: the trip that runs writes into its own
let last = '', lastT = 0;
export const mine = () => { if (!save.trip && !save.hood) return null; const t = log(); return been() || t.gone.length ? t : null; };
// whether it is worth writing down now: at once when something has happened, once a minute for where you are and the fog
export const due = t => { const { pos, fog, ...s } = t, q = canon(s), now = Date.now(); if (q === last && now - lastT < 6e4) return false; last = q; lastT = now; return true; };
export const take = r => { if (live.on || !r) return false; const t = unpack(r); if (!t) return false; save.trip = t; return true; };
