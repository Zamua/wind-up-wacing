# The way home, first half: the building site (`site`)
**Everything in here is a surprise for the user. Never in chat, commits, titles or on the board.**

Late evening, dry, under a moon. `bake/site.py` makes the place, x along Mill Road, y to the north, the middle lies at (-1000, 475) of the world. What moves is made in the page.

| step | what one does |
|---|---|
| 0 | out of the storm drain through the air into the creek (`out`). The candle goes out for good. |
| 1 | up the gravel. In the new concrete run the tracks of the friend, shorter and shorter between the stops. Yours go in beside them and stay (`tracks.js`). |
| 2 | the watch dog takes you for its ball (`woof`). It creeps, leaps, picks you up and carries you to its basket (`fetch`). Nobody is ever hurt, and one can dodge it. `guard.js` is what it wants, `dog.js` how it moves. |
| 3 | what it wants is the tennis ball on top of the scaffolding (`wish`). Up over the ramps, three levels, down the yellow chute into the sand. |
| 4 | throw the ball (horn). It fetches as long as you like. Thrown through the gap of the gate it pushes the gate open to get it (`gate`). |
| 5 | outside: the 42 leaves without you (`miss`). |
| 6 | the spring lasts exactly as long as the road (`drain`). You stand still behind the bus at the red light, the dog has come along, and it puts you on the step (`hop`). The ride is how the next place loads. |
| 7 | after the end: everything as you left it, the dog in front of the gate with its ball. The 42 stands at its stop and takes you back to the street from its back step (`home`), so nobody is ever stuck here. |

- Winds you up: the clown by the fire (`hello`), once. The dog never bothers anybody there (`safe`).
- Lost toys (`lost.js`): robot in the box with the padlock (it knocks), beetle at the dark end of the lone pipe, kite in the tree house over the water. For the kite one leaves the uppermost boards by the plank in the east, loses height in a turn over the creek and comes in from the west.
- Under an umbrella one can also sail back into the mouth of the drain. On wheels nobody gets in there (`drop` in `doors.js`).
- Light: `OUTD=/tmp/final/ SPP=32 python3 bake/site.py` (about 30 min on four cores), then halve `site_floor.webp` to 2048 as for the street. It needs about 6 GB: no big page tests next to it. If it is cut short, `HAVE=floor,near` goes on with the pictures it has already saved, as long as no shape has changed since (the parked cars come from `bake/cars.py`). Shapes only, for driving tests: `GEO=1`, 25 s. A rough look: `SPP=4 NEAR=1024 FLOOR=1024 FAR=512`, 150 s.
- The ground is written down twice, in `bake/site.py` (`gz`) and in `ground.js`: change both.
- Tests, all `node dev/play.mjs dev/s/site.mjs 951x585t /tmp/x_`: `PART=stops` (begin at every step), `PART=scenes` (pause and skip every scene, `ONLY=woof,fetch`), `PART=all` (a bot plays it), `PART=lost` (the three locked spots and the glide), `PART=home` (the bus back), `FILM=wish AT=2 START="M.scene(A.wish(M),'wish')"` (a sheet of pictures).
