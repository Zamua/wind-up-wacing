// The trip: which place you are in, which one shows through an opening, and how you get from one into the other without noticing that they are two.
// Every place has a scene, a physics and a session of its own (place.js). cur: where you are. side: the place behind the nearest opening. It comes into being while you drive about: fetched, built a little with each picture, its pictures poured into the graphics card in strips, everything drawn once where nobody sees it. From then on it lives beside you whenever one can look in.
// You go over when the camera goes through the opening, not the car: the car drives the last bit on a piece of ground that both places have, 40 units of it.
import * as T from 'three'; import { Hud } from '../tale/hud.js'; import { Look } from '../look.js'; import { song } from '../tale/sound.js'; import { hush, music } from '../audio.js'; import { loadBeside, leaveRoom, fetchAhead } from '../load.js'; import { Pane } from '../gfx/pane.js';
import { Map_ } from './map.js'; import { DOORS, gate } from './doors.js'; import { PLACES } from './places.js'; import { log, note, anew, live } from './log.js'; import { tune } from './tune.js';
const NEAR = 620, SEE = 900, HEAR = 170, WORK = 2.5, ALL = new T.Vector4(0, 0, 0, 1), v3 = p => new T.Vector3(p.x, p.y, p.z), sat = x => Math.min(1, Math.max(0, x)), far = (A, p) => Math.hypot(A[0] - p.x, A[2] - p.z);
// Some openings lie deep in a tunnel (doors.js, len). in_t: is that point in the tunnel, and not on the road above it? way: how far one still has to drive, which is by way of the tunnel's mouth, however close the opening lies under the wheels. Once in there no other opening comes before it
const in_t = (D, w, p) => Math.abs(D.past(p, w)) < D.len && D.within(p, -1.5, w), into = (D, w, p, e) => D.len ? in_t(D, w, p) : D.within(p, e, w);
const way = ([D, w, , A], p) => { const F = w > 0 ? D.n : D.m; return !D.len ? far(A, p) : in_t(D, w, p) ? far(A, p) / 9 : D.len + far([A[0] - F[0] * w * D.len, 0, A[2] - F[1] * w * D.len], p); };
const SAME = ['steer', 'ground', 'air', 'wind', 'level', 'boost', 'boostK', 'drift', 'driftT', 'slipA', 'speed', 'surf', 'flip', 'limp', 'firm', 'firmly', 'slick', 'sticky', 'calm', 'runup', 'pace', 'tow', 'vyOld', 'ghost', 'over'];   // of a car (sim/car.js), besides where it is and how it moves
const made = id => PLACES[id] && !!__ASSETS[`data/${PLACES[id].D.room}.json`];   // a place nobody has built yet: its door is shut, or one would wait in front of it for ever
export class Trip {
  static DOORS = DOORS; static PLACES = PLACES; static gate = gate; static tune = tune;   // for the tests
  constructor(app, core, kit, ui) { Object.assign(this, { app, core, kit, ui, W: 2, cur: null, side: null, bound: null, late: 0, t: 0 }); this.home = core.scene; this.hud = new Hud(null); this.gaze = new Look(core.r.domElement); this.map = new Map_(this.hud, () => this.cur.big(), k => this.cur ? this.cur.pick(k) : false, () => this.cur.tune_()); }
  // open(): go on where you were. open('square', 3): that place at that step. open(3): the same in the street. open(0): all over again
  async begin(id, k) { live.on = this; if (typeof id === 'number') { k = id; id = 'button'; } if (id === 'button' && k === 0) anew(); const L = log(), on = id === undefined; if (on) id = PLACES[L.at] ? L.at : 'button'; const P = this.cur = this.hud.T = this.app.match = new PLACES[id](this); await P.begin(k ?? L.k[id] ?? 0, on); }
  // that is where you are now
  here(P, by) { const L = log(); L.at = P.id; if (by) L.by = by; this.t = 0; this.look_ = 0; this.far = new Set(); note(); }
  last(id) { const q = log().pos; return q && q[0] === id ? { x: q[1], y: q[2], z: q[3], yaw: q[4] } : null; }
  gates(id) { const L = log(), G = []; for (const D of DOORS) { if (!D.open(L)) continue; if (D.from === id && made(D.to)) G.push([D, 1, D.to, D.a]); if (D.to === id && !D.once && made(D.from)) G.push([D, -1, D.from, D.b]); } return G; }
  // in the tunnel of one of the openings, where one needs lamps by day too
  inside(P, p) { return DOORS.some(D => D.len && (D.from === P.id && in_t(D, 1, p) || D.to === P.id && in_t(D, -1, p))); }
  near(P, r) { const p = P.sess.me.v.mid; return this.gates(P.id).some(g => way(g, p) < r); }
  // ---- the place next door
  // its files lie ready before anybody comes near. An opening may open later on: that is looked at again and again, and after a while the places behind closed ones are fetched as well
  ahead(P) {
    if (this.t < this.look_) return; this.look_ = this.t + 1; const L = [...this.gates(P.id).map(g => g[2]), ...P.next()]; if (this.t > 30) for (const D of DOORS) if (D.from === P.id) L.push(D.to);
    for (const id of L) if (made(id) && !this.far.has(id)) { this.far.add(id); fetchAhead(PLACES[id].D.room); }
  }
  watch(P, dt) {
    this.t += dt; if (this.t > 4) this.ahead(P);
    const s = P.sess.me.c.spots, q = s && s[s.length - 1]; if (q && q !== this.q_) { this.q_ = q; const r = v => Math.round(v * 100) / 100; log().pos = [P.id, r(q.p.x), r(q.p.y), r(q.p.z), r(Math.atan2(-q.f.z, q.f.x))]; } if ((this.nT = (this.nT || 0) + dt) > 8) { this.nT = 0; note(); }
    if (this.bound || P.mode === 'race' || this.wait > performance.now()) return; const p = P.sess.me.v.mid, N = this.side; let b = null, d = NEAR; for (const g of this.gates(P.id)) { const e = way(g, p); if (e < d) { d = e; b = g; } } if (!b) return; const [D, w, id] = b; if (N && N.D === D) return;
    if (N && N.id === id) { if (N.up) { N.D = D; N.w = w; this.join(N); } return; } if (N && N.D && (D.len && in_t(D, w, p) ? N.D.len && in_t(N.D, N.w, p) : way([N.D, N.w, 0, N.w > 0 ? N.D.a : N.D.b], p) < d * 1.4 + 60)) return; this.bring(id, D, w);
  }
  drop() { const N = this.side; this.side = null; if (!N) return false; if (N.pane) N.pane.dispose(); if (N.place.sess) N.place.stop_(); else N.place.gen++; return true; }
  async bring(id, D, w) {
    const had = this.drop(), P = this.cur, N = this.side = { id, D, w, up: false, place: new PLACES[id](this) }; try { if (had) await leaveRoom(this.core, P.D.room); if (this.side !== N) return; const [A] = await Promise.all([loadBeside(this.core, PLACES[id].D.room), N.place.need()]); if (this.side === N) N.gen = this.build(N, A); } catch (e) { console.warn('next door:', e); if (this.side === N) { this.side = null; this.wait = performance.now() + 2500; } }
  }
  *build(N, A) {
    const B = N.place, { r } = this.core; B.k = log().k[N.id] ?? 0; yield* B.raise(A, true); for (const t of [...Object.values(A.tex.t), ...Object.values(A.tex)]) while (t && t.pour) yield t.pour();
    const C = N.D ? this.eye(N) : this.core.cam.clone(); if (B.turf) for (let i = 0; i < 80; i++) { this.core.cam = C; B.turf.tick(); yield; } const away = B.turf && B.turf.both(), L = [], seen = new Set(), q = []; B.stage_.traverse(o => { if (o.geometry && o.material) L.push(o); }); let all = false;
    for (const o of L) if (!seen.has(o.material)) { seen.add(o.material); q.push(r.compileAsync(o, C)); yield; } Promise.allSettled(q).then(() => { all = true; }); while (!all) yield null;   // the graphics card makes the shaders ready by itself
    this.tiny ||= [0, this.core.q.msaa].map(samples => new T.WebGLRenderTarget(4, 4, { type: this.core.rt.texture.type, samples, depthTexture: new T.DepthTexture(4, 4, T.UnsignedIntType) })); for (const o of L) { const v = o.visible, f = o.frustumCulled; o.visible = true; o.frustumCulled = false; for (const t of this.tiny) { r.setRenderTarget(t); r.render(o, C); } o.visible = v; o.frustumCulled = f; yield; } if (away) away();
  }
  // where one stands when one comes in, for what has to be there first
  eye(N) { const { D, w } = N, B = w > 0 ? D.b : D.a, M = w > 0 ? D.m : D.n, C = this.core.cam.clone(); C.position.set(B[0], B[1] + 3, B[2]); C.lookAt(B[0] + M[0] * w, B[1] + 3, B[2] + M[1] * w); C.updateMatrixWorld(); return C; }
  work(P) {
    const N = this.side; if (!N || N.up || !N.gen || P.mode === 'race') return; const B = N.place, t = performance.now(), most = this.late || this.bound ? 14 : WORK; let q; B.in_(() => { do q = N.gen.next(); while (!q.done && q.value !== null && performance.now() - t < most); }); P.sess.rv.on(); if (q.done) { N.gen = null; N.up = true; if (N.D) this.join(N); if (this.late) { this.late = 0; P.fadeTo = 0; P.fadeV = 2.4; } }
  }
  join(N) { if (N.pane) N.pane.dispose(); N.pane = new Pane(N.D); this.cur.stage_.add(N.pane.m); N.place.stage_.add(N.pane.veil); N.place.sess.me.a = this.cur.sess.me.a; N.pane.veil.material.uniforms.k.value = N.place.ex / this.cur.ex; }
  // somebody is faster than their telephone: the last few steps before an opening take a moment
  hold(P) { const me = P.sess.me, p = me.v.mid, N = this.side; if (P.mode !== 'roam' || N && N.up) return; for (const [D, w] of this.gates(P.id)) { const s = D.past(p, w) * w; if (s > -26 && s < 40 && into(D, w, p, -12)) { if (!this.late) { P.fadeTo = 1; P.fadeV = 3; } this.late = 1; me.c.limp = me.c.firm = .2; return; } } if (this.late) { this.late = 0; P.fadeTo = 0; } }
  // ---- every picture, once everything in it has moved
  paint(P, o, dt) {
    if (P !== this.cur) return; if (dt) { this.watch(P, dt); this.work(P); this.hold(P); this.winds(P, dt); } const C = this.core.cam; let N = this.side; if (N && N.up && N.D && P.mode === 'roam') { const s = N.D.past(C.position, N.w) * N.w; if (s > 0 && s < 70 && into(N.D, N.w, C.position, -10)) { this.over(P, N); P = this.cur; N = this.side; o = { fade: P.fade, ...(P.D.look_ || {}) }; } }
    const way = N && N.up && N.D ? this.sees(P, N, dt) : null; P.sess.draw(way ? { ...o, ...way } : o);
  }
  // black, and the next place is not there yet: a key turns, so that nobody takes it for the end
  winds(P, dt) { this.dark = P.fade > .98 && (this.late || this.bound && !(this.side && this.side.up)) ? (this.dark || 0) + dt : 0; const on = this.dark > .9; if (on !== !!this.key) { this.key = on; document.body.classList.toggle('winds', on); } }
  sees(P, N, dt) {
    const { D, w, pane, place: B } = N, core = this.core, C = core.cam, a = P.sess.me.v, b = B.sess.me.v, A = w > 0 ? D.a : D.b, d = far(A, C.position), M = B.sess.J.meta; pane.m.visible = false; if (d > SEE || D.len && !in_t(D, w, C.position)) return null; pane.over(C, w, M.far || C.far); const on = pane.look(C, w, core.W, core.H); if (dt && (on || d < HEAR)) B.in_(() => B.beside(dt, pane.cam, D, w, P.sess.me), pane.cam); if (!on) return null;
    const s = D.past(a.mid, w) * w, r = B.ex / P.ex; if (Math.abs(s) < 9) this.shine(D, w, a.amb, b.amb, sat(s / 16 + .5), r);
    const LA = P.sess.lights(), LB = B.in_(() => B.sess.lights(), pane.cam), lampAt = s > 0 ? 1 : 0; B.stage_.updateMatrixWorld(); return { lamp: lampAt ? LB[0] : LA[0], way: { own: true, at: 0, lampAt, clip: null, veil: pane.veil, through: { k: 1, cam: pane.cam, rect: pane.rect, crop: true, clip: ALL, mist: 0 }, enter: k => { const X = k ? B : P; core.scene = X.stage_; X.sess.rv.on(); core.setCars(k ? LB : LA); } } };
  }
  // the light on your car: what it gets here slowly becomes what it gets over there, both as the eye sees them
  shine(D, w, a, b, x, r) { const k = x * x * (3 - 2 * x), at = D['six' + w] ||= [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]].map(q => { const t = D.turn({ x: q[0], y: q[1], z: q[2] }, w); return Math.abs(t.y) > .7 ? t.y > 0 ? 2 : 3 : Math.abs(t.x) > .7 ? t.x > 0 ? 0 : 1 : t.z > 0 ? 4 : 5; }); at.forEach((j, i) => { a[i].multiplyScalar(1 - k).addScaledVector(b[j], k * r); b[j].copy(a[i]).divideScalar(r); }); }
  // ---- and over
  over(P, N) {
    const { D, w, pane, place: B } = N, a = P.sess, b = B.sess, o = a.me, q = b.me, c = o.c, e = q.c, X = e.body, C = this.core.cam, mv = p => D.move(p, w), tn = v => D.turn(v, w), sp = x => D.spin(x, w);
    X.setTranslation(mv(c.body.translation()), true); X.setRotation(sp(c.body.rotation()), true); X.setLinvel(tn(c.body.linvel()), true); X.setAngvel(tn(c.body.angvel()), true); for (const k of SAME) e[k] = c[k]; e.n = tn(c.n); e.wheels.forEach((x, i) => { const y = c.wheels[i]; for (const k of ['x', 'on', 'surf', 'slip', 'spin']) x[k] = y[k]; }); Object.assign(e.input, c.input); e.ride = null; e.spots = null; e.at = null; e.events.length = 0; e.read();
    { const I = w > 0 ? D.b : D.a, F = w > 0 ? D.m : D.n; e.base_ = { p: { x: I[0] + F[0] * w * 26, y: I[1], z: I[2] + F[1] * w * 26 }, f: { x: F[0] * w, y: 0, z: F[1] * w }, u: { x: 0, y: 1, z: 0 } }; }
    q.p0 = v3(mv(o.p0)); q.p1 = v3(mv(o.p1)); q.q0 = sp(o.q0); q.q1 = sp(o.q1); q.brk = o.brk; q.lm = o.lm; q.a = o.a; q.v.pv.copy(v3(tn(o.v.pv))); q.v.lean = [...o.v.lean]; q.v.lv = [...o.v.lv]; q.v.keyA = o.v.keyA; for (let i = 0; i < 4; i++) { b.skids.lift(q.idx * 4 + i); a.skids.lift(o.idx * 4 + i); }
    b.acc = a.acc; b.camMode = a.camMode; const K = a.cam, Z = b.cam; for (const k in K) { const v = K[k]; if (['p', 'at', 'a'].includes(k)) Z[k] = v3(mv(v)); else if (['dir', 'up', 'right'].includes(k)) Z[k] = v3(tn(v)); else if (k === 'y') Z.y = mv({ ...K.p, y: v }).y; else if (typeof v !== 'object') Z[k] = v; } Z.cr = null; C.position.copy(v3(mv(C.position))); { const x = sp(C.quaternion); C.quaternion.set(x.x, x.y, x.z, x.w); } C.up.copy(v3(tn(C.up))); C.updateMatrixWorld();
    P.away_(); this.side = { id: P.id, place: P, D, w: -w, up: true, pane }; this.be(B, D.id); B.stage_.add(pane.m); P.stage_.add(pane.veil); pane.veil.material.uniforms.k.value = P.ex / B.ex;
  }
  be(B, by) { this.cur = this.hud.T = this.app.match = this.ui.m = B; this.core.scene = B.stage_; B.sess.rv.on(); this.map.go(B.id); this.here(B, by); B.come_(by); }
  // ---- by air or by bus. travel(): get that place ready, the answer says whether it is. land(): there you are, at: { x, y, z, yaw }
  made(id) { return made(id); }                  // whether there is such a place at all
  travel(id) { this.bound = id; if (!this.side || this.side.id !== id) this.bring(id, null, 1); return () => { const N = this.side; if (!N && !(this.wait > performance.now())) this.bring(id, null, 1); return !!N && N.id === id && N.up; }; }
  land(by, at) { const P = this.cur, N = this.side, B = N.place; this.bound = null; P.play.stop(); P.tws = []; P.away_(); if (N.pane) N.pane.dispose(); this.side = { id: P.id, place: P, D: null, w: 1, up: true, pane: null }; B.sess.me.a = P.sess.me.a; B.sess.camMode = P.sess.camMode; this.be(B, by); if (B.mode === 'roam') B.put(B.sess.me, at || B.spawn()); }
  end() { this.drop(); const P = this.cur; if (P.sess) P.stop_(); else { P.gen++; P.busy = true; P.phase = 'over'; } if (this.tiny) for (const t of this.tiny) { t.depthTexture.dispose(); t.dispose(); } this.core.scene = this.home; this.map.dispose(); this.gaze.dispose(); this.hud.dispose(); song.stop(); hush(); document.body.classList.remove('racing', 'bigMap', 'winds'); music('menu'); note(); if (live.on === this) { live.on = false; live.ended && live.ended(); } }
}
