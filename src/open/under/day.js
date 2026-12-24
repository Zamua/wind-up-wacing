// What there is in the storm drain and where. Places are written as in bake/under.py: x to the east, y to the north.
const PI = Math.PI, H = PI / 2;
export const P = (x, y, z = 0, yaw = 0) => ({ x, y: z, z: -y, yaw });
const D = (x, y, o) => ({ x, z: -y, ...o });
export const CAMP = P(-200, 127, 6.1), RIM = 6.1, WHEEL = P(-200, -28, 1), GATE = P(-240, -112), HOLE = P(-40, -170);
export const onCamp = (p, m = 0) => p.x > -237 - m && p.x < -163 + m && -p.z > 87 - m && -p.z < 167 + m && p.y > 4 - m;
// where everybody is while nothing happens, and which way they look
export const SEAT = {
  camp: { teddy: P(-211, 148, RIM, -.9), sock: P(-223, 128, RIM, -.1), knight: P(-207, 120, RIM, .4), duck: P(-196, 146, RIM, -2.2) },
  wheel: { teddy: P(-178, -28, 1, H), sock: P(-226, 6, 0, -.9), knight: P(-207, 92, RIM, -H), duck: P(-196, 92, RIM, -H) },
  bye: { teddy: P(-213, -93, 0, -H), sock: P(-213, -130, 0, H), knight: P(-203, -96, 0, -H), duck: P(-196, -94, 0, -H - .3) },
};
export const BED = P(-218, 57, 0, H);   // the crocodile beside the camp, with its chin on the edge
export const DAY = {
  room: 'under', look: 'nickel', wind: 3, quiet: true, endless: true, dark: true, candle: true, look_: { ex: 1.25, mirror: 1 }, crew: [], start: () => P(418, -50, 84, H), clown: () => null, dress: () => { }, ways: () => [], way: () => -1,
  stand: [P(418, -50, 84, H), P(418, 108, 0, PI - .3), P(352, 124, 0, PI), P(-170, 100, 0, PI * .8), P(-196, 60, 0, -H), P(-222, -112, 0, PI), P(-160, 60, 0, PI * .75)],
  drips: [D(309, 98, { y: 23, r: 3.2, on: 1.9, off: 1.6 }), D(303, 20, { y: 23, r: 6, on: 1.5, off: 2.0 }), D(303, -62, { y: 23, r: 9, on: 1.3, off: 2.2 }), D(120, -92, { r: 7 }), D(40, 10, { r: 8, at: 3 }), D(-40, 78, { r: 7, on: 2.2 }), D(-120, 128, { r: 7, on: 1.6, off: 2 }), D(-120, -10, { r: 6 }), D(120, -164, { y: 22, r: 4.4, on: 1e9, off: 0 })],
};
