# -*- coding: utf-8 -*-
"""QL1 18/12 – Kho TikTok: cắt video dài kênh chính thành các đoạn dọc 1:30–3:00, MỖI ĐOẠN TRỌN 1 Ý (gộp chương liền nhau).
Anh Huy 18/12: TikTok đăng 1 lần 10 ngày, mỗi ngày 5 video; bỏ Short cũ ngắn vô giá trị.
Dùng: python3 tiktok_cat.py <thư mục tải> KEY  -> <dir>/<KEY>_T<n>.mp4 + in JSON từng đoạn ra stdout (dòng bắt đầu 'KHO ')."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)


MIN_D, MAX_D = 85.0, 180.0
BO = re.compile(r"^(kết|ket|lời kết|cảm ơn)", re.I)

def chuong(path, tong):
    ds = []
    for ln in open(path, encoding="utf-8"):
        m = re.match(r"\s*(\d+):(\d\d)\s+(.+)", ln)
        if m: ds.append([int(m[1]) * 60 + int(m[2]), m[3].strip()])
    out = []
    for i, (a, t) in enumerate(ds):
        e = ds[i + 1][0] if i + 1 < len(ds) else tong
        if BO.match(t): continue
        out.append(dict(a=a, e=e, t=t))
    return out

def gop(ch):
    """Gộp chương liền nhau thành đoạn MIN_D–MAX_D giây; đoạn cuối quá ngắn thì nhập vào đoạn trước nếu không vượt MAX_D+20."""
    seg, cur = [], None
    for c in ch:
        if cur and c["a"] != cur["e"]: seg.append(cur); cur = None
        if cur is None: cur = dict(a=c["a"], e=c["e"], ts=[c["t"]]); continue
        if c["e"] - cur["a"] <= MAX_D: cur["e"] = c["e"]; cur["ts"].append(c["t"])
        else: seg.append(cur); cur = dict(a=c["a"], e=c["e"], ts=[c["t"]])
    if cur: seg.append(cur)
    kq = []
    for s in seg:
        if s["e"] - s["a"] < MIN_D and kq and s["e"] - kq[-1]["a"] <= MAX_D + 20: kq[-1]["e"] = s["e"]; kq[-1]["ts"] += s["ts"]
        elif s["e"] - s["a"] >= 55: kq.append(s)
    return kq

def ten_ch(t):
    t = re.sub(r"^(chương|chuong)\s*\d+\s*[–-]\s*", "", t, flags=re.I).strip()
    return "Mở đầu" if t.lower() == "mở đầu" else t

def main(od, key, meta):
    import cat_short
    src = os.path.join(od, key + ".mp4"); os.environ["SRT"] = os.path.join(od, key + ".srt")
    tong = json.load(open(os.path.join(od, key + "_canh.json"), encoding="utf-8"))[-1]["e"]
    tieu = meta.get("tieu_de") or meta.get("title") or key
    chu_de = tieu.split(":")[0].strip()
    segs = gop(chuong(os.path.join(od, key + "_chuong.txt"), tong))
    n = len(segs)
    for i, s in enumerate(segs, 1):
        dau = ten_ch(s["ts"][0])
        if i == 1: hook = meta.get("reel_hook") or "|".join(meta.get("bia_hook") or [chu_de.upper()])
        else:
            l1 = chu_de.upper(); l1 = l1 if len(l1) <= 30 else l1[:28].rsplit(" ", 1)[0] + "…"
            l2 = dau.upper().rstrip(".") + ("" if dau.endswith("?") else "?")
            hook = l1 + "|" + l2
        os.environ["DMIN"] = str(max(50.0, s["e"] - s["a"] - 30))
        o = os.path.join(od, "%s_T%d.mp4" % (key, i))
        try:
            d = cat_short.cat(src, o, float(s["a"]), float(s["e"] - s["a"] + 1.5), hook, "Phần %d/%d · Xem full trên YouTube" % (i, n))
        except Exception as e:
            print("loi", key, i, e, flush=True); continue
        cap = tieu if i == 1 else "%s – %s (phần %d/%d)" % (chu_de, dau, i, n)
        print("KHO " + json.dumps(dict(file=os.path.basename(o), key=key, phan=i, tong=n, dai=round(d, 1), caption=cap[:150]), ensure_ascii=False), flush=True)

if __name__ == "__main__":
    od, key = sys.argv[1:3]
    main(od, key, json.loads(sys.argv[3]) if len(sys.argv) > 3 else {})
