"""Tải chậm từng ảnh 'File:' (Wikimedia Commons) dùng trong các lô kênh chính vào Release anh-kho. Chạy bằng tai_anh.yml."""
import json, os, re, subprocess, sys, time, hashlib, glob, io
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import anh; from PIL import Image
OUT = "/tmp/anhkho"; os.makedirs(OUT, exist_ok=True); anh._LAST[0] = 0
K = dict(anh.kho_rieng())
can = {}
for f in sorted(glob.glob("_video/queue/202[67]*/video_dai.py")):
    if f.split("/")[2] < "20261226" or "_kpg" in f: continue
    g = {}
    try: exec(open(f, encoding="utf-8").read(), g)
    except Exception as e: print("bo", f, e); continue
    for S in g.get("S", {}).values():
        for c in S:
            for q in [c.get("anh", "")] + list(c.get("anh_them") or []):
                if str(q).startswith("File:"): can[q.replace("_", " ")] = 0
if os.path.exists("_video/anh_kho_them.txt"):
    for l in open("_video/anh_kho_them.txt", encoding="utf-8"):
        if l.startswith("File:"): can[l.strip().replace("_", " ")] = 0
NGOAI = re.compile(r"bangkok|thai|japan|akiya|tokyo|hokkaido|shinjuku|zenpukuji|gifu|mae wang|abandoned|siam|terminal 21|mbk|win motorcycle", re.I)
moi = 0
for q in can:
    if q in K: continue
    ten = hashlib.sha1(q.encode()).hexdigest()[:16] + ".jpg"
    try:
        r = [x for x in anh.tim(q)]
        if not r: print("KHONG THAY", q); continue
        time.sleep(5); im = Image.open(io.BytesIO(anh._get(r[0]["u"], 40))).convert("RGB")
        if im.width > 1920: im = im.resize((1920, int(im.height * 1920 / im.width)), Image.LANCZOS)
        im.save(f"{OUT}/{ten}", quality=90); K[q] = dict(r[0], u="kho:" + ten, vn=not NGOAI.search(q)); moi += 1; print("co", q, im.size)
    except Exception as e: print("LOI", q, e)
    time.sleep(5)
json.dump(K, open(f"{OUT}/kho.json", "w"), ensure_ascii=False, indent=0)
subprocess.run("gh release view anh-kho >/dev/null 2>&1 || gh release create anh-kho -t 'Kho ảnh Commons cho video' -n 'Ảnh Wikimedia Commons, giấy phép và tác giả ghi trong kho.json' --latest=false", shell=True, check=True)
subprocess.run(f"gh release upload anh-kho {OUT}/* --clobber", shell=True, check=True)
print("moi", moi, "tong", len(K), "thieu", [q for q in can if q not in K])
