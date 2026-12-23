"""QL1 23/12: từ _video/anh_chon.tsv (mã<TAB>0 3 5) + các gói uv-* đã tải về /tmp/uvs → thư mục /tmp/tk gồm ảnh đã chọn + tu_khoa.json {từ khoá: [ảnh]} để đưa lên Release anh-tk."""
import json, glob, os, re, shutil, zlib
C = {}
for f in sorted(glob.glob("/tmp/uvs/**/kn_*.json", recursive=True), key=os.path.getmtime):
    for ma, ds in json.load(open(f)).items():
        for it in ds: it["p"] = os.path.join(os.path.dirname(f), it["f"])
        C.setdefault(os.path.basename(os.path.dirname(os.path.dirname(f))) + "|" + ma, ds)
CH = {}   # dòng: mã<TAB>số thứ tự...<TAB>(tuỳ chọn) run_id của gói
for l in open("_video/anh_chon.tsv", encoding="utf-8"):
    p = l.rstrip("\n").split("\t")
    if len(p) >= 2 and p[1].strip(): CH.setdefault(p[0], []).append((p[1].split(), p[2] if len(p) > 2 else ""))
KHO1 = set(open("/tmp/cu/kho1.txt").read().split()) if os.path.exists("/tmp/cu/kho1.txt") else set()
O = "/tmp/tk"; os.makedirs(O, exist_ok=True); KN = {}
for ma, ds in CH.items():
    for so, rid in ds:
        k = f"{rid}|{ma}"
        if k not in C: print("THIEU GOI", k); continue
        for n in so:
            it = C[k][int(n)]; ten = f"{ma}_{rid[-4:]}_{n}.jpg"; shutil.copy(it["p"], f"{O}/{ten}")
            KN.setdefault(ma, []).append({"r": "anh-tk" if ten in KHO1 else "anh-tk2", "f": ten, "tg": it["tg"], "lic": it["lic"], "trang": it["trang"]})
# 23/12: CỘNG DỒN với mục lục cũ (kho_ma.json trên Release). Trước đây chốt thêm 9 chủ đề là ghi đè mất 280 chủ đề cũ → 17 lô ra ảnh phố lạc đề.
CU = {}
try: CU = json.load(open("/tmp/cu/kho_ma.json", encoding="utf-8"))
except Exception as e: print("chua co kho_ma cu", e)
KN = {**CU, **KN}
json.dump(KN, open(f"{O}/kho_ma.json", "w", encoding="utf-8"), ensure_ascii=False)
K = [l.rstrip("\n").split("\t") for l in open("_video/khai_niem_anh.tsv", encoding="utf-8") if l.strip()]
GD = dict(l.rstrip("\n").split("\t") for l in open("_video/anh_ghi_de.tsv", encoding="utf-8") if "\t" in l)
Q = []
for f in glob.glob("_video/kp_gemini/tay/b*.txt"):
    for l in open(f, encoding="utf-8"):
        p = l.rstrip("\n").split("|"); q = p[1] if p[0] == "T" else (p[6] if p[0][:1] == "=" and len(p) > 6 else "")
        if q.strip() and q.strip() not in Q: Q.append(q.strip())
def ma_cua(q):
    if q in GD: return GD[q]
    b = None
    for k in K:
        m = re.search(k[2], q + " ")
        if m and (b is None or len(m.group()) > b[0]): b = (len(m.group()), k[0])
    return b[1] if b else ""
J, thieu = {}, []
for q in Q:
    ds = KN.get(ma_cua(q))
    if not ds: thieu.append(f"{q} -> {ma_cua(q) or '?'}"); continue
    i = zlib.crc32(q.encode()) % len(ds); J[q] = ds[i:] + ds[:i]
json.dump(J, open(f"{O}/tu_khoa.json", "w", encoding="utf-8"), ensure_ascii=False)
SO_CU = 0
try: SO_CU = len(json.load(open("/tmp/cu/tu_khoa.json", encoding="utf-8")))
except Exception: pass
if len(J) < SO_CU: raise SystemExit(f"DUNG: muc luc moi {len(J)} it hon cu {SO_CU}")
print("chu de co anh", len(KN), "/", len(CH), "thieu:", " ".join(m for m in CH if m not in KN))
print("tu khoa co anh", len(J), "/", len(Q), "| anh", len(os.listdir(O)) - 1); print("THIEU:\n" + "\n".join(thieu))
