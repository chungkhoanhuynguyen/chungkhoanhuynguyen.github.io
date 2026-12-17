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

def _t(x):
    h, m, r = x.split(":"); s_, ms = r.split(","); return int(h) * 3600 + int(m) * 60 + int(s_) + int(ms) / 1000

def _f(t):
    t = max(0.0, t); return "%02d:%02d:%02d,%03d" % (t // 3600, t % 3600 // 60, t % 60, round(t % 1 * 1000) % 1000)

def phu_de_to(mp4, srt, a, d):
    """QL1 18/12: TikTok nhiều người xem không bật tiếng – đốt phụ đề TO (ASS 1080x1920) vào dải giữa video và nút "Phần x/y"."""
    import subprocess
    cue = re.findall(r"(\d\d:\d\d:\d\d,\d+) --> (\d\d:\d\d:\d\d,\d+)\n(.+?)(?:\n\n|\Z)", open(srt, encoding="utf-8").read(), re.S)
    ev = []
    for b, e, t in cue:
        b, e = _t(b) - a, _t(e) - a
        if e <= 0 or b >= d: continue
        f = lambda x: "%d:%02d:%05.2f" % (x // 3600, x % 3600 // 60, x % 60)
        ev.append("Dialogue: 0,%s,%s,S,,0,0,0,,%s" % (f(max(0, b)), f(min(e, d)), t.strip().replace("\n", " ").replace("{", "(").replace("}", ")")))
    if not ev: return
    s2 = mp4 + ".ass"
    open(s2, "w", encoding="utf-8").write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n\n[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        "Style: S,DejaVu Sans,50,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,5,0,2,70,70,448,1\n\n[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" + "\n".join(ev) + "\n")
    tmp = mp4 + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp4, "-vf", "ass=" + s2, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "copy", tmp], check=True)
    os.replace(tmp, mp4); os.remove(s2)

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
        tt = [ten_ch(x) for x in s["ts"] if "huy nguyễn" not in x.lower() and "phép thử" not in x.lower()] or [ten_ch(s["ts"][0])]
        dau = tt[0]
        if i == 1: hook = meta.get("reel_hook") or "|".join(meta.get("bia_hook") or [chu_de.upper()])
        else:
            l1 = chu_de.upper(); l1 = l1 if len(l1) <= 30 else l1[:28].rsplit(" ", 1)[0] + "…"
            l2 = dau.upper().rstrip(".") + ("" if dau.endswith("?") else "?")
            hook = l1 + "|" + l2
        os.environ["DMIN"] = str(max(50.0, s["e"] - s["a"] - 30))
        o = os.path.join(od, "%s_T%d.mp4" % (key, i))
        try:
            a0 = cat_short.bat_dau_cau(src, float(s["a"]))
            d = cat_short.cat(src, o, float(s["a"]), float(s["e"] - s["a"] + 1.5), hook, "Phần %d/%d · Xem full trên YouTube" % (i, n))
            try: phu_de_to(o, os.environ["SRT"], max(0.0, a0), d)
            except Exception as e: print("phu de loi", e, flush=True)
        except Exception as e:
            print("loi", key, i, e, flush=True); continue
        cap = tieu if i == 1 else "%s – %s (phần %d/%d)" % (chu_de, dau, i, n)
        print("KHO " + json.dumps(dict(file=os.path.basename(o), key=key, phan=i, tong=n, dai=round(d, 1), caption=cap[:150]), ensure_ascii=False), flush=True)

if __name__ == "__main__":
    od, key = sys.argv[1:3]
    main(od, key, json.loads(sys.argv[3]) if len(sys.argv) > 3 else {})
