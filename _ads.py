# Gắn mã Google AdSense (ca-pub-1473458130993450) vào <head> mọi trang .html. Chạy sau mọi bước sinh trang.
import os, re
ROOT = os.path.dirname(os.path.abspath(__file__))
# (14/12) Trang chuyển hướng game sang wuxiaplay.com (12/12) không gắn quảng cáo/đo khách: trang chỉ tồn tại để chuyển đi.
STUB = lambda s: 'wuxiaplay.com' in s and ('location.replace' in s or 'http-equiv="refresh"' in s)
PUB = "ca-pub-1473458130993450"
TAG = ('<meta name="google-adsense-account" content="%s">\n'
       '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=%s" crossorigin="anonymous"></script>\n') % (PUB, PUB)
n = 0
for d, ds, fs in os.walk(ROOT):
    ds[:] = [x for x in ds if not x.startswith(('.', '_')) and x not in ('node_modules', 'nhandinhthitruong')]
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(d, f); s = open(p, encoding='utf-8', errors='ignore').read()
        if PUB in s or '</head>' not in s or STUB(s): continue
        s = s.replace('</head>', TAG + '</head>', 1); open(p, 'w', encoding='utf-8').write(s); n += 1
open(os.path.join(ROOT, 'ads.txt'), 'w').write("google.com, pub-1473458130993450, DIRECT, f08c47fec0942fa0\n")
print("gan adsense", n, "trang")

# PostHog (đo khách, 17/11/2026): gắn /ph.js mọi trang + mở CSP cho PostHog EU.
PH = '<script src="/ph.js" defer></script>\n'
PA, PC = "https://eu-assets.i.posthog.com", "https://eu.i.posthog.com"
def csp_ph(s):
    """(25/11 QL1) Bản cũ chỉ vá khi thấy đúng chuỗi "script-src 'self'" và bỏ qua trang đã có posthog ở connect-src
    → 556/814 trang (mã CP, F0, bài học, mở tài khoản…) bị CSP chặn PostHog, không đo được khách. Giờ vá theo từng chỉ thị."""
    m = re.search(r'(<meta http-equiv="Content-Security-Policy" content=")([^"]*)(")', s)
    if not m: return s
    ds = [x.strip() for x in m.group(2).split(';') if x.strip()]
    d = {x.split()[0]: x.split()[1:] for x in ds}; order = [x.split()[0] for x in ds]
    sc = [v for v in d.get('script-src', ["'self'"]) if v != "'none'"]
    for v in ("'self'", PA):
        if v not in sc: sc.append(v)
    cn = [v for v in d.get('connect-src', ["'self'"]) if v != "'none'"]
    for v in ("'self'", PC, PA):
        if v not in cn: cn.append(v)
    for k, v in (('script-src', sc), ('connect-src', cn)):
        if k not in d: order.insert(1, k)
        d[k] = v
    out = '; '.join(k + (' ' + ' '.join(d[k]) if d[k] else '') for k in order)
    return s[:m.start(2)] + out + s[m.end(2):]
m = 0
for d, ds, fs in os.walk(ROOT):
    ds[:] = [x for x in ds if not x.startswith(('.', '_')) and x not in ('node_modules', 'nhandinhthitruong')]
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(d, f); s = open(p, encoding='utf-8', errors='ignore').read(); s0 = s
        if '/ph.js' not in s and '</head>' in s and not STUB(s): s = s.replace('</head>', PH + '</head>', 1)
        s = csp_ph(s)
        if s != s0: open(p, 'w', encoding='utf-8').write(s); m += 1
print("gan posthog", m, "trang")

# Google Analytics 4 (26/11/2026, anh Huy duyệt "tạo GA"): tài sản chungkhoanhuynguyen.com, luồng web, mã G-SZC87T98J3.
# Gắn mọi trang (trừ trang nhận định riêng tư) + mở CSP. ph.js gọi gtag("event", …) cho zalo_1_1, zalo_nhom, mo_tk, soi_ma.
GA_ID = "G-SZC87T98J3"
GA = ('<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>\n'
      '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("js",new Date());gtag("config","%s");</script>\n') % (GA_ID, GA_ID)
