import { street } from '../cast.mjs';
// do the clown's palms meet when it claps? One clap of the story's opening from three sides, then a clown in a room (Host.claps) by numbers: how far apart the hands are at the moment of the sound. node build.mjs --mock; node dev/play.mjs dev/s/clap.mjs 951x585 /tmp/clap_    PART=host for the second half
export default async ({ open, log }) => {
  if (process.env.PART === 'host') return host({ open, log });
  const p = await open('Robin', { races: 2, seen: {} }); await p.scr('home'); await p.evaluate(() => __sh.freeze(true)); await p.evaluate(() => { __sh.app.story(); }); await p.till(() => __sh.app.match && !__sh.app.match.busy); const all = [];
  for (const [side, e] of Object.entries({ front: [.8, 1.0, -6], above: [.3, 6, -1.2], side: [-6, .6, -1.5] })) for (const dt of side === 'side' ? [.6] : [.6, .65, .75, 2.4]) {
    const d = await p.evaluate(([e, dt]) => { const s = __sh.app.match.show, q = s.F.SHOTS.find(q => q.n === 'hello'); s.sound.at = () => null; s.t = q.t0 + dt; __sh.step(.0001, 1); const C = s.core.cam, G = s.k.gl, [H, L] = G.map(g => g.getWorldPosition(g.position.clone())), M = H.clone().add(L).multiplyScalar(.5), was = s.look; s.look = t => { was.call(s, t); C.up.set(0, 1, 0); C.position.set(M.x + e[0], M.y + e[1], M.z + e[2]); C.lookAt(M.x, M.y + (e[2] < -9 ? 1.5 : 0), M.z); C.fov = 40; C.updateProjectionMatrix(); C.updateMatrixWorld(); }; s.draw(0); s.look(s.t); s.draw(0); s.look = was; return H.distanceTo(L); }, [e, dt]); if (side === 'front') { all.push(d); log(dt, 'hands apart', d.toFixed(2)); } await p.shot(side + dt);
  }
  if (all[0] > .6 || all[2] < 1.6) log('BAD  the hands do not meet, or do not part'); else log('ok   they meet and part');
};
async function host({ open, log }) {
  const p = await street({ open }, []), r = await p.evaluate(() => {
    const h = W.M.clown, L = [], all = [], say = h.say; h.up_('rest'); h.on = null; W.M.far = () => 0; W.go(.5); const d = () => h.k.gl[0].position.distanceTo(h.k.gl[1].position); h.say = (n, o) => { if (n === 'clap') L.push(-1); say.call(h, n, o); };
    h.claps(4); for (let i = 0; i < 90; i++) { __sh.step(1 / 60, 1); all.push(d()); const j = L.indexOf(-1); if (j >= 0) L[j] = d(); } h.pose('rest'); for (let i = 0; i < 90; i++) __sh.step(1 / 60, 1);
    const jump = Math.max(...all.slice(1).map((v, i) => Math.abs(v - all[i]))), rest = d(), n = L.length, at = h.at, c = Math.cos(at.yaw), s = Math.sin(at.yaw); h.claps(4); for (let i = 0; i < 95; i++) __sh.step(1 / 60, 1); W.see([at.x + 11 * c, at.y + 6, at.z - 11 * s], [at.x, at.y + 4.6, at.z], 45); return { L: L.slice(0, n), wide: Math.max(...all.slice(24, 70)), jump, rest };
  });
  await p.shot('host'); log(JSON.stringify(r)); const ok = r.L.length === 4 && r.L.every(v => v < .8) && r.wide > 1.8 && r.rest > 3; log(ok ? 'ok   four claps, each heard when the hands meet' : 'BAD  the claps are off');
}
