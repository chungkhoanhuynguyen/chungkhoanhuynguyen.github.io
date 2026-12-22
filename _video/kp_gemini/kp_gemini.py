# -*- coding: utf-8 -*-
"""Video dài kênh YouTube phụ – TỰ ĐỘNG trên GitHub, 0 token Claude (anh Huy 13/12).
Lấy video dài kênh chính đã DAT (số liệu đã đối chiếu) → Gemini (miễn phí) viết LẠI lời đọc theo ngách từng kênh phụ,
GIỮ NGUYÊN hình/thẻ/biểu đồ và mọi con số → lô _video/queue/<ngày>_kpg → dispatch video.yml dựng.
Luật: không thêm số mới, không hô mua bán, không dự báo, không 'môi giới'/'MBS', không 'hư cấu'."""
import os, re, json, glob, datetime as dt, urllib.request, copy

KENH = [  # handle, tên, ngách, từ khoá ưu tiên chọn nguồn
    ("@chungkhoanhuynguyen2", "Cổ Phiếu Mỗi Ngày", "doanh nghiệp niêm yết, cổ phiếu, kết quả kinh doanh", "cổ phiếu|doanh nghiệp|lợi nhuận|nvidia|ngân hàng"),
    ("@chungkhoanhuynguyen3", "Huy Invest", "đầu tư cá nhân, quản lý tiền, so sánh kênh đầu tư", "đầu tư|tiết kiệm|lãi|vàng|đất"),
    ("@chungkhoanhuynguyen4", "Chứng Khoán Lướt Sóng Thần", "tâm lý thị trường, dòng tiền, khối ngoại", "VN-Index|khối ngoại|dòng tiền|chứng khoán"),
    ("@chungkhoanhuynguyen5", "Vĩ Mô Nóng", "tin vĩ mô nóng chạm túi tiền", "lãi suất|tỷ giá|xăng|giá|thuế|nhà"),
    ("@chungkhoanhuynguyen6", "Đầu Tư Tích Sản", "tích luỹ tài sản dài hạn, góp đều, giữ tiền", "vàng|tiết kiệm|tích|lương|nhà"),
    ("@chungkhoanhuynguyen7", "Vĩ Mô Chứng Khoán Dễ Hiểu", "giải thích vĩ mô thật dễ hiểu cho người mới", "GDP|lạm phát|xuất khẩu|Trung Quốc|Mỹ"),
    ("@chungkhoanhuynguyen8", "Soi Báo Cáo Tài Chính", "đọc số liệu doanh nghiệp, lợi nhuận, nợ", "lợi nhuận|doanh thu|nợ|ngân hàng|tỷ"),
    ("@chungkhoanhuynguyen9", "Đầu Tư Cổ Phiếu", "đầu tư cổ phiếu cho người đi làm", "cổ phiếu|chứng khoán|đầu tư|lương"),
]
CAM = re.compile(r"hư cấu|môi giới|\bMBS\b|mua ngay|nên mua|nên bán|chắc chắn tăng|giá mục tiêu", re.I)
Q = "_video/queue"; DD = "_video/kp_gemini/da_dung.json"
today = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None) + dt.timedelta(hours=7); ngay_dang = (today + dt.timedelta(days=1)).date()
# QL1 18/12 (anh Huy: "ytb phụ cứ làm trước hẹn lịch trước cả tháng"): mỗi lượt lấy NGÀY KẾ TIẾP sau ngày kênh phụ đã xếp xa nhất, tối đa 31 ngày tới
_xa = [str(v.get("ngay", ""))[:10] for f in glob.glob(f"{Q}/*_kpg/meta.json")+glob.glob(f"{Q}/*_tay/meta.json") for v in json.load(open(f)).values() if isinstance(v, dict)]
_xa = max([x for x in _xa if re.match(r"\d{4}-\d\d-\d\d", x)] or [str(ngay_dang - dt.timedelta(days=1))])
ngay_dang = max(ngay_dang, dt.date.fromisoformat(_xa) + dt.timedelta(days=1))
if not os.environ.get("BO_KIN") and ngay_dang > (today + dt.timedelta(days=31)).date(): print("lich kenh phu da kin 31 ngay"); raise SystemExit(0)
da = json.load(open(DD)) if os.path.exists(DD) else []

