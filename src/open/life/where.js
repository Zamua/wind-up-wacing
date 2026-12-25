// What lives where. Places are written as in bake/: x to the east, y to the north, z up.
import { Flock } from './birds.js'; import { Cat } from './cat.js'; import { Parked } from './cars.js'; import { Wet } from './wet.js'; import { Flits } from './flits.js'; import { Fires } from './fires.js'; import { Ants } from './ants.js'; import { Frogs } from './frogs.js'; import { Piano, Spots, Whirl, Echo } from './spots.js';
const PI = Math.PI, STREET = [['nickel', -400, 79, PI], ['sundae', 44, -79, 0], ['biscuit', 420, -79, 0], ['dozer', -430, -79, 0], ['midnight', 446, 79, PI]], POOLS = [[-30, 162, 24, 13, 6], [270, 98, 40, 8], [-150, -98, 46, 7], [210, -60, 24, 10], [520, 150, 22, 12, 6], [-330, 150, 26, 11, 6], [330, 20, 30, 13], [-560, -150, 22, 11, 6], [483, -221, 9, 6, 6]];
const row = (x0, x1, y, z, n) => Array.from({ length: n }, (_, i) => [x0 + (x1 - x0) * i / (n - 1), y, z]);
export const LIFE = {
  button: { bodies: [...Flock.bodies, ...Cat.bodies], has: [
    S => new Wet(S, POOLS, { x: -286, y: 178, z: 6, a: 11, b: 7, c: '#2f86c9', yaw: .35 }),
    S => new Parked(S, STREET),
    S => new Flock(S, { at: [-332, 164, 6], n: 5, r: 15, perch: row(-388, -266, 194, 50, 7) }),
    S => new Flock(S, { at: [92, -160, 6], n: 6, r: 17, perch: row(38, 152, -194, 52, 7) }),
    S => new Flock(S, { at: [60, 326, 8], n: 5, r: 18, perch: Array.from({ length: 6 }, (_, i) => [153, 308 + i * 15, 61]) }),
    S => new Cat(S, { beds: [[-62, -152, .5], [250, 158, 2.6], [-250, 160, -.4], [390, -158, 2.2]], run: [[-205, -120], [-205, 120]] }),
    S => new Flits(S, { beds: [[-112, 385, 9, 20], [107, 385, 9, 20], [-267, 240, 10, 20], [328, -365, 9, 18], [-107, -385, 9, 18]], n: 9 }),
    S => new Piano(S, [330, -396, 90]),
    S => new Spots(S, [{ what: 'song', at: [-480, -300, 90], every: 5, far: 260 }, { what: 'song', at: [330, 252, 60], every: 6, far: 240, k: 1.1 }, { what: 'song', at: [96, -268, 60], every: 7, far: 220, k: .9 }, { what: 'chime', at: [0, 392, 90], every: 7, far: 210, v: .45 }, { what: 'bark', at: [560, -390, 30], every: 26, far: 420, v: .4 }, { what: 'wind', every: 7, v: .32 }]),
    S => new Whirl(S, { path: [[[-560, 150], [-420, 156], [-300, 148], [-200, 60], [-120, 20], [20, -10], [180, 10]], [[560, -150], [430, -156], [300, -148], [220, -70], [120, -20], [-40, 10]], [[60, 160], [180, 164], [300, 158], [420, 162], [560, 150]]] }),
  ] },
  park: { bodies: [...Flock.bodies, ...Frogs.bodies], has: [
    S => new Wet(S, S.sess.J.meta.puddles.map(q => [...q, S.ground(q[0], -q[1])])),
    S => new Ants(S, { path: [[1599, -379], [1612, -384], [1623, -393], [1624, -410], [1629, -426], [1640, -437]], n: 46 }),
    S => new Frogs(S, [{ at: [1629, -848, .9], to: [1650, -812] }, { at: [1648, -856, 1.2], to: [1664, -820] }, { at: [1668, -864, 1.5], to: [1680, -826] }, { at: [1683, -518, -1.4], to: [1692, -556] }, { at: [1719, -518, -1.7], to: [1716, -558] }]),
    S => new Flock(S, { at: [1044, -430], n: 6, r: 16, perch: row(988, 1036, -437.6, 47.4, 5) }),
    S => new Flock(S, { at: [1470, -1150], n: 5, r: 15, perch: [[1497, -1170, 50.6], [1485, -1181, 50.6], [1473, -1192, 50.6], [1461, -1202, 50.6]] }),
    S => new Flits(S, { beds: [[1130, -950, 8, 40], [1600, -400, 8, 34], [1960, -1150, 8, 34], [1400, -820, 8, 24]].map(q => [q[0], q[1], S.ground(q[0], -q[1]), q[3]]), n: 12 }),
    S => new Spots(S, [{ what: 'song', at: [1310, -420, 130], every: 4, far: 330 }, { what: 'song', at: [2040, -330, 90], every: 6, far: 300, k: 1.08 }, { what: 'song', at: [1300, -1040, 90], every: 6, far: 300, k: .92 }, { what: 'song', at: [2050, -820, 90], every: 7, far: 300 }, { what: 'toll', at: [2400, 200, 200], every: 70, far: 1900, v: .35 }, { what: 'wind', every: 6, v: .38 }]),
    S => new Whirl(S, { path: [[[1020, -330], [1090, -400], [1160, -470], [1165, -560], [1180, -610]], [[1700, -1040], [1640, -1000], [1560, -1020], [1480, -1080], [1420, -1160]], [[1880, -420], [1960, -480], [2010, -580], [2020, -700]]] }),
  ] },
  square: { bodies: [...Flock.bodies], has: [
    S => new Wet(S, [[1330, 540, 24, 11, 6], [1522, 400, 16, 22, 6], [1050, -98, 46, 7], [1500, 99, 50, 7], [1240, 40, 30, 14], [1897, 386, 13, 9.5, 6], [1650, -96, 40, 8]]),
    S => S.dark ? null : new Flock(S, { at: [1264, 372, 6], n: 6, r: 16, perch: [372, 386, 400, 414, 428].map(y => [1231, y, 57]) }),
    S => S.dark ? null : new Flock(S, { at: [1450, -138, 6], n: 5, r: 13, perch: row(1420, 1480, -188.4, 56.7, 5) }),
    S => S.dark ? new Flits(S, { moth: true, n: 5 }) : null,
    S => new Spots(S, [{ what: 'toll', at: [1500, 1200, 300], every: 60, far: 1900, v: .35 }, { what: 'wind', every: 9, v: .25 }]),
  ] },
  farm: { bodies: [...Flock.bodies, ...Cat.bodies], has: [
    S => new Wet(S, [[2064, -1656, 20, 11], [1622, -1560, 26, 8], [1614, -1920, 22, 9]].map(q => [...q, S.ground(q[0], -q[1])])),
    S => new Flock(S, { at: [1196, -1770], n: 7, r: 14, perch: [[1150, -1740, null], [1160, -1740, null], [1200, -1740, null], [1210, -1740, null]] }),
    S => new Flock(S, { at: [1770, -2040], n: 5, r: 14, perch: row(1720, 1820, -2008, 53, 6) }),
    S => new Cat(S, { beds: [[1900, -1836, .5], [1672, -1800, 2.4], [2126, -2000, -.6]], run: [[1690, -1600], [1560, -1600]] }),
    S => new Flits(S, { beds: [[1760, -1420, 8, 40], [1960, -1420, 8, 40], [1700, -1640, 8, 26], [1500, -2150, 12, 30]].map(q => [q[0], q[1], S.ground(q[0], -q[1]), q[3]]), n: 12 }),
    S => new Spots(S, [{ what: 'cricket', at: [1300, -1560, 8], every: .9, far: 300, shy: 1, k: .97 }, { what: 'cricket', at: [1100, -1900, 8], every: 1.1, far: 300, shy: 1, k: 1.04 }, { what: 'cricket', at: [2320, -1500, 8], every: 1, far: 300, shy: 1 }, { what: 'song', at: [1690, -1392, 90], every: 6, far: 320 }, { what: 'song', at: [2100, -1360, 90], every: 7, far: 320, k: .92 }, { what: 'wind', every: 8, v: .3 }]),
    S => new Whirl(S, { path: [[[1600, -1360], [1610, -1440], [1604, -1540], [1606, -1660]], [[2200, -1420], [2280, -1500], [2360, -1480], [2440, -1600]], [[1760, -1500], [1840, -1460], [1930, -1600], [2020, -1560]]] }),
  ] },
  under: { has: [S => new Echo(S)] },
  site: { has: [
    S => new Wet(S, [[-700, 354, 40, 8], [-560, 520, 44, 16], [60, 500, 30, 12], [300, 590, 30, 9], [620, 505, 30, 12], [860, 570, 30, 10], [-900, 560, 30, 10]]),
    S => new Parked(S, [['nickel', 690, 594, PI], ['biscuit', 215, 594, PI], ['picnic', -700, 594, PI], ['midnight', 960, 594, PI]]),
    S => new Flits(S, { moth: true, n: 5 }),
    S => new Fires(S, { n: 46, beds: [[-300, 300, 0, 48], [100, 310, 0, 55], [420, 300, 0, 48]].map(q => [q[0], q[1], S.ground(q[0], -q[1]), q[3]]) }),
    S => new Spots(S, [{ what: 'cricket', at: [-300, 330, 8], every: .9, far: 260, shy: 1, k: .97 }, { what: 'cricket', at: [100, 340, 8], every: 1.1, far: 260, shy: 1, k: 1.04 }, { what: 'cricket', at: [420, 320, 8], every: 1, far: 260, shy: 1 }, { what: 'bark', at: [900, 1000, 30], every: 40, far: 900, v: .22 }, { what: 'wind', every: 8, v: .3 }]),
  ] },
  night: { has: [
    S => new Wet(S, POOLS), S => new Parked(S, STREET),
    S => new Fires(S, { n: 36, beds: [[-440, 310, 8, 45], [320, 300, 8, 42], [80, -300, 8, 42]] }),
    S => new Flits(S, { moth: true, n: 5 }),
    S => new Spots(S, [{ what: 'cricket', at: [-440, 300, 8], every: .9, far: 230, shy: 1, k: .97 }, { what: 'cricket', at: [320, 280, 8], every: 1.1, far: 230, shy: 1, k: 1.04 }, { what: 'cricket', at: [80, -280, 8], every: 1, far: 230, shy: 1 }, { what: 'chime', at: [0, 392, 90], every: 10, far: 210, v: .35 }, { what: 'wind', every: 9, v: .25 }]),
  ] },
};
