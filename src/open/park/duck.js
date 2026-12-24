// The white duck. Thirty four long, soft, and a little vain: she looks at you sideways, with one eye. bake/duck.py made her, standing with both wings stretched out, here she learns to fold them, to swim, waddle, sit, and to carry somebody.
// swim(v): p.y is the water line. walk(v): p.y is the ground. Neither moves her, whoever wants her somewhere changes p and dir.
import { Body, V, lerp, clamp, PI, turn, sm, elbow, aim, rot, T } from '../beast.js'; import { Act } from '../../tale/act.js';
const TAU = PI * 2, X = V(1, 0, 0), Y = V(0, 1, 0), Z = V(0, 0, 1), W = V(), Q = new T.Quaternion(), Q2 = new T.Quaternion(), fr = x => x - Math.floor(x), ax = (v, a) => new T.Quaternion().setFromAxisAngle(v, a);
// up: her neck, 0 tucked in, 1 as usual, 1.4 as tall as she can. ahead: stretched out in front. hy hp hr: her head to the left, up, leaning to the right. beak: open. lid: closed. wr wl: her wings, 0 folded, 1 spread (wing: both). beat: they beat. tail: up. low: she sits. dab: head under water, tail up. ramp: her left wing lies on the ground, preen: she sees to a feather on her back
const SP = { up: [1.8, .62], ahead: [2.4, .7], hy: [4.2, .8], hp: [4, .75], hr: [3.2, .6], beak: [9, .6], lid: [7, .9], wr: [2.2, .72], wl: [2.2, .72], beat: [3, 1], wag: [3.4, .16], tail: [2.6, .5], low: [1.5, .85], dab: [.72, .85], ramp: [1.1, .9], preen: [1.6, .8], pitch: [2, .4], roll: [2.2, .28], bob: [2.2, .35], sq: [4, .3] };
const BASE = { up: 1, ahead: 0, hy: 0, hp: 0, hr: 0, beak: 0, lid: 0, wr: 0, wl: 0, beat: 0, wag: 0, tail: 0, low: 0, dab: 0, ramp: 0, preen: 0, pitch: 0, roll: 0, bob: 0, sq: 0 };
const LINE = 7.1, DOWN = 3.9, SEAT = V(-3.0, 14.65, 0);   // how high the water stands on her, how far down she sits, the middle of her back as she was made
export class Duck extends Body {
  constructor(core, rv, shape, at) {
    super(core, rv, shape, { lift: 9, dark: .55 }); this.a = new Act(SP, BASE); this.p = V(at.x, at.y, at.z); this.dir = this.dir0 = at.yaw || 0; this.w = 0; this.v = 0; this.wet = false; this.ph = Math.random(); this.t = Math.random() * 9; this.go = 0; this.side = 1; this.bt = 0; this.blT = 1; const r = n => this.b[n].r, d = (a, b) => r(b).clone().sub(r(a));
    this.N = ['n0', 'n1', 'n2', 'head']; this.D = this.N.slice(0, 3).map((n, i) => d(n, this.N[i + 1])); this.len = this.D.map(v => v.length()); this.sum = this.len[0] + this.len[1] + this.len[2]; this.D.forEach(v => v.normalize()); this.L = { t: r('legR').distanceTo(r('shankR')), s: r('shankR').distanceTo(r('footR')) }; this.S = Object.fromEntries(['R', 'L'].map(k => [k, [d('leg' + k, 'shank' + k).normalize(), d('shank' + k, 'foot' + k).normalize()]])); this.act(0);
  }
  set(o) { if (o.wing !== undefined) { o = { wr: o.wing, wl: o.wing, ...o }; delete o.wing; } this.a.set(o); return this; }
  hit(o) { this.a.hit(o); return this; }
  swim(v = 0) { this.wet = true; this.v = v; return this; }
  walk(v = 0) { this.wet = false; this.v = v; return this; }
  // ---- small things she does by herself. They take as long as they take, and end where they began
  quack(k = 1) { const a = this.a; a.set({ beak: .9 * k }).in(.13, { beak: .15 }).in(.2, { beak: 0 }); a.hit({ bob: 5 * k, hp: 3 * k, up: 2.2 * k, wag: 14 * k }); return this; }
  shake(k = 1) { this.sh_ = { t: 0, k }; this.a.hit({ wag: 60 * k }); return this; }
  flap(s = 1.1) { const a = this.a, was = [a.g.wr, a.g.wl]; this.set({ wing: 1, beat: 1, up: 1.3 }); a.in(s, { beat: 0 }).in(s + .15, { wr: was[0], wl: was[1], up: 1 }); return this; }
  // she looks at it with the eye that is nearer. k: how much of her attention it gets. front: with both eyes, beak first
  look(p, k = 1, front = 0) { if (!p) { this.a.set({ hy: 0, hp: 0, hr: 0 }); return 0; } const h = this.at('head'), d = W.copy(p).sub(h), y = turn(Math.atan2(-d.z, d.x) - this.dir), e = Math.atan2(d.y, Math.hypot(d.x, d.z)); if (Math.abs(y) > .25) this.side = Math.sign(y); const one = y - this.side * 1.12; this.a.set({ hy: clamp(lerp(one, y, front), -2.1, 2.1) * k, hp: clamp(e, -1.1, .8) * front * k, hr: clamp(-e, -.9, 1.1) * this.side * -.75 * (1 - front) * k }); return y; }
  // ---- places on her
  // where a car stands on her back, and how it is turned: what Place.held wants
  seat(lift = .62) { const b = this.b.body, q = new T.Quaternion().setFromAxisAngle(Y, this.dir).multiply(b.q), o = V(SEAT.x, SEAT.y + lift, SEAT.z).sub(b.r); return [o.multiply(b.s).applyQuaternion(b.q).add(b.p).applyAxisAngle(Y, this.dir).add(this.g.position), q]; }
  get bill() { return this.at('head', V(7.3, -.95 - this.a.v.beak * .8, 0)); }
  get billq() { return new T.Quaternion().setFromAxisAngle(Y, this.dir).multiply(this.b.head.q); }
  get eye() { return this.at('head', V(1.8, 1.6, -2.9 * this.side)); }
  // the wing as a way up: from the ground to the edge of her back, and how broad it is
  plank() { const f = (n, x, y, z) => this.at(n, V(x, y, z)); return { a: f('handL', -3.2, .4, -7.0), b: f('body', -1.6, 3.6, -4.0), w: 6.4 }; }
  // ---- every picture
  act(dt) {
    this.t += dt; const a = this.a, g = a.tick(dt), b = this.b, t = this.t, wet = this.wet, low = clamp(Math.max(g.low, g.ramp), 0, 1.1) * (wet ? 0 : 1), v = this.v, dab = wet ? clamp(g.dab, 0, 1.05) : 0, tip = sm(.32, 1, dab), under = sm(0, .5, dab), beat = clamp(g.beat, 0, 1), k9 = 1 - Math.exp(-dt * 7); const turned = dt ? clamp(turn(this.dir - this.dir0) / dt, -4, 4) : 0; this.dir0 = this.dir; this.w += (turned - this.w) * k9;
    const tw = wet ? 0 : clamp(Math.abs(this.w) / 1.5, 0, 1) * (1 - sm(2, 7, Math.abs(v))), want = Math.max(sm(.5, 5, Math.abs(v)), tw * .6, wet ? .22 : 0) * (1 - clamp(low, 0, 1)); this.go += (want - this.go) * k9; const go = this.go, sp = Math.max(Math.abs(v), tw * 6), st = wet ? 9 + sp * .22 : 6.2 + sp * .22; this.ph += dt * Math.max(sp, wet ? 4 : 0) / st * (v < 0 ? -1 : 1); const w = this.ph * TAU, land = wet ? 0 : go;
    // she shakes herself, from the head back to the tail
    let shR = 0, shT = 0; if (this.sh_) { const s = this.sh_; s.t += dt; const e = Math.sin(clamp(s.t / .85, 0, 1) * PI); shR = Math.sin(s.t * 46) * e * .13 * s.k; shT = Math.sin(s.t * 46 - 1.2) * e * .5 * s.k; if (s.t > .85) this.sh_ = null; }
    // ---- her body rolls over the foot that carries it, and in the water it only breathes
    const br = Math.sin(t * 1.9) * .5 + .5, B = b.body, wave = wet ? Math.sin(t * 1.25) * .16 + Math.sin(t * 2.1 + 1) * .08 : 0, bob = land * -.35 * Math.cos(w * 2) + wave + g.bob * .3 - g.sq * .35, roll = land * Math.sin(w) * .165 + (wet ? Math.sin(t * .9 + .6) * .022 - this.w * .07 : 0) + g.roll * .1 + shR - g.ramp * .07, pitch = (wet ? .02 + v * .0016 + Math.sin(w * 2) * .008 * go : .02) + g.pitch * .1 - tip * 1.32 + Math.sin(t * 5.2) * .05 * tip - g.preen * .03 + low * -.02;
    B.p.set(land * .3 * Math.cos(w * 2 + .6) - tip * 1.6, (wet ? B.r.y - LINE : B.r.y - DOWN * low) + bob - tip * 3.2 - under * (1 - tip) * .3, land * -Math.sin(w) * .95); rot(B, land * Math.sin(w + .5) * .10, pitch, roll); B.s.set(1 + g.sq * .03, 1 + br * .012 - g.sq * .05, 1 + br * .014 + g.sq * .03 + low * .03);
    const on = (n, o) => { const c = b[n]; c.p.copy(c.r).sub(o.r).multiply(o.s).applyQuaternion(o.q).add(o.p); return c; };
    // ---- the tail says what she thinks of it
    const tl = on('tail', B); tl.q.copy(B.q).multiply(ax(Y, clamp(g.wag, -9, 9) * .06 + shT + land * -Math.sin(w + .4) * .14 + this.w * .06)).multiply(ax(Z, -g.tail * .5 - .04 * br * 0 - tip * .25));
    // ---- the neck: a curve from her breast to wherever the head wants to be, as long as it always is
    const n0 = on('n0', B), pr = clamp(g.preen, 0, 1), hy = clamp(g.hy + this.w * .16 * (1 - pr), -2.2, 2.2), up = g.up + (wet ? 0 : land * .06), h0 = V(lerp(.4, 2.8, clamp(up, 0, 1)), lerp(5.4, 9.9, up), 0).lerp(V(8.6, 4.6 + (up - 1) * 3, 0), clamp(g.ahead, -.2, 1.1)); h0.x += land * Math.sin(w * 2 + 1.2) * .28; h0.z = -Math.sin(hy) * .9; h0.x -= (1 - Math.cos(hy)) * .8;
    if (under) h0.lerp(V(6.4 + Math.sin(t * 3.4) * .5, lerp(-5.8, -4.0, tip) + Math.sin(t * 2.7) * .4, Math.sin(t * 2.2) * .9), under); if (pr) h0.lerp(V(-2.2 + Math.sin(t * 9) * .3, 5.3 + Math.sin(t * 9 + 1) * .35, this.side * -3.6), pr);
    const level = lerp(.75, 0, Math.max(tip, 0)), hb = Q.copy(B.q).slerp(Q2.identity(), level), hd = b.head; hd.p.copy(h0).applyQuaternion(hb).add(n0.p); if (land) hd.p.z -= (B.p.z) * .55; const hp = lerp(g.hp + g.ahead * -.12, -1.25, under), py = lerp(hy, this.side * 2.75, pr); rot(hd, py, lerp(hp, -.75 + Math.sin(t * 9) * .12, pr), g.hr + shR * -.5); if (tip) hd.q.premultiply(ax(Z, tip * -.3)); hd.s.setScalar(1);
    const A = n0.p, D = hd.p, back = V(-1, 0, 0).applyQuaternion(hd.q).multiplyScalar(.45), ta = V(lerp(.62, .95, clamp(g.ahead + under, 0, 1)), .8 - under * .9, 0).applyQuaternion(hb).normalize(), td = V(0, -1, 0).applyQuaternion(Q2.copy(hd.q).slerp(Q.identity(), .45)).add(back).normalize(), P = [A, V(), V(), D], C1 = V(), C2 = V(), at = (o, u) => { const m = 1 - u; return o.set(0, 0, 0).addScaledVector(A, m * m * m).addScaledVector(C1, 3 * m * m * u).addScaledVector(C2, 3 * m * u * u).addScaledVector(D, u * u * u); };
    let lo = .15, hi = 1.6; for (let i = 0; i < 7; i++) { const h = (lo + hi) / 2 * this.sum * .5; C1.copy(A).addScaledVector(ta, h); C2.copy(D).addScaledVector(td, h); at(P[1], .36); at(P[2], .69); if (P[0].distanceTo(P[1]) + P[1].distanceTo(P[2]) + P[2].distanceTo(P[3]) > this.sum) hi = h / this.sum * 2; else lo = h / this.sum * 2; }
    for (let i = 0; i < 3; i++) { const c = b[this.N[i]], d = W.copy(P[i + 1]).sub(P[i]), l = d.length(), k = clamp(l / this.len[i], .72, 1.5); c.p.copy(P[i]); d.divideScalar(l); c.q.setFromUnitVectors(this.D[i], d); c.q.premultiply(ax(d, py * [.04, .30, .66][i])); c.s.set(1 / Math.sqrt(k), k, 1 / Math.sqrt(k)); }
    // ---- beak and eyes
    const beak = b.beak; beak.p.copy(beak.r).sub(hd.r).applyQuaternion(hd.q).add(hd.p); beak.q.copy(hd.q).multiply(ax(Z, -Math.max(0, g.beak) * .52 - pr * .12 * (1 + Math.sin(t * 18)))); if ((this.blT -= dt) < 0) this.blT = 1.4 + Math.random() * 3.6; const lid = Math.max(clamp(g.lid, 0, 1), this.blT < .13 ? 1 : 0, this.shut ? 1 : 0, pr * .7, under * .6);
    for (const [k, s] of [['R', 1], ['L', -1]]) {
      const l = b['lid' + k]; l.p.copy(l.r).sub(hd.r).applyQuaternion(hd.q).add(hd.p); l.q.copy(hd.q).multiply(ax(X, s * lid * 1.5));
      // ---- a wing that is folded is a wing pushed together: every feather points back, and the whole of it hangs down her side
      const rp = s < 0 ? clamp(g.ramp, 0, 1) : 0, o = clamp(Math.max(s > 0 ? g.wr : g.wl, rp, beat), -.05, 1.08), big = sm(.04, .95, o), rise = sm(0, .72, o), bw = this.bt, fl = Math.sin(bw) * beat, f2 = Math.sin(bw - .75) * beat, f3 = Math.sin(bw - 1.3) * beat, arm = on('arm' + k, B), fo = b['fore' + k], ha = b['hand' + k];
      const set = (c, a, sw, sc) => { c.q.copy(B.q).multiply(ax(Z, lerp(-.10, 0, rise))).multiply(ax(X, -s * a)).multiply(ax(Y, s * sw)); c.s.set(1 + .16 * (1 - big), 1, sc); }, next = (c, o) => { c.p.copy(c.r).sub(o.r).multiply(o.s).applyQuaternion(o.q).add(o.p); return c; }, shut = 1 - big; arm.p.add(W.set(-.9, .25, s * .95).multiplyScalar(shut).applyQuaternion(B.q));
      set(arm, lerp(-.86, .10, rise) + fl * .62 + .12 * beat - rp * .50, 0, lerp(.34, 1, big)); next(fo, arm); set(fo, lerp(-1.18, .02, rise) + fl * .55 + f2 * .28 - rp * .47, shut * .06, lerp(.30, 1, big) * (1 - .12 * Math.max(0, Math.cos(bw)) * beat)); next(ha, fo); set(ha, lerp(-1.52, -.04, rise) + f2 * .5 + f3 * .42 - rp * .30, shut * .10 + .16 * Math.max(0, Math.cos(bw)) * beat, lerp(.24, 1, big));
      // ---- and her legs: on the ground one after the other, a little pigeon toed, in the water they paddle, the skin between the toes open on the way back
      const lg = on('leg' + k, B), sh = b['shank' + k], ft = b['foot' + k], u = fr(this.ph + (s > 0 ? 0 : .5)); let x, y, z = s * lerp(3.2, 2.5, land), pit = 0, yaw = s * .10, web = 1;
      if (wet) { const pw = u < .5, q = pw ? u * 2 : u * 2 - 1, e = q * q * (3 - 2 * q), am = 1.6 + go * 2.8; x = -1.8 + (pw ? lerp(am, -am, e) : lerp(-am, am, e)); y = -LINE + 2.6 + (pw ? 0 : Math.sin(q * PI) * 1.7) + tip * 5; pit = pw ? lerp(-.5, -1.25, e) : -1.35 + e * .7; web = pw ? 1 : lerp(1, .42, Math.sin(q * PI)); z = s * 3.1; if (tip) { const c = V(x, y, 0).applyAxisAngle(Z, -tip * 1.1); x = lerp(x, -6 + Math.sin(w * 2 + s) * 1.6, tip); y = lerp(y, 5.5 + Math.cos(w * 2 + s) * 1.4, tip); pit = lerp(pit, 1.9, tip); void c; } }
      else { const du = .62, sw = u > du, q = sw ? (u - du) / (1 - du) : u / du, A_ = st * du / 2; x = ft.r.x + (sw ? lerp(-A_, A_, q * q * (3 - 2 * q)) : lerp(A_, -A_, q)) * go * (tw > .3 && Math.abs(v) < 3 ? .4 : 1) - low * .6; y = ft.r.y + (sw ? Math.sin(q * PI) * 1.9 * go : 0); pit = sw ? (-Math.sin(q * PI) * .95 + sm(.6, 1, q) * .2) * go : 0; web = sw ? 1 - .35 * Math.sin(q * PI) * go : 1; z += s * low * .5; }
      const f = V(x, y, z), top = (this.L.t + this.L.s) * .998; if (lg.p.distanceTo(f) > top) f.sub(lg.p).setLength(top).add(lg.p); const kn = elbow(lg.p, f, this.L.t, this.L.s, W.set(-1, .1, s * .25)); aim(lg, lg.p, kn, this.S[k][0]); sh.p.copy(kn); aim(sh, kn, f, this.S[k][1]); ft.p.copy(f); rot(ft, yaw, pit + (wet ? 0 : pitch * .3)); ft.s.set(1, 1, web);
    }
    this.bt += dt * TAU * 4.6 * (beat > .02 ? 1 : 0); if (beat < .02) this.bt = 0;
    this.put(this.p.x, this.p.y, this.p.z, this.dir, wet ? [10.5, 6.2, -1.5, 0] : [11 + low * 1.5, 6.2 + low, -1.4, 0], 0);
  }
}
