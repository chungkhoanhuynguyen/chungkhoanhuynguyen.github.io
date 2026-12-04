#!/bin/bash
# dl.sh TAG OUTDIR regex
R=chungkhoanhuynguyen/chungkhoanhuynguyen.github.io
mkdir -p "$2"
gh api repos/$R/releases/tags/$1 -q ".assets[] | select(.name|test(\"$3\")) | \"\(.id) \(.name)\"" | while read id n; do
  gh api -H "Accept: application/octet-stream" repos/$R/releases/assets/$id > "$2/$n"; done
