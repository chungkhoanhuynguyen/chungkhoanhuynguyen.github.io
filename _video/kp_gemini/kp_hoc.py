# -*- coding: utf-8 -*-
"""QL1 23/12/2026: viết video dài kênh phụ từ BÀI HỌC trên web (chưa có video), thay cho việc chép lại chuyện kênh chính.
Chạy: SO=4 python _video/kp_gemini/kp_hoc.py → tạo lô _video/queue/<ngày>_kpg, chỉ viết lời; QL1 đọc trọn rồi mới dựng."""
import json, os, re, glob, html, time, datetime as dt, sys
sys.path[:0] = ["_video", "_video/kp_gemini"]
src = open("_video/kp_gemini/kp_gemini.py", encoding="utf-8").read()
G = {}; exec(src[:src.index("nguon = []  # (key")], G)            # KENH, CAM, NONG, ngay_dang, Q
exec(src[src.index("_MD = None"):src.index("BO_CHU = set(")], G)   # gemini()
gemini, CAM, NONG, Q, ngay = G["gemini"], G["CAM"], G["NONG"], G["Q"], G["ngay_dang"]
import so_chu, xung_ho, kiem_loi
DH = "_video/kp_gemini/da_dung_hoc.json"; da = json.load(open(DH)) if os.path.exists(DH) else []
BO = re.compile(r"livestream|SJC|182 ngày|72\.000 Tỷ|vượt 110|Đọc BCTC 5 phút|Nâng hạng", re.I)
chu = lambda t: {w for w in re.findall(r"[^\W_]{2,}", t.lower())}
used = []
for f in glob.glob(f"{Q}/*/meta.json"):
    try: used += [chu(m.get("title", "")) for m in json.load(open(f)).values() if isinstance(m, dict) and m.get("title")]
    except Exception: pass