GT = "https://www.googletagmanager.com"
GAC = ("https://*.google-analytics.com", "https://*.analytics.google.com", GT)
def csp_ga(s):
    m = re.search(r'(<meta http-equiv="Content-Security-Policy" content=")([^"]*)(")', s)
    if not m: return s
    ds = [x.strip() for x in m.group(2).split(';') if x.strip()]
    d = {x.split()[0]: x.split()[1:] for x in ds}; order = [x.split()[0] for x in ds]
    add = {'script-src': (GT, "'unsafe-inline'"), 'connect-src': GAC, 'img-src': ("https://*.google-analytics.com", GT)}
    for k, vs in add.items():
        cur = [v for v in d.get(k, ["'self'"]) if v != "'none'"]
        for v in vs:
            if v not in cur: cur.append(v)
        if k not in d: order.insert(1, k)
        d[k] = cur
    out = '; '.join(k + (' ' + ' '.join(d[k]) if d[k] else '') for k in order)
    return s[:m.start(2)] + out + s[m.end(2):]
g = 0
for d, ds, fs in os.walk(ROOT):
    ds[:] = [x for x in ds if not x.startswith(('.', '_')) and x not in ('node_modules', 'nhandinhthitruong')]
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(d, f); s = open(p, encoding='utf-8', errors='ignore').read(); s0 = s
        if GA_ID not in s and '<head' in s and '</head>' in s and not STUB(s):
            s = re.sub(r'(<head[^>]*>)', lambda mm: mm.group(1) + '\n' + GA, s, count=1)
        s = csp_ga(s)
        if s != s0: open(p, 'w', encoding='utf-8').write(s); g += 1
print("gan GA4", g, "trang")

# (26/11 Phòng Web, soát điện thoại) Nút/link chạm <24px trên khổ điện thoại: chữ F0 ở thanh menu, mã CP trong bảng/đoạn
# "Mã cổ phiếu khác", chữ cái mục lục Từ điển F0, link chủ đề chân trang. Sửa gốc 1 chỗ: gắn 1 khối CSS chung mọi trang.
TAP = ('<style id="tap24">@media(max-width:760px){input:not([type=checkbox]):not([type=radio]):not([type=range]),select,textarea{font-size:16px!important}.nav a{display:inline-block;padding:6px 0;min-width:24px;text-align:center}'
       'td a[href^="/ma/"],p a[href^="/ma/"],li a[href^="/ma/"],.az a{display:inline-block;min-width:24px;min-height:24px;line-height:24px;text-align:center}'
       '.meta a[href^="#k"]{display:inline-block;min-width:24px;min-height:24px;line-height:24px;text-align:center}'
       '.kw a{display:inline-block;padding:5px 0}}</style>\n')
t = 0
for d, ds, fs in os.walk(ROOT):
    ds[:] = [x for x in ds if not x.startswith(('.', '_')) and x not in ('node_modules', 'nhandinhthitruong', 'thienkiemmon', 'thuthanhlacduong')]
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(d, f); s = open(p, encoding='utf-8', errors='ignore').read(); s0 = s
        if '</head>' not in s or TAP in s or STUB(s): continue
        s = re.sub(r'<style id="tap24">.*?</style>\n?', '', s, flags=re.S)
        s = s.replace('</head>', TAP + '</head>', 1)
        if s != s0: open(p, 'w', encoding='utf-8').write(s); t += 1
print("gan CSS cham 24px", t, "trang")

# A3 (26/11 Phòng Web): thanh "Nhắn Zalo" + "Soi mã miễn phí" cố định đáy màn hình điện thoại – /hnbar.js mọi trang nội dung.
BAR = '<script src="/hnbar.js" defer></script>\n'
nb = 0
for d, ds, fs in os.walk(ROOT):
    ds[:] = [x for x in ds if not x.startswith(('.', '_')) and x not in ('node_modules', 'nhandinhthitruong', 'thienkiemmon', 'thuthanhlacduong', 'game', 'loanthelanhchua')]
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(d, f); s = open(p, encoding='utf-8', errors='ignore').read()
        if '/hnbar.js' in s or '</head>' not in s or STUB(s): continue
        s = s.replace('</head>', BAR + '</head>', 1); open(p, 'w', encoding='utf-8').write(s); nb += 1
print("gan thanh nut day", nb, "trang")

