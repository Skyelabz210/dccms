#!/usr/bin/env bash
# SLUB Dresden Codex original photographs (Public Domain Mark 1.0), sequential single stream.
# usage: dl_slub.sh <dest_dir> <first> <last>
set -u
DEST="$1"; FIRST="$2"; LAST="$3"
BASE='https://digital.slub-dresden.de/data/kitodo/codedrm_280742827/codedrm_280742827_tif/jpegs'
UA='Mozilla/5.0 (X11; Linux x86_64) research-fetch/1.0'
for n in $(seq "$FIRST" "$LAST"); do
  nn=$(printf '%08d' "$n"); out="$DEST/slub_${nn}.jpg"
  if [ -f "$out" ] && [ "$(stat -c %s "$out")" -gt 100000 ]; then echo "SKIP $nn"; continue; fi
  code=$(curl -s -f -m 240 --retry 3 -A "$UA" -o "$out.part" -w '%{http_code}' "$BASE/${nn}.tif.original.jpg")
  sz=$(stat -c %s "$out.part" 2>/dev/null || echo 0)
  if [ "$code" = "200" ] && [ "$sz" -gt 100000 ]; then mv "$out.part" "$out"; echo "OK   $nn $sz"; else rm -f "$out.part"; echo "FAIL $nn code=$code size=$sz"; fi
done
echo "DONE $FIRST..$LAST"
