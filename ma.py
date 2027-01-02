# Tạo trang từng mã cổ phiếu /ma/<MÃ>.html (dữ liệu thật trong data/*.bin) + /ma/index.html + bổ sung sitemap.xml
# Chạy sau hoc.py mỗi ngày (GitHub Actions). Không đưa điểm mua/bán.
import os, re, json, html, datetime
ZBOX = '<div style="margin:20px 0;padding:14px 16px;border-radius:12px;background:#0068ff12;border:1px solid #0068ff55"><b>💬 Nhận cảnh báo khi {s} công bố BCTC, bảng tổng hợp BCTC quý mới nhất và nhận định thị trường mỗi ngày</b><br><a href="https://zalo.me/g/jbnbiq994" target="_blank" rel="noopener" style="display:inline-block;margin-top:8px;background:#0068ff;color:#fff;padding:9px 16px;border-radius:999px;font-weight:700;text-decoration:none">Tham gia nhóm Zalo cộng đồng (miễn phí)</a></div>'
import hncodec, soi3
B = "https://chungkhoanhuynguyen.com"
YT = "https://www.youtube.com/@chungkhoanhuynguyen"
ROOT = os.path.dirname(os.path.abspath(__file__))
D = lambda p: hncodec.load(os.path.join(ROOT, p))
e = lambda s: html.escape(str(s if s is not None else ""), quote=True)
src = open(os.path.join(ROOT, "hoc.py"), encoding="utf-8").read()
CSS = re.search(r'CSS = """(.*?)"""', src, re.S).group(1)
TDB = (".tdb{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;margin:0 0 14px}.tdb a{font-size:15px;display:inline-flex;align-items:center;min-height:44px}.tdb button{min-height:44px;padding:0 16px;border:1px solid var(--gold);border-radius:10px;background:transparent;color:inherit;font-weight:700;font-size:15px;font-family:inherit;cursor:pointer;transition:transform .12s ease-out}"
       ".tdb button:hover{background:rgba(214,170,88,.16)}.tdb button:active{transform:scale(.97)}.tdb [aria-pressed=true]{background:rgba(214,170,88,.2)}")   # C4: nút Theo dõi mã, /theo-doi.js
EXN = {"H": "HOSE", "X": "HNX", "U": "UPCoM"}
now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) + datetime.timedelta(hours=7)
today = now.strftime("%Y-%m-%d")
# (28/12) lastmod thật: chỉ đổi ngày khi nội dung trang đổi (bỏ qua ngày giờ in trên trang). Trước đây mọi trang bị ghi "hôm nay" mỗi lượt nên Google khó tin ngày cập nhật.
import hashlib
_LMP = os.path.join(ROOT, "_hoc/lastmod.json")
try: _LM0 = json.load(open(_LMP, encoding="utf-8"))
except Exception: _LM0 = {}
LM = {}
def ghi(fn, t):
    k = "/" + fn.replace("index.html", "")
    n = re.sub(r"\d{4}-\d\d-\d\d|\d{1,2}/\d{1,2}/\d{4}|\d{1,2}:\d\d", "", t)
    h = hashlib.md5(n.encode()).hexdigest()[:12]; o = _LM0.get(k)
    d = o[1] if o and o[0] == h and o[1] <= today else today
    LM[k] = [h, d]
    open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(t.replace(f'"dateModified": "{today}"', f'"dateModified": "{d}"'))

def nf(x, d=2):
    if x is None: return "–"
    s = f"{abs(x):,.{d}f}".replace(",", "#").replace(".", ",").replace("#", ".")
    return ("−" if x < 0 else "") + s
def pc(x): return "–" if x is None else ("+" if x >= 0 else "−") + nf(abs(x), 1) + "%"
def dmy(d): y, m, dd = d.split("-"); return f"{int(dd)}/{int(m)}/{y}"

S = {x[0]: x for x in D("data/c/syms.bin")["s"]}
import datetime as _dt
if (_dt.datetime.now(_dt.timezone.utc) + _dt.timedelta(hours=7)).strftime("%Y-%m-%d") >= "2026-12-28":  # cổ phiếu HNX giao dịch tại HOSE
    for _x in S.values():
        if _x[1] == "X": _x[1] = "H"
SAN3 = "HOSE, HNX, UPCoM" if any(_x[1] == "X" for _x in S.values()) else "HOSE, UPCoM"
fv = D("data/fund.bin"); fv = fv.get("v", fv); FL = fv["f"]
FD = {k: dict(zip(FL, a)) for k, a in fv["d"].items()}
KQ = {}
for x in (D("data/kqkd.bin") or {}).get("items", []):
    KQ.setdefault(x["s"], x)
try:
    NX = D("data/nx.bin") or {}
    NX = NX.get("v", NX) if isinstance(NX, dict) and "v" in NX and isinstance(NX["v"], dict) else NX
except Exception:
    NX = {}
