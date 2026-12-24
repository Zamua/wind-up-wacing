// Car bowling: eight lanes side by side, everybody at the same time. Drive up behind your ball, push it, let the spring go at the right moment, leave the ball and race it down the lane. Whatever falls counts, whether the ball or the car did it.
// Every machine works out its own car, its ball and the pins on its lane, and says how many fell. The other lanes are played here as well, for the eye; what their owners say counts.
import { V, add, sub, clamp, sat, rng, lerp } from './math.js'; import { DT } from './world.js'; import { RIDE } from './car.js'; import { Versus } from './versus.js';
// x runs down the lanes. line: the end of the approach, pin: the first pin, end: where a lane ends and the pit begins, W: how wide a lane is, by: from one lane to the next
export const LANE = { line: 0, pin: 162, end: 196, W: 22, by: 28, gut: 3.3, low: -12, car: -112, ball: -96, r: 2.5, sp: 6.1, row: 5.28, ph: 8.8, pr: 1.32, m: 1.5, mp: .12, pe: .6, damp: .06 };
const MID = [3, 4, 2, 5, 1, 6, 0, 7];   // the lanes from the middle outwards
export const SPOTS = []; for (let i = 0; i < 4; i++) for (let k = 0; k <= i; k++) SPOTS.push([LANE.pin + i * LANE.row, (k - i / 2) * LANE.sp]);
export const PINP = [[0, .66], [.07, .80], [.24, 1], [.33, 1], [.46, .82], [.62, .50], [.74, .42], [.86, .54], [.93, .52], [1, .2]];   // the outline of a pin: height and width as parts of its own
const BAR0 = 152, ss = (a, b, x) => { const k = sat((x - a) / (b - a)); return k * k * (3 - 2 * k); }, up = q => 1 - 2 * (q.x * q.x + q.z * q.z), ID = { x: 0, y: 0, z: 0, w: 1 };
// what clears a lane once its pins are counted, by the time since then: x, and how high it hangs
export const bar = t => ({ x: BAR0 + (LANE.end + 3 - BAR0) * (ss(.55, 1.5, t) - ss(2.0, 2.6, t)), y: 2.1 + 30 * (1 - ss(.1, .5, t) + ss(1.55, 1.95, t)) });
export const DROP = 1.15, high = t => 27 * (1 - ss(.1, DROP - .1, t));   // and how high the new pins hang while they are let down
export class Bowl extends Versus {
  field() { return null; }
  starts() { return new Map(this.cars.map((c, i) => [c, { x: LANE.car, z: this.z(i), a: 0 }])); }
  // people get the lanes in the middle, toys those next to them
  z(i) { const k = this.lane_ || (this.lane_ = [...this.cars].sort((a, b) => !!a.toy - !!b.toy || a.id - b.id).map(c => c.id)); return (MID[k.indexOf(i)] - 3.5) * LANE.by; }
  constructor(w, kind, cars, o) {
    super(w, kind, cars, o); const { R } = this.w, W = w.w; this.n = 0; this.st = 'line'; this.tt = 0; this.who = cars.map(c => c.id); this.at = Array.from({ length: 6 }, () => (this.r() * 2 - 1) * 6.5); this.seed = o.seed || 1; const c = LANE, hull = new Float32Array([0, 2, 3, 5, 8, 9].map(i => PINP[i]).flatMap(([y, q]) => Array.from({ length: 8 }, (_, a) => [Math.cos(a * Math.PI / 4) * q * c.pr, (y - .5) * c.ph, Math.sin(a * Math.PI / 4) * q * c.pr]).flat()));
    for (let k = 0; k < 8; k++) w.fixed(R.ColliderDesc.cuboid((c.end - c.line) / 2, .5, c.W / 2).setTranslation((c.end + c.line) / 2, -.488, (k - 3.5) * c.by), 'wood');   // one smooth board per lane: on the many small triangles of the floor a pin would never quite stand still
    this.lanes = cars.map((q, i) => {
      const z = this.z(i), ball = W.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(c.ball, c.r + .02, z).setCcdEnabled(true).setLinearDamping(c.damp).setAngularDamping(.02)); W.createCollider(R.ColliderDesc.ball(c.r).setMass(c.m).setFriction(.35).setRestitution(.12).setCollisionGroups((513 << 16) | 0xffff), ball);
      W.createCollider(R.ColliderDesc.cuboid(.12, 1.3, .95).setTranslation(q.half - .40, 2.2 - RIDE, 0).setDensity(0).setFriction(0).setRestitution(0).setFrictionCombineRule(R.CoefficientCombineRule.Min).setCollisionGroups((512 << 16) | 512), q.body);   // what the ball rests against: the nose itself is so low that it would get under the ball
      const I = c.mp * (c.pr ** 2 * .22 + c.ph ** 2 / 15), pins = SPOTS.map(([x, dz]) => { const b = W.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(x, c.ph / 2 + .01, z + dz).setLinearDamping(.1).setAngularDamping(.3)); W.createCollider(R.ColliderDesc.convexHull(hull).setDensity(0).setFriction(.35).setRestitution(c.pe).setCollisionGroups((1 << 16) | 0xffff), b); b.setAdditionalMassProperties(c.mp, V(0, -.1 * c.ph, 0), V(I, c.mp * c.pr ** 2 * .4, I), ID, true); b.sleep(); return { b, x, z: z + dz, hit: 0 }; });
      const bar = W.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(BAR0, 40, z)); W.createCollider(R.ColliderDesc.cuboid(.7, 1.9, c.W / 2 - .3).setFriction(.3).setCollisionGroups((1 << 16) | 3), bar);
      return { c: q, z, ball, bar, pins, got: [], net: null, held: 0, over: 0, slow: 0, still: 0, mask: 0, told: false, sent: 0 };
    }); for (const L of this.lanes) L.c.v_.lane = L;
  }
  get me_() { return this.cars; } lane(c) { return this.lanes[c.id]; } total(L) { return L.got.reduce((a, b) => a + (b || 0), 0); }
  line() { for (const c of this.cars) this.back(c); if (this.lanes) this.rack(); }
  back(c) { const h = this.home.get(c); this.put(c, { ...h, z: h.z + (this.at && !this.over ? this.at[this.n % 6] : 0) }); }   // right behind the ball, which lies somewhere else for every throw
  // ten pins and the ball, everybody behind it
  rack() {
    const c = LANE; this.set = false; for (const L of this.lanes) {
      L.bar.setTranslation(V(BAR0, 32, L.z), true);
      const on = this.who.includes(L.c.id), b = L.ball; for (const p of L.pins) { p.hit = 0; p.b.setTranslation(V(p.x, c.ph / 2 + .02, p.z), false); p.b.setRotation(ID, false); p.b.setLinvel(V(), false); p.b.setAngvel(V(), false); p.b.sleep(); }
      b.setTranslation(V(c.ball, c.r + .01, L.z + this.at[this.n % 6]), true); b.setRotation(ID, true); b.setLinvel(V(), true); b.setAngvel(V(), true); if (!on) b.setTranslation(V(c.ball - 10, c.low - 30, L.z), false); b.setEnabled ? b.setEnabled(on) : 0; Object.assign(L, { on, net: null, held: 0, left: 0, over: 0, slow: 0, still: 0, mask: 0, told: !on, sw: 0, crash: 0, hereT: 0, idle: 0, gball: 0, fired: 0, gutter: 0 }); L.c.limp = on ? 0 : 1e9; L.c.v_.wound = on ? 3 : 0; L.c.level = on ? 3 : 0; L.c.boost = 0;
    }
  }
  lower(h) { for (const L of this.lanes) for (const p of L.pins) { p.b.setTranslation(V(p.x, LANE.ph / 2 + .02 + h, p.z), h > 0); p.b.setLinvel(V(), h > 0); p.b.setAngvel(V(), h > 0); if (!h) p.b.sleep(); } this.set = !h; }
  start() { this.on = true; this.go(); } go() { if (!this.set) this.lower(0); this.st = 'go'; this.tt = 0; this.ev.push(['throw', this.n, this.who]); }
  // the spring: into the ball, as long as it is on your nose, or for yourself
  fire(c) { const L = this.lane(c); if (!this.on || this.st !== 'go' || !c.v_.wound || !L.on || c.v_.out) return false; c.v_.wound = 0; L.fired = L.held ? 1 : 2; c.level = 3; c.release(); return true; }
  heard(e) {
    const [k, a, b, d] = e; if (k === 'balls') { for (const [i, x, y, z, vx, vy, vz] of a) { const L = this.lanes[i]; if (L && L.c.remote) L.net = { p: V(x, y, z), v: V(vx, vy, vz), age: 0 }; } return; }
    if (k === 'pins') { const L = this.lanes[a]; if (!L || b !== this.n || L.got[b] !== undefined) return; L.got[b] = d; L.c.v_.score = this.total(L); L.told = true; this.ev.push(['pins', L.c, d]); return; }
    if (k === 'next') { if (a <= this.n) return; this.sheet(d); this.n = a; this.who = b; this.st = 'line'; this.tt = 0; for (const c of this.cars) this.back(c); this.rack(); this.ev.push(['next', a, b]); return; }
    if (k === 'over' && !this.over) { this.sheet(d); for (const c of this.cars) { this.put(c, this.home.get(c)); c.limp = 0; } super.heard(e); return; } super.heard(e);
  }
  // the whole sheet as the host has it, in case a word got lost on the way
  sheet(d) { this.lanes.forEach((L, i) => { if (d && d[i]) L.got = d[i].map(v => v ?? undefined); else if (L.on && L.got[this.n] === undefined) L.got[this.n] = 0; L.c.v_.score = this.total(L); }); }
  locate(c, dt) {
    c.lat = c.offK = c.s = c.idx = c.lost = 0; c.w_ = 1e3; c.cut = null; if (dt <= 0) return false; const p = c.p, L = this.lanes && this.lane(c); if (!L) return false;
    if (this.over || this.st === 'line') { const v = c.body.linvel(); if (c.ground > 1) c.body.setLinvel(V(this.over ? v.x * (1 - dt * 1.6) : 0, v.y, this.over ? v.z * (1 - dt * 1.6) : 0), true); return false; }
    if (p.x > LANE.end && p.y < -4 || p.y < LANE.low - 6) { c.limp = Math.max(c.limp, 9); return false; }
    if (p.x < LANE.line && p.y < -5) this.back(c);   // off the back of the approach
    if (p.x > LANE.line && p.x < LANE.end && p.y < -.6) { if (!L.gutter) { L.gutter = 1; c.events.push(['gutter']); } const z = Math.round((p.z - LANE.by / 2) / LANE.by) * LANE.by + LANE.by / 2, y = c.f.z; c.push(V((24 - c.v.x) * 1.6 * dt, 0, ((z - p.z) * 14 - c.v.z * 6) * dt)); c.body.applyTorqueImpulse(V(0, (y * 9 * Math.sign(c.f.x || 1) - c.w.y * 2) * c.m * dt, 0), true); }   // a gutter carries you along
    if (p.x > 1 && p.x < LANE.end && p.y > -.6 && p.y < 1.6) { const z = (Math.round(p.z / LANE.by - .5) + .5) * LANE.by, d = p.z - z, g = Math.sign(d), o = Math.abs(d) - (LANE.W / 2 - 3.2); if (o > 0 && o < 3.6) c.push(V(0, 0, -g * (o * 17 + Math.max(0, c.v.z * g) * 6) * dt)); }   // the raised edge again, for a car
    if (c.flip > .9) { c.flip = 0; this.stat.flips++; if (p.y > -1) { const a = Math.atan2(c.f.z, c.f.x), v = c.body.linvel(); this.put(c, { x: p.x, z: p.z, a }); c.body.setLinvel(V(v.x, 0, v.z), true); } } return false;
  }
  // the Reset button: before the line both of you go back to where the throw began, on the lane only the car is put on its wheels
  fix(c) { c.flip = 0; const L = this.lanes && this.lane(c); if (!L || !c.p || this.over || this.st !== 'go' || !L.on || L.told || c.p.y < -2 && c.p.x > LANE.line) return; if (L.p && L.p.x < LANE.line && !L.crash) { this.back(c); this.again(L); } else if (c.p.x < LANE.pin - 8) this.put(c, { x: Math.max(4, c.p.x), z: clamp(c.p.z, L.z - 6, L.z + 6), a: 0 }); }
  again(L) { const b = L.ball; b.setTranslation(V(LANE.ball, LANE.r + .01, L.z + this.at[this.n % 6]), true); b.setLinvel(V(), true); b.setAngvel(V(), true); L.p = b.translation(); L.v = V(); L.left = L.over = L.slow = L.gball = 0; L.c.v_.wound = 3; L.fired = 0; }
  before() {
    super.before(); if (!this.lanes) return; this.tt += DT; const c = LANE; if (this.st === 'line' && this.on && this.tt > 1.5) this.go();
    if (this.st === 'line' && !this.set) this.lower(this.tt < DROP ? high(this.tt) : 0);
    for (const L of this.lanes) {
      if (L.on && L.told && this.st === 'go') { L.sw += DT; const B = bar(L.sw), P = V(B.x, B.y, L.z); L.bar.setNextKinematicTranslation(P); }
      const b = L.ball; L.p = b.translation(); L.v = b.linvel(); if (!L.on) continue; L.held = 0; const q = L.c;
      if (q.remote) { const N = L.net; if (N) { N.age += DT; const k = Math.min(.3, N.age + .04), P = V(N.p.x + N.v.x * k, N.p.y + N.v.y * k, N.p.z + N.v.z * k), e = sub(P, L.p), d = Math.hypot(e.x, e.y, e.z); if (d > 7) { b.setTranslation(P, true); b.setLinvel(N.v, true); } else if (N.age < .5) b.setLinvel(V(N.v.x + e.x * 7, L.v.y, N.v.z + e.z * 7), true); } continue; }
      if (this.st !== 'go' || !q.p) continue; const f = q.f, r = q.r, dx = L.p.x - q.p.x, dz = L.p.z - q.p.z, a = dx * f.x + dz * f.z, l = dx * r.x + dz * r.z, D = q.half + c.r;
      // While you push it over the approach the ball stays before the nose and goes where the nose goes. That help ends with the approach
      if (a > D - 1.8 && a < D + 1.8 && Math.abs(l) < 3.2 && q.input.gas > .1 && L.p.y < c.r + 1.5) { const k = 1 - sat((L.p.x + 9) / 9); if (k > 0) { L.held = 1; const vl = L.v.x * r.x + L.v.z * r.z, want = q.v.x * r.x + q.v.z * r.z - (q.w ? q.w.y : 0) * a, F = clamp((-l * 110 + (want - vl) * 19) * k, -160, 160) * c.m * DT; b.applyImpulse(V(r.x * F, 0, r.z * F), true); } }
      if (L.held && !q.ai) q.input.steer *= .62;   // with a heavy ball before it a car turns slowly, and that makes aiming possible
      // the edge of a lane is a little raised: a ball that only drifts towards the gutter runs along it, one that was sent there falls in
      if (L.p.x > 0 && L.p.x < c.end && L.p.y > c.r - .6 && L.p.y < c.r + .6) { const d = L.p.z - L.z, g = Math.sign(d), o = Math.abs(d) - (c.W / 2 - 3); if (o > 0 && o < 3) b.applyImpulse(V(0, 0, -g * (o * 5 + Math.max(0, L.v.z * g) * 3.4) * c.m * DT), true); }
      if (!L.held && L.p.x > 2 && !L.left) L.left = this.tt;
    }
  }
  after() { super.after(); if (!this.lanes || this.st !== 'go') return; for (const L of this.lanes) if (L.on) this.watch(L); this.sent = (this.sent | 0) + 1; if (this.sent % 10 === 0) { const M = []; for (const L of this.lanes) if (L.on && !L.c.remote && !(L.over > .4)) { const p = L.p, v = L.v, r = x => Math.round(x * 100) / 100; if (this.sent % 40 === 0 || Math.hypot(v.x, v.y, v.z) > .4) M.push([L.c.id, r(p.x), r(p.y), r(p.z), r(v.x), r(v.y), r(v.z)]); } if (M.length) this.tell(['balls', M]); } if (this.sent % 150 === 0 && !this.auth()) for (const L of this.lanes) if (L.on && L.told && !L.c.remote) this.tell(['pins', L.c.id, this.n, L.got[this.n]]); }
  // what has fallen on a lane, and whether that was all
  watch(L) {
    if (L.told) { L.p = L.ball.translation(); L.v = L.ball.linvel(); return; } const c = LANE, p = L.ball.translation(), v = L.ball.linvel(), q = L.c, w = q.p; let n = 0, busy = 0; L.p = p; L.v = v; 
    for (let i = 0; i < 10; i++) { const P = L.pins[i], b = P.b; if (b.isSleeping()) { if (L.mask >> i & 1) n++; continue; } const t = b.translation(), u = b.linvel(), s = Math.abs(u.x) + Math.abs(u.y) + Math.abs(u.z), g = b.angvel(); if (up(b.rotation()) < .8 || t.y < c.ph / 2 - 1) { if (!(L.mask >> i & 1)) { L.mask |= 1 << i; P.hit = this.tt; if (!L.crash) { L.crash = this.tt; this.ev.push(['crash', q, V(P.x, 3, P.z)]); } } n++; if (t.x < c.end + 2 && s > 3 && L.over < 2.5) busy = 1; } else if (s > .7 || Math.abs(g.x) + Math.abs(g.z) > .3) busy = 1; }
    L.n = n; if (!q.remote && p.x < c.line && (p.y < -3 || p.x < -190 || Math.abs(p.z - L.z) > 60)) return this.again(L);   // it rolled off somewhere behind the line: there it lies again
    if (p.x > c.line && p.x < c.end && p.y < .8 && !L.gball) { L.gball = 1; this.ev.push(['gball', q]); } if (p.x < 0) L.gball = 0;
    L.slow = Math.hypot(v.x, v.z) < 1.2 && p.x > c.line ? L.slow + DT : 0; const out = p.x > c.end || p.y < -5 || L.slow > .8; L.over = out ? L.over + DT : 0; const here = w && (w.x > c.end - 6 || w.y < -4); L.idle = w && Math.abs(q.speed) < 1.2 ? (L.idle || 0) + DT : 0; L.still = busy ? 0 : L.still + DT;
    if (q.remote) return; const all = n === 10, stop = L.idle > 1.6 && w && w.x > c.pin - 6, late = this.tt > 22, done = late || out && ((here || stop) && (L.still > .5 || L.over > 2.8 && L.hereT > 1.4) || L.over > 6); L.hereT = here || stop ? (L.hereT || 0) + DT : 0;
    if (done || all && this.tt - L.crash > .5) this.say(['pins', q.id, this.n, n]);
  }
  judge() {
    if (this.over || !this.lanes) return; if (this.st !== 'go') return; const L = this.lanes.filter(L => L.on), all = L.every(l => l.got[this.n] !== undefined); if (!all && this.tt < 27) return; this.rest = (this.rest || 0) + DT; if (this.rest < (this.idle() ? 1.2 : 2.1)) return; this.rest = 0;
    for (const l of L) l.got[this.n] ??= 0; const T = this.g.throws, n = this.n + 1, S = this.lanes.map(l => Array.from(l.got, v => v ?? null)); if (n < T) return this.say(['next', n, this.who, S]); const best = Math.max(...L.map(l => this.total(l))), top = L.filter(l => this.total(l) === best).map(l => l.c.id); if (top.length > 1 && n < T + 2) return this.say(['next', n, top, S]); this.say(['over', top, this.cars.map(c => this.total(this.lane(c))), S]);   // as many pins as somebody else: one more throw, just for them
  }
  rank() { return [...this.cars].sort((a, b) => this.total(this.lane(b)) - this.total(this.lane(a)) || a.id - b.id); }
  snap() { return { t: this.t, bowl: 1, n: this.n, who: this.who, st: this.st, tt: this.tt, got: this.lanes.map(L => L.got), over: this.over }; }
  load(o) { this.on = !o.over; this.t = o.t; this.n = o.n; this.who = o.who; this.lanes.forEach((L, i) => { L.got = (o.got[i] || []).map(v => v ?? undefined); L.c.v_.score = this.total(L); }); this.rack(); this.st = o.st; this.tt = o.tt; this.over = o.over; for (const L of this.lanes) if (L.got[this.n] !== undefined) L.told = true; }
}
// ---- the computer drivers: line the ball up, push, let go, and take what the ball will miss
export function think(B, dt, go) {
  const { c, P } = B, I = c.input, L = P.lane(c), k = LANE; I.drift = false; I.brake = 0; if (!go || P.over || P.st !== 'go' || !L.on || !c.p) { I.gas = 0; I.brake = c.speed > 1 ? .5 : 0; I.steer = 0; B.plan = null; return; }
  if (!B.plan || B.plan.n !== P.n) { const s = clamp((1.12 - B.skill) / .30, 0, 1), g = () => B.r() + B.r() + B.r() - 1.5; B.plan = { n: P.n, wait: .15 + B.r() * .5, za: (B.r() < .5 ? 1 : -1) * 1.7 + g() * (1.8 + s * 8.6), fire: -46 + B.r() * 34, leave: 3 + B.r() * 14, zc: 0, err: g() * (.02 + s * .08) }; }
  const p = c.p, b = L.p, v = L.v, Q = B.plan; if (!b || P.tt < Q.wait) { I.gas = 0; I.steer = 0; return; } if ((B.next -= dt) > 0) return; B.next = .05;
  let tx, tz; const a = b.x - p.x, zA = L.z + Q.za, push = !L.left && p.x < Q.leave && a > 0; I.gas = 1;
  if (push) { const X = k.pin, d = Math.atan2(zA - b.z, X - b.x), far = a > 7 ? 1 : 0; tx = far ? b.x - Math.cos(d) * 4 : p.x + Math.cos(d) * 9; tz = far ? b.z - Math.sin(d) * 4 * (a / 8) : p.z + Math.sin(d) * 9 + (b.z - p.z - Math.sin(d) * a) * .5; if (L.held && p.x > Q.fire) P.fire(c); }
  else if (b.x > k.end || L.over > .3 || b.x < p.x - 40) { tx = p.x + 14; tz = Q.side ? Q.zc : L.z; }
  else { if (!Q.side) { const zE = clamp(b.z + v.z / Math.max(8, v.x) * (k.pin - b.x), L.z - 12, L.z + 12) - L.z; Q.side = zE > .3 ? -1 : zE < -.3 ? 1 : B.r() < .5 ? 1 : -1; Q.zc = L.z + clamp(zE + Q.side * (5.4 + B.r() * 1.6), -7.6, 7.6); } const near = Math.abs(a) < 8 && Math.abs(b.z - Q.zc) < k.r + 1.5; tx = p.x + 13; tz = near ? b.z + Q.side * (k.r + 2.3) : Q.zc; if (c.v_.wound && b.x > p.x + 14) P.fire(c); }
  const zmax = p.x > -4 ? k.W / 2 - 1.8 : 40; tz = clamp(tz, L.z - zmax, L.z + zmax); const e = Math.atan2(tz - p.z, tx - p.x) - Math.atan2(c.f.z, c.f.x) + Q.err * Math.sin(P.tt * 1.3 + B.jit), yr = -(c.w ? c.w.y : 0); I.steer = clamp(e * 3 - yr * .30, -1, 1);
}
