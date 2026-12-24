// Things somebody left behind, and what happens when you find them.
import { Trail } from './props.js'; import { SC } from './scenes.js'; import { V, facing } from './stage.js'; import { tsfx } from './sound.js';
// something small to find: roll up, look at it, remember
export const find = (id, x, z, path, o = {}) => ({ id, x, z, y: o.y || 0, r: o.r || 9, stage: o.stage, scene: S => (function* () {
  const me = S.sess.me, Q = V(x, (o.y || 0) + (o.h ?? 1), z), b = () => ({ x: me.v.mid.x, y: o.y || 0, z: me.v.mid.z, yaw: facing(me.v.mid, Q) }), s = o.side || 1; me.eye = Q; S.mood(me, 'curious', { beam: .3 }); yield () => Math.abs(me.c.speed) < 1.5; S.cam(b(), [6.6, 1.25, -2.2 * s], [1.2, .75, 0], 34, { e2: [6.0, 1.15, -1.7 * s], d: 3 }); yield .35; yield* S.spin(me, facing(me.v.mid, Q), .35); S.hop(me, .6); yield .7;
  const d = Math.hypot(Q.x - me.v.mid.x, Q.z - me.v.mid.z); if (o.see) yield* o.see(S, me, Q); else if (o.over) S.cam(b(), o.over[0], [d, .3, 0], o.over[2], { e2: o.over[1], d: 3 }); else S.cam(b(), [-4.6, 2.7, 2.3 * s], [d * .8, o.h ?? 1, .2], 36, { e2: [-3.4, 2.4, 1.9 * s], d: 3.5 }); tsfx('found', { v: .55 }); S.glint(Q, undefined, 5); if (!o.see) yield 1.8; if (path) { if (o.cam) S.cam(b(), ...o.cam); else if (o.over || o.see) S.cam(b(), [-4.6, 2.7, 2.3 * s], [d, 1, .2], 36, { e2: [-3.4, 2.4, 1.9 * s], d: 3.5 }); yield* SC.memory(S, null, path, { y: o.y || 0, ...o.mem }); }
})() });
for (const k of ['block', 'nut', 'flour', 'prints', 'strip', 'comic', 'pin']) SC.after[k] = S => S.roam();
export const MUD = { c: [.30, .22, .15], w: .26, drops: .5 }, DUST = { c: [3.0, 2.9, 2.7], w: .2, drops: .14 }, FLOUR = { c: [3.6, 3.5, 3.3], w: .22, drops: .3 }, WET = { c: [.34, .42, .5], w: .24, drops: .4 };
export const trail = (S, L, look) => new Trail(S.core, S.sess.w, L, look);
