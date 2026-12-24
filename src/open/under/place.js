// The storm drain. Dark, wet and full of echoes, and the only light one has is a birthday candle on the roof. Full of spoilers.
import * as T from 'three'; import { Place, flat } from '../place.js'; import { V, facing, clamp, lerp } from '../../tale/stage.js'; import { tsfx } from '../../tale/sound.js'; import { sfx, hush } from '../../audio.js';
import { Item, top } from '../things.js'; import { Flame } from '../flame.js'; import { DAY, P } from './day.js'; import { Teas, Drips } from './lights.js'; import { Croc } from '../croc.js'; import { Teddy } from '../teddy.js'; import { Sock, Knight, Duck, Rat } from './folk.js';
const PI = Math.PI, H = PI / 2;
export class Under extends Place {
  static id = 'under'; static D = DAY; static bodies = ['croc', 'teddy', 'sock', 'knight', 'duck', 'rat'].map(n => 'under_' + n);
  spawn() { return DAY.stand[this.k] || DAY.stand[1]; }
  live_() {
    const S = this.sess, me = S.me, M = S.J.meta; this.roof_ = true; for (const q of ['cap', 'candle']) if (!this.have(q)) this.gain(q); this.candle = new Item(this, 'candle', { x: 0, y: 0, z: 0 }).to(() => top(me, 'candle', .28)); this.cap = new Item(this, 'cap', { x: 0, y: 0, z: 0 }).to(() => top(me, 'cap')); this.flame = new Flame(this, this.candle); this.teas = new Teas(this, M.tea); this.drips = new Drips(this, DAY.drips); this.extra.push(this.candle, this.cap, this.flame, this.teas, this.drips);
    S.hallSim = () => { S.hall = this.teas.k; }; this.core.U.uMist.value = .035; if (this.k > 1) this.flame.light(true);
  }
  demo() { const S = this.sess, N = ['croc', 'teddy', 'sock', 'knight', 'duck', 'rat'], G = N.map(n => this.shapes[n]), K = [Croc, Teddy, Sock, Knight, Duck, Rat], at = [[0, -20], [40, 20], [30, 24], [26, 32], [50, 30], [62, 20]]; this.dm = {}; N.forEach((n, i) => { const o = this.dm[n] = new K[i](this.core, S.rv, G[i], S.w, { x: at[i][0], y: 0, z: at[i][1], yaw: 0 }); this.extra.push(o); }); }
  drain() { this.sess.me.c.pace = 1; }
  path() { this.goal = null; }
  think(dt) {
    const S = this.sess, me = S.me, p = me.v.mid, F = this.flame; if (!F.lit) { const [q, d] = this.teas.near(p); if (q && d < 5.5) F.light(); } else if (this.drips.wet(F.tip)) { F.out('drop'); this.mood(me, 'startled'); this.later(1, () => this.mood(me, 'awake')); } this.rest(dt, p);
  }
  live(dt) { if (this.paused) return; const p = this.sess.me.v.mid; this.candle.tick(dt); this.cap.tick(dt); this.teas.tick(dt); this.drips.tick(dt, p, d => { const n = this.near(V(d.x, d.f, d.z)); sfx('drip', { ...n, v: (n.v ?? .5) * .35, wet: .8 }); }); this.flame.tick(dt); if (this.dm) for (const k in this.dm) this.dm[k].act(dt); this.core.U.uHall.value = this.teas.glow; }
}
