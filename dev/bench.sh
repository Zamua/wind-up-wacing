#!/bin/sh
# sh bench.sh <dist folder> [rooms] : serves the folder on this machine only, opens a separate, temporary Chrome window that measures frame cost, prints the results, closes that window
R=${2:-living,kitchen,bedroom,bathroom}; cd "$1" || exit 1; T=$(mktemp -d); python3 -m http.server 8767 --bind 127.0.0.1 > "$T/out" 2> "$T/log" & S=$!
for Q in "bench=951x669x1.5&q=mid" "bench=1512x900x2&q=high" "bench=951x669x1&q=low"; do N=$(grep -c "bench-result" "$T/log"); "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --user-data-dir="$T/p" --no-first-run --no-default-browser-check --disable-background-timer-throttling --disable-renderer-backgrounding --disable-backgrounding-occluded-windows --window-size=1000,760 "http://127.0.0.1:8767/?$Q&rooms=$R" > /dev/null 2>&1 & C=$!
 i=0; while [ "$(grep -c bench-result "$T/log")" = "$N" ] && [ $i -lt 100 ]; do sleep 1; i=$((i+1)); done; echo "== $Q"; grep bench-result "$T/log" | tail -1 | sed 's/.*bench-result?//;s/ HTTP.*//' | python3 -c "import sys,urllib.parse as u;print(u.unquote(sys.stdin.read()))"; kill $C 2>/dev/null; sleep 2; done
kill $S; echo "temporary files: $T"
