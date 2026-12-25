// The town behind the arch, at the blue hour: who is where, how far you are. Places are written as in bake/town.py: x to the east, y to the north.
const PI = Math.PI, H = PI / 2;
export const P = (x, y, z = 0, yaw = 0) => ({ x, y: z, z: -y, yaw });
// NAP: where somebody sleeps on the line. HOUSE: where the line ends. BOX: something to sit in, its mouth looks east. TOYS: the clown on the quay
export const NAP = P(0, -112, 0, -H), PLAT = P(-16.5, -132, 1.3), HOUSE = P(-64, -264, 0, PI), BOX = P(-184, -340, .1, 0), MOUTH = P(-163, -340), HOLE = P(-201, -340), TOYS = P(74, -352.5, 0, H), MARKET = P(-53, -216, .3), ROOST = P(-177, -237, 26.05, -.9), WHEEL = P(172, -226);
// places to go on from while somebody is after you, and how one gets to the box from there
export const STANDS = [P(0, -166, 0, -H), P(0, -262, 0, -H), P(-46, -350, 0, PI), P(-104, -350, 0, PI)], LEAD = [[0, -150], [0, -250], [2, -312], [0, -334], [-14, -350], [-40, -351.5], [-70, -351], [-110, -350], [-140, -344], [-182, -340]].map(q => [q[0], -q[1]]);
// the pigeon's ways, all of them under the roof: round the town, off towards the arch, and down from the beams
export const LOOP = [[-140, -275, 46], [-90, -306, 66], [0, -300, 80], [110, -280, 86], [170, -200, 88], [120, -120, 84], [0, -90, 78], [-100, -110, 68], [-178, -146, 60], [-212, -190, 50]], OFF = Object.fromEntries(['button', 'park', 'square', 'site', 'farm'].map(id => [id, [[-140, -262, 44], [-80, -232, 66], [-30, -168, 58], [-12, -132, 50], [-5, -104, 42]]])), INTO = [[-19, 78, -164], [-55, 62, -103], [-63, 46, -31], [-44, 24, 1]];
export const DAY = {
  room: 'town', look: 'zip', no: 'fold', wind: 3, dark: true, look_: { mirror: 0, ex: 1.75 }, crew: [['dozer', ['#d8472c', '#f3e6c8', '#cfd3d6', 0, '7'], .86], ['nickel', ['#2d6a8c', '#f0c23a', '#dfe3e6', 0, '4'], .84], ['picnic', ['#3f8a4a', '#f3e6c8', '#dfe3e6', 0, '9'], .82]],
  start: () => P(0, -44, 0, -H), clown: () => ({ ...TOYS }), near: 30, ways: () => [LEAD, [[74, 346], [40, 341], [8, 322], [0, 280], [0, 180]]], gives: S => S.gives_(), way: S => S.k === 3 ? 0 : -1, trails: () => [], flues: [], trees: [],
};
