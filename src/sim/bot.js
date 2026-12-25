// The other drivers. They steer with the same wheel and spring you have.
import { each } from '../prizes.js';
import { V, add, sub, mul, dot, clamp, lerp, sat, rng, norm, cross } from './math.js';
export const DRIVERS = { // nerve: corner speed, wob: how untidy, slide: how fond of the spring, elbow: how close they squeeze
  captain: { nerve: .97, wob: .5, slide: .7, elbow: .6 }, biscuit: { nerve: .95, wob: 1.1, slide: .9, elbow: .5 }, midnight: { nerve: 1.03, wob: .3, slide: 1, elbow: .7 }, picnic: { nerve: .93, wob: .5, slide: .4, elbow: .2 }, dozer: { nerve: .95, wob: .6, slide: .6, elbow: 1 }, sundae: { nerve: .94, wob: .8, slide: .8, elbow: .4 }, zip: { nerve: 1.04, wob: .4, slide: .7, elbow: .5 }, nickel: { nerve: .98, wob: .7, slide: .6, elbow: .8 }, gold: { nerve: 1.06, wob: .2, slide: 1, elbow: .6 }, ...each(p => p.bot),
};
const EASE = .89;   // since they catch their slides in time they lose little on the way: this keeps their best laps where they were
export class Bot {
  constructor(car, world, skill = 1, seed = 1) { this.c = car; this.w = world; this.skill = skill; this.d = DRIVERS[car.kind] || DRIVERS.captain; this.r = rng(seed * 7919 + 13); this.ph = this.r() * 9; this.lane = 0; this.laneT = 0; this.from = 0; this.join = 0; this.sl = 0; this.stuck = 0; this.jam = 0; this.k = 1; this.mark = [0, -1e9]; this.react = .15 + this.r() * .3; }
  // Where there is a second way they have to make up their minds. They can see what a person sees: what the drum does now, and how long it goes on doing it. Some look closely, some love a gamble, and nobody wants to queue
  second(dt, go, lead) {
    const c = this.c, w = this.w; if (this.way !== c.alt) { this.way = c.alt; this.mark = [0, -1e9]; } if (c.alt) { if (w.track === c.alt.T) return false; w.on(c, () => this.think(dt, go, lead)); return true; }
    const d = w.fork - c.s, near = go && d > 5 && d < 22; if (near && this.took === undefined) this.took = this.dare(c); if (!near) this.took = undefined; c.go = near && this.took; return false;
  }
  dare(c) { const w = this.w, good = w.mach.pays(c), full = w.cars.filter(o => o !== c && o.alt && o.alt.s < w.fork + 90).length; return this.r() < (good ? .86 : .02 + .16 * Math.max(0, this.d.wob - .3)) - full * .22; }
  think(dt, go, lead) {
    const w = this.w; if (w.alt && this.second(dt, go, lead)) return;
    const c = this.c, T = this.w.track, inp = c.input; if (!go) { this.from = c.lat; this.join = 0; inp.steer = 0; inp.gas = 0; inp.drift = false; inp.brake = 0; this.wait = this.react; return; } if (c.ride) { this.mark = [0, c.prog]; this.sl = this.stuck = 0; return; } if (this.wait > 0) { this.wait -= dt; return; }
    this.ph += dt; const v = Math.max(6, c.speed), s = c.s, look = 5 + v * .36, a = T.at(s + look, T.open ? c.idx : undefined);
    if (this.join < 1) { this.join = Math.min(1, this.join + dt / 7); a.o = lerp(this.from, a.o, this.join * this.join * (3 - 2 * this.join)); }   // off the grid everybody keeps to their own side first: eight cars cutting across to the best line at once push each other over the tape
    // choose a side to pass on, and keep off the others
    if ((this.laneT -= dt) < 0) { this.laneT = .25 + this.r() * .3; let want = 0; for (const o of this.w.cars) if (o !== c && o.p) { const [ds, dl] = w.apart(c, o); if (ds > -3.5 && ds < 13 && Math.abs(o.p.y - c.p.y) < 4) { const near = 1 - Math.max(0, ds) / 15; if (Math.abs(dl) < 2.7) want += (dl >= 0 ? 1 : -1) * 2.7 * near * (1.2 - this.d.elbow * .6); } } this.lane = want + Math.sin(this.ph * .7) * this.d.wob; if (this.w.gifts) this.lane = this.w.gifts.lure(c, a.o, this.lane); }
    const BK = this.w.blocks(); let near = null; for (let k = 2; k < 14 + v * .6 && !near; k += 2) { const j = T.idx(s + k); if (BK[j]) near = BK[j]; } if (near) { const h = Math.max(0, a.w / 2 - 1.7), hit = l => near.reduce((m, q) => Math.min(m, Math.abs(q - l)), 99), want = clamp(a.o + this.lane, -h, h); if (hit(want) < 1.7) { let b = want, bs = 1e9; for (let l = -h; l <= h; l += .5) { const f = hit(l), sc = Math.abs(l - want) + (f < 1.7 ? (1.7 - f) * 20 : 0); if (sc < bs) { bs = sc; b = l; } } this.lane = b - a.o; } }
    const st0 = T.St[c.idx], sky = st0 === 'glow' || st0 === 'wire', tape = sky || st0 === 'tape' || st0 === 'ttape' || st0 === 'soft', off = tape ? clamp(T.C[T.idx(s + look * .6)] * look * look * .15, -2.4, 2.4) : 0;   // looking ahead cuts the corner: aim that much further out, to stay inside the lines
    // the toys on the course: into the opening of one, round the others on the side that has room
    let toy = null, td = 36; for (const p of this.w.pieces) if (p.avoid || p.want) { let ds = p.s - s; if (ds < -40) ds += T.len; if (ds < -3 || ds > td) continue; if (p.want) { toy = p.lat; td = ds; continue; } const g = a.o + this.lane, r = p.rad + 1.7, h = p.w / 2 - 1.4; if (Math.abs(p.lat - g) >= r && Math.abs(p.lat - c.lat) >= r) continue; const L = p.lat - r, Q = p.lat + r, okL = L > -h, okQ = Q < h; toy = okL && okQ ? (c.lat < p.lat ? L : Q) : okL ? L : okQ ? Q : p.lat > 0 ? -h : h; td = ds; }
    const hz = this.w.mach && this.w.mach.mind ? this.w.mach.mind(c, this) : null; if (hz && hz.r) { const h = a.w / 2 - 1.4, L = hz.lat - hz.r, Q = hz.lat + hz.r, okL = L > -h, okQ = Q < h; toy = okL && okQ ? (c.lat < hz.lat ? L : Q) : okL ? L : okQ ? Q : hz.lat > 0 ? -h : h; } else if (hz && hz.aim !== undefined) toy = hz.aim;   // a ball from behind, say, or a side that is better than the other
    const lim = Math.max(0, a.w / 2 - (this.join < 1 ? 2.4 : 1.7)), aim = add(a.p, a.r, clamp(toy ?? a.o + this.lane - off, -lim, lim)), d = sub(aim, c.p), fx = dot(d, c.f), rx = dot(d, c.r), ang = Math.atan2(rx, Math.max(1, fx));
    // how fast may the next stretch be taken
    let vmax = 60, bend = 0; for (let k = 0; k < 9; k++) { const q = 3 + k * (3 + v * .16), i = T.idx(s + q), cv = Math.abs(T.C[i]), st = T.St[i]; if (st === 'air' || st === 'loop') continue; const vc = EASE * Math.sqrt(46 * this.d.nerve * this.skill * (0.92 + .08 * this.k) / Math.max(cv, .004)), brk = Math.sqrt(vc * vc + 2 * 26 * Math.max(0, q - v * .12)); vmax = Math.min(vmax, brk); if (q < v * .75) bend = Math.abs(T.C[i]) > Math.abs(bend) ? T.C[i] : bend; }
    if (this.w.gate(T.idx(s + 10)) && Math.abs(c.lat) > a.w / 2 - 3) vmax = Math.min(vmax, 27); const wide = Math.abs(c.lat) > (c.w_ || a.w) / 2 - 1.6 && c.ground > 1 && dot(c.v, T.R[c.idx]) * Math.sign(c.lat) > 1.5; if (wide) { vmax *= .84; this.sl = 0; }
    // spin: how much faster it is turning than the road does. Without a hand against it they came out of a long slide across the road and shot over the line
    const pace = this.skill * (lead ? clamp(1 - lead * .00042, .90, 1.06) : 1); const spin = c.w ? -dot(c.w, c.u) - v * T.C[c.idx] : 0; let steer = clamp(ang * 2.6 - spin * .3, -1, 1), gas = v < Math.min(vmax, 46 * pace * EASE) ? 1 : 0, brake = v > vmax * 1.10 ? sat((v - vmax * 1.06) / 8) : 0;
    // slide through the long bends to wind the spring
    if (!this.sl && !wide && !(tape && c.lat * Math.sign(bend) > a.w / 2 - 2.6) && Math.abs(bend) > .030 && v > 17 && c.ground >= 3 && Math.abs(ang) > .16 && this.d.slide * this.skill > .5 && Math.sign(bend) === Math.sign(ang)) this.sl = Math.sign(bend);
    if (this.sl) { const out = ang * this.sl; steer = clamp(this.sl * .12 + (ang - c.slipA * .0) * 2.0, -1, 1); if (out < -.10 || tape && c.lat * this.sl > a.w / 2 - 1.4 || Math.abs(bend) < .014 && out < .10 || v < 11 || c.ground < 2 && c.air > .3) this.sl = 0; if (c.level > 0) brake = 0; gas = 1; }
    if (c.air > .2) steer = clamp(ang * 1.2, -.5, .5); inp.steer = lerp(inp.steer, steer, 1 - Math.exp(-dt * 16)); inp.gas = brake > .2 ? 0 : gas; inp.brake = brake; inp.drift = !!this.sl;
    if (hz && hz.slow && v > 9) { inp.gas = 0; inp.brake = Math.max(inp.brake, .7 * hz.slow); inp.drift = false; }
    if (c.ghost > 1.4) this.mark = [0, c.prog];   // just put back: that is no standing still
    if ((this.mark[0] += dt) > 4.5) { if (c.prog - this.mark[1] < 7 && c.limp <= 0) this.w.rescue(c); this.mark = [0, c.prog]; }
    if (c.speed < 2.5 && c.ground) { this.stuck += dt; if (this.stuck > 1.1) { inp.gas = 0; inp.brake = 1; inp.steer = -Math.sign(ang || 1); inp.drift = false; if (this.stuck > 2.2) { this.stuck = .4; if (++this.jam > 2) { this.w.rescue(c); this.jam = 0; } } } } else { this.stuck = 0; if (c.speed > 12) this.jam = 0; }
  }
}
