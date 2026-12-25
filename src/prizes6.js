// The prize cars of the tour At the Fair: words, paint, handling (as in prizes.js), and the colors that only they use (as MT in gfx/cars.js). Shapes: bake/prizes6.py writes data/cars6.bin.
export const FILE6 = 'cars6';
export const CARS6 = {
  gallop: { name: 'Gallop', about: 'Ran away from the carousel. In a circle.', stamp: 'Hold the pole', col: '#f0c46a', paint: ['#f1e9da', '#c9bda8', '#c22f22', 20, '12'], tone: 1.04, h: { acc: 1.04, top: 1.0, soft: 1.15 }, bot: { nerve: .99, wob: .8, slide: .6, elbow: .5 } },
  floss: { name: 'Floss', about: 'Mostly air. Do not park in the rain.', stamp: 'Sticky side up', col: '#ff9ac8', paint: ['#f7eef0', '#e0558f', '#e0558f', 21, '3'], tone: 1.16, h: { mass: .92, acc: 1.07, top: .985 }, bot: { nerve: .97, wob: 1, slide: .8, elbow: .3 } },
  twice: { name: 'Twice', about: 'Nobody knows if it is coming or going.', stamp: 'This side front', col: '#c9b0ff', paint: ['#4a2468', '#e9e2f2', '#c9ccd8', 22, '11'], tone: .98, h: { turn: 1.05, top: .99, slide: 1.05 }, bot: { nerve: 1.0, wob: .5, slide: .9, elbow: .6 } },
  rattler: { name: 'Rattler', about: 'Keeps its arms and legs inside.', stamp: 'Not under 90 cm', col: '#ff6a4a', paint: ['#c22a1e', '#f0c04a', '#f3e6cc', 23, '1'], tone: .82, h: { mass: 1.2, top: 1.03, acc: .96 }, bot: { nerve: 1.04, wob: .4, slide: .5, elbow: .8 } },
};
export const COLORS6 = {
  c_carm: ['#a3201c', .335, 0], c_plank: ['#a87444', .56, 0], c_mane: ['#d99a34', .425, .1], c_hoof: ['#231c1a', .47, 0], c_saddle: ['#b9202c', .385, 0], c_leather: ['#6a3c1e', .515, 0],
  c_sugar: ['#fdf6f8', .78, 0], c_floss: ['#f49ac0', .93, 0], c_floss2: ['#ee7fae', .86, 0], c_paper: ['#f3ecdc', .70, 0], c_scal: ['#e0558f', .405, 0], c_mirr: ['#dfe6f0', .14, .45], c_seat: ['#1d1a20', .495, 0], c_grip: ['#17181c', .75, 0],
};
