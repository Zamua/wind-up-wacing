# The fields (spoilers, never in chat)
Place `farm`, a golden afternoon south of the park, behind the five-bar gate. Its neighbour behind the brick arch is `town`.

## What it is about
A small clockwork engine has lost its three wagons and goes round and round the scarecrow in the wheat, because it doesn't know what else to do. You bring it back what it lost, and the two of you get it home: over the big railway, through the arch, to the town of the lost toys. It is one more time the thing the whole trip is about: nobody gets home alone.

| step | what is in the way | how it goes on |
|---|---|---|
| 0 | somebody drives in circles in the wheat, steam over the ears | come up to it (`found`) |
| 1 | three wagons are gone: under a sitting hen (she wants an ear of wheat, `hen`, `swap`), in the loft of the barn, in the stubble under the harvester's nose | they hang on behind you, any order (flag `wagons`, a bit each); bring them to the bay (`whole`) |
| 2 | six sheep on the line | drive them into the pen, the horn makes them jump (`penned`). Anybody gets it done: the longer it takes the more they want in |
| 3 | the farm's clowns have put a trestle across the rails for their race | win it (`free`) |
| 4 | the level crossing | get in front of the last wagon and push when it gets stuck (`cross`), the boards in the arch give way |
| 5 | | the arch is open |

Sheep and race may be done in either order. `STEP` 2 to 4 follow from the flags `sheep` and `won_farm` (`step2`).

## What else there is
- The cow licks whoever stands still in front of her (`lick`). The harvester and the train take you along, once round in straw (`rolled`): you are never lost, you lose nothing.
- Locks: kennel (candle, rabbit), cold frame by the lane (key, pig), roof of the hen house (umbrella: warm air over the manure heap, turtle). Their posters hang in `town`; those of its toys here (gate post, barn).
- Pigeon's perch on the fence at the gate side of the meadow.
- Life: `life/where.js`.

## The race (`race.js`)
One lap, about 100 seconds: wheat, yard, over the heap, stubble, through the barn. On the course: a sheep, three hens, the straw on the hoist, and rolls of straw that come towards you down the stubble. Computer drivers look out for them (`mind`).

## Files
`day.js` where things are, `place.js` steps and what goes on, `acts.js` scenes, `engine.js` engine and wagons (used by `town` as well: tell it before you change something), `herd.js` animals (bones: `bake/flock.py`), `big.js` train, harvester, straw, trestle, boards, `crops.js` the wheat, `sound.js`. Shapes `bake/farm.py`, `bake/country.py`; map sheet `bake/draw_farm.py`. Tests: `dev/s/farm.mjs`, `dev/s/wheat.mjs` (films a drive through the wheat).
Things found out: the car's camera is 6.4 behind it and 2.3 above, so wagons hang on at 15 or they fill the picture. What moves and is solid has the collision group `(4 << 16) | 2`, or rays that look for the ground find it.
