// Fetching and unpacking, with progress.
import * as T from 'three'; import { unpack } from './unpack.js';
const cache = new Map(); export const base = document.baseURI.replace(/[#?].*$/, '').replace(/[^/]*$/, ''), at = u => base + (__ASSETS[u] || u);   // at() is for pictures on the page (img/, the drawn maps come through picture()), what lies in data/ and tex/ comes through load() and tex()
// Small files travel together (build.mjs, packs.mjs): __ASSETS[u] is then [file, from, length]. A file stays at hand for half a minute after the last piece was taken out of it.
const open = new Map(), type = u => u.endsWith('.webp') ? 'image/webp' : ''; let flow = null;
function file(k) {
  let e = open.get(k); if (!e) {
    const [to, size] = __FILES[k], F = flow; if (F) F.want += size; e = { t: 0 }; open.set(k, e);
    const one = to => fetch(base + to).then(async r => { if (!r.ok) throw new Error(to + ' ' + r.status); if (!r.body) return r.blob(); const rd = r.body.getReader(), L = []; for (; ;) { const { done, value } = await rd.read(); if (done) break; L.push(value); if (F) { F.got += value.length; F.tell(); } } return new Blob(L); });
    e.q = Promise.all([to].flat().map(one)).then(L => { const b = L.length > 1 ? new Blob(L) : L[0]; if (b.size !== size) throw new Error(to + ' is cut short'); return b; });   // a big file comes in parts
    e.q.then(() => { e.in = true; e.rest(); }, () => open.delete(k)); e.rest = () => { clearTimeout(e.t); e.t = setTimeout(() => open.delete(k), 3e4); };
  } else if (e.in) e.rest(); return e.q;
}
const piece = u => { const a = __ASSETS[u]; return Array.isArray(a) ? file(a[0]).then(b => b.slice(a[1], a[1] + a[2], type(u))) : null; };
// everything a room needs starts at once, before its list is here, and the bar can go by bytes
const early = (name, step) => { const N = __NEED[name]; if (!N) return; const F = flow = { want: 0, got: 0, tell: () => step.bytes && step.bytes(F.got / F.want) }; for (const k of N) file(k).catch(() => { }); flow = null; };
const unzip = b => { const h = new Uint8Array(b, 0, 2); return h[0] === 31 && h[1] === 139 ? new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer() : b; };   // packed by build.mjs
export const load = (u, kind) => { if (!cache.has(u)) { const p = piece(u); cache.set(u, (p ? p.then(b => b.arrayBuffer()).then(unzip).then(b => kind === 'json' ? JSON.parse(new TextDecoder().decode(b)) : b) : fetch(at(u)).then(r => { if (!r.ok) throw new Error(u + ' ' + r.status); return kind === 'json' ? r.json() : r.arrayBuffer().then(unzip); })).catch(e => { cache.delete(u); throw e; })); } return cache.get(u); };
// A picture as it is drawn on: unpacked, and no larger than mx
export const picture = async (u, mx = 9999) => {
  const b = await piece(u), im = new Image(); try { await new Promise((ok, no) => { im.onload = ok; im.onerror = () => no(new Error(u)); im.src = b ? URL.createObjectURL(b) : at(u); }); try { await im.decode(); } catch { } } finally { if (b) URL.revokeObjectURL(im.src); }
  const k = mx / Math.max(im.width, im.height); if (k >= 1) return im; const c = document.createElement('canvas'); c.width = im.width * k; c.height = im.height * k; c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); return c;
};
// Once the graphics card has a picture, the unpacked one is let go: a room is 200 to 400 MB of them, and a phone would have to hold it twice.
const TC = new Map(), suit = (t, core, o) => { t.wrapS = t.wrapT = o.clamp ? T.ClampToEdgeWrapping : T.RepeatWrapping; if (o.wrapS) t.wrapS = o.wrapS; t.colorSpace = o.srgb ? T.SRGBColorSpace : T.NoColorSpace; t.anisotropy = o.an ?? core.aniso; t.minFilter = o.nomip ? T.LinearFilter : T.LinearMipmapLinearFilter; t.generateMipmaps = !o.nomip; return t; };
export function tex(core, u, o = {}) {
  let e = TC.get(u); if (!e) {
    const mx = o.max || 9999, get = () => picture(u, mx), heavy = im => { e.size = im.width * im.height * (o.nomip ? 4 : 16 / 3) / 1048576; }; e = { get, size: 0 }; TC.set(u, e);
    const whole = im => { const t = e.t = suit(new T.Texture(im), core, o); heavy(im); t.onUpdate = () => { t.image = null; }; t.needsUpdate = true; if (!o.later) core.r.initTexture(t); return t; };
    e.p = o.later ? packed(u).then(b => b ? pourer(core, e, u, b, mx, suit(new T.Texture(), core, o), heavy) : get().then(whole)) : get().then(whole);
    e.p.catch(() => { if (TC.get(u) === e) TC.delete(u); });
  } e.at = turn; return o.later || !e.pour ? e.p : e.p.then(pourAll);
}
// What is only wanted later stays packed until somebody asks for it, and then goes to the graphics card in strips. Pictures with holes in them are small and go as they always did: a canvas would spoil what lies under the holes.
const packed = async u => { const b = await (piece(u) || fetch(at(u)).then(r => { if (!r.ok) throw new Error(u + ' ' + r.status); return r.blob(); })), h = new Uint8Array(await b.slice(0, 32).arrayBuffer()), k = String.fromCharCode(...h.slice(12, 16)); return k === 'VP8 ' || k === 'VP8X' && !(h[20] & 16) ? b : null; };
// t.pour(): one step. true: finished, false: there is more, null: nothing to do yet
function pourer(core, e, u, b, mx, t, heavy) {
  const mips = t.generateMipmaps, at = new T.Vector2(); let s = null; e.t = t; e.pour = true; e.again = () => { if (s) s.job.close(); s = null; };
  const over = () => { e.again(); e.pour = e.again = t.pour = null; t.image = null; };
  t.addEventListener('dispose', () => { if (t.pour) over(); });
  t.pour = () => {
    if (!s) s = { job: unpack(b, mx), y: 0, on: false }; const { job: j } = s, { w, h } = j; if (j.bad) { over(); if (TC.get(u) === e) TC.delete(u); throw j.bad; } if (!w) return null;
    if (!s.on) { s.on = true; heavy(j); t.image = { width: w, height: h }; t.source.dataReady = false; t.flipY = false; t.generateMipmaps = mips; t.needsUpdate = true; core.r.initTexture(t); return false; }   // room for it, still empty
    const d = j.take(s.y); if (!d) return null; const n = d.length / 4 / w, last = s.y + n >= h; t.generateMipmaps = last && mips; core.r.copyTextureToTexture(new T.DataTexture(d, w, n), t, null, at.set(0, s.y)); s.y += n; if (!last) return false;
    over(); t.source.dataReady = true; t.flipY = true; t.onUpdate = () => { t.image = null; }; return true;
  }; return t;
}
const pourAll = async t => { while (t.pour) if (t.pour() === null) await new Promise(ok => setTimeout(ok, 5)); return t; };
const lose = u => { const e = TC.get(u); TC.delete(u); e.p.then(t => t.dispose(), () => { }); };
export const weight = () => { let n = 0; for (const e of TC.values()) n += e.size; return n; };   // MB on the graphics card
// the phone took the graphics card away while the game was in the background, and gives an empty one back
export const refill = () => { for (const e of TC.values()) if (e.again) e.again(); else if (e.t) e.get().then(im => { e.t.image = im; e.t.needsUpdate = true; }).catch(() => { }); };
// What only the last room needed goes before the next one comes: its light, its shapes and most of its materials (a computer keeps more of those than a phone). Otherwise the game would grow with every place one has been to, until the phone gets slow.
let turn = 0; const own = new Map(), roomFile = (name, u, kind) => { own.set(u, name); return load(u, kind); };
function clear(core, name, want) {
  for (const [u, n] of own) if (n !== name) { own.delete(u); cache.delete(u); } const L = []; for (const [u, e] of TC) if (u.startsWith('data/') ? !u.startsWith(`data/${name}_`) : !want.has(u)) { if (u.startsWith('data/')) lose(u); else L.push([u, e]); }
  let n = core.lean ? 60 : 600; for (const [u, e] of L.sort((a, b) => b[1].at - a[1].at)) if ((n -= e.size) < 0) lose(u);
}
const WANT = (core, meshes, mats) => { const set = new Set(meshes.map(m => mats[m.m].tex)); set.delete('plain'); return set; };
function clothes(core, k, later) { const low = core.qn === 'low', mx = low ? 1024 : 4096; return k.startsWith('atlas') ? [[k + '_a', tex(core, `tex/${k === 'atlas' ? 'art' : k}_a.webp`, { srgb: 1, clamp: 1, max: low ? 2048 : 4096, later })]] : [[k + '_a', tex(core, `tex/${k}_a.webp`, { srgb: 1, max: mx, clamp: k === 'needle', later })], [k + '_n', tex(core, `tex/${k}_n.webp`, { max: mx, later })]]; }
// A course through several places (gfx/way.js) has the pictures of two or three: where you are, what comes next, and the one after that waiting to be handed to the graphics card. What the physics needs is all there from the start, the shapes of the later places (p.bin) come one after the other as soon as the first two are there.
const shapes = (J, p) => roomFile(J.name, `data/${J.name}_${p.id}.bin`), ahead = async J => { for (const p of J.parts) if (p.bin) await shapes(J, p).catch(() => { }); };
export async function loadPart(core, J, mats, k, step = () => { }, later) {
  const p = J.parts[k], low = core.qn === 'low', L = { t: {} }, jobs = [], add = (o, key, q) => jobs.push(q.then(x => { o[key] = x; step(); })); for (const n of WANT(core, p.meshes, mats[p.id])) for (const [key, q] of clothes(core, n, later)) add(L.t, key, q);
  for (const m of new Set(p.meshes.map(m => m.lm))) if (m !== 'none') add(L, m, tex(core, `data/${J.name}_${p.id}_${m}.webp`, { clamp: 1, an: m === 'floor' ? 8 : 2, nomip: m !== 'floor', max: low ? 2048 : 4096, later })); add(L, 'env', tex(core, `data/${J.name}_${p.id}_env.webp`, { wrapS: T.RepeatWrapping, clamp: 1, an: 1, later })); if (p.bin) add(L, 'shapes', shapes(J, p)); await Promise.all(jobs); return L;
}
// what none of the places in keep needs any more goes
export function dropParts(J, mats, keep) { const L = keep.map(k => J.parts[k]), stay = new Set(L.flatMap(p => [...WANT(null, p.meshes, mats[p.id])].flatMap(k => [`tex/${k}_a.webp`, `tex/${k}_n.webp`]))), mine = new Set(J.parts.flatMap(p => [...WANT(null, p.meshes, mats[p.id])].flatMap(k => [`tex/${k}_a.webp`, `tex/${k}_n.webp`]))); for (const u of [...TC.keys()]) if (u.startsWith(`data/${J.name}_`) ? !L.some(q => u.startsWith(`data/${J.name}_${q.id}_`)) : mine.has(u) && !stay.has(u)) lose(u); }
// The list of a room, its shapes and its materials. J.base: the same place in other light has only what is different, the shapes and the physics are those of the place it is made from
async function papers(name) {
  const get = n => Promise.all([roomFile(name, `data/${n}.json`, 'json'), roomFile(name, `data/${n}.bin`), roomFile(name, `data/mats_${n}.json`, 'json')]), [J, buf, mats] = await get(name); if (!J.base) return [J, buf, mats];
  const [B, b, m] = await get(J.base), own = new Set(J.meshes.map(q => q.m)); return [{ ...J, meshes: [...B.meshes.filter(q => !own.has(q.m)), ...J.meshes.map(q => ({ ...q, buf }))], cols: B.cols, track: B.track, grid: { ...J.grid, buf } }, b, { ...m, ...mats }];
}
const wants = (core, J, mats) => { const L = J.parts ? [0, 1].flatMap(k => [...WANT(core, J.parts[k].meshes, mats[J.parts[k].id])]) : [...WANT(core, J.meshes, mats)]; return new Set(L.concat('art').flatMap(k => [`tex/${k}_a.webp`, `tex/${k}_n.webp`])); };
const canned = J => J.props.some(q => q.k === 'can' || q.k === 'block');
export async function loadRoom(core, name, step = () => { }) {
  const my = ++turn; early(name, step); const [J, buf, mats] = await papers(name); step(); if (my === turn) clear(core, name, wants(core, J, mats));
  if (J.parts) { const t = canned(J) ? { atlas_a: await clothes(core, 'atlas')[0][1] } : {}, [a, b] = await Promise.all([0, 1].map(k => loadPart(core, J, mats, k, step))); ahead(J); return { J, buf, mats, tex: { t }, parts: [a, b] }; }
  return { J, buf, mats, tex: await pictures(core, name, J, mats, step) };
}
// everything a room is painted with. later: it stays packed until it is poured (tex)
async function pictures(core, name, J, mats, step, later) {
  const low = core.qn === 'low', mx = low ? 1024 : 4096, set = WANT(core, J.meshes, mats), t = {}, L = { t }, jobs = [], add = (k, p) => jobs.push(p.then(x => { t[k] = x; step(); })); if (canned(J)) set.add('atlas');
  for (const k of set) { if (k === 'atlas') add('atlas_a', tex(core, 'tex/art_a.webp', { srgb: 1, clamp: 1, max: low ? 2048 : 4096, later })); else if (k === 'art3') add('art3_a', tex(core, 'tex/art3_a.webp', { srgb: 1, clamp: 1, max: mx, later })); else { add(k + '_a', tex(core, `tex/${k}_a.webp`, { srgb: 1, max: mx, clamp: k === 'needle', later })); add(k + '_n', tex(core, `tex/${k}_n.webp`, { max: mx, later })); } }
  for (const m of new Set(J.meshes.map(m => m.lm))) if (m !== 'none') for (const h of ['', '_h']) if (!h || __ASSETS[`data/${name}_${m}${h}.webp`]) jobs.push(tex(core, `data/${name}_${m}${h}.webp`, { clamp: 1, an: m === 'floor' ? 8 : 2, nomip: m !== 'floor', later }).then(x => { L[m + h] = x; step(); }).catch(e => { if (!h) throw e; }));
  for (const i of J.meta.panos ? J.meta.panos.map((_, i) => i) : ['']) jobs.push(tex(core, `data/${name}_env${i}.webp`, { wrapS: T.RepeatWrapping, clamp: 1, an: 1, later }).then(x => { L['env' + i] = x; step(); })); await Promise.all(jobs); return L;
}
// The open story: the next place comes while one drives about in this one, and nothing goes until one of the two is left behind (leaveRoom: only that one stays).
export async function loadBeside(core, name) { const [J, buf, mats] = await papers(name); return { J, buf, mats, tex: await pictures(core, name, J, mats, () => { }, true) }; }
export const fetchAhead = name => { for (const k of __NEED[name] || []) file(k).catch(() => { }); };
export async function leaveRoom(core, stays) { const [J, , mats] = await papers(stays); clear(core, stays, wants(core, J, mats)); }
