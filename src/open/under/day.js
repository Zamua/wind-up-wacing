// What there is in the storm drain and where. Places are written as in bake/under.py: x to the east, y to the north.
const PI = Math.PI, H = PI / 2;
export const P = (x, y, z = 0, yaw = 0) => ({ x, y: z, z: -y, yaw });
const D = (x, y, o) => ({ x, z: -y, ...o });
export const DAY = {
  room: 'under', look: 'nickel', wind: 3, quiet: true, endless: true, look_: { ex: 1.25 }, crew: [], start: () => P(418, -50, 84, H), clown: () => null, dress: () => { }, ways: () => [], way: () => -1, candle: true,
  stand: [P(418, 110, 0, H), P(405, 121, 0, PI), P(300, 60, 0, -H), P(-160, 90, 0, PI), P(-160, -20, 0, PI), P(-230, -112, 0, PI)],
  drips: [D(309, 98, { y: 23, r: 3.2, on: 1.9, off: 1.6 }), D(303, 20, { y: 23, r: 6, on: 1.5, off: 2.0 }), D(303, -62, { y: 23, r: 9, on: 1.3, off: 2.2 }), D(120, -92, { r: 7 }), D(40, 10, { r: 8, at: 3 }), D(-40, 78, { r: 7, on: 2.2 }), D(-120, 128, { r: 7, on: 1.6, off: 2 }), D(-120, -10, { r: 6 })],
};
