"""QL1 23/12: kho ảnh theo KHÁI NIỆM (khai_niem_anh.tsv). Mỗi khái niệm lấy tối đa 8 ảnh Wikimedia Commons cho QL1 chọn bằng mắt.
Chỉ hỏi Commons (Openverse giới hạn lượt, Flickr chặn máy GitHub)."""
import os, re, sys, io, json, time, urllib.parse, urllib.request, urllib.error
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import anh; from PIL import Image, ImageDraw, ImageFont
I, N, SO = int(os.environ["SHARD"]), int(os.environ["N"]), 6
K = [l.rstrip("\n").split("\t") for l in open("_video/khai_niem_anh.tsv", encoding="utf-8") if l.strip()]
CHI = set((os.environ.get("CHI") or "").split()); K = [k for k in K if not CHI or k[0] in CHI]
O = "/tmp/uv"; os.makedirs(O, exist_ok=True); J = {}; bat = time.time()
BO = re.compile(r"\.svg|\.pdf|\.djvu|\.gif|logo|epstein|nude|naked|corpse|dead body|execution", re.I)
def tai(u):
    for k in range(4):
        time.sleep(1.0)
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=anh.UA), timeout=30).read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 503): time.sleep(min(60, float(e.headers.get("Retry-After") or 15 * (k + 1)))); continue
            raise
    raise RuntimeError("429 mai")
def tim(q):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", "generator": "search", "gsrsearch": "filetype:bitmap " + q, "gsrnamespace": 6, "gsrlimit": 25, "prop": "imageinfo", "iiprop": "url|extmetadata|size", "iiurlwidth": 1280})
    P = {}
    for lan in range(6):   # Commons bận thì trả 200 kèm {"error":...}, không phải 429 -> phải tự chờ rồi hỏi lại
        try: D = json.loads(tai(u))
        except Exception as e: print("loi tim", q, e, flush=True); time.sleep(10); continue
        if "error" in D: print("ban", q, D["error"].get("code"), flush=True); time.sleep(8 * (lan + 1)); continue
        P = D.get("query", {}).get("pages", {}); break
    if not P: print("rong", q, flush=True)
    r = []
    for p in sorted(P.values(), key=lambda x: x.get("index", 99)):
        ii = (p.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {}); lic = md.get("LicenseShortName", {}).get("value", "")
        w, h = ii.get("width", 0), ii.get("height", 1)
        if not anh.OKLIC.match(lic) or w < 900 or w < h * 1.15 or w > h * 3 or BO.search(p["title"]): continue
        r.append({"u": ii.get("thumburl") or ii["url"], "tg": re.sub("<[^>]+>", "", md.get("Artist", {}).get("value", "")).strip()[:60] or "không rõ", "lic": lic, "trang": ii.get("descriptionurl", ""), "ten": p["title"][5:65]})
    return r
for ma, tk, _ in K[I::N]:
    if time.time() - bat > 80 * 60: print("HET GIO"); break
    da = []; qs = [x.strip() for x in tk.split(";")]
    for n, q in enumerate(qs):
        han = SO if n == len(qs) - 1 else SO // 2
        for it in tim(q):
            if len(da) >= han: break
            if any(it["u"] == x["u"] for x in da): continue
            try: im = Image.open(io.BytesIO(tai(it["u"]))).convert("RGB")
            except Exception as e: print("loi tai", it["ten"], str(e)[:50], flush=True); continue
            if anh.ty_le_mat(im) > 0.006: continue
            f = f"kn_{ma}_{len(da)}.jpg"; im.save(f"{O}/{f}", quality=86); da.append(dict(it, f=f))
    J[ma] = da; print(len(da), ma, flush=True)
json.dump(J, open(f"{O}/kn_{I}.json", "w"), ensure_ascii=False, indent=0)
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15); L = list(J)
for s in range(0, len(L), 12):
    S = Image.new("RGB", (8 * 196, 12 * 132), "white"); d = ImageDraw.Draw(S)
    for i, ma in enumerate(L[s:s + 12]):
        d.text((4, i * 132 + 1), ma, fill="black", font=FT)
        for k, it in enumerate(J[ma]):
            im = Image.open(f"{O}/{it['f']}"); im.thumbnail((192, 112)); S.paste(im, (k * 196 + 2, i * 132 + 19)); d.text((k * 196 + 6, i * 132 + 21), str(k), fill="red", font=FT, stroke_width=2, stroke_fill="white")
    S.save(f"{O}/to_{I}_{s//12:02d}.jpg", quality=82)
