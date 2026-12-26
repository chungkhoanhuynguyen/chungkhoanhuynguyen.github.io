# -*- coding: utf-8 -*-
"""bts.py (Phòng Web 26/12/2026) – C6 bản tin sáng 5 dòng + C7 lịch sự kiện 7 ngày: /ban-tin-sang.html
ma.py dựng cả trang; info.yml (07:47, 11:47… VN) chạy `python bts.py` để thay khối giữa <!--bts--> và <!--/bts--> cùng tiêu đề, ngày.
Chỉ đọc data/*.bin đã có, không gọi mạng. Số nào thiếu hoặc cũ quá 7 ngày thì bỏ dòng đó, không đoán. Không nhận định, không dự báo."""
import os, re, html, datetime as dt
import hncodec
ROOT = os.path.dirname(os.path.abspath(__file__))
TRANG = "ban-tin-sang.html"
D = lambda p: hncodec.load(os.path.join(ROOT, p), {}) or {}
e = lambda s: html.escape(str(s if s is not None else ""), quote=True)
EPOCH = dt.date(1970, 1, 1)
THU = ["thứ Hai", "thứ Ba", "thứ Tư", "thứ Năm", "thứ Sáu", "thứ Bảy", "Chủ nhật"]


def so(v, k=2):
    return ("−" if v < 0 else "") + f"{abs(v):,.{k}f}".replace(",", "#").replace(".", ",").replace("#", ".")
def pt(v, k=2): return ("+" if v >= 0 else "−") + so(abs(v), k) + "%"
def nd(d): return f"{d.day}/{d.month}"
def mau(v, t): return f"<span class='{'up' if v >= 0 else 'dn'}'>{t}</span>"


def bay_gio(): return dt.datetime.now(dt.timezone(dt.timedelta(hours=7)))


def dong(now):
    """5 dòng: [(nhãn, html)] – mỗi dòng ghi rõ số của ngày nào."""
    o, hn = [], now.date()
    moi = lambda d: (hn - d).days <= 7
    # 1. VN-Index: chỉ lấy phiên đã đóng cửa (recent.bin ghi sau 15:17)
    b = (D("data/c/recent.bin").get("b") or {}).get("VNINDEX") or []
    if len(b) > 1:
        ng, c, tr = dt.date.fromisoformat(b[-1][0]), b[-1][4] / 100, b[-2][4] / 100
        if moi(ng):
            t = f"Phiên {THU[ng.weekday()]} {nd(ng)} đóng cửa <b>{so(c)} điểm</b>, {mau(c - tr, ('+' if c >= tr else '−') + so(abs(c - tr)) + ' điểm (' + pt((c / tr - 1) * 100) + ')')}."
            lv, mw = D("data/c/live.bin"), D("data/mw.bin")
            if lv.get("d") == ng.isoformat() and str(lv.get("t", "")) >= "14:45":
                sm = [x[0] for x in D("data/c/syms.bin").get("s", []) if x[1] == "H"]
                gt = sum(lv["b"][s][6] for s in sm if s in lv["b"]) / 10
                if gt > 1000: t += f" Giá trị khớp lệnh sàn HOSE khoảng {so(gt / 1000, 1)} nghìn tỷ đồng."
            vn = (mw.get("vn") or [None])[0]
            if vn and abs(vn - c) < 0.02 and mw.get("breadth"):      # bảng thị trường đúng của phiên này
                a, _, g = mw["breadth"]
                t += " Số mã tăng nhiều hơn số mã giảm." if a > g * 1.1 else " Số mã giảm nhiều hơn số mã tăng." if g > a * 1.1 else " Số mã tăng và giảm gần bằng nhau."
                sec = [x for x in mw.get("sec", []) if x[0] != "Khác"]
                if len(sec) > 5: t += f" Trong 150 mã lớn nhất, nhóm {e(sec[0][0].lower())} đi tốt nhất ({pt(sec[0][1], 1)}), nhóm {e(sec[-1][0].lower())} yếu nhất ({pt(sec[-1][1], 1)})."
            o.append(("VN-Index", t))
    W = {r[0]: r for r in D("data/wm.bin").get("s", [])}
    def gia(k):
        r = W.get(k)
        if not r or len(r[6]) < 2: return None
        d = EPOCH + dt.timedelta(days=r[5][-1])
        return (d, r[6][-1], (r[6][-1] / r[6][-2] - 1) * 100) if moi(d) else None
    # 2. Chứng khoán thế giới
    x = [(n, gia(k)) for k, n in (("spx", "S&P 500"), ("ixic", "Nasdaq"), ("n225", "Nikkei 225 (Nhật)"), ("kospi", "KOSPI (Hàn Quốc)"))]
    x = [(n, g) for n, g in x if g]
    if x: o.append(("Thế giới", "; ".join(f"{e(n)} {mau(g[2], pt(g[2]))} (phiên {nd(g[0])})" for n, g in x) + "."))
    # 3. Vàng
    s = D("data/sjc.bin")
    if s.get("ban"):
        ng = dt.datetime.strptime(s["ngay"], "%d/%m/%Y").date(); L = s.get("lich", [])
        if moi(ng):
            t = f"SJC mua vào {so(s['mua'], 1)}, bán ra <b>{so(s['ban'], 1)} triệu đồng/lượng</b> ({s['gio']} ngày {nd(ng)})"
            if len(L) > 1:
                v = round(L[-1][1] - L[-2][1], 2); hq = L[-2][0][:5].lstrip("0").replace("/0", "/")
                t += f", giá bán không đổi so với {hq}" if abs(v) < 0.05 else f", {'tăng' if v > 0 else 'giảm'} {so(abs(v), 1)} triệu so với {hq}"
            t += f". Đắt hơn vàng thế giới quy đổi {so(s['chenh'], 1)} triệu/lượng."
            g = gia("gold")
            if g: t += f" Vàng thế giới {so(g[1], 1)} USD/ounce, {mau(g[2], pt(g[2]))} (phiên {nd(g[0])})."
            o.append(("Vàng", t))
    # 4. USD và dầu
    u, x, br = gia("usdvnd"), gia("dxy"), gia("brent"); t = []
    if u: t.append(f"1 USD đổi khoảng <b>{so(u[1], 0)} đồng</b> trên thị trường quốc tế ({nd(u[0])})")
    if x: t.append(f"chỉ số sức mạnh đồng USD (DXY) {so(x[1])} điểm, {mau(x[2], pt(x[2]))} ({nd(x[0])})")
    if br: t.append(f"dầu Brent {so(br[1])} USD/thùng, {mau(br[2], pt(br[2]))} (phiên {nd(br[0])})")
    if t: o.append(("USD và dầu", "; ".join(t) + "."))
    # 5. Lãi suất
    f = D("data/mac.bin").get("fed") or {}; y = gia("us10"); t = []
    if f.get("lo") is not None:
        hd = f.get("next") or {}
        t.append(f"Ngân hàng Trung ương Mỹ (Fed) đang giữ <b>{so(f['lo'])}–{so(f['hi'])}%</b>")
        if hd.get("ann"): t[-1] += f", lần công bố tới lúc {hd['ann'][11:16]} ngày {nd(dt.date.fromisoformat(hd['ann'][:10]))} giờ Việt Nam"
    if y: t.append(f"lợi suất trái phiếu Mỹ 10 năm {so(y[1])}% ({nd(y[0])})")
    if t: o.append(("Lãi suất", "; ".join(t) + "."))
    return o


