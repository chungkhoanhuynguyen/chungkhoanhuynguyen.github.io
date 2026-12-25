#!/bin/bash
# day_web.sh "<lời ghi>" : dựng web, kiểm, đẩy
cd /home/claude/kp/tay; python3 len_web.py | tail -4; cd /home/claude/full/r; cp /home/claude/kp/tay/*.txt /home/claude/kp/tay/*.py _video/kp_gemini/tay/ 2>/dev/null
python3 hoc.py >/dev/null && python3 ma.py >/dev/null && python3 tim.py >/dev/null && python3 _ads.py >/dev/null || exit 1
K=$(python3 _kiem/kiem_web.py | tail -3); echo "$K"; echo "$K" | grep -q " 0 LỖI" || exit 1
git add -A; git commit -qm "$1 [skip ci]"; for i in 1 2 3 4; do git fetch -q origin main; git rebase -q -X theirs origin/main && git push -q origin HEAD:main && echo PUSHED && break; sleep 5; done
