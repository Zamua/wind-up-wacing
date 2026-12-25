# The way home, second half: Lullaby Lane at night, and the end (`night`)
**This is the ending of the game. The user wants to find it by playing: never in chat, commits, titles or on the board.**

The same street as `button`, other light: `night.json` only names the shapes of the street, so whatever changes there needs `NIGHT=1 python3 bake/button.py` again (`OUTD=/tmp/final/ SPP=32`, about 46 min). Room for people and lights of its own: `folk.js`, `parts.js`, `day.js`.
A new light for the day with the same shapes does no harm: only the light of fallen leaves moves a little. Halve `night_floor` to 2048 before it goes in. `bake/trim.py` (runs at the end of `button.py`) takes single triangles away without moving any light.

| step | what one does |
|---|---|
| 0 | off the step of the bus at the corner, the dog goes home by its nose (`off`). |
| 1 | along the lamps, from one circle of light to the next. Your spring is nearly empty. |
| 2 | under the lamp with the LOST posters stands your friend, run down, with a small parcel on its roof: a new mainspring. It had gone to get it because yours wears out (`met`). You push it. |
| 3 | both stop in front of the steps (`late`). The gnomes, who never move when somebody looks, carry the two of you up (`both`). |
| 4 | everybody you helped comes: squirrel, duck, soldiers, crow, crocodile and teddy, the dog and every lost toy you let out (`all`, `ALL=1` shows everybody). The clown puts the new spring in, a fourth lamp lights. |
| 5 | `dawn`: over to the street by day. |

- The morning after plays in `button` (`morning.js`, called from `street/place.js`): the door, two cars on the mat, the friend goes first. Then the map says "The end", with the way you came drawn on it.
- What stays: flag `home` (the friend's box is empty, the gnomes stand by the door), flag `spring`: four lamps, you never run down again anywhere (`drain` and `lamps_` in `place.js`, `fourth` in `tale/hud.js`).
- `night` has no map sheet of its own, it uses the one of the street (`SAME` in `map.js`), no pigeon and no locked spots. One is there once.
- Tests: `dev/s/night.mjs` with `PART=stops`, `scenes`, `all` (a bot plays it up to the end card and drives on), `FILM=met AT=1 ...`.