def load_S(p):
    g = {}; exec(open(p, encoding="utf-8").read(), g); return g.get("S", {}), g.get("META", {})

# QL1 22/12: lô 21/12 dựng gấp không có DAT.txt nên máy hết nguồn. Video ĐÃ CÔNG KHAI trên kênh chính thì coi là nguồn hợp lệ.
try: LEN = {x.get("t", "").strip().lower() for x in json.load(open("data/view/hist.json")).values() if x.get("k") == "chinh"}
except Exception: LEN = set()
# Anh Huy 22/12 18:18: "các kênh phụ không cần tin hoá hót" -> chỉ lấy đề BỀN, làm trước được cả tháng; bỏ tin theo ngày, mùa vụ, người nổi tiếng.
NONG = re.compile(r"hôm nay|sáng nay|tuần (này|qua|tới)|phiên|vừa|sắp|mới nhất|cuối năm|tết|noel|giáng sinh|\b\d+ tháng|tháng \d|quý|q[1-4]\b|shark|fed\b|vn-?index|black friday|apec|g20|world cup|11/11|12/12|năm 2027|đề xuất|dự thảo|luật mới|từ 1/|xăng|tỷ giá|đô lên|đồng/lít", re.I)
KHONG_BEN = set("CH0112ML CH0112A CH3011EN CH0212AI CH0312VB CH0512CK CH0612VE CH0612GN CH0712NS CH0912TD CH1012XD CH0812DI CH2112CF NONG0112A NONG3011A CH0112MM CH2511MY".split())  # đề gắn với một thời điểm, đọc tay 22/12
NONG_LOI = re.compile(r"hôm nay|sáng nay|chiều nay|tối qua|hôm qua|tuần này|tuần trước|vừa công bố|mới đây|phiên (hôm|sáng|chiều)", re.I)
nguon = []  # (key, scenes, meta, lô)
for d in sorted(glob.glob(f"{Q}/202[67]*")):
    if not os.path.exists(f"{d}/video_dai.py"): continue
    dat = open(f"{d}/DAT.txt", encoding="utf-8").read() if os.path.exists(f"{d}/DAT.txt") else ""
    try: S, M = load_S(f"{d}/video_dai.py")
    except Exception as e: print("bo", d, e); continue
    mj = json.load(open(f"{d}/meta.json")) if os.path.exists(f"{d}/meta.json") else M
    for k, sc in S.items():
        m = mj.get(k, {})
        if k in da or (k not in dat and str(m.get("title", "")).strip().lower() not in LEN) or m.get("kenh") != "@chungkhoanhuynguyen" or str(m.get("ngay", "9")) >= str(ngay_dang): continue  # kênh chính phải đăng trước
        sc = copy.deepcopy(sc)
        for x in sc: x["say"] = " ".join(c for c in re.split(r"(?<=[.!?])\s+", x.get("say", "")) if "hư cấu" not in c.lower())  # câu cũ, đã bỏ từ 10/12
        if any(not x["say"].strip() for x in sc) or "hư cấu" in json.dumps(sc, ensure_ascii=False).lower(): continue
        if k in KHONG_BEN or NONG.search(str(m.get("title", ""))) or len(NONG_LOI.findall(" ".join(x["say"] for x in sc))) > 3 or len(sc) < 14 or sum(len(x["say"].split()) for x in sc) < 750: continue   # từ cấm ở bản gốc: Gemini viết lại, lời cuối vẫn qua chốt CAM
        nguon.append((k, sc, m, d))
print("nguon", len(nguon))

