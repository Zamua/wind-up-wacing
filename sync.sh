#!/bin/sh
# sh sync.sh : the work folder's source into the project folder
D=/mnt/project-files/racing-game/game; for d in src bake dev pwa vendor; do mkdir -p $D/$d; cp -r $d/. $D/$d/; done; rm -rf $D/bake/__pycache__; cp build.mjs packs.mjs pack.sh sync.sh package.json DESIGN.md $D/; mkdir -p $D/public; for f in $(find public -type f -newer $D/.synced ! -name '*.png' 2>/dev/null || find public -type f ! -name '*.png'); do mkdir -p $D/$(dirname $f); cp $f $D/$f; done; touch $D/.synced
