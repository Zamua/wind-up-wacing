// The fields south of the park. What it is about: README.md (spoilers)
import { Place, flat } from '../place.js'; import { V, clamp, lerp, rel } from '../../tale/stage.js';
import { FARM, P } from './day.js'; import { Crops } from './crops.js';
export class Farm extends Place {
  static id = 'farm'; static D = FARM; static ACT = {}; static bodies = ['bird_pigeon'];
  *live_() { this.crops = new Crops(this); this.extra.push(this.crops); yield; }
  spawn() { return FARM.start(); }
  freed() { }
  live(dt) { const me = this.sess.me, p = me.v.mid; this.crops.tick(); this.crops.gap(this.mode === 'roam' || this.mode === 'race' ? p : null); const v = me.c.v; if (dt && p.x < 1560) this.crops.tread(p.x, p.z, v.x, v.z); }
}