# (27/11 Phòng Web, việc QL1 giao 26/11) CSP đang CHẶN AdSense: trang có thẻ CSP mà script-src thiếu pagead2.googlesyndication.com
# → quảng cáo không chạy. Mở đủ miền AdSense theo từng chỉ thị (chỉ thị thiếu thì lấy giá trị default-src làm gốc, đúng luật CSP).
ADS = {'script-src': ("https://pagead2.googlesyndication.com", "https://*.googlesyndication.com", "https://adservice.google.com",
                      "https://www.googletagservices.com", "https://*.adtrafficquality.google"),
       'frame-src': ("https://googleads.g.doubleclick.net", "https://*.doubleclick.net", "https://tpc.googlesyndication.com",
                     "https://*.googlesyndication.com", "https://www.google.com", "https://*.adtrafficquality.google"),
       'img-src': ("https://*.googlesyndication.com", "https://*.g.doubleclick.net", "https://*.google.com", "https://*.gstatic.com",
                   "https://*.adtrafficquality.google"),
       'connect-src': ("https://*.googlesyndication.com", "https://*.adtrafficquality.google", "https://*.google.com", "https://*.doubleclick.net")}
def csp_ads(s):
    m = re.search(r'(<meta http-equiv="Content-Security-Policy" content=")([^"]*)(")', s)
    if not m: return s
    ds = [x.strip() for x in m.group(2).split(';') if x.strip()]
    d = {x.split()[0]: x.split()[1:] for x in ds}; order = [x.split()[0] for x in ds]
    base = [v for v in d.get('default-src', ["'self'"]) if v != "'none'"] or ["'self'"]
    for k, vs in ADS.items():
        src = d.get(k) if k in d else (d.get('child-src') if k == 'frame-src' and 'child-src' in d else base)
        cur = [v for v in src if v != "'none'"]
        for v in vs:
            if v not in cur: cur.append(v)
        if k not in d: order.insert(1, k)
        d[k] = cur
    out = '; '.join(k + (' ' + ' '.join(d[k]) if d[k] else '') for k in order)
    return s[:m.start(2)] + out + s[m.end(2):]
na = 0
for d, ds, fs in os.walk(ROOT):
    ds[:] = [x for x in ds if not x.startswith(('.', '_')) and x not in ('node_modules', 'nhandinhthitruong')]
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(d, f); s = open(p, encoding='utf-8', errors='ignore').read()
        if PUB not in s: continue
        s2 = csp_ads(s)
        if s2 != s: open(p, 'w', encoding='utf-8').write(s2); na += 1
print("mo CSP AdSense", na, "trang")

# (14/12 Phòng Web – tốc độ) Lighthouse 7/12: trang chủ 67 điểm, lỗi "Reduce the impact of third-party code" (GA + AdSense
# tải ngay khi mở trang, chiếm luồng chính). Đổi 2 thẻ <script async src> thành 1 đoạn nạp trễ: tải khi khách chạm/cuộn/gõ
# phím lần đầu, hoặc 4 giây sau khi trang tải xong. gtag()/adsbygoogle.push() vẫn xếp hàng trong dataLayer nên không mất sự kiện.
# Chuỗi vẫn chứa GA_ID và PUB nên các bước gắn ở trên coi như đã gắn (không gắn lặp).
GA_TAG = '<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>' % GA_ID
AD_TAG = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=%s" crossorigin="anonymous"></script>' % PUB
TRE = ('<script id="tre3p">(function(w,d){var u=0;function L(){if(u)return;u=1;'
       '[["https://www.googletagmanager.com/gtag/js?id=%s"],["https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=%s",1]]'
       '.forEach(function(a){var s=d.createElement("script");s.async=true;s.src=a[0];if(a[1])s.crossOrigin="anonymous";d.head.appendChild(s)})}'
       '["pointerdown","keydown","touchstart","scroll"].forEach(function(e){w.addEventListener(e,L,{once:true,passive:true})});'
       'w.addEventListener("load",function(){setTimeout(L,4000)})})(window,document)</script>') % (GA_ID, PUB)
nt = 0
for d, ds, fs in os.walk(ROOT):
    ds[:] = [x for x in ds if not x.startswith(('.', '_')) and x not in ('node_modules', 'nhandinhthitruong')]
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(d, f); s = open(p, encoding='utf-8', errors='ignore').read()
        if GA_TAG not in s and AD_TAG not in s: continue
        s2 = s
        if GA_TAG in s2: s2 = s2.replace(GA_TAG, TRE if 'id="tre3p"' not in s2 else '', 1)
        if AD_TAG in s2: s2 = s2.replace(AD_TAG, TRE if 'id="tre3p"' not in s2 else '', 1)
        if s2 != s: open(p, 'w', encoding='utf-8').write(s2); nt += 1
print("nap tre GA+AdSense", nt, "trang")

