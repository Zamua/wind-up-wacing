// Ways to play besides a race. One line per mode: the title menu and the lobby read this list, so a mode needs no button of its own.
//   id      goes to everybody in the lobby as set.mode (a race has none)
//   name    on the button, short
//   say     one plain sentence, shown in the lobby once it is chosen
//   solo    (app) => start it alone from the title menu; leave it out if it needs friends
//   online  true if the host may choose it in the lobby
//   place   true if it is played on a map that the host chooses; false if it brings its own place
//   first   true if it belongs next to the tours, at the front of the title menu
export const MODES = [];
export const modeOf = set => set && set.mode && MODES.find(m => m.id === set.mode) || null;
