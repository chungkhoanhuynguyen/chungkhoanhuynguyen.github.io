# -*- coding: utf-8 -*-
"""nhan_dinh.py (31/12/2026) – phần suy luận kinh tế: /lai-suat-va-chung-khoan.html, khối ở mục Vĩ mô trang chủ, 2 bảng ảnh có thương hiệu.
Mọi chữ và số nằm trong data/nhan_dinh.json. Muốn cập nhật: sửa tệp đó (số, ngày, nguồn, câu suy luận) rồi đẩy lên.
ma.py dựng trang; `python nhan_dinh.py` cập nhật khối trang chủ; `python _kiem/ve_bang.py` vẽ lại ảnh (workflow ve_bang.yml tự chạy cả ba)."""
import os, re, json, html
ROOT = os.path.dirname(os.path.abspath(__file__))
TRANG = "lai-suat-va-chung-khoan.html"
B = "https://chungkhoanhuynguyen.com"
D = json.load(open(os.path.join(ROOT, "data/nhan_dinh.json"), encoding="utf-8"))
e = lambda s: html.escape(str(s), quote=True)
_y, _m, _d = D["ngay"].split("-"); NGAY = f"{int(_d)}/{int(_m)}/{_y}"
HUONG = {"len": ("len", "Đẩy lãi lên"), "xuong": ("xuong", "Kéo lãi xuống")}
CHIEU = {"nang": ("len", "Nặng gánh"), "hai": ("hai", "Hai chiều"), "nhe": ("xuong", "Nhẹ gánh")}
ANH = lambda i: f"img/bang/lai-suat-va-chung-khoan-{i}.png"


def nguon(ks):
    o = []
    for k in ks or []:
        if not k: continue
        t, ng, u = D["nguon"][k]
        o.append((f'<a href="{e(u)}" rel="noopener nofollow">{e(t)}</a>' if u else e(t)) + f" ({e(ng)})")
    return '<small class="nd-ng">Nguồn: ' + "; ".join(o) + "</small>" if o else ""
def the(c): return f'<span class="nd-t {c[0]}">{c[1]}</span>'


