// The car on show in the garage: a toy to take in your hand. Drag it round and over, pinch or scroll to look closer, poke it.
import * as T from 'three'; import { each } from './prizes.js'; import { CarView, PAINT } from './gfx/cars.js'; import { NAMES } from './match.js'; import { TONE } from './session.js'; import { sfx, motor } from './audio.js'; import { view } from './glass.js';
const D = 7.8, F = Math.tan(20 * Math.PI / 180), OVER = 1.3, UNDER = -1.85, CLOSE = 4.5, UP = new T.Vector3(0, 1, 0), MID = .72, ANY = [[0, 2.1, 0], ...[-2.35, 2.35].flatMap(x => [-.95, .95].flatMap(z => [[x, -1, z], [x * .8, 1, z * .75]]))].map(p => new T.Vector3(...p));   // how far away it stands and how wide the lens is; how far it tips to show its roof and its belly; how near one can look; how high the middle of a car lies, and the corners of a box that every car fits in
const clamp = (x, a, b) => Math.max(a, Math.min(b, x)), ease = (dt, k) => 1 - Math.exp(-dt * k), step = (a, b, x) => { x = clamp((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); };
// what is stamped into the tin underneath, for whoever turns a car over
const STAMP = { captain: 'First out of the box', biscuit: 'Do not dunk', midnight: 'Keep away from mornings', picnic: 'Serves four', dozer: 'Sorry in advance', sundae: 'Keep frozen', zip: 'Brakes sold separately', nickel: 'Insert coin', gold: 'Return to drawer', ...each(p => p.stamp) };
function stamp(k, w) {   // white is raised, black is the plate
  const c = document.createElement('canvas'), H = 512, W = c.width = Math.round(H * w); c.height = H; const g = c.getContext('2d'); g.fillRect(0, 0, W, H); g.fillStyle = g.strokeStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle';
  const line = (s, y, px, sp = 0) => { g.font = `900 ${px}px LS, "Arial Black", sans-serif`; g.letterSpacing = sp + 'px'; const m = g.measureText(s).width; if (m > W - 110) g.font = `900 ${px * (W - 110) / m}px LS, "Arial Black", sans-serif`; g.fillText(s, W / 2 + sp / 2, y); };
  g.lineWidth = 9; g.beginPath(); g.roundRect(20, 20, W - 40, H - 40, 34); g.stroke(); line('WIND-UP WACING', 88, 50, 5); line(NAMES[k].toUpperCase(), 226, 168, 4); line(STAMP[k], k === 'nickel' ? 334 : 350, 56, 1); line(`No. ${PAINT[k][4]}      made at night`, k === 'nickel' ? 440 : 428, 38, 2); g.fillRect(70, 126, W - 140, 5);
  for (const x of [56, W - 56]) for (const y of [56, H - 56]) { g.fillStyle = '#fff'; g.beginPath(); g.arc(x, y, 19, 0, 7); g.fill(); g.fillStyle = '#000'; g.save(); g.translate(x, y); g.rotate(x * .7 + y); g.fillRect(-14, -3, 28, 6); g.restore(); }
  if (k === 'nickel') { g.fillStyle = '#fff'; g.beginPath(); g.roundRect(W / 2 - 74, 380, 148, 24, 12); g.fill(); g.fillStyle = '#000'; g.fillRect(W / 2 - 60, 388, 120, 8); }
  const t = new T.CanvasTexture(c); t.anisotropy = 8; return t;
}
export class Stand {
  constructor(core, kit, S, k, own) {
    const a = S.track.at(S.track.len * .02), M = new T.Matrix4().makeBasis(...[a.t, a.u, a.r].map(x => new T.Vector3(x.x, x.y, x.z))); Object.assign(this, { core, kit, S, cast: new Map(), t: 0, yaw: .55, pit: 0, zoom: 1, x: 0, y: 0, vy: 0, vp: 0, ay: 0, ap: 0, held: false, up: false, idle: 99, turn_: .45, h: .7, hv: 0, b: 0, bv: 0, l: 0, lv: 0, wind: 0, wound: 0, buzz: 0, hum: 0, wink: 0, tick_: 0, next: .4, lit: own === false ? 0 : 1 });
    this.to = { yaw: this.yaw, pit: 0, zoom: 1, x: 0, y: 0 }; this.q0 = new T.Quaternion().setFromRotationMatrix(M); this.floor = new T.Vector3(a.p.x, a.p.y, a.p.z); this.free = [0, 0, 1, 1];
    // the eye looks from the front right, a little from above; the car tips over the line across that view. What it looks at (this.at) goes by the size of an average car, so that another car never moves the room
    this.eye = new T.Vector3(a.t.x, 0, a.t.z).multiplyScalar(7.2).addScaledVector(new T.Vector3(a.r.x, 0, a.r.z), 2.4).setY(1.75).normalize(); this.side = new T.Vector3().crossVectors(UP, this.eye).normalize(); this.high = new T.Vector3().crossVectors(this.eye, this.side); this.c = this.floor.clone(); this.at = this.floor.clone();
    S.shot = (dt, C, K) => this.look(dt, C, K); this.swap(k, own);
  }
  // everything there is to one car
  make(k) {
    const v = new CarView(this.core, this.kit, k), d = v.d, mh = d.roof / 2 + .02, hx = v.hx + .1, kx = v.back ? [d.tail - .62, .98] : [v.key.position.x, v.key.position.y + .82], pts = []; for (const x of [-hx, hx]) for (const z of [-.95, .95]) pts.push(new T.Vector3(x, -mh, z), new T.Vector3(x * .8, d.roof - mh, z * .75)); for (const s of [-.36, .36]) pts.push(new T.Vector3(kx[0] - v.off, kx[1] - mh + (v.back ? s : 0), v.back ? 0 : s));
    const x0 = d.hubs[2][0] + d.wr + .13, x1 = d.hubs[0][0] - d.wr - .13, plate = stamp(k, (x1 - x0) / 1.08); v.mat.uniforms.tBase.value = plate; v.obj.visible = false; v.obj.traverse(o => { o.frustumCulled = false; }); const m = { v, mh, pts, plate, base: v.mat.uniforms.uBase.value.set((x0 + x1) / 2, (x1 - x0) / 2, .54, 0) }; this.cast.set(k, m); return m;
  }
  // another car in the same place, at the same angle, under the same light: nothing but the car changes
  swap(k, own) {
    this.own = own; if (k === this.k) return; if (this.m) this.m.v.obj.visible = false; const m = this.m = this.cast.get(k) || this.make(k); this.k = k; this.v = m.v; m.v.obj.visible = true; this.wind = this.wound = this.buzz = this.hum = this.wink = 0; motor('show', null); this.wv = [0, 0, 0, 0]; this.wa = [0, 0, 0, 0]; this.S.show = m.v; this.tick(0);
  }
  // the others are got ready one after the other while nothing happens: each is drawn once, far under the floor, so that the graphics card has it before it is asked for
  ready(dt) {
    if (this.warm) { if (this.warm !== this.m) this.warm.v.obj.visible = false; this.warm = null; } if (this.held || !dt || (this.next -= dt) > 0) return; const k = Object.keys(this.kit).find(k => k !== 'key' && !this.cast.has(k)); if (!k) return; this.next = .12; const m = this.warm = this.make(k); m.v.obj.position.set(0, -300, 0); m.v.obj.visible = true;
  }
  // ---- what a hand does
  grab() { this.held = true; this.turn_ = this.vy = this.vp = this.ay = this.ap = 0; this.to.yaw = this.yaw; this.idle = 0; }
  turn(dx, dy) { const k = 3.3 / view.h / Math.max(1, this.zoom ** .7); this.to.yaw += dx * k; this.ay += dx * k; const p = clamp(this.to.pit + dy * k, UNDER, OVER); this.ap += p - this.to.pit; this.to.pit = p; this.turn_ = this.idle = 0; }
  let() { this.held = false; this.idle = 0; if (Math.abs(this.to.pit) < .2 && Math.abs(this.vp) < 1) { this.to.pit = this.vp = 0; } }
  // nearer or farther, and what lies under the fingers stays there
  near(f, px, py, dx = 0, dy = 0) { const o = this.to, z = clamp(o.zoom * f, .8, CLOSE), h = D * F / o.zoom, h1 = D * F / z, [cx, cy] = this.mid(), u = 2 * h1 / view.h; o.x += (px / view.w * 2 - 1 - cx) * view.w / view.h * (h - h1) - dx * u; o.y += (1 - py / view.h * 2 - cy) * (h - h1) + dy * u; o.zoom = z; const r = Math.max(0, 1 - 1 / z); o.x = clamp(o.x, -2.6 * r, 2.6 * r); o.y = clamp(o.y, -(1 + 1.4 * Math.abs(Math.sin(o.pit))) * r, (1 + 1.4 * Math.abs(Math.sin(o.pit))) * r); this.idle = 0; }
  stick([x, y, z], dt) { const q = v => Math.abs(v) < .14 ? 0 : v; x = q(x); y = q(y); if (x || y) { this.turn_ = this.idle = 0; this.to.yaw += x * dt * 2.8; this.to.pit = clamp(this.to.pit + y * dt * 2.2, UNDER, OVER); } else if (Math.abs(this.to.pit) < .2) this.to.pit = 0; if (Math.abs(z) > .05) this.near(Math.exp(z * dt * 1.6), (this.mid()[0] + 1) / 2 * view.w, (1 - this.mid()[1]) / 2 * view.h); }
  // a poke: the key winds it up, a wheel spins, anywhere else it hoots
  tap(px, py) {
    this.idle = 0; const v = this.v, R = new T.Raycaster(), o = R.ray.origin; R.setFromCamera(new T.Vector2(px / view.w * 2 - 1, 1 - py / view.h * 2), v.core.cam); const hit = R.intersectObject(v.body, false)[0], far = hit ? hit.distance : 1e9, key = v.key.localToWorld(new T.Vector3(0, .42, 0));
    if (R.ray.distanceToPoint(key) < .5 && o.distanceTo(key) - .45 < far) { this.wind = Math.min(3, this.wind + 1); this.tick_ = 0; this.buzz = 0; this.bv -= .5; return 'key'; }
    // a wheel counts as a full disc, for one can see through between the spokes
    let i = -1, l = far + .12; v.wheels.forEach((w, k) => { const c = w.getWorldPosition(new T.Vector3()), t = c.clone().sub(o).dot(v.r) / R.ray.direction.dot(v.r); if (t > 0 && t < l && R.ray.at(t, new T.Vector3()).distanceTo(c) < v.d.wr + .03) { l = t; i = k; } });
    if (i >= 0) { this.wv[i] = 26; this.lv += v.wheels[i].dir; sfx('crank', { v: .5 }); return 'wheel'; } if (!hit) return '';
    this.hoot(hit.point.clone().sub(this.c).dot(v.r) > 0 ? 1 : -1); return 'car';
  }
  hoot(s = 1) { this.bv -= 2.4; this.lv += s * 1.6; this.wink = .5; if (this.own === false) sfx('tin', { k: .35, v: .5 }); else sfx('horn', { v: .6, k: TONE[this.k] || 1 }); }
  // ---- where it is
  mid() { const [a, b, c, d] = this.free; return [a + c - 1, 1 - b - d - .13]; }   // a little below the middle, there is a tall one among them
  fit(f) { this.free = f; }
  tick(dt) {
    this.ready(dt); const v = this.v, o = this.to; this.t += dt; this.idle += dt;
    if (this.held) { if (dt) { const e = ease(dt, 24); this.vy += (this.ay / dt - this.vy) * e; this.vp += (this.ap / dt - this.vp) * e; this.ay = this.ap = 0; } }
    else {   // it swings on for a moment, and once level again it stays level
      o.yaw += this.vy * dt; const p = o.pit; o.pit = clamp(p + this.vp * dt, UNDER, OVER); if (p * o.pit < 0) o.pit = this.vp = 0; this.vy *= Math.exp(-dt * 2.4); this.vp *= Math.exp(-dt * 6); if (Math.abs(o.pit) < .2 && Math.abs(this.vp) < .25) o.pit += (0 - o.pit) * ease(dt, 9);
      if (this.idle > 9 && Math.abs(o.pit) < .02 && o.zoom < 1.12) this.turn_ += (.45 - this.turn_) * ease(dt, 1.2); o.yaw += this.turn_ * dt;
    }
    const e = ease(dt, 26), z = ease(dt, 15); this.yaw += (o.yaw - this.yaw) * e; this.pit += (o.pit - this.pit) * e; this.zoom += (o.zoom - this.zoom) * z; this.x += (o.x - this.x) * z; this.y += (o.y - this.y) * z;
    // dropped onto the floor, or held above it
    const tip = Math.abs(this.pit); if (tip > .09) { this.up = true; this.h *= Math.exp(-dt * 8); this.hv = 0; } else if (this.up && tip < .012) { this.up = false; this.bv -= 1.5; sfx('land', { k: .45, v: .7 }); }
    if (!this.up && (this.h > 0 || this.hv)) { this.hv -= 30 * dt; this.h += this.hv * dt; if (this.h <= 0) { this.h = 0; const s = -this.hv; if (s > 1.2) { sfx('land', { k: Math.min(.8, s * .11), v: .8 }); this.bv -= s * .32; } this.hv = s > 2.4 ? s * .24 : 0; } }
    if (this.wind) { this.tick_ -= dt; if (this.tick_ <= 0) { if (this.wound >= this.wind * 3) { this.buzz = .9 + this.wind * .7; this.wind = 0; this.wound = 0; sfx('boost', { k: 1, v: .35 }); } else { this.wound++; this.tick_ = .1; sfx('crank', { v: .8 }); } } }
    const run = this.buzz > 0; if (run) { this.buzz -= dt; for (let i = 0; i < 4; i++) this.wv[i] = Math.max(this.wv[i], 34); if (this.buzz <= 0) motor('show', null); else motor('show', { tone: TONE[this.k] || 1, sp: 26, gas: 1, slide: 0, boost: false, v: .5, pan: 0, surf: '', off: 0 }); } this.hum += ((run ? 1 : 0) - this.hum) * ease(dt, 9);
    for (let n = Math.ceil(dt / .012), i = 0, q = dt / (n || 1); i < n; i++) { this.bv += (-190 * this.b - 11 * this.bv) * q; this.b += this.bv * q; this.lv += (-170 * this.l - 8 * this.lv) * q; this.l += this.lv * q; }
    const q = new T.Quaternion().setFromAxisAngle(this.side, this.pit).multiply(new T.Quaternion().setFromAxisAngle(UP, this.yaw)).multiply(this.q0), s = new T.Vector3(), low = P => { let y = 0; for (const p of P) y = Math.min(y, s.copy(p).applyQuaternion(q).y); return -y; }, M = this.m, rise = Math.max(0, low(ANY) - 1 + .32 * step(0, .35, tip));
    this.at.copy(this.floor).y += MID + rise; this.c.copy(this.floor).y += Math.max(M.mh, low(M.pts) + .05 * step(0, .35, tip), MID + rise + (M.mh - MID) * (1 - step(0, .5, tip))) + this.hum * .16;
    const u = UP.clone().applyQuaternion(q), f = new T.Vector3(1, 0, 0).applyQuaternion(q), p = this.c.clone().addScaledVector(u, .62 - M.mh).addScaledVector(f, -v.off); p.y += this.h; v.tilt.position.y = clamp(this.b, -.12, .12) + this.hum * Math.sin(this.t * 90) * .006; v.tilt.rotation.x = clamp(this.l, -.16, .16);
    for (let i = 0; i < 4; i++) { this.wv[i] *= Math.exp(-dt * (this.up || run ? .8 : 2.2)); this.wa[i] += this.wv[i] * dt; v.wheels[i].m.rotation.z = v.wheels[i].dir * this.wa[i]; } v.pose(p, q, null, 0);
    // the light of the room, and a little more of it than there is; one that is not yours yet stays in the dark
    const A = v.amb, L = this.lit += ((this.own === false ? 0 : 1) - this.lit) * ease(dt, 12), dark = this.own === false; this.S.rv.light(v.mid, 0, A); this.wink = Math.max(0, this.wink - dt); M.base.w = step(.05, .5, tip);
    if (dark) for (const c of A) c.multiplyScalar(.10); else A.forEach((c, i) => { c.multiplyScalar(1.7); c.x += i === 2 ? .20 : .07; c.y += i === 2 ? .15 : .05; c.z += i === 2 ? .10 : .04; });
    v.set({ lamps: dark ? L < .02 ? 0 : L : this.wink > .32 || this.wink > .02 && this.wink < .18 ? 2.2 : L, key: this.wind ? dt * 14 : dark ? 0 : run ? -dt * 22 : dt * 2 * (this.turn_ > .1 ? 1 : .25) });
  }
  look(dt, C, K) {
    const z = this.zoom, d = Math.max(3.4, D * z ** -.6), h = D * F / z, [cx, cy] = this.mid(), s = this.at.clone().addScaledVector(this.side, this.x - cx * h * C.aspect).addScaledVector(this.high, this.y - cy * h);
    C.position.copy(s).addScaledVector(this.eye, d); C.up.copy(UP); C.lookAt(s); C.fov = 2 * Math.atan(h / d) * 180 / Math.PI; C.updateProjectionMatrix(); C.updateMatrixWorld(); K.foc = d;
  }
  dispose() { const S = this.S; motor('show', null); for (const m of this.cast.values()) { m.v.dispose(); m.plate.dispose(); } if (S.dead) return; S.show = null; for (const o of S.cars) o.v.obj.visible = true; S.shot = S.trackside(); }
}
// Fingers and mouse on the garage's empty space. As with the thumbs (input.js) nobody waits for a finger to say goodbye: each touch event brings the list of all that are there.
export function hands(el, get, moved) {
  const mine = e => el.contains(e) && !e.closest('button,.shelf,.card'); let P = [], way = 0, two = false, t0 = 0, away = 0;
  const busy = on => { clearTimeout(away); if (on) el.classList.add('look'); else away = setTimeout(() => el.classList.remove('look'), 260); };
  const set = (L, ok = true) => {
    const s = get(), was = P, same = L.length === was.length && L.every((f, i) => f.id === was[i].id); P = L; if (!was.length && L.length) { way = 0; two = false; t0 = performance.now(); el.classList.add('held'); s && s.grab(); }
    if (L.length > 1) two = true; if (same && L.length && s) { const a = L[0], a0 = was[0]; if (L.length > 1) { const b = L[1], b0 = was[1], r = Math.hypot(a.x - b.x, a.y - b.y) / Math.max(20, Math.hypot(a0.x - b0.x, a0.y - b0.y)), x = (a.x + b.x) / 2, y = (a.y + b.y) / 2; s.near(r, x, y, x - (a0.x + b0.x) / 2, y - (a0.y + b0.y) / 2); busy(true); moved(); } else { const dx = a.x - a0.x, dy = a.y - a0.y, w = way; way += Math.hypot(dx, dy); if (way > 7) { if (w <= 7) { busy(true); moved(); } s.turn(dx, dy); } } }
    if (was.length && !L.length) { el.classList.remove('held'); busy(false); if (s) { s.let(); if (ok && way <= 7 && !two && performance.now() - t0 < 450) s.tap(was[0].x, was[0].y); } }
  };
  if ('ontouchstart' in window) for (const k of ['touchstart', 'touchmove', 'touchend', 'touchcancel']) el.addEventListener(k, e => set([...e.touches].filter(t => mine(t.target)).slice(0, 2).map(t => ({ id: t.identifier, x: t.clientX, y: t.clientY })), k !== 'touchcancel'), { passive: true });
  const at = e => [{ id: 'm', x: e.clientX, y: e.clientY }], own = e => e.pointerType !== 'touch' || !('ontouchstart' in window);
  el.addEventListener('pointerdown', e => { if (!own(e) || e.button || !mine(e.target)) return; try { el.setPointerCapture(e.pointerId); } catch { } set(at(e)); }); el.addEventListener('pointermove', e => { if (own(e) && P.length) set(e.buttons ? at(e) : []); }); for (const k of ['pointerup', 'pointercancel']) el.addEventListener(k, e => { if (own(e) && P.length) set([], k === 'pointerup'); });
  // wheel and trackpad: up and down looks closer, sideways turns, two fingers apart (which browsers report as ctrl) looks closer too
  el.addEventListener('wheel', e => { if (!mine(e.target)) { if (e.ctrlKey) e.preventDefault(); return; } e.preventDefault(); const s = get(), k = e.deltaMode ? 16 : 1, x = clamp(e.deltaX * k, -120, 120), y = clamp(e.deltaY * k, -120, 120); if (!s) return; if (!e.ctrlKey && Math.abs(x) > Math.abs(y)) s.turn(-x, 0); else s.near(Math.exp(-y * (e.ctrlKey ? .011 : .0022)), e.clientX, e.clientY); busy(true); busy(false); moved(); }, { passive: false });
  let sc = 1; if (!('ontouchstart' in window)) for (const k of ['gesturestart', 'gesturechange', 'gestureend']) el.addEventListener(k, e => { e.preventDefault(); const s = get(); if (k === 'gesturechange' && s) { s.near(e.scale / sc, e.clientX, e.clientY); busy(true); busy(false); moved(); } sc = k === 'gesturechange' ? e.scale : 1; });   // Safari on a Mac
}
