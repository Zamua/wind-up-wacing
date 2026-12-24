// A hand on the wheel. At speed a small move of a thumb, a stick or a key stays a small move of the car, and a full one still gives nearly the full lock: banked corners need it.
import { G } from './car.js';
export const FEEL = { calm: .65, mid: .3, quick: 0 };   // how much the middle of the slide is softened at speed
export function hand(s, c, drift, feel = 'mid') {
  if (drift || c.drift || c.ground < 2) return s; const v = Math.abs(c.speed), k = Math.max(0, Math.min(1, (v - 8) / 22)), full = .56 * c.h.turn / (1 + .04 * v) * v / 2.5, lock = Math.max(.6, Math.min(1, 2.3 * 1.72 * G / Math.max(v, 1) / full));
  return Math.sign(s) * Math.pow(Math.abs(s), 1 + (FEEL[feel] ?? FEEL.mid) * k) * lock;
}