def than():
    o = [f'<p class="nd-kl"><b>{e(D["ket_luan"])}.</b> {e(D["ket_luan_phu"])}</p><p>{e(D["tom"])}</p>',
         '<div class="nd-so">' + "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span><small>{e(c)}</small></div>" for a, b, c in D["so"]) + "</div>",
         f'<p class="meta">Bản ngày {NGAY}, ngày của từng số ghi cạnh số đó. Mỗi ý có hai phần: <b>số liệu</b> kèm nguồn, và <b>suy luận</b> của Chứng Khoán Huy Nguyễn. Suy luận có thể sai, cuối bài có ghi khi nào thì sai.</p>',
         '<div class="nd-nut"><a class="btn b1" href="#bang">Lưu hoặc gửi bảng ảnh</a><a class="btn b2" href="#nganh">Xem theo nhóm cổ phiếu</a></div>']
    for h, t in (("len", "Bốn lực đang đẩy lãi suất lên"), ("xuong", "Ba lực đang kéo lãi suất xuống")):
        o.append(f"<h2>{t}</h2>")
        for x in D["y"]:
            if x["huong"] != h: continue
            o.append(f'<section class="nd-y"><h3>{e(x["ten"])} {the(HUONG[h])}</h3><p>{e(x["that"])} {nguon(x["ng"])}</p>'
                     f'<div class="nd-sl"><p><b>Vì sao:</b> {e(x["vi"])}</p><p><b>Tới cổ phiếu:</b> {e(x["cp"])} {nguon(x.get("ngcp"))}</p></div></section>')
    o.append(f'<p class="nd-chot">{e(D["chot"])}</p>')
    o.append('<h2 id="nganh">Nhóm cổ phiếu nào nhẹ, nhóm nào nặng</h2><p>Cùng một mức lãi suất, doanh nghiệp vay nhiều và doanh nghiệp nhiều tiền mặt đi hai hướng khác nhau. Trong mỗi nhóm vẫn có doanh nghiệp khoẻ và yếu, nên bảng ghi thêm điều gì giúp họ đỡ hơn.</p>')
    for x in D["nganh"]:
        o.append(f'<section class="nd-y"><h3>{e(x["ten"])} {the(CHIEU[x["chieu"]])}</h3><p>{e(x["that"])} {nguon(x["ng"])}</p>'
                 f'<div class="nd-sl"><p><b>Vì sao:</b> {e(x["vi"])}</p><p><b>Đỡ hơn khi:</b> {e(x["do"])}.</p></div></section>')
    g = D["gia"]
    o.append(f'<h2>Giá cổ phiếu đã tính tới đâu</h2><p>{e(g["that"])} {nguon(g["ng"])}</p><div class="nd-sl"><p><b>Suy luận:</b> {e(g["vi"])}</p></div>')
    o.append('<h2>Bảy con số cần theo dõi</h2><div class="nd-td" role="table" aria-label="Chỉ số cần theo dõi"><div role="row" class="h"><span role="columnheader">Theo dõi</span><span role="columnheader">Mới nhất</span><span role="columnheader">Lãi dễ giảm sớm nếu</span><span role="columnheader">Lãi còn cao lâu nếu</span></div>'
             + "".join(f'<div role="row"><span role="cell" class="t">{e(x["ten"])}</span><span role="cell" class="m"><b>{e(x["moi"])}</b> <small>{e(x["ngay"])}</small></span><span role="cell" class="s">{e(x["som"])}</span><span role="cell" class="l">{e(x["lau"])}</span></div>' for x in D["theo_doi"]) + "</div>"
             + nguon(list(dict.fromkeys(k for x in D["theo_doi"] for k in x["ng"]))) + '<p class="meta">Các ngưỡng ở hai cột sau là suy luận của web, không phải mục tiêu của cơ quan nào.</p>')
    o.append('<h2>Lịch cần nhớ</h2><ul class="nd-li">' + "".join(f"<li><b>{e(a)}</b><span>{e(b)}<small>{e(c)}</small></span></li>" for a, b, c, _ in D["lich"]) + "</ul>" + nguon(list(dict.fromkeys(x[3] for x in D["lich"]))))
    o.append('<h2>Ba kịch bản</h2><div class="nd-kb">' + "".join(f'<section class="k{i}"><small>{e(k["ten"])}</small><h3>{e(k["tt"])}</h3><p><b>Khi:</b> {e(k["dk"])}</p><p><b>Thì:</b> {e(k["cp"])}</p></section>' for i, k in enumerate(D["kich_ban"])) + "</div>")
    o.append("<h2>Khi nào nhận định này sai</h2><ul>" + "".join(f"<li>{e(x)}</li>" for x in D["sai"]) + "</ul>")
    v = D["ngay"].replace("-", "")
    o.append('<h2 id="bang">Lưu và gửi bảng ảnh</h2><p>Hai bảng gom đủ các ý trên, đọc được trên điện thoại. Anh chị cứ lưu và gửi cho người cần.</p><div class="nd-bg">'
             + "".join(f'<figure><a href="/{ANH(i)}?v={v}"><img src="/{ANH(i)}?v={v}" width="1080" height="1527" loading="lazy" alt="{e(t)}, {NGAY}, Chứng Khoán Huy Nguyễn"></a><figcaption>{e(t)}</figcaption>'
                       f'<div class="nd-nut"><a class="btn b1" href="/{ANH(i)}?v={v}" download="chung-khoan-huy-nguyen-lai-suat-{v}-{i}.png">Lưu ảnh</a><button type="button" class="btn b2 nd-gui" data-a="/{ANH(i)}?v={v}">Gửi cho bạn</button></div></figure>'
                       for i, t in ((1, "Bảng 1: vì sao lãi suất khó giảm nhanh"), (2, "Bảng 2: tác động tới cổ phiếu, chỉ số theo dõi, kịch bản"))) + "</div>")
    o.append("<h2>Câu hỏi thường gặp</h2>" + "".join(f"<h3>{e(a)}</h3><p>{e(b)}</p>" for a, b in D["hoi"]))
    o.append("<p>Đọc thêm: <a href='/f0/lai-suat-tang-anh-huong-chung-khoan.html'>lãi suất tăng ảnh hưởng chứng khoán thế nào</a> · <a href='/f0/fed-tang-giam-lai-suat-tac-dong.html'>Fed tác động tới Việt Nam ra sao</a> · <a href='/lai-suat-tiet-kiem-ngan-hang.html'>bảng lãi suất tiết kiệm</a> · <a href='/chu-de/lai-suat-tiet-kiem.html'>chủ đề lãi suất</a>.</p>")
    o.append("<p><small class='n'>Bài chia sẻ kiến thức và quan điểm của Chứng Khoán Huy Nguyễn, không phải khuyến nghị mua bán, vay hay gửi tiền.</small></p>")
    return "\n".join(o) + CSS + '<script src="/nd.js" defer></script>'