bai = []
for f in sorted(glob.glob("hoc/*.html")):
    s = f[4:-5]; h = open(f, encoding="utf-8").read(); m = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S) or re.search(r"<title>(.*?)</title>", h, re.S)
    t = html.unescape(re.sub("<[^>]+>", "", m.group(1))).strip(); c = chu(t)
    if s in da or NONG.search(t) or BO.search(t) or max((len(c & u) / max(1, min(len(c), len(u))) for u in used), default=0) > .6: continue
    b = re.sub(r"<(script|style|nav|footer|header|svg|form)[\s\S]*?</\1>", " ", h); b = html.unescape(re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", b)))
    if len(b.split()) > 500 and not any(len(c & chu(x[1])) / max(1, min(len(c), len(chu(x[1])))) > .6 for x in bai): bai.append((s, t, b[:14000]))
print("bai hoc con dung duoc", len(bai))
T, V, D, X = (255, 255, 255), (255, 196, 0), (239, 68, 68), (34, 197, 94); MAU = {"vang": V, "do": D, "xanh": X}
soc = lambda t: {re.sub(r"[.,]", "", x) for x in re.findall(r"\d+(?:[.,]\d+)*", t or "")}
MAU_JSON = '''{"title":"tiêu đề ≤58 ký tự, có con số bằng chữ số trong 40 ký tự đầu, đúng chuyện chính","bia":["dòng 1 ≤14 ký tự","dòng 2 ≤14 ký tự"],"badge":"≤20 ký tự","anh_bia":"từ khoá tiếng Anh","mo_ta":"2 câu","tags":["6 thẻ"],"canh":[
{"k":"text","anh":"từ khoá tiếng Anh tìm ảnh thật, 2-4 từ, nơi chốn hoặc đồ vật, KHÔNG chân dung","cap":["≤22 ký tự IN HOA","≤24 ký tự IN HOA"],"ch":"tên chương (chỉ ở cảnh mở chương)","loi":"..."},
{"k":"giay","tieu_de":"≤30 ký tự","so":"nguồn, ngày","dau":"≤12 ký tự","dieu":[["dòng ≤32 ký tự","SỐ ≤20 ký tự"]],"cap":["",""],"loi":"..."},
{"k":"bars","top":"đơn vị và nguồn","bars":[["nhãn ≤16 ký tự",12.5,"xanh","12,5%"]],"cap":["",""],"loi":"..."},
{"k":"cards","cards":[["NHÃN ≤18","dòng lớn ≤22","dòng nhỏ ≤30"]],"cap":["",""],"loi":"..."},
{"k":"checklist","items":["≤32 ký tự"],"cap":["",""],"loi":"..."},
{"k":"end","cap":["câu hỏi dòng 1","dòng 2?"],"loi":"câu hỏi mở, ký tự cuối là dấu ?"}]}'''
def viet(ten, ngach, t, b):
    p = (f'Viết kịch bản video YouTube dài khoảng sáu phút cho kênh "{ten}" (ngách: {ngach}) từ BÀI HỌC đã kiểm chứng bên dưới. Kể thành một câu chuyện liền mạch cho người mới: mở bằng câu hỏi có "anh chị" chạm đời sống, '
         "kể chuyện, cú lật, phép tính dễ hiểu, bài học, nói cho công bằng cả hai mặt, rồi câu hỏi kết. Xưng 'em', gọi người xem 'anh chị', KHÔNG dùng 'mình', 'bạn', 'tôi' để xưng hô. Câu ngắn, giọng nói chuyện, không văn hoa, không sáo. "
         "BẮT BUỘC: 26 đến 32 cảnh, tổng 1150 đến 1450 từ, mỗi cảnh 30 đến 65 từ; ít nhất 11 cảnh 'text' có ảnh; không quá 2 cảnh liền nhau cùng loại (trừ text); mỗi kiểu bảng tối đa 4 dòng. "
         "Mọi con số, ngày, tên CHỈ lấy từ bài học, không thêm số hay sự kiện nào khác; phép tính tự làm thì nói 'em tính'. Trong 'loi' số VIẾT BẰNG CHỮ ('hai mươi phẩy năm phần trăm', 'năm hai nghìn không trăm mười hai', 'một trăm năm mươi triệu'); số lẻ làm tròn một chữ số sau dấu phẩy; "
         "không viết 'phần trăm một năm' (viết 'phần trăm mỗi năm'), không viết 'một phần ba', 'hai phần ba'. Trong bảng và cap thì dùng CHỮ SỐ. Không 'năm nay', 'năm ngoái', 'mới đây', 'hôm nay': ghi rõ năm. "
         "Không khuyến nghị mua bán, không dự báo giá, không hứa lãi; không dùng 'môi giới', 'MBS', 'hư cấu'; không nhắc bài học, bài viết hay trang web này. Trả đúng JSON theo mẫu:\n" + MAU_JSON + f"\n\nBÀI HỌC: {t}\n{b}")
    for lan in range(3):
        r = gemini(p); time.sleep(15)
        if not isinstance(r, dict) or not isinstance(r.get("canh"), list): continue
        loi = soat(r, b)
        if not loi: return r
        print("  viet lai", lan, loi[:6]); p += "\nBản trước sai: " + "; ".join(loi[:10]) + ". Viết lại TOÀN BỘ JSON, sửa đúng các lỗi này."
    return None
def dung(r):
    S = []
    for c in r["canh"]:
        k = c.get("k"); cap = tuple(str(x).upper() for x in (c.get("cap") or ["", ""])[:2]); o = dict(k=k, cap=cap, cols=(T, V), say=xung_ho.le_phep(str(c.get("loi", "")).strip()))
        if c.get("ch"): o["ch"] = str(c["ch"])
        q = str(c.get("anh") or "").strip()
        if k == "text": o.update(giu_chu=1, anh=f"ov:{q}||{q}", anh_them=[])
        elif k == "giay": o["giay"] = dict(tieu_de=c.get("tieu_de", ""), so=c.get("so", ""), dau=c.get("dau", ""), dieu=[(str(a), str(n)) for a, n in c.get("dieu", [])][:4])
        elif k == "bars": o.update(top=c.get("top", ""), bars=[(str(a), float(v), MAU.get(m, V), str(n)) for a, v, m, n in c.get("bars", [])][:4], anh="ov:stock exchange building||stock exchange building")
        elif k == "cards": o.update(cards=[(str(a), str(x), str(y)) for a, x, y in c.get("cards", [])][:3], anh="ov:city financial district||financial district")
        elif k == "checklist": o.update(items=[(str(x), V) for x in c.get("items", [])][:4], anh="ov:notebook desk||notebook desk")
        elif k != "end": raise ValueError("loai canh la " + str(k))
        S.append(o)
    return S
def soat(r, b):
    loi = []
    try: S = dung(r)
    except Exception as e: return [f"sai mẫu JSON: {e}"]
    w = sum(len(c["say"].split()) for c in S)
    if not 24 <= len(S) <= 36: loi.append(f"có {len(S)} cảnh, cần 26–32")
    if w < 1000: loi.append(f"mới {w} từ, cần ít nhất 1150")
    if sum(c["k"] == "text" for c in S) < 9: loi.append("ít hơn 11 cảnh text có ảnh")
    if S[-1]["k"] != "end": loi.append("cảnh cuối phải là end")
    t = str(r.get("title", ""))
    if len(t) > 60 or not re.search(r"\d", t[:40]): loi.append("tiêu đề quá 58 ký tự hoặc chưa có số trong 40 ký tự đầu")
    goc = soc(b)
    for i, c in enumerate(S):
        hinh = json.dumps({x: v for x, v in c.items() if x in ("cap", "giay", "bars", "cards", "items", "top")}, ensure_ascii=False)
        if c["k"] == "bars": hinh = " ".join([c["top"]] + [x[0] + " " + x[3] for x in c["bars"]] + list(c["cap"]))
        noi = so_chu.doi(c["say"]); la = {x for x in (soc(hinh) | soc(noi)) - goc if len(x) > 1}
        if la and "em tính" not in c["say"].lower() and not re.search(r"giả sử|ví dụ|giả định|em tính", hinh + c["say"], re.I): loi.append(f"cảnh {i + 1} có số không nằm trong bài học: {sorted(la)[:4]}")
        for x in c["cap"]:
            if len(x) > 30: loi.append(f"cảnh {i + 1} cap dài {len(x)} ký tự")
        if re.search(r"\d", c["say"]): loi.append(f"cảnh {i + 1} lời đọc còn chữ số")
    tx = " ".join(c["say"] for c in S) + t
    if CAM.search(tx): loi.append("có từ cấm: " + str(CAM.findall(tx)[:3]))
    if re.search(r"năm nay|năm ngoái|hôm nay|mới đây", tx, re.I): loi.append("còn 'năm nay/năm ngoái/hôm nay'")
    L = [dict(c, loi=c["say"]) for c in S]; loi += [x[:170] for x in kiem_loi.kiem(L[:-1], L[-1], False, True) if x.startswith("LỖI")]
    return loi
out, meta = {}, {}
for i, (h, ten, ngach, tk) in enumerate(G["KENH"]):
    if len(out) >= int(os.environ.get("SO", "8")) or not bai: break
    bai.sort(key=lambda x: -len(re.findall(tk, x[1], re.I))); s, t, b = bai.pop(0); print(h, s)
    r = viet(ten, ngach, t, b); da.append(s)
    if not r: print("  bo", s); continue
    S = dung(r); loi_doc = "\n".join(c["say"] for c in S)
    ca = gemini('So kịch bản với BÀI HỌC. Trả JSON {"sai":[{"i":số cảnh,"vi_sao":"ngắn"}],"lien":true/false}. Chỉ ghi cảnh SAI SỰ THẬT so với bài học (sai số, sai năm, sai ai làm gì, bịa thêm sự kiện) hoặc tối nghĩa; lien=false nếu mạch chuyện rời rạc hoặc tiêu đề không đúng chuyện.\nTIÊU ĐỀ: '
                + r["title"] + "\nKỊCH BẢN:\n" + "\n".join(f"{j}. {c['say']}" for j, c in enumerate(S)) + "\n\nBÀI HỌC:\n" + b)
    if not isinstance(ca, dict) or ca.get("lien") is not True or len(ca.get("sai") or []) > 0: print("  bo", s, "soat nghia:", str(ca)[:400]); da.remove(s) if not isinstance(ca, dict) else None; continue
    key = f"KP{h[-1]}{ngay:%d%m}"; url = f"https://chungkhoanhuynguyen.com/hoc/{s}.html"; bia = [str(x).upper() for x in (r.get("bia") or [])[:2]]; q = str(r.get("anh_bia") or "stock exchange")
    out[key] = S; meta[key] = {"kenh": h, "seri": f"Kênh phụ tự động – {ten}", "ngay": str(ngay), "gio": f"{19 + i % 3}:00", "gio_goi_y": f"{19 + i % 3}:00", "tieu_de": r["title"], "title": r["title"], "nguon_kenh_chinh": "HOC:" + s,
        "mo_ta": str(r.get("mo_ta", "")) + f"\n\n📖 Bài đọc đầy đủ, có nguồn: {url}\n🌐 Bảng giá, báo cáo tài chính miễn phí: https://chungkhoanhuynguyen.com\n💬 Zalo: 0365.188.286",
        "tags": [str(x) for x in (r.get("tags") or [])][:8], "bia_hook": bia, "badge": str(r.get("badge", ""))[:24].upper(), "bia_anh": f"ov:{q}||{q}", "nhac": "lofi", "can_duyet": "CHỜ QL1 ĐỌC LỜI", "link_web": url}
    print("  XONG", key, r["title"])
json.dump(da, open(DH, "w"), ensure_ascii=False)
if not out: print("khong co video"); raise SystemExit(0)
lo = f"{ngay:%Y%m%d}_kpg"; os.makedirs(f"{Q}/{lo}", exist_ok=True)
with open(f"{Q}/{lo}/video_dai.py", "w", encoding="utf-8") as f:
    f.write("# -*- coding: utf-8 -*-\n# Lô kênh phụ viết từ bài học web (kp_hoc.py)\nCHI_CTA_CUOI = True\nS = {}\n")
    for k, v in out.items(): f.write(f"S[{k!r}] = {v!r}\n")
json.dump(meta, open(f"{Q}/{lo}/meta.json", "w"), ensure_ascii=False, indent=1)
open(os.environ.get("GITHUB_OUTPUT", "/dev/null"), "a").write(f"lo={lo}\n"); print("xong", lo, list(out))