def lich(now, toi=7, moi_ngay=6):
    """C7: sự kiện từ hôm nay tới 7 ngày sau, mỗi ngày tối đa 6 mã, xếp theo vốn hoá. [(ngày, [(mã, loại, nội dung, link?)], số còn lại)]"""
    hn = now.date(); han = [(hn + dt.timedelta(days=i)).isoformat() for i in range(toi + 1)]
    fv = D("data/fund.bin"); fv = fv.get("v", fv); im = fv["f"].index("mc") if fv.get("f") else 0
    mc = lambda s: ((fv.get("d") or {}).get(s) or [0] * 20)[im] or 0
    g = {d: [] for d in han}; ny = {}
    for x in D("data/ev.bin").get("e", []):
        if x[5] not in g: continue
        if x[2] == "Niêm yết mới" and "HOSE" in x[3]: ny.setdefault(x[5], []).append(x[0]); continue
        if x[2] == "Giao dịch bổ sung": continue        # cổ phiếu niêm yết thêm, ít người cần
        g[x[5]].append(x)
    for x in D("data/mac.bin").get("e", []):
        if x[5] in g: g[x[5]].insert(0, ["", "vm", x[2], x[3], "", x[5], "", ""])
    chuyen = {m for v in ny.values() for m in v}     # hủy niêm yết HNX để sang HOSE là chuyển sàn, không phải bị hủy
    g = {d: [x for x in v if not (x[2] == "Hủy niêm yết" and "HNX" in x[3] and x[0] in chuyen)] for d, v in g.items()}
    out = []
    for d in han:
        L = [x for x in g[d] if x[1] == "vm"] + sorted([x for x in g[d] if x[1] != "vm"], key=lambda x: -mc(x[0]))
        for s in (ny.get(d, []) if len(ny.get(d, [])) <= 5 else []): L.append([s, "ph", "Niêm yết mới", "Ngày giao dịch đầu tiên trên HOSE", "", d, "", ""])
        k = L[:moi_ngay]
        if len(ny.get(d, [])) > 5: k.insert(0, ["", "ph", "Chuyển sàn", f"{len(ny[d])} mã có phiên giao dịch đầu tiên trên HOSE", "", d, "", ""])
        if k: out.append((dt.date.fromisoformat(d), k, len(L) - min(len(L), moi_ngay)))
    return out