CSS = """<style>.nd-kl{font-size:20px;line-height:1.55;border-left:4px solid var(--gold);padding:4px 0 4px 16px;margin:16px 0}.nd-so{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:16px 0}.nd-so>div{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:12px 14px;line-height:1.4}.nd-so b{display:block;font-size:24px;font-weight:800;font-variant-numeric:tabular-nums}.nd-so span{display:block;font-size:14px}.nd-so small,.nd-li small,.nd-td small{color:var(--mute);font-size:13px}
.nd-nut{display:flex;flex-wrap:wrap;gap:10px;margin:16px 0}.nd-nut .btn{min-height:44px;font-family:inherit;cursor:pointer;line-height:24px;transition:transform .12s ease-out}.nd-nut .btn:active{transform:scale(.97)}
.nd-y{padding:16px 0;border-top:1px solid var(--line)}h2+.nd-y{border-top:0;padding-top:4px}.nd-y h3{margin:0 0 6px;font-size:19px;line-height:1.4}.nd-y p{margin:0 0 8px}.nd-t{display:inline-block;font-size:13px;line-height:1.4;font-weight:700;border-radius:6px;padding:3px 9px;margin-left:4px;vertical-align:2px;white-space:nowrap}@media(max-width:640px){.nd-t{margin-left:0}}.nd-t.len{background:#f9e1dc;color:#8f2415}.nd-t.xuong{background:#d9efe2;color:#0b5a34}.nd-t.hai{background:#f5e8c8;color:#6b4a08}
.nd-sl{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:8px 0}.nd-sl p{margin:0 0 6px}.nd-sl p:last-child{margin:0}.nd-ng{display:block;color:var(--mute);font-size:13px;line-height:1.55;margin-top:4px}.nd-ng a{color:var(--mute)}.nd-chot{background:#2a1840;color:#fff;border-radius:12px;padding:16px 18px;font-weight:600;margin:16px 0}
.nd-td{margin:14px 0;font-size:15px;line-height:1.5}.nd-td>div{display:grid;grid-template-columns:1.25fr 1fr 1.35fr 1.2fr;gap:12px;padding:10px 0;border-bottom:1px solid var(--line)}.nd-td .h{color:var(--mute);font-weight:600;font-size:14px}.nd-td .t{font-weight:600}.nd-td .m small{white-space:nowrap}
.nd-li{list-style:none;padding:0;margin:12px 0}.nd-li li{display:grid;grid-template-columns:104px 1fr;gap:12px;padding:9px 0;border-bottom:1px solid var(--line);line-height:1.5}.nd-li li small{display:block}
.nd-kb{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:14px 0}.nd-kb section{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 16px;font-size:15px;line-height:1.6}.nd-kb small{font-weight:700;color:var(--mute);font-size:13px}.nd-kb h3{margin:2px 0 8px;font-size:18px;line-height:1.35}.nd-kb p{margin:0 0 8px}.nd-kb .k0{background:#2a1840;border-color:#2a1840;color:#fff}.nd-kb .k0 small{color:#f5d27a}
.nd-bg{display:grid;grid-template-columns:1fr 1fr;gap:18px}.nd-bg figure{margin:0}.nd-bg img{width:100%;height:auto;display:block;border:1px solid var(--line);border-radius:10px}.nd-bg figcaption{font-size:14px;color:var(--mute);margin-top:8px}.nd-bg .nd-nut{margin:8px 0}
@media(max-width:640px){.nd-kl{font-size:18px}.nd-so{grid-template-columns:1fr}.nd-so>div{display:grid;grid-template-columns:auto 1fr;column-gap:12px;align-items:baseline}.nd-so small{grid-column:2}.nd-so b{min-width:112px;font-size:21px}.nd-kb,.nd-bg{grid-template-columns:1fr}.nd-td .h{display:none}.nd-td>div{grid-template-columns:1fr auto;gap:2px 12px;padding:12px 0}.nd-td .m{text-align:right}.nd-td .m small{display:block}.nd-td .s,.nd-td .l{grid-column:1/-1}.nd-td .s::before{content:"Dễ giảm sớm nếu: ";color:var(--mute)}.nd-td .l::before{content:"Còn cao lâu nếu: ";color:var(--mute)}}
@media(prefers-color-scheme:dark){.nd-t.len{background:#4a1d16;color:#ffc2b5}.nd-t.xuong{background:#10402a;color:#a9e8c5}.nd-t.hai{background:#43330f;color:#f5d27a}}</style>"""


