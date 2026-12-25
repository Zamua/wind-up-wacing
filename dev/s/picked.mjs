// the child picks up your car: the whole scene from its own camera, picture by picture, each with a close look at the hand from the same place, and whether the wrist bends no further than a wrist does. EV=.15 seconds between pictures, FROM= TO= only that part, YAW= how the car stands
export default async ({ open, log }) => {
  const E = process.env, ev = +(E.EV || .15), p = await open('Robin', { races: 2, seen: {}, tale: 99, vol: 0 }); await p.scr('home'); await p.evaluate(() => __sh.freeze(true)); await p.evaluate(() => __sh.app.open('park', 1)); await p.till(() => __sh.app.match && !__sh.app.match.busy && __sh.app.match.sess);
  await p.evaluate(yaw => {
    const M = __sh.app.match, S = M.sess, V = __sh.toys.T.Vector3, f = S.draw; window.P_ = { S, M, draw: f, near: null }; S.draw = () => { }; __sh.step(1 / 30, 6); M.free(); M.roam(); M.put(S.me, { x: 1560, y: 8, z: 330, yaw }); const s0 = S.camera; S.camera = function (...a) { const r = s0.apply(this, a), C = __sh.core.cam; if (P_.near) { C.lookAt(P_.near); C.fov = P_.fov; C.updateProjectionMatrix(); C.updateMatrixWorld(); } return r; }; __sh.step(1 / 30, 20); M.scene(M.constructor.ACT.picked(M), 'picked');
    P_.bend = () => { const b = M.child.kid.b.b, d = new V(0, -1, 0), a = new V().copy(b.handR.p).sub(b.foreR.p).normalize(); return Math.acos(d.applyQuaternion(b.handR.q).dot(a)) * 57.3; };
  }, +(E.YAW || 0));
  const L = []; let k = 0; for (let t = 0; t < 22; t += ev) {
    const on = t >= +(E.FROM || 0) && t <= +(E.TO || 99), r = await p.evaluate(([ev, on]) => { const { M, S } = P_, n = Math.round(ev * 60); let w = 0; for (let i = 0; i < n - 1; i++) { __sh.step(1 / 60, 1); w = Math.max(w, P_.bend()); } if (on) { M.turf.tick(true); S.draw = P_.draw; } __sh.step(1 / 60, 1); S.draw = () => { }; return { mode: M.mode, w, fade: M.fade }; }, [ev, on]); if (r.mode !== 'scene') break; L.push([t, r.w]); if (!on || r.fade > .9) continue;
    const n = String(k++).padStart(2, '0'); await p.shot('a' + n); await p.evaluate(() => { const { M, S } = P_, h = M.child.kid.hand[0], C = __sh.core.cam; P_.near = h.clone(); P_.fov = Math.max(4, Math.atan(6.5 / C.position.distanceTo(h)) * 114.6); S.draw = P_.draw; __sh.step(1e-4, 1); S.draw = () => { }; P_.near = null; }); await p.shot('b' + n); log(n, t.toFixed(2), `wrist ${r.w.toFixed(0)}`);
  }
  const m = L.reduce((a, b) => b[1] > a[1] ? b : a); log(m[1] < 45 ? 'ok  ' : 'BAD ', `the wrist bends ${m[1].toFixed(0)} degrees at most, ${m[0].toFixed(1)} s in, ${L.length} pictures`);
};
