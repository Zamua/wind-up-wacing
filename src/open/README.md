# The neighborhood: how its places fit together (full of spoilers, never in chat)
The open story is five places and one day. Each place is made by its own thread, in its own files, in its own coordinates, and can be started and tested by itself. This file is the agreement between them. Lead: thread "Build open-world story for Wacing". If something here doesn't work for your place, say so and it is changed here first.

## Places
| id (room) | place | time | who makes it | folder |
|---|---|---|---|---|
| `button` | Lullaby Lane, your street | morning | lead (done) | `src/open/street/` |
| `park` | park: oak, pond, sandbox | noon | lead | `src/open/park/` |
| `square` | shops, fountain, roofs, Button Street East with its traffic | late afternoon to dusk | "Build Wacing story's shops" | `src/open/square/` |
| `under` | storm drain | dusk, no daylight | "Build Wacing story's storm drain" | `src/open/under/` |
| `site` | building site, Mill Road, last bus | night | "Build Wacing story's way home" | `src/open/site/` |
| `button`, night light | the same street at night, finale | night | "Build Wacing story's way home" | `src/open/night/` |
| `farm` | the fields south of the park: wheat, meadow, farmyard, the big railway | golden afternoon | lead | `src/open/farm/` |
| `town` | the town the lost toys built in the old goods shed | blue hour, lamps lit | "Build Wacing's town of lost toys" | `src/open/town/` |

World coordinates (x east, y north, z up, 1 unit = 1.75 cm) are those of `bake/button.py`: your front door at (0, 398), the crossing at x 680..880. `square` and `park` use them as they are; `under` has its own, only its mouths matter; `site` has its own with its middle at (-1000, 475) of the world. Places may overlap, each has a physics and a scene of its own.

## Doors
Between two places is an opening one sees and drives through, both ways, at any time once it is open. No loading, no dark blink (user: "no loading screens"). Behind it stands the next place, already running: `trip.js` fetches its files a few seconds after you came in, builds it bit by bit once you are 620 units from its opening, and shows it through the opening from 900 units on. You go over when the camera passes the plane, the car is ahead of it by then. Each side models everything up to the plane of the opening, floor and walls (for the physics) 40 units beyond it, and nothing else behind it. The opening must be closed all round (wall, hedge, tube, kerb), or one looks past it.
| from | to | opening |
|---|---|---|
| `button` | `park` | toad tunnel under Button Street East. Goes in at (950, 214) heading south, floor at z -16, box 18 wide and 14 high, comes out at (950, -214). The plane is in the middle, y 0. Lead makes both halves. |
| `park` | `square` | gate in the park wall: plane y -196, middle x 1150, box 60 wide, 100 high under an arch, floor z 6. Wall 46 high with a hedge on top (z 110) all along. The park models its side, the square its own: the pavement south of Button Street East from y -196 to -112, the road, everything north. |
| `square` | `park` | the same tunnel. The square has the whole of it, in its evening light. Only from here: whoever comes from the park gets out in the street (`once`). |
| `square` | `under` | gully in the north kerb at (910, 108), heading north and down: black mouth 26 wide, 14 high. The square models kerb, grate and mouth, the plane is 3 units behind the kerb, `under` begins there. |
| `under` | `site` | round pipe, r 16, in the creek's east bank at (-950, 275) of the world, which is (50, -200) for `site`, middle at z -24, looking west, 12 above shallow water. You fly out of it, and drive up a gravel bank into the building site. `under` ends in a straight piece of at least 60. |
| `site` | `button` at night | the bus. No opening: a ride. `const ready = S.trip.travel('night')` starts to get it ready, the ride goes on until `ready()` says true, then black, `S.trip.land('bus', { x, y, z, yaw })`. The street at night is a place of its own, id `night`, room `night` with `base: 'button'`. |
| `site` | `button` | after the end, whenever you like: the 42 at its stop takes you home from its back step (`home` in `site/acts.js`). |
| `under` | `button` | later: gully on Lullaby Lane at (130, -107). Down with the candle, up on warm air with the umbrella. |
| `park` | `under` | later: the pipe where the pond runs into the creek, r 14, with a grating the padlock key opens. |
| `park` | `farm` | gap in the park's south hedge under a field gate. Open for whoever has got over the pond. Lead makes both halves. |
| `farm` | `town` | brick arch under the railway embankment where the old siding goes in: `farm` (1180, -2480), heading south, is `town` (0, 0), heading south. Floor z 4 in `farm`, 0 in `town`; box 44 wide, 40 high, round at the top or not as you like behind the plane. Rails of the toy railway (6 wide, flush with the floor, nothing to get caught on) run through its middle. Open from `farm` step 5. |
Written down in `src/open/doors.js`, add yours as soon as both sides stand: `{ id, a: [place, x, y, z, heading], b: [place, x, y, z, heading], box: [left, right, bottom, top] or r and c, open: L => true }`. In bake coordinates; a heading is a quarter turn, 0 east, 1 north, 2 west, 3 south. An opening in the middle of a tunnel also says how far it is from the mouth to there, `len: 309`: only who is in the tunnel gets it to see, and it comes before all others then. `a` is where one leaves the first place and which way, `b` the same spot in the next one. `L` is what is remembered (`log.js`), so `open: L => !!L.f.duck`. A shut opening needs something in the way that one sees. `dev/s/portal.mjs` drives through a made-up one. `dev/s/doors.mjs` drives through those on the list, there and back (`ONLY=gully LOOK=1`).

