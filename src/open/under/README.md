# The storm drain, at dusk (spoilers, never in chat)
Place id and room `under`, coordinates of its own (x east, y north, z up, 1 unit = 1.75 cm). Read `../README.md` first. The shortcut nobody recommends: dark, wet, full of echoes, and the only light is a birthday candle on the roof.

## Ground plan (`bake/under.py`)
In from the square's gully at (418, -64), z 84, heading north: a chute, then a drop into the pit (x 372 to 462, y 66 to 172). West out of the pit the brick tunnel, south past three places where it drips, into the hall (x and y within 240 and 170) on 15 pillars, a finger of water on its floor. In the northwest corner the camp of the lost toys on a dry block (z 6.1, two ramps). South of it the crocodile's bed, the wheel at (-200, -28), the gate at (-240, -112), and behind it the long pipe, round and downhill, out to `site` at (-1000, -22), z -59.5. In the south wall at (-40, -170) a small pipe with a hoard behind it, in the north wall at (120, 170) the warm shaft with a ledge at z 66.
- Hardly any light is baked in. What there is comes from tea lights (`TEA`, second light picture, `s.hall`), and all of them can be blown out: `Teas.glow` is the share that burns. The rest is the candle, a point light with moving shadows made by the page (`src/gfx/candle.js`).
- `dusk()` in `place.js` lights the car in the chute like the square does, so that nothing jumps in the opening.

## What happens (`save.trip.k.under`)
| k | you | then |
|---|---|---|
| 0 | down the chute, into the water | your lamps go out (`splash`) |
| 1 | feel your way to the first tea light | the candle burns (`kindle`) |
| 2 | tunnel and hall. Drops put the candle out, any tea light lights it again. Something with two eyes keeps just outside the light (`stalk.js`) and comes when it is dark | caught: it carries you back to the last light, very gently (`gulp`). At the camp: whose birthday it is, one breath too many, everything dark, and who it was all the time (`cake`) |
| 3 | the crocodile, a swimming toy, has a leak and is out of air | wax from the candle mends it (`wax`), the lost toys act out what your friend did here, and you get the padlock key (`play`) |
| 4 | push the wheel round, bar by bar, the teddy pushes across from you | the gate is up (`gate`) |
| 5 | down the pipe. Far behind it gurgles (`glug`), and a wall of water comes after you (`flood.js`) | too slow: the crocodile fishes you out and you ride it (`wash`). Either way it gets stuck and is the plug (`plug`) |
| 6 | out into the evening | `site` |
- **The flood** is as fast as it has to be to stay in the mirror (25 to 45), nobody ever goes back to the start.
- **The stalker** is afraid of light, of the horn and of you. It only catches who sits in the dark for a while.
- When you come back later the crocodile is at home again (`free_croc`).

## Locked spots (`shut.js`)
| id | where | wants | who comes out |
|---|---|---|---|
| `rat` | pipe in the south wall, a rat sits in it | bread | `fish`, a tin goldfish on wheels |
| `warm` | grating in the warm shaft | umbrella | `chute`, a soldier with a parachute, from the ledge |

## Working on it
- `NEAR=2048 FLOOR=1024 FAR=2048 SPP=10 Q=1 OUTD=/tmp/q/ python3 under.py` in `bake/` is a rough light in a minute, `NEAR=2048 FLOOR=2048 FAR=2048 SPP=64` the real one. Copy only when the log says `DONE under`: half of an old and half of a new light looks like dirt. `python3 drainfolk.py knight` makes the actors, `python3 hoodmap.py under` (and `Z=2`) the map: chalk on slate.
- `dev/s/drain_all.mjs` plays all of it by itself in about a minute (`AT=`, `TO=`, `SKIP=.6` skips every scene), `dev/s/drain.mjs` shows one scene as a row of pictures (`SC=cake`, `SC=lock:rat HAVE=bread`), `dev/s/drain_doors.mjs` goes in and out (`WAY=in|out`), `dev/s/under.mjs` looks from any spot. `dev/s/drain_back.mjs` sails in at the far end of the pipe from the building site, `dev/s/drain_halt.mjs` pauses, skips and leaves every scene.
- The far end of the pipe only goes outwards on wheels (`drop` in `doors.js`), but under the umbrella one gets back in. Whoever comes in there keeps the candle lit, since there is no other light for 100 units. The umbrella works in the whole drain, except on the very first fall (`k` 0) and in the warm shaft, which has its own slow fall (`shut.js`).
- `LAMP` and `SKY` in `place.js` are the light of the neighbours at the two openings, measured with their `rv.light`. If a neighbour gets a new light, measure again, or the car changes its brightness in the doorway.
- A scene never waits without an end for something that has to drive or swim somewhere: `till(S, f, seconds)` in `acts.js`.
