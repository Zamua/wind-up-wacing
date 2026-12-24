# The park at noon (spoilers, never in chat)
Place id and room `park`, world coordinates of the neighborhood (x east, y north, z up, 1 unit = 1.75 cm). Read `../README.md` first. Lead: "Build open-world story for Wacing". The cast below: whoever has the thread for it.

## Ground plan (bake/park.py)
From x 905 (hedge along Chestnut Road) to 2105, from y -196 (wall towards the shops) down to -1290. Ground z 6 with gentle hills, 0 is the road.
- North west: the toad tunnel comes up at (950, -214) and climbs to the lawn by (950, -300). A bench at (1010, -420) with crumbs around it: the pigeon perch.
- Gate to the shops in the wall at (1150, -196), 60 wide under an arch. A gravel path goes from there to the south.
- The old oak at (1310, -420). Big roots, a dark hollow at its foot, one fallen limb that leans on it: a way up to the lowest branch, and the view over everything.
- The picnic: a blanket at (1500, -400), a basket, plates, a loaf of bread, a flask that lies on its side and is a jump. Nobody sits there, somebody small is somewhere about.
- The pond around (1760, -690), about 520 by 360, an island with a willow, reeds, a landing in the north west (1530, -600) and one in the south (1560, -860).
- The creek runs out of the pond at (1500, -720) and west to a pipe with a grating at (915, -640). Too wide and too deep for a car. Stepping stones where the path crosses it (1150, -650), made for longer legs. Next to them a plank stands upright on the south bank: the soldiers let it down when they are your friends, from then on it is a bridge.
- South: the playground around (1190, -960): the sandbox with the castle, a slide, swings, a seesaw, a round about. The race goes round all of it.
- South east: the gardener's shed (1950, -1130) with a padlock, a wheelbarrow, leaf heaps one drives through, molehills.
Water: whoever falls in is lifted back to the last dry place. Once the duck is a friend, she does it, by the bumper.

## What happens
Steps: 0 you come up out of the tunnel, tracks lead over the lawn to the landing and end in the water. 1 the duck wants bread before she does anything. 2 you know where bread is. 3 you have a crust. 4 the duck has eaten, acts out what your friend did here, and carries you: you steer her with your own wheel and pedals. 5 on the south bank: the soldiers have you, and their clown in the castle winds nobody who hasn't beaten his three. 6 won: salute, the plank comes down, the guard at the gate lets you through.
- The gate is held by two soldiers and a red and white pole from the start, one sees at once where it goes on and why not yet.
- The child in the yellow boots plays between blanket, path and puddles. Toys lie still while people look: sit still when it looks at you, or it picks you up, drives you through the air, and puts you down in the sandbox. Never a loss, always a laugh.
- Locked spots: the hollow of the oak (candle), the island (umbrella from the high branch), the shed (key).

## Cast
All of them soft bodies with bones like the squirrel and the one with the letters: shape in Blender-free Python (`bake/beasts.py` has everything for it: `Beast`, `grow`, `hair`, `ball`, `write`), moved in the page by a class that extends `Body` (`../beast.js`), with springs from `../../tale/act.js`. Patterns: `../street/squirrel.js`, `../street/postie.js`. A shape file is named after the place that loads it (`park_duck`), the pigeon is everybody's: `bird_pigeon`. Every class has `p` (a T.Vector3), `dir` (yaw), `act(dt)` for one picture of life, `set({...})` and `hit({...})` for the springs, `look(point)`, `dispose()`, and does no driving about by itself unless told to. At most 14,000 triangles each, at most .6 MB. No rapier bodies: whoever uses them adds those.
Your car, for the size of it: 3.9 long, 1.8 wide and 1.35 high.

