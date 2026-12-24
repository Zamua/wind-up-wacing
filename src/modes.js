// Ways to play besides a race. One line per mode: the title menu, the page Play with friends and the lobby read this list, so a mode needs no button of its own.
//   id      goes to everybody in the lobby as set.mode (a race has none)
//   name    on the button, short
//   say     one plain sentence, shown in the lobby once it is chosen
//   card    the same in a few words, on its card on the page Play with friends
//   pic     the picture on that card, 1.6 to 1 (public/img/<pic>.webp)
//   pics    (optional) () => up to four pictures for the lobby, instead of pic
//   solo    (app) => start it alone
//   online  true if the host may choose it in the lobby; it then has a card on the page Play with friends, which starts it with friends or alone
//   tip     (optional) shown while the room loads
//   cars    (optional) so many cars drive at least; then the host is not asked how many toys come along
//   place   true if it is played on a map that the host chooses; false if it brings its own place
//   first   true for the one that has the red button at the top of the title menu
import { menu, pics } from './versusui.js';
export const MODES = [
  { id: 'story', name: 'Story', first: true, say: '', solo: app => app.story() },
  { id: 'party', name: 'Party games', say: 'Three short games against each other, no laps. Win a round and a candle is lit; three candles win.', card: 'Three short games against each other, no laps.', pic: 'room_ptable', pics, solo: app => menu(app), online: true, place: false },
  { id: 'surprise', name: 'Surprise party', say: 'All of you together: fetch what the birthday party needs before the sun comes up.', card: 'All of you together: get a party ready before sunrise.', pic: 'pick_surprise', pics: () => ['room_kitchen', 'pick_surprise'], tip: 'Drive through what a clown holds out, and bring it to the tray on the table.', solo: app => app.surprise(), online: true, place: false, cars: 3 },
];
export const modeOf = set => set && set.mode && MODES.find(m => m.id === set.mode) || null;