# (20/12 Phòng Web) Bảng số .mt: hàng đầu toàn ô <td><b>…</b></td> → <th scope="col">; bảng không có hàng tiêu đề
# (vd "Giá đóng cửa | 47,05 | 18/12") → ô đầu mỗi hàng thành <th scope="row">. Lighthouse báo "td không có tiêu đề"
# ở /ma/*, /gia-vang-sjc-hom-nay.html, /dinh-gia-co-phieu.html; trình đọc màn hình đọc được tên cột. Chỉ làm ở trang
# có CSS .mt th (ma.py sinh) để giao diện không đổi.
TB = re.compile(r"(<table class=['\"]mt['\"][^>]*>)(.*?)(</table>)", re.S)
TR = re.compile(r"<tr\b[^>]*>.*?</tr>", re.S)
HC = re.compile(r"<td((?: class=['\"][^'\"]*['\"])?)><b>(.*?)</b></td>", re.S)
def th_hoa(s):
    def one(m):
        a, body, z = m.groups()
        if '<th' in body: return m.group(0)
        rows = TR.findall(body)
        if not rows: return m.group(0)
        r0 = rows[0]; cells = re.findall(r"<td\b.*?</td>", r0, re.S)
        if cells and all(HC.fullmatch(c) for c in cells):
            body = body.replace(r0, HC.sub(lambda c: '<th scope="col"%s>%s</th>' % (c.group(1), c.group(2)), r0), 1)
        else:
            body = TR.sub(lambda r: re.sub(r"<td((?: class=['\"][^'\"]*['\"])?)>(.*?)</td>", lambda c: '<th scope="row"%s>%s</th>' % (c.group(1), c.group(2)), r.group(0), count=1, flags=re.S), body)
        return a + body + z
    return TB.sub(one, s)
t = 0
for d, ds, fs in os.walk(ROOT):
    ds[:] = [x for x in ds if not x.startswith(('.', '_')) and x not in ('node_modules', 'nhandinhthitruong')]
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(d, f); s = open(p, encoding='utf-8', errors='ignore').read()
        if '.mt th{' not in s or "class='mt'" not in s and 'class="mt"' not in s: continue
        s2 = th_hoa(s)
        if s2 != s: open(p, 'w', encoding='utf-8').write(s2); t += 1
print("tieu de bang", t, "trang")

# (23/12 Phòng Web) Cloudflare Web Analytics: Cloudflare tự chèn beacon static.cloudflareinsights.com vào mọi trang,
# CSP chặn → lỗi console trên mọi trang (Lighthouse "Chuẩn" 73). Mở CSP cho beacon (chỉ đo lượt xem, không cookie).
CFS, CFC = "https://static.cloudflareinsights.com", "https://cloudflareinsights.com"
def csp_cf(s):
    m = re.search(r'(<meta http-equiv="Content-Security-Policy" content=")([^"]*)(")', s)
    if not m: return s
    ds = [x.strip() for x in m.group(2).split(';') if x.strip()]
    d = {x.split()[0]: x.split()[1:] for x in ds}; order = [x.split()[0] for x in ds]
    for k, v in (('script-src', CFS), ('connect-src', CFC)):
        cur = [x for x in d.get(k, ["'self'"]) if x != "'none'"]
        if v not in cur: cur.append(v)
        if k not in d: order.insert(1, k)
        d[k] = cur
    out = '; '.join(k + (' ' + ' '.join(d[k]) if d[k] else '') for k in order)
    return s[:m.start(2)] + out + s[m.end(2):]
c = 0
for d, ds, fs in os.walk(ROOT):
    ds[:] = [x for x in ds if not x.startswith(('.', '_')) and x not in ('node_modules', 'nhandinhthitruong')]
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(d, f); s = open(p, encoding='utf-8', errors='ignore').read(); s0 = s
        s = csp_cf(s)
        if s != s0: open(p, 'w', encoding='utf-8').write(s); c += 1
print("mo CSP cloudflare beacon", c, "trang")

# E8 (2/1/2027 Phòng Web): khai báo ứng dụng web (thêm vào màn hình chính) ở trang chủ, trang Soi mã, bản tin sáng. Chạy mất mạng: /sw.js do ph.js bật.
MF = '<link rel="manifest" href="/manifest.webmanifest">\n'
k = 0
for f in ("index.html", "soi-ma-mien-phi.html", "ban-tin-sang.html"):
    p = os.path.join(ROOT, f)
    if not os.path.exists(p): continue
    s = open(p, encoding='utf-8', errors='ignore').read()
    if 'rel="manifest"' in s or '</head>' not in s: continue
    open(p, 'w', encoding='utf-8').write(s.replace('</head>', MF + '</head>', 1)); k += 1
print("gan manifest", k, "trang")
