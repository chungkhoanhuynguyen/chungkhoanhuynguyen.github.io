#!/bin/bash
# day.sh <lo> : đẩy lô và cho dựng
[ -f /home/claude/full/r/_video/queue/$1/meta.json ] || { echo "CHUA GHI $1"; exit 1; }
cd /home/claude/full/r; git add -A _video/queue/$1 _video/kp_gemini; git commit -qm "Kenh phu viet tay $1 [skip ci]"; git pull -q --rebase origin main; git push -q
K=$(python3 -c "import json;print(' '.join(json.load(open('_video/queue/$1/meta.json'))))")
gh api -X POST repos/chungkhoanhuynguyen/chungkhoanhuynguyen.github.io/actions/workflows/video.yml/dispatches -f ref=main -f "inputs[batch]=$1" -f "inputs[keys]=$K" && echo "DUNG $1 $K"; git status -sb | head -1
