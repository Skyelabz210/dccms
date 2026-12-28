#!/usr/bin/env bash
# FAMSI Förstemann(-Schele) facsimile PDFs, six parts covering F1-F74.
set -u
DEST="$1"
UA='Mozilla/5.0 (X11; Linux x86_64) research-fetch/1.0'
for pdf in 1_dresden_fors_schele_pp01-12.pdf 2_dresden_fors_schele_pp13-24.pdf 3_dresden_fors_schele_pp25-35.pdf 4_dresden_fors_schele_pp36-45.pdf 5_dresden_fors_schele_pp46-59.pdf 6_dresden_fors_schele_pp60-74.pdf; do
  out="$DEST/$pdf"
  if [ -f "$out" ] && [ "$(stat -c %s "$out")" -gt 1000000 ]; then echo "SKIP $pdf"; continue; fi
  code=$(curl -s -f -m 600 --retry 3 -A "$UA" -o "$out.part" -w '%{http_code}' "https://www.famsi.org/mayawriting/codices/pdf/$pdf")
  sz=$(stat -c %s "$out.part" 2>/dev/null || echo 0)
  if [ "$code" = "200" ] && [ "$sz" -gt 1000000 ]; then mv "$out.part" "$out"; echo "OK   $pdf $sz"; else rm -f "$out.part"; echo "FAIL $pdf code=$code size=$sz"; fi
done
echo "DONE famsi"
