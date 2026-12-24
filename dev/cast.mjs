// The cast of the open story on a street of its own, for the tests of single characters (dev/s/duck.mjs and so on). Needs the page of `node build.mjs --mock`, because that one hands out its three.js.
// The class is bundled here, so a character can be looked at before any place uses it, and its shape comes straight from public/data.
import * as es from 'esbuild'; import fs from 'fs'; import * as T from 'three';
const three = { name: 'three', setup(b) { b.onResolve({ filter: /^three$/ }, () => ({ path: 'three', namespace: 'page' })); b.onLoad({ filter: /.*/, namespace: 'page' }, () => ({ contents: `const T = window.__sh.toys.T; export const { ${Object.keys(T).filter(k => /^[A-Za-z_]\w*$/.test(k)).join(', ')} } = T;` })); b.onResolve({ filter: /^@dimforge/ }, () => ({ path: 'rapier', namespace: 'none' })); b.onLoad({ filter: /.*/, namespace: 'none' }, () => ({ contents: 'export default {};' })); } };
export const bundle = async files => (await es.build({ stdin: { contents: files.map(f => `export * from './src/open/${f}';`).join('\n') + `export { beast } from './src/open/beast.js'; export * as T from 'three';`, resolveDir: '.' }, plugins: [three], bundle: true, format: 'iife', globalName: 'CAST_', write: false, define: { __ASSETS: '{}', __FILES: '[]', __NEED: '{}', __V: '"x"', __MOCK: 'true' }, logLevel: 'error' })).outputFiles[0].text;
export const SPOT = { x: 0, y: 6, z: -160 };   // the pavement in front of your house
// a page on the street, everybody at home, your car on the pavement. W: what the tests use
export async function street({ open }, files, at = SPOT) {
  const p = await open('Robin', { races: 2, seen: {}, tale: 99, vol: 0 }); await p.route(/\/data\/[a-z]+_[a-z]+\.(json|bin)/, (r, q) => { const f = 'public' + new URL(q.url()).pathname; return fs.existsSync(f) ? r.fulfill({ body: fs.readFileSync(f), contentType: 'application/octet-stream' }) : r.continue(); }); await p.scr('home'); if (!await p.evaluate(() => !!__sh.toys)) throw new Error('build with node build.mjs --mock first');
  await p.evaluate(() => { __sh.freeze(true); __sh.app.open(1); }); await p.till(() => __sh.app.match && !__sh.app.match.busy && __sh.app.match.sq); await p.addScriptTag({ content: await bundle(files) });
  await p.evaluate(at => {
    const M = __sh.app.match, S = M.sess; M.free(); M.shy = () => true; M.think = () => { }; M.live = dt => { W.t += dt; for (const f of W.L) f(dt); }; M.nosy.mode('sit'); M.sq.p.set(-900, 6, 0); M.put(S.me, { ...at, yaw: 0 }); const W = window.W = { M, S, at, L: [], D: S.draw, t: 0 }; S.draw = () => { }; document.getElementById('ui').style.display = 'none'; for (const e of document.querySelectorAll('#fog,#tale,#hud,#thumbs')) e.style.display = 'none';
    // time goes on without a picture, and one picture from a to b
    W.go = (t, h = 1 / 60) => { for (let i = Math.round(t / h); i > 0; i--) __sh.step(h, 1); }; W.see = (a, b, fov = 45, dt = 1 / 60) => { S.shot = (d, C) => { C.up.set(0, 1, 0); C.position.set(...a); C.lookAt(...b); C.fov = fov; C.updateProjectionMatrix(); C.updateMatrixWorld(); }; M.turf.tick(true); S.draw = W.D; __sh.step(dt, 1); S.draw = () => { }; W.pic = __sh.core.r.domElement.toDataURL('image/jpeg', .9); };
    W.go(.6);
  }, at); return p;
}
// one picture: camera and what it looks at, both from the spot (ahead, up, right)
export const look = (p, n, a, b, fov, dt) => p.evaluate(([a, b, fov, dt]) => { const q = W.at, w = v => [q.x + v[0], q.y + v[1], q.z + v[2]]; W.see(w(a), w(b), fov, dt); }, [a, b, fov, dt]).then(() => p.shot(n));
// what a body with bones looks like at this moment, reckoned here: heights of its skin inside a box around a place, for the tests that somebody stands on it. In the page: W.skin(body, [x, z], half)
export const tools = p => p.evaluate(() => {
  const T = __sh.toys.T; W.skin = (b, at, half = 1, only) => { const G = b.m.geometry, P = G.attributes.position, I = G.attributes.bi, B = G.attributes.bw, U = b.U, L = [], v = new T.Vector3(); for (let i = 0; i < P.count; i++) { let x = 0, y = 0, z = 0; const px = P.getX(i), py = P.getY(i), pz = P.getZ(i); for (let k = 0; k < 4; k++) { const w = B.getComponent(i, k); if (!w) continue; const j = Math.round(I.getComponent(i, k)) * 3, a = U[j], c = U[j + 1], d = U[j + 2]; x += w * (a.x * px + a.y * py + a.z * pz + a.w); y += w * (c.x * px + c.y * py + c.z * pz + c.w); z += w * (d.x * px + d.y * py + d.z * pz + d.w); } b.g.localToWorld(v.set(x, y, z)); if (!at || Math.abs(v.x - at[0]) < half && Math.abs(v.z - at[1]) < half) L.push([v.x, v.y, v.z]); } return L; };
  W.sane = b => b.B.every(q => [...q.p.toArray(), ...q.q.toArray(), ...q.s.toArray()].every(Number.isFinite)) && b.U.every(v => v.toArray().every(Number.isFinite));
});
// several moments side by side on one sheet: n pictures, dt apart, columns across
export async function strip(p, name, n, dt, a, b, fov, cols = 4, w = 480) {
  const url = await p.evaluate(([n, dt, a, b, fov, cols, w]) => { const q = W.at, o = v => [q.x + v[0], q.y + v[1], q.z + v[2]], C = __sh.core.r.domElement, h = Math.round(w * C.height / C.width), c = document.createElement('canvas'), g = c.getContext('2d'); c.width = cols * w; c.height = Math.ceil(n / cols) * h; for (let i = 0; i < n; i++) { W.go(dt); W.see(o(typeof a === 'string' ? eval(a) : a), o(typeof b === 'string' ? eval(b) : b), fov, 1 / 120); g.drawImage(C, (i % cols) * w, Math.floor(i / cols) * h, w, h); } return c.toDataURL('image/jpeg', .88); }, [n, dt, a, b, fov, cols, w]); W_(p, name, url);
}
const W_ = (p, name, url) => fs.writeFileSync(`${process.argv[4] || p.out}${name}.jpg`, Buffer.from(url.split(',')[1], 'base64'));
