"""QL1 23/12: tìm sẵn 3 ảnh ứng viên cho mỗi từ khoá (_video/anh_tu_khoa_can.txt), làm tờ xem để QL1 chọn bằng mắt.
Chạy chậm, chia SHARD/N máy -> không bị Commons/Openverse chặn 429 như khi mỗi máy dựng tự hỏi."""
import os, re, sys, io, json, time, hashlib, urllib.parse
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import anh; from PIL import Image, ImageDraw, ImageFont
I, N = int(os.environ["SHARD"]), int(os.environ["N"]); SO = 3
L = [x.strip() for x in open("_video/anh_tu_khoa_can.txt", encoding="utf-8") if x.strip()]
O = "/tmp/uv"; os.makedirs(O, exist_ok=True); J = {}
def nho(u):   # ảnh gốc Wikimedia -> bản thu nhỏ cỡ chuẩn 1920/1280 (w.wiki/GHai), ảnh gốc bị chặn
    m = re.match(r"https://upload\.wikimedia\.org/wikipedia/commons/(\w/\w\w)/([^/?]+)", u)
    if m and not m.group(2).lower().endswith(".svg"): return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{m.group(1)}/{m.group(2)}/1280px-{m.group(2)}"
    return re.sub(r"/\d{3,4}px-", "/1280px-", u) if "upload.wikimedia.org" in u else u
def ov(q):
    u = "https://api.openverse.org/v1/images/?" + urllib.parse.urlencode({"q": q, "page_size": 20, "license_type": "commercial,modification", "aspect_ratio": "wide", "mature": "false"})
    try: rs = json.loads(anh._get(u, 20)).get("results", [])
    except Exception as e: print("ov loi", q, e, flush=True); return []
    out = []
    for r in rs:
        if (r.get("width") or 0) < 1000 or "sketchfab" in (r.get("foreign_landing_url") or ""): continue
        if anh.XAU.search((r.get("title") or "") + " " + (r.get("creator") or "")): continue
        lic = ("CC " + (r.get("license") or "").upper() + " " + (r.get("license_version") or "")).replace("CC CC0", "CC0").replace("CC PDM", "Public domain").strip()
        out.append({"u": nho(r["url"]), "tg": (r.get("creator") or "không rõ")[:60], "lic": lic, "trang": r.get("foreign_landing_url") or r["url"], "ten": (r.get("title") or "")[:60]})
    return out
def lay(q, ds, da):
    for it in ds:
        if len(da) >= SO: return
        if any(it["u"] == x["u0"] for x in da): continue
        try: im = Image.open(io.BytesIO(anh._get(it["u"], 25))).convert("RGB")
        except Exception as e: print("loi tai", it["u"][:90], str(e)[:60], flush=True); continue
        if im.width < 900 or im.width < im.height * 1.15 or anh.ty_le_mat(im) > anh.MAT_NGUONG: continue
        if im.width > 1600: im = im.resize((1600, int(im.height * 1600 / im.width)), Image.LANCZOS)
        ten = "tk_%s_%d.jpg" % (hashlib.sha1(q.encode()).hexdigest()[:10], len(da)); im.save(f"{O}/{ten}", quality=86)
        da.append(dict(it, u0=it["u"], f=ten))
_get = anh._get
def cham(u, t=20):   # tối đa 2 lần thử, không chờ 10 phút
    time.sleep(3.2 if "openverse" in u else 1.2 if "wikimedia" in u else 0.3)
    import urllib.request, urllib.error
    for k in range(2):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=anh.UA), timeout=t).read()
        except urllib.error.HTTPError as e:
            if e.code == 429 and k == 0: time.sleep(20); continue
            raise
anh._get = cham
bat = time.time()
for q in L[I::N]:
    if time.time() - bat > 95 * 60: print("HET GIO"); break
    da = []; lay(q, ov(q), da)
    if len(da) < SO:
        try: lay(q, [dict(x, u=nho(x["u"])) for x in anh.tim(q)], da)
        except Exception as e: print("commons loi", q, e)
    if not da and len(q.split()) > 2: lay(q, ov(" ".join(q.split()[:2])), da)
    J[q] = da; print(len(da), q, flush=True)
json.dump(J, open(f"{O}/uv_{I}.json", "w"), ensure_ascii=False, indent=0)
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
K = list(J); 
for s in range(0, len(K), 24):
    S = Image.new("RGB", (6 * 246, 12 * 160), "white"); d = ImageDraw.Draw(S)
    for i, q in enumerate(K[s:s + 24]):
        x0, y0 = (i % 2) * 738, (i // 2) * 160; d.text((x0 + 4, y0 + 2), f"{I}.{s+i} {q}", fill="black", font=FT)
        for k, it in enumerate(J[q]):
            im = Image.open(f"{O}/{it['f']}"); im.thumbnail((240, 135)); S.paste(im, (x0 + k * 244 + 2, y0 + 22))
    S.save(f"{O}/to_{I}_{s//24}.jpg", quality=80)
