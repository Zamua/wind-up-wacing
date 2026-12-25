// The shops on Button Street East, late in the afternoon: who is where, where your friend's tracks lead, how far you are. Places are written as in bake/square.py: x to the east, y to the north.
import { trail, WET } from '../../tale/clue.js';
const PI = Math.PI, H = PI / 2;
export const P = (x, y, z = 0, yaw = 0) => ({ x, y: z, z: -y, yaw });
export const FOUNT = P(1420, 440), RIM = 26.4, RAMP = P(1296, 317, 6, .83), PERCH = P(1335, 424, RIM, PI + .3), STAND = P(1356, 382, RIM, 2.1), SNATCH = P(1212, 236, 6), CLOCK = P(1303, 684, 6), TABLE = P(1470, 600), CAKE = P(1478, 596, 59), DISH = P(1506, 826, 322), LIFT = P(1905, 686), GULLY = P(910, 108), WRECK = P(1920, -14), TOYS = P(1778, 716, 24), FLUES = [P(1010, 900, 286), P(1050, 900, 286), P(1090, 900, 286)], TREES = [P(1080, 300), P(1740, 290), P(1020, 540), P(1912, 590)], ROOST = P(1840, 420, 6, PI / 2), LOOP = [[1826, 520, 48], [1750, 596, 110], [1600, 610, 165], [1420, 590, 196], [1230, 540, 205], [1130, 420, 205], [1160, 210, 190], [1300, 40, 180], [1520, -40, 170], [1720, 30, 150], [1836, 160, 112], [1842, 300, 66]];
// your friend's: over the road, to the shop with the clocks, and from there up. Then, a day's worth of light later, along the gutter
export const TRACKS = {
  come: [[1150, -194], [1151, -120], [1149, -40], [1151, 60], [1154, 130], [1172, 190], [1212, 236], [1216, 300], [1210, 400], [1214, 500], [1250, 575], [1296, 640], [1303, 676]], go: [[1303, 676], [1308, 640], [1326, 611], [1385, 600], [1470, 600], [1590, 600], [1660, 610], [1740, 632], [1820, 628], [1880, 640], [1903, 668]],
  roofs: [[1905, 720], [1900, 770], [1850, 812], [1790, 846], [1730, 850], [1660, 850], [1590, 842], [1540, 836]], jump: [[1470, 819], [1440, 806], [1400, 792], [1350, 790], [1334, 800], [1324, 850], [1296, 867], [1236, 868], [1160, 868], [1090, 862], [1050, 838], [1062, 800], [1074, 781], [1098, 743]], gutter: [[1916, -8], [1890, 20], [1862, 58], [1820, 84], [1760, 95], [1640, 98], [1500, 96], [1380, 99], [1260, 97], [1130, 99], [1010, 97], [935, 95], [913, 100], [910, 112]],
};
const flip = L => L.map(q => [q[0], -q[1]]), W = Object.values(TRACKS).map(flip); export const [COME, GO, ROOFS, JUMP, GUTTER] = W;
export const DAY = {
  flues: FLUES, trees: TREES,
  room: 'square', look: 'zip', no: 'palm', wind: 3, look_: { mirror: 0, ex: 1.4 }, crew: [['midnight', ['#b3122a', '#f6efe2', '#dfe3e6', 0, '1'], .88], ['sundae', ['#1c4fae', '#f6efe2', '#dfe3e6', 0, '2'], .85], ['dozer', ['#e9a81c', '#1b1c22', '#dfe3e6', 0, '3'], .82]],
  start: () => P(1150, -168, 6, H), clown: () => ({ ...TOYS, yaw: 0 }), near: 30, ways: () => [COME, GO, ROOFS, JUMP, GUTTER].map(p => p), way: S => [0, -1, -1, -1, 1, 1, 2, 3, 4, 4][S.k] ?? -1, trails: S => [trail(S, [{ p: COME.slice(0, 11), y: 6, a: [.55, .85] }, { p: COME.slice(9), y: 6, a: [.85, .9] }, { p: GO.slice(0, 5), y: 6, a: [1, .8] }], WET)],
};
// ways off for the pigeon, see street/day.js
export const OFF = { button: [[1841, 443, 22], [1815, 504, 52], [1680, 519, 112], [1563, 490, 156]], park: [[1840, 444, 20], [1815, 496, 62], [1713, 533, 124], [1551, 513, 205]], site: [[1841, 443, 20], [1816, 496, 62], [1720, 540, 124], [1574, 559, 196]], farm: [[1840, 444, 20], [1815, 496, 62], [1713, 533, 124], [1551, 513, 205]], town: [[1840, 444, 20], [1815, 496, 62], [1713, 533, 124], [1551, 513, 205]] };
