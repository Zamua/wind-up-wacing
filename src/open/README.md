# The neighborhood: how its places fit together (full of spoilers, never in chat)
The open story is five places and one day. Each place is made by its own thread, in its own files, in its own coordinates, and can be started and tested by itself. This file is the agreement between them. Lead: thread "Build open-world story for Wacing". If something here doesn't work for your place, say so and it is changed here first.

## Places
| id (room) | place | time | who makes it | folder |
|---|---|---|---|---|
| `button` | Lullaby Lane, your street | morning | lead (done, gets a tunnel, a gate, a perch) | `src/open/street/` |
| `park` | park: oak, pond, sandbox | noon | lead | `src/open/park/` |
| `square` | shops, fountain, roofs, Button Street East with its traffic | late afternoon to dusk | "Build Wacing story's shops" | `src/open/square/` |
| `under` | storm drain | dusk, no daylight | "Build Wacing story's storm drain" | `src/open/under/` |
| `site` | building site, Mill Road, last bus | night | "Build Wacing story's way home" | `src/open/site/` |
| `button`, night light | the same street at night, finale | night | "Build Wacing story's way home" | `src/open/night/` |

World coordinates (x east, y north, z up, 1 unit = 1.75 cm) are those of `bake/button.py`: your front door at (0, 398), the crossing at x 680..880. `square` and `site` use them as they are, `park` too; `under` has its own, only its mouths matter. Places may overlap, they never exist in the same physics.

## Doors
Between two places is an opening one sees and drives through, both ways, at any time once it is open. No loading, no dark blink (user: "no loading screens"). Behind it stands the next place, already running. Each side models everything up to the plane of the opening, floor and walls (for the physics) 40 units beyond it, and nothing else behind it. The opening must be closed all round (wall, hedge, tube, kerb), or one looks past it.
| from | to | opening |
|---|---|---|
| `button` | `park` | toad tunnel under Button Street East. Goes in at (950, 214) heading south, floor at z -16, box 18 wide and 14 high, comes out at (950, -214). The plane is in the middle, y 0. Lead makes both halves. |
| `park` | `square` | gate in the park wall: plane y -196, middle x 1150, box 60 wide, 100 high under an arch, floor z 6. Wall 46 high with a hedge on top (z 110) all along. The park models its side, the square its own: the pavement south of Button Street East from y -196 to -112, the road, everything north. |
| `square` | `under` | gully in the north kerb at (930, 108), heading north and down: black mouth 26 wide, 14 high. The square models kerb, grate and mouth, the plane is 3 units behind the kerb, `under` begins there. |
| `under` | `site` | unfinished drain pipe, r 16, that ends in the open trench of the building site, rain water below it (deep enough for a splash, shallow enough to drive). You fly out of it. `site` says where and which way, `under` ends in a straight piece of at least 60. |
| `site` | `button` at night | the bus. No opening: a ride, `S.travel('button', { night: true })`, the ride lasts until the street is ready. |
| `under` | `button` | later: gully on Lullaby Lane at (130, -107). Down with the candle, up on warm air with the umbrella. |
| `park` | `under` | later: the pipe where the pond runs into the creek, r 14, with a grating the padlock key opens. |
Written down in `src/open/doors.js` (lead). An entry: `{ id, a: [place, x, y, z, heading], b: [place, x, y, z, heading], box: [left, right, bottom, top] or r and c, open: S => true }`.

## What a place is in code
A class of its own that extends `Place` (`src/open/place.js`; until it is split off, `Open` in `open.js` is both, take that as the pattern). `Place` extends `Tale`, so driving, scenes, bubbles, honk button, clowns, winding and races are there. It has its own `Session`, physics and actors. `S` in scenes is the place.
```js
// src/open/square/place.js
export class Square extends Place {
  static id = 'square'; static D = { room: 'square', look: 'toyshop', crew: [...], start: S => ..., clown: S => ..., ways, trails, seats, wind, tick };   // like DAY in day.js
  static ACT = {...};                 // scenes, generators; what a scene leaves behind goes into after_<name>(snap), also when it is skipped
  live_() {}                          // everybody takes their place for step this.k. Everything with tick(dt) and dispose() goes into this.extra
  live(dt) {}                         // every picture, also in scenes
  think(dt) {}                        // only while driving about; super.think(dt) does winding, locks, perches, map
  marks() { return [[icon, x, z]]; }  // what is worth finding right now, for the drawn map
  arrive(door) {}                     // came through a door, by pigeon or by bus. Optional
}
```
- Steps `this.k` count from 0 in every place, `this.to(k)` saves. Nobody touches another place's steps.
- Saved in `save.trip = { at, k: { square: 3 }, f: {}, have: [], open: [], birds: [] }`, on this device only. Somebody else's business: `S.flag('duck')` reads, `S.flag('duck', 1)` writes. Whoever you helped is a flag named after them: `squirrel`, `gnomes`, `duck`, `soldiers`, `crow`, `teddy`, `croc`, `dog`. They turn up at the end.
- Start any place at any step in a test: `__sh.app.open('square', 3)`.
- A place never goes on by itself to the next one. It opens its door, the player drives.
- In your files only. If you need something in `place.js`, `map.js`, `things.js`, `locks.js`, `birds.js`, `doors.js`, `tale/`, `session.js`: ask the lead, or commit it yourself if it is small and changes nothing for the others.

