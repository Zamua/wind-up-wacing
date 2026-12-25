// Which small files of data/ and tex/ travel together (build.mjs), and the drawn maps out of img/. A new room needs nothing here: its own files and the materials that only it uses go into a pack of its own.
// A material that two or more rooms use belongs in one of these groups, with others that the same rooms want. build.mjs says so if one has no group yet.
import fs from 'fs';
const GROUPS = {
  holiday: 'atlas_holiday',
  fair: 'atlas_fair trodden funfloor',
  every: 'plastic paint wood tape plaster knit card road fabric brick rubber',   // nearly every room
  parquet: 'herring', floors: 'planks stone', quilts: 'quilt marble', tiles: 'wtile check hex +data/kitchen_near +data/kitchen_near_h', rugs: 'rug', outside: 'atlas3 concrete', grass: 'lawn soil', streets: 'slabs tarmac shingle roomin waves +data/bird_pigeon', paths: 'paving sand', lanes: 'atlas2 acarpet lane', seats: 'atlasn vinyl', garage: 'atlas5', shelf: '+data/opening', cars: '+data/cars +data/cars2 +data/cars5 +data/cars6 +data/cars7',
}, JOIN = { longway_drain: 'longway_market' };   // two places that follow each other on the same course
const MIN = 1048576 + 4096;
export function plan(loose) {
  const json = f => JSON.parse(fs.readFileSync(`public/data/${f}.json`)), rooms = fs.readdirSync('public/data').filter(f => /^mats_.*\.json$/.test(f)).map(f => f.slice(5, -5)), users = {}, need = {}, use = (u, id) => { if (loose[u]) { (users[u] ||= new Set()).add(id); return [u]; } return []; }, big = u => loose[u].length > 1048576;
  for (const r of rooms) {
    const J = json(r), M = json('mats_' + r), atlas = J.props && J.props.some(q => q.k === 'can' || q.k === 'block'), P = J.parts ? J.parts.map(p => [`${r}_${p.id}`, p.meshes, M[p.id]]) : [[r, J.meshes, M]], first = P[0][0];
    const own = P.map(([id, meshes, mats]) => [...new Set(meshes.map(m => mats[m.m].tex))].filter(k => k !== 'plain').flatMap(k => k === 'atlas' ? use('tex/art_a.webp', id) : [...use(`tex/${k}_a.webp`, id), ...use(`tex/${k}_n.webp`, id)]).concat(Object.keys(loose).filter(u => u.startsWith(`data/${id}_`) || u === `data/${id}.bin`).flatMap(u => use(u, id))));
    own[0].push(...Object.keys(loose).filter(u => /^img\/hood_/.test(u) && (u.match(/^img\/hood_([a-z]+)_/) || [0, 'button'])[1] === r).flatMap(u => use(u, first)));   // the drawn map of an open place (src/open/map.js)
    need[r] = [...own.slice(0, 2).flat(), ...[`data/${r}.json`, `data/${r}.bin`, `data/mats_${r}.json`].flatMap(u => use(u, first)), ...(atlas ? use('tex/art_a.webp', first) : [])];
  }
  for (const r of rooms) { const b = json(r).base; if (b) need[r] = [...new Set([...need[r], ...need[b]])]; }   // the same place in other light takes most of it from there
  const L = new Map(), taken = new Set(), into = (n, u) => { if (!loose[u] || taken.has(u)) return; if (!L.has(n)) L.set(n, []); L.get(n).push(u); taken.add(u); }, size = n => L.get(n).reduce((a, u) => a + loose[u].length, 0);
  for (const n in GROUPS) for (const k of GROUPS[n].split(' ')) if (k[0] === '+') for (const e of ['webp', 'm4a', 'bin', 'json']) into(n, `${k.slice(1)}.${e}`); else { into(n, `tex/${k}_a.webp`); into(n, `tex/${k}_n.webp`); }
  for (const u in users) if (!big(u) && !taken.has(u)) { const [r, more] = users[u]; if (more && u.startsWith('tex/')) console.log(`packs.mjs: ${u} is used in ${[...users[u]].join(', ')}. It lies with ${r} until it gets a group`); into(JOIN[r] || r, u); }
  // too small by itself: take the smallest of the room's big files along
  for (const n of L.keys()) while (size(n) < MIN) { const u = Object.keys(users).filter(u => !taken.has(u) && users[u].has(n) && users[u].size === 1).sort((a, b) => loose[a].length - loose[b].length)[0]; if (!u) { console.log(`packs.mjs: ${n} has only ${size(n)} bytes, hostthis will store it again with every release`); break; } into(n, u); }
  return { packs: [...L].sort((a, b) => a[0] < b[0] ? -1 : 1), need };
}
