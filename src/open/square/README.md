# The shops, late in the afternoon (spoilers, never in chat)
Place id and room `square`, world coordinates of the neighborhood (x east, y north, z up, 1 unit = 1.75 cm). Read `../README.md` first.

## Ground plan (`bake/square.py`)
Road at z 0 along y 0 (100 wide each way), pavement at z 6. South of it the park wall (y -196) with the gate at x 1150. North of it the paved square: shop fronts at y 700 from x 970 to 1968 (laundromat, clock mender, pizza place, toy store), the cinema across the east end at x 2000, the fountain at (1420, 440), tables of the pizza place around (1470, 600), a bicycle, bins, crates, four trees. Flat roofs at z 286, 304, 322 and 350, joined by boards and planks, with the crow's treasure on the pizza place (1510, 830). At the kerb at (910, 108) the gully that leads to `under`. Next to it, at x 940 to 960, the way for toads runs under the road (`bake/button_kit.py`, the same in the street and the park): its north mouth is in the pavement at y 213 to 309, and one comes out in the park. Its south half stands behind the park wall and is never seen.
- Behind the gate stands a bit of painted park. The pane of the opening hides it.
- The front of the cinema's cage, its lock and the letter on the canopy are not baked, see `lost.js`.

## What happens (`save.trip.k.square`)
| k | you | then |
|---|---|---|
| 0 | come in through the gate, tracks lead to the zebra crossing and over the road | the crow takes the hubcap off your roof (`snatch`) |
| 1 | see it on the rim of the fountain, up the fallen sandwich board | it wants something shinier (`wish`), a man at a table opens a bottle (`pop`) |
| 2 | chase the bottle cap that rolls off | you have it (`lid`) |
| 3 | bring it to the crow | it acts out what your friend did here, and flies off to the roofs with your hubcap and a candle off the cake (`tell`) |
| 4 | the toy store window: the race for a winding | `won`, the window cleaners' lift comes down |
| 5 | ride up, see it all from above (pencil on the map) | step 6 at the top |
| 6 | cross the roofs to the crow's treasure | hubcap back and a paper umbrella (`nest`) |
| 7 | off the edge: the umbrella opens by itself (`glide.js`: steer, gas dives, brake floats, warm air over the laundromat's flues) | your friend's umbrella, broken, at the kerb (`dusk`), the lamps go on |
| 8 | along the gutter, a street sweeper comes behind you | at the gully the crow brings the candle (`dark`) |
| 9 | down the gully | `under` |
- **Crossing the road**: the walker at the zebra waits for you, and whoever crosses with him is safe. Without him the cars stop for nobody: they roll over you and the wind of it drags you along, nothing worse. In the way of a shoe: you are kicked, a hop and a slide, no loss.
- **The sweeper** (`sweep.js`, `chase` in `place.js`) is as fast as it must be to stay in the mirror (21 to 36). Caught, it sweeps you up and you start again at the last of two places on the way (x 1880, 1500), with a head start.
- **The lift** (`cradle.js`) never comes down on anybody: it stops, rings and nudges you out.
- **The clown** in the toy store window winds you once you have won, and until you have met anybody the spring doesn't run down below the second lamp.

- **The race** (`dodge.js`, course in `bake/square.py`): two laps of 2616, a good minute each. Under the three tables, where whoever sits there stretches a leg across the way now and then (6 to 7 s apart, one sees it coming, one side stays free), over a bench, up a cardboard ramp onto the rim of the fountain, off it with a jump across the course itself, a hop, between the ropes in front of the cinema with a puddle on the short side. The computer drivers mind the shoes (`mind`). The lady keeps to the pavement meanwhile. New course: `node dev/catch.mjs square`, `node dev/ways.mjs square`.

## Locked spots
Cellar window (candle, octopus), cage (key, dachshund), canopy (umbrella, ape): `lost_()` in `place.js`, their scenes `cellar`, `cage` and `sign` in `acts.js`. The ape waits beside the ramp and jumps onto your umbrella once you go over the edge (`along`): 3.4 more sink until you are down.

The pigeon's perch: (1840, 420) in front of the cinema, `ROOST` and `LOOP` in `day.js`.

## Code
`day.js` (places, tracks, lap), `dodge.js` (what is in the way in the race), `place.js` (who is there, which scene comes next, `after_<name>`), `acts.js` (scenes), `crow.js` (moves like the town pigeon, `../pigeon.js`, shape: `bake/crow.py`), `folk.js` (people: `Person`, `grip` closes a hand round a bottle, with legs that step where they stand, two levels of detail), `traffic.js`, `cradle.js`, `glide.js`, `sweep.js`, `water.js` (the fountain), `bits.js` (small shapes), `lost.js`, `sound.js` (`qsfx`, and `qloop` for whatever lasts).

## Tests (`node dev/play.mjs dev/s/<name>.mjs 951x585 /tmp/x_`)
- `shops`: plays it all by itself, `AT=` and `TO_=` for a part, `FILM=glide,race,chase,lift` for pictures. It also says whether a shader was made on the way.
- `shopstops`: starts at every step, stops, leaves and skips every scene (`PART=stops,scenes ONLY=tell,lock`).
- `solid`: what one sees and doesn't feel, and the other way round (`ROOM=square Z=10,3 BOX=900,-108,2100,108`). `doors` with `ONLY=gully,toad2`: down into the drain and through the tunnel to the park, and back.
- `apart` with `ONLY=open`: buttons on phones. `node dev/ways.mjs square` drives the ways that must be free.
- Light: `OUTD=/tmp/final/ SPP=36 python3 bake/square.py` (20 min on four cores), rough with `SPP=10 PSPP=12 Q=1` (55 s). The map: `python3 bake/hoodmap.py square`, and again with `Z=2`.
