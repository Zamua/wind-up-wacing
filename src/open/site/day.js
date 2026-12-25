// What there is on the way home: the creek, the building site above it, Mill Road with the last bus. Places are written as in bake/site.py: x along the road, y to the north.
import { P, KH, BED, GATE, hill } from './ground.js';
const PI = Math.PI;
export const HOST = P(-786, 284, hill(-786, 284), -.25), TOPBALL = P(-588, 74, 214), DROP = P(-836, 177, KH, 0), SPLASH = P(-66, -198, BED + .4, PI), LOO = P(-590, 372), CORNER = { x: 662, y: KH, z: -384, yaw: PI }, GX = (GATE[0] + GATE[1]) / 2;
// where the pigeon sits, and once round the building site with it
export const COOP = [-380, -75], LOOP = [[-470, -84, 60], [-620, -130, 130], [-830, -70, 210], [-950, 120, 270], [-870, 340, 300], [-640, 480, 310], [-380, 490, 310], [-140, 350, 300], [-20, 120, 250], [-10, -120, 180], [-110, -240, 110], [-240, -150, 50]];
const W = L => L.map(([x, y]) => [x, -y]);
// 0: up from the water to the new concrete. 1: over it and to the gate. 2 to 4: up the scaffolding, one level each. 5: from the sand heap to the gate. 6: along the road
export const WAYS = [
  W([[-60, -198], [-120, -188], [-200, -165], [-290, -146], [-362, -112], [-428, -90]]), W([[-428, -90], [-462, -72], [-512, -40], [-546, 4], [-600, 14], [-672, 44], [-694, 120], [-704, 220], [-700, 320], [-700, 396]]),
  W([[-836, 177], [-770, 120], [-700, 62], [-650, 49], [-560, 49], [-420, 49], [-300, 49], [-268, 56], [-268, 70], [-290, 74]]), W([[-268, 60], [-290, 74], [-420, 74], [-560, 74], [-592, 70], [-592, 54], [-570, 49]]), W([[-592, 56], [-570, 49], [-420, 49], [-300, 49], [-268, 56], [-268, 70], [-300, 74], [-440, 74], [-588, 74]]),
  W([[-625, -190], [-622, -130], [-600, -70], [-612, 0], [-672, 44], [-694, 120], [-704, 220], [-700, 320], [-700, 396]]), W([[-700, 400], [-694, 446], [-650, 484], [-560, 494], [-300, 494], [0, 494], [60, 494]]),
];
export const NIGHT = {
  room: 'site', look: 'dozer', dark: true, full: 2, near: 0, look_: { mirror: 0 }, crew: [], start: () => P(92, -200, -39.4, PI), clown: () => HOST, ways: () => WAYS, way: S => S.lead_(), spark: [2.6, 2.0, .9],
};
// ways off for the pigeon, see street/day.js
export const OFF = { button: [[-400, -86, 24], [-483, -83, 73], [-552, -67, 115], [-604, 23, 215]], park: [[-404, -75, 22], [-437, -96, 58], [-435, -241, 129], [-280, -354, 230]], square: [[-400, -86, 24], [-483, -83, 73], [-552, -67, 115], [-604, 23, 215]], farm: [[-400, -86, 24], [-483, -83, 73], [-552, -67, 115], [-604, 23, 215]], town: [[-400, -86, 24], [-483, -83, 73], [-552, -67, 115], [-604, 23, 215]] };