Another way than an opening: name the place in `next()`, so that its files are fetched early. If it takes longer than the black, a wind-up key turns in the middle of the picture (`winds` in `trip.js`).

## What a place is in code
A class that extends `Place` (`src/open/place.js`), in a folder of its own, with one line in `src/open/places.js`. Your street, `src/open/street/`, is the example. `Place` extends `Tale` (`src/tale/`), so driving, scenes, bubbles, the horn, clowns, winding and races are there. It has its own `Session`, physics, scene and actors. `S` in scenes is the place.
```js
// src/open/square/place.js
export class Square extends Place {
  static id = 'square'; static D = DAY; static ACT = ACT;   // DAY: { room: 'square', look, look_, crew: [...], start: S => ..., clown: S => ..., ways, trails, seats, wind }, see street/day.js. ACT: scenes, see street/acts.js
  static bodies = ['square_crow'];    // soft bodies with bones (beast.js): data/square_crow.json and .bin, then this.shapes.crow. Begin a file with the id of the place it is for: whatever begins with a room's name is loaded with that room
  static again = { 4: 3 };            // steps nobody can start at (in the middle of a chase)
  *live_() {}                         // everybody takes their place for step this.k. Whatever has tick(dt) and dispose() goes into this.extra. `yield` after everything that takes longer than 5 ms: this also runs while somebody drives about next door
  spawn() {}                          // where you stand when you start here at step this.k (default D.start)
  start(on) {}                        // true: it begins in its own way, with a scene. on: somebody goes on where they were
  arrive(by) {}                       // you came in. by: the id of the opening, 'bird' or 'bus'
  live(dt) {}                         // every picture, also in scenes, also when this.mode is 'away' and one only looks in from next door. What needs you must ask for this.mode === 'roam'
  think(dt, can = []) { can.push(['duck', 'bread', () => above(), 6, () => this.scene(ACT.feed(this), 'feed')]); super.think(dt, can); }   // only while driving about. What the horn does here: [what, picture, over whom, how urgent (less is more), who or what it does]
  after_feed(snap) {}                 // what the scene 'feed' leaves behind, also when it is skipped
  marks() { return [[icon, x, z]]; }  // what is worth finding right now, for the drawn map
  winders() {}                        // who winds you: things with .at and .head
  outside(p) {}                       // whether leaves fall there
}
```
- In a scene, a place or a constructor never touch `core.scene` yourself after `live_()`: things made later (in `live`, in scenes) go into the right scene because it is the one in front while you are there. From a promise or a timer: `this.in_(() => ...)`.
- Whatever is made in a constructor and lies on the graphics card must go in `dispose()`. `dev/s/keep.mjs` counts.
- `D.dark: true` for a place where one needs lamps, `look_: { ex }` for how bright the picture is; between two places it is matched at the opening.
- Steps `this.k` count from 0 in every place, `this.to(k)` saves. Nobody touches another place's steps.
- Saved in `save.trip` (`log.js`), and `carry.js` takes it to your other devices: plain JSON only, new fields come along by themselves, the trip that is further along wins (`dev/saves.mjs`, `dev/s/carry.mjs`). Somebody else's business: `S.flag('duck')` reads, `S.flag('duck', 1)` writes. Whoever you helped is a flag named after them: `squirrel`, `gnomes`, `duck`, `soldiers`, `crow`, `teddy`, `croc`, `dog`. They turn up at the end.
- Start any place at any step in a test: `__sh.app.open('square', 3)`. A bare number is the street.
- A place never goes on by itself to the next one. It opens its door, the player drives.
- In your files only. If you need something in `place.js`, `map.js`, `things.js`, `locks.js`, `birds.js`, `doors.js`, `tale/`, `session.js`: ask the lead, or commit it yourself if it is small and changes nothing for the others.

