// Who comes at the end: everybody you have helped on the way, each from where one met them. They are made while the bus is still on its way, and wait out of sight.
import { V, facing } from '../../tale/stage.js'; import { log } from '../log.js'; import { P, HOME, PORCH } from './day.js';
import { Gnomes } from '../street/gnomes.js'; import { Squirrel, PAWS } from '../street/squirrel.js'; import { Duck } from '../park/duck.js'; import { Squad } from '../park/soldiers.js'; import { Crow } from '../square/crow.js'; import { Croc } from '../croc.js'; import { Teddy } from '../teddy.js'; import { Dog } from '../site/dog.js'; import { Toy, TOYS } from '../toys.js'; import { found } from '../locks.js';
const PI = Math.PI, H = PI / 2, FAR = { x: 0, y: -300, z: 900, yaw: 0 };
export const NAMES = ['squirrel', 'crow', 'duck', 'soldiers', 'croc', 'teddy', 'dog'];
// ---- the gnomes, as nobody ever sees them: between two pictures they are somewhere else
export class Dwarfs extends Gnomes {
  set(g, x, z, y) { this.move(g, x, z); if (y !== undefined) { g.p.y = y; g.t.put(x, y, z, g.yaw); g.c.setTranslation({ x, y: y + 4, z }); } }
  home() { this.mode = 'still'; for (const g of this.L) { this.set(g, g.h.x, g.h.z); this.turn(g, g.k * 1.2566 + 3.6); } }
  // one on top of the other, and the one with the finger is the highest
  tower(x, z, y, yaw) { this.L.forEach((g, i) => { this.set(g, x + [0, .5, -.4, .3, 0][i], z + [0, -.3, .4, .2, 0][i], y + i * 12.9); this.turn(g, yaw + [.25, -.3, .2, -.15, 0][i]); }); }
  // on the steps, side by side, with their backs to the door
  steps() { this.L.forEach((g, i) => { const x = [-48, -36, 37, 49, -24][i]; this.set(g, x, i === 4 ? -352 : -345, i === 4 ? PORCH : 19.4); this.turn(g, -H + [.5, .3, -.3, -.5, .2][i]); }); }
}
export class Folk {
  constructor(S) { this.S = S; this.o = {}; this.is = {}; this.tin = []; }
  who(n) { const S = this.S; return !!S.flag(n) || n === 'squirrel' && (log().k.button || 0) > 4 || !!S.everyone; }
  *raise() {
    const S = this.S, c = S.core, rv = S.sess.rv, w = S.sess.w, s = S.shapes, y = (x, z) => S.turf.y(x, z), o = this.o; o.squirrel = new Squirrel(c, rv, s.squirrel, w, FAR); o.squirrel.PAWS = PAWS; yield; o.crow = new Crow(c, rv, s.crow, w, FAR); yield; o.duck = new Duck(c, rv, s.duck, FAR); yield; o.soldiers = new Squad(c, rv, s.soldiers, ['officer', 'aim', 'radio', 'look', 'mine', 'aim'].map((k, i) => [k, i * 5, -300, 900, H]), { ground: y }); yield; o.croc = new Croc(c, rv, s.croc, w, FAR); yield; o.teddy = new Teddy(c, rv, s.teddy, w, FAR); yield; o.dog = new Dog(c, rv, s.dog, y, FAR); yield;
    o.soldiers.told = (q, what, k) => { if (q.p.y > -99 && (what !== 'step' || Math.random() < .5)) S.tap(q.p, what, k); }; o.dog.tread = run => S.thump(o.dog.p, run); for (const n of NAMES) this.show(n, false); yield; for (const k of TOYS) if (found(k) || S.everyone) this.tin.push(new Toy(S, k, FAR).show(false));
  }
  // the lost toys you have let out: in two rows, left and right of the path
  spot(i) { const e = i % 2 ? 1 : -1, k = i >> 1, x = e * (10.5 + k * 3.6), q = 296 - k * 4.4 - (e < 0 ? 0 : 2); return { x, y: this.S.turf.y(x, -q), z: -q, yaw: facing({ x, z: -q }, { x: 0, z: -276 }) }; }
  show(n, on) { const o = this.o[n]; this.is[n] = on; if (n === 'soldiers') { o.g.visible = on; for (const q of o.L) q.new = true; } else o.on = on; return o; }
  // where everybody ends up: a picture of all of them
  place(n) {
    const S = this.S, o = this.o[n], y = (x, q) => S.turf.y(x, -q), at = (x, q) => V(x, y(x, q), -q); if (!this.who(n)) return this.show(n, false); this.show(n, true);
    if (n === 'squirrel') { o.stop(); o.p.copy(at(-25, 276)); o.dir = o.want = -.6; } if (n === 'crow') { o.air = o.hop = null; o.p.copy(S.pump.top).setY(S.pump.top.y + .3); o.dir = o.want = PI + .5; } if (n === 'duck') { o.walk(0); o.p.copy(at(33, 262)); o.dir = PI - .75; o.a.set({ low: 0 }); }
    if (n === 'soldiers') o.L.forEach((q, i) => { q.halt(); q.st = null; q.th = 0; q.p.copy(at(-19 + (i % 3) * 5.2, 262 - Math.floor(i / 3) * 6)); q.dir = H * .8 - i % 3 * .1; q.want = undefined; q.new = true; }); if (n === 'croc') { o.place({ x: -76, y: y(-60, 262) + .3, z: -262 }, .32); o.floor = o.p.y; } if (n === 'teddy') { const p = this.ride(); o.place(p, .5); o.a.set({ sit: 1 }); }
    if (n === 'dog') { o.put_(116, -290, PI + .28); o.pose('lie', true); } return o;
  }
  // on the back of the crocodile, or without one, on the grass
  ride() { const c = this.o.croc; return this.is.croc ? c.at('body', V(-3, 4.4, 0)) : V(-46, this.S.turf.y(-46, -268), -268); }
  all() { for (const n of NAMES) this.place(n); this.tin.forEach((t, i) => { const p = this.spot(i); t.path = []; t.q = null; t.p.set(p.x, p.y, p.z); t.yaw = p.yaw; t.show(true); }); }
  act(dt) { const o = this.o; for (const t of this.tin) if (t.on) t.tick(dt); if (this.is.croc) o.croc.floor = this.S.turf.y(o.croc.p.x, o.croc.p.z) + .3; for (const n of NAMES) if (this.is[n] && n !== 'teddy') o[n].act(dt); if (this.is.teddy) { if (this.up !== false && this.is.croc) { const p = this.ride(), t = o.teddy; t.p.copy(p); t.floor = p.y; t.dir = t.want = o.croc.dir + .1; } else o.teddy.floor = undefined; o.teddy.act(dt); } }
  dispose() { for (const n of NAMES) this.o[n] && this.o[n].dispose(); for (const t of this.tin) t.dispose(); }
}
