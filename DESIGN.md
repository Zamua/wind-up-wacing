# WIND-UP WACING (first called Small Hours; contains every spoiler)
Toy cars race through the house while everyone sleeps. three.js + Rapier, baked light from Blender (bpy). Up to 8 online, bots fill.
Units: a car is 4 units long, forward +x, up +y, right +z in the game; Blender files are z-up and converted at export (x, z, -y).
**Signature move:** every car has a wind-up key. Sliding winds the spring; let go of the slide and it fires. Holding brake during the countdown winds it for the start.
**Twist:** between the races of a cup each player adds one piece from the toy box to the next track.
**Rooms:** living room, kitchen, kid's bedroom, bathroom.
**Held back:** someone wakes up. Once in some races the hall light goes on and a beam of light sweeps the room: toys must not be seen moving. A car that drives in the light plays dead for a moment.
Secrets: one golden key hidden in each room (off the racing line), found in free run; all four unlock the last car. The cat.
Cars are characters: Captain, Biscuit, Midnight, Picnic, Dozer, Sundae, Zip, Nickel. You start with Captain; beat the champion of each room to win theirs.

## Powerups
Closed clown jack-in-the-boxes stand outside the track, wind up and spring open; the clown arcs out and holds a striped present over the middle of the road. Some boxes are twins. A present stays out until a car takes it, never on a timer; then the clown folds away and winds again. How long depends on who took it: 3 to 6 s when most of the field has yet to pass, about 10 s after the last ones, or only the leaders would find any (`SHUT`). Everything comes from clowns.
One gift at a time: a car that holds one drives through and the present stays for the next. What is inside goes by place (`ITEMS` in `src/sim/gifts.js`): balloon, three balloons, rubber band, magnet, express train (the last places), marbles, sock, robot vacuum (goes for the leader), soap bubble.
The rubber band needs a car within 45 units ahead, the magnet one within 90. With nobody there they still get used up, but give no push at all (asked for by the user). Computer drivers wait for a car.
- `src/sim/gifts.js` rules, `src/gfx/gifts.js` drawing, `src/giftsound.js` sounds, `src/gfx/toys.js` models, `public/img/gifts.webp` icons in the order of `GIFTS`. None in free run. A lap with a push is no record.
- Places: `src/spots.json`, per room `[s, side]`, side 0 = twins. Keep 2 units free behind a box: it hops aside for a car that runs wide. Check with `SPOTS=1 node dev/spots.mjs`, then `node dev/fit.mjs`.
- Whatever hurts a car sets `c.hurt`; whatever drives it instead of the player is `c.ride`, with `by` for who steps it.
- Online: each player's own machine decides what its car takes and uses, the host decides boxes and what is in them, and everybody replays the same events (`g`, `gq` in `src/match.js`). A new host asks everybody what they hold.
- The hall light stops all of it: no box opens, nothing can be used, the train stands still.
- Tests: `node dev/gifts.mjs <room> [seeds] [laps]` (races without a browser: put backs, presents per lap). In the page with `dev/play.mjs`: `gifts` (`WHAT=` one gift or situation), `gbutton` (the button; `GAS=1` thumb gas), `gnet` (three players; `SC=sync|late|look`, `DROP=1` loses the start message), `gfull` (two whole races), `gcost` (time per frame), `pad` (gamepad).

## Bumps between cars
A bump is a nudge (asked for by the user: "shoving is a bit too disruptive"). `World.pairs()` and `soften()` in `src/sim/world.js` run around every physics step: most of the turning is taken back, the push to the side is rationed (`NUDGE`), whoever drove into the other gives way, and cars that stand in each other are set apart without a push. It matters most online, where a car driven from another machine never gives way and used to hit like a wall. `node dev/shove.mjs` measures eight kinds of bump, on one machine and between two: the car that is hit should stay within 1 unit of its line and about 1 degree.
Computer drivers (`src/sim/bot.js`): off the grid they keep to their own side for some seconds, and they counter-steer when they turn faster than the road (`spin`). `EASE` sets their pace; best laps stay at living 27.5, kitchen 31.6, bedroom 29, bathroom 22.5 s (`dev/where.mjs`).