## Items
What you carry lies on your roof. Carrying never slows you down (user). What you have you keep, unless it says "used up"; nothing is counted and nothing runs out (user). The roof shows one thing, all of them are in the pockets beside the pause button (`pockets.js`): one pocket while driving, a tap, I or a number opens the row, a tap on a thing puts it on the roof. The row opens by itself for `gain` and `lose`; in a scene where somebody has a bite of something you keep, say `S.map.pock.nib('bread')`. Whoever wants something says `S.wants('bread')` in `think()` while you are near (locks and pigeons do): then it hops onto the roof by itself. `S.have(k)`, `S.gain(k)`, `S.lose(k)`. Shapes in `things.js`.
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

## Cogs and what they buy
User, 2026-12-25: "the openworld should have some kind of progression system to increase speed and stuff of the car". Loose brass cogs lie in every place but `night` (`cogs.js`, `WHERE`), a race won is worth 5, a lost toy that is home again 4. They buy speed, pickup, tires and boost, five steps each (`tune.js`), on a page behind one more pocket (tap, or U). Only in the open world, every other race is as it was.
- Saved are only the loose ones and the steps (`cogs`, `up`), the rest is counted from `found` and the `won_` flags. A new place with a race: add it to `WON`. A new place: ten or twelve cogs in `WHERE`, only ever added at the end.
- `dev/s/reach.mjs` says where a car gets to, for a map of dead ends and high spots. Put them there, a few on the way, none where something stands or drives. `PART=take ID=park node dev/play.mjs dev/s/cogs.mjs ...` picks up every one.
- **A car may be 27% faster than 44** and out of a drift faster still. `UP=5` before any page test drives with every upgrade: use it for chases, jumps and doors.
- Tires win back what wet, smooth and soft ground takes away. More grip than on a dry road makes the car roll over at these speeds. After any change to what a step gives: `node dev/tune.mjs` (a wide floor, thumb to one side and the other, 1 s).

