# The town behind the arch (`town`)
**Everything in here is a surprise for the user. Never in chat, commits, titles or on the board.**

An old goods shed beside the line, blue hour in its tall windows. The toys that people have lost over the years have built themselves a town in it, from what people have left lying: suitcases, tins, cartons, an alarm clock, a radio, an umbrella over the market. Everything has its true size. `bake/town.py` makes the place (x east, y north, one comes in at (0, 0) heading south), `bake/art_town.py` its pictures, `bake/town_cat.py` the cat, `bake/draw_town.py` the map (three times as large as other sheets, `FINE` in `map.js`).

| step | what one does |
|---|---|
| 0 | in through the arch. It is dark, the line stands still. On the rails lies a cat, asleep, and it is as large as a house. The station master shows what is the matter, and gets a tail for his pains (`dark`). |
| 1 | the only thing that wakes a cat kindly is a ball of wool, and that is what the clown on the quay gives to whoever wins a lap round the town (`won`). On the course: the cat's tail across the main street, marbles, dominoes, a record that turns, a hand cart (`race.js`). |
| 2 | the ball rolls behind you on its thread (`wool.js`), to the cat (`wake`). |
| 3 | it wants to play. Run, down the street and along the quay, to the cardboard box at the end (`flee`, `chase` in `place.js`). If it gets you a paw comes down, and you go on from the last stand (`STANDS`). You get out through the little door behind, it doesn't: a cat that has a box stays there (`fits`). |
| 4 | the line runs again, two rollers under the engine turn the dynamo, and the light goes out over the roofs from the big bulb (`runs`, `lamps.js`). Traffic, tram, wheel, market. Who has been waiting on the platform for years rides away (`board`, flag `town_off`). The cat can be stroked. |

- What one brings along from the farm: flags `engine` (it is the engine of the line that comes in) and `wagons` (which wagons it pulls). Without them it is a plain one.
- Shut (`lost.js`): the cupboard with the padlock (`cup`), the pipe in which it is dark (`pipe`), the giraffe on the bird house (`high`), for the umbrella from the trunk on the way over the roofs. Posters of three toys from here hang elsewhere, three from the farm hang on the notice wall (`meta.notes`).
- A pigeon sits on the trunk the road over the roofs passes, where one can stop.
- `s.hall` is the light of the lamps, a second light picture for every layer; `Power` turns it up. What is in `meta.hallm` shines by itself.
- Light: `OUTD=/tmp/final/ SPP=32 python3 bake/town.py`, then halve `town_floor.webp` and `town_floor_h.webp` to 2048. Shapes only: `GEO=1`. After a change: `dev/ways.mjs town`, `dev/catch.mjs town` (also `V=6,10,14,20`), `dev/s/town.mjs`.