## Items
What you carry lies on your roof. Carrying never slows you down (user). What you have you keep, unless it says "used up"; the roof shows the last one, a tap on its badge shows the next. `S.have(k)`, `S.gain(k)`, `S.lose(k)`. Shapes in `things.js`.
| item | where from | first use | opens elsewhere |
|---|---|---|---|
| `acorn` | gnomes in the street, used up. Later any number under the park's oak | the squirrel | a squirrel that sits in the way in `square` or `site`, if you want one |
| `cap`, your friend's hubcap | the squirrel | none. Everybody wants it, everybody gives it back. On your roof when you leave the street, the park, the square and the drain | your friend gets it back at the end |
| `bread`, a crust | picnic in the park, stays | the duck, the pigeons | every pigeon (`birds.js`), a rat in `under` |
| `umbrella`, paper | roofs of the square, stays | gliding down | oak to island in the park, up the warm shaft in `under`, a high ledge in the street |
| `candle`, for a birthday | table outside the pizza place in the square, stays, not burning | the storm drain | a pumpkin in the street, dark corners everywhere |
| `key`, a small padlock key | the lost things in the drain, stays | grating at the pond's pipe | padlocks: a garden gate in the street, a shed in the park, something in the square |
| `ball`, a tennis ball | scaffolding at the building site, used up | the dog | |
The square has a bottle cap of its own for the crow; call it `lid`, it is used up there.

## Locked spots
User: "i like the backtracking stuff, locked up stuff throughout that needs to be opened with items or something from later". Two or three in every place, seen on the way, plainly shut, and plainly showing what they want: a drawn bubble with the item. Plain toy logic: a padlock wants a key, a dark hole a light, a high ledge an umbrella, somebody hungry some bread. No gadgets.
- **Behind each sits one lost toy.** Its LOST poster (a drawing, no words but LOST) hangs in another place. Once you have let it out it goes home, a heart is drawn on the poster, and it is there at the end. So a prize is always somebody, never points.
- Never needed to get on with the story.
- `this.lock({ id, at: {x,y,z}, item, toy, open: S => scene })` in `live_()`; `locks.js` does the bubble, the mark on the map, the saving, the poster. Until it exists: write the call.
- Lost toys: `street`: a wind-up mouse behind the garden gate (key), a paper plane pilot on the porch roof (umbrella), one inside the pumpkin (candle). `under`: the teddy belongs to the story, its poster hangs in the street from day one. Everybody else names their own here, with the place where the poster hangs:
  - (add yours)

## Pigeons, the fast travel
User: "for fast travel, we should befriend or discover pigeons". One perch in every place except `under`, two at most, somewhere one passes. The pigeon there wants bread. From then on it carries you to any other perch you know: honk, the big map unfolds, tap a perch. Lead makes the bird, the flight and the map (`birds.js`). A place only says where: `this.perch({ id, at: {x,y,z}, yaw })`, with 14 units of free ground beside it and open sky above.

## The drawn map
Every place draws its own sheet: `bake/draw_<id>.py` with `AREA = (x0, x1, y0, y1)` in world coordinates and a function `draw()` that uses the pencils of `bake/hoodmap.py`; `python3 bake/hoodmap.py <id>` makes pencil and crayon, small and large. A sheet may have its own paper (the drain: chalk on black). Lead lays them side by side.

## The spring
Runs down while you drive with an empty roof, never while you carry something, and nowhere in `under`. A clown in every place winds you: the corner in the street, the sandbox in the park, the toy store window in the square. Three races, one in each of those, and no more. Never stuck: run down you are slow, not stopped.

## The trail (what the witnesses may show)
One witness per place acts out what your friend did there. It shows where the friend went and one small thing, and the small things only add up at the end. Don't point at them, no bubble with the answer.
1. street: the squirrel. Friend came by in a hurry, roof empty.
2. park: the duck. Friend asked everybody something and looked under everything.
3. square: tracks go to the clock mender's door and come out again deeper than they went in. The crow saw it from above.
4. drain: friend came through with something small wrapped up on its roof, and rolled more slowly than before.
5. site: tracks in the fresh concrete that get shorter and stop to rest.
The reason stays that of the old story, see "Story" in DESIGN.md. The finale belongs to the way home.

## Cost
- On the graphics card at most 160 MB for a place without cars (`dev/s/weigh.mjs`), because two are there near a door. Lightmaps: floor 2048, near 4096, far 2048 to 4096. Materials of the other places are shared, use those first.
- Files: shapes at most 14 MB, all of it at most 18 MB. At most 9 ms for a picture on a slow phone means here: not more triangles in sight than in `button` (`weigh`), actors nobody looks at do nothing (`far`).
- No canvas texture that changes while driving, nothing compiled in the middle of a drive (`outside` checks it).
- Bake rough first and look for black things (faces the wrong way round), the final light takes 45 minutes.

## Commits and releases
Straight to main, small, `git pull --rebase` first, only your own files, built with `node build.mjs`. A place that isn't ready is not reachable by a player: its door stays shut (`open: S => false`). Lead sends releases, everybody else says when a place is ready.