big = [r for r in FD.values() if (r.get("mc") or 0) >= 1000 and (r.get("v10") or 0) >= 50000]
def med(k, pos=True):
    a = sorted(r[k] for r in big if r.get(k) is not None and (r[k] > 0 or not pos))
    return a[len(a) // 2] if a else None
MED = {"pe": med("pe"), "pb": med("pb"), "roe": med("roe", False), "dy": med("dy")}

_RECENT = (hncodec.load(os.path.join(ROOT, "data/c/recent.bin"), None) or {}).get("b") or {}
def bars(sym):
    p = os.path.join(ROOT, "data/c", sym + ".bin")
    if not os.path.exists(p): return []
    j = hncodec.load(p); d = datetime.date.fromisoformat(j["d0"]); out = []
    for g, o, h, l, c, v in zip(j["g"], j["o"], j["h"], j["l"], j["c"], j["v"]):
        d += datetime.timedelta(g); out.append((d.isoformat(), o / 100, h / 100, l / 100, c / 100, v))
    last = out[-1][0] if out else ""
    for r in _RECENT.get(sym, []):  # nối các phiên mới (data/c/recent.bin) vào sau dữ liệu gốc
        if r[0] > last: out.append((r[0], r[1] / 100, r[2] / 100, r[3] / 100, r[4] / 100, r[5] if len(r) > 5 else 0)); last = r[0]
    return out
def ma(c, n): return sum(c[-n:]) / n if len(c) >= n else None
def rsi(c, p=14):
    if len(c) <= p: return None
    g = l = 0.0
    for i in range(1, p + 1):
        d = c[i] - c[i - 1]; g += max(d, 0); l += max(-d, 0)
    g /= p; l /= p
    for i in range(p + 1, len(c)):
        d = c[i] - c[i - 1]; g = (g * (p - 1) + max(d, 0)) / p; l = (l * (p - 1) + max(-d, 0)) / p
    return 100 - 100 / (1 + g / l) if l else 100.0
def chg(c, k): return (c[-1] / c[-1 - k] - 1) * 100 if len(c) > k and c[-1 - k] else None

# Ngành từng mã: data/sec.bin (mw.py ghi mỗi 15 phút); thiếu thì dùng danh sách nhóm trong mw.py + bản đồ nhiệt
_mw = open(os.path.join(ROOT, "mw.py"), encoding="utf-8").read()
SECM = {}
for _nm, _var in (("Ngân hàng", "BANK"), ("Chứng khoán", "CK"), ("Bất động sản", "BDS"), ("Bảo hiểm", "BH")):
    _m = re.search(_var + r' = set\("([^"]+)"', _mw)
    if _m: SECM.update({t: _nm for t in _m.group(1).split()})
try:
    for _r in (D("data/mw.bin") or {}).get("heat", []): SECM.setdefault(_r[0], _r[3])
except Exception: pass
try: SECM.update((D("data/sec.bin") or {}).get("m", {}))
except Exception: pass
def _co_bctc(s):  # B3 (huong_seo_0312): mã thanh khoản thấp vẫn có trang nếu có BCTC thật (đủ nội dung, không phải trang mỏng)
    p = os.path.join(ROOT, "data/bctc/%s.bin" % s)
    if not os.path.exists(p): return False
    try: return bool((hncodec.load(p) or {}).get("q", {}).get("d"))
    except Exception: return False
SYMS = sorted(s for s, x in S.items() if x[1] in EXN and s in FD and os.path.exists(os.path.join(ROOT, "data/c", s + ".bin")) and ((FD[s].get("v10") or 0) >= 20000 or _co_bctc(s)))
SYMS = [s for s in SYMS if len(bars(s)) >= 30]  # NV2 14/11: bỏ mã mới niêm yết <30 phiên (vd DVV) để không sinh link /ma/ tới trang chưa có

def og(url):  # D4 (Web 26/12): ảnh chia sẻ riêng cho từng mã, từng công cụ (img/og/…, tạo bằng _kiem/anh_og.py); chưa có thì dùng ảnh chung
    f = "img/og/" + (url[len(B) + 1:].replace("/", "-").removesuffix(".html").rstrip("-") or "trang-chu") + ".png"
    return B + "/" + (f if os.path.exists(os.path.join(ROOT, f)) else "img/og.png")
def head(title, desc, url, ld):
    return f"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; connect-src 'self' https://bgapidatafeed.vps.com.vn https://eu.i.posthog.com https://eu-assets.i.posthog.com; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data:; object-src 'none'; base-uri 'self'; form-action 'none'; upgrade-insecure-requests"><meta name="referrer" content="strict-origin-when-cross-origin">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{og(url)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="vi_VN"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/fav-32.png"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;800&family=Playfair+Display:wght@800;900&display=swap">
<style>{CSS}{TDB}.mt{{width:100%;border-collapse:collapse;font-size:15px;margin:8px 0 18px}}.mt td,.mt th{{border-bottom:1px solid var(--line);padding:8px 6px;text-align:left}}.mt th{{font-weight:700}}.mt th[scope=row]{{font-weight:400}}.mt td.r,.mt th.r{{text-align:right;font-variant-numeric:tabular-nums}}.mt td.n{{color:var(--mute);font-size:13px;text-align:right}}.up{{color:#087a40}}.dn{{color:#c0392b}}.az{{columns:4 120px;font-size:15px;line-height:1.9}}.az a{{text-decoration:none}}.tag{{display:inline-block;font-size:12px;font-weight:700;border-radius:6px;padding:2px 8px;background:#f1eef6}}{soi3.CSS}</style><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>
<header class="top"><div class="in"><a class="brand" href="/">HUY NGUYỄN<span class="bx"> <b>·</b> CHỨNG KHOÁN</span></a><nav class="nav"><a href="/#timnhanh">🔎 Tìm</a><a href="/mo-tai-khoan-chung-khoan.html">Mở TK</a><a href="/ma/">Mã CP</a><a href="/f0/">F0</a><a href="/hoc/">Bài học</a></nav></div></header>"""
FOOT = """<footer>© Chứng Khoán Huy Nguyễn · <a href="/">chungkhoanhuynguyen.com</a><br>Thông tin tổng hợp từ dữ liệu thị trường và báo cáo tài chính, tham khảo, không phải khuyến nghị mua bán.<br><a href="/gioi-thieu.html">Giới thiệu</a> · <a href="/tac-gia-huy-nguyen.html">Tác giả</a> · <a href="/lien-he.html">Liên hệ</a> · <a href="/chinh-sach-bao-mat.html">Chính sách bảo mật</a> · <a href="/dich-vu-kenh-youtube.html">Dịch vụ kênh YouTube</a></footer></body></html>"""

os.makedirs(os.path.join(ROOT, "ma"), exist_ok=True)
keep = set(); made = []; N3 = []
def _bf(rows, *keys):
    for k in keys:
        for r in rows:
            if r[0].lower().startswith(k): return r[2]
    return None
def _ql(d): return "Q%d/%s" % ((int(d[5:7]) - 1) // 3 + 1, d[:4])
def _nt(v): return "–" if v is None else (("−" if v < 0 else "") + f"{abs(v):,.0f}".replace(",", "."))
def bctc_tinh(s, B):
    """Bảng BCTC chính dạng HTML tĩnh (Google đọc được) + câu tóm tắt + FAQ."""
    q = B["q"]; d = q["d"][:5]; bs, is_, cf = q.get("bs", []), q.get("is", []), q.get("cf", [])
    bank = B["f"] == "bank"
    R = [("Tổng tài sản", _bf(bs, "tổng cộng tài sản", "tổng tài sản")), ("Vốn chủ sở hữu", _bf(bs, "vốn chủ sở hữu")),
         ("Nợ phải trả", _bf(bs, "tổng nợ phải trả", "nợ phải trả"))]
    if bank: R += [("Cho vay khách hàng", _bf(bs, "cho vay khách hàng")), ("Tiền gửi của khách hàng", _bf(bs, "tiền gửi của khách hàng")),
                   ("Thu nhập lãi thuần", _bf(is_, "thu nhập lãi thuần")), ("Tổng thu nhập hoạt động", _bf(is_, "tổng thu nhập hoạt động")),
                   ("Chi phí dự phòng rủi ro tín dụng", _bf(is_, "chi phí dự phòng rủi ro tín dụng"))]
    else: R += [("Doanh thu thuần", _bf(is_, "doanh thu thuần", "cộng doanh thu hoạt động", "doanh thu hoạt động")), ("Lợi nhuận gộp", _bf(is_, "lợi nhuận gộp"))]
    ln = _bf(is_, "lợi nhuận sau thuế của công ty mẹ", "lợi nhuận sau thuế của cổ đông", "lợi nhuận sau thuế thu nhập doanh nghiệp")
    R += [("Lợi nhuận sau thuế công ty mẹ", ln), ("Lưu chuyển tiền thuần từ hoạt động kinh doanh", _bf(cf, "lưu chuyển tiền thuần từ hoạt động kinh doanh", "lưu chuyển tiền thuần từ các hoạt động sản xuất", "lưu chuyển tiền thuần từ hoạt động sản xuất"))]
    R = [(a, v) for a, v in R if v]
    if not R: return "", [], None
    t = ("<div style='overflow-x:auto;max-width:100%'><table class='mt'><tr><td><b>Chỉ tiêu (tỷ đồng)</b></td>" + "".join(f"<td class='r'><b>{_ql(x)}</b></td>" for x in d) + "</tr>" +
         "".join(f"<tr><td>{a}</td>" + "".join(f"<td class='r'>{_nt(v[i] if i < len(v) else None)}</td>" for i in range(len(d))) + "</tr>" for a, v in R) + "</table></div>")
    sm, faq, ql = "", [], _ql(d[0])
    if ln and ln[0] is not None:
        yoy = (ln[0] / ln[4] - 1) * 100 if len(ln) > 4 and ln[4] and ln[4] > 0 else None
        ys = "" if yoy is None else f", {'tăng' if yoy >= 0 else 'giảm'} {abs(yoy):.1f}% so với cùng kỳ".replace(".", ",")
        ta = R[0][1][0] if R[0][0] == "Tổng tài sản" else None
        sm = f"Theo báo cáo tài chính hợp nhất {ql}, {s} lãi sau thuế công ty mẹ {_nt(ln[0])} tỷ đồng{ys}" + (f"; tổng tài sản {_nt(ta)} tỷ đồng" if ta else "") + "."
        faq = [(f"Lợi nhuận {ql} của {s} là bao nhiêu?", sm), (f"Xem báo cáo tài chính {s} ở đâu?", f"Trang này có đủ cân đối kế toán, kết quả kinh doanh, lưu chuyển tiền tệ và chỉ số tài chính của {s} theo 8 quý và 5 năm, tải được về Excel.")]
    return f"<p>{sm}</p>{t}", faq, ql

def bctc_nam(s, B):
    """Web 10/12 (làm dày /ma/): bảng 5 năm tĩnh + câu tóm tắt riêng từng mã, số từ BCTC năm đã công bố."""
    y = B.get("y") or {}; d = (y.get("d") or [])[:5]
    if len(d) < 3: return ""
    bs, is_, cf = y.get("bs", []), y.get("is", []), y.get("cf", [])
    bank = B.get("f") == "bank"
    dt = _bf(is_, "thu nhập lãi thuần") if bank else _bf(is_, "doanh thu thuần", "cộng doanh thu hoạt động", "doanh thu hoạt động")
    ln = _bf(is_, "lợi nhuận sau thuế của công ty mẹ", "lợi nhuận sau thuế của cổ đông", "lợi nhuận sau thuế thu nhập doanh nghiệp")
    vc = _bf(bs, "vốn chủ sở hữu"); lg = None if bank else _bf(is_, "lợi nhuận gộp")
    ck = _bf(cf, "lưu chuyển tiền thuần từ hoạt động kinh doanh", "lưu chuyển tiền thuần từ các hoạt động sản xuất", "lưu chuyển tiền thuần từ hoạt động sản xuất")
    if not ln or not any(v is not None for v in ln[:len(d)]): return ""
    g = lambda v, i: v[i] if v and i < len(v) else None
    roe = [(g(ln, i) / g(vc, i) * 100) if g(ln, i) is not None and g(vc, i) else None for i in range(len(d))]
    bg = [(g(lg, i) / g(dt, i) * 100) if g(lg, i) is not None and g(dt, i) else None for i in range(len(d))] if lg and dt else None
    R = [("Thu nhập lãi thuần" if bank else "Doanh thu thuần", dt and [_nt(g(dt, i)) for i in range(len(d))]),
         ("Lợi nhuận sau thuế công ty mẹ", [_nt(g(ln, i)) for i in range(len(d))]),
         ("Biên lợi nhuận gộp", bg and [("–" if v is None else f"{v:.1f}%".replace(".", ",")) for v in bg]),
         ("Vốn chủ sở hữu cuối năm", vc and [_nt(g(vc, i)) for i in range(len(d))]),
         ("ROE (lãi ÷ vốn chủ cuối năm)", [("–" if v is None else f"{v:.1f}%".replace(".", ",")) for v in roe]),
         ("Dòng tiền kinh doanh", ck and [_nt(g(ck, i)) for i in range(len(d))])]
    R = [(a, v) for a, v in R if v]
    nm = [x[:4] for x in d]
    t = ("<div style='overflow-x:auto;max-width:100%'><table class='mt'><tr><td><b>Tỷ đồng</b></td>" + "".join(f"<td class='r'><b>{x}</b></td>" for x in nm) + "</tr>" +
         "".join(f"<tr><td>{a}</td>" + "".join(f"<td class='r'>{z}</td>" for z in v) + "</tr>" for a, v in R) + "</table></div>")
    L = [(nm[i], ln[i]) for i in range(len(d)) if i < len(ln) and ln[i] is not None]
    cau = []
    if len(L) >= 3:
        hi = max(L, key=lambda z: z[1]); lo = min(L, key=lambda z: z[1])
        cau.append(f"Trong {len(L)} năm {L[-1][0]}–{L[0][0]}, {s} lãi cao nhất năm {hi[0]} ({_nt(hi[1])} tỷ) và thấp nhất năm {lo[0]} ({_nt(lo[1])} tỷ).")
        if L[-1][1] > 0 and L[0][1] > 0:
            cg = (L[0][1] / L[-1][1]) ** (1 / (len(L) - 1)) - 1
            cau.append(f"Lợi nhuận năm {L[0][0]} bằng {str(round(L[0][1] / L[-1][1], 2)).replace('.', ',')} lần năm {L[-1][0]}, bình quân {'tăng' if cg >= 0 else 'giảm'} {str(round(abs(cg) * 100, 1)).replace('.', ',')}% mỗi năm.")
        am = [n for n, v in L if v < 0]
        if am: cau.append(f"Có {len(am)} năm lỗ: {', '.join(sorted(am))}.")
    if ck and ln:
        lech = [nm[i] for i in range(len(d)) if g(ck, i) is not None and g(ln, i) is not None and g(ln, i) > 0 and g(ck, i) < 0]
        if lech: cau.append(f"Năm {', '.join(sorted(lech))} có lãi nhưng dòng tiền kinh doanh âm: lãi chưa thành tiền về, cần xem khoản phải thu và tồn kho.")
    return f"<h2>{e(s)} qua {len(d)} năm ({nm[-1]}–{nm[0]})</h2><p>{' '.join(e(c) for c in cau)}</p>{t}<p class='meta'>Nguồn: báo cáo tài chính năm hợp nhất đã công bố. ROE tính trên vốn chủ cuối năm nên có thể lệch nhẹ so với ROE trung bình.</p>"

def gia_nam(s, b):
    """Diễn biến giá theo năm + mức sụt lớn nhất, từ giá đóng cửa điều chỉnh."""
    Y = {}
    for q in b:
        if q[4] > 0: Y.setdefault(q[0][:4], []).append(q)
    rows = []; prev = None
    for yy in sorted(Y):
        z = Y[yy]
        if prev is not None and len(z) >= 20:
            ch = (z[-1][4] / prev - 1) * 100
            hi = max(z, key=lambda q: q[4]); lo = min(z, key=lambda q: q[4])
            rows.append((yy + ("" if z[-1][0][5:7] == "12" and int(z[-1][0][8:]) > 20 else f" (tới {dmy(z[-1][0])})"), nf(z[-1][4]), pc(ch), f"{nf(hi[4])} / {nf(lo[4])}"))
        prev = z[-1][4]
    if len(rows) < 2: return ""
    pk = b[0]; dd = 0; dpk = dlo = None
    for q in b:
        if q[4] <= 0: continue
        if q[4] > pk[4]: pk = q
        r = q[4] / pk[4] - 1
        if r < dd: dd, dpk, dlo = r, pk, q
    sd = f" Mức sụt lớn nhất trong giai đoạn: {pc(dd * 100)}, từ {nf(dpk[4])} ({dmy(dpk[0])}) xuống {nf(dlo[4])} ({dmy(dlo[0])}). Người mua ở đỉnh đó cần lãi khoảng {pc((1 / (1 + dd) - 1) * 100)} để hòa vốn." if dpk else ""
    return (f"<h2>Giá {e(s)} theo từng năm</h2><p>Giá đóng cửa điều chỉnh, nghìn đồng, từ {dmy(b[0][0])}.{e(sd)}</p><div style='overflow-x:auto'><table class='mt'><tr><td><b>Năm</b></td><td class='r'><b>Đóng cửa</b></td><td class='r'><b>Thay đổi</b></td><td class='r'><b>Cao / thấp</b></td></tr>" +
            "".join(f"<tr><td>{a}</td><td class='r'>{c}</td><td class='r'>{d}</td><td class='r'>{f}</td></tr>" for a, c, d, f in rows) + "</table></div>")

# Web 10/12 (SEO: trang /ma/ khác biệt + liên kết nội bộ): gom bài /hoc/ và /f0/ thật sự nói về từng mã (mã ở tiêu đề hoặc ≥2 lần trong thân bài)
import glob as _g0, collections as _c0
_LQ = _c0.defaultdict(list); _BO = {"HCM", "VND", "NAV", "VPS", "DMX", "BMI", "CCC", "ABS", "SGN", "VIP", "AAA"}
_SY = set(SYMS); _WD = "A-Za-z0-9À-ỹĐđ"; _RX = re.compile(r"(?<![%s])([A-Z0-9]{3})(?![%s])" % (_WD, _WD))
for _p in sorted(_g0.glob(os.path.join(ROOT, "hoc", "*.html")) + _g0.glob(os.path.join(ROOT, "f0", "*.html"))):
    if _p.endswith("index.html"): continue
    _t = open(_p, encoding="utf-8", errors="ignore").read()
    if "noindex" in _t[:6000] or 'rel="canonical"' not in _t: continue
    _rel = "/" + os.path.relpath(_p, ROOT).replace(os.sep, "/")
    _cm = re.search(r'rel="canonical" href="https://chungkhoanhuynguyen\.com([^"]+)"', _t)
    if not _cm or _cm.group(1) != _rel: continue  # bỏ trang phụ đã gộp (canonical về trang khác)
    _i = _t.find("<h1"); _h1 = re.search(r"<h1[^>]*>(.*?)</h1>", _t, re.S)
    if _i < 0 or not _h1: continue
    _j = min([k for k in (_t.find(x, _i) for x in ('<div class="pn"', "<section", '<div class="cta"', "<h2>Đọc tiếp", "<h2>Xem thêm", '<div class="mk"', "<footer")) if k > 0] or [len(_t)])
    _tt = html.unescape(re.sub(r"<[^>]+>", " ", _h1.group(1))).strip(); _bd = html.unescape(re.sub(r"<[^>]+>", " ", _t[_i:_j]))
    _ti = set(_RX.findall(_tt))
    for _m, _n in _c0.Counter(_RX.findall(_bd)).items():
        if _m in _SY and _m not in _BO and (_m in _ti or _n >= 2): _LQ[_m].append((_m in _ti, _n, _rel, _tt, _rel.startswith("/hoc/")))
for _m in _LQ: _LQ[_m].sort(key=lambda z: (-z[0], -z[1], z[2]))

for s in SYMS:
    x = S[s]; r = FD[s]; name = x[2] if x[2] and x[2] != s else s; ex = EXN[x[1]]
    b = bars(s)
    if len(b) < 30: continue
    c = [q[4] for q in b if q[4] > 0]; p = c[-1]; last = b[-1][0]
    y = b[-250:]; hi = max(q[2] for q in y); lo = min(q[3] for q in y if q[3] > 0)
    m20, m50, m200 = ma(c, 20), ma(c, 50), ma(c, 200); R = rsi(c)
    ms = [m for m in (m20, m50, m200) if m]; ab = sum(1 for m in ms if p > m)
    tr = "xu hướng tăng" if ab == len(ms) else "xu hướng giảm" if ab == 0 else "trạng thái giằng co"
    w, mo, yr = chg(c, 5), chg(c, 21), chg(c, 250)
    pe, pb, roe, dy = r.get("pe"), r.get("pb"), r.get("roe"), r.get("dy")
    def cmp(v, m, lowword="thấp hơn", highword="cao hơn"):
        if v is None or m is None or v <= 0: return ""
        return f"{highword if v > m else lowword} trung vị thị trường ({nf(m, 1)})"
    k = KQ.get(s); nx = NX.get(s) if isinstance(NX, dict) else None
    url = f"{B}/ma/{s}.html"
    nm2 = f" ({name})" if name != s else ""
    BT = hncodec.load(os.path.join(ROOT, "data/bctc/%s.bin" % s)) if os.path.exists(os.path.join(ROOT, "data/bctc/%s.bin" % s)) else None
    bhtml, bfaq, bql = bctc_tinh(s, BT) if BT and BT.get("q", {}).get("d") else ("", [], None)
    # Tiêu đề '<MÃ> – <tên DN>: kết quả kinh doanh, ROE, P/B mới nhất' (seo_tang_toc_0412), chọn bản dài nhất còn ≤70 ký tự kể cả đuôi thương hiệu
    _tc = ([f"{s} – {name}: kết quả kinh doanh, ROE, P/B mới nhất", f"{s} – {name}: BCTC {bql}, ROE, P/B" if bql else f"{s} – {name}: giá, ROE, P/B mới nhất", f"{s} – {name}: BCTC, ROE, P/B"] if name != s else []) + \
          ([f"Cổ phiếu {s}: kết quả kinh doanh, ROE, P/B mới nhất", f"Cổ phiếu {s}: BCTC {bql}, ROE, P/B mới nhất"] if bql else [f"Cổ phiếu {s}: giá hôm nay, ROE, P/B, lợi nhuận"])
    title = next((t for t in _tc if len(t) + 24 <= 70), _tc[-1])
    desc = f"Cổ phiếu {s} hôm nay {nf(p)} nghìn đồng ({dmy(last)}), {pc(yr)} 1 năm. P/E {nf(pe,1)}, P/B {nf(pb,2)}, ROE {nf(roe,1)}%. Định giá {s}, lợi nhuận, xu hướng."
    if bql: desc = (f"Báo cáo tài chính {s} {bql}: cân đối kế toán, KQKD, lưu chuyển tiền tệ 8 quý. " + desc)[:158]
    intro = (f"Cổ phiếu <b>{e(s)}</b>" + (f" của {e(name)}" if name != s else "") + f" niêm yết trên sàn {ex}. Phiên {dmy(last)}, {e(s)} đóng cửa ở <b>{nf(p)}</b> nghìn đồng, "
             f"<span class='{'up' if (w or 0)>=0 else 'dn'}'>{pc(w)}</span> trong 1 tuần và <span class='{'up' if (yr or 0)>=0 else 'dn'}'>{pc(yr)}</span> trong 1 năm. "
             f"Giá đang ở {tr} (trên {ab}/{len(ms)} đường trung bình MA20, MA50, MA200).")
    val = []
    if pe and pe > 0: val.append(f"P/E {nf(pe,1)} lần, {cmp(pe, MED['pe'])}")
    if pb and pb > 0: val.append(f"P/B {nf(pb,2)} lần, {cmp(pb, MED['pb'])}")
    if roe is not None: val.append(f"ROE {nf(roe,1)}%, {cmp(roe, MED['roe'])}")
    rows = [("Giá đóng cửa", nf(p), dmy(last)), ("Thay đổi 1 tuần / 1 tháng", f"{pc(w)} / {pc(mo)}", ""), ("Thay đổi 1 năm", pc(yr), ""),
            ("Cao nhất / thấp nhất 52 tuần", f"{nf(hi)} / {nf(lo)}", f"cách đỉnh {pc((p/hi-1)*100)}"),
            ("MA20 / MA50 / MA200", f"{nf(m20)} / {nf(m50)} / {nf(m200)}", tr), ("RSI 14", nf(R, 0), "vùng nóng" if R and R >= 70 else "vùng lạnh" if R and R <= 30 else "trung tính"),
            ("P/E", nf(pe, 1), cmp(pe, MED["pe"])), ("P/B", nf(pb, 2), cmp(pb, MED["pb"])), ("ROE", nf(roe, 1) + "%", cmp(roe, MED["roe"])),
            ("ROA", nf(r.get("roa"), 1) + "%", ""), ("EPS (đồng)", nf(r.get("eps"), 0), ""), ("Giá trị sổ sách/cp (đồng)", nf(r.get("bvps"), 0), ""),
            ("Tỷ suất cổ tức", nf(dy, 1) + "%", ""), ("Vốn hóa (tỷ đồng)", nf(r.get("mc"), 0), ""), ("Khối ngoại sở hữu", nf(r.get("fo"), 1) + "%", ""), ("Beta", nf(r.get("beta"), 2), "")]
    faq = [(f"Giá cổ phiếu {s} hôm nay là bao nhiêu?", f"Phiên {dmy(last)}, {s} đóng cửa ở {nf(p)} nghìn đồng/cổ phiếu ({pc(w)} trong 1 tuần). Giá cập nhật hằng ngày trên trang này và bảng giá chungkhoanhuynguyen.com."),
           (f"P/E của {s} là bao nhiêu?", f"P/E hiện khoảng {nf(pe,1)} lần" + (f", {cmp(pe, MED['pe'])}." if pe and pe > 0 else ".") + " P/E cần so cùng ngành và chất lượng lợi nhuận."),
           (f"{s} có trả cổ tức không?", f"Tỷ suất cổ tức gần đây khoảng {nf(dy,1)}%." if dy else f"Chưa ghi nhận cổ tức tiền mặt gần đây của {s} trong dữ liệu."),
           (f"Có nên mua cổ phiếu {s} không?", f"Tuỳ giá vốn, số vốn và mức chịu rủi ro của từng người. Cách nhanh nhất: gửi mã {s} cho Huy Nguyễn qua Zalo để được soi miễn phí 3 dòng báo cáo tài chính (lỗ luỹ kế, lãi vay, dòng tiền kinh doanh) và trao đổi 1:1 trước khi quyết định. Gửi mã tại chungkhoanhuynguyen.com/soi-ma-mien-phi.html#{s}.")]
    faq = bfaq + faq
    # NV2 26/11 (seo_uu_tien_2611): từ khoá dài ít đối thủ từ thẻ Soi 3 dòng → hỏi đáp riêng từng mã + dẫn trang trụ
    _s3 = soi3.tinh(s, BT) if BT else None
    if _s3:
        _q3 = {"Lỗ lũy kế so với vốn góp": f"{s} có lỗ lũy kế không?", "Lãi vay so với lợi nhuận trước lãi vay và thuế": f"Lãi vay {s} chiếm bao nhiêu lợi nhuận?", "Dòng tiền từ hoạt động kinh doanh": f"Dòng tiền kinh doanh {s} âm hay dương?"}
        faq = [(_q3[r3["ten"]], (f"{r3['so']} ({r3['ky']}). " if r3.get("so") and r3["so"] != "–" else "") + r3["cau"]) for r3 in _s3["rows"] if r3["ten"] in _q3 and r3.get("den") not in ("xam", "na")] + faq
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": B + "/"},
            {"@type": "ListItem", "position": 2, "name": "Mã cổ phiếu", "item": B + "/ma/"}, {"@type": "ListItem", "position": 3, "name": f"Cổ phiếu {s}", "item": url}]},
        {"@type": "WebPage", "name": title, "description": desc, "url": url, "inLanguage": "vi", "dateModified": today,
         "about": {"@type": "Corporation", "name": name, "tickerSymbol": f"{ex}:{s}"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    # Giá phiên gần nhất hiện sẵn (không chờ JS): tiêu điểm 3 giây + không xô lệch bố cục khi rtma.js điền giá trực tiếp (web_cham_10_tieu_chi_0512)
    _d1 = c[-1] - c[-2] if len(c) > 1 else 0; _p1 = _d1 / c[-2] * 100 if len(c) > 1 and c[-2] else 0; _cl = "" if abs(_d1) < .005 else ("up" if _d1 > 0 else "dn")
    _px0 = f'Phiên {dmy(last)}: <b class="{_cl}">{nf(p)}</b> <span class="{_cl}">{"+" if _d1 > 0 else "−" if _d1 < 0 else ""}{nf(abs(_d1))} ({"+" if _d1 > 0 else "−" if _d1 < 0 else ""}{nf(abs(_p1))}%)</span> · 1 năm <span class="{'up' if (yr or 0) >= 0 else 'dn'}">{pc(yr)}</span>'
    P = [head(title + " | Chứng Khoán Huy Nguyễn", desc, url, ld), "<main><article>",
         f'<div class="bc"><a href="/">Trang chủ</a> › <a href="/ma/">Mã cổ phiếu</a> › {e(s)}</div>',
         f'<h1>Cổ phiếu {e(s)}' + (f' – {e(name)}' if name != s else '') + f'</h1><div class="meta">Sàn {ex} · cập nhật {dmy(last)} · giá điều chỉnh, nghìn đồng</div>'+f'<div id="rtpx" data-s="{e(s)}" style="margin:8px 0 14px;padding:10px 14px;border:1px solid var(--line);border-left:4px solid var(--gold);border-radius:10px;font-size:16px;background:var(--panel)">{_px0}</div><p class="tdb"><button type="button" data-td="{e(s)}" aria-pressed="false">☆ Theo dõi {e(s)}</button> <a href="/soi-ma-mien-phi.html#td">Mã của tôi</a></p><script src="/rtma.js" defer></script><script src="/theo-doi.js" defer></script>',
         f"<p>{intro}</p>"]
    if _s3: P.append(soi3.the_html(_s3) + '<p class="s3k" style="font-size:14px">Đọc thêm 3 dòng được soi: <a href="/f0/lo-luy-ke-la-gi.html">lỗ lũy kế là gì</a> · <a href="/f0/dong-tien-kinh-doanh-la-gi.html">dòng tiền kinh doanh âm là gì</a> · <a href="/f0/chi-phi-lai-vay-la-gi.html">lãi vay ăn bao nhiêu lợi nhuận</a></p>'); N3.append(s)
    else: P.append(f'<section class="s3" id="soi3" aria-label="Gửi mã {e(s)} để soi"><h2>Soi báo cáo tài chính {e(s)}</h2><p class="s3k">Mã này chưa đủ dữ liệu để chấm đèn Soi 3 dòng tự động.</p>'
                  f'<p class="s3g">Cần xem kỹ? <button type="button" data-soima="{e(s)}">Gửi mã này để em soi cùng</button> <span class="s3t" aria-live="polite"></span></p></section>')  # A2 26/11: mọi trang mã đều có ô gửi mã
    if val: P.append("<p>Về định giá: " + "; ".join(e(v) for v in val) + ".</p>")
    P.append("<h2>Chỉ số chính của " + e(s) + "</h2><table class='mt'>" + "".join(f"<tr><td>{e(a)}</td><td class='r'><b>{e(bv)}</b></td><td class='n'>{e(cv)}</td></tr>" for a, bv, cv in rows) + "</table>")
    if k and k.get("h"):
        H = k["h"]; mx = max([abs(z[1]) for z in H] + [1e-9]); W0 = 640; bw = W0 / len(H)
        svg = [f'<svg viewBox="0 0 {W0} 230" role="img" aria-label="Lợi nhuận sau thuế {e(s)} theo quý" style="width:100%;height:auto;max-width:720px">']
        base = 170
        for j, (tgq, lnv, rvv) in enumerate(H):
            hgt = abs(lnv) / mx * 140; x0 = j * bw + bw * 0.18; col = "#0a8a4a" if lnv >= 0 else "#c0392b"
            y0 = base - hgt if lnv >= 0 else base
            svg.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{bw*0.64:.1f}" height="{max(hgt,1):.1f}" rx="3" fill="{col}"/>')
            svg.append(f'<text x="{x0+bw*0.32:.1f}" y="{(y0-4 if lnv>=0 else y0+hgt+12):.1f}" font-size="11" text-anchor="middle" fill="#444">{nf(lnv,0)}</text>')
            svg.append(f'<text x="{x0+bw*0.32:.1f}" y="222" font-size="11" text-anchor="middle" fill="#666">{e(tgq)}</text>')
        svg.append(f'<line x1="0" y1="{base}" x2="{W0}" y2="{base}" stroke="#ccc"/></svg>')
        P.append(f"<h2>Lợi nhuận sau thuế {e(s)} {len(H)} quý gần nhất (tỷ đồng)</h2>" + "".join(svg))
        if any(z[2] for z in H):
            lab2 = "Thu nhập lãi thuần" if k.get("form") == "bank" else "Doanh thu thuần"
            P.append(f"<table class='mt'><tr><td><b>Quý</b></td><td class='r'><b>{lab2}</b></td><td class='r'><b>LNST</b></td></tr>" + "".join(f"<tr><td>{e(t1)}</td><td class='r'>{nf(r1,0)}</td><td class='r'>{nf(l1,0)}</td></tr>" for t1, l1, r1 in reversed(H[-8:])) + "</table>")
    if k:
        lab = {"pos": "Tích cực", "mid": "Trung tính", "neg": "Tiêu cực"}.get(k.get("v"), "")
        P.append(f"<h2>Kết quả kinh doanh {e(k.get('q',''))}</h2><p><span class='tag'>{e(lab)}</span></p><ul>" + "".join(f"<li>{e(i)}</li>" for i in k.get("info", [])) + "</ul>")
        if k.get("good"): P.append("<h3>Điểm cộng</h3><ul>" + "".join(f"<li>{e(i)}</li>" for i in k["good"]) + "</ul>")
        if k.get("bad"): P.append("<h3>Điểm cần lưu ý</h3><ul>" + "".join(f"<li>{e(i)}</li>" for i in k["bad"]) + "</ul>")
    if os.path.exists(os.path.join(ROOT, "data/bctc/%s.bin" % s)):
        _ng = SECM.get(s); _pe = ",".join(sorted([t for t in SYMS if _ng and SECM.get(t) == _ng and os.path.exists(os.path.join(ROOT, "data/bctc/%s.bin" % t))], key=lambda t: -(FD.get(t, {}).get("mc") or 0))[:10])
        P.append(f'<h2>Báo cáo tài chính {e(s)}: cân đối kế toán, kết quả kinh doanh, lưu chuyển tiền tệ, chỉ số tài chính</h2><div id="bctc" data-ma="{e(s)}" data-peers="{_pe}">{bhtml or "<p>Đang tải báo cáo tài chính " + e(s) + "…</p>"}</div><script src="/bctc.js?v=1" defer></script>')
        if s in ("VCB", "BID", "CTG", "TCB", "MBB") and os.path.exists(os.path.join(ROOT, "tai", "bctc-8-quy-%s.xlsx" % s)):
            P.append(f'<div class="cc" id="taibang"><b class="t">Tải bảng tính Excel: đọc BCTC {e(s)} 8 quý</b><p>Thu nhập lãi thuần, dự phòng, lợi nhuận, cho vay, tiền gửi, ROE, ROA, NIM ước tính, CIR, P/E, P/B trong 1 file, kèm thẻ “Đọc số này thế nào” cho người mới. Số do máy tính từ BCTC công bố, miễn phí, không cần đăng ký.</p><a class="btn b1" href="/tai/bctc-8-quy-{e(s)}.xlsx" download data-ph="tai_bang_tinh">Tải file .xlsx</a></div>')
    if BT: P.append(bctc_nam(s, BT))
    P.append(gia_nam(s, b))
    if nx: P.append(f"<h2>Nhận định của Huy Nguyễn về {e(s)}</h2><blockquote>{e(nx)}</blockquote>")
    P.append(ZBOX.format(s=e(s)))
    P.append('<div style="margin:18px 0;padding:16px;border:1px solid #6b21a855;border-radius:12px;background:#6b21a80a"><b>📘 Cẩm nang F0 – Đầu tư cổ phiếu từ A đến Z</b><br>43 trang, 18 bài cho người mới: đọc BCTC, P/E, P/B, quản trị vốn. Nhắn Zalo <b>0365.188.286</b> chữ <b>F0</b>, em gửi miễn phí.<br><a class="btn b1" style="margin-top:10px" href="https://zalo.me/0365188286" target="_blank" rel="noopener">Nhận Cẩm nang F0 qua Zalo</a></div>')
    P.append(f'<div class="cta"><a class="btn b1" href="/#ma={e(s)}">Xem biểu đồ {e(s)}</a><a class="btn b2" href="/#hoidap">Hỏi đáp chuyên sâu về {e(s)}</a><a class="btn b2" href="https://zalo.me/0365188286" rel="noopener">Tư vấn 1:1</a></div>')
    P.append(f'<div class="soft" style="margin:18px 0;padding:14px 16px;border-left:4px solid #6b21a8;background:#6b21a80a;border-radius:8px">Đang cầm {e(s)} hay đang cân nhắc mua? Số liệu ở trên giống nhau cho mọi người, nhưng quyết định thì phụ thuộc giá vốn và tỷ trọng của từng người. Anh chị mở tài khoản cùng Huy Nguyễn sẽ được trao đổi riêng về {e(s)} theo đúng danh mục của mình, và được hỗ trợ đặt lệnh 1:1. <a href="/mo-tai-khoan-chung-khoan.html#chon">Xem cách mở tài khoản</a></div>')
    P.append("<h2>Câu hỏi thường gặp về cổ phiếu " + e(s) + "</h2>" + "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faq))
    ng = SECM.get(s)
    if ng and ng not in ("Khác", "Tài chính"):
        peers = sorted([t for t in SYMS if SECM.get(t) == ng], key=lambda t: -(FD[t].get("mc") or 0))
        if s not in peers[:8]: peers = peers[:7] + [s]
        peers = peers[:8]
        if len(peers) >= 3:
            def _y(t):
                bb = bars(t); cc = [q[4] for q in bb if q[4] > 0]
                return (cc[-1] if cc else None), chg(cc, 250)
            trs = []
            for t in peers:
                ft = FD[t]; pt, yt = _y(t)
                lk = e(t) if t == s else f'<a href="/ma/{t}.html">{t}</a>'
                hl = ' style="background:#f1eef6"' if t == s else ''
                trs.append(f"<tr{hl}><td><b>{lk}</b></td><td class='r'>{nf(pt)}</td><td class='r'>{nf(ft.get('pe'),1) if (ft.get('pe') or 0) > 0 else '–'}</td><td class='r'>{nf(ft.get('pb'),2) if (ft.get('pb') or 0) > 0 else '–'}</td><td class='r'>{nf(ft.get('roe'),1)}%</td><td class='r {'up' if (yt or 0) >= 0 else 'dn'}'>{pc(yt)}</td></tr>")
            pes = sorted(FD[t]["pe"] for t in peers if (FD[t].get("pe") or 0) > 0)
            mpe = pes[len(pes) // 2] if pes else None
            note = ""
            if mpe and pe and pe > 0:
                note = f"<p>P/E của {e(s)} ({nf(pe,1)} lần) đang {'cao hơn' if pe > mpe else 'thấp hơn'} trung vị nhóm {e(ng.lower())} ({nf(mpe,1)} lần). Định giá thấp hơn chưa chắc rẻ: cần xem thêm tăng trưởng lợi nhuận và chất lượng tài sản.</p>"
            P.append(f"<h2>So sánh {e(s)} với cổ phiếu cùng ngành {e(ng.lower())}</h2>" + note +
                     "<div style='overflow-x:auto'><table class='mt'><tr><td><b>Mã</b></td><td class='r'><b>Giá</b></td><td class='r'><b>P/E</b></td><td class='r'><b>P/B</b></td><td class='r'><b>ROE</b></td><td class='r'><b>1 năm</b></td></tr>" + "".join(trs) + "</table></div>")
    _lq = _LQ.get(s, [])[:6]
    if _lq: P.append(f"<h2>Bài viết và video có nói về {e(s)}</h2><ul>" + "".join(f'<li><a href="{u}">{e(tt)}</a>' + (" <small>(có video)</small>" if hv else "") + "</li>" for _a, _b, u, tt, hv in _lq) + "</ul>")
    same = [t for t in SYMS if S[t][1] == x[1] and t != s]
    i0 = SYMS.index(s); near = [t for t in SYMS[max(0, i0 - 4): i0 + 5] if t != s][:8]
    P.append("<h2>Mã cổ phiếu khác</h2><p>" + " · ".join(f'<a href="/ma/{t}.html">{t}</a>' for t in near) + ' · <a href="/ma/">Tất cả mã</a></p>')
    P.append(f'<p>Chưa có tài khoản để mua {e(s)}? Xem <a href="/mo-tai-khoan-chung-khoan.html">hướng dẫn mở tài khoản chứng khoán online</a> (miễn phí, 5 phút).</p>')
    P.append('<p>Mới đầu tư? Đọc <a href="/f0/pe-la-gi.html">P/E là gì</a>, <a href="/f0/cach-doc-bang-gia-chung-khoan.html">cách đọc bảng giá</a> và <a href="/f0/">cẩm nang F0</a>.</p>')
    P.append("</article></main>" + FOOT)
    fn = f"ma/{s}.html"; keep.add(fn); made.append(s)
    ghi(fn, "\n".join(P))

soi3.tat_ca(); print("soi3: the tren", len(N3), "trang ma")
url = B + "/ma/"
ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Danh sách mã cổ phiếu Việt Nam", "url": url, "inLanguage": "vi"}
P = [head(f"Danh sách mã cổ phiếu {SAN3}: giá, P/E, định giá | Chứng Khoán Huy Nguyễn",
          f"Tra cứu {len(made)} mã cổ phiếu Việt Nam: giá hôm nay, P/E, P/B, ROE, cổ tức, xu hướng giá và đánh giá kết quả kinh doanh, cập nhật mỗi ngày.", url, ld),
     '<main><div class="bc"><a href="/">Trang chủ</a> › Mã cổ phiếu</div><h1>Danh sách mã cổ phiếu Việt Nam</h1>',
     f'<p class="meta">{len(made)} mã có thanh khoản trên {SAN3} · cập nhật {dmy(today)}</p>']
for code, nm in (("H", "HOSE"), ("X", "HNX"), ("U", "UPCoM")):
    L = [t for t in made if S[t][1] == code]
    if L: P.append(f"<h2>Sàn {nm}</h2><div class='az'>" + "".join(f'<a href="/ma/{t}.html">{t}</a><br>' for t in L) + "</div>")
P.append("</main>" + FOOT)
ghi("ma/index.html", "\n".join(P))
for f in os.listdir(os.path.join(ROOT, "ma")):
    if f != "index.html" and "ma/" + f not in keep: os.remove(os.path.join(ROOT, "ma", f))


# ---- Trang chủ đề cho tìm kiếm thương hiệu: thị trường hôm nay, định giá cổ phiếu, tư vấn ----
def page(fn, title, desc, h1, body, ld_extra=None):
    url = B + "/" + fn
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": B + "/"}, {"@type": "ListItem", "position": 2, "name": h1, "item": url}]},
        {"@type": "WebPage", "name": title, "description": desc, "url": url, "inLanguage": "vi", "dateModified": today,
         "publisher": {"@type": "Organization", "name": "Chứng Khoán Huy Nguyễn", "url": B + "/"}}] + (ld_extra or [])}
    P = [head(title, desc, url, ld), "<main><article>", f'<div class="bc"><a href="/">Trang chủ</a> › {e(h1)}</div><h1>{e(h1)}</h1>'] + body + ["</article></main>" + FOOT]
    ghi(fn, "\n".join(P))
    return url
CTA = ('<div class="cta"><a class="btn b1" href="/mo-tai-khoan-chung-khoan.html">Mở tài khoản chứng khoán</a>'
       '<a class="btn b2" href="https://zalo.me/0365188286" rel="noopener">Tư vấn 1:1 qua Zalo</a><a class="btn b2" href="https://zalo.me/g/jbnbiq994" rel="noopener">Nhóm Zalo cộng đồng</a><a class="btn b2" href="/#hoidap">Hỏi đáp PRO</a></div>')
NAV = ('<h2>Khám phá thêm</h2><ul><li><a href="/ban-tin-sang.html">Bản tin sáng 5 dòng và lịch sự kiện</a></li><li><a href="/dinh-gia-co-phieu.html">Định giá cổ phiếu</a></li>'
       '<li><a href="/bao-cao-2026.html">Báo cáo lệnh 2016–2026</a></li><li><a href="/tu-van-dau-tu-chung-khoan.html">Tư vấn đầu tư chứng khoán</a></li><li><a href="/hoc/">Học chứng khoán</a></li><li><a href="/f0/">Cẩm nang F0</a></li><li><a href="/the-gioi-hang-hoa.html">Thế giới &amp; hàng hóa</a></li><li><a href="/gia-vang-sjc-hom-nay.html">Giá vàng SJC hôm nay</a></li><li><a href="/lai-suat-tiet-kiem-ngan-hang.html">Lãi suất tiết kiệm ngân hàng</a></li><li><a href="/so-sanh-100-trieu.html">100 triệu: tiết kiệm, vàng hay VN-Index</a></li><li><a href="/may-tinh-vay-mua-nha.html">Máy tính vay mua nhà</a></li><li><a href="/phep-thu-no.html">Phép thử nợ 3 câu</a></li><li><a href="/chu-de/">Đọc theo chủ đề</a></li><li><a href="/ma/">Tra cứu mã cổ phiếu</a></li></ul>')
EXTRA = []
# 2) Định giá cổ phiếu
top = sorted(made, key=lambda t: -(FD[t].get("mc") or 0))[:40]
body = ["<p>Định giá cổ phiếu là ước tính giá trị hợp lý của doanh nghiệp để so với giá thị trường. Cách nhanh nhất là so các chỉ số <b>P/E</b>, <b>P/B</b>, <b>ROE</b> với trung vị thị trường và với cùng ngành; sâu hơn là chiết khấu dòng tiền và so sánh tăng trưởng lợi nhuận.</p>",
        f"<p>Trung vị thị trường hiện nay (các mã vốn hóa từ 1.000 tỷ): P/E {nf(MED['pe'],1)}, P/B {nf(MED['pb'],2)}, ROE {nf(MED['roe'],1)}%, cổ tức {nf(MED['dy'],1)}%.</p>",
        "<h2>Bảng định giá 40 cổ phiếu vốn hóa lớn</h2><table class='mt'><tr><td><b>Mã</b></td><td class='r'><b>Giá</b></td><td class='r'><b>P/E</b></td><td class='r'><b>P/B</b></td><td class='r'><b>ROE</b></td></tr>" +
        "".join(f"<tr><td><a href='/ma/{t}.html'>{t}</a></td><td class='r'>{nf(bars(t)[-1][4])}</td><td class='r'>{nf(FD[t].get('pe'),1)}</td><td class='r'>{nf(FD[t].get('pb'),2)}</td><td class='r'>{nf(FD[t].get('roe'),1)}%</td></tr>" for t in top) + "</table>",
        "<p>Xem định giá chi tiết từng mã (kèm đánh giá báo cáo tài chính và xu hướng giá) trong <a href='/ma/'>danh sách mã cổ phiếu</a>, hoặc học cách dùng chỉ số ở bài <a href='/f0/pe-la-gi.html'>P/E là gì</a>.</p>", CTA, NAV]
EXTRA.append(page("dinh-gia-co-phieu.html", "Định giá cổ phiếu: bảng P/E, P/B, ROE mã vốn hóa lớn | Chứng Khoán Huy Nguyễn",
     "Định giá cổ phiếu Việt Nam: bảng P/E, P/B, ROE của 40 mã vốn hóa lớn so với trung vị thị trường, cách định giá cổ phiếu cho người mới. Cập nhật hằng ngày.",
     "Định giá cổ phiếu", body))
# 3) Tư vấn
body = ["<p>Huy Nguyễn tư vấn đầu tư chứng khoán 1:1 qua Zalo hoặc điện thoại, kết hợp ba lớp: <b>phân tích kỹ thuật</b> (xu hướng, dòng tiền, điểm mua và cắt lỗ), <b>phân tích cơ bản</b> (báo cáo tài chính, định giá) và <b>vĩ mô</b> (lãi suất, tỷ giá, dòng vốn ngoại).</p>",
        "<h2>Dịch vụ</h2><ul><li>Khám danh mục: rà từng mã anh chị đang cầm, mã nào nên giữ, mã nào cần kế hoạch thoát.</li><li>Dựng danh mục theo số vốn, thời gian và mức chịu rủi ro.</li><li>Kế hoạch mua và cắt lỗ cho từng lệnh.</li><li>Cập nhật theo mùa báo cáo tài chính.</li></ul>",
        "<h2>Kết quả công khai</h2><p>Toàn bộ lệnh đầu cơ từ 2016 đến nay được công bố trong <a href='/bao-cao-2026.html'>Báo cáo lệnh 2016–2026</a>. Các lệnh tiêu biểu như MSR 2026, VIX 2025, FPT 2024, GEE 2024–2025 có video kể lại trên kênh YouTube.</p>",
        "<h2>Bắt đầu thế nào?</h2><ol><li><a href='/mo-tai-khoan-chung-khoan.html'>Mở tài khoản chứng khoán</a> qua link của Huy Nguyễn (không cần nhập mã), hoặc nếu đã có tài khoản VPS thì đổi người tư vấn sang ID BJIE theo <a href='/mo-tai-khoan-chung-khoan.html'>hướng dẫn có ảnh</a>.</li><li>Nhắn Zalo 0365.188.286 để nhận mã kích hoạt khách hàng và vào nhóm cộng đồng.</li><li>Dùng mục Hỏi đáp chuyên sâu PRO trên web để hỏi về từng mã.</li></ol>", CTA, NAV]
body.append("<h2>Ghi chú của Huy Nguyễn về rủi ro</h2><p>Khi nhà đầu tư <b>tự đề xuất dùng thêm margin</b> và <b>giao dịch lướt nhiều theo thị trường</b> để mong lãi cao hơn mức của phương pháp trong <a href=\"/bao-cao-2026.html\">Báo cáo lệnh</a> (ví dụ muốn 30–40% mỗi năm), Chứng Khoán Huy Nguyễn vẫn có thể hỗ trợ, có thể đúng trong ngắn hạn và đạt lãi cao. Nhưng về dài hạn, kết hợp margin với lướt sóng <b>rủi ro hơn nhiều so với phương pháp đầu tư thuần túy</b>. Anh chị cần cân nhắc kỹ trước khi yêu cầu cách làm này.</p>")
EXTRA.append(page("tu-van-dau-tu-chung-khoan.html", "Tư vấn đầu tư chứng khoán 1:1 cùng Huy Nguyễn | Chứng Khoán Huy Nguyễn",
     "Tư vấn đầu tư chứng khoán 1:1: khám danh mục, dựng danh mục theo vốn, kế hoạch mua và cắt lỗ, cập nhật BCTC. Lệnh thật công khai từ 2016. Zalo 0365.188.286.",
     "Tư vấn đầu tư chứng khoán", body))

# 4) Trang thông tin (AdSense)
import glob as _gl
_NF0 = len([x for x in _gl.glob(os.path.join(ROOT, "f0", "*.html")) if not x.endswith("index.html")])
_NHOC = len([x for x in _gl.glob(os.path.join(ROOT, "hoc", "*.html")) if not x.endswith("index.html")])
EXTRA.append(page("gioi-thieu.html", "Giới thiệu Chứng Khoán Huy Nguyễn | chungkhoanhuynguyen.com",
     "Giới thiệu website Chứng Khoán Huy Nguyễn: kiến thức chứng khoán miễn phí cho người mới, dữ liệu cổ phiếu cập nhật mỗi ngày, báo cáo lệnh công khai.",
     "Giới thiệu", ["<p><b>Chứng Khoán Huy Nguyễn</b> (chungkhoanhuynguyen.com) là website chia sẻ kiến thức đầu tư chứng khoán Việt Nam do <a href='/tac-gia-huy-nguyen.html'>Huy Nguyễn</a> xây dựng, hướng tới người mới bắt đầu và nhà đầu tư cá nhân muốn đầu tư bài bản, dài hạn.</p>",
     "<h2>Website có gì?</h2><ul><li><a href='/f0/'>Cẩm nang F0</a>: hơn " + str(_NF0 // 100 * 100) + " bài kiến thức miễn phí từ cơ bản đến nâng cao, viết dễ hiểu, cập nhật liên tục.</li><li><a href='/hoc/'>Thư viện bài học có video</a>: " + str(_NHOC) + " bài, mỗi bài kèm video YouTube, tóm tắt và nguồn số liệu.</li><li><a href='/ma/'>Trang từng mã cổ phiếu</a> (" + str(len(made)) + " mã): giá, P/E, P/B, ROE, kết quả kinh doanh, cập nhật mỗi ngày từ dữ liệu thị trường và báo cáo tài chính.</li><li><a href='/bao-cao-2026.html'>Báo cáo lệnh</a> công khai, gồm cả các năm lỗ.</li></ul>",
     "<h2>Công cụ miễn phí</h2><ul><li><a href='/soi-ma-mien-phi.html'>Soi mã cổ phiếu</a>: gõ mã, xem đèn xanh, vàng, đỏ cho 3 dòng báo cáo tài chính hay giấu rủi ro nhất (lỗ lũy kế, lãi vay, dòng tiền kinh doanh).</li><li><a href='/dinh-gia-co-phieu.html'>Bảng định giá</a>: P/E, P/B, ROE của các mã vốn hóa lớn so với trung vị thị trường.</li><li><a href='/ket-qua-kinh-doanh-quy.html'>Kết quả kinh doanh quý</a>: doanh thu, lợi nhuận từng doanh nghiệp so với cùng kỳ.</li><li><a href='/the-gioi-hang-hoa.html'>Thế giới và hàng hóa</a>: chỉ số chứng khoán thế giới, USD, dầu, vàng trong ngày.</li><li><a href='/gia-vang-sjc-hom-nay.html'>Giá vàng SJC hôm nay</a> và chênh lệch với giá thế giới.</li><li><a href='/lai-suat-tiet-kiem-ngan-hang.html'>Lãi suất tiết kiệm ngân hàng</a> 6 và 12 tháng; <a href='/so-sanh-100-trieu.html'>so sánh 100 triệu</a> gửi tiết kiệm, mua vàng hay theo VN-Index.</li><li><a href='/may-tinh-vay-mua-nha.html'>Máy tính vay mua nhà</a> và <a href='/phep-thu-no.html'>phép thử nợ 3 câu</a> cho tài chính gia đình.</li></ul><p>Các công cụ chạy ngay trên trình duyệt, không cần đăng ký, không hỏi thông tin cá nhân. Bài viết được sắp theo <a href='/chu-de/'>chủ đề</a> (vàng, lãi suất, nhà đất, đọc báo cáo tài chính, tin nóng tiền túi) để người mới đọc theo thứ tự dễ hiểu.</p>",
     "<h2>Nguyên tắc nội dung</h2><ul><li>Số liệu lấy từ dữ liệu thị trường và báo cáo tài chính công bố, ghi rõ thời điểm.</li><li>Nội dung là kiến thức và quan điểm cá nhân, không phải khuyến nghị mua bán chứng khoán.</li><li>Nhấn mạnh quản trị rủi ro và quản trị vốn trước lợi nhuận.</li></ul>",
     "<h2>Kênh khác</h2><p>Video phân tích trên <a href='https://www.youtube.com/@chungkhoanhuynguyen' rel='noopener'>YouTube Chứng Khoán Huy Nguyễn</a>. Cộng đồng trao đổi trên <a href='https://zalo.me/g/jbnbiq994' rel='noopener'>nhóm Zalo</a>. Góp ý, báo lỗi số liệu: xem trang <a href='/lien-he.html'>Liên hệ</a>.</p><p>Cần người dựng và vận hành kênh YouTube chứng khoán của riêng mình: xem <a href='/dich-vu-kenh-youtube.html'>dịch vụ kênh YouTube</a>.</p>", NAV]))
# Web 10/12 (SEO P1, YMYL): trang tác giả + chính sách biên tập. Anh Huy 10/12: KHÔNG ghi chức danh công ty chứng khoán. Chỉ dùng thông tin đã có trên web, không thêm bằng cấp/thành tích.
# 5) Dịch vụ kênh YouTube cho môi giới (anh Huy duyệt 17/12 23:18, chi_dao dich_vu_kenh_1712). Chữ "môi giới" CHỈ dùng trong trang này + 5 bài SEO của dịch vụ.
faqdv = [("Tôi không muốn lộ mặt, có làm kênh được không?", "Được. Video dựng bằng hình minh họa, biểu đồ và hoạt hình 3D, đọc bằng giọng đọc tự động hoặc giọng anh chị thu sẵn. Anh chị không cần quay mặt nếu không muốn."),
         ("Ai là chủ kênh YouTube?", "Anh chị. Kênh mở bằng tài khoản Google của anh chị, mật khẩu do anh chị giữ. Chúng tôi chỉ được cấp quyền quản lý nội dung trong YouTube Studio và anh chị có thể gỡ quyền bất cứ lúc nào."),
         ("Video có hô mua bán hay đưa giá mục tiêu không?", "Không. Kịch bản kể chuyện vĩ mô, doanh nghiệp, kiến thức cho người mới; không hô mua bán, không giá mục tiêu, không dự đoán. Số liệu nào cũng ghi nguồn và ngày. Anh chị duyệt trước khi đăng."),
         ("Có cam kết số view hay số người đăng ký không?", "Không. Không ai kiểm soát được thuật toán YouTube. Chúng tôi cam kết phần làm được: đăng đều theo lịch, nội dung đúng số liệu, tiêu đề và mô tả theo từ khóa người ta tìm."),
         ("Chi phí bao nhiêu?", "Báo giá theo nhu cầu (số video mỗi tuần, video dài hay Shorts, có thu giọng riêng không). Nhắn Zalo 0365.188.286 để nhận báo giá. Video làm thử đầu tiên miễn phí."),
         ("Làm thử thế nào?", "Điền mẫu đăng ký làm thử trên trang này hoặc nhắn Zalo 0365.188.286: tên kênh muốn làm, chủ đề anh chị hay nói với khách (ví dụ ngân hàng, bất động sản, vĩ mô) và một mã hoặc một sự kiện muốn làm video. Chúng tôi dựng 1 video mẫu gửi anh chị xem, không mất phí.")]
body = ["<p class='sum'><b>Tóm tắt:</b> dịch vụ dựng và vận hành kênh YouTube chứng khoán cho môi giới: viết kịch bản có số liệu, giọng đọc, dựng video, ảnh bìa, tiêu đề, mô tả, phụ đề và hẹn giờ đăng. Anh chị duyệt và trả lời khách; phần còn lại hệ thống làm. Làm thử 1 video miễn phí trước khi quyết.</p>",
        "<div class='cta'><a class='btn b1' href='#lam-thu'>Đăng ký làm thử 1 video</a><a class='btn b2' href='https://zalo.me/0365188286' rel='noopener'>Nhắn Zalo</a><a class='btn b2' href='#quy-trinh'>Xem quy trình</a></div>",
        "<h2>Môi giới chứng khoán làm YouTube thường vướng ở đâu?</h2>",
        "<p>Phần lớn môi giới biết kênh YouTube là cách để khách <b>tự tìm đến</b> thay vì phải đi chào từng người. Nhưng ít ai giữ được kênh quá ba tháng, vì bốn lý do:</p>",
        "<ul><li><b>Không có thời gian.</b> Một video 8–10 phút cần đọc tài liệu, viết kịch bản, thu âm, dựng, làm ảnh bìa. Trong giờ giao dịch thì không làm được, ngoài giờ thì đã mệt.</li><li><b>Ngại lên hình.</b> Nhiều người giỏi chuyên môn nhưng không muốn quay mặt hoặc nói trước máy quay.</li><li><b>Sợ sai số liệu và sai quy định.</b> Một con số sai hoặc một câu nghe như hô mua là mất uy tín với khách.</li><li><b>Đăng không đều.</b> Kênh đăng thất thường thì YouTube ít đề xuất, người xem cũng không quay lại.</li></ul>",
        "<h2>Hệ thống làm được gì cho kênh của anh chị?</h2>",
        "<p>Đây là bộ công cụ Chứng Khoán Huy Nguyễn đang dùng hằng ngày để vận hành kênh của chính mình: phần lớn công đoạn chạy tự động, người chỉ duyệt và chỉnh.</p>",
        "<div class='tb'><table><tr><th>Công đoạn</th><th style='text-align:left'>Hệ thống làm</th><th style='text-align:left'>Anh chị làm</th></tr>"
        "<tr><td>Chọn đề tài</td><td style='text-align:left;white-space:normal'>Gom tin trong ngày, gợi ý đề tài theo từ khóa người xem đang tìm</td><td style='text-align:left;white-space:normal'>Chọn đề tài hợp với khách của mình</td></tr>"
        "<tr><td>Kịch bản</td><td style='text-align:left;white-space:normal'>Viết kịch bản kể chuyện, gắn số liệu có nguồn và ngày, tự soát câu hô mua bán</td><td style='text-align:left;white-space:normal'>Đọc duyệt, sửa ý</td></tr>"
        "<tr><td>Giọng đọc</td><td style='text-align:left;white-space:normal'>Giọng đọc tự động tiếng Việt, kiểm nghe lại từng câu số</td><td style='text-align:left;white-space:normal'>Hoặc tự thu giọng nếu muốn</td></tr>"
        "<tr><td>Dựng video</td><td style='text-align:left;white-space:normal'>Video dài 16:9 và Shorts dọc 9:16: biểu đồ, bảng số, hoạt hình 3D, phụ đề</td><td style='text-align:left;white-space:normal'>Xem bản dựng</td></tr>"
        "<tr><td>Đăng</td><td style='text-align:left;white-space:normal'>Ảnh bìa, tiêu đề theo từ khóa, mô tả có chương, thẻ, hẹn giờ đăng</td><td style='text-align:left;white-space:normal'>Bấm duyệt</td></tr>"
        "<tr><td>Sau đăng</td><td style='text-align:left;white-space:normal'>Theo dõi lượt xem từng video, đổi chủ đề không có người xem</td><td style='text-align:left;white-space:normal'>Trả lời bình luận, nhận khách</td></tr></table></div>",
        "<h2 id='quy-trinh'>Quy trình làm kênh gồm mấy bước?</h2>",
        "<ol><li><b>Nhắn Zalo</b> 0365.188.286: tên kênh, nhóm khách anh chị muốn có, chủ đề hay nói.</li><li><b>Làm thử 1 video miễn phí</b> theo đề tài anh chị chọn, để anh chị xem chất lượng trước khi quyết.</li><li><b>Chốt nhịp đăng</b>: số video dài và Shorts mỗi tuần, giọng đọc, phong cách hình.</li><li><b>Chạy đều</b>: kịch bản gửi duyệt, video dựng xong gửi xem, đăng theo lịch đã hẹn.</li><li><b>Xem lại hằng tháng</b>: chủ đề nào có người xem thì làm tiếp, chủ đề nào không có thì thay.</li></ol>",
        "<h2>Nội dung có an toàn với quy định không?</h2>",
        "<p>Kênh mang tên anh chị nên uy tín của anh chị đi kèm từng video. Vì vậy hệ thống giữ mấy luật cứng:</p>",
        "<ul><li>Không hô mua bán, không đưa giá mục tiêu, không dự đoán giá.</li><li>Số liệu nào cũng ghi nguồn và ngày; không bịa lời khen, không bịa khách.</li><li>Không dùng hình người thật lạ, không dùng nhạc và hình có bản quyền của người khác.</li><li>Không video nào lên kênh khi anh chị chưa duyệt.</li></ul>",
        "<p>Anh chị vẫn cần tự kiểm quy định riêng của công ty chứng khoán nơi mình làm việc về việc làm nội dung cá nhân.</p>",
        "<h2>Câu hỏi thường gặp</h2>"] + [f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faqdv] + [
        "<h2 id='lam-thu'>Đăng ký làm thử 1 video miễn phí</h2><p>Điền mấy ô dưới đây, bấm nút: trang soạn sẵn tin nhắn và mở Zalo để anh chị gửi. Trang không lưu và không gửi thông tin đi đâu; chỉ khi anh chị bấm gửi trong Zalo thì tin nhắn mới tới.</p><style>#ltf{display:grid;gap:6px;margin:14px 0 8px;padding:16px;border:1px solid var(--line);border-radius:14px;background:var(--card,transparent)}#ltf label{font-weight:700;font-size:15px;margin-top:8px}#ltf input,#ltf select,#ltf textarea{width:100%;box-sizing:border-box;font-family:inherit;font-size:16px;line-height:1.4;font-family:inherit;padding:11px 12px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--fg);text-transform:none;min-height:46px}#ltf textarea{min-height:150px;font-size:14px}#ltgo{margin-top:14px;min-height:48px;border:0;cursor:pointer;font-size:16px;width:100%}#ltst{font-size:14px;min-height:20px;margin:4px 0 0}</style><div id='ltf'><label for='lt1'>Tên kênh hoặc tên anh chị</label><input id='lt1' maxlength='80' autocomplete='name' placeholder='Ví dụ: Chứng khoán cùng Lan'><label for='lt2'>Nhóm khách muốn có</label><select id='lt2'><option>Người mới, chưa từng đầu tư</option><option>Nhà đầu tư cá nhân đang có danh mục</option><option>Khách tích sản, đầu tư dài hạn</option><option>Khách quan tâm vĩ mô, vàng, lãi suất</option><option>Khách mua nhà, bất động sản</option><option>Chưa rõ, cần tư vấn</option></select><label for='lt3'>Đề tài video thử: 1 mã hoặc 1 sự kiện</label><input id='lt3' maxlength='120' placeholder='Ví dụ: kết quả quý 3 của một ngân hàng'><label for='lt4'>Giọng đọc</label><select id='lt4'><option>Giọng đọc tự động</option><option>Tôi tự thu giọng</option><option>Chưa biết, muốn nghe thử</option></select><label for='lt5'>Nhịp đăng mong muốn</label><select id='lt5'><option>1–2 video dài mỗi tuần</option><option>3–5 video dài mỗi tuần</option><option>Chủ yếu Shorts dọc</option><option>Chưa biết</option></select><label for='lt6'>Ghi chú thêm (không bắt buộc)</label><input id='lt6' maxlength='200' placeholder='Ví dụ: không muốn lộ mặt'><button type='button' id='ltgo' class='btn b1'>Soạn tin và mở Zalo</button><p id='ltst' role='status' aria-live='polite'></p><label for='ltmsg'>Tin nhắn sẽ gửi (anh chị sửa được)</label><textarea id='ltmsg' rows='7' style='font-size:16px'></textarea></div><p>Không dùng Zalo? Gọi 0365.188.286, đọc nội dung trong ô trên là đủ.</p><script src='/dv-lam-thu.js' defer></script>",
        "<h2 id='bds'>Môi giới bất động sản có dùng được không?</h2><p>Được. Xưởng dựng cùng một kiểu video cho môi giới nhà đất: mỗi tuần một bản cập nhật lãi vay mua nhà, giá nhà và tin quy hoạch, số nào cũng kèm nguồn và ngày. Chủ kênh không bắt buộc lộ mặt; video không dùng logo dự án và không hứa lãi hay giá bán.</p><p>Video mẫu bên dưới là một video về lãi vay mua nhà đã đăng trên kênh YouTube Chứng Khoán Huy Nguyễn, do chính xưởng này dựng:</p><a class='ytm' href='https://www.youtube.com/watch?v=c1uf9K-OImA' rel='noopener' target='_blank' style='display:block;max-width:640px;border-radius:12px;overflow:hidden;border:1px solid var(--line);text-decoration:none'><img src='/img/vd-mau-lai-vay-mua-nha.webp' alt='Video mẫu: Hết ưu đãi, lãi vay mua nhà lên 14%' width='640' height='360' loading='lazy' decoding='async' style='display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover'><span style='display:block;padding:10px 12px;font-weight:700'>▶ Xem video mẫu: Hết ưu đãi, lãi vay mua nhà lên 14%</span></a><p>Muốn thử cho kênh nhà đất của mình, anh chị chọn nhóm khách \"Khách mua nhà, bất động sản\" trong <a href='#lam-thu'>ô đăng ký làm thử</a> bên trên.</p>",
        "<h2>Bắt đầu từ đâu?</h2><p>Báo giá theo nhu cầu, liên hệ Zalo. Cách nhanh nhất để biết có hợp không là xem một video làm thử cho chính kênh của anh chị.</p>",
        "<div class='cta'><a class='btn b1' href='#lam-thu'>Đăng ký làm thử 1 video</a><a class='btn b2' href='/gioi-thieu.html'>Về Chứng Khoán Huy Nguyễn</a></div>"]
_DVU = B + "/dich-vu-kenh-youtube.html"
EXTRA.append(page("dich-vu-kenh-youtube.html", "Dịch vụ làm kênh YouTube cho môi giới chứng khoán",
     "Dịch vụ làm kênh YouTube cho môi giới chứng khoán: kịch bản có số liệu, giọng đọc, dựng video, Shorts, hẹn giờ đăng. Làm thử 1 video miễn phí qua Zalo.",
     "Dịch vụ làm kênh YouTube cho môi giới chứng khoán", body,
     [{"@type": "Service", "name": "Dịch vụ làm kênh YouTube cho môi giới chứng khoán", "serviceType": "Sản xuất và vận hành kênh YouTube", "url": _DVU, "areaServed": {"@type": "Country", "name": "Việt Nam"}, "availableLanguage": "vi",
       "provider": {"@type": "Organization", "name": "Chứng Khoán Huy Nguyễn", "url": B + "/", "telephone": "+84365188286"},
       "description": "Viết kịch bản có số liệu, giọng đọc, dựng video dài và Shorts, ảnh bìa, tiêu đề, mô tả, hẹn giờ đăng. Làm thử 1 video miễn phí."},
      {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqdv]}]))

EXTRA.append(page("tac-gia-huy-nguyen.html", "Huy Nguyễn – tác giả và chính sách biên tập | Chứng Khoán Huy Nguyễn",
     "Huy Nguyễn, người viết và chịu trách nhiệm nội dung chungkhoanhuynguyen.com: viết về điều gì, lấy số liệu từ đâu, cập nhật và sửa lỗi thế nào.",
     "Huy Nguyễn – tác giả", [
     "<p><b>Huy Nguyễn</b> là người xây dựng, viết và chịu trách nhiệm nội dung của Chứng Khoán Huy Nguyễn: website chungkhoanhuynguyen.com và kênh <a href='https://www.youtube.com/@chungkhoanhuynguyen' rel='noopener'>YouTube Chứng Khoán Huy Nguyễn</a>.</p>",
     "<h2>Viết về điều gì</h2><ul><li>Kiến thức chứng khoán cho người mới: <a href='/f0/'>Cẩm nang F0</a> (hơn " + str(_NF0 // 100 * 100) + " bài).</li><li>Đọc báo cáo tài chính, chu kỳ ngành, dòng tiền và rủi ro của doanh nghiệp: <a href='/ma/'>trang từng mã cổ phiếu</a> và <a href='/soi-ma-mien-phi.html'>công cụ Soi 3 dòng</a>.</li><li>Vĩ mô và tài chính gia đình qua video: <a href='/hoc/'>thư viện bài học có video</a> (" + str(_NHOC) + " bài).</li><li>Quản trị rủi ro, quản trị vốn và kỷ luật đầu tư.</li><li>Lịch sử lệnh công khai trong <a href='/bao-cao-2026.html'>Báo cáo lệnh 2016–2026</a>, gồm cả các năm lỗ.</li></ul>",
     "<h2 id='bien-tap'>Chính sách biên tập</h2><ul><li><b>Nguồn số liệu:</b> giá giao dịch lấy từ dữ liệu thị trường; số tài chính lấy từ báo cáo tài chính doanh nghiệp đã công bố. Mỗi bảng ghi rõ kỳ báo cáo hoặc ngày dữ liệu.</li><li><b>Dữ kiện và quan điểm:</b> số liệu và sự kiện được ghi kèm nguồn; phần nhận xét là quan điểm cá nhân và được viết tách riêng.</li><li><b>Không khuyến nghị:</b> nội dung không đưa giá mục tiêu, không hô mua bán và không cam kết lợi nhuận. Quyết định đầu tư là của người đọc.</li><li><b>Cập nhật:</b> trang mã cổ phiếu cập nhật giá mỗi phiên và cập nhật số tài chính khi doanh nghiệp công bố báo cáo mới. Bài kiến thức chỉ sửa khi có thông tin mới hoặc phát hiện sai.</li><li><b>Sửa lỗi:</b> thấy số sai hoặc thông tin cũ, anh chị báo qua trang <a href='/lien-he.html'>Liên hệ</a> hoặc Zalo 0365.188.286. Lỗi được sửa trực tiếp trên bài.</li><li><b>Công cụ hỗ trợ:</b> một phần bảng số và bản nháp được tạo tự động từ dữ liệu, sau đó được kiểm lại trước khi đăng.</li></ul>",
     "<h2>Liên hệ</h2><p>Kênh chính thức: website chungkhoanhuynguyen.com, <a href='https://www.youtube.com/@chungkhoanhuynguyen' rel='noopener'>YouTube</a>, <a href='https://zalo.me/g/jbnbiq994' rel='noopener'>nhóm Zalo cộng đồng</a>, Zalo 0365.188.286. Xem thêm <a href='/gioi-thieu.html'>Giới thiệu</a>.</p>", NAV],
     [{"@type": "ProfilePage", "url": B + "/tac-gia-huy-nguyen.html", "mainEntity": {"@type": "Person", "@id": B + "/tac-gia-huy-nguyen.html#huy", "name": "Huy Nguyễn", "url": B + "/tac-gia-huy-nguyen.html",
       "sameAs": ["https://www.youtube.com/@chungkhoanhuynguyen"], "knowsAbout": ["Chứng khoán", "Báo cáo tài chính", "Quản trị rủi ro"]}}]))
_LH = (page("lien-he.html", "Liên hệ | Chứng Khoán Huy Nguyễn",
     "Thông tin liên hệ Chứng Khoán Huy Nguyễn: Zalo, nhóm cộng đồng, kênh YouTube.",
     "Liên hệ", ["<p>Mọi góp ý về nội dung, báo lỗi số liệu hoặc trao đổi hợp tác, anh chị có thể liên hệ:</p>",
     "<ul><li>Zalo: <a href='https://zalo.me/0365188286' rel='noopener'>0365.188.286</a> (Huy Nguyễn)</li><li>Nhóm Zalo cộng đồng: <a href='https://zalo.me/g/jbnbiq994' rel='noopener'>zalo.me/g/jbnbiq994</a></li><li>YouTube: <a href='https://www.youtube.com/@chungkhoanhuynguyen' rel='noopener'>@chungkhoanhuynguyen</a></li><li>Website: chungkhoanhuynguyen.com</li></ul>",
     "<p>Thời gian phản hồi thường trong ngày làm việc. Website không yêu cầu và không bao giờ hỏi mật khẩu, mã OTP hay thông tin thẻ của anh chị.</p>"]))
_lp = os.path.join(ROOT, "lien-he.html"); _lt = open(_lp, encoding="utf-8").read()
if 'name="robots"' not in _lt: open(_lp, "w", encoding="utf-8").write(_lt.replace("<title>", '<meta name="robots" content="noindex,follow"><title>', 1))
EXTRA.append(page("chinh-sach-bao-mat.html", "Chính sách bảo mật | Chứng Khoán Huy Nguyễn",
     "Chính sách bảo mật của chungkhoanhuynguyen.com: dữ liệu thu thập, cookie, quảng cáo của bên thứ ba (Google), liên kết ngoài và quyền của người dùng.",
     "Chính sách bảo mật", ["<p>Cập nhật: 02/01/2027. Chính sách này mô tả cách chungkhoanhuynguyen.com xử lý thông tin khi anh chị truy cập website.</p>",
     "<h2>1. Thông tin chúng tôi thu thập</h2><p>Website không có tài khoản đăng nhập và không yêu cầu nhập thông tin cá nhân. Máy chủ lưu trữ và các dịch vụ thống kê có thể ghi nhận thông tin kỹ thuật như địa chỉ IP, loại trình duyệt, thiết bị, trang đã xem và thời gian truy cập, nhằm vận hành và cải thiện website. Website cũng ghi nhận tên kênh đưa anh chị tới (ví dụ YouTube, Zalo, Google) để biết kênh nào hữu ích.</p><p>Danh sách mã theo dõi và bản lưu để xem khi mất mạng chỉ nằm trong trình duyệt của anh chị. Xóa dữ liệu trình duyệt thì các mục này cũng mất.</p>",
     "<h2>2. Cookie và quảng cáo</h2><ul><li>Website có thể hiển thị quảng cáo của bên thứ ba, bao gồm Google. Các nhà cung cấp bên thứ ba, trong đó có Google, sử dụng cookie để phân phát quảng cáo dựa trên các lần truy cập trước của người dùng vào website này hoặc các website khác.</li><li>Việc Google sử dụng cookie quảng cáo cho phép Google và đối tác hiển thị quảng cáo phù hợp với anh chị.</li><li>Anh chị có thể tắt quảng cáo được cá nhân hóa tại <a href='https://adssettings.google.com' rel='noopener'>Cài đặt quảng cáo của Google</a>, hoặc tìm hiểu thêm tại <a href='https://policies.google.com/technologies/ads' rel='noopener'>chính sách quảng cáo của Google</a>.</li><li>Anh chị có thể chặn hoặc xóa cookie trong cài đặt trình duyệt.</li></ul>",
     "<h2>3. Liên kết ngoài</h2><p>Website có liên kết tới YouTube, Zalo, công ty chứng khoán và các trang khác. Chúng tôi không chịu trách nhiệm về chính sách bảo mật của các trang đó.</p>",
     "<h2>4. Trẻ em</h2><p>Nội dung dành cho người trưởng thành tìm hiểu đầu tư, không hướng tới trẻ em dưới 16 tuổi.</p>",
     "<h2>5. Miễn trừ trách nhiệm</h2><p>Nội dung trên website là kiến thức và quan điểm cá nhân, không phải khuyến nghị mua bán chứng khoán. Nhà đầu tư tự chịu trách nhiệm với quyết định của mình.</p>",
     "<h2>6. Liên hệ</h2><p>Mọi câu hỏi về chính sách này, xem trang <a href='/lien-he.html'>Liên hệ</a>.</p>"]))

# 5) Thế giới & hàng hóa (data/wm.bin do world.py cập nhật)
try:
    WM = D("data/wm.bin") or {}
except Exception:
    WM = {}
if WM.get("s"):
    import datetime as _dt
    _E = _dt.date(1970, 1, 1)
    def _ago(t, c, days):
        lim = t[-1] - days
        for i in range(len(t) - 1, -1, -1):
            if t[i] <= lim: return (c[-1] / c[i] - 1) * 100 if c[i] else None
        return None
    GN = {"hh": "Hàng hóa", "my": "Chứng khoán Mỹ", "a": "Châu Á", "ls": "USD & lãi suất", "ts": "Tiền số"}
    rows = {}
    for k, n, u, d, g, t, c in WM["s"]:
        if len(c) < 2: continue
        d1 = (c[-1] / c[-2] - 1) * 100 if c[-2] else None
        rows.setdefault(g, []).append(f"<tr><td>{e(n)}<br><small class='n'>{e(u)}</small></td><td class='r'><b>{nf(c[-1], d)}</b></td>"
            + "".join(f"<td class='r {'up' if (v or 0) >= 0 else 'dn'}'>{pc(v)}</td>" for v in (d1, _ago(t, c, 7), _ago(t, c, 30), _ago(t, c, 365))) + "</tr>")
    hdr = "<tr style='font-size:13px'><td><b>Tài sản</b></td><td class='r'><b>Giá</b></td><td class='r'><b>Phiên</b></td><td class='r'><b>1T</b></td><td class='r'><b>1Th</b></td><td class='r'><b>1N</b></td></tr>"
    body = ["<p>Giá đóng cửa gần nhất của chứng khoán Mỹ (Dow Jones, S&amp;P 500, Nasdaq), châu Á (Nikkei 225, KOSPI), dầu Brent, dầu WTI, vàng thế giới, Bitcoin, tỷ giá USD/VND, chỉ số USD (DXY) và lợi suất trái phiếu Mỹ 10 năm. "
            f"Cập nhật tự động nhiều lần mỗi ngày (lần gần nhất {e(WM.get('updated', ''))}).</p>", "<style>@media(max-width:480px){.mt{font-size:13px}.mt td,.mt th{padding:7px 3px}.mt small{font-size:11px}}</style>"]
    for g in ("my", "a", "hh", "ls", "ts"):
        if g in rows: body.append(f"<h2>{GN[g]}</h2><div style='overflow-x:auto'><table class='mt'>{hdr}{''.join(rows[g])}</table></div>")
    body += ["<p><small class='n'>1T = 1 tuần, 1Th = 1 tháng, 1N = 1 năm. Số liệu tham khảo, không phải khuyến nghị đầu tư.</small></p>",
             "<h2>Vì sao nhà đầu tư Việt Nam cần theo dõi thị trường thế giới?</h2><ul><li>Chứng khoán Mỹ giảm mạnh thường kéo tâm lý phiên sau ở châu Á và Việt Nam.</li><li>Giá dầu tác động cổ phiếu dầu khí, vận tải, hàng không; giá vàng phản ánh tâm lý phòng thủ.</li><li>DXY và lợi suất Mỹ tăng gây áp lực tỷ giá USD/VND và dòng vốn khối ngoại.</li></ul>",
             "<p>Đọc thêm: <a href='/f0/ty-gia-tang-anh-huong-co-phieu.html'>tỷ giá tăng ảnh hưởng cổ phiếu</a>, <a href='/f0/fed-tang-giam-lai-suat-tac-dong.html'>Fed tăng giảm lãi suất</a>, <a href='/#thegioi'>biểu đồ thế giới trên trang chủ</a>, <a href='/gia-vang-sjc-hom-nay.html'>giá vàng SJC hôm nay và chênh lệch</a>.</p>", CTA, NAV]
    EXTRA.append(page("the-gioi-hang-hoa.html", "Thị trường thế giới hôm nay: Dow Jones, S&P 500, dầu, vàng, Bitcoin | Chứng Khoán Huy Nguyễn",
         "Giá thế giới hôm nay: Dow Jones, S&P 500, Nasdaq, Nikkei, dầu Brent, WTI, vàng, Bitcoin, USD/VND, DXY. Thay đổi phiên, tuần, tháng, năm. Cập nhật tự động.",
         "Thị trường thế giới & hàng hóa hôm nay", body))

# ---- Trang tổng hợp KẾT QUẢ KINH DOANH QUÝ toàn thị trường (từ data/bctc/_tom.bin) ----
TOM = hncodec.load(os.path.join(ROOT, "data/bctc/_tom.bin"), {}) or {}
if len(TOM) >= 20:
    from collections import Counter
    dq = Counter(v["d"] for v in TOM.values()).most_common(1)[0][0]; QL = _ql(dq); QN = QL.replace("/", " năm ").replace("Q", "quý ")
    L = {t: v for t, v in TOM.items() if v.get("d") == dq and v.get("ln") is not None}
    tot = sum(v["ln"] for v in L.values()); up = sum(1 for v in L.values() if (v.get("yoy") or 0) > 0); dn = sum(1 for v in L.values() if v.get("yoy") is not None and v["yoy"] < 0)
    lo = sum(1 for v in L.values() if v["ln"] < 0)
    def nm(t): return e(S[t][2]) if t in S and S[t][2] and S[t][2] != t else ""
    _MADE = set(made)
    def row(t, v): return (f"<tr><td>{(chr(60)+'a href=\'/ma/'+t+'.html\'>'+chr(60)+'b>'+t+chr(60)+'/b>'+chr(60)+'/a>') if t in _MADE else (chr(60)+'b>'+t+chr(60)+'/b>')}<br><small class='n'>{nm(t)}</small></td><td class='r'>{_nt(v['ln'])}</td>"
                           f"<td class='r {'up' if (v.get('yoy') or 0) >= 0 else 'dn'}'>{'–' if v.get('yoy') is None else (('+' if v['yoy'] >= 0 else '−') + f'{abs(v[chr(121)+chr(111)+chr(121)]):.1f}'.replace('.', ',') + '%')}</td>"
                           f"<td class='r'>{_nt(v.get('ln4'))}</td><td class='r'>{'–' if v.get('roe') is None else f'{v[chr(114)+chr(111)+chr(101)]:.1f}'.replace('.', ',') + '%'}</td></tr>")
    HD = "<tr><td><b>Mã</b></td><td class='r'><b>Lãi sau thuế quý (tỷ)</b></td><td class='r'><b>So cùng kỳ</b></td><td class='r'><b>Lãi sau thuế 4 quý</b></td><td class='r'><b>ROE</b></td></tr>"
    def bang(tt, items): return f"<h2>{tt}</h2><div style='overflow-x:auto'><table class='mt'>{HD}" + "".join(row(t, v) for t, v in items) + "</table></div>"
    srt = sorted(L.items(), key=lambda x: -x[1]["ln"])
    gr = sorted([x for x in L.items() if x[1].get("yoy") is not None and x[1]["ln"] >= 50], key=lambda x: -x[1]["yoy"])
    nh = [x for x in srt if x[1].get("f") == "bank"]; ck = [x for x in srt if x[1].get("f") == "ck"]
    tl = f"Kết quả kinh doanh {QL}: lợi nhuận {len(L)} doanh nghiệp niêm yết"
    ds = f"Kết quả kinh doanh {QN} của {len(L)} doanh nghiệp: tổng lãi sau thuế {_nt(tot)} tỷ, {up} mã tăng, {dn} mã giảm. Xếp hạng lãi lớn nhất, tăng mạnh nhất, theo ngành."
    faqk = [(f"Kết quả kinh doanh {QN} có gì nổi bật?", f"{len(L)} doanh nghiệp đã có số liệu, tổng lợi nhuận sau thuế công ty mẹ khoảng {_nt(tot)} tỷ đồng; {up} doanh nghiệp tăng lãi so với cùng kỳ, {dn} doanh nghiệp giảm, {lo} doanh nghiệp lỗ."),
            (f"Doanh nghiệp nào lãi lớn nhất {QN}?", ", ".join(f"{t} ({_nt(v['ln'])} tỷ)" for t, v in srt[:5]) + "."),
            (f"Ngân hàng nào lãi nhiều nhất {QN}?", ", ".join(f"{t} ({_nt(v['ln'])} tỷ)" for t, v in nh[:5]) + "." if nh else "Chưa đủ số liệu.")]
    body = [f"<p>Tổng hợp tự động từ báo cáo tài chính hợp nhất {QN} của <b>{len(L)}</b> doanh nghiệp niêm yết: tổng lợi nhuận sau thuế công ty mẹ khoảng <b>{_nt(tot)} tỷ đồng</b>. "
            f"<b class='up'>{up}</b> doanh nghiệp tăng lãi so với cùng kỳ, <b class='dn'>{dn}</b> doanh nghiệp giảm, {lo} doanh nghiệp lỗ. Bấm vào mã để xem đầy đủ cân đối kế toán, kết quả kinh doanh, lưu chuyển tiền tệ 8 quý.</p>",
            bang(f"Top 20 doanh nghiệp lãi lớn nhất {QL}", srt[:20]),
            bang(f"Top 20 tăng trưởng lợi nhuận mạnh nhất {QL} (lãi từ 50 tỷ)", gr[:20]),
            bang(f"Ngân hàng: lợi nhuận {QL}", nh) if nh else "", bang(f"Công ty chứng khoán: lợi nhuận {QL}", ck) if ck else "",
            bang(f"Top 15 giảm lãi mạnh nhất {QL} (lãi từ 50 tỷ)", gr[::-1][:15]),
            # QL1 11/11: bảng 401 mã gập lại (trang điện thoại từ ~56.000px còn vài màn hình), máy tìm kiếm vẫn đọc được
            f"<h2>Toàn bộ {len(L)} doanh nghiệp (A–Z)</h2><details class='azd'><summary>Mở bảng {len(L)} doanh nghiệp</summary><div style='overflow-x:auto'><table class='mt'>{HD}" + "".join(row(t, v) for t, v in sorted(L.items())) + "</table></div></details>"
            "<style>.azd summary{cursor:pointer;display:block;padding:12px 16px;min-height:44px;border:1px solid var(--line);border-radius:12px;font-weight:700;margin:8px 0}"
            "@media(max-width:600px){.mt small.n{display:block;max-width:34vw;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}</style>",
            "<h2>Câu hỏi thường gặp</h2>" + "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faqk),
            "<p><small class='n'>LNST = lợi nhuận sau thuế công ty mẹ. ROE tính trên lợi nhuận 4 quý gần nhất / vốn chủ sở hữu. Số liệu tham khảo, không phải khuyến nghị mua bán. Đọc thêm <a href='/f0/cach-doc-bao-cao-tai-chinh.html'>cách đọc báo cáo tài chính</a>.</small></p>"]
    EXTRA.append(page("ket-qua-kinh-doanh-quy.html", tl[:68] + " | Chứng Khoán Huy Nguyễn", ds[:158], tl, body,
                      [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqk]}]))
# A5 (26/11 Phòng Web) Trang chốt /soi-ma-mien-phi.html cho mô tả video, Shorts: gõ mã → thẻ Soi 3 dòng (soima.js đọc data/bctc/_soi.bin) → gửi Zalo.
_n3 = len(hncodec.load(os.path.join(ROOT, "data/bctc/_soi.bin"), {}) or {})
body = ["<p>Anh chị đang cầm mã nào? Gõ mã vào ô dưới: web hiện ngay <b>Soi 3 dòng</b>, đèn xanh, vàng, đỏ cho 3 dòng báo cáo tài chính hay giấu rủi ro nhất. "
        f"Đọc xong vẫn rối thì bấm <b>Gửi qua Zalo</b>, em xem cùng anh chị, miễn phí. Hiện có dữ liệu cho {_n3} mã.</p>",
        "<form class='soima' id='soima' autocomplete='off'><label for='soima-m'>Mã cổ phiếu</label><div class='soima-r'><input id='soima-m' name='ma' maxlength='6' placeholder='VD: HPG' required pattern='[A-Za-z0-9]{3,6}' autocapitalize='characters' inputmode='text'><button type='submit'>Gửi qua Zalo</button></div><p id='soima-t' aria-live='polite'></p></form>",
        "<div id='soima-o' aria-live='polite'></div>",
        "<section id='td' class='td' aria-label='Mã của tôi'></section><script src='/theo-doi.js' defer></script>",   # C4 (Web 1/1/2027)
        "<h2>3 dòng được soi là gì?</h2><ol><li><b>Lỗ lũy kế so với vốn góp</b>: lỗ cộng dồn đã ăn vào bao nhiêu phần vốn chủ bỏ ra.</li><li><b>Lãi vay so với lợi nhuận trước lãi vay và thuế</b>: tiền lời làm ra phải trả ngân hàng bao nhiêu.</li><li><b>Dòng tiền kinh doanh 4 quý</b>: lãi trên giấy có thành tiền thật về két không.</li></ol>"
        "<p>Ngân hàng, công ty chứng khoán, bảo hiểm có cấu trúc khác nên dòng 2 và 3 ghi \"không áp dụng\". Số liệu lấy từ báo cáo tài chính hợp nhất doanh nghiệp công bố, kỳ ghi trên từng thẻ. Đây là công cụ đọc nhanh, không phải khuyến nghị mua bán.</p>",
        "<p>Đọc thêm: <a href='/f0/cach-doc-bao-cao-tai-chinh.html'>cách đọc báo cáo tài chính</a> · <a href='/ma/'>danh sách mã cổ phiếu</a> · <a href='/ket-qua-kinh-doanh-quy.html'>kết quả kinh doanh quý</a>.</p>",
        "<style>" + soi3.CSS + ".soima{margin:16px 0;padding:14px 16px;border:1px solid var(--gold);border-radius:12px;background:var(--panel);max-width:520px}.soima label{display:block;font-weight:800;margin-bottom:8px}"
        ".soima-r{display:flex;gap:8px}.soima input{flex:1 1 0;min-width:0;font-weight:700;font-size:18px;font-family:inherit;text-transform:uppercase;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--fg)}"
        ".soima button{flex:none;min-height:44px;padding:0 16px;border:0;border-radius:10px;background:#0068ff;color:#fff;font-weight:700;font-size:15px;font-family:inherit;cursor:pointer}#soima-t{margin:8px 0 0;font-size:14px;color:var(--mute)}#soima-t:empty{display:none}#soima-o{min-height:24px}.note{color:var(--mute)}</style>",
        "<script src='/soima.js' defer></script>",
        "<h2>Hỏi – đáp về công cụ soi mã</h2><h3>Soi mã cổ phiếu có mất phí không?</h3><p>Không. Anh chị gõ mã và xem kết quả ngay trên trình duyệt, không cần đăng ký, không cần đăng nhập. Muốn hỏi thêm thì bấm Gửi qua Zalo, em trả lời miễn phí.</p>"
        "<h3>Đèn đỏ có nghĩa là nên bán cổ phiếu?</h3><p>Không. Đèn chỉ cho biết dòng đó trên báo cáo tài chính cần đọc kỹ hơn, ví dụ lãi vay ăn nhiều lợi nhuận hay dòng tiền kinh doanh âm. Một doanh nghiệp có thể có đèn đỏ tạm thời vì đang đầu tư mở rộng. Đây là công cụ đọc nhanh, không phải khuyến nghị mua bán.</p>"
        f"<h3>Số liệu lấy ở đâu, cập nhật khi nào?</h3><p>Số lấy từ báo cáo tài chính hợp nhất doanh nghiệp công bố; mỗi thẻ ghi rõ kỳ báo cáo. Dữ liệu được làm mới khi doanh nghiệp nộp báo cáo quý mới. Hiện có {_n3} mã; xem đầy đủ giá, P/E, P/B, ROE từng mã trong <a href='/ma/'>danh sách mã cổ phiếu</a> và cách đọc từng chỉ số trong <a href='/f0/'>cẩm nang F0</a>.</p>", CTA]
EXTRA.append(page("soi-ma-mien-phi.html", "Soi mã cổ phiếu miễn phí: Soi 3 dòng báo cáo tài chính | Chứng Khoán Huy Nguyễn",
     f"Gõ mã cổ phiếu, xem ngay đèn xanh vàng đỏ cho 3 dòng BCTC: lỗ lũy kế, lãi vay, dòng tiền kinh doanh. {_n3} mã. Gửi Zalo để được soi cùng, miễn phí.",
     "Soi mã cổ phiếu miễn phí", body))
# B1 (Phòng Web 28/11): trang giá vàng SJC hôm nay + chênh lệch thế giới. Khối số giữa <!--sjc--> do sjc.py cập nhật 4 lần/ngày.
import sjc as _sjc
_SJ = hncodec.load(os.path.join(ROOT, "data/sjc.bin"), {}) or {}
if _SJ.get("ban"):
    faqv = [("Giá vàng SJC hôm nay bao nhiêu?", f"Lúc {_SJ['gio']} ngày {_SJ['ngay']}, vàng miếng SJC mua vào {_sjc._f1(_SJ['mua'])} triệu đồng/lượng, bán ra {_sjc._f1(_SJ['ban'])} triệu đồng/lượng (nguồn {_SJ['nguon']})."),
            ("Vàng SJC đắt hơn vàng thế giới bao nhiêu?", f"Cùng thời điểm, giá vàng thế giới quy đổi theo tỷ giá là {_sjc._f1(_SJ['tg'])} triệu đồng/lượng (chưa gồm thuế, phí), nên vàng miếng SJC bán ra cao hơn {_sjc._f1(_SJ['chenh'])} triệu đồng/lượng, tức {str(_SJ['chenh_pct']).replace('.', ',')}%."),
            ("Giá thế giới quy đổi được tính thế nào?", "Lấy giá vàng thế giới (USD/ounce) nhân tỷ giá USD/VND, nhân 1,2057 (1 lượng = 37,5 gram = 1,2057 ounce). Con số này chưa gồm thuế nhập khẩu, phí gia công và vận chuyển nên chỉ dùng để so mức chênh."),
            ("Vì sao mua vàng xong bán lại ngay thì lỗ?", f"Vì giá mua vào của cửa hàng thấp hơn giá bán ra. Hôm nay khoảng cách này là {_sjc._f1(_SJ['ban'] - _SJ['mua'])} triệu đồng/lượng: mua 1 lượng giá {_sjc._f1(_SJ['ban'])} triệu, bán lại ngay chỉ nhận {_sjc._f1(_SJ['mua'])} triệu.")]
    body = ["<p>Bảng giá <b>vàng miếng SJC</b> mua vào, bán ra và mức <b>chênh lệch so với giá vàng thế giới</b> quy đổi theo tỷ giá. Số liệu tự cập nhật 4 lần mỗi ngày làm việc, kèm lịch sử để anh chị thấy khoảng chênh đang rộng ra hay hẹp lại.</p>",
            "<style>" + _sjc.CSS_VG + "</style><!--sjc-->" + _sjc.khoi(_SJ) + "<!--/sjc-->",
            "<h2>Mức chênh lệch nói lên điều gì?</h2><p>Chênh lệch là phần người mua vàng miếng trong nước trả cao hơn giá vàng thế giới cùng lúc. Khi chênh lệch rộng, người mua đang chịu thêm một khoản ngoài giá vàng; nếu khoảng chênh thu hẹp lại, giá trong nước có thể đứng yên hoặc giảm dù vàng thế giới tăng. Vì vậy, ngoài giá bán ra, nên nhìn cả mức chênh và khoảng mua vào – bán ra trước khi quyết định.</p>",
            "<h2>Câu hỏi thường gặp</h2>" + "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faqv),
            "<p>Đọc thêm: <a href='/f0/chenh-lech-gia-vang-trong-nuoc-va-the-gioi.html'>vì sao vàng trong nước chênh thế giới</a> · <a href='/f0/mua-vang-dinh-lo-bao-nhieu.html'>mua vàng đỉnh lỗ bao nhiêu</a> · <a href='/f0/gia-vang-va-chung-khoan.html'>giá vàng và chứng khoán</a> · <a href='/the-gioi-hang-hoa.html'>giá vàng thế giới, dầu, USD hôm nay</a>.</p>",
            "<p><small class='n'>Số liệu tham khảo, ghi rõ nguồn và giờ cập nhật; không phải khuyến nghị mua bán vàng.</small></p>", CTA, NAV]
    EXTRA.append(page(_sjc.TRANG, "Giá vàng SJC hôm nay, chênh lệch với thế giới bao nhiêu? | Chứng Khoán Huy Nguyễn",
         f"Giá vàng miếng SJC hôm nay {_SJ['ngay']}: mua vào, bán ra, giá thế giới quy đổi và mức chênh lệch (triệu đồng/lượng), lịch sử từng ngày. Cập nhật 4 lần/ngày."[:158],
         "Giá vàng SJC hôm nay và chênh lệch với thế giới", body,
         [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqv]}]))
# C1 (Phòng Web 28/11): máy tính vay mua nhà, đất. Ô nhập + /vay.js tính trên máy khách; bảng ví dụ tĩnh cho máy tìm kiếm và khi tắt JS.
def _lich(P, n, m1, r1, r2, deu=True):
    du, tl, R = P, 0, []
    for k in range(1, n + 1):
        r = (r1 if k <= m1 else r2) / 1200; lai = du * r
        goc = P / n if deu else ((du * r / (1 - (1 + r) ** -(n - k + 1)) if r else du / (n - k + 1)) - lai)
        if k == n: goc = du
        du -= goc; tl += lai; R.append((k, goc + lai, goc, lai, max(du, 0)))
    return R, tl
_R, _TL = _lich(2e9, 240, 24, 7, 11)
_t = lambda x: nf(x / 1e6, 1).replace(",0", "")
_fi = lambda i, l, v, x="": f"<label for='{i}'>{l}<input id='{i}' inputmode='decimal' value='{v}'{x}></label>"
faqc = [("Vay 2 tỷ trong 20 năm mỗi tháng trả bao nhiêu?", f"Ví dụ trả gốc đều, lãi ưu đãi 7%/năm trong 24 tháng rồi 11%/năm: tháng đầu trả khoảng {_t(_R[0][1])} triệu đồng, tháng 25 (hết ưu đãi) khoảng {_t(_R[24][1])} triệu, tổng tiền lãi cả kỳ khoảng {_t(_TL)} triệu. Lãi suất thật tùy ngân hàng, nhập số của mình vào máy tính để xem."),
        ("Trả gốc đều và trả đều hằng tháng khác nhau thế nào?", "Trả gốc đều: mỗi tháng trả cùng một phần gốc, lãi tính trên dư nợ còn lại nên tháng đầu trả nhiều nhất rồi giảm dần, tổng lãi ít hơn. Trả đều: tổng tiền mỗi tháng như nhau (khi lãi không đổi), tháng đầu nhẹ hơn nhưng tổng lãi cao hơn."),
        ("Vì sao hết thời gian ưu đãi tiền trả tăng mạnh?", "Sau ưu đãi, lãi chuyển sang thả nổi, thường bằng lãi cơ sở của ngân hàng cộng một biên độ. Dư nợ lúc đó vẫn còn lớn nên lãi tăng vài điểm phần trăm là tiền trả mỗi tháng tăng ngay."),
        ("Tiền trả nợ bao nhiêu phần thu nhập là an toàn?", "Phép thử nợ của Chứng Khoán Huy Nguyễn dùng mốc 30% thu nhập cho tháng trả cao nhất, kèm câu hỏi: thu nhập giảm một nửa thì còn trả nổi 6 tháng không? Đây là mốc tự kiểm tra, không phải quy định của ngân hàng.")]
body = ["<p>Nhập số tiền vay, số năm, lãi ưu đãi và lãi thả nổi: máy tính hiện ngay <b>tiền trả tháng đầu</b>, <b>tiền trả khi hết ưu đãi</b>, tổng tiền lãi và tỷ lệ trên thu nhập. Tính trên máy của anh chị, không gửi số đi đâu.</p>",
        "<form class='vayf' id='vayf' autocomplete='off'>" + _fi("vay-so", "Số tiền vay (triệu đồng)", "2.000") + _fi("vay-nam", "Thời hạn (năm)", "20")
        + _fi("vay-ud", "Lãi ưu đãi (%/năm)", "7") + _fi("vay-ud-thang", "Số tháng ưu đãi", "24") + _fi("vay-tn", "Lãi thả nổi sau ưu đãi (%/năm)", "11")
        + _fi("vay-thu", "Thu nhập gia đình/tháng (triệu, không bắt buộc)", "40")
        + "<label for='vay-kieu'>Cách trả<select id='vay-kieu'><option value='goc'>Gốc đều, lãi giảm dần</option><option value='deu'>Trả đều mỗi tháng</option></select></label></form>",
        f"<div id='vay-o' aria-live='polite'><p>Ví dụ vay 2 tỷ, 20 năm, ưu đãi 7%/năm 24 tháng rồi 11%/năm, trả gốc đều: tháng đầu {_t(_R[0][1])} triệu, tháng 25 {_t(_R[24][1])} triệu, tổng lãi {_t(_TL)} triệu.</p></div>",
        "<p class='vgt'>Số mặc định chỉ là ví dụ để minh họa, không phải lãi suất của ngân hàng nào. Anh chị nhập lãi suất trong hợp đồng hoặc bảng lãi ngân hàng báo cho mình.</p>",
        "<h2>Câu hỏi thường gặp</h2>" + "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faqc),
        "<p>Có số tiền trả mỗi tháng rồi? Làm tiếp <a href='/phep-thu-no.html'><b>phép thử nợ 3 câu</b></a> để biết khoản vay có quá sức nhà mình không.</p>",
        "<p>Đọc thêm: <a href='/chu-de/nha-dat-va-vay.html'>chủ đề nhà đất và vay</a> · <a href='/gia-vang-sjc-hom-nay.html'>giá vàng SJC hôm nay</a> · <a href='/f0/'>cẩm nang tài chính cho người mới</a> · <a href='/the-gioi-hang-hoa.html'>lãi suất Mỹ, USD hôm nay</a>.</p>",
        "<style>.vayf{display:grid;grid-template-columns:1fr 1fr;gap:10px 14px;margin:16px 0;padding:14px 16px;border:1px solid var(--gold);border-radius:12px;background:var(--panel)}"
        ".vayf label{display:flex;flex-direction:column;gap:4px;font-size:14px;font-weight:600;color:var(--mute)}.vayf input,.vayf select{font-family:inherit;font-size:17px;font-weight:700;line-height:1.3;padding:10px 12px;min-height:44px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--fg);width:100%;min-width:0}"
        ".vk{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:12px 0}.vk>div{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 12px}.vk .k{margin:0;font-size:13px;color:var(--mute)}.vk .v{margin:0;font-size:21px;font-weight:800;font-variant-numeric:tabular-nums}.vk .v.do{color:#c0392b}"
        ".xau{border-left:4px solid #c0392b;padding:6px 12px;background:var(--panel)}.tot{border-left:4px solid #0a8a4a;padding:6px 12px;background:var(--panel)}.vgt{font-size:13px;color:var(--mute)}"
        "@media(max-width:600px){.vayf{grid-template-columns:1fr}.vk{grid-template-columns:1fr 1fr}.vk .v{font-size:18px}}</style><script src='/vay.js' defer></script>", CTA, NAV]
EXTRA.append(page("may-tinh-vay-mua-nha.html", "Máy tính vay mua nhà, đất: trả mỗi tháng bao nhiêu? | Chứng Khoán Huy Nguyễn",
     "Tính tiền trả mỗi tháng khi vay mua nhà, đất: lãi ưu đãi, lãi thả nổi, trả gốc đều hoặc trả đều, tổng tiền lãi và tỷ lệ trên thu nhập. Miễn phí, không cần đăng ký.",
     "Máy tính vay mua nhà, đất", body,
     [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqc]}]))
# C2 (Phòng Web 29/11): phép thử nợ 3 câu, /no.js tính trên máy khách; ví dụ tĩnh cho máy tìm kiếm và khi tắt JS.
_nfi = lambda i, l, v: f"<label for='{i}'>{l}<input id='{i}' inputmode='decimal' value='{v}'></label>"
faqn = [("Phép thử nợ 3 câu là gì?", "Ba câu tự hỏi trước khi vay hoặc khi đang có nợ: (1) thu nhập giảm một nửa thì tiền dự phòng đỡ được mấy tháng; (2) tiền trả nợ mỗi tháng có quá 30% thu nhập không; (3) nếu phải bán gấp tài sản thì trả hết nợ còn lại bao nhiêu."),
        ("Vì sao lấy mốc 6 tháng và 30%?", "Đây là mốc tự kiểm tra Chứng Khoán Huy Nguyễn dùng: 6 tháng là khoảng thời gian thường cần để tìm việc mới hoặc xoay xở khi thu nhập giảm; 30% thu nhập cho tiền trả nợ để còn chỗ cho chi tiêu và tiết kiệm. Không phải quy định của ngân hàng."),
        ("Vì sao bán gấp lại phải hạ giá?", "Bán nhà, đất, xe hay cổ phiếu trong lúc cần tiền gấp thường phải chấp nhận giá thấp hơn giá thị trường để bán được nhanh. Mặc định máy tính giả sử hạ 20%, anh chị chỉnh theo tài sản của mình."),
        ("Số liệu tôi nhập có bị gửi đi đâu không?", "Không. Phép tính chạy ngay trên điện thoại hoặc máy tính của anh chị, trang không lưu và không gửi số liệu đi đâu.")]
body = ["<p>Ba câu hỏi giúp cả nhà biết khoản nợ đang nằm ở vùng an toàn hay không: <b>thu nhập giảm một nửa còn trả nổi 6 tháng?</b>, <b>trả nợ có quá 30% thu nhập?</b>, <b>bán gấp tài sản thì trả hết nợ còn bao nhiêu?</b> Nhập số của nhà mình, đèn xanh, vàng, đỏ hiện ngay.</p>",
        "<form class='vayf' id='nof' autocomplete='off'>" + _nfi("no-thu", "Thu nhập gia đình/tháng (triệu)", "40") + _nfi("no-tra", "Tiền trả nợ/tháng, gốc + lãi (triệu)", "18")
        + _nfi("no-chi", "Chi tiêu thiết yếu/tháng, chưa tính trả nợ (triệu)", "15") + _nfi("no-tm", "Tiền mặt, tiết kiệm rút được ngay (triệu)", "100")
        + _nfi("no-ts", "Tài sản bán được: nhà, đất, xe, cổ phiếu (triệu)", "3.000") + _nfi("no-du", "Dư nợ còn lại (triệu)", "1.800")
        + _nfi("no-gg", "Bán gấp phải hạ giá (%)", "20") + "</form>",
        "<div id='no-o' aria-live='polite'><p>Ví dụ: thu nhập 40 triệu, trả nợ 18 triệu, chi thiết yếu 15 triệu, dự phòng 100 triệu. Thu nhập giảm còn 20 triệu thì mỗi tháng thiếu 13 triệu, tiền dự phòng đỡ được khoảng 7,7 tháng. Trả nợ bằng 45% thu nhập, vượt mốc 30%. Bán gấp tài sản 3 tỷ hạ giá 20% thu 2,4 tỷ, cộng dự phòng trừ dư nợ 1,8 tỷ còn 700 triệu.</p></div>",
        "<p class='vgt'>Số mặc định chỉ là ví dụ minh họa. Đây là mốc tự kiểm tra cho gia đình, không phải quy định của ngân hàng hay lời khuyên vay, trả nợ hoặc mua bán tài sản.</p>",
        "<h2>Đọc kết quả thế nào?</h2><ul><li><b>Câu 1</b>: xanh khi tiền dự phòng đỡ được từ 6 tháng trở lên (hoặc thu nhập giảm nửa vẫn đủ), vàng từ 3 đến dưới 6 tháng, đỏ dưới 3 tháng.</li><li><b>Câu 2</b>: xanh khi trả nợ không quá 30% thu nhập, vàng tới 50%, đỏ trên 50%.</li><li><b>Câu 3</b>: xanh khi bán gấp vẫn trả hết nợ và còn dư, vàng khi phần dư dưới 20% dư nợ, đỏ khi bán hết vẫn chưa đủ trả nợ.</li></ul>",
        "<p>Sắp vay mua nhà? Tính trước tiền trả mỗi tháng và tiền trả khi hết ưu đãi bằng <a href='/may-tinh-vay-mua-nha.html'>máy tính vay mua nhà, đất</a>, rồi đưa con số đó vào phép thử ở trên.</p>",
        "<h2>Câu hỏi thường gặp</h2>" + "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faqn),
        "<p>Đọc thêm: <a href='/chu-de/nha-dat-va-vay.html'>chủ đề nhà đất và vay</a> · <a href='/f0/het-uu-dai-lai-suat-vay-mua-nha.html'>hết ưu đãi lãi suất vay mua nhà</a> · <a href='/f0/'>cẩm nang tài chính cho người mới</a>.</p>",
        "<style>.vayf{display:grid;grid-template-columns:1fr 1fr;gap:10px 14px;margin:16px 0;padding:14px 16px;border:1px solid var(--gold);border-radius:12px;background:var(--panel)}"
        ".vayf label{display:flex;flex-direction:column;gap:4px;font-size:14px;font-weight:600;color:var(--mute)}.vayf input{font-family:inherit;font-size:17px;font-weight:700;line-height:1.3;padding:10px 12px;min-height:44px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--fg);width:100%;min-width:0}"
        ".nt{display:flex;gap:12px;align-items:flex-start;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:10px 0}.nt b{display:block;font-size:16px}.nt p{margin:4px 0 0;font-size:15px}"
        ".nd{flex:none;width:18px;height:18px;border-radius:50%;margin-top:4px}.nd-xanh{background:#0a8a4a}.nd-vang{background:#d4a017}.nd-do{background:#c0392b}.nd-xam{background:#9aa4bb}.nt-do{border-left:4px solid #c0392b}.nt-vang{border-left:4px solid #d4a017}.nt-xanh{border-left:4px solid #0a8a4a}"
        ".vgt{font-size:13px;color:var(--mute)}@media(max-width:600px){.vayf{grid-template-columns:1fr}}</style><script src='/no.js' defer></script>", CTA, NAV]
EXTRA.append(page("phep-thu-no.html", "Phép thử nợ 3 câu: nhà mình nợ bao nhiêu là quá sức? | Chứng Khoán Huy Nguyễn",
     "Tự kiểm tra khoản nợ gia đình bằng 3 câu: thu nhập giảm nửa còn trả nổi 6 tháng, trả nợ có quá 30% thu nhập, bán gấp tài sản còn bao nhiêu. Miễn phí.",
     "Phép thử nợ của nhà mình", body,
     [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqn]}]))
# C3 + B2 (Phòng Web 24/12): so sánh 100 triệu (data/ss100.json, thêm 1 dòng mỗi tháng; điểm cuối tự lấy VNINDEX + SJC mới nhất)
# và bảng lãi suất tiết kiệm (data/ls_tiet_kiem.json, cập nhật mỗi thứ Hai). /tien.js tính trên máy khách.
import calendar as _cal
_FORM = (".vayf{display:grid;grid-template-columns:1fr 1fr;gap:10px 14px;margin:16px 0;padding:14px 16px;border:1px solid var(--gold);border-radius:12px;background:var(--panel)}"
         ".vayf label{display:flex;flex-direction:column;gap:4px;font-size:14px;font-weight:600;color:var(--mute)}.vayf input,.vayf select{font-family:inherit;font-size:17px;font-weight:700;line-height:1.3;padding:10px 12px;min-height:44px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--fg);width:100%;min-width:0}"
         ".vk{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:12px 0}.vk>div{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 12px}.vk .k{margin:0;font-size:13px;line-height:1.5;color:var(--mute)}.vk .v{margin:0;font-size:21px;font-weight:800;font-variant-numeric:tabular-nums}"
         ".vgt{font-size:13px;color:var(--mute);line-height:1.6}.vg{margin:18px 0}.vg svg{width:100%;height:auto;display:block}.vg text{font-size:13px;fill:var(--mute)}.vg .gl{stroke:var(--line)}.vg polyline{fill:none;stroke-width:2.5;stroke-linejoin:round}"
         ".vg .s0{stroke:#0a8a4a}.vg .s1{stroke:var(--gold)}.vg .s2{stroke:var(--acc)}.vg figcaption{font-size:13px;color:var(--mute)}.vg i{display:inline-block;width:12px;height:3px;margin:0 6px 3px 10px;vertical-align:middle}.vg .c0{background:#0a8a4a}.vg .c1{background:var(--gold)}.vg .c2{background:var(--acc)}"
         "@media(max-width:600px){.vayf{grid-template-columns:1fr}.vk .v{font-size:18px}.ss3{grid-template-columns:1fr}.ss3>div{display:grid;grid-template-columns:1fr auto;align-items:center;column-gap:12px}.ss3 .v{grid-row:1/3;grid-column:2}.vg text{font-size:20px}}")
_faq = lambda q: [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": b}} for a, b in q]}]
_fq = lambda q: "<h2>Câu hỏi thường gặp</h2>" + "".join(f"<h3>{e(a)}</h3><p>{e(b)}</p>" for a, b in q)
_n1 = lambda x, d=1: nf(x, d)
_js = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))
_LS = _js("data/ls_tiet_kiem.json"); _NH = _LS["nh"]; _lsd = dmy(_LS["ngay"])
_l12 = sorted(r[2] for r in _NH); _tv = (_l12[(len(_l12) - 1) // 2] + _l12[len(_l12) // 2]) / 2
_lscu = (now.date() - datetime.date.fromisoformat(_LS["ngay"])).days > 7
_SS = _js("data/ss100.json")["t"]
_ON = _LS.get("on") or {}; _ond = dmy(_LS["on_ngay"]) if _ON else ""   # lãi gửi online (Web 1/1/2027), quá 14 ngày thì ghi chờ cập nhật
_oncu = bool(_ON) and (now.date() - datetime.date.fromisoformat(_LS["on_ngay"])).days > 14
_onh = [(n, b, _ON[n][1]) for n, a, b in _NH if n in _ON]; _onc = sum(1 for _, b, o in _onh if o > b)
_p = lambda x: nf(x, 2)

# ---- B2
_max, _min = _NH[0], _NH[-1]
_nn = [r for r in _NH if r[0] in ("Agribank", "BIDV", "VietinBank", "Vietcombank")]
_nnt = nf(_nn[0][2], 2) if len({r[2] for r in _nn}) == 1 else f"{nf(min(r[2] for r in _nn), 2)}–{nf(max(r[2] for r in _nn), 2)}"
_theonam = [(y, [r[4] for r in _SS if r[0][:4] == str(y)]) for y in range(2017, int(_SS[-1][0][:4]) + 1)]
fql = [("Gửi 100 triệu kỳ hạn 12 tháng được bao nhiêu tiền lãi?", f"Theo bảng ngày {_lsd}, lãi gửi tại quầy kỳ 12 tháng từ {_p(_min[2])}% đến {_p(_max[2])}%/năm, tức 100 triệu được khoảng {_p(_min[2])} đến {_p(_max[2])} triệu đồng tiền lãi sau 1 năm, nhận lãi cuối kỳ."),
       ("Vì sao kỳ 6 tháng và 12 tháng chênh nhau nhiều?", "Mỗi ngân hàng cần vốn dài hay ngắn khác nhau. Trong bảng có nơi trả kỳ 6 tháng thấp hơn kỳ 12 tháng trên 2 điểm phần trăm, có nơi gần như bằng nhau. Nên xem đúng kỳ hạn mình định gửi."),
       ("Gửi online có lãi cao hơn tại quầy không?", (f"Phần lớn là có. So bảng tại quầy ngày {_lsd} với bảng online ngày {_ond}, kỳ 12 tháng: {_onc}/{len(_onh)} ngân hàng trả lãi online cao hơn. Ví dụ Vietcombank tại quầy {_p(next(b for n, b, o in _onh if n == 'Vietcombank'))}%, online {_p(_ON['Vietcombank'][1])}%/năm. Mức chênh thay đổi theo từng đợt, nên xem lại trên ứng dụng trước khi gửi." if _ON else "Nhiều ngân hàng cộng thêm lãi khi gửi qua ứng dụng, mức cộng thay đổi theo từng nơi và từng đợt. Bảng này là lãi tại quầy, nên hỏi thêm mức online trước khi gửi.")),
       ("Rút trước hạn thì sao?", "Thông thường phần rút trước hạn chỉ được tính lãi không kỳ hạn, rất thấp. Nếu có thể cần tiền sớm, nhiều người chia thành vài sổ với kỳ hạn khác nhau để không phải phá cả sổ lớn.")]
body = [f"<p>Bảng <b>lãi suất tiết kiệm tại quầy</b> của {len(_NH)} ngân hàng, kỳ hạn <b>6 tháng và 12 tháng</b>, xếp từ cao xuống thấp. Nhập số tiền định gửi để thấy ngay tiền lãi sau 1 năm ở từng nơi.</p>",
        f"<div class='vk'><div><p class='k'>Cao nhất, 12 tháng</p><p class='v'>{_p(_max[2])}%</p></div><div><p class='k'>Mức giữa, 12 tháng</p><p class='v'>{_p(_tv)}%</p></div><div><p class='k'>4 ngân hàng gốc nhà nước</p><p class='v'>{_nnt}%</p></div></div>",
        f"<p class='vgt'>Số liệu ngày {_lsd}. " + ("<b>Đang chờ cập nhật</b>, nên hỏi lại ngân hàng. " if _lscu else "") + "Nguồn: WiData tổng hợp từ bảng lãi niêm yết của ngân hàng. Khách cá nhân, tiền đồng, nhận lãi cuối kỳ." + (f" Cột online: bảng CafeF ngày {_ond}; tiền lãi trong bảng tính theo mức tại quầy" + (", <b>đang chờ cập nhật</b>" if _oncu else "") + "." if _ON else "") + "</p>",
        "<form class='vayf' autocomplete='off'><label for='ls-tien'>Số tiền gửi (triệu đồng)<input id='ls-tien' inputmode='decimal' value='100'></label></form>",
        "<h2>Bảng lãi suất tiết kiệm 6 tháng và 12 tháng</h2><div style='overflow-x:auto'><table class='mt' id='ls-b'><tr><td><b>Ngân hàng</b></td><td class='r'><b>6 tháng</b></td><td class='r'><b>12 tháng</b></td>" + ("<td class='r'><b>Online 12 tháng</b></td>" if _ON else "") + "<td class='r'><b>Lãi 1 năm (triệu)</b></td></tr>"
        + "".join(f"<tr><td>{e(n)}</td><td class='r'>{_p(a)}%</td><td class='r'><b>{_p(b)}%</b></td>" + (f"<td class='r'>{_p(_ON[n][1]) + '%' if n in _ON else '–'}</td>" if _ON else "") + f"<td class='r' data-r='{b}'>{_p(b)}</td></tr>" for n, a, b in _NH) + "</table></div>",
        (f"<p>Gửi qua ứng dụng, kỳ 12 tháng, <b>{_onc}/{len(_onh)} ngân hàng</b> trả lãi cao hơn tại quầy. Chênh nhiều nhất là {e(max(_onh, key=lambda x: x[2] - x[1])[0])}: thêm {_p(max(o - b for _, b, o in _onh))} điểm phần trăm, tức 100 triệu thêm khoảng {_p(max(o - b for _, b, o in _onh))} triệu đồng tiền lãi sau 1 năm.</p>" if _onc else "") + "<p class='vgt'>Các mức rao cao hơn hẳn bảng này thường kèm điều kiện: số tiền rất lớn, khách mới, hoặc chỉ áp dụng tháng đầu. Hỏi rõ điều kiện trước khi gửi.</p>",
        "<h2>Lãi suất 12 tháng của Vietcombank qua từng năm</h2><p>Nhìn lại để thấy lãi gửi không đứng yên: " + f"bình quân năm cao nhất là {_p(max(sum(v)/len(v) for _, v in _theonam))}%, thấp nhất là {_p(min(sum(v)/len(v) for _, v in _theonam))}%.</p>"
        "<div style='overflow-x:auto'><table class='mt'><tr><td><b>Năm</b></td><td class='r'><b>Bình quân</b></td><td class='r'><b>Thấp nhất</b></td><td class='r'><b>Cao nhất</b></td></tr>"
        + "".join(f"<tr><td>{y}{' (đến tháng ' + str(int(_SS[-1][0][5:7])) + ')' if y == int(_SS[-1][0][:4]) and _SS[-1][0][5:7] != '12' else ''}</td><td class='r'><b>{_p(sum(v)/len(v))}%</b></td><td class='r'>{_p(min(v))}%</td><td class='r'>{_p(max(v))}%</td></tr>" for y, v in _theonam[::-1])
        + "</table></div><p class='vgt'>Tính từ mức bình quân từng tháng. Nguồn: WiData.</p>",
        "<p>Muốn biết cùng số tiền đó nếu mua vàng hoặc đi theo VN-Index thì thành bao nhiêu? Xem <a href='/so-sanh-100-trieu.html'><b>100 triệu: tiết kiệm, vàng hay VN-Index</b></a>.</p>",
        _fq(fql),
        "<p>Đọc thêm: <a href='/f0/lai-suat-thuc-la-gi.html'>lãi suất thực là gì</a> · <a href='/f0/lai-suat-tiet-kiem-cuoi-nam-2026-10-phan-tram-so-500-trieu.html'>lãi suất rao 10% là của ai</a> · <a href='/f0/trai-phieu-ngan-hang-co-duoc-bao-hiem-tien-gui.html'>bảo hiểm tiền gửi</a> · <a href='/chu-de/lai-suat-tiet-kiem.html'>chủ đề lãi suất và tiết kiệm</a>.</p>",
        "<p><small class='n'>Số liệu tham khảo, có thể thay đổi trong ngày; không phải khuyến nghị gửi tiền ở ngân hàng nào.</small></p>",
        "<style>" + _FORM + "@media(max-width:600px){#ls-b td,#ls-b th{padding-left:6px;padding-right:6px}}</style><script src='/tien.js' defer></script>", CTA, NAV]
EXTRA.append(page("lai-suat-tiet-kiem-ngan-hang.html", "Lãi suất tiết kiệm ngân hàng 6 tháng, 12 tháng mới nhất | Chứng Khoán Huy Nguyễn",
     f"Bảng lãi suất tiết kiệm {len(_NH)} ngân hàng ngày {_lsd}: kỳ 12 tháng cao nhất {_p(_max[2])}%, mức giữa {_p(_tv)}%. Nhập số tiền, thấy ngay tiền lãi 1 năm.",
     "Lãi suất tiết kiệm ngân hàng: 6 tháng và 12 tháng", body, _faq(fql)))

# ---- C3
def _cuoi(m): y, k = int(m[:4]), int(m[5:7]); return f"{m}-{_cal.monthrange(y, k)[1]:02d}"
_T = [[_cuoi(r[0])] + r[1:] for r in _SS]
_vb = bars("VNINDEX")
if _vb and _SJ.get("mua"):
    _sd = "-".join(_SJ["ngay"].split("/")[::-1]); _vx = _vb[-1]
    _T = [r for r in _T if r[0] < min(_sd, _vx[0])] + [[min(_sd, _vx[0]), _vx[4], _SJ["mua"], _SJ["ban"], _SS[-1][4]]]
_od = lambda s: datetime.date.fromisoformat(s).toordinal()
def _gui(i, j):   # gửi 12 tháng, hết kỳ gửi tiếp cả gốc lẫn lãi theo lãi lúc đó; kỳ dở dang tính theo ngày (giống /tien.js)
    v, k = 1.0, i
    while k + 12 <= j and _od(_T[k + 12][0]) - _od(_T[k][0]) >= 360: v *= 1 + _T[k][4] / 100; k += 12
    return v * (1 + _T[k][4] / 100 * (_od(_T[j][0]) - _od(_T[k][0])) / 365)
_J = len(_T) - 1
def _ba(i): return 100 * _gui(i, _J), 100 * _T[_J][2] / _T[i][3], 100 * _T[_J][1] / _T[i][1]
_moc = [i for i, r in enumerate(_T) if r[0][5:7] == "12" and i < _J - 10]
_md = next(i for i, r in enumerate(_T) if r[0].startswith(f"{int(_T[_J][0][:4]) - 5}-12"))
_x = _ba(_md); _dc = dmy(_T[_J][0]); _dd = dmy(_T[_md][0])
_thg = [sum(1 for i in _moc if max(range(3), key=lambda k: _ba(i)[k]) == q) for q in range(3)]
_lo = min(100 * r[1] / _T[_md][1] for r in _T[_md:])
fqs = [("100 triệu gửi tiết kiệm 5 năm trước giờ thành bao nhiêu?", f"Gửi từ {_dd}, kỳ 12 tháng theo lãi Vietcombank, hết kỳ gửi tiếp cả gốc lẫn lãi, đến {_dc} thành khoảng {nf(_x[0], 1)} triệu đồng."),
       ("100 triệu mua vàng SJC 5 năm trước giờ thành bao nhiêu?", f"Mua theo giá bán ra ngày {_dd}, bán lại theo giá mua vào ngày {_dc} được khoảng {nf(_x[1], 1)} triệu đồng, đã trừ khoảng chênh mua vào và bán ra của tiệm vàng."),
       ("Đi theo VN-Index thì sao?", f"Cùng thời gian, 100 triệu đi đúng theo VN-Index thành khoảng {nf(_x[2], 1)} triệu đồng, chưa cộng cổ tức, chưa trừ phí và thuế. Trên đường đi có lúc chỉ còn {nf(_lo, 1)} triệu (tính theo cuối tháng)."),
       ("Vậy nên chọn kênh nào?", "Bảng chỉ cho thấy chuyện đã xảy ra, đổi mốc bắt đầu là thứ hạng đổi theo. Tiền cần dùng sớm, tiền dự phòng và tiền nhàn rỗi dài hạn có cách để khác nhau. Quá khứ không đảm bảo tương lai.")]
body = ["<p>Chọn số tiền và tháng bắt đầu: trang cho thấy số tiền đó <b>gửi tiết kiệm</b>, <b>mua vàng SJC</b> hoặc <b>đi theo VN-Index</b> đến nay thành bao nhiêu, và có lúc nào xuống thấp nhất còn bao nhiêu. Số thật trong quá khứ, không phải dự báo.</p>",
        "<form class='vayf' id='ssf' autocomplete='off'><label for='ss-tien'>Số tiền ban đầu (triệu đồng)<input id='ss-tien' inputmode='decimal' value='100'></label><label for='ss-thang'>Bắt đầu từ cuối tháng<select id='ss-thang'>"
        + "".join(f"<option value='{i}'{' selected' if i == _md else ''}>{int(r[0][5:7])}/{r[0][:4]}</option>" for i, r in enumerate(_T[:_J - 2])) + "</select></label></form>",
        f"<div id='ss-o' aria-live='polite' data-t='{json.dumps(_T, separators=(',', ':'))}'><p>Ví dụ 100 triệu từ {_dd} đến {_dc}: tiết kiệm {nf(_x[0], 1)} triệu, vàng SJC {nf(_x[1], 1)} triệu, VN-Index {nf(_x[2], 1)} triệu.</p></div>",
        f"<h2>100 triệu bắt đầu từ cuối mỗi năm, đến {_dc}</h2><div style='overflow-x:auto'><table class='mt'><tr><td><b>Từ cuối năm</b></td><td class='r'><b>Tiết kiệm</b></td><td class='r'><b>Vàng SJC</b></td><td class='r'><b>VN-Index</b></td></tr>"
        + "".join("<tr><td>" + _T[i][0][:4] + "</td>" + "".join(f"<td class='r'>{'<b>' if v == max(_ba(i)) else ''}{nf(v, 1)}{'</b>' if v == max(_ba(i)) else ''}</td>" for v in _ba(i)) + "</tr>" for i in _moc)
        + f"</table></div><p class='vgt'>Đơn vị: triệu đồng. Chữ đậm là cách cao nhất của dòng đó. Trong {len(_moc)} mốc này, tiết kiệm đứng đầu {_thg[0]} lần, vàng {_thg[1]} lần, VN-Index {_thg[2]} lần.</p>",
        "<h2>Tính thế nào?</h2><ul><li><b>Tiết kiệm</b>: kỳ 12 tháng, lãi bình quân tháng của Vietcombank lúc gửi; hết kỳ gửi tiếp cả gốc lẫn lãi theo lãi lúc đó. Kỳ đang gửi dở được tính lãi theo số ngày.</li><li><b>Vàng SJC</b>: mua theo giá bán ra của tiệm, tính lại theo giá mua vào của tiệm.</li><li><b>VN-Index</b>: theo điểm đóng cửa, chưa gồm cổ tức, phí và thuế. Người mua từng cổ phiếu riêng có thể lời hoặc lỗ khác xa chỉ số.</li></ul>",
        f"<p class='vgt'>Nguồn: WiData (VN-Index, giá vàng SJC, lãi suất huy động theo tháng từ 1/2017); điểm cuối ngày {_dc} lấy từ bảng giá và <a href='/gia-vang-sjc-hom-nay.html'>giá vàng SJC</a> trên web. Chưa trừ lạm phát.</p>",
        _fq(fqs),
        "<p>Đọc thêm: <a href='/lai-suat-tiet-kiem-ngan-hang.html'>lãi suất tiết kiệm các ngân hàng</a> · <a href='/f0/tich-san-co-phieu-hay-gui-tiet-kiem.html'>tích sản cổ phiếu hay gửi tiết kiệm</a> · <a href='/f0/mua-vang-dinh-lo-bao-nhieu.html'>mua vàng đỉnh lỗ bao nhiêu</a> · <a href='/f0/quy-du-phong-truoc-khi-dau-tu.html'>quỹ dự phòng</a>.</p>",
        "<p><small class='n'>Số liệu quá khứ để tham khảo, không phải khuyến nghị đầu tư.</small></p>",
        "<style>" + _FORM + "</style><script src='/tien.js' defer></script>", CTA, NAV]
EXTRA.append(page("so-sanh-100-trieu.html", "100 triệu: gửi tiết kiệm, mua vàng hay VN-Index? | Chứng Khoán Huy Nguyễn",
     "Chọn tháng bắt đầu, xem 100 triệu gửi tiết kiệm, mua vàng SJC hoặc đi theo VN-Index đến nay thành bao nhiêu, có lúc thấp nhất còn mấy. Số thật từ 2017.",
     "100 triệu: gửi tiết kiệm, mua vàng hay theo VN-Index?", body, _faq(fqs)))
# ---- C6 + C7 (Web 26/12): bản tin sáng 5 dòng + lịch sự kiện 7 ngày; info.yml chạy bts.py để thay khối số trong ngày
import bts
fqt = [("Bản tin cập nhật lúc nào?", "Trang tự cập nhật nhiều lần mỗi ngày làm việc, lần đầu thường trước 8 giờ sáng. Giờ cập nhật ghi ngay đầu trang, mỗi con số ghi ngày của nó."),
       ("Vì sao chứng khoán Mỹ ghi phiên hôm trước?", "Thị trường Mỹ đóng cửa khoảng 3 đến 4 giờ sáng giờ Việt Nam. Sáng nay anh chị đọc được là phiên của ngày hôm trước bên Mỹ."),
       ("Ngày giao dịch không hưởng quyền là gì?", "Là ngày bắt đầu mua cổ phiếu thì không còn nhận quyền của đợt đó, ví dụ cổ tức. Muốn nhận quyền phải mua trước ngày này.")]
body = ["<p>Năm dòng số cần biết trước giờ mở cửa: VN-Index, chứng khoán thế giới, vàng, USD và dầu, lãi suất. Bên dưới là lịch cổ tức, họp cổ đông 7 ngày tới. Chỉ có số đã xảy ra, không dự báo.</p>",
        "<!--bts-->" + bts.khoi() + "<!--/bts-->",
        "<p class='vgt'>Nguồn: dữ liệu giao dịch HOSE, giá quốc tế tổng hợp theo phiên, giá SJC, thông cáo của Fed, công bố thông tin của Sở Giao dịch. Xem kỹ hơn: <a href='/#thitruong'>thị trường hôm nay</a> · <a href='/the-gioi-hang-hoa.html'>thế giới và hàng hóa</a> · <a href='/gia-vang-sjc-hom-nay.html'>giá vàng SJC</a>.</p>",
        "<h2>Đang cầm mã có trong lịch?</h2><p>Gõ mã để xem đèn xanh, vàng, đỏ cho 3 dòng báo cáo tài chính hay giấu rủi ro nhất: <a href='/soi-ma-mien-phi.html'><b>soi mã miễn phí</b></a>.</p>",
        _fq(fqt), "<p><small class='n'>Thông tin tham khảo, không phải khuyến nghị đầu tư.</small></p>", bts.CSS, "<script src='/bts.js' defer></script>", CTA, NAV]
EXTRA.append(page(bts.TRANG, bts.tieu_de(), "Bản tin chứng khoán sáng: VN-Index phiên gần nhất, chứng khoán Mỹ và châu Á, giá vàng SJC, USD, dầu, lãi suất Fed, lịch cổ tức và họp cổ đông 7 ngày tới.",
     "Bản tin chứng khoán sáng", body, _faq(fqt)))
sp = os.path.join(ROOT, "sitemap.xml"); sm = open(sp, encoding="utf-8").read()
sm = re.sub(r"<url><loc>" + re.escape(B) + r"/(ma/[^<]*|thi-truong-chung-khoan-hom-nay\.html|dinh-gia-co-phieu\.html|tu-van-dau-tu-chung-khoan\.html|gioi-thieu\.html|tac-gia-huy-nguyen\.html|lien-he\.html|chinh-sach-bao-mat\.html|the-gioi-hang-hoa\.html|ket-qua-kinh-doanh-quy\.html|soi-ma-mien-phi\.html|gia-vang-sjc-hom-nay\.html|may-tinh-vay-mua-nha\.html|phep-thu-no\.html|lai-suat-tiet-kiem-ngan-hang\.html|so-sanh-100-trieu\.html|ban-tin-sang\.html|dich-vu-kenh-youtube\.html)</loc>.*?</url>\n", "", sm)
add = "".join(f"<url><loc>{u}</loc><lastmod>{LM[u[len(B):]][1]}</lastmod><changefreq>daily</changefreq><priority>0.9</priority></url>\n" for u in EXTRA) + f"<url><loc>{B}/ma/</loc><lastmod>{LM['/ma/'][1]}</lastmod><changefreq>daily</changefreq><priority>0.9</priority></url>\n" + \
      "".join(f"<url><loc>{B}/ma/{t}.html</loc><lastmod>{LM[f'/ma/{t}.html'][1]}</lastmod><changefreq>daily</changefreq><priority>0.7</priority></url>\n" for t in made)
sm = sm.replace("</urlset>", add + "</urlset>")
open(sp, "w", encoding="utf-8").write(sm)
# Web 10/12 (SEO_AUDIT mục 8): sitemap con theo nhóm để đo lập chỉ mục từng nhóm trong GSC; sitemap.xml vẫn đủ mọi URL (không đổi)
_grp = {"f0": [], "ma": [], "hoc": [], "trang": []}
for _u in re.findall(r"<url>.*?</url>", sm, re.S):
    _l = re.search(r"<loc>(.*?)</loc>", _u).group(1)[len(B):]
    _grp["f0" if _l.startswith("/f0/") else "ma" if _l.startswith("/ma/") else "hoc" if _l.startswith(("/hoc/", "/chu-de/")) else "trang"].append(_u)
for _k, _v in _grp.items():
    open(os.path.join(ROOT, f"sitemap-{_k}.xml"), "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(_v) + "\n</urlset>\n")
json.dump(LM, open(_LMP, "w", encoding="utf-8"), indent=0, sort_keys=True)
print("lastmod giu ngay cu:", sum(v[1] != today for v in LM.values()), "/", len(LM))
print("sitemap nhom:", {k: len(v) for k, v in _grp.items()})
print("ma:", len(made), "trang")
