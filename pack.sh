#!/bin/sh
# sh pack.sh : dist/ -> xfer/ as text parts for the transfer page
set -e; X=/mnt/project-files/racing-game/xfer; mkdir -p $X/build; rm -f $X/build/part_*.txt
(cd dist && find . -type f | sort | xargs sha256sum) > $X/sums.txt; cp $X/sums.txt $X/build/sums.txt; tar czf /tmp/site.tgz -C dist .; base64 -w0 /tmp/site.tgz | split -b 9000000 -d --additional-suffix=.txt - $X/build/part_; sha256sum /tmp/site.tgz; ls -la $X/build
