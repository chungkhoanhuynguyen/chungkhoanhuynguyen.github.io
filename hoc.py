# Tạo trang bài học /hoc/*.html từ _hoc/videos.json cho các video đã ra mắt + cập nhật sitemap.xml
# Chạy: python hoc.py   (GitHub Actions chạy mỗi ngày 20:10 giờ VN)
import json, os, html, datetime
B = "https://chungkhoanhuynguyen.com"
YT = "https://www.youtube.com/@chungkhoanhuynguyen"
ROOT = os.path.dirname(os.path.abspath(__file__))
import re as _rw
def _wp(h):  # E5: dùng ảnh .webp (nhẹ ~45%) khi đã có tệp cạnh .jpg (_kiem/webp.py tạo)
    return _rw.sub(r'(<img\b[^>]*?\bsrc=")(/img/[^"]+?)\.jpg"', lambda m: m.group(1) + m.group(2) + ('.webp"' if os.path.exists(os.path.join(ROOT, m.group(2)[1:] + '.webp')) else '.jpg"'), h)
V = json.load(open(os.path.join(ROOT, "_hoc/videos.json"), encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) + datetime.timedelta(hours=7)
def _mo(L):  # QL1 23/12: hẹn ngày mở bài viết sẵn – trường "mo": "YYYY-MM-DD" (giờ VN), chưa tới ngày thì chưa sinh trang
    import datetime as _d
    n = (_d.datetime.now(_d.timezone.utc) + _d.timedelta(hours=7)).strftime("%Y-%m-%d")
    return [x for x in L if x.get("mo", "") <= n]
def live(v):
    # QL1 23/12: có "g" (giờ hẹn) thì mở trước 90 phút để link trong mô tả không bị 404 lúc video vừa lên
    # chỉ xuất bản khi đã có id YouTube và đã tới ngày ra mắt (video từ hàng chờ có id rỗng)
    return bool(v.get("id")) and bool(v.get("d")) and now >= datetime.datetime.fromisoformat(v["d"] + "T" + (v.get("g") or "20:00") + ":00") - datetime.timedelta(minutes=90 if v.get("g") else 0)
R = [v for v in V if live(v)]
# B4: gộp trang video trùng ý (trang phụ giữ nguyên, canonical về trang chính, không vào sitemap)
try: GOP = {k: g for k, g in json.load(open(os.path.join(ROOT, "_hoc/gop.json"), encoding="utf-8")).items() if not k.startswith("_")}
except Exception: GOP = {}
_RS = {v["slug"]: v for v in R}; GOP = {k: g for k, g in GOP.items() if k in _RS and g in _RS and g not in GOP}
GOPN = {}
for _k, _g in GOP.items(): GOPN.setdefault(_g, []).append(_k)
# R&D 29/11 (Google Search Central – VideoObject khuyến nghị "duration" ISO 8601): lấy độ dài từ data/view/hist.json (do_view.py ghi "dur")
try: _DUR = {k: h.get("dur") for k, h in json.load(open(os.path.join(ROOT, "data/view/hist.json"), encoding="utf-8")).items() if h.get("dur")}
except Exception: _DUR = {}
def _iso(i):
    s = _DUR.get(i)
    return {"duration": "PT%dM%dS" % (int(s) // 60, int(s) % 60)} if s else {}
# Nối 2 chiều video ↔ bài F0 (NV2 12/11): _f0/noi_video.json {KEY video: slug bài F0}
try: _NV = json.load(open(os.path.join(ROOT, "_f0/noi_video.json"), encoding="utf-8"))
except Exception: _NV = {}
_F0T = {x["slug"]: x["title"] for x in json.load(open(os.path.join(ROOT, "_f0/bai.json"), encoding="utf-8"))}
e = lambda s: html.escape(s or "", quote=True)
def dmy(d): y, m, dd = d.split("-"); return "%s/%s/%s" % (int(dd), int(m), y)
SER = ["LS", "TG", "BF", "KT"]
# B5 (Phòng Web 29/11): trang chủ đề (hub) /chu-de/<slug>.html gom bài F0 + bài học video + công cụ cùng chủ đề; bài liên kết ngược về hub
import re as _rx
CD = [("vang", "Vàng", "Giá vàng, vàng SJC và vàng trong danh mục: bài viết, video và công cụ",
       "Mọi thứ về vàng cho người đi làm: giá vàng SJC hôm nay và mức chênh với thế giới, mua vàng đỉnh lỗ bao nhiêu, vàng và chứng khoán đi cùng hay ngược chiều, nên giữ bao nhiêu phần tài sản bằng vàng.",
       r"(?<!đỏ, )vàng|\bsjc\b|gia-vang|vang-", [("/gia-vang-sjc-hom-nay.html", "Giá vàng SJC hôm nay và chênh lệch thế giới"), ("/so-sanh-100-trieu.html", "100 triệu: tiết kiệm, vàng hay VN-Index"), ("/the-gioi-hang-hoa.html", "Giá vàng thế giới, dầu, USD hôm nay")]),
      ("lai-suat-tiet-kiem", "Lãi suất & tiết kiệm", "Lãi suất tiết kiệm, lãi vay và tác động tới túi tiền, cổ phiếu",
       "Lãi suất quyết định tiền gửi sinh lời bao nhiêu, khoản vay nặng hay nhẹ và vì sao cổ phiếu lên xuống theo. Gom các bài về gửi tiết kiệm, lãi suất thực, Fed, lãi suất ngân hàng và so sánh tiết kiệm với tích sản cổ phiếu.",
       r"lãi suất|tiết kiệm|tiền gửi|lai-suat|tiet-kiem|tien-gui", [("/lai-suat-tiet-kiem-ngan-hang.html", "Lãi suất tiết kiệm ngân hàng 6 và 12 tháng"), ("/so-sanh-100-trieu.html", "100 triệu: tiết kiệm, vàng hay VN-Index"), ("/may-tinh-vay-mua-nha.html", "Máy tính vay mua nhà, đất"), ("/the-gioi-hang-hoa.html", "Lãi suất Mỹ, USD hôm nay")]),
      ("nha-dat-va-vay", "Nhà đất & vay", "Nhà đất, vay mua nhà và cổ phiếu bất động sản",
       "Trước khi vay mua nhà, đất: trả mỗi tháng bao nhiêu, hết ưu đãi tăng thêm bao nhiêu, nợ bao nhiêu là quá sức. Kèm các bài về rủi ro đất nền, cổ phiếu bất động sản và cách đọc báo cáo tài chính doanh nghiệp địa ốc.",
       r"nhà đất|bất động sản|vay mua|đất nền|chung cư|mua nhà|nha-dat|bat-dong-san|dat-nen|vay-mua|mua-nha|chung-cu", [("/may-tinh-vay-mua-nha.html", "Máy tính vay mua nhà, đất"), ("/phep-thu-no.html", "Phép thử nợ của nhà mình (3 câu)")]),
      ("tin-nong-tien-tui", "Tin nóng tiền túi", "Tin nóng kinh tế và ảnh hưởng tới túi tiền người đi làm",
       "Tin kinh tế nóng trong tuần kể lại bằng số liệu có nguồn: thuế, tỷ giá, giá gạo, cà phê, nợ xấu, lãi vay. Mỗi bài trả lời một câu: chuyện này làm túi tiền của anh chị thay đổi ra sao.",
       None, [("/the-gioi-hang-hoa.html", "Thế giới & hàng hóa hôm nay"), ("/gia-vang-sjc-hom-nay.html", "Giá vàng SJC hôm nay")])]
CDN = {c[0]: c[1] for c in CD}
CD_TIN = {"Tin nóng trong ngày", "Tin nóng kể chuyện", "Vĩ mô nóng"}
def chu_de(txt, series=""):
    t = (txt or "").lower(); o = [c[0] for c in CD if c[4] and _rx.search(c[4], t)]
    if series in CD_TIN: o.append("tin-nong-tien-tui")
    return o
def cd_li(ks): return "".join(f'<li><a href="/chu-de/{k}.html">Chủ đề: {e(CDN[k])}</a></li>' for k in ks)

CSS = """/* 20/12 Phong Web: phong du phong chinh co chu cho khop be ngang Be Vietnam Pro / Playfair (do bang Chromium) -> khi phong web tai xong chu khong nhay dong (Lighthouse: CLS 0,26-0,30 o /ma/, gia vang do 'Web font loaded') */
@font-face{font-family:BVPa;src:local('Arial'),local('ArialMT'),local('Helvetica'),local('Liberation Sans');font-weight:100 500;size-adjust:106.7%;ascent-override:93.7%;descent-override:24.8%;line-gap-override:0%}@font-face{font-family:BVPa;src:local('Arial Bold'),local('Arial-BoldMT'),local('Helvetica Bold'),local('Liberation Sans Bold');font-weight:600 900;size-adjust:105%;ascent-override:95.2%;descent-override:25.2%;line-gap-override:0%}@font-face{font-family:BVPr;src:local('Roboto'),local('Roboto-Regular');font-weight:100 500;size-adjust:110.2%;ascent-override:90.7%;descent-override:24%;line-gap-override:0%}@font-face{font-family:BVPr;src:local('Roboto Bold'),local('Roboto-Bold');font-weight:600 900;size-adjust:112.5%;ascent-override:88.9%;descent-override:23.6%;line-gap-override:0%}@font-face{font-family:PFt;src:local('Times New Roman Bold'),local('TimesNewRomanPS-BoldMT'),local('Liberation Serif Bold');font-weight:600 900;size-adjust:105%;ascent-override:103%;descent-override:23.9%;line-gap-override:0%}
:root{--bg:#f6f4f8;--panel:#fff;--line:#e3dfe9;--fg:#1f1b26;--mute:#5f5a69;--acc:#6a2d86;--gold:#b8892f}
@media (prefers-color-scheme:dark){:root{--bg:#070b14;--panel:#0e1526;--line:#1f2b45;--fg:#f1ead9;--mute:#9aa4bb;--acc:#c77dff;--gold:#d9b26a}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;background:var(--bg)}#rtpx b{font-size:1.5em;font-weight:800;line-height:1.2}td a,a[href^="/ma/"][href$=".html"]{display:inline-block;min-width:24px;min-height:24px;text-align:center}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.75 "Be Vietnam Pro",BVPa,BVPr,system-ui,sans-serif}
a{color:var(--acc)}.top{position:sticky;top:0;z-index:5;background:var(--panel);border-bottom:1px solid var(--line)}
.top .in{max-width:880px;margin:auto;padding:10px 16px;display:flex;gap:16px;align-items:center;justify-content:space-between}
.brand{font-weight:800;letter-spacing:.04em;text-decoration:none;color:var(--fg);font-size:15px}.brand b{color:var(--gold)}
.nav{display:flex;gap:14px;font-size:14px;font-weight:600;white-space:nowrap}.brand{white-space:nowrap}.nav a{text-decoration:none}
main{max-width:880px;margin:auto;padding:20px 16px 48px}.bc{font-size:13px;color:var(--mute)}.bc a{color:var(--mute)}
h1{font:900 clamp(26px,5vw,40px)/1.2 "Playfair Display",PFt,Georgia,serif;margin:10px 0 8px}h2{font:800 24px/1.3 "Playfair Display",PFt,Georgia,serif;margin:36px 0 8px;padding-top:8px;border-top:1px solid var(--line)}
h3{font-size:18px;margin:22px 0 4px}.meta{color:var(--mute);font-size:14px}
.vid{position:relative;aspect-ratio:16/9;margin:18px 0;border-radius:12px;overflow:hidden;background:#000}.vid iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.sum{background:var(--panel);border:1px solid var(--line);border-left:4px solid var(--gold);border-radius:10px;padding:14px 16px;margin:16px 0}
blockquote{margin:18px 0;padding:10px 16px;border-left:4px solid var(--acc);background:var(--panel);border-radius:8px;font-style:italic}
.fimg{margin:18px 0}.fimg img{width:100%;max-width:620px;height:auto;border-radius:12px;border:1px solid #ddd;display:block}.fimg figcaption{font-size:14px;color:var(--mute);margin-top:6px}.toc{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px 16px;margin:16px 0;font-size:15px}.toc ol{margin:6px 0 0;padding-left:20px;line-height:1.7}.step{font-size:13px;font-weight:700;color:var(--gold);letter-spacing:.5px;text-transform:uppercase}.gp{margin:26px 0 8px;padding-top:14px;border-top:1px solid var(--line)}.gp h2{margin:0 0 2px}.gp p{margin:0 0 8px;color:var(--mute);font-size:14px}.f0l li{margin:0 0 12px}.cta{display:flex;flex-wrap:wrap;gap:10px;margin:28px 0}.cta p{flex-basis:100%;margin:0}.f0l{padding-left:22px}.f0l li{margin:0 0 16px;line-height:1.5}.f0l small{color:var(--mute)}article ul,article ol{line-height:1.7}.btn{display:inline-block;padding:10px 16px;border-radius:999px;font-weight:700;text-decoration:none;font-size:15px}
.b1{background:#c4302b;color:#fff}.b2{border:1px solid var(--line);background:var(--panel);color:var(--fg)}
.pn{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:24px 0}.pn a{display:block;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px 12px;text-decoration:none;color:var(--fg);font-size:14px}.pn small{color:var(--mute);display:block}
.thu details{border:1px solid var(--line);border-radius:12px;margin:10px 0;background:rgba(127,127,127,.06)}.thu summary{cursor:pointer;padding:14px 16px;font-weight:700;min-height:24px}.thu details p{margin:0;padding:0 16px 14px}.src{font-size:13px;color:var(--mute);border-top:1px solid var(--line);margin-top:28px;padding-top:12px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px;margin:12px 0 28px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;overflow:hidden;text-decoration:none;color:var(--fg)}.card img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}.card span{display:block;padding:10px 12px;font-weight:600;font-size:15px;line-height:1.45}
footer{text-align:center;color:var(--mute);font-size:13px;padding:24px 16px;border-top:1px solid var(--line)}
.cc{background:var(--panel);border:1px solid var(--line);border-top:3px solid var(--acc);border-radius:12px;padding:14px 16px;margin:22px 0}.cc b.t{display:block;font-size:16px;margin-bottom:8px}.cc form{display:flex;gap:8px;margin:0 0 10px}.cc input{flex:1;min-width:0;font:600 16px system-ui;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--fg);text-transform:uppercase}.cc button{font:700 15px system-ui;padding:10px 14px;border:0;border-radius:10px;background:var(--acc);color:#fff;cursor:pointer;min-height:44px}.cc ul{margin:0;padding:0;list-style:none;font-size:15px;line-height:1.45}.cc li{border-top:1px solid var(--line)}.cc li a{display:block;padding:9px 0;text-decoration:none;font-weight:600}.cc li a::after{content:" →";color:var(--gold)}.cc .mk a{display:inline-block;margin:0 6px 6px 0;padding:4px 10px;border:1px solid var(--line);border-radius:999px;text-decoration:none;font-weight:700;font-size:14px;min-height:32px}
@media(max-width:560px){.pn{grid-template-columns:1fr}.brand .bx,.nav a.hm{display:none}.brand{min-width:0;overflow:hidden;text-overflow:ellipsis}.brand{font-size:13px}.nav{gap:10px;font-size:13px}.top .in{gap:8px}}
.tb{overflow-x:auto;margin:14px 0}.tb table{border-collapse:collapse;width:100%;font-size:15px;line-height:1.5}.tb th,.tb td{border-bottom:1px solid var(--line);padding:8px 10px;text-align:right;white-space:nowrap}.tb th:first-child,.tb td:first-child{text-align:left;white-space:normal;min-width:7.5em}.nav a{display:inline-flex;align-items:center;min-height:24px}.bc a,.step a{display:inline-block;padding:4px 0}.toc li{padding:3px 0}article ul li a,article ol li a,footer a{display:inline-block;padding:2px 0;min-height:24px}@media(max-width:480px){.tb table{font-size:14px}.tb th,.tb td{padding:7px 8px}}.tb th{color:var(--mute);font-weight:600}h2{scroll-margin-top:72px}@media(max-width:860px){.nav a.hide{display:none}}@media(max-width:380px){.nav{gap:7px}.brand{letter-spacing:0}}"""

def _ngan(t, n=64):
    t = t.strip()
    if len(t) <= n: return t
    if ": " in t and _rx.search(r"#\d+$", t.split(": ")[0]):  # bài trong loạt (#1, #2…): giữ số tập + nội dung riêng, tránh 3 tiêu đề na ná nhau
        h, r = t.split(": ", 1); r = r if len(h) + 2 + len(r) <= n else r[:n - len(h) - 2].rsplit(" ", 1)[0].rstrip(",:–-") + "…"
        return h + ": " + r
    for sep in (": ", " – ", " - ", ", "):
        if sep in t and len(t.split(sep)[0]) >= 25 and len(t.split(sep)[0]) <= n: return t.split(sep)[0]
    return t[:n].rsplit(" ", 1)[0].rstrip(",:–-") + "…"
def head(title, desc, url, img, ld, nhom=None):
    if img.endswith("/img/og.png"):  # D4 (Web 26/12): ảnh chia sẻ riêng (img/og/…, tạo bằng _kiem/anh_og.py), chưa có thì giữ ảnh chung
        for _k in (url[len(B) + 1:].replace("/", "-").removesuffix(".html").rstrip("-"), f"f0-nhom-{nhom}"):
            if os.path.exists(os.path.join(ROOT, "img/og", _k + ".png")): img = f"{B}/img/og/{_k}.png"; break
    return f"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'none'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data: https://i.ytimg.com; frame-src https://www.youtube-nocookie.com; object-src 'none'; base-uri 'self'; form-action 'self'; upgrade-insecure-requests"><meta name="referrer" content="strict-origin-when-cross-origin">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{img}"><meta property="og:locale" content="vi_VN"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/fav-32.png"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;800&family=Playfair+Display:wght@800;900&display=swap">
<style>{CSS}</style><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>
<header class="top"><div class="in"><a class="brand" href="/">HUY NGUYỄN<span class="bx"> <b>·</b> CHỨNG KHOÁN</span></a><nav class="nav"><a href="/#timnhanh">🔎 Tìm</a><a href="/mo-tai-khoan-chung-khoan.html">Mở TK</a><a href="/ma/">Mã CP</a><a href="/f0/">F0</a><a href="/hoc/">Bài học</a><a class="hide" href="/">Bảng giá &amp; định giá</a><a class="hm" href="{YT}?sub_confirmation=1" rel="noopener">YouTube</a></nav></div></header>"""

FOOT = """<footer>© Chứng Khoán Huy Nguyễn · <a href="/">chungkhoanhuynguyen.com</a><br>Nội dung chia sẻ kiến thức và quan điểm cá nhân, không phải khuyến nghị mua bán.<br><a href="/gioi-thieu.html">Giới thiệu</a> · <a href="/tac-gia-huy-nguyen.html">Tác giả</a> · <a href="/lien-he.html">Liên hệ</a> · <a href="/chinh-sach-bao-mat.html">Chính sách bảo mật</a> · <a href="/dich-vu-kenh-youtube.html">Dịch vụ kênh YouTube</a></footer></body></html>"""

def desc_of(v):
    s = v["sum"].replace("\n", " ")
    return s if len(s) <= 158 else s[:155].rsplit(" ", 1)[0] + "…"


# C5 (27/11 Phòng Web): mỗi trang video dài có khối "Công cụ liên quan" – ô gửi mã (form GET, không cần JS) tới /soi-ma-mien-phi.html?ma=,
# mã CP nhắc trong video (có trang /ma/), và công cụ theo chủ đề. Mô tả video trỏ về trang này (D1).
_MA = {f[:-5] for f in os.listdir(os.path.join(ROOT, "ma")) if f.endswith(".html") and f != "index.html"} if os.path.isdir(os.path.join(ROOT, "ma")) else set()
import re as _re
def cong_cu(v):
    txt = " ".join([v.get("title", ""), v.get("h1", "")] + list(v.get("tags", [])))
    mk = []
    for t in _re.findall(r"\b[A-Z][A-Z0-9]{2}\b", txt):
        if t == "VND" and ("usd" in txt.lower() or "VND yếu" in txt or "VND mạnh" in txt): continue  # đồng tiền, không phải mã VNDirect
        if t in _MA and t not in mk: mk.append(t)
    lo = txt.lower(); tools = []
    if any(k in lo for k in ("báo cáo tài chính", "bctc", "định giá", "p/e", "p/b", "roe", "lợi nhuận", "cổ phiếu")):
        tools += [("/dinh-gia-co-phieu.html", "Bảng định giá P/E, P/B, ROE các mã vốn hoá lớn"), ("/ket-qua-kinh-doanh-quy.html", "Kết quả kinh doanh quý của 405 doanh nghiệp")]
    if any(k in lo for k in ("vàng", "dầu", "fed", "tỷ giá", "usd", "thuế", "mỹ", "vĩ mô", "lãi suất")):
        tools.append(("/the-gioi-hang-hoa.html", "Thị trường thế giới hôm nay: chỉ số Mỹ, dầu, vàng, tỷ giá"))
    tools += [("/soi-ma-mien-phi.html", "Soi 3 dòng báo cáo tài chính 405 mã (miễn phí)"), ("https://zalo.me/0365188286", "Nhắn Zalo hỏi thêm về video này")]
    ph = mk[0] if mk else "HPG"
    h = ['<section class="cc" aria-label="Công cụ liên quan"><b class="t">🧰 Công cụ liên quan</b>',
         f'<form action="/soi-ma-mien-phi.html" method="get"><input name="ma" maxlength="6" placeholder="Gõ mã, ví dụ {ph}" aria-label="Mã cổ phiếu" autocomplete="off" required><button type="submit">Soi mã</button></form>']
    if mk: h.append('<div class="mk">Mã nhắc trong video: ' + "".join(f'<a href="/ma/{t}.html">{t}</a>' for t in mk[:8]) + '</div>')
    h.append("<ul>" + "".join(f'<li><a href="{u}"' + (' rel="noopener"' if u.startswith("http") else "") + f'>{e(n)}</a></li>' for u, n in tools) + "</ul></section>")
    return "".join(h)
os.makedirs(os.path.join(ROOT, "hoc"), exist_ok=True)
keep = set()
# Chỉ mục (seo_tiet_kiem_0612, 6/12 Phòng Web): mỗi bài /hoc/ có ≥3 liên kết từ bài khác. Tính trước "Xem thêm" cho mọi bài,
# bài nào còn <3 liên kết đến thì chèn vào "Xem thêm" của các bài gần chủ đề nhất (tối đa 7 mục/khối).
def _tg(x): return set(t.lower() for t in x["tags"])
def _pn(v):
    same = [x for x in R if x.get("series") == v.get("series")]; i = same.index(v)
    return (same[i - 1] if i > 0 else None), (same[i + 1] if i + 1 < len(same) else None)
REL = {}; _IN = {v["slug"]: 0 for v in R}
for v in R:
    pv, nx = _pn(v); tv = _tg(v)
    REL[v["slug"]] = sorted([x for x in R if x is not v and x not in (pv, nx) and x["slug"] not in GOP], key=lambda x: (-len(tv & _tg(x)), x["d"]))[:5]
    for x in REL[v["slug"]] + [y for y in (pv, nx) if y]: _IN[x["slug"]] += 1
for v in R:
    if v["slug"] in GOP: continue
    tv = _tg(v)
    for x in sorted([x for x in R if x is not v], key=lambda x: (-len(tv & _tg(x)), x["d"])):
        if _IN[v["slug"]] >= 3: break
        if v in REL[x["slug"]] or len(REL[x["slug"]]) >= 7 or v in _pn(x): continue
        REL[x["slug"]].append(v); _IN[v["slug"]] += 1
for v in R:
    url = f"{B}/hoc/{v['slug']}.html"; thumb = f"https://i.ytimg.com/vi/{v['id']}/maxresdefault.jpg"
    same = [x for x in R if x.get("series") == v.get("series")]; i = same.index(v)
    prv = same[i - 1] if i > 0 else None; nxt = same[i + 1] if i + 1 < len(same) else None
    up = v["d"] + "T" + (v.get("g") or "20:00") + ":00+07:00"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": B + "/"},
            {"@type": "ListItem", "position": 2, "name": "Thư viện bài học", "item": B + "/hoc/"},
            {"@type": "ListItem", "position": 3, "name": v["h1"], "item": url}]},
        {"@type": "Article", "headline": v["h1"][:110], "description": desc_of(v), "image": [thumb], "datePublished": up, "dateModified": up,
         "inLanguage": "vi", "mainEntityOfPage": url, "keywords": ", ".join(v["tags"]),
         "author": {"@type": "Organization", "name": "Chứng Khoán Huy Nguyễn", "url": B + "/"},
         "publisher": {"@type": "Organization", "name": "Chứng Khoán Huy Nguyễn", "logo": {"@type": "ImageObject", "url": B + "/img/icon-512.png"}}},
        {"@type": "VideoObject", "name": v["title"][:100], "description": v["sum"], "thumbnailUrl": [thumb, f"{B}/img/yt/{v['k']}.jpg"],
         "uploadDate": up, "embedUrl": f"https://www.youtube.com/embed/{v['id']}", "url": f"https://www.youtube.com/watch?v={v['id']}", "inLanguage": "vi", **_iso(v["id"])}]}
    p = [head(_ngan(v["h1"]) + " | Chứng Khoán Huy Nguyễn", desc_of(v)[:158], (f"{B}/hoc/{GOP[v['slug']]}.html" if v["slug"] in GOP else url), thumb, ld), "<main><article>",
         f'<div class="bc"><a href="/">Trang chủ</a> › <a href="/hoc/">Thư viện bài học</a> › {e(v["series"])}</div>',
         f'<h1>{e(v["h1"])}</h1><div class="meta">{e(v["series"])} · {dmy(v["d"])} · Video + bài viết</div>',
         f'<div class="vid"><iframe src="https://www.youtube-nocookie.com/embed/{v["id"]}?rel=0" title="{e(v["h1"])}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>',
         f'<div class="sum"><b>Tóm tắt:</b> {e(v["sum"])}</div>']
    if v["slug"] in GOP: p.append(f'<div class="sum">📌 <b>Bài đầy đủ hơn cùng chủ đề:</b> <a href="/hoc/{GOP[v["slug"]]}.html">{e(_RS[GOP[v["slug"]]]["h1"])}</a></div>')
    for _d in GOPN.get(v["slug"], []): p.append(f'<div class="sum">🎬 <b>Thêm một video cùng chủ đề:</b> <a href="/hoc/{_d}.html">{e(_RS[_d]["h1"])}</a></div>')
    if _NV.get(v["k"]) in _F0T: p.append(f'<div class="sum">📖 <b>Bài viết chi tiết cùng chủ đề:</b> <a href="/f0/{_NV[v["k"]]}.html">{e(_F0T[_NV[v["k"]]])}</a></div>')
    if v["intro"]: p.append(f"<p>{e(v['intro'])}</p>")
    for t, s in v["body"]:
        p.append({"h2": "<h2>%s</h2>", "h3": "<h3>%s</h3>", "q": "<blockquote>%s</blockquote>"}.get(t, "<p>%s</p>") % e(s))
    p.append(cong_cu(v))
    p.append(f'<div class="cta"><a class="btn b1" href="{YT}?sub_confirmation=1" rel="noopener">Đăng ký kênh YouTube</a><a class="btn b2" href="https://www.youtube.com/watch?v={v["id"]}" rel="noopener">Xem trên YouTube</a><a class="btn b2" href="/">Xem bảng giá &amp; định giá</a></div>')
    if prv or nxt:
        p.append('<nav class="pn">' + (f'<a href="/hoc/{prv["slug"]}.html"><small>← Bài trước</small>{e(prv["h1"])}</a>' if prv else "<span></span>") +
                 (f'<a href="/hoc/{nxt["slug"]}.html"><small>Bài tiếp →</small>{e(nxt["h1"])}</a>' if nxt else "<span></span>") + "</nav>")
    tv = set(t.lower() for t in v["tags"])
    rel = REL[v["slug"]]
    if rel:
        p.append('<h2>Xem thêm</h2><ul>' + cd_li(chu_de(v["h1"] + " " + v["slug"] + " " + " ".join(v["tags"]), v.get("series", ""))) + "".join(f'<li><a href="/hoc/{x["slug"]}.html">{e(x["h1"])}</a></li>' for x in rel) + '<li><a href="/f0/">Cẩm nang chứng khoán cho người mới</a></li><li><a href="/hoc/">Toàn bộ thư viện bài học có video</a></li></ul>')
    if v["src"] or v["img"]:
        p.append('<div class="src">' + (f"<b>Nguồn số liệu:</b> {e(v['src'])}<br>" if v["src"] else "") + (f"<b>Ảnh trong video:</b> {e(v['img'])}" if v["img"] else "") + "</div>")
    p.append("</article></main>" + FOOT)
    fn = f"hoc/{v['slug']}.html"; keep.add(fn)
    open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(_wp("\n".join(p)))

def anh(v):
    return f"/img/yt/{v['k']}.jpg" if os.path.exists(os.path.join(ROOT, 'img/yt', v['k'] + '.jpg')) else f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg"

# Trang mục lục
NAME = {"LS": "Lịch sử chứng khoán Việt Nam", "TG": "Lịch sử chứng khoán thế giới", "BF": "Tư duy nhà đầu tư huyền thoại", "KT": "Kiến thức đầu tư nền tảng"}
url = B + "/hoc/"
ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Thư viện bài học chứng khoán", "url": url, "inLanguage": "vi",
      "hasPart": [{"@type": "Article", "headline": v["h1"][:110], "url": f"{B}/hoc/{v['slug']}.html"} for v in R]}
p = [head("Thư viện bài học chứng khoán cho người mới | Chứng Khoán Huy Nguyễn",
          "Học chứng khoán từ đầu: lịch sử thị trường, tư duy nhà đầu tư huyền thoại, đọc báo cáo tài chính, định giá cổ phiếu. Mỗi bài có video và bài viết.",
          url, B + "/img/og.png", ld), "<main>",
     '<div class="bc"><a href="/">Trang chủ</a> › Thư viện bài học</div><h1>Thư viện bài học chứng khoán</h1>',
     '<p class="meta">Kiến thức chứng khoán cho người mới bắt đầu, kể bằng câu chuyện và số liệu có nguồn. Mỗi tối 20:00 có một bài mới.</p>']
_TS = [x for x in _mo(json.load(open(os.path.join(ROOT, "_f0/bai.json"), encoding="utf-8"))) if x.get("grp") == 7]
if _TS:
    p.append('<section class="toc" style="margin:18px 0"><b>Chuyên đề có ảnh minh họa: Tích sản &amp; quản trị vốn</b><p class="meta" style="margin:4px 0 6px">Kiến thức quan trọng nhất để sống sót lâu dài trên thị trường.</p><ol>' + "".join(f'<li><a href="/f0/{x["slug"]}.html">{e(x["title"])}</a></li>' for x in _TS) + '</ol></section>')
_SO = ["Lệnh thật & bài học", "Vĩ mô nóng"] + [NAME[x] for x in SER]
for sn in _SO + sorted({v["series"] for v in R} - set(_SO)):
    L = [v for v in R if (v.get("series") or NAME.get(v["k"][:2])) == sn]
    if not L: continue
    p.append(f"<h2>{e(sn)}</h2><div class=\"grid\">" + "".join(
        f'<a class="card" href="/hoc/{v["slug"]}.html"><img src="{anh(v)}" alt="{e(v["h1"])}" width="480" height="270" loading="lazy"><span>{e(v["h1"])}</span></a>' for v in L) + "</div>")
p.append(f'<div class="cta"><a class="btn b1" href="{YT}?sub_confirmation=1" rel="noopener">Đăng ký kênh để không lỡ bài mới</a></div></main>' + FOOT)
open(os.path.join(ROOT, "hoc/index.html"), "w", encoding="utf-8").write(_wp("\n".join(p)))

# Xóa trang không còn trong danh sách (đổi slug)
for f in os.listdir(os.path.join(ROOT, "hoc")):
    if f != "index.html" and "hoc/" + f not in keep: os.remove(os.path.join(ROOT, "hoc", f))


# ---- Cẩm nang F0 (/f0/): bài viết chuẩn SEO cho người mới, nội dung trong _f0/bai.json ----
F = _mo(json.load(open(os.path.join(ROOT, "_f0/bai.json"), encoding="utf-8")))
GN = {1: "Bắt đầu", 2: "Giao dịch", 3: "Phân tích cơ bản", 4: "Phân tích kỹ thuật", 5: "Quản trị rủi ro & tâm lý", 6: "Sản phẩm khác", 7: "Tích sản & quản trị vốn", 8: "Vĩ mô & ngành", 9: "Tài chính cá nhân", 10: "Chuyện làm ăn"}
GD = {1: "Chứng khoán là gì, mở tài khoản, nạp tiền", 2: "Đọc bảng giá, đặt lệnh, phí và thời gian tiền về", 3: "Đọc báo cáo tài chính, định giá, chọn cổ phiếu", 4: "Xu hướng, đường MA, RSI, dòng tiền", 5: "Cắt lỗ, margin, phân bổ vốn, kiểm soát cảm xúc", 6: "ETF, chứng chỉ quỹ, phái sinh, trái phiếu, IPO", 7: "Tích sản từ A đến Z, rủi ro, quản trị vốn: kiến thức quan trọng nhất", 8: "Giá dầu, lãi suất, tỷ giá, chính sách tác động tới cổ phiếu", 9: "Chia lương, trả nợ, mua nhà, mua xe, chơi hụi, dạy con về tiền", 10: "Chuyện thật của các công ty nổi tiếng và bài học cho người đọc doanh nghiệp"}
F = sorted(F, key=lambda x: x.get("grp", 1))
FM = {x["slug"]: x for x in F}
FV = [x for x in F if not x.get("canon")]  # bài đã gộp (canon) không hiện ở hub/mục lục/bài trước-sau
# Trang trụ cột (hub) cho từng cụm từ khóa + từ điển thuật ngữ (NV2 2/11)
HUB = {1: "bat-dau-chung-khoan", 2: "giao-dich-chung-khoan", 3: "phan-tich-co-ban", 4: "phan-tich-ky-thuat", 5: "quan-tri-rui-ro-va-tam-ly", 6: "san-pham-chung-khoan", 7: "tich-san-co-phieu", 8: "vi-mo-va-nganh", 9: "tai-chinh-ca-nhan", 10: "chuyen-lam-an"}
HT = {1: "Chứng khoán cho người mới bắt đầu: kiến thức nền tảng", 2: "Giao dịch chứng khoán: đặt lệnh, bảng giá, phí, T+2", 3: "Phân tích cơ bản cổ phiếu: đọc BCTC, P/E, P/B, ROE", 4: "Phân tích kỹ thuật cho người mới: nến, MA, RSI, MACD", 5: "Quản trị rủi ro và tâm lý đầu tư chứng khoán", 6: "Sản phẩm chứng khoán: ETF, quỹ, phái sinh, trái phiếu", 7: "Tích sản cổ phiếu: đầu tư dài hạn từ A đến Z", 8: "Vĩ mô và ngành: lãi suất, tỷ giá, giá dầu, cổ phiếu", 9: "Tài chính cá nhân: chia lương, trả nợ, mua nhà, mua xe", 10: "Câu chuyện kinh doanh: vì sao thành, vì sao phá sản"}
HI = {1: "Bắt đầu từ con số 0: chứng khoán là gì, cổ phiếu là gì, mở tài khoản và nạp tiền thế nào, nên đầu tư bao nhiêu và cách tránh lừa đảo. Đây là nhóm bài nên đọc đầu tiên trước khi đặt lệnh đầu tiên.",
      2: "Mọi thứ cần biết khi bắt đầu mua bán: giờ giao dịch, các loại lệnh, đọc bảng giá, biên độ trần sàn, phí và thuế, thời gian tiền và cổ phiếu về tài khoản, khối ngoại, tự doanh.",
      3: "Phân tích cơ bản giúp hiểu doanh nghiệp bạn sở hữu: đọc ba báo cáo tài chính, các chỉ số định giá P/E, P/B, PEG, EV/EBITDA, chỉ số hiệu quả ROE, ROA và các chỉ số riêng của ngân hàng như NIM, CASA, nợ xấu.",
      4: "Phân tích kỹ thuật dùng biểu đồ giá và khối lượng để tìm xu hướng và vùng giá hợp lý: nến Nhật, hỗ trợ kháng cự, đường MA, RSI, MACD, Bollinger, các mô hình giá. Nên dùng kết hợp với phân tích cơ bản.",
      5: "Giữ được vốn quan trọng hơn kiếm lãi nhanh: cắt lỗ, margin và call margin, phân bổ vốn, kỷ luật, các bẫy tâm lý như FOMO, bắt đáy, và những cờ đỏ cần tránh.",
      6: "Ngoài cổ phiếu còn nhiều sản phẩm khác: quỹ ETF, quỹ mở, chứng chỉ quỹ, chứng quyền, hợp đồng tương lai VN30, trái phiếu, IPO. Mỗi loại có rủi ro và cách dùng khác nhau.",
      7: "Tích sản là con đường bền vững cho người đi làm: mua đều cổ phiếu tốt, tái đầu tư cổ tức, để lãi kép làm việc. Chuyên đề có nhiều bài về tích sản cổ phiếu ngân hàng.",
      8: "Giá cổ phiếu chịu tác động của lãi suất, tỷ giá, lạm phát, giá dầu, giá thép và chính sách. Nhóm bài này giải thích từng mối liên hệ bằng số liệu thật.",
      9: "Quản lý tiền trong nhà bằng phép tính dễ hiểu: chia lương 50/30/20, trả nợ nào trước, nên thuê hay mua nhà, chi phí nuôi ô tô, chơi hụi, tiền vợ chồng, dạy con về tiền. Mỗi bài có ví dụ bằng số tiền Việt và câu hỏi tự kiểm.",
      10: "Vì sao Blockbuster, Toys R Us, WeWork phá sản, còn Lego, Costco, IKEA sống khỏe? Mỗi câu chuyện kinh doanh có nguồn để kiểm lại, con số cụ thể và 4 câu hỏi dùng được ngay khi đọc một doanh nghiệp."}
BC = lambda g: "Bước %d" % g if g <= 8 else "Đọc thêm"  # nhóm 9–10 không nằm trong lộ trình chứng khoán
HP = lambda g: "/f0/chu-de-%s.html" % HUB[g]
FP = lambda x: ("/%s.html" if x.get("root") else "/f0/%s.html") % x["slug"]
os.makedirs(os.path.join(ROOT, "f0"), exist_ok=True)
fkeep = set()
FDATE = "2026-10-30"
try: YTM = json.load(open(os.path.join(ROOT, "_f0/yt.json"), encoding="utf-8"))
except Exception: YTM = {}
for _v in R:
    if _NV.get(_v["k"]) and not any(y[0] == _v["id"] for y in YTM.get(_NV[_v["k"]], [])): YTM.setdefault(_NV[_v["k"]], []).insert(0, [_v["id"], _v["title"], _v["d"]])
def ytblk(vs):
    if not vs: return ""
    h = ['<h2>Video giải thích chi tiết</h2>']
    for v in vs[:2]:
        h.append(f'<figure class="fimg"><a href="https://www.youtube.com/watch?v={e(v[0])}" target="_blank" rel="noopener"><img src="https://i.ytimg.com/vi/{e(v[0])}/hqdefault.jpg" alt="{e(v[1])}" loading="lazy" width="480" height="360"></a><figcaption>▶ {e(v[1])} – xem trên kênh YouTube Chứng Khoán Huy Nguyễn</figcaption></figure>')
    return "".join(h)
def blk(t, c):
    if t == "p": return "<p>%s</p>" % c
    if t == "h2": return "<h2>%s</h2>" % e(c)
    if t in ("ul", "ol"): return "<%s>%s</%s>" % (t, "".join("<li>%s</li>" % x for x in c), t)
    if t == "table": return '<div class="tb"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % ("".join("<th>%s</th>" % x for x in c[0]), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % x for x in r) for r in c[1:]))
    return ""
TKT = json.load(open(os.path.join(ROOT, "_f0/tu_kiem_tra.json"), encoding="utf-8"))
for x in F:
    url = B + FP(x)
    # Trang thiết kế riêng (QL1 22/11, anh Huy: mục mở tài khoản quan trọng nhất) – dùng nguyên file, không sinh từ mẫu chung
    _tr = os.path.join(ROOT, "_f0/trang/%s.html" % x["slug"])
    if os.path.exists(_tr):
        fn = FP(x)[1:]; fkeep.add(fn)
        open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(_wp(open(_tr, encoding="utf-8").read()))
        continue
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": B + "/"},
            {"@type": "ListItem", "position": 2, "name": "Cẩm nang F0", "item": B + "/f0/"},
            {"@type": "ListItem", "position": 3, "name": GN[x.get("grp", 1)], "item": B + HP(x.get("grp", 1))},
            {"@type": "ListItem", "position": 4, "name": x["title"], "item": url}]},
        {"@type": "Article", "headline": x["title"][:110], "description": x["desc"], "image": [B + "/img/og.png"], "datePublished": x.get("date", FDATE) + "T17:00:00+07:00", "dateModified": x.get("mod", x.get("date", FDATE)) + "T17:00:00+07:00",
         "inLanguage": "vi", "mainEntityOfPage": url, "keywords": x["kw"] + (", chứng khoán cho người mới, F0" if x.get("grp", 1) <= 8 else ", " + GN[x["grp"]].lower()),
         "author": {"@type": "Person", "name": "Huy Nguyễn", "url": B + "/tac-gia-huy-nguyen.html"},
         "publisher": {"@type": "Organization", "name": "Chứng Khoán Huy Nguyễn", "logo": {"@type": "ImageObject", "url": B + "/img/icon-512.png"}}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in x["faq"]]}]
         + [{"@type": "VideoObject", "name": v[1][:100], "description": x["desc"], "thumbnailUrl": "https://i.ytimg.com/vi/%s/hqdefault.jpg" % v[0], "uploadDate": v[2] + "T12:00:00+07:00", "contentUrl": "https://www.youtube.com/watch?v=" + v[0], "embedUrl": "https://www.youtube.com/embed/" + v[0], **_iso(v[0])} for v in YTM.get(x["slug"], [])[:2]]}
    p = [head(x["title"] + " | Chứng Khoán Huy Nguyễn", x["desc"], (B + "/f0/%s.html" % x["canon"]) if x.get("canon") else url, B + "/img/og.png", ld, x.get("grp", 1)), "<main><article>",
         '<div class="bc"><a href="/">Trang chủ</a> › <a href="/f0/">Cẩm nang F0</a> › <a href="%s">%s</a></div>' % (HP(x.get("grp", 1)), GN[x.get("grp", 1)]),
         f'<h1>{e(x["title"])}</h1><div class="meta">{"Cẩm nang chứng khoán cho người mới" if x.get("grp",1)<=8 else "Tiền bạc dễ hiểu, có nguồn kiểm lại"} · <a href="/tac-gia-huy-nguyen.html">Huy Nguyễn</a></div>',
         (f'<div class="sum">{x["tl"]}</div>' if x.get("tl") else f'<div class="sum"><b>Tóm tắt:</b> {e(x["desc"])}</div>') + (f'<div class="sum">📌 <b>Bài đầy đủ hơn cùng chủ đề:</b> <a href="/f0/{x["canon"]}.html">{e(_F0T.get(x["canon"], x["canon"]))}</a></div>' if x.get("canon") else ""),
         '<div style="margin:20px 0;padding:14px 16px;border-radius:12px;background:#0068ff12;border:1px solid #0068ff55"><b>💬 Học cùng cộng đồng: hỏi đáp miễn phí cho người mới, nhận bảng tổng hợp BCTC và nhận định thị trường mỗi ngày</b><br><a href="https://zalo.me/g/jbnbiq994" target="_blank" rel="noopener" style="display:inline-block;margin-top:8px;background:#0068ff;color:#fff;padding:9px 16px;border-radius:999px;font-weight:700;text-decoration:none">Tham gia nhóm Zalo cộng đồng (miễn phí)</a></div>']
    g = x.get("grp", 1); gi = [y for y in F if y.get("grp", 1) == g and (not y.get("canon") or y is x)]; k = gi.index(x)
    p.insert(3, f'<div class="step"><a href="{HP(g)}" style="color:inherit;text-decoration:none">{BC(g)}: {GN[g]}</a> · Bài {k + 1}/{len(gi)}</div>')
    hs = [b[1] for b in x["body"] + x.get("add", []) if b[0] == "h2"]
    if len(hs) >= 3:
        p.append('<nav class="toc"><b>Nội dung bài</b><ol>' + "".join(f'<li><a href="#m{i}">{e(h)}</a></li>' for i, h in enumerate(hs)) + '</ol></nav>')
    hi = 0
    for b in x["body"] + x.get("add", []):
        if b[0] == "h2":
            p.append(f'<h2 id="m{hi}">{e(b[1])}</h2>'); hi += 1; continue
        if b[0] == "cta":
            p.append(f'<div class="cta"><p>{e(b[1])}</p><a class="btn b1" href="{e(b[2])}" target="_blank" rel="noopener nofollow">{e(b[3])}</a></div>')
        elif b[0] == "html":
            p.append(b[1])
        elif b[0] == "img":
            p.append(f'<figure class="fimg"><img src="{e(b[1])}" alt="{e(b[2])}" loading="lazy" width="{b[4] if len(b)>4 else 1200}" height="{b[5] if len(b)>5 else 675}"><figcaption>{e(b[3])}</figcaption></figure>')
        else:
            p.append(blk(b[0], b[1]))
    FX = [y for y in F if not y.get("canon") or y is x]; i = FX.index(x); pv = FX[i - 1] if i else None; nx = FX[i + 1] if i + 1 < len(FX) else None
    p.append(ytblk(YTM.get(x["slug"], [])))
    _g = x.get("grp", 1)
    _t = ("Đọc tới đây là anh chị đã nắm phần nền. Cách học nhanh nhất là thực hành với một khoản nhỏ, có người soát giúp lệnh đầu tiên. " if _g <= 2 else "Kiến thức trong bài dùng tốt nhất khi áp vào chính danh mục của mình. " if _g <= 8 else "Muốn đem mấy câu hỏi trong bài ra soi một công ty thật trên sàn? ")
    if x["slug"] != "mo-tai-khoan-chung-khoan":
        p.append(f'<div style="margin:22px 0;padding:14px 16px;border-left:4px solid #6b21a8;background:#6b21a80a;border-radius:8px">{_t}Anh chị mở tài khoản cùng Huy Nguyễn sẽ được hướng dẫn 1:1 qua Zalo và nhận bản nhận định thị trường mỗi ngày. <a href="/mo-tai-khoan-chung-khoan.html#chon">Xem cách mở tài khoản</a></div>')
    # Phễu khách (chi_dao pheu_khach_2411, NV2 24/11): mồi Cẩm nang F0 chỉ gửi qua Zalo
    p.append('<div style="margin:22px 0;padding:16px;border:1px solid #6b21a855;border-radius:12px;background:#6b21a80a"><b>📘 Cẩm nang F0 – Đầu tư cổ phiếu từ A đến Z</b><br>43 trang, 18 bài cho người mới bắt đầu. Nhắn Zalo <b>0365.188.286</b> chữ <b>F0</b>, em gửi miễn phí.<br><a class="btn b1" style="margin-top:10px" href="https://zalo.me/0365188286" target="_blank" rel="noopener">Nhận Cẩm nang F0 qua Zalo</a></div>')
    # Tự kiểm tra 3 câu (Web 25/12): nội dung ở _f0/tu_kiem_tra.json {slug: [[câu hỏi, trả lời], …]}; bỏ qua bài đã có sẵn khối .thu trong thân bài
    if x["slug"] in TKT and 'class="thu"' not in "".join(p):
        p.append('<h2 id="tukiemtra">Tự kiểm tra 3 câu</h2><p>Thử trả lời trước, rồi bấm vào câu hỏi để xem đáp án.</p><div class="thu">' + "".join(f"<details><summary>{i}. {e(q)}</summary><p>{e(a)}</p></details>" for i, (q, a) in enumerate(TKT[x["slug"]], 1)) + "</div>")
    p.append("<h2>Câu hỏi thường gặp</h2>" + "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in x["faq"]))
    p.append('<div class="pn">' + (f'<a href="{FP(pv)}"><small>← Bài trước</small>{e(pv["title"])}</a>' if pv else '<span></span>') + (f'<a href="{FP(nx)}" style="text-align:right"><small>Bài tiếp theo →</small>{e(nx["title"])}</a>' if nx else '<a href="/f0/" style="text-align:right"><small>Hoàn thành lộ trình →</small>Về mục lục cẩm nang</a>') + '</div>')
    p.append('<h2>Đọc tiếp</h2><ul>' + cd_li(chu_de(x["title"] + " " + x["slug"])) + "".join(f'<li><a href="{FP(FM[r])}">{e(FM[r]["title"])}</a></li>' for r in x["rel"] if r in FM) + f'<li><a href="{HP(x.get("grp", 1))}">Tất cả bài chủ đề {e(GN[x.get("grp", 1)])}</a></li><li><a href="/f0/tu-dien-thuat-ngu-chung-khoan.html">Từ điển thuật ngữ chứng khoán A–Z</a></li><li><a href="/hoc/">Thư viện bài học có video</a></li></ul>')
    p.append(f'<div class="cta"><a class="btn b1" href="/mo-tai-khoan-chung-khoan.html">Mở tài khoản chứng khoán</a><a class="btn b2" href="https://zalo.me/0365188286" rel="noopener">Tư vấn 1:1 qua Zalo</a><a class="btn b2" href="https://zalo.me/g/jbnbiq994" rel="noopener">Nhóm Zalo hỏi đáp</a><a class="btn b2" href="{YT}?sub_confirmation=1" rel="noopener">Kênh YouTube</a></div>')
    p.append("</article></main>" + FOOT)
    fn = FP(x)[1:]; fkeep.add(fn)
    open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(_wp("\n".join(p)))
HNAV = '<nav class="toc"><b>Chủ đề</b><ol>' + "".join(f'<li><a href="{HP(g)}">{GN[g]}</a></li>' for g in GN if any(x.get("grp", 1) == g for x in FV)) + '<li><a href="/f0/tu-dien-thuat-ngu-chung-khoan.html">Từ điển thuật ngữ A–Z</a></li><li><a href="/chu-de/">Chủ đề: vàng, lãi suất, nhà đất, tin nóng</a></li></ol></nav>'
for g in GN:
    L = [x for x in FV if x.get("grp", 1) == g]
    if not L: continue
    url = B + HP(g)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": B + "/"},
            {"@type": "ListItem", "position": 2, "name": "Cẩm nang F0", "item": B + "/f0/"},
            {"@type": "ListItem", "position": 3, "name": GN[g], "item": url}]},
        {"@type": "CollectionPage", "name": HT[g], "url": url, "inLanguage": "vi", "description": HI[g][:155],
         "hasPart": [{"@type": "Article", "headline": x["title"][:110], "url": B + FP(x)} for x in L]}]}
    p = [head(HT[g][:65], (HI[g][:152] + "…") if len(HI[g]) > 155 else HI[g], url, B + "/img/og.png", ld, g), "<main>",
         f'<div class="bc"><a href="/">Trang chủ</a> › <a href="/f0/">Cẩm nang F0</a> › {GN[g]}</div><h1>{e(HT[g])}</h1>',
         f'<p>{e(HI[g])}</p><p class="meta">{len(L)} bài · {BC(g)} trong cẩm nang cho người mới.</p>',
         '<ol class="f0l">' + "".join(f'<li><a href="{FP(x)}"><b>{e(x["title"])}</b></a><br><small>{e(x["desc"])}</small></li>' for x in L) + '</ol>',
         HNAV, '<div class="cta"><a class="btn b1" href="/f0/">Xem toàn bộ lộ trình</a><a class="btn b2" href="https://zalo.me/0365188286" rel="noopener">Tư vấn 1:1 qua Zalo</a></div></main>' + FOOT]
    fn = HP(g)[1:]; fkeep.add(fn)
    open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(_wp("\n".join(p)))
_TD = json.load(open(os.path.join(ROOT, "_f0/tu_dien.json"), encoding="utf-8"))
_TD = sorted([t for t in _TD if not t[2] or t[2] in FM], key=lambda t: t[0].lower())
url = B + "/f0/tu-dien-thuat-ngu-chung-khoan.html"
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": B + "/"},
        {"@type": "ListItem", "position": 2, "name": "Cẩm nang F0", "item": B + "/f0/"},
        {"@type": "ListItem", "position": 3, "name": "Từ điển thuật ngữ", "item": url}]},
    {"@type": "DefinedTermSet", "name": "Từ điển thuật ngữ chứng khoán A–Z", "url": url, "inLanguage": "vi",
     "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t[0], "description": t[1]} for t in _TD]}]}
_L = sorted({t[0][0].upper() for t in _TD})
p = [head("Từ điển thuật ngữ chứng khoán A–Z cho người mới", "Giải thích ngắn gọn %d thuật ngữ chứng khoán thường gặp từ A đến Z: P/E, ROE, margin, T+2, ATO, ETF, cổ tức… kèm link bài chi tiết cho người mới." % len(_TD), url, B + "/img/og.png", ld), "<main>",
     '<div class="bc"><a href="/">Trang chủ</a> › <a href="/f0/">Cẩm nang F0</a> › Từ điển thuật ngữ</div><h1>Từ điển thuật ngữ chứng khoán A–Z</h1>',
     f'<p>{len(_TD)} thuật ngữ người mới hay gặp, mỗi mục giải thích một câu và dẫn tới bài chi tiết.</p>',
     '<p class="meta">' + " · ".join(f'<a href="#k{i}">{c}</a>' for i, c in enumerate(_L)) + '</p>']
for i, c in enumerate(_L):
    p.append(f'<h2 id="k{i}">{c}</h2><ul>' + "".join(f'<li><b>{e(t[0])}</b>: {e(t[1])}' + (f' <a href="/f0/{t[2]}.html">Xem chi tiết</a>' if t[2] else "") + "</li>" for t in _TD if t[0][0].upper() == c) + "</ul>")
p.append(HNAV + '<div class="cta"><a class="btn b1" href="/f0/">Lộ trình cẩm nang F0</a></div></main>' + FOOT)
fkeep.add("f0/tu-dien-thuat-ngu-chung-khoan.html")
open(os.path.join(ROOT, "f0/tu-dien-thuat-ngu-chung-khoan.html"), "w", encoding="utf-8").write(_wp("\n".join(p)))
url = B + "/f0/"
ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Cẩm nang chứng khoán cho người mới (F0)", "url": url, "inLanguage": "vi",
      "hasPart": [{"@type": "Article", "headline": x["title"][:110], "url": B + FP(x)} for x in FV]}
p = [head("Chứng khoán cho người mới bắt đầu: cẩm nang F0 từ A đến Z | Chứng Khoán Huy Nguyễn",
          "Cẩm nang chứng khoán cho người mới: chứng khoán là gì, mở tài khoản, cách mua cổ phiếu, đọc bảng giá, P/E, cắt lỗ, margin, T+2, cổ tức, phí và thuế.",
          url, B + "/img/og.png", ld), "<main>",
     # QL1 11/11: điện thoại chỉ hiện 6 bài đầu mỗi bước (chỉ tiêu đề) + nút xem đủ, trang từ ~57.000px còn vài màn hình
     '<style>.gp-all{display:none}@media (max-width:600px){.gp .f0l li:nth-child(n+7){display:none}.gp .f0l small{display:none}.gp .f0l li{padding:6px 0}.gp-all{display:block;margin:4px 0 8px;padding:12px 16px;min-height:44px;border:1px solid #d9cdee;border-radius:12px;font-weight:700;text-decoration:none;text-align:center}}</style>',
     '<div class="bc"><a href="/">Trang chủ</a> › Cẩm nang F0</div><h1>Chứng khoán cho người mới bắt đầu: cẩm nang F0</h1>',
     f'<p class="meta">{len(F)} bài, chia 8 bước và 2 mục đọc thêm. Học lần lượt từ Bước 1, mỗi bài có ví dụ dễ hiểu và nút sang bài tiếp theo.</p>' +
     '<nav class="toc"><b>Lộ trình</b><ol>' + "".join(f'<li><a href="#b{g}">{BC(g)}: {GN[g]}</a> <small>({sum(1 for x in FV if x.get("grp", 1) == g)} bài)</small></li>' for g in GN if any(x.get("grp", 1) == g for x in FV)) + '</ol></nav>' +
     HNAV + "".join(f'<section class="gp" id="b{g}"><h2><a href="{HP(g)}" style="color:inherit;text-decoration:none">{BC(g)}: {GN[g]}</a></h2><p>{GD[g]}</p><ol class="f0l">' + "".join(f'<li><a href="{FP(x)}"><b>{e(x["title"])}</b></a><br><small>{e(x["desc"])}</small></li>' for x in FV if x.get("grp", 1) == g) + f'</ol><a class="gp-all" href="{HP(g)}">Xem đủ {sum(1 for x in FV if x.get("grp", 1) == g)} bài {GN[g]} →</a></section>' for g in GN if any(x.get("grp", 1) == g for x in FV)),
     f'<div class="cta"><a class="btn b1" href="/hoc/">Thư viện bài học có video</a><a class="btn b2" href="{YT}?sub_confirmation=1" rel="noopener">Kênh YouTube</a></div></main>' + FOOT]
open(os.path.join(ROOT, "f0/index.html"), "w", encoding="utf-8").write(_wp("\n".join(p)))
for f in os.listdir(os.path.join(ROOT, "f0")):
    if f != "index.html" and "f0/" + f not in fkeep: os.remove(os.path.join(ROOT, "f0", f))

# ---- B5: trang chủ đề /chu-de/ ----
os.makedirs(os.path.join(ROOT, "chu-de"), exist_ok=True)
CD6 = [(f"/chu-de/{c[0]}.html", c[1]) for c in CD] + [(HP(3), "Đọc báo cáo tài chính"), (HP(1), "F0 nhập môn")]
CDNAV = '<nav class="toc"><b>Các chủ đề khác</b><ol>' + "".join(f'<li><a href="{u}">{e(n)}</a></li>' for u, n in CD6) + '</ol></nav>'
ckeep = set(); CDU = []
for k, ten, tl, gt, rx, tools in CD:
    LF = [x for x in FV if k in chu_de(x["title"] + " " + x["slug"])]
    LV = sorted([v for v in R if v["slug"] not in GOP and k in chu_de(v["h1"] + " " + v["slug"] + " " + " ".join(v["tags"]), v.get("series", ""))], key=lambda v: v["d"], reverse=True)[:40]
    if len(LF) + len(LV) < 5: continue
    url = f"{B}/chu-de/{k}.html"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": B + "/"},
            {"@type": "ListItem", "position": 2, "name": "Chủ đề", "item": B + "/chu-de/"},
            {"@type": "ListItem", "position": 3, "name": ten, "item": url}]},
        {"@type": "CollectionPage", "name": tl, "url": url, "inLanguage": "vi", "description": gt[:155],
         "hasPart": [{"@type": "Article", "headline": x["title"][:110], "url": B + FP(x)} for x in LF] + [{"@type": "Article", "headline": v["h1"][:110], "url": f"{B}/hoc/{v['slug']}.html"} for v in LV]}]}
    p = [head(f"{tl[:52]} | Huy Nguyễn" if len(tl) > 52 else f"{tl} | Chứng Khoán Huy Nguyễn", (gt[:152] + "…") if len(gt) > 155 else gt, url, B + "/img/og.png", ld), "<main>",
         f'<div class="bc"><a href="/">Trang chủ</a> › <a href="/chu-de/">Chủ đề</a> › {e(ten)}</div><h1>{e(tl)}</h1>',
         f'<p>{e(gt)}</p><p class="meta">{len(LF)} bài cẩm nang · {len(LV)} bài có video · cập nhật {dmy(now.strftime("%Y-%m-%d"))}</p>',
         '<div class="sum"><b>Công cụ miễn phí:</b> ' + " · ".join(f'<a href="{u}">{e(n)}</a>' for u, n in tools) + '</div>']
    if LF: p.append("<h2>Bài cẩm nang</h2><ol class=\"f0l\">" + "".join(f'<li><a href="{FP(x)}"><b>{e(x["title"])}</b></a><br><small>{e(x["desc"])}</small></li>' for x in LF) + "</ol>")
    if LV: p.append("<h2>Bài có video</h2><div class=\"grid\">" + "".join(f'<a class="card" href="/hoc/{v["slug"]}.html"><img src="{anh(v)}" alt="{e(v["h1"])}" width="480" height="270" loading="lazy"><span>{e(v["h1"])}</span></a>' for v in LV) + "</div>")
    p += [CDNAV, '<div class="cta"><a class="btn b1" href="https://zalo.me/0365188286" rel="noopener">Hỏi Huy Nguyễn qua Zalo</a><a class="btn b2" href="/f0/">Cẩm nang F0</a><a class="btn b2" href="/hoc/">Thư viện bài học</a></div></main>' + FOOT]
    fn = f"chu-de/{k}.html"; ckeep.add(fn); CDU.append((url, ten, len(LF) + len(LV), gt))
    open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(_wp("\n".join(p)))
url = B + "/chu-de/"
ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Chủ đề tài chính cá nhân và chứng khoán", "url": url, "inLanguage": "vi",
      "hasPart": [{"@type": "CollectionPage", "name": n, "url": u} for u, n, _, _ in CDU]}
p = [head("Chủ đề: vàng, lãi suất, nhà đất, tin nóng tiền túi | Chứng Khoán Huy Nguyễn", "Đọc theo chủ đề: vàng, lãi suất, tiết kiệm, nhà đất và vay, tin nóng tiền túi, đọc BCTC, F0 nhập môn. Mỗi chủ đề gom bài viết, video, công cụ miễn phí.", url, B + "/img/og.png", ld), "<main>",
     '<div class="bc"><a href="/">Trang chủ</a> › Chủ đề</div><h1>Đọc theo chủ đề</h1><p>Chọn chủ đề anh chị đang quan tâm. Mỗi trang gom bài cẩm nang, bài có video và công cụ tính miễn phí.</p><ol class="f0l">']
p.append("".join(f'<li><a href="{u}"><b>{e(n)}</b></a> <small>({c} bài)</small><br><small>{e(g)}</small></li>' for u, n, c, g in CDU) + "".join(f'<li><a href="{HP(g)}"><b>{t}</b></a><br><small>{e(HI[g])}</small></li>' for g, t in ((3, "Đọc báo cáo tài chính"), (1, "F0 nhập môn"))) + "</ol>")
p.append('<div class="cta"><a class="btn b1" href="/f0/">Cẩm nang F0</a><a class="btn b2" href="/hoc/">Thư viện bài học</a></div></main>' + FOOT)
ckeep.add("chu-de/index.html"); open(os.path.join(ROOT, "chu-de/index.html"), "w", encoding="utf-8").write(_wp("\n".join(p)))
for f in os.listdir(os.path.join(ROOT, "chu-de")):
    if "chu-de/" + f not in ckeep: os.remove(os.path.join(ROOT, "chu-de", f))

today = now.strftime("%Y-%m-%d")
U = [(B + "/", today, "daily", "1.0"), (B + "/hoc/", today, "daily", "0.9"), (B + "/bao-cao-2026.html", today, "weekly", "0.7")]
U += [(f"{B}/hoc/{v['slug']}.html", v["d"], "monthly", "0.8") for v in R if v["slug"] not in GOP]
U += [(B + "/f0/", today, "weekly", "0.9"), (B + "/f0/tu-dien-thuat-ngu-chung-khoan.html", today, "weekly", "0.9")] + [(B + HP(g), today, "weekly", "0.9") for g in GN if any(x.get("grp", 1) == g for x in FV)] + [(B + "/chu-de/", today, "weekly", "0.9")] + [(u, today, "daily", "0.9") for u, _, _, _ in CDU] + [(B + FP(x), x.get("mod") or x.get("date") or FDATE, "monthly", "0.9" if x.get("root") else "0.8") for x in F if not x.get("canon")]
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"<url><loc>{u}</loc><lastmod>{min(d, today)}</lastmod><changefreq>{c}</changefreq><priority>{pr}</priority></url>\n" for u, d, c, pr in U) + "</urlset>\n")
print("hoc:", len(R), "bai")


# Trang chủ: khối "Video mới nhất" tự cập nhật (6 bài mới nhất đã ra mắt), giữa <!--VIDEO_MOI--> ... <!--/VIDEO_MOI-->
import re as _re
_ip = os.path.join(ROOT, "index.html"); _s = open(_ip, encoding="utf-8").read()
if "<!--VIDEO_MOI-->" in _s:
    _L = sorted(R, key=lambda v: v["d"], reverse=True)[:6]
    _c = "".join(f'<a class="vm-c" href="/hoc/{v["slug"]}.html"><small>{e(v["series"])} · {dmy(v["d"])}</small><b>{e(_ngan(v["h1"], 90))}</b><span>Xem video + bài viết »</span></a>' for v in _L)
    _blk = ('<!--VIDEO_MOI--><section id="videomoi"><style>#videomoi .vm-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px;margin-top:14px}'
            '#videomoi .vm-c{font-family:var(--body,system-ui,sans-serif);text-align:left;display:flex;flex-direction:column;gap:6px;background:var(--panel);border:1px solid var(--line);border-left:4px solid var(--gold);border-radius:14px;padding:14px 16px;color:var(--fg);text-decoration:none;min-height:44px}'
            '#videomoi .vm-c small{color:var(--mute);font-size:12.5px}#videomoi .vm-c b{font-size:16px;line-height:1.4}#videomoi .vm-c span{color:var(--gold);font-size:13.5px;font-weight:600}#videomoi .vm-c:hover{border-color:var(--gold)}#videomoi .vm-c *{text-align:left}@media(max-width:560px){#videomoi .vm-c:nth-child(n+5){display:none}}</style>'
            '<div class="wrap"><h2>Video mới nhất</h2><p class="sub">Mỗi video kèm bài viết, số liệu có nguồn. Tự cập nhật mỗi ngày.</p>'
            f'<div class="vm-g">{_c}</div><p class="sub" style="margin-top:10px"><a href="/hoc/">Xem toàn bộ thư viện bài học »</a></p></div></section><!--/VIDEO_MOI-->')
    _s = _re.sub(r"<!--VIDEO_MOI-->.*?<!--/VIDEO_MOI-->", lambda m: _blk, _s, flags=_re.S)
    open(_ip, "w", encoding="utf-8").write(_wp(_s))