def _nd(x):
    t = re.sub(r"\((\d{4,}) đ/cp\)", lambda m: f"({int(m.group(1)):,} đồng/cổ phiếu)".replace(",", "."), x[3]); t = re.sub(r"\((\d{1,3}) đ/cp\)", r"(\1 đồng/cổ phiếu)", t)
    if x[6] == "Thanh toán" and x[7]: t += f", trả ngày {nd(dt.date.fromisoformat(x[7]))}"
    return t


def khoi(now=None):
    now = now or bay_gio(); hn = now.date()
    o = [f"<p class='meta'>Cập nhật {now:%H:%M} {THU[hn.weekday()]}, {hn.day}/{hn.month}/{hn.year}</p>", "<ol class='bts' id='bts-5'>"]
    o += [f"<li><b class='h'>{a}</b> {b}</li>" for a, b in dong(now)]
    o.append("</ol><div class='cta'><button type='button' class='btn b1' id='bts-gui' hidden>Gửi bản tin cho bạn bè</button><a class='btn b2' href='https://zalo.me/g/jbnbiq994' target='_blank' rel='noopener'>Vào nhóm Zalo cộng đồng</a></div><p class='vgt' id='bts-bao' role='status'></p>")
    o.append("<h2 id='lich'>Lịch sự kiện 7 ngày tới</h2>")
    L = lich(now)
    if any(x[4] == "GDKHQ" for _, k, _ in L for x in k): o.append("<p>Với cổ tức, ngày trong lịch là ngày giao dịch không hưởng quyền: mua từ ngày đó không nhận cổ tức đợt này.</p>")
    if not L: o.append("<p>Chưa có sự kiện nào trong 7 ngày tới.</p>")
    for d, k, con in L:
        o.append(f"<h3>{THU[d.weekday()][:1].upper() + THU[d.weekday()][1:]} {nd(d)}</h3><ul class='btl'>")
        for x in k:
            ma = f"<a href='/ma/{x[0]}.html'><b>{e(x[0])}</b></a> · " if x[0] and os.path.exists(os.path.join(ROOT, "ma", x[0] + ".html")) else f"<b>{e(x[0])}</b> · " if x[0] else ""
            t = e(_nd(x))
            if x[2] == "Chuyển sàn": t += ". <a href='/f0/co-phieu-hnx-chuyen-sang-hose.html'>Cần biết gì</a>"
            o.append(f"<li>{ma}{e(x[2])}: {t}</li>")
        if con: o.append(f"<li class='n'>và {con} sự kiện khác, xem <a href='/#lichsk'>lịch đầy đủ</a></li>")
        o.append("</ul>")
    return "\n".join(o)


def tieu_de(now=None):
    d = (now or bay_gio()).date()
    return f"Chứng khoán hôm nay {d.day}/{d.month}/{d.year}: bản tin sáng 5 dòng"


CSS = ("<style>.bts{list-style:none;padding:0;margin:14px 0;counter-reset:b}.bts li{margin:0;padding:14px 0;border-bottom:1px solid var(--line);line-height:1.65}.bts .h{display:block;color:var(--acc);margin-bottom:2px}"
       ".btl{padding-left:20px;margin:6px 0 16px}.btl li{margin:6px 0;line-height:1.6}.btl .n{color:var(--mute)}.btl a,.bts a{display:inline-block;min-height:24px}.vgt{font-size:13px;color:var(--mute);line-height:1.6}"
       "button.btn{border:0;cursor:pointer;font:inherit;font-weight:700}button.btn:active{transform:scale(.97)}.btn[hidden]{display:none}</style>")


def cap_nhat_trang():
    p = os.path.join(ROOT, TRANG)
    if not os.path.exists(p): print("bts: chưa có trang"); return
    now = bay_gio(); s = open(p, encoding="utf-8").read(); a, b = s.find("<!--bts-->"), s.find("<!--/bts-->")
    if a < 0 or b < 0: print("bts: không thấy dấu khối"); return
    s = s[:a + 10] + khoi(now) + s[b:]
    s = re.sub(r"Chứng khoán hôm nay \d+/\d+/\d{4}: bản tin sáng 5 dòng", tieu_de(now), s)
    s = re.sub(r'"dateModified": "\d{4}-\d\d-\d\d"', f'"dateModified": "{now:%Y-%m-%d}"', s)
    open(p, "w", encoding="utf-8").write(s); print("bts:", len(dong(now)), "dong,", len(lich(now)), "ngay co su kien")


if __name__ == "__main__":
    cap_nhat_trang()
