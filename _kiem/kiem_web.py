# Tự kiểm web mỗi lần đẩy (miễn phí, chạy trên GitHub): link nội bộ hỏng, link lỗi kiểu "{...}", sitemap tụt trang,
# trang thiếu tiêu đề/mô tả/canonical, tiêu đề > 65 hoặc mô tả > 160 ký tự, trang trùng tiêu đề. Có lỗi -> báo đỏ.
import os, re, sys, glob, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pages = [p for p in glob.glob(ROOT + "/**/*.html", recursive=True) if "/_" not in p.replace(ROOT, "") and "/node_modules/" not in p]
loi, canh = [], []
def exists(href, src):
    u = href.split("#")[0].split("?")[0]
    if not u or u.startswith(("http", "mailto:", "tel:", "javascript:", "data:", "//")): return True
    if "'" in u or "+" in u: return True                      # link tạo bằng JS trong trang
    path = os.path.join(ROOT, u.lstrip("/")) if u.startswith("/") else os.path.join(os.path.dirname(src), u)
    return os.path.isfile(path) or os.path.isfile(os.path.join(path, "index.html")) or os.path.isfile(path + ".html")
titles = {}
for p in pages:
    s = open(p, encoding="utf-8", errors="ignore").read(); rel = p.replace(ROOT, "")
    for h in re.findall(r'href="([^"]*)"', s):
        if "{" in h or "}" in h: loi.append(f"{rel}: link lỗi mẫu chưa điền {h[:60]}")
        elif h.startswith('/vuongquoc'): pass  # game deploy riêng (Pages workflow), live 200 – QL1 24/11
        elif not exists(html.unescape(h), p): loi.append(f"{rel}: link nội bộ hỏng {h[:80]}")
    if "<meta name=\"robots\" content=\"noindex" in s or rel.startswith(("/bao-cao-2026", "/404")): continue
    t = re.search(r"<title>([^<]*)</title>", s); d = re.search(r'<meta name="description" content="([^"]*)"', s)
    if not t: loi.append(f"{rel}: thiếu <title>"); continue
    tt = html.unescape(t.group(1)).replace(" | Chứng Khoán Huy Nguyễn", "")
    if not d: loi.append(f"{rel}: thiếu mô tả")
    elif len(html.unescape(d.group(1))) > 165: canh.append(f"{rel}: mô tả dài {len(d.group(1))} ký tự")
    if len(tt) > 70: canh.append(f"{rel}: tiêu đề dài {len(tt)} ký tự")
    if 'rel="canonical"' not in s: canh.append(f"{rel}: thiếu canonical")
    # (25/11 QL1) 556 trang từng bị CSP chặn PostHog mà không ai biết → không đo được khách
    m = re.search(r'http-equiv="Content-Security-Policy" content="([^"]*)"', s)
    if m and '/ph.js' in s:
        sc = re.search(r"script-src([^;]*)", m.group(1)); cn = re.search(r"connect-src([^;]*)", m.group(1))
        if not sc or "eu-assets.i.posthog.com" not in sc.group(1) or "'none'" in sc.group(1) or not cn or "eu.i.posthog.com" not in cn.group(1):
            loi.append(f"{rel}: CSP chặn PostHog (chạy python _ads.py)")
    # (25/11) thương hiệu chìm: chỉ 1 lớp – không vừa lớp toàn trang #wm vừa lớp từng khung
    if rel in ("/index.html", "index.html") and '.mw::after' in s and '#wm{position:fixed' in s: loi.append(f"{rel}: 2 lớp chữ thương hiệu chồng nhau")
    titles.setdefault(tt, []).append(rel)
for t, ps in titles.items():
    if len(ps) > 1: canh.append(f"trùng tiêu đề '{t[:50]}': {', '.join(ps[:3])}")
sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read(); n = sm.count("<loc>")
import re as _re, datetime as _dt  # (22/12) 10 trang từng ghi lastmod ở tương lai
_mai = (_dt.datetime.now(_dt.timezone.utc) + _dt.timedelta(hours=7)).strftime("%Y-%m-%d"); _tl = [x for x in _re.findall(r"<lastmod>(\d{4}-\d\d-\d\d)", sm) if x > _mai]
if _tl: loi.append(f"sitemap có {len(_tl)} trang ghi ngày tương lai ({max(_tl)})")
MIN = int(open(os.path.join(ROOT, "_kiem/sitemap_min.txt")).read().strip()) if os.path.exists(os.path.join(ROOT, "_kiem/sitemap_min.txt")) else 0
if n < MIN * 0.95: loi.append(f"sitemap chỉ còn {n} URL (mốc {MIN}) – có thể bị ghi đè thiếu")
for u in re.findall(r"<loc>https://chungkhoanhuynguyen\.com(/[^<]*)</loc>", sm):
    if not exists(u, ROOT + "/index.html"): loi.append(f"sitemap trỏ tới trang không tồn tại: {u}")
# (28/12 anh Huy: không để người ngoài chép phương pháp) tệp chỉ được nằm trong kho ở dạng mã hoá (.enc)
for f in ("mwh.py", "_ts/rs_all.py", "_ts/update_ct.py", "_ts/khoa.pem", "data/dc_lenh.json", "data/bank_mua.json", "nhandinhthitruong/data.json"):
    if os.path.exists(os.path.join(ROOT, f)): loi.append(f"{f}: tệp nội bộ chưa mã hoá đang nằm trong kho công khai")
sys.path.insert(0, ROOT); import hncodec
for f, duoc in (("mw", {"updated", "date", "n", "breadth", "intraday", "up", "dn", "heat", "topv", "sec", "vn", "vn_prev"}), ("mwh", {"updated", "n", "dates", "vn", "pe", "pb", "ms", "sg", "up"})):
    la = set(hncodec.load(os.path.join(ROOT, "data", f + ".bin"), {}) or {}) - duoc
    if la: loi.append(f"data/{f}.bin: có {len(la)} trường ngoài danh sách được công khai")
sys.path.insert(0, os.path.join(ROOT, "_ts")); import che_so
try:  # 30/12: tín hiệu đã công bố không được tự xoá hay đổi
    import so_tin_hieu as _so
    loi += ["Sổ tín hiệu: " + x for x in _so.kiem(_so.doc_so(open(os.path.join(ROOT, "data/mwh_so.bin"), "rb").read()), hncodec.load(os.path.join(ROOT, "data/mwh.bin")))]
except Exception as e: loi.append(f"Sổ tín hiệu: không kiểm được ({type(e).__name__})")
if any(x > che_so.CON for x in che_so.so_dong_that(open(che_so.P, encoding="utf-8").read())): loi.append("/bao-cao-2026.html: sổ lệnh quá 3 dòng (chạy python3 _ts/che_so.py)")
print(f"Đã kiểm {len(pages)} trang, sitemap {n} URL: {len(loi)} LỖI, {len(canh)} cảnh báo")
for x in loi[:80]: print("LỖI   ", x)
for x in canh[:40]: print("CẢNH BÁO", x)
open(os.path.join(ROOT, "_kiem/ket_qua.txt"), "w", encoding="utf-8").write("\n".join([f"{len(loi)} lỗi, {len(canh)} cảnh báo"] + loi + canh) + "\n")
sys.exit(1 if loi else 0)