_MD = None
def _models(key):
    global _MD
    if _MD is None:
        try:
            rq = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models?pageSize=200", headers={"x-goog-api-key": key})
            ms = [m["name"].split("/")[-1] for m in json.load(urllib.request.urlopen(rq, timeout=60)).get("models", [])
                  if "generateContent" in m.get("supportedGenerationMethods", []) and "flash" in m["name"] and not re.search(r"omni|image|tts|live|audio|preview|exp", m["name"])]
        except Exception as e: print("list loi", e); ms = []
        _MD = [os.environ.get("GEMINI_MODEL") or "gemini-flash-latest"] + sorted(ms, reverse=True)[:4]
        print("models", _MD)
    return _MD

def gemini(prompt):
    import time
    key = os.environ["GEMINI_API_KEY"]
    for lan in range(3):
        for model in _models(key):
            try:
                rq = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                    data=json.dumps({"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"responseMimeType": "application/json", "temperature": 0.8}}).encode(),
                    headers={"Content-Type": "application/json", "x-goog-api-key": key})
                r = json.load(urllib.request.urlopen(rq, timeout=240))
                return json.loads(r["candidates"][0]["content"]["parts"][0]["text"])
            except Exception as e: print("gemini loi", model, e)
        time.sleep(30 * (lan + 1))
    return None

# 3 video/ngày cho 3 kênh Short mạnh nhất (anh Huy 22/12 13:22: "ngày 3 bài", không cần kỹ như kênh chính).
# QL1 22/12 (anh Huy: "kênh phụ short có view rồi thì làm thêm video dài như kênh chính"):
# chỉ làm video dài cho kênh có Short THẮNG (≥300 view, đăng trong 21 ngày), kênh nhiều view làm trước, đề chọn theo chữ trong các Short thắng.
BO_CHU = set("shorts short của cho và là một không được những bạn mình người thì mà với các này khi đến năm ngày tháng triệu nghìn còn vẫn bao nhiêu từ ra vì sao có hơn".split())
def _chu(t): return {w for w in re.findall(r"[^\W\d_]{2,}", (t or "").lower()) if w not in BO_CHU}
def kenh_thang(hist="data/view/hist.json", nguong=300, ngay=21, toi_da=3):
    try: H = json.load(open(hist))
    except Exception as e: print("khong doc duoc hist", e); return None
    moc = str((today - dt.timedelta(days=ngay)).date()); kq = {}
    for x in H.values():
        m = re.match(r"@(\d)", x.get("k", ""))
        if not m or x.get("l") == "dai" or x.get("first", "") < moc: continue
        v = max(x.get("v", {}).values() or [0])
        if v >= nguong: kq.setdefault(m[1], []).append((v, x.get("t", "")))
    return dict(sorted(kq.items(), key=lambda a: -sum(v for v, _ in a[1]))[:toi_da])
THANG = kenh_thang()
if THANG is not None:
    print("kenh co Short thang", {k: [v for v, _ in sorted(x, reverse=True)[:3]] for k, x in THANG.items()})
    KENH = sorted(KENH, key=lambda k: list(THANG).index(k[0][-1]) if k[0][-1] in THANG else 9)   # anh Huy 23/12 02:19: TẤT CẢ kênh phụ đều có video dài; kênh có Short thắng được chọn nguồn trước

def diem(h, tieu_de):  # số chữ chung với Short thắng, nhân trọng số view
    c = _chu(tieu_de); return sum(v * len(c & _chu(t)) for v, t in (THANG or {}).get(h[-1], []))

# QL1 22/12: Gemini từng viết sai nghĩa số ("một điểm phần trăm = 200 nghìn trên 100 triệu", đúng là 0,2 điểm; "sau hai năm" trong khi là một năm).
# Chốt chặn: cảnh nào có cặp <số + đơn vị> không có trong bản gốc, hoặc Gemini soát thấy lệch nghĩa -> trả cảnh đó về LỜI GỐC đã đối chiếu.
_SO = "không|một|mốt|hai|ba|bốn|tư|năm|lăm|sáu|bảy|tám|chín|mười|mươi|trăm|nghìn|ngàn|triệu|tỷ|phẩy|linh|lẻ|rưỡi"
_DV = "điểm|phần trăm|năm|tháng|ngày|lần|đồng|đô|lượng|chỉ|phần|người|mã|phiên|tuần|giờ|phút|tuổi|ngân hàng"
_CS = re.compile(rf"\b((?:(?:{_SO}|\d+(?:[.,]\d+)*)\s+)+)({_DV})\b", re.I)
def cap_so(t): return {re.sub(r"\s+", " ", (a + b).lower()).replace("ngàn", "nghìn") for a, b in _CS.findall(t or "")}
def lech_so(goc, moi):  # cặp số phải có ngay trong cảnh gốc đó hoặc cảnh liền kề
    kq = {}
    for j, m in enumerate(moi):
        chu = " ".join(" ".join(goc[max(0, j - 1):j + 2]).lower().split()).replace("ngàn", "nghìn")
        la = sorted(x for x in cap_so(m) if x not in chu and x not in ("một lần", "một phần", "một người", "một ngày"))
        if la: kq[j] = la
    return kq

so = lambda t: set(re.findall(r"\d+(?:[.,]\d+)*", t or ""))
out, meta, px, dung = {}, {}, {}, []
for i, (h, ten, ngach, tk) in enumerate(KENH):
    ung = [n for n in nguon if n[0] not in dung and re.search(tk, n[2].get("title", ""), re.I)] or [n for n in nguon if n[0] not in dung]
    if not ung: break
    ung.sort(key=lambda n: -diem(h, n[2].get("title", "")))
    k0, sc, m0, d0 = ung[0]
    ds = [{"i": j, "chuong": s.get("ch", ""), "loi": s.get("say", "")} for j, s in enumerate(sc)]
    p = (f"Bạn viết lời đọc video YouTube tiếng Việt cho kênh \"{ten}\" (ngách: {ngach}). Dưới đây là kịch bản đã kiểm chứng của kênh chính "
         f"\"{m0.get('title','')}\". Viết LẠI lời đọc TỪNG CẢNH (cùng số cảnh, cùng thứ tự, độ dài mỗi cảnh tương đương) GIỮ NGUYÊN chủ đề, nhân vật, câu chuyện và góc nhìn của bản gốc. TUYỆT ĐỐI không ép chuyện sang ngách của kênh: chuyện mua nhà vẫn là chuyện mua nhà, chuyện đi làm vẫn là chuyện đi làm; không tự thêm các từ dòng tiền, lướt sóng, danh mục, nhà đầu tư, cổ đông, thanh khoản, đòn bẩy nếu cảnh gốc không có. Câu ngắn, từ đời thường, người mới nghe một lần là hiểu; nhắc tới ai thì phải rõ là ai; bản này sẽ đăng vào tháng một hoặc tháng hai năm 2027 nên KHÔNG viết năm nay, năm ngoái, năm sau mà ghi rõ năm (bản gốc viết cuối năm 2026: năm nay là hai nghìn không trăm hai mươi sáu, năm ngoái là hai nghìn không trăm hai mươi lăm, năm sau là hai nghìn không trăm hai mươi bảy); không văn hoa, không thêm từ đệm; viết một trăm năm mươi triệu chứ không viết một trăm rưỡi triệu, "
         "xưng 'em', gọi người xem là 'anh chị' (KHÔNG gọi nhân vật trong truyện là 'anh chị'), giọng kể tự nhiên, thong thả, xem tháng nào cũng hợp (KHÔNG giọng bản tin, không 'tin nóng', 'mới đây', 'hôm nay'; số gắn với thời điểm nào thì giữ rõ thời điểm đó), câu mới hoàn toàn (không chép nguyên câu). BẮT BUỘC: giữ đúng mọi con số, ngày, tên như bản gốc, "
         "số vẫn VIẾT BẰNG CHỮ như bản gốc; KHÔNG thêm số hay sự kiện mới; không hô mua bán, không dự báo giá, không khuyến nghị, không dùng các từ "
         "'môi giới', 'MBS', 'hư cấu'; CẢNH 1 PHẢI mở bằng một câu hỏi thẳng tới anh chị, đúng chuyện của kịch bản, có dấu hỏi chấm; cảnh cuối PHẢI kết thúc bằng một câu hỏi mở, ký tự cuối cùng là dấu ?, không mời xem kênh khác. "
         "Trả JSON: {\"title\": tiêu đề ≤58 ký tự, câu tiếng Việt tự nhiên, MỞ ĐẦU bằng cụm từ người ta hay tìm (vd 'Giá vàng', 'Lãi suất tiết kiệm', 'Giá đất'), số viết bằng CHỮ SỐ và chỉ dùng số có trong tiêu đề gốc, tiêu đề PHẢI nói đúng chuyện chính của kịch bản, "
         "\"chuong\": [tên chương mỗi cảnh], \"loi\": [lời đọc mỗi cảnh], \"tags\": [6 thẻ], \"mo_ta2\": 2 câu tóm tắt có từ khoá}.\n"
         + json.dumps(ds, ensure_ascii=False))
    import time
    for lan in range(3):  # QC đang chặn tiêu đề >60 và mở bài không có câu hỏi: viết lại ngay, không để dựng xong mới hỏng
        r = gemini(p); time.sleep(20)
        if not isinstance(r, dict): r = None; continue
        loi = [x for x, b in (("tiêu đề dài quá 60 ký tự", len(r.get("title", "")) > 60), ("2 cảnh đầu chưa có câu hỏi", "?" not in " ".join(map(str, r.get("loi", [])[:2])))) if b]
        if not loi: break
        print("viet lai", h, loi); p += "\nLần trước sai: " + "; ".join(loi) + ". Sửa đúng."
        r = None
    if not r or len(r.get("loi", [])) != len(sc): print("bo kenh", h, "gemini sai"); continue
    goc = [s.get("say", "") for s in sc]; r["loi"] = [str(x) for x in r["loi"]]
    LEN_NGACH = re.compile(r"dòng tiền|lướt sóng|danh mục|nhà đầu tư|cổ đông|thanh khoản|đòn bẩy|báo cáo tài chính|niêm yết|giải ngân|thoái vốn|FOMO|trăm rưỡi (?:triệu|nghìn)|bắn liền|nguây nguẩy|lật đật", re.I)   # QL1 22/12: 6 lô bị loại vì ép chuyện nhà cửa sang chứng khoán
    lac = {j for j, x in enumerate(r["loi"]) if {w.lower() for w in LEN_NGACH.findall(x)} - {w.lower() for w in LEN_NGACH.findall(goc[j])}}
    sai = lac | set(lech_so(goc, r["loi"])) | {j for j, x in enumerate(r["loi"]) if CAM.search(x)}
    ks = gemini("So từng cảnh bản VIẾT LẠI với bản GỐC tiếng Việt. Tìm cảnh mà bản viết lại SAI NGHĨA so với gốc: sai số, sai đơn vị, sai mốc thời gian, sai ai làm gì, sai quan hệ hơn/kém, thêm dữ kiện, "
                "hoặc câu tối nghĩa. Khác cách diễn đạt thì KHÔNG tính. Trả JSON {\"sai\": [số thứ tự cảnh]}.\n" + json.dumps([{"i": j, "goc": a, "viet_lai": b} for j, (a, b) in enumerate(zip(goc, r["loi"]))], ensure_ascii=False))
    if not isinstance(ks, dict) or not isinstance(ks.get("sai"), list): print("bo kenh", h, "khong soat duoc nghia"); continue
    sai |= {int(x) for x in ks["sai"] if str(x).isdigit() and int(x) < len(sc)}
    print("tra ve loi goc", h, sorted(sai), "/", len(sc))
    if len(sai) > len(sc) * 0.5: print("bo kenh", h, "sai qua nua so canh"); continue
    for j in sai: r["loi"][j] = goc[j]
    r["loi"] = [re.sub(r"\bnăm ngoái\b", "năm hai nghìn không trăm hai mươi lăm", re.sub(r"\bnăm nay\b", "năm hai nghìn không trăm hai mươi sáu", x)) for x in r["loi"]]
    txt = " ".join(r["loi"]) + r.get("title", "")
    la = so(r.get("title", "")) - so(m0.get("title", "") + " " + m0.get("mo_ta", "") + " " + json.dumps(sc, ensure_ascii=False))
    tt = r.get("title", "")
    if not re.search(r"\d", tt) and re.search(r"\b(phẩy|nghìn|mươi|trăm)\b", tt, re.I): la = la | {"tieu_de_so_bang_chu"}
    if tt.istitle() and len(tt.split()) > 6: r["title"] = tt[0] + tt[1:].lower()
    if CAM.search(txt) or la:
        print("bo kenh", h, "vi pham luat", CAM.findall(txt)[:3], la); continue
    ca = gemini("Đọc trọn lời một video tiếng Việt như người xem nghe lần đầu. Trả JSON {\"khop\": true/false (tiêu đề nói đúng chuyện chính), \"lien\": true/false (mở bài, nhân vật, mạch chuyện liền nhau, không có đoạn lạc sang chủ đề khác), \"ly_do\": \"ngắn\"}.\nTIÊU ĐỀ: " + r["title"] + "\n" + "\n".join(r["loi"]))
    if not isinstance(ca, dict) or ca.get("khop") is not True or ca.get("lien") is not True:
        print("bo kenh", h, "doc ca bai khong dat:", ca); continue
    sc2 = copy.deepcopy(sc)
    for j, s in enumerate(sc2):
        s["say"] = r["loi"][j]
        if s.get("ch") and j < len(r.get("chuong", [])): s["ch"] = r["chuong"][j]
    key = f"KP{h[-1]}{ngay_dang:%d%m}"
    out[key] = sc2; dung.append(k0)
    meta[key] = {"kenh": h, "seri": f"Kênh phụ tự động – {ten}", "ngay": str(ngay_dang), "gio": f"{19 + (i % 3)}:00", "gio_goi_y": f"{19 + (i % 3)}:00",
                 "tieu_de": r["title"][:100], "title": r["title"][:100], "nguon_kenh_chinh": k0,
                 "mo_ta": "👉 Xem video đầy đủ trên kênh chính Chứng Khoán Huy Nguyễn: https://www.youtube.com/@chungkhoanhuynguyen\n🌐 Số liệu chi tiết: " + (m0.get("link_web") or "https://chungkhoanhuynguyen.com") + "\n\n" + r.get("mo_ta2", "")
                          + "\n\n" + re.sub(r"(?m)^.*hư cấu.*$", "", m0.get("mo_ta", "").split("Nguồn", 1)[-1] and "Nguồn" + m0.get("mo_ta", "").split("Nguồn", 1)[-1] or ""),
                 "tags": r.get("tags", [])[:8], "bia_hook": m0.get("bia_hook"), "badge": m0.get("badge"), "bia_anh": m0.get("bia_anh"),
                 "nhac": m0.get("nhac", "lofi"), "can_duyet": "TỰ ĐỘNG – đăng nếu KEY_soat.txt không có LỖI"}
    pf = f"{d0}/px_tuan.json"
    if os.path.exists(pf):
        x = json.load(open(pf)); px.update(x) if isinstance(x, dict) else px.setdefault("_ds", x)

if not out: print("khong co video"); raise SystemExit(0)
lo = f"{ngay_dang:%Y%m%d}_kpg"; os.makedirs(f"{Q}/{lo}", exist_ok=True)
with open(f"{Q}/{lo}/video_dai.py", "w", encoding="utf-8") as f:
    f.write("# -*- coding: utf-8 -*-\n# Lô kênh phụ TỰ ĐỘNG (kp_gemini.py, Gemini viết lại lời từ video kênh chính đã DAT).\nS = {}\n")
    for k, v in out.items(): f.write(f"S[{k!r}] = {v!r}\n")
json.dump(meta, open(f"{Q}/{lo}/meta.json", "w"), ensure_ascii=False, indent=1)
if px: json.dump(px.get("_ds", px) if list(px) == ["_ds"] else px, open(f"{Q}/{lo}/px_tuan.json", "w"))
json.dump(da + dung, open(DD, "w"))
open(os.environ.get("GITHUB_OUTPUT", "/dev/null"), "a").write(f"lo={lo}\n")
print("xong", lo, list(out))
