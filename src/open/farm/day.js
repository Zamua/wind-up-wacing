// What there is in the fields and where. Places are written as in bake/farm.py: x to the east, y to the north.
const PI = Math.PI, H = PI / 2;
export const P = (x, y, z = 0, yaw = 0) => ({ x, y: z, z: -y, yaw });
export const GATE = P(1640, -1290), CROSS = P(1640, -2270), ARCH = P(1180, -2480), SCARE = P(1180, -1740), BAY = P(1572, -1806), CLOWN = [1652, -1716], RAIL = -2270, RZ = 24;
// the pigeon's place on the gate side of the meadow, and the way it flies round to show you everything
export const PERCH = P(1690, -1452, 0, PI * .8), LOOP = [[1600, -1560, 130], [1400, -1700, 190], [1180, -1960, 240], [1500, -2300, 260], [1900, -2260, 250], [2300, -1900, 260], [2230, -1660, 230], [2010, -1610, 190], [1850, -1560, 120], [1760, -1500, 56]], AWAY = [[1640, -1480, 34], [1560, -1510, 74], [1450, -1490, 130], [1350, -1450, 185], [1290, -1430, 225]], OFF = { button: AWAY, park: AWAY, square: AWAY, site: AWAY, town: AWAY };
export const FARM = {
  room: 'farm', laps: 1, look: 'dozer', no: 'chin', rise: 1.1, wind: 3, quiet: false, look_: { mirror: 0, ex: 1.38 }, crew: [['dozer', ['#b5382a', '#f3ead6', '#2b2a2c', 0, '3'], .88], ['picnic', ['#3f7a4a', '#f0d79a', '#cfd3d6', 0, '8'], .85], ['dozer', ['#d9a32c', '#2b2a2c', '#efe3c4', 0, '5'], .84]],
  near: 40, flues: [{ x: 1996, z: 2050 }],
  start: () => P(1640, -1330, 7, -H), clown: S => P(...CLOWN, S.ground(CLOWN[0], -CLOWN[1]), PI), dress: () => { }, ways: () => [], way: () => -1, tick: (S, dt) => S.turf && S.live(dt), opened: S => S.freed(),
  seats: S => [[9.4, 5.6, .5], [7.0, -6.4, -.6], [12.6, -8.4, -.4]].map(q => { const p = S.host.spot(...q); p.y = S.ground(p.x, p.z) + .6; return p; }),
};
