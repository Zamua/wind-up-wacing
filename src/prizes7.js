// The prize cars of the tour On Holiday: words, paint, handling (as in prizes.js), and the colors that only they use (as MT in gfx/cars.js). Shapes: bake/prizes7.py writes data/cars7.bin.
export const FILE7 = 'cars7';
export const CARS7 = {
  sleeper: { name: 'Sleeper', about: 'Not a morning car.', stamp: 'Do not disturb', col: '#6f8fe0', paint: ['#1c3472', '#efe6d2', '#b9303a', 24, '22'], tone: .76, h: { mass: 1.25, top: 1.03, acc: .95 }, bot: { nerve: 1.0, wob: .4, slide: .5, elbow: .7 } },
  flurry: { name: 'Flurry', about: 'Clears the road. Mostly of others.', stamp: 'Hand wash only', col: '#ff8a3c', paint: ['#d9541e', '#f4efe4', '#2b5aa8', 25, '4'], tone: .84, h: { mass: 1.3, acc: 1.05, top: .985, soft: 1.15 }, bot: { nerve: .97, wob: .6, slide: .6, elbow: 1 } },
  bucket: { name: 'Bucket', about: 'Gone by high tide.', stamp: 'Add water', col: '#ffd07a', paint: ['#e3bd7e', '#d8352a', '#f6d23c', 26, '1'], tone: .94, h: { mass: 1.1, slide: 1.08, turn: 1.03 }, bot: { nerve: .98, wob: .8, slide: .9, elbow: .5 } },
  ahoy: { name: 'Ahoy', about: 'Turns when it is good and ready.', stamp: 'This side down, please', col: '#9fd8f2', paint: ['#f3f2ec', '#b8231c', '#1c3f7c', 27, '7'], tone: .70, h: { mass: 1.35, top: 1.03, turn: .97, wind: 1.1 }, bot: { nerve: 1.01, wob: .5, slide: .7, elbow: .8 } },
};
export const COLORS7 = {
  c_roof: ['#c9c4b6', .463, 0], c_roof2: ['#8e8a80', .468, 0], c_bell: ['#4a4340', .78, 0], c_curt: ['#a82c34', .86, 0], c_night: ['#141c30', .16, 0], c_wool: ['#e2dccd', .955, 0],
  c_orange: ['#e0641e', .372, 0], c_snow: ['#f5f9fd', .815, 0], c_sandd: ['#6e4f2c', .945, 0], c_stick: ['#dcbf8c', .665, 0], c_shell: ['#f3cdbb', .355, 0], c_shell2: ['#f2ead8', .365, 0], c_star: ['#ea6a3a', .745, 0], c_puff: ['#eceff2', .875, 0],
};
