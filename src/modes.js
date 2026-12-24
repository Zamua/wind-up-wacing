// Ways to play besides a race. One line per mode: the title menu and the lobby read this list, so a mode needs no button of its own.
//   id      goes to everybody in the lobby as set.mode (a race has none)
//   name    on the button, short
//   say     one plain sentence, shown in the lobby once it is chosen
//   solo    (app) => start it alone from the title menu; leave it out if it needs friends
//   online  true if the host may choose it in the lobby
//   tip     (optional) shown while the room loads
//   cars    (optional) so many cars drive at least; then the host is not asked how many toys come along
//   place   true if it is played on a map that the host chooses; false if it brings its own place
//   first   true if it belongs next to the tours, at the front of the title menu
import { menu } from './versusui.js';
export const MODES = [
  { id: 'story', name: 'Story', first: true, say: '', solo: app => app.story() },
  { id: 'surprise', name: 'Surprise party', say: 'All of you together: fetch what the birthday party needs before the sun comes up. Up to eight, and toys help out if you are few.', tip: 'Drive through what a clown holds out, and bring it to the tray on the table.', solo: app => app.surprise(), online: true, place: false, cars: 3 },
  { id: 'party', name: 'Party games', say: 'Three short games against each other, no laps. Win a round and a candle is lit; three candles win.', solo: app => menu(app), online: true, place: false },
];
export const modeOf = set => set && set.mode && MODES.find(m => m.id === set.mode) || null;
