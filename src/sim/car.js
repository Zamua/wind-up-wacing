// One toy car: a rigid body on four sprung rays, a tyre model that likes to slide, and a wind-up spring.
import { each } from '../prizes.js';
import { V, add, sub, mul, dot, cross, len, norm, clamp, sat, lerp, flat, rot, qconj, basis } from './math.js';
export const G = 26, RIDE = .62;                                   // the body's origin sits this far above the bottom of the wheels
export const SURF = {                                              // grip, drag, how loud and rough it is
  wood: { mu: 1, drag: 0, rough: .05 }, tile: { mu: .92, drag: 0, rough: .12 }, plastic: { mu: 1.06, drag: 0, rough: .02 }, rug: { mu: .97, drag: .09, rough: .3 }, cloth: { mu: .95, drag: .07, rough: .25 },
  wet: { mu: .5, drag: .10, rough: 0 }, paper: { mu: 1, drag: 0, rough: .08 }, belt: { mu: 1.05, drag: 0, rough: .10 }, ceramic: { mu: .84, drag: 0, rough: 0 }, grass: { mu: .84, drag: 2.3, rough: .35 }, mown: { mu: .95, drag: .02, rough: .14 }, ice: { mu: .30, drag: 0, rough: 0 }, prop: { mu: .9, drag: 0, rough: .1 }, sticky: { mu: 1, drag: 1.3, rough: .1 }, marble: { mu: .84, drag: 0, rough: 0 }, bone: { mu: 1, drag: 0, rough: .3 }, vinyl: { mu: .8, drag: 0, rough: .03 }, fluff: { mu: .8, drag: 2.0, rough: .3 }, spring: { mu: .95, drag: .05, rough: .2 }, steel: { mu: .92, drag: 0, rough: .1 }, snow: { mu: .86, drag: 0, rough: .10 }, deep: { mu: .84, drag: 1.1, rough: .25 }, sand: { mu: .9, drag: .05, rough: .16 }, dune: { mu: .84, drag: 1.2, rough: .3 },
};
export const HANDLING = { // small differences only: every car can win
  captain: {}, biscuit: { acc: 1.08, top: .975, turn: 1.10 }, midnight: { slide: 1.15, wind: 1.12, acc: .97 }, picnic: { top: 1.01, turn: .95, mass: 1.15 }, dozer: { mass: 1.45, acc: 1.02, top: .98, turn: .96, soft: 1.3 },
  sundae: { mass: 1.3, turn: .95, wind: 1.15, soft: 1.15 }, zip: { top: 1.03, acc: .95, turn: 1.02 }, nickel: { acc: 1.04, wind: .95, turn: 1.02 }, gold: { top: 1.02, acc: 1.03, turn: 1.03, wind: 1.05 }, ...each(p => p.h),
};
const TRODDEN = { grass: 'mown', deep: 'snow', dune: 'sand' };   // the same ground where the course goes
const STEP = 1.6;   // as high as a step may be that a car climbs
const TURN = .6;   // how much of the turning of a turning floor a car takes on
const LEVELS = [.55, 1.35, 2.4];                                   // seconds of good sliding for each click of the spring
export class Car {
  constructor(R, world, kind, dims, id, opt = {}) {
    this.R = R; this.world = world; this.kind = kind; this.id = id; this.h = { acc: 1, top: 1, turn: 1, slide: 1, wind: 1, mass: 1, soft: 1, grip: 0, off: 1, ...(HANDLING[kind] || {}) }; this.remote = !!opt.remote; this.surfOf = opt.surfOf || (() => 'wood');
    const m = this.m = this.h.mass, half = (dims.nose - dims.tail) / 2, mid = (dims.nose + dims.tail) / 2, top = dims.roof; this.half = half; this.dims = dims;
    this.body = world.createRigidBody(R.RigidBodyDesc.dynamic().setCanSleep(false).setCcdEnabled(true).setLinearDamping(0).setAngularDamping(.4).setAdditionalMassProperties(m, V(0, -.30, 0), V(.55 * m, 1.75 * m, 1.55 * m), { x: 0, y: 0, z: 0, w: 1 }));
    const grp = (2 << 16) | 0xffff, mk = d => { const c = world.createCollider(d.setDensity(0).setFriction(.12).setRestitution(.28).setCollisionGroups(grp).setActiveEvents(R.ActiveEvents.CONTACT_FORCE_EVENTS).setContactForceEventThreshold(60), this.body); return c; };
    this.cols = [mk(R.ColliderDesc.roundCuboid(half - .22, .20, .72, .16).setTranslation(mid, .70 - RIDE, 0)), mk(R.ColliderDesc.roundCuboid(half * .42, (top - .9) / 2 - .02, .46, .12).setTranslation(-.45, (top + .86) / 2 - RIDE, 0))];
    this.hubs = dims.hubs.map(h => V(h[0], h[1] - RIDE, h[2])); this.wr = dims.wr; this.wheels = this.hubs.map(() => ({ x: 0, on: false, n: V(0, 1, 0), surf: 'wood', slip: 0, spin: 0, p: V() }));
    this.steer = 0; this.ground = 0; this.air = 0; this.n = V(0, 1, 0); this.wind = 0; this.level = 0; this.boost = 0; this.boostK = 0; this.drift = 0; this.slipA = 0; this.speed = 0; this.surf = 'wood'; this.flip = 0; this.limp = 0; this.events = []; this.input = { steer: 0, gas: 0, brake: 0, drift: false };
  }
  place(p, f, u = V(0, 1, 0)) { const b = this.body; b.setTranslation(add(p, u, RIDE + .05), true); b.setRotation(basis(f, u), true); b.setLinvel(V(), true); b.setAngvel(V(), true); this.hop = null; this.wind = this.level = this.boost = this.drift = this.air = this.flip = this.limp = 0; this.steer = 0; this.read(); }
  read() { const b = this.body, q = this.q = b.rotation(); this.p = b.translation(); this.v = b.linvel(); this.w = b.angvel(); this.f = rot(q, V(1, 0, 0)); this.u = rot(q, V(0, 1, 0)); this.r = rot(q, V(0, 0, 1)); }
  imp(v, p) { this.body.applyImpulseAtPoint(v, p, true); }
  push(v) { this.body.applyImpulse(mul(v, this.m), true); }
  release(pop) { if (this.level > 0) { const k = this.level; this.boost = [0, .55, 1.0, 1.55][k] * this.h.wind; this.boostK = [0, .8, 1, 1.15][k]; this.push(mul(this.f, [0, 4, 6, 8][k])); this.events.push(['boost', k]); } this.wind = this.level = 0; }
  // A low step is no wall: whoever wants over it is lifted onto it, as a child's hand would, and keeps the speed it had. Only where one can stand on top of it (a rim stays a rim), and only in places that ask for it (world.climbs)
  climb(dt, inp) {
    const { R, world, u, r, p } = this, len_ = this.dims.nose - this.dims.tail; if (this.hop) return this.hoist(dt, inp);
    const go = inp.gas > 0 ? 1 : inp.brake > 0 && this.speed < 1 ? -1 : this.speed > 4 ? 1 : 0; if (!go || this.ground < 2 || u.y < .7) return;
    const f = mul(this.f, go), v = Math.max(0, dot(this.v, f)), nose = go > 0 ? this.dims.nose : -this.dims.tail, reach = nose + .25 + v * .07, base = add(p, u, -RIDE), at = (x, z) => { const h = world.castRayAndGetNormal(new R.Ray(add(add(add(base, f, x), r, z), u, STEP + 1), mul(u, -1)), STEP + 1.6, true, undefined, (4 << 16) | 4, undefined, this.body); return h && h.normal.y > .7 && h.timeOfImpact > 0 ? STEP + 1 - h.timeOfImpact : null; };
    let up = 0, z_ = 0; for (const z of [-.8, 0, .8]) { const h = at(reach, z); if (h === null || h < .2 || h > STEP || h <= up) continue; const b = at(reach - .5, z), far = at(reach + 1, z); if (far === null || Math.abs(far - h) > .7) continue; if (h - (b ?? 0) - Math.max(0, far - h) * .6 > .2) { up = h; z_ = z; } }   // a slope is no step: wheels and springs do that better
    if (!up || up > .9 && at(reach + 2, z_) === null) return; const w = Math.max(v, 8), top = add(add(add(base, f, reach), r, z_), u, up).y; this.hop = { y: top, f: norm(V(f.x, 0, f.z)), v: w * .97, left: Math.max(.05, (reach - nose) / w), t: .06 + (reach - nose + len_ + .6) / w };
  }
  hoist(dt, inp) {
    const h = this.hop, l = this.body.linvel(), w = this.body.angvel(), need = h.y + .1 - (this.p.y - RIDE), along = dot(l, h.f), more = inp.brake > 0 && this.speed > 1 ? 0 : Math.max(0, h.v - along), y = need > .02 ? Math.max(l.y, Math.min(20, need / Math.max(.035, h.left))) : clamp(l.y, 0, 2.5), k = 1 - Math.min(1, dt * 9);
    this.body.setLinvel(V(l.x + h.f.x * more, y, l.z + h.f.z * more), true); this.body.setAngvel(V(w.x * k, w.y, w.z * k), true); h.left -= dt; h.t -= dt; if (h.t <= 0 || need > STEP + 1) this.hop = null;
  }
  step(dt) {
    this.read(); if (this.slick > 0) this.slick -= dt; if (this.sticky > 0) this.sticky -= dt; if (this.calm > 0) this.calm -= dt; const { R, world, m, f, u, r, p } = this, firm = this.firm > 0; let inp = this.limp > 0 ? { steer: 0, gas: 0, brake: firm ? 1 : .25, drift: false } : this.runup > 0 && this.input.brake > 0 ? { steer: this.input.steer * .3, gas: 1, brake: 0, drift: false } : this.input; if (this.limp > 0) this.limp -= dt; if (this.runup > 0) this.runup -= dt;
    // firm: somebody may be looking. Then the brake stops a car dead and in a straight line and holds it there, and the button that drifts is a brake too (a slide that was going on may end first)
    if (firm) { this.firm -= dt; if (inp.drift && !this.ai && (!this.drift || this.firmly)) inp = { ...inp, gas: 0, brake: 1, drift: false }; if (inp.brake > 0) this.drift = this.boost = this.wind = this.level = 0; } const dead = firm && inp.brake > 0;
    // ---- wheels: four rays
    const q0 = .30, reach = q0 + this.wr + .20; let nG = 0, nx = 0, ny = 0, nz = 0, gv = V(), gw = 0; const MV = this.moving; const down = mul(u, -1), K = 92 * m / this.h.soft, C = 5.2 * m;
    for (let i = 0; i < 4; i++) {
      const w = this.wheels[i], h = this.hubs[i], o = add(add(add(p, f, h.x), u, h.y + q0), r, h.z), hit = world.castRayAndGetNormal(new R.Ray(o, down), reach, true, undefined, (4 << 16) | 0xfffd, undefined, this.body); w.on = false; w.gv = null;
      if (hit && dot(hit.normal, u) > .35) {
        const d = hit.timeOfImpact, x = q0 + this.wr - d; w.p = add(o, down, d); w.n = hit.normal; w.surf = this.surfOf(hit.collider); w.x = clamp(x, -.2, .30);
        const G_ = MV && MV.get(hit.collider.handle); if (G_) { w.gv = G_.v(w.p); gv = add(gv, w.gv, .25); gw += (G_.w || 0) * .25 * TURN; }   // ground that moves takes the wheel with it
        if (x > -.20) { const vp = add(this.v, cross(this.w, sub(w.p, this.body.worldCom()))), vn = dot(vp, w.n) - (w.gv ? dot(w.gv, w.n) : 0); let F = K * (x + .10) - C * vn; if (x > .2) F += (x - .2) * 500 * m; F = clamp(F, 0, 90 * m); w.N = F; w.on = true; nG++; nx += w.n.x; ny += w.n.y; nz += w.n.z; this.imp(mul(w.n, F * dt), o); }
      }
      if (!w.on) { w.x = lerp(w.x, -.2, .1); w.N = 0; }
    }
    const was = this.ground; this.ground = nG; if (nG) this.n = norm(V(nx, ny, nz)); const n = this.n;
    this.speed = dot(this.v, f); if (this.belt && nG) gv = add(gv, this.belt); const vg = sub(this.v, gv), vf = dot(vg, f), sp = this.over = len(vg);   // belt: how the ground itself moves here (a drum, a turntable, a conveyor), said by the room's machine; world.moving says it for a single piece of ground. Tyres only know their speed over the ground
    if (nG >= 2) { if (this.air > .28 && was < 2) this.events.push(['land', this.air, Math.max(0, -this.vyOld || 0)]); this.air = 0; } else this.air += dt; this.vyOld = this.v.y;
    // ---- steering
    const smax = .56 / (1 + Math.max(0, sp) * .040) * this.h.turn; this.steer = lerp(this.steer, clamp(inp.steer, -1, 1), 1 - Math.exp(-dt * 11)); const ang = this.steer * smax;
    const vside = dot(flat(vg, n), r); this.slipA = sp > 4 ? Math.atan2(vside, Math.abs(vf)) : 0;
    // ---- the slide
    if (!this.drift && inp.drift && nG >= 2 && vf > 11 && Math.abs(inp.steer) > .25) { this.drift = Math.sign(inp.steer); this.driftT = 0; this.events.push(['slide']); }
    if (this.drift) {
      this.driftT += dt; const sl = Math.abs(this.slipA); if (nG >= 2 && sl > .12) { const old = this.level; this.wind += dt * (0.55 + sat((sl - .12) / .4) * .75) * this.h.wind * (1 - (this.offK || 0)); this.level = this.wind > LEVELS[2] ? 3 : this.wind > LEVELS[1] ? 2 : this.wind > LEVELS[0] ? 1 : 0; if (this.level > old) this.events.push(['wind', this.level]); }
      if (!inp.drift || vf < 7) { this.release(); this.drift = 0; }
    }
    const boosting = this.boost > 0; if (boosting) this.boost -= dt;
    // ---- drive and tyres
    if (nG) {
      this.surf = this.wheels.reduce((a, w) => w.on ? w.surf : a, this.surf); if (TRODDEN[this.surf] && Math.abs(this.lat) < (this.w_ || 0) / 2 + .5) this.surf = TRODDEN[this.surf]; const S = SURF[this.surf] || SURF.wood; const share = nG / 4, vmax = 44 * this.h.top * (1 + .07 * (this.tow || 0)) * (this.pace || 1) * (boosting ? 1 + .30 * this.boostK : 1) * (1 - .6 * (this.offK || 0)), ff = norm(flat(f, n)), rr = norm(cross(ff, n));
      let a = 0; if (inp.gas > 0) a += inp.gas * (vf < vmax ? 27 * this.h.acc * (1 - Math.pow(Math.max(0, vf) / vmax, 2.2)) : -7 * (vf / vmax - 1) * 4); if (boosting) a += 24 * this.boostK * sat((vmax - vf) / 6 + .1);
      if (dead) a += clamp(-vf * 25, -62, 62) * inp.brake; else if (inp.brake > 0) a += vf > 1 ? -36 * inp.brake * Math.min(1, S.mu + .1) : vf > -12 ? -15 * inp.brake : 0; if (!inp.gas && !inp.brake) a -= clamp(vf, -1, 1) * 3.2; a -= vf * (.06 + S.drag * this.h.off); if (vf > vmax) a -= (vf - vmax) * 1.4; if (inp.drift && !this.drift) a -= clamp(vf, -1, 1) * 14;
      this.imp(mul(ff, a * m * share * dt), add(this.body.worldCom(), u, -.10));
      for (let i = 0; i < 4; i++) {
        const w = this.wheels[i]; if (!w.on) continue; const front = i < 2, cs = Math.cos(front ? ang : 0), sn = Math.sin(front ? ang : 0), wr = norm(flat(add(mul(r, cs), f, -sn), w.n)), com = this.body.worldCom(), vp = add(w.gv ? sub(this.v, w.gv) : this.belt ? sub(this.v, this.belt) : this.v, cross(this.w, sub(w.p, com))), vl = dot(vp, wr);
        let mu = 1.72 * (S.mu < 1 ? lerp(S.mu, 1, this.h.grip) : S.mu) * (dead ? 1.5 : 1) * (this.slick > 0 ? this.slip || .3 : 1), cs2 = 17; if (!front) { mu *= 1.10; if (this.drift) { mu *= .50; cs2 = 9; } else if (inp.drift) mu *= .55; } else if (this.drift) mu *= .94; if (this.boost > 0 && !this.drift) mu *= 1.15;
        const load = lerp(m * G / 4, w.N, .35), F = clamp(-vl * cs2 * m / 4 * 4, -mu * load, mu * load); w.slip = Math.abs(vl); this.imp(mul(wr, F * dt), add(w.p, u, .42 + .0 * w.x));
      }
      // help from the hand that holds the toy
      const yaw = dot(this.w, n) - (this.beltW ? dot(this.beltW, n) : 0); let want = null, k = 0;
      if (this.drift) { const d = this.drift, in_ = this.steer * d, over = sat((Math.abs(this.slipA) - .62) / .25); want = -d * (1.18 + .92 * in_) * lerp(1, .35, over) * this.h.slide ** .5 * sat(sp / 16); k = 10; const c = flat(vg, n), s0 = len(c), t = norm(add(norm(c), ff, dt * (1.55 + .7 * in_))); const dv = sub(mul(t, s0), c); this.body.applyImpulse(mul(dv, m), true); this.imp(mul(ff, 9.5 * inp.gas * m * dt), com0(this)); }
      else if (sp > 6) { want = (this.calm > 0 ? 0 : clamp(-this.slipA * -2.2, -1.6, 1.6)) - Math.tan(ang) * vf / 2.5; want = clamp(want, -3.0, 3.0); k = 3.2; }
      if (want !== null) this.body.applyTorqueImpulse(mul(n, (want + gw - yaw) * k * 1.75 * m * dt * share), true); else if (gw) this.body.applyTorqueImpulse(mul(n, (gw - yaw) * 3 * 1.75 * m * dt * share), true);
      const rollW = sub(this.w, mul(n, yaw)); this.body.applyTorqueImpulse(mul(rollW, -1.6 * m * dt), true); this.imp(mul(n, -Math.min(22, sp * sp * .011) * m * dt * share), com0(this));
      if (nG >= 3 && sp < .25 && !inp.gas && !inp.brake) this.body.applyImpulse(mul(flat(vg, n), -m * .2), true);
    } else {   // in the air: come down on your wheels, and let the player nose it about
      const up = this.air < .5 ? this.n : this.stick || V(0, 1, 0), ax = cross(u, up); this.body.applyTorqueImpulse(mul(ax, 9 * m * dt), true); this.body.applyTorqueImpulse(mul(this.w, -1.9 * m * dt), true); this.body.applyTorqueImpulse(add(mul(V(0, 1, 0), -inp.steer * 2.6 * m * dt), r, (inp.gas - inp.brake * 1.6) * -.0 * m * dt), true);
    }
    if (this.world_ && this.world_.climbs && !this.remote) this.climb(dt, inp);
    this.flip = (u.y < .25 && sp < 5 && nG < 3) || (nG < 2 && sp < 1.2 && this.air > .6) ? this.flip + dt : 0;
    for (let i = 0; i < 4; i++) { const w = this.wheels[i]; w.spin += (inp.drift && i > 1 && vf < 30 ? .3 : 1) * vf / this.wr * dt; }
  }
}
const com0 = c => c.body.worldCom();