## Locked spots
User: "i like the backtracking stuff, locked up stuff throughout that needs to be opened with items or something from later". Two or three in every place, seen on the way, plainly shut, and plainly showing what they want: a drawn bubble with the item. Plain toy logic: a padlock wants a key, a dark hole a light, a high ledge an umbrella, somebody hungry some bread. No gadgets.
- **Behind each sits one lost toy.** Its LOST poster (a drawing, no words but LOST) hangs in another place. Once you have let it out it goes home, a heart is drawn on the poster, and it is there at the end. So a prize is always somebody, never points.
- Never needed to get on with the story.
- `this.lock({ id, at: {x,y,z}, item, toy })` in `live_()` is all it takes (`locks.js`): the bubble with what it wants, its mark on the small map once you have come by, the scene in which the toy comes out, a heart on its poster, the saving. `at` is on the ground in front of what is locked, the car stands before it and the toy hops out towards you. More if you need it: `near` how close for the horn (15), `tall` how far above or below you it may be and still be seen (26), `up` how high the bubble (5), `see` from how far (46), `seen_()` false: can't be seen now, `from` where the toy comes out if not at `at`, `home: [[x, z], ...]` the way it hops off (or a function that gives it), `*open(S, L)` what happens before it comes out (the lid goes up), `was(S, L)` called at the start, or after a skip, when it is open already.
- `this.poster(toy, at, yaw, width)` hangs a poster. `yaw`: the way it looks, `at` its middle.
- The umbrella works in every place: `this.glide = new Glide(this)` in `live_()`, `this.glide.tick(dt)` in `live()` (`glide.js`). In the day data `flues` are the spots with warm air that lifts it and `trees` the crowns that rustle, both lists of `P(x, y)`. A toy that doesn't hop out but leaves in another way: `last(S, L, t)` in `this.lock({...})`, a generator like a scene.
- The toys are in `toys.js`: `mouse owl frog hen robot beetle plane kite penguin octopus ape dachs`, each with a drawing of the same name in `tale/hud.js` for the poster. Yours is missing: add a line to both.
- Lost toys: `street` (`street/shut.js`): `mouse` behind the garden gate at (582, 403) (key), `plane` in the lying flower pot at (480, -235) behind a hose that somebody left running (umbrella), `penguin` in the pumpkin on your porch (candle). `park`: `owl` in the hollow of the oak (candle), `hen` in the shed (key), `frog` on the island (umbrella, from the high branch of the oak). `under`: the teddy belongs to the story, its poster hangs in the street from day one. Everybody else names their own here, with the place where the poster hangs:
  - `site`: a tin robot asleep in the tool chest by the gate (key, x -786, y 378), its poster hangs in the park, on the wall beside the gate to the square. A ladybird on wheels at the end of the lone concrete pipe (candle, mouth at x -754, y -53, stopped up at the far end), its poster hangs in the square, on the lamp post at the fountain. A kite with a face in the tree house across the creek (umbrella, off the plank at the east end of the uppermost boards, x -214, y 62, z 215, down to x 72, y -50, z 84), its poster hangs in the street, on the fence of the house with the gnomes. Room for posters of other places: inside of the site's fence left of the gate (x -600, y 402, z 40, looks south) and the back wall of the bus shelter (x -455, y 402, z 58).
  - `square`: a wind-up octopus (`octopus`) behind the laundromat's cellar window (candle, x 1028, y 672), its poster still wants a place in the street. An ape with popcorn (`ape`) on the roof over the cinema's doors (umbrella, x 1950, y 380, z 187; glide there from the roofs, the letter that fell off the sign is the way out over the edge, and the ape comes down with you), its poster still wants a place in the park. A dachshund on wheels (`dachs`) in the cinema's cage for lost things (key, x 1952, y 274), its poster: back wall of the bus shelter in `site`. Hanging here: `beetle` on a lamp post by the fountain, `plane` on the fence beside the laundromat, `penguin` on the park wall beside the gate, `frog` on the boards between toy store and cinema.
  - `under`: a tin goldfish on wheels (`fish`) behind the rat in the pipe in the south wall (bread, x -40, y -170), its poster wants a place in the park, by the pond. A soldier with a parachute (`chute`) on the ledge in the warm shaft (umbrella, x 120, y 223, z 66), its poster hangs in `site`, inside of the fence left of the gate.
  - Where their posters hang: street: `owl`, `hen`, `octopus` on the lamps of the south side at x -300, 110, 540, `kite` on the gnomes' fence. Park: `robot` and `ape` left and right of the gate, `mouse` on the notice board, `fish` on the board at the landing. The rest in the square and at the building site.