### Duck, `park/duck.js`, `data/park_duck`
A white park duck with an orange beak, about 34 long, round, soft, a little vain. Looks at you sideways, with one eye. On the board: `/mnt/project-files/racing-game/open/pictures/pond.jpg`.
- `swim(v)`: v is how fast, feet paddle below, body bobs, the wake is somebody else's job. Its own height 0 is the water line. `walk(v)`: a proper waddle, height 0 is the ground.
- springs or numbers for: beak open (quack), neck up / stretched ahead / tucked back, head turned either way and tilted, wings lifted from 0 (folded) to 1 (spread) and beating, tail wag, `dab` (head under water, tail up, 0 to 1), body low (she sits down).
- `ramp` 0..1: she sits, stretches one wing to the ground on her left, and it is a ramp to her back.
- `seat()`: [place, turn] in the world of a car on her back. The back is broad and nearly flat between the folded wings, a car stands there without sinking in.
- `bill`: where something lies that she holds in her beak.
- **Made.** `new Duck(core, rv, shapes.duck, { x, y, z, yaw })`. Wings: `wing` both, `wr`, `wl` one, `beat` 0..1. Also `lid` (half shut suits her), `preen` 0..1, and by themselves `quack()`, `flap(seconds)`, `shake()`. `look(p, k, front)`: `front` 1 is beak first. `S.held = () => S.duck.seat()` carries a car. `plank()`: `{ a, b, w }`, from where to where the wing is a way up and how broad, for the physics; she comes up it from her left. `billq`: how something in her beak is turned. The water stands 7.1 above her soles. Test: `dev/s/duck.mjs`.
### Pigeon, `../pigeon.js`, `data/bird_pigeon`
A town pigeon, about 20 long, 16 high to the top of its head, grey with green and purple on the neck (vertex colours), dark bars on the wing, pink feet, round orange eyes that never quite agree with each other.
- `walk(v)`: struts, and the head goes with it the way pigeons do: thrown ahead, then it stays where it is while the body catches up. `peck`, `coo` (neck blown up, a bow, a turn), startled.
- `fly` 0..1 from folded to flying, wing beat with a clap at the start, gliding, landing with feet ahead and wings braking. `low`: it sits flat so that a car can get on. `seat()` as with the duck.
### The child in the yellow boots, `park/kid.js`, `data/park_kid`
About three years old: 55 high, a yellow raincoat with a pointed hood, yellow rubber boots much too big (`pictures/freeze.jpg`), a red bucket in one hand. A friendly round face with red cheeks, seen from far below. Bones named as in `beasts.py` `postie()`.
- `walk(v)` stamping, a little off balance, arms out; `run(v)`; `stand`; `crouch` 0..1; `point(p)`; `reach(p)`: its free hand goes to that place in the world; `hand`: where something lies that it holds, and how it is turned; `wave`; `hop` (both feet, for puddles); `laugh`. It can hold your car up and drive it through the air.
### Toy soldiers, `park/soldiers.js`, made in the page out of simple shapes or in Python, as you like
Green plastic, each cast in one piece with its little base, about 5 high standing, with the seams and the slightly blurred faces such soldiers have. Seven kinds: aims standing, aims kneeling, lies and aims, officer who points, one with binoculars, one with a radio, one with a mine sweeper. They have no joints: whoever is cast in one piece hops, base and all, tips from corner to corner, turns as a whole. The officer points wherever he is turned to.
- `new Squad(core, rv, [[kind, x, y, z, yaw], ...])`, drawn with instances: at most 8 draw calls for 20 of them. Each has `p`, `dir`, `hop(to, height)`, `march(points, v)`, `face(p)`, `nod` (tips forward and back: yes), `shake` (turns left and right: no), `fall(direction)` and `up()` (a hop back onto its base), all with a small wobble afterwards.
- **Made.** `new Squad(core, rv, shapes.soldiers, [[kind, x, y, z, yaw], ...], { ground: (x, z) => y })`, shape `park_soldiers` (`bake/soldiers.py`). Kinds: `aim`, `kneel`, `lie`, `officer`, `look`, `radio`, `mine`. `squad.act(dt)`, `squad.L` all of them, `squad.of('officer')`, `squad.all(s => s.nod(), .06)` one shortly after the other, `squad.busy`. One soldier: `hop(to, height)` (`null`: on the spot), `march([[x, z], ...], v, then)`, `halt()`, `face(place or angle)`, `nod(n)`, `shake(n)`, `salute()` chest out, `fall(place or angle, push)`, `up()`, `down`, `on` (false: not there), `at(x, y, z)` a place on it in the world. For sounds: `squad.told = (soldier, 'step' | 'land' | 'fall', strength) => ...`. Who falls stays lying until `up()`. What is not moving costs no reckoning. Test: `dev/s/soldiers.mjs`.
### How to look at them
A test page each in `dev/s/` that puts them on the street (`__sh.app.open(1)`), goes through everything they can do and takes pictures: `film.mjs` and `open.mjs` show how. From the height of a car, next to a car, close to the face, and in motion as a strip of pictures.