def faq():
    return [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": b}} for a, b in D["hoi"]]}]


def trang_chu():
    """Khối kết luận + nút sang trang đầy đủ, nằm trong mục Vĩ mô của trang chủ, giữa <!--nd--> và <!--/nd-->."""
    p = os.path.join(ROOT, "index.html"); s = open(p, encoding="utf-8").read()
    k = ('<!--nd--><a class="nd-h" href="/' + TRANG + f'"><small>Suy luận kinh tế · {NGAY}</small><b>{e(D["ket_luan"])}</b><span>{e(D["ket_luan_phu"])} Xem vì sao, nhóm cổ phiếu nào nhẹ, nhóm nào nặng và ba kịch bản.</span><i>Đọc nhận định đầy đủ</i></a>'
         '<style>.nd-h{display:block;text-decoration:none;color:var(--fg);background:var(--panel);border:1px solid var(--gold);border-radius:14px;padding:16px 18px;margin:0 0 16px;line-height:1.55;transition:transform .12s ease-out}.nd-h:active{transform:scale(.99)}.nd-h small{display:block;color:var(--gold);font-weight:700;font-size:13px}.nd-h b{display:block;font-size:20px;line-height:1.35;margin:4px 0}.nd-h span{display:block;color:var(--mute);font-size:15px}.nd-h i{display:inline-block;font-style:normal;font-weight:700;color:var(--gold);margin-top:8px;text-decoration:underline;text-underline-offset:3px}</style><!--/nd-->')
    if "<!--nd-->" in s: t = re.sub(r"<!--nd-->.*?<!--/nd-->", lambda _: k, s, flags=re.S)
    else: t = s.replace('<div class="vm-tone" id="vmt"></div>', k + '\n<div class="vm-tone" id="vmt"></div>', 1)
    assert "<!--nd-->" in t, "không thấy chỗ đặt ở mục Vĩ mô"
    if t != s: open(p, "w", encoding="utf-8").write(t)


# ---- Bảng ảnh khổ dọc A4 (1080×1527, vẽ gấp đôi), cùng dữ liệu với trang ----
BCSS = """*{margin:0;box-sizing:border-box}body{width:1080px;height:1527px;background:#fbf6ea;color:#241a2e;font:500 19px/1.4 'Be Vietnam Pro';position:relative;overflow:hidden;display:flex;flex-direction:column}
.hd{background:#2a1840;color:#fff;display:flex;justify-content:space-between;align-items:center;padding:20px 44px;border-bottom:7px solid #e0b45a}.hd .l{font-weight:800;font-size:33px;line-height:1.15;letter-spacing:.01em}.hd .l span{display:block;color:#f5d27a;font-size:22px;letter-spacing:.12em}.hd .r{text-align:right;font-size:19px;color:#e6dcf2}.hd .r b{display:block;color:#fff;font-size:21px}
.nd{flex:1;padding:22px 44px 0;position:relative;display:flex;flex-direction:column}.ft{background:#2a1840;color:#e6dcf2;display:flex;justify-content:space-between;align-items:center;padding:13px 44px;font-size:17px}.ft b{color:#f5d27a;font-size:23px;font-weight:800}
.wm{position:absolute;inset:0;pointer-events:none;z-index:3;overflow:hidden}.wm i{position:absolute;font:800 40px 'Be Vietnam Pro';font-style:normal;color:#6a2d86;opacity:.06;white-space:nowrap;transform:rotate(-24deg)}
h1,h2{font-variant-numeric:lining-nums!important}h1{font:900 47px/1.16 'Playfair Display';color:#2a1840}h1+p{font-size:21px;margin-top:8px}h2{font:800 25px/1.2 'Playfair Display';color:#2a1840;margin:18px 0 8px;display:flex;align-items:center;gap:12px}h2::after{content:"";flex:1;height:2px;background:#e0b45a}
.so{display:grid;grid-template-columns:repeat(3,1fr);margin-top:14px;border:2px solid #e0b45a;border-radius:12px;background:#fffdf7}.so div{padding:10px 16px;border-left:1px solid #ead9b0;font-size:17px;line-height:1.35}.so div:first-child{border:0}.so b{display:block;font-size:32px;font-weight:800;color:#6a2d86;line-height:1.2}.so small{color:#6d6277;font-size:15px}
table{width:100%;border-collapse:collapse}td,th{text-align:left;vertical-align:top;padding:8px 12px 8px 0;border-bottom:1px solid #e4d8bf;font-weight:500}th{font-weight:700;color:#6d6277;font-size:17px;padding-bottom:5px}td b{font-weight:800}tr:last-child td{border-bottom:0}
.t{display:inline-block;font-size:15px;font-weight:700;border-radius:6px;padding:1px 9px;white-space:nowrap}.len{background:#f6d9d2;color:#8f2415}.xuong{background:#cfe9da;color:#0b5a34}.hai{background:#f3e0b0;color:#6b4a08}
.ch{background:#2a1840;color:#fff;border-radius:12px;padding:14px 20px;font-size:21px;font-weight:600;line-height:1.4;margin:auto 0 18px}.ch b{color:#f5d27a}
.li{display:grid;grid-template-columns:repeat(7,1fr);border:1.5px solid #e0b45a;border-radius:12px;background:#fffdf7}.li div{padding:8px 9px;border-left:1px solid #ead9b0;font-size:15px;line-height:1.32}.li div:first-child{border:0}.li b{display:block;color:#6a2d86;font-size:18px;font-weight:800}
.kb{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:0 0 16px}.kb div{border:1.5px solid #e0b45a;border-radius:12px;background:#fffdf7;padding:11px 14px;font-size:16.5px;line-height:1.38}.kb small{font-size:15px;font-weight:700;color:#6d6277}.kb b{display:block;font-size:20px;font-weight:800;line-height:1.25;margin:1px 0 4px}.kb .k0{background:#2a1840;color:#fff;border-color:#2a1840}.kb .k0 small{color:#f5d27a}"""
_WM = '<div class="wm">' + "".join(f'<i style="left:{x}px;top:{y}px">CHỨNG KHOÁN HUY NGUYỄN</i>' for y in range(60, 1500, 230) for x in (-40 + (y // 230 % 2) * 260, 540 + (y // 230 % 2) * 260)) + "</div>"


def bang(i, phong=""):
    T = lambda c: f'<span class="t {c[0]}">{c[1]}</span>'
    if i == 1:
        def rows(h): return "".join(f'<tr><td style="width:23%"><b>{e(x["ten"])}</b></td>' + "".join(f'<td style="width:{w}%">{e(b)}</td>' for w, b in zip((29, 25, 23), x["b"])) + "</tr>" for x in D["y"] if x["huong"] == h)
        th = "<tr><th></th><th>Chuyện gì</th><th>Vì sao</th><th>Tới cổ phiếu</th></tr>"
        b = (f'<h1>{e(D["ket_luan"])}</h1><p>{e(D["ket_luan_phu"])}</p><div class="so">' + "".join(f"<div><b>{e(a)}</b>{e(x)}<br><small>{e(c)}</small></div>" for a, x, c in D["so"]) + "</div>"
             f'<h2 style="color:#8f2415">Đang đẩy lãi suất lên</h2><table>{th}{rows("len")}</table><h2 style="color:#0b5a34">Đang kéo lãi suất xuống</h2><table>{rows("xuong")}</table><p class="ch"><b>Cộng lại:</b> {e(D["chot"].split(": ", 1)[1][0].upper() + D["chot"].split(": ", 1)[1][1:])}</p>')
    else:
        b = ('<h1 style="font-size:40px">Nhóm nào nhẹ gánh, nhóm nào nặng gánh</h1><h2 style="margin-top:10px">Theo nhóm doanh nghiệp</h2><table class="ng">'
             + "".join(f'<tr><td style="width:29%"><b>{e(x["ten"])}</b><br>{T(CHIEU[x["chieu"]])}</td><td style="width:42%">{e(x["b"])}</td><td><span style="color:#6d6277">Đỡ hơn khi:</span> {e(x["do"][0].lower() + x["do"][1:])}</td></tr>' for x in D["nganh"])
             + '</table><h2>Bảy con số cần theo dõi</h2><table class="td"><tr><th style="width:27%">Theo dõi</th><th style="width:22%">Mới nhất</th><th style="width:27%">Lãi dễ giảm sớm nếu</th><th>Lãi còn cao lâu nếu</th></tr>'
             + "".join(f'<tr><td><b>{e(x["ten"])}</b></td><td><b style="color:#6a2d86">{e(x["moi"])}</b> <span style="color:#6d6277;font-size:15px;white-space:nowrap">{e(x["ngay"])}</span></td><td>{e(x["som"])}</td><td>{e(x["lau"])}</td></tr>' for x in D["theo_doi"])
             + '</table><h2>Lịch cần nhớ</h2><div class="li">' + "".join(f"<div><b>{e(a)}</b>{e(t)}</div>" for a, t, _, _ in D["lich"])
             + '</div><h2>Ba kịch bản</h2><div class="kb">' + "".join(f'<div class="k{j}"><small>{e(k["ten"])}</small><b>{e(k["tt"])}</b>{e(k["b"])}</div>' for j, k in enumerate(D["kich_ban"])) + "</div>"
             + "<style>.ng td{padding:6px 12px 6px 0;font-size:17.5px;line-height:1.36}.td td{padding:5px 12px 5px 0;font-size:16.5px;line-height:1.34}.td th{font-size:16px}h2{margin:12px 0 6px;font-size:23px}</style>")
    return (f"<!doctype html><html lang=vi><meta charset=utf-8>{phong}<style>{BCSS}</style><body><div class=hd><div class=l>HUY NGUYỄN<span>CHỨNG KHOÁN</span></div><div class=r><b>Lãi suất và chứng khoán 2027</b>Bản {NGAY} · Bảng {i}/2</div></div>"
            f"<div class=nd>{b}{_WM}</div><div class=ft><b>chungkhoanhuynguyen.com</b><span>Quan điểm riêng, không phải khuyến nghị · {NGAY}</span></div></body></html>")


if __name__ == "__main__": trang_chu(); print("nhan dinh", NGAY)
