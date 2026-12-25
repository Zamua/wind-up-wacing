// The child in the yellow boots (shape: bake/kid.py). About three years old: stamps, sways, carries a bucket, and finds a toy car worth picking up.
// new Kid(core, rv, shapes.kid, { x, y, z, yaw }). walk(v), run(v) and stand() move only the legs, whoever wants the child somewhere changes p and dir.
import { Body, V, lerp, clamp, PI, turn, sm, elbow, aim, rot, T } from '../beast.js'; import { Act } from '../../tale/act.js'; import { patch } from '../../gfx/toys.js';
const SP = { v: [1.6, .9], crouch: [1.25, .82], lean: [1.6, .7], hd: [2.0, .72], hp: [2.2, .72], hr: [1.8, .55], arms: [1.9, .6], reach: [1.7, .9], grip: [3.2, .8], wave: [2.6, .7], point: [2.2, .72], fly: [1.8, .8], jaw: [5, .6], joy: [3, .8], brow: [4, .6], sq: [3.6, .22], hem: [2.6, .20], tx: [2.3, .20], tz: [2.1, .20], yw: [2.4, .5] };
const REST = { v: 0, crouch: 0, lean: 0, hd: 0, hp: 0, hr: 0, arms: 0, reach: 0, grip: .25, wave: 0, point: 0, fly: 0, jaw: 0, joy: 0, brow: 0, sq: 0, hem: 0, tx: 0, tz: 0, yw: 0 };
const Y = V(0, 1, 0), Q = new T.Quaternion(), Q2 = new T.Quaternion(), GRIP = V(.1, -4.6, -.62), RIM = [[10.2, -3.5], [8.6, -4.3], [-3.6, -4.3], [-4.6, -3.6]], HIP = 20.5, SOLE = 4.3, G9 = 210, on = (o, x, y, z) => V(x, y, z).applyQuaternion(o.q).add(o.p);
// how a hand takes hold of something that lies in the world like qc, when the forearm comes along f: thumb and fingers at its two sides, and the wrist bends no further than a wrist does. The thing itself turns between the fingers as on an axle
const BEND = .62, grasp = (qc, f) => { const d = V(0, -1, 0).applyQuaternion(qc), w = d.angleTo(f), z = V(0, 0, 1).applyQuaternion(qc); if (w > BEND) { const ax = f.clone().cross(d); if (ax.lengthSq() < 1e-6) ax.copy(z); d.copy(f).applyAxisAngle(ax.normalize(), BEND); } const side = f.clone().cross(Y); if (side.dot(z) < 0) side.negate(); const k = sm(.25, .7, z.clone().addScaledVector(d, -z.dot(d)).length()); z.lerp(side, 1 - k).addScaledVector(d, -z.dot(d)).normalize(); const y = d.negate(); return new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(y.clone().cross(z), y, z)); };
export class Kid {
  constructor(core, rv, shape, o = {}) {
    this.b = new Body(core, rv, shape, { lift: 26, dark: .42 }); this.g = this.b.g; this.p = V(o.x || 0, o.y || 0, o.z || 0); this.dir = o.yaw || 0; this.a = new Act(SP, REST); this.v = 0; this.ph = 0; this.t = Math.random() * 9; this.bx = this.bz = this.bxv = this.bzv = 0; this.air = 0; this.d0 = this.dir; this.gait = 0; this.held_ = new T.Quaternion();
    const r = n => this.b.b[n].r, D = (a, b) => r(b).clone().sub(r(a)); this.L = { a: D('armR', 'foreR').length(), f: D('foreR', 'handR').length(), t: D('thighR', 'shinR').length(), s: D('shinR', 'footR').length() }; this.D = Object.fromEntries([['arm', 'fore'], ['fore', 'hand'], ['thigh', 'shin'], ['shin', 'foot']].flatMap(([a, b]) => ['R', 'L'].map(s => [a + s, D(a + s, b + s).normalize()])));
    this.feet = [0, 1].map(() => { const m = patch(core, 2, 2, .62); m.position.y = .08; this.g.add(m); return m; }); this.act(0);
  }
  get on() { return this.b.on; } set on(v) { this.b.on = v; }
  set(o) { this.a.set(o); return this; }
  hit(o) { this.a.hit(o); return this; }
  tell(what, k = 1) { if (this.told) this.told(what, k); }   // for the sounds and whatever splashes: 'step', 'jump', 'land', 'laugh'
  // ---- legs
  walk(v = 40) { this.a.set({ v }); return this; }
  run(v = 95) { return this.walk(v); }
  stand() { return this.walk(0); }
  hop(h = 7) { if (this.up) return this; this.up = { t: -.20, d: 2 * Math.sqrt(2 * h / G9), h }; this.a.set({ arms: 1 }); return this; }
  // ---- arms. The right hand is the free one
  // p: the middle of what it takes, yaw: how that lies in the world. null: leaves it
  reach(p, yaw) { if (!p) { this.a.set({ reach: 0 }); this.to = null; return this; } this.to = V(p.x, p.y, p.z); this.toYaw = yaw; this.a.set({ reach: 1 }); return this; }
  grab(k = 1) { this.a.set({ grip: k }); return this; }
  point(p) { if (!p) { this.a.set({ point: 0 }); this.at_ = null; return this; } this.at_ = V(p.x, p.y, p.z); this.a.set({ point: 1 }); return this; }
  wave(s = 1.8) { this.a.set({ wave: 1, arms: .3 }); this.a.in(s, { wave: 0, arms: 0 }); return this; }
  // what it holds drives through the air in front of its face, in bends and over hills. k 0: hand down again
  fly(k = 1) { this.a.set({ fly: k }); return this; }
  // ---- face
  look(p, k = 1) { if (!p) { this.a.set({ hd: 0, hp: 0, hr: 0 }); return 0; } const h = this.b.at('head', V(1, 5, 0)), d = V(p.x, p.y, p.z).sub(h), y = turn(Math.atan2(-d.z, d.x) - this.dir), e = Math.atan2(d.y, Math.hypot(d.x, d.z)); this.a.set({ hd: clamp(y, -1.15, 1.15) * k, hp: clamp(e, -1.0, .7) * k }); return y; }
  // 0 no .. 1 looks straight at it: for whoever has to keep still
  sees(p) { const f = V(1, 0, 0).applyQuaternion(this.b.b.head.q).applyAxisAngle(Y, this.dir), d = V(p.x, p.y, p.z).sub(this.b.at('head', V(1, 5, 0))).normalize(); return sm(.55, .95, f.dot(d)); }
  smile(k = 1) { this.a.set({ joy: k, jaw: .5 * k }); return this; }
  laugh(s = 1.6, k = 1) { this.ha = { t: 0, s, k }; this.tell('laugh', k); return this; }
  gasp(s = .8) { this.a.set({ jaw: .55, brow: 1 }).in(s, { jaw: 0, brow: 0 }); this.a.hit({ hp: 3, tx: 5 }); return this; }
  get face() { return this.b.at('head', V(5.5, 5.5, 0)); }
  // where the middle of something lies that it holds, and how it is turned: for S.held, or for a car's place
  get hand() { const h = this.b.b.handR; return [GRIP.clone().applyQuaternion(h.q).add(h.p).applyAxisAngle(Y, this.dir).add(this.g.position), new T.Quaternion().setFromAxisAngle(Y, this.dir).multiply(h.q).multiply(this.held_)]; }
  // how far the hand still is from what it reaches for
  get gap() { return this.to ? this.hand[0].distanceTo(this.to) : 99; }
  act(dt) {
    const B = this.b.b, a = this.a, g = a.v, L = this.L, D = this.D; if (this.ha) { const h = this.ha; h.t += dt; const k = clamp((h.s - h.t) * 4, 0, 1) * h.k, w = h.t * 2 * PI * 4.2; this.hk = k; this.hb = k * Math.sin(w); if (h.t > h.s) { this.ha = null; this.hk = this.hb = 0; } }
    const hk = this.hk || 0, hb = this.hb || 0; a.tick(dt); this.t += dt;
    // on one spot, but turning: it stamps round
    const om = dt ? Math.abs(turn(this.dir - this.d0)) / dt : 0; this.d0 = this.dir; this.om = lerp(this.om || 0, Math.min(om, 5), 1 - Math.exp(-dt * 9)); const v = Math.max(g.v, this.om * 7, 0), go = clamp(v / 16, 0, 1), run = sm(60, 88, v), cyc = 13 + v * .30, ph0 = this.ph; this.ph += v * dt / cyc; const w = this.ph * 2 * PI, st = lerp(.60, .40, run), st0 = go > .3 ? 1 : 0; for (const k of [0, .5]) if (st0 && Math.floor(this.ph + k) !== Math.floor(ph0 + k)) { a.hit({ sq: 7 + 5 * run, hem: 7, tx: -3.2 - 3 * run, tz: k ? 3 : -3 }); this.bxv += 1.2; this.tell('step', clamp(.4 + v / 140, 0, 1)); }
    // a jump with both feet: down, up, and with a stamp into it
    let air = 0, tuck = 0, dip = 0; if (this.up) { const u = this.up; u.t += dt; if (u.t < 0) dip = sm(-.20, -.02, u.t); else { if (!u.off) { u.off = 1; this.tell('jump'); a.hit({ hem: -9, tx: -5, sq: -6 }); } const q = clamp(u.t / u.d, 0, 1); air = 4 * u.h * q * (1 - q); tuck = Math.sin(q * PI); dip = 1 - sm(0, .10, u.t); if (q >= 1) { this.up = null; a.hit({ sq: 21, hem: 16, tx: -12 }); a.set({ arms: 0 }); this.bzv += 2; this.tell('land', clamp(u.h / 8, .3, 1.4)); } } }
    const T0 = this.t, cr = clamp(g.crouch + dip * .22, 0, 1.1), wob = go * (.055 * Math.sin(T0 * 2.1) + .035 * Math.sin(T0 * 3.3 + 1)), idle = 1 - go, breath = Math.sin(T0 * 2.2) * .5 + .5, mid = Math.cos(w - PI * st), stride = cyc * st / 2 * go;
    // ---- feet first, everything else stands on them
    const F = [[1, 'R', 0], [-1, 'L', .5]].map(([s, n, k]) => {
      const f = ((this.ph + k) % 1 + 1) % 1, down = f < st, u = down ? f / st : (f - st) / (1 - st), A = stride * (g.v > this.om * 7 ? 1 : .15); let x = down ? lerp(A, -A, u) : lerp(-A, A, sm(.05, .95, u)), y = 0, pit = 0;
      if (down) { pit = -sm(.70, 1, u) * .42 * go; y = sm(.70, 1, u) * 1.7 * go; } else { y = lerp(1.7, 0, sm(0, .5, u)) * go + (3.6 + v * .045) * go * Math.sin(PI * Math.pow(u, 1.45)); pit = go * (lerp(-.42, .40, sm(0, .55, u)) * (1 - sm(.80, 1, u))); }
      const out = s * (.13 + .30 * cr), an = V(x + cr * .8 + .15, SOLE + y + air + tuck * 3.4, s * (3.6 + .55 * go + 1.5 * cr)); if (tuck) { an.x += tuck * 1.5; pit += .28 * tuck; } for (const [x, y] of RIM) an.y = Math.max(an.y, -(x * Math.sin(pit) + y * Math.cos(pit)) + air); return { s, n, an, pit, out };
    });
    const hy = HIP - 11.3 * cr + air - (g.sq * .22) + (1.1 * run * Math.cos(w * 2 - 1)) + hb * .35 - .25 * hk + breath * .10 * idle, bank = .085 * go * mid + wob, P = o => {   // body, for a lean o towards what it reaches for
      const J = (n, p, yaw, pitch, roll = 0) => { B[n].p.copy(p); rot(B[n], yaw, pitch, roll); return B[n]; }, hip = J('hip', V(-2.9 * cr + .6 * run + o * 1.2, hy - o * 1.4, mid * 1.35 * go + (idle * .35 * Math.sin(T0 * .8))), .15 * go * Math.cos(w) + g.yw * .4, -.10 * run - .22 * cr - o * .25 + g.lean * .3, bank + .02 * Math.sin(T0 * .8) * idle);
      for (const f of F) { const h = on(hip, 0, -.9, f.s * 3), dx = Math.hypot(h.x - f.an.x, h.z - f.an.z), l = (L.t + L.s) * .996, top = f.an.y + Math.sqrt(Math.max(9, l * l - dx * dx)); if (h.y > top) hip.p.y -= h.y - top; }
      const ch = J('chest', on(hip, 0, 8, 0), -.20 * go * Math.cos(w) + g.yw + o * .30, -.17 * run - .30 * cr - o * .62 + g.lean + .02 * breath * idle + hb * .05 + .10 * hk, bank * .3 - wob * .6 + o * .22); return ch;
    };
    // ---- the free hand: hanging or out for balance, and what it is wanted for
    const swing = go * lerp(.42, .85, run) * -Math.cos(w), arms = clamp(g.arms + .42 * go * (1 - run * .35) + .35 * hk, 0, 1.25), hang = (s, ch, sw, more = 0) => { const sh = on(ch, 0, 5.5, s * 5.9), th = .30 + arms * 1.05 + more + s * wob * 1.5, fi = sw * s + .12 - run * .25 + .10 * hk; return [sh, V(Math.cos(th) * Math.sin(fi), -Math.cos(th) * Math.cos(fi) + (s < 0 ? 0 : hb * .04), s * Math.sin(th)).multiplyScalar((L.a + L.f) * lerp(.975, .90, run)).add(sh)]; };
    let lean = 0; const rk = clamp(g.reach, 0, 1), fk = clamp(g.fly, 0, 1);
    if (this.to) { this.w0 = this.b.into(this.to); this.q0 = new T.Quaternion().setFromAxisAngle(Y, this.toYaw === undefined ? 0 : turn(this.toYaw - this.dir)); }
    if (rk > .002 && this.w0) { const f0 = this.w0.clone().sub(on(P(0), 0, 5.5, 5.9)).normalize(), wrist = this.w0.clone().sub(GRIP.clone().applyQuaternion(grasp(this.q0, f0))); let lo = 0, hi = 1.7; const far = o => on(P(o), 0, 5.5, 5.9).distanceTo(wrist) - (L.a + L.f) * .985; if (far(0) > 0) { if (far(hi) > 0) lo = hi; else for (let i = 0; i < 9; i++) { const m = (lo + hi) / 2; far(m) > 0 ? lo = m : hi = m; } lean = lo * rk; } }
    const ch = P(lean), hip = B.hip, hw = V(-.2, 9.5, 0).applyQuaternion(ch.q).add(ch.p), hd = B.head; hd.p.copy(hw); rot(hd, g.hd + g.yw * .5, g.hp - .10 * cr + .035 * go * Math.cos(w * 2) + .16 * hk + hb * .06 - run * .03, g.hr + bank * -.4 + .02 * Math.sin(T0 * 1.1)); hd.q.slerp(ch.q, .12);
    let knee = 0; for (const { s, n, an, pit, out } of F) {
      const h = on(hip, 0, -.9, s * 3), l = (L.t + L.s) * .998; if (h.distanceTo(an) > l) an.sub(h).setLength(l).add(h); const m = elbow(h, an, L.t, L.s, V(1, 0, s * (.06 + .75 * cr))); knee = Math.max(knee, m.x - hip.p.x + 3.1 - 7.2); B['thigh' + n].p.copy(h); aim(B['thigh' + n], h, m, D['thigh' + n]); B['shin' + n].p.copy(m); aim(B['shin' + n], m, an, D['shin' + n]); B['foot' + n].p.copy(an); rot(B['foot' + n], -out, pit);
      const i = s > 0 ? 0 : 1, up = clamp(1 - (an.y - SOLE) * .10, 0, 1), sh = this.feet[i]; sh.position.set(an.x + 2.6, .08, an.z); sh.rotation.y = -out; sh.scale.set(9.4 * (1.25 - .25 * up), 1, 5.6 * (1.25 - .25 * up)); sh.visible = up > .15; if (sh.material.uniforms.k0 === undefined) { const u = Object.values(sh.material.uniforms).find(q => typeof q.value === 'number'); sh.material.uniforms.k0 = { value: u ? u.value : 0 }; sh.u_ = u; } if (sh.u_) sh.u_.value = sh.material.uniforms.k0.value * up;
    }
    {   // right
      const [sh, t] = hang(1, ch, swing), out = V(-.55, -.45, .75); let c = null, qc = null, q = null; const k = 1 - (1 - rk) * (1 - fk);
      if (g.wave > .01) t.lerp(on(ch, 2.5, 14.5 + Math.sin(T0 * 11) * .5, 9.5 + Math.sin(T0 * 11) * 3.0), clamp(g.wave, 0, 1.1));
      if (g.point > .01) { if (this.at_) this.pd = this.b.into(this.at_).sub(sh).normalize(); if (this.pd) t.lerp(this.pd.clone().multiplyScalar((L.a + L.f) * .98).add(sh), clamp(g.point, 0, 1.05)); }
      if (rk > .002 && this.w0) { c = this.w0.clone(); qc = this.q0.clone(); }
      if (fk > .002) { const e = T0 * 2.3, at = V(10.5 + 2.4 * Math.cos(e), -2.6 + 2.0 * Math.sin(e * 2 + .6), 5.6 + 4.8 * Math.sin(e)), d = V(-2.6 * Math.sin(e), 4.0 * Math.cos(e * 2 + .6), 5.2 * Math.cos(e)), yaw = this.fy = (this.fy === undefined || !fk) ? 0 : lerp(this.fy, clamp(Math.cos(e) * -1.0, -1.1, 1.1), 1 - Math.exp(-dt * 8)); const qf = new T.Quaternion().setFromEuler(new T.Euler(-Math.sin(e) * .55, yaw, clamp(d.y * .10, -.5, .5), 'YZX')); at.add(V(sh.x, sh.y, 0)); const m = c ? fk / (fk + rk) : 1; c = c ? c.lerp(at, m) : at; qc = qc ? qc.slerp(qf, m) : qf; }
      // the elbow goes up for it, so that the hand comes down from above. Where the forearm comes from depends on the hand, and the other way round: a few times to and fro
      if (c) { out.lerp(V(-.35, .55, .8), k); const t0 = t.clone(); let f = c.clone().sub(sh).normalize(); for (let i = 0; i < 5; i++) { q = grasp(qc, f); t.copy(t0).lerp(c.clone().sub(GRIP.clone().applyQuaternion(q)), k); const e = t.clone().sub(sh); if (e.length() > (L.a + L.f) * .999) e.setLength((L.a + L.f) * .999); e.add(sh); f = e.clone().sub(elbow(sh, e, L.a, L.f, out)).normalize(); } this.held_.copy(q).invert().multiply(qc); }
      this.limb('R', 1, sh, t, out); if (q) B.handR.q.slerp(q, k); const gr = B.gripR; gr.p.copy(gr.r).sub(B.handR.r).applyQuaternion(B.handR.q).add(B.handR.p); gr.q.copy(B.handR.q).multiply(Q.setFromAxisAngle(V(1, 0, 0), -.28 - .32 * rk * (1 - clamp(g.grip, 0, 1))));
    }
    {   // left, with the bucket: it never goes through the ground
      const [sh, t] = hang(-1, ch, swing * .55, .10 + .25 * cr), low = 14.0 + air; if (t.y < low) { t.y = low; t.z -= 1.5; } this.limb('L', -1, sh, t, V(-.6, -.3, -.75)); const bag = B.bag, h = B.handL; bag.p.copy(V(.1, -2.6, 0).applyQuaternion(h.q).add(h.p));
      const W = bag.p.clone().applyAxisAngle(Y, this.dir).add(this.p); if (this.bw && dt) { const V1 = W.clone().sub(this.bw).divideScalar(dt); if (this.bV && V1.distanceTo(this.bV) < 260) { const A = V1.clone().sub(this.bV).divideScalar(dt).applyAxisAngle(Y, -this.dir), n = Math.max(1, Math.ceil(dt * 120)), q = dt / n; A.clampLength(0, 420); for (let i = 0; i < n; i++) { this.bxv += (-60 * this.bx - 3.2 * this.bxv + A.x * .055) * q; this.bzv += (-60 * this.bz - 3.2 * this.bzv + A.z * .055) * q; this.bx += this.bxv * q; this.bz += this.bzv * q; } this.bx = clamp(this.bx, -.9, .9); this.bz = clamp(this.bz, -.25, .9); } this.bV = V1; } this.bw = W;
      bag.q.setFromEuler(new T.Euler(this.bz, 0, -this.bx, 'YZX')); const s = this.bucket === false ? .001 : 1; bag.s.set(s, s, s);
    }
    // ---- what hangs on it and lags behind, and the face
    const hem = B.hem, c = clamp(cr, 0, 1); hem.p.copy(on(hip, 0, 2, 0)); hem.p.x += knee * .45 * (1 - c); hem.q.copy(hip.q).slerp(Q.identity(), .35).multiply(Q2.setFromEuler(new T.Euler(bank * -.5 + g.tz * .05, 0, .03 * go * Math.cos(w * 2), 'YZX'))); hem.s.set(1 + .20 * c + knee * .07 * (1 - c) + g.hem * .010 + run * .03, 1 - .52 * c - g.hem * .012 - tuck * .10, 1 + .16 * c + go * .03 + g.hem * .010);
    B.hip.s.set(1 + g.sq * .010, 1, 1 + g.sq * .010); const tip = B.tip; tip.p.copy(on(hd, -2.4, 12.2, 0)); tip.q.copy(hd.q).multiply(Q.setFromEuler(new T.Euler(g.tz * .16 - turn(g.hd) * .10, 0, g.tx * .16 + .06 * Math.sin(T0 * 1.3) + run * .25, 'YZX')));
    const jaw = clamp(Math.max(g.jaw, hk * .74 + hb * .26), 0, 1.15), shut = a.blink ? .10 : lerp(1, .30, clamp(Math.max(hk, g.joy * .45), 0, 1)) * (1 + .12 * g.brow), put = (n, up = 0) => { const o = B[n]; o.p.copy(o.r).sub(hd.r); o.p.y += up; o.p.applyQuaternion(hd.q).add(hd.p); o.q.copy(hd.q); return o; }; put('jaw', (1 - jaw) * 2.05);
    for (const n of ['R', 'L']) { put('eye' + n).s.set(1, shut, 1); put('brow' + n, g.brow * .8 + .35 * hk + .2 * g.joy); }
    this.b.put(this.p.x, this.p.y, this.p.z, this.dir, [14 + 3 * c, 12 + 3 * c, 0, 0], 0); const cs = this.b.sh; cs.scale.multiplyScalar(1 + air * .01);
  }
  limb(n, s, sh, t, out) { const B = this.b.b, L = this.L, top = (L.a + L.f) * .999; if (sh.distanceTo(t) > top) t.sub(sh).setLength(top).add(sh); if (sh.distanceTo(t) < 4) t.sub(sh).setLength(4).add(sh); const e = elbow(sh, t, L.a, L.f, out), A = B['arm' + n], F = B['fore' + n], H = B['hand' + n]; A.p.copy(sh); aim(A, sh, e, this.D['arm' + n]); F.p.copy(e); aim(F, e, t, this.D['fore' + n]); H.p.copy(t); H.q.copy(F.q); }
  dispose() { this.b.dispose(); for (const m of this.feet) { m.geometry.dispose(); m.material.dispose(); } }
}
