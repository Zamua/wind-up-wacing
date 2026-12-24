// What keeps the three who got lost here where they are (they themselves are in ../toys.js): it is too dark behind the laundromat's cellar window, too high on the roof over the cinema's doors, and the cinema's cage for lost things is locked.
import * as T from 'three';
const PI = Math.PI, H = PI / 2, Bx = (w, h, d, x, y, z) => new T.BoxGeometry(w, h, d).translate(x, y, z), Cy = (r, q, h, n = 20) => new T.CylinderGeometry(r, q, h, n), both = f => [f(1), f(-1)].flat(1);
// all one sees of the octopus down there
export const eyes = () => both(s => [[Cy(.52, .52, .1, 20).rotateZ(H).translate(0, 0, s * .8), '#ffe2a0', .3], [Cy(.2, .2, .1, 14).rotateZ(H).translate(.04, 0, s * .8), '#241a10', .3]]);
// the front of the cage in the cinema's wall, hung on its left side; and the lock that keeps it shut
export const door = () => [...Array.from({ length: 11 }, (_, i) => [Cy(.45, .45, 28, 8).translate(0, 14, -i * 3.4), '#aab0b6', .3, .9]), ...[1.2, 26.8].map(y => [Bx(.7, .8, 34.6, 0, y, -17), '#8d9399', .3, .9])];
export const padlock = () => [[Bx(1.9, 4.6, 4.2, 0, -2.3, 0), '#d2a53a', .28, .9], [new T.TorusGeometry(1.35, .42, 8, 20, PI).rotateY(H).translate(0, .1, 0), '#b9bfc5', .25, 1], [Cy(.42, .42, .2, 14).rotateZ(H).translate(-1, -2.1, 0), '#241c10', .6], [Bx(.2, 1.3, .36, -1, -2.9, 0), '#241c10', .6]];
// the letter that fell off the sign over the cinema's doors; it leans on the edge up there, x runs down from there
export const letter = () => [[Bx(24, .7, 15, 0, 0, 0), '#f6efdc', .55], ...[7.7, -7.7].map(z => [Bx(24, .9, .5, 0, 0, z), '#c23a2e', .5]), [new T.TorusGeometry(4.6, 1.5, 10, 40).scale(1.3, 1, .1).rotateX(H).translate(0, .32, 0), '#c8342a', .45]];
