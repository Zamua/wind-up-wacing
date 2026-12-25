// The neighborhood goes on without you: what lives and stirs in the places of the open story besides those who have a part in it. where.js says what there is where, every piece is a class of its own, and none of them has anything solid: nothing here ever stops, catches or trips a car.
// new Life(S) reads the list of S.id, `yield* life.raise()` makes it. A piece has tick(dt) (dt 0: the world stands still), dispose(), and honk(p) if it hears you. How to give a new place some life: README.md
import { LIFE } from './where.js';
export const lifeBodies = id => (LIFE[id] ? LIFE[id].bodies || [] : []);
export class Life {
  static has(id) { return !!LIFE[id]; }
  constructor(S) { this.S = S; this.L = []; this.def = LIFE[S.id]; }
  *raise() { for (const f of this.def.has) { const o = f(this.S); if (o) this.L.push(o); yield; } }
  of(C) { return this.L.find(o => o instanceof C); }
  honk(p) { if (this.def.deaf && this.def.deaf(this.S)) return; for (const o of this.L) if (o.honk) o.honk(p); }
  tick(dt) { for (const o of this.L) o.tick(dt); }
  dispose() { for (const o of this.L) if (o.dispose) o.dispose(); }
}