- A door with a padlock is `padlock.js`: `new Door(...)`, and `open: padlock(door)` in `this.lock({...})`. What a scene makes and has to take away again goes into `S.junk`, a function; it is called at the end and also after a skip.

Who stands still for seven seconds is looked at from in front (`admire` in `place.js`), from beside when a wall or a car is in the way, or not at all. A place with somebody else to show gives its own `shots`, as `night` does.

## Pigeons, the fast travel
User: "for fast travel, we should befriend or discover pigeons". One perch in every place except `under`, two at most, somewhere one passes. The pigeon there wants bread. From then on it carries you to any other perch you know: honk, the big map unfolds, tap a perch. **Made** (`birds.js`): the bird, the bread, getting on and off, the first flight round the place, the page with all sheets, the flight to another place without a loading picture. A place only does this:
- `'bird_pigeon'` among its `static bodies`.
- in `live_()`: `yield; this.perch({ id: 'square', at: { x, y, z }, yaw, loop });` y is the ground there (`this.ground(x, z)`). The id is what the save remembers, the first one of a place is called like the place.
- `loop`: the first flight, `[[x, y, up], ...]`, nine to twelve points written as in the bake, 40 to 200 above the ground, clear of roofs and trees, starting ahead of the pigeon and coming home from behind it. Without one it flies a plain circle of 210 around the perch, 130 up.
- where: `AT=square BOX=x0,x1,y0,y1 STEP=20 node dev/play.mjs dev/s/perches.mjs 951x585t /tmp/x_` lists spots where the car, the cameras and the bird have room (solid things only: look at the pictures for leaves). The cameras stand ahead of it and to its left, so what is on its right is the background. `SPOT=x,y,yaw` tests one.
- a place whose coordinates do not start at the corner of Lullaby Lane needs its middle in `MID` (`map.js`), or its sheet lies on top of another one when all are shown side by side.
- look at it: `FROM=square TO=park node dev/play.mjs dev/s/birdfly.mjs 951x585t /tmp/x_` flies there, the other way round shows the arrival. Perches so far: `button` (340, 220), `park` (1266, -596), `square` (1840, 420).
- nothing walks through the spot, and it is not where a scene of yours plays.

## The drawn map
Every place draws its own sheet: `bake/draw_<id>.py` with `AREA = (x0, x1, y0, y1)` in world coordinates and a function `draw()` that uses the pencils of `bake/hoodmap.py`; `python3 bake/hoodmap.py <id>` makes pencil and crayon, small and large. A sheet may have its own paper (the drain: chalk on black). Its place in the world goes into `AREA` in `map.js` (west, north, how wide, how high). A place without an entry there shows no map. Lead lays them side by side.

## Dust, water, earth
`S.sess.dust.add(x, y, z, vx, vy, vz, size, life, colour, alpha, kind, grow)`: kind 0 soft puffs, 1 bright streaks that fall (sparks, water), 2 paper and leaves, 3 clods of earth. Give the particle that comes back `floor` and `f` for something to bounce off. Kind 1 was never to be seen before 7e812ba, in the races neither: its squares showed us their backs.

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

## Second chapter: where lost things go (`farm`, `town`)
A side road out of the park, for anybody who has crossed the pond, before the end of the first story or after it. It never says a word about the main story's reason and needs nothing from it; whoever has the flag `home` may find the friend among the onlookers. What it adds up to: LOST posters hang all over the neighborhood, and here is where the lost ones went. They built a town.
- `farm`: a small tin railway engine hides in the wheat. The big trains frighten it, and the wind of one has blown its three wagons away. You find the wagons, in any order, clear the line of sheep, beat the farm's clowns, and lead it over the level crossing between two real trains and into the arch. Flags: `engine` (it trusts you), `wagons` (bits 1 2 4).
- `town`: that engine was the town's only line to the outside, and since it stayed away the lamps are out and everybody is waiting. You come in ahead of it (`arrive('arch')` at step 0). From there the town's thread decides: a city at the car's own size, streets, traffic, side doors, roofs, made of tins, boxes and crates, with a problem of its own and a race through it with things happening on the course. How it ends: the line runs again, and who wants to go home can. The wall with old posters nobody came for is in the town. Posters of the farm's lost toys hang there, those of the town's in the farm (gate post 1, barn 2).
- Learned from the user on 2026-12-25: races need events on the course (things that cross, fall, roll, open), every way in and out must be open and visible from afar, models are judged from the game's own camera, nothing to get caught on (`dev/s/edges.mjs`, `steps.mjs`), no text.
- Files: at most 18 MB for each of the two.

