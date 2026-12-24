# Wind-Up Wacing

A multiplayer toy car racing game for the browser, on laptop and phone, for up to eight players over the internet. In the game itself it is still called Small Hours, until the new name goes in.

Play: https://usgz5ray.hostthis.dev

`DESIGN.md` holds the design and **every spoiler**.

## Build

```
npm ci
node build.mjs      # makes dist/ (--dev links the files instead)
```

The rooms are made and lit in Blender by the scripts in `bake/`, and the results are in `public/`, so building does not need a bake. A bake takes about 18 minutes a room and needs `pip install bpy`.

## Tests

```
node dev/where.mjs living                               # where bots slow down or get rescued
node dev/play.mjs dev/s/race.mjs 951x585t /tmp/race_    # a race in the real page; t is for touch
```

More are in `dev/` and `dev/s/`. The page tests need Playwright with Chromium. Some scripts expect the work folder to be `/home/user/race/game`.

## Versions

`node build.mjs` prints a build number made from the files. Release commits carry that number, and checking one out builds the same number again.
