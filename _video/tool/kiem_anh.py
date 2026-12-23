# -*- coding: utf-8 -*-
"""23/12: trước khi dựng lô _tay, mọi từ khoá ảnh phải có trong mục lục ảnh chọn tay; thiếu thì DỪNG, không dựng ra ảnh lạc đề. python3 _video/tool/kiem_anh.py <lô>"""
import sys, json, re, urllib.request
lo = sys.argv[1]
if not lo.endswith("_tay"): sys.exit(0)
U = "https://github.com/chungkhoanhuynguyen/chungkhoanhuynguyen.github.io/releases/download/anh-tk2/tu_khoa.json"
J = json.loads(urllib.request.urlopen(U, timeout=40).read())
src = open(f"_video/queue/{lo}/video_dai.py", encoding="utf-8").read()
T = sorted(set(re.findall(r"""['"]anh['"]\s*:\s*['"]([^'"]+)['"]""", src)))
th = [q for q in T if not any(p.strip().removeprefix("ov:").strip() in J for p in q.split("||"))]
print("kiem anh", lo, len(T), "tu khoa, thieu", len(th), th[:12]); sys.exit(1 if th or not T else 0)