## Cost
- On the graphics card at most 160 MB for a place without cars (`dev/s/weigh.mjs`), because two are there near a door. Lightmaps: floor 2048, near 4096, far 2048 to 4096. Materials of the other places are shared, use those first.
- Files: shapes at most 14 MB, all of it at most 18 MB. At most 9 ms for a picture on a slow phone means here: not more triangles in sight than in `button` (`weigh`), actors nobody looks at do nothing (`far`).
- No canvas texture that changes while driving, nothing compiled in the middle of a drive (`outside` checks it).
- Bake rough first and look for black things (faces the wrong way round), the final light takes 45 minutes.

## Water
`gfx/water.js`: `new Water(core, J, land, tex, { flow })`, one sheet over whatever lies below `land.wl`, clear where it is shallow. `land` is anything with a table of heights (`land.js`, `meta.land` as in `bake/park.py`); the turf stands on the same table. `ring(x, z, strength)`, `boat(p, dir, v)` for the wake.

## Commits and releases
Straight to main, small, `git pull --rebase` first, only your own files, built with `node build.mjs`. A place that isn't ready is not reachable by a player: its door stays shut (`open: S => false`). Lead sends releases, everybody else says when a place is ready.

## Life (`life/`)
What lives and stirs in a place besides those who have a part in the story. A place gets some with an entry in `life/where.js`: `farm: { bodies: [...Flock.bodies], has: [S => new Flock(S, { at: [x, y, z], n: 5, r: 15, perch: [[x, y, z], ...] }), ...] }`, places as in bake/. `place.js` makes it after `live_()`, ticks it, and tells it when you honk; nothing else is needed.
- `Flock` sparrows: `at` where they feed, `perch` places above (a fence, the back of a bench) they flee to. z may be null for what has a collider. One sits down on whoever stands still among them.
- `Cat` one for a place: `beds` where it sleeps, `run` the way across the road.
- `Parked` big cars that answer the horn in its rhythm: `[[kind, x, y, yaw, height], ...]`, exactly where bake/ has parked them.
- `Wet` puddles `[[x, y, half length, half width, height], ...]`: splash and wet tracks. With a pot: paint, whose tracks stay (flag `paint`, one pot in all the places).
- `Flits` butterflies over `beds`; `{ moth: true, n }` moths that come to your lamps (dark places); with `posts: true, on: S => ...` they keep to the lamps in `beds`. `Flock` with `houses: true` where there are houses close by, `Bats` with `awake: true, high: true` under a roof. `deaf: S => ...` in the entry: nobody hears the horn yet. `Fires` fireflies. `Ants` along a `path`. `Frogs` where there is `water`. `Whirl` a whirl of leaves along `path` (needs turf).
- `Spots` sounds that belong to a place, `Piano` somebody practising behind a window, `Echo` for a tunnel.
- `Bats` with `roost` places and `bays` they fly through, or `awake: true` round lamps. `Fish` schools in shallow water. `Bubbles` out of a pot. `Hoppers` in any turf. `Geese` over a place by day. `Hedgehog` on a `way` by night.
- `Swarm` (swarm.js) draws many of one thing in one call. `Loose` (loose.js): something that stands about must give way, or a car drives through it.
Rules: nothing in here is solid, holds a car or needs light of its own; no sound goes on by itself (one-shots asked for by `tick`), so all is silent and still with dt 0. A new piece has `tick(dt)`, `dispose()` and, if it hears you, `honk(p)`. Test: `dev/s/life.mjs`, PART= the place.
