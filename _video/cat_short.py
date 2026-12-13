# -*- coding: utf-8 -*-
"""QL1 11/11 – Cắt Shorts/Reels dọc 1080x1920 từ video dài (anh Huy: 'video short cứ cắt từ video dài').
Cách dùng: python3 cat_short.py video.mp4 out.mp4 BAT_DAU DAI_TOI_DA "DÒNG 1|DÒNG 2" "Xem full: ..."
- Tự tìm chỗ ngắt lặng gần cuối (không cắt giữa câu), tối đa 58 giây.
- Nền là chính video phóng to làm mờ, video gốc nằm giữa, chữ hook to phía trên, lời mời xem full phía dưới.
"""
import os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "engine"))
os.environ.setdefault("HN_PX", os.path.join(HERE, "queue", "20261110_2300_vt", "px_tuan.json")); import dx2

def _lang(src, a, d):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-ss", str(a), "-t", str(d), "-i", src, "-af", "highpass=f=200,lowpass=f=3500,silencedetect=n=-28dB:d=0.4", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]

def ngat_cau(srt, a, dmax=58.0, dmin=30.0):
    """Cắt đúng cuối câu theo phụ đề .srt của video dài; ưu tiên câu hỏi ở 18 giây cuối để người xem tò mò bấm xem full."""
    tx = open(srt, encoding="utf-8").read()
    cue = re.findall(r"\d\d:\d\d:\d\d,\d+ --> (\d\d):(\d\d):(\d\d),(\d+)\n(.+?)(?:\n\n|\Z)", tx, re.S)
    seg = [(int(h) * 3600 + int(m) * 60 + int(x) + int(ms) / 1000 - a, t.strip().replace("\n", " ")) for h, m, x, ms, t in cue]
    ok = [(e, t) for e, t in seg if dmin <= e <= dmax - 0.3 and re.search(r"[.?!…]$", t)]
    if not ok: return None
    hoi = [(e, t) for e, t in ok if t.endswith("?") and e >= dmax - 18]
    e, t = (hoi or ok)[-1]; print("cat sau cau:", t, flush=True); return e + 0.35

def _khoang_lang(src, t0, dur):
    """NV1 19/11: tìm chỗ ngắt giọng theo năng lượng tương đối (giọng -11 LUFS + nhạc nền làm silencedetect tuyệt đối trượt).
    Trả danh sách mốc bắt đầu (giây, tính từ t0) của các đoạn ≥0,2s thấp hơn trung vị ≥7 dB."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(max(0, t0)), "-t", str(dur), "-i", src, "-ac", "1", "-ar", "16000",
                          "-af", "highpass=f=250,lowpass=f=3500", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    n = 400; k = len(x) // n
    if k < 10: return []
    db = 20 * np.log10(np.sqrt((x[:k * n].reshape(k, n) ** 2).mean(1)) + 1e-6)
    thr = np.median(db) - 7; low = db < thr; out = []; i = 0
    while i < k:
        if low[i]:
            j = i
            while j < k and low[j]: j += 1
            if (j - i) * 0.025 >= 0.2: out.append(i * 0.025)
            i = j
        else: i += 1
    return out

def ngat(src, a, dmax=58.0, dmin=30.0):
    try:
        srt = os.environ.get("SRT") or os.path.splitext(src)[0] + ".srt"
        e = ngat_cau(srt, a, dmax, dmin) if os.path.exists(srt) else None
        if e:
            # NV1 19/11: mốc .srt có thể lệch giọng thật ~1–1,5s (CH2511MY_S2 lọt "Và Việt Nam..." ở cuối) -> chốt vào khoảng lặng thật gần nhất trước mốc
            try:
                st = _khoang_lang(src, a + e - 3.2, 3.4)
                if st:
                    e2 = e - 3.2 + st[-1] + 0.12; print("chot khoang lang:", round(e, 2), "->", round(e2, 2), flush=True)
                    # NV1 20/11: lùi > 1,2s nghĩa là khoảng lặng nằm GIỮA câu (CH2911SR_S1 mất "ghi nơi đến là Hàn Quốc") -> lấy câu trước đó
                    if e - e2 > 1.2 and e - 1.0 > dmin + 2:
                        print("lui qua xa, lay cau truoc", flush=True); return ngat(src, a, e - 1.0, dmin)
                    return max(dmin, e2)
            except Exception as ex: print("lang bo qua:", ex, flush=True)
            return e
    except Exception as ex: print("srt bo qua:", ex, flush=True)
    st = [t for t in _lang(src, a, dmax) if dmin <= t <= dmax - 0.3]
    return (st[-1] + 0.25) if st else dmax

def lop(hook, cta, out):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    dong = [x.strip() for x in hook.split("|") if x.strip()]
    y = 250
    for i, s in enumerate(dong):
        f = dx2.fit(d, s, "Black", 980, 92)
        w = d.textlength(s, font=f); h = f.size + 26
        if i == 1:
            d.rounded_rectangle([540 - w / 2 - 24, y - 6, 540 + w / 2 + 24, y + h - 4], 14, fill=(255, 196, 0, 255))
            d.text((540, y + h / 2 - 4), s, font=f, fill=(18, 18, 24), anchor="mm")
        else:
            d.text((540, y + h / 2 - 4), s, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
        y += h + 18
    f2 = dx2.fit(d, cta, "Bold", 900, 44)
    w = d.textlength(cta, font=f2)
    d.rounded_rectangle([540 - w / 2 - 30, 1500, 540 + w / 2 + 30, 1590], 45, fill=(225, 38, 38, 255))
    d.text((540, 1545), cta, font=f2, fill=(255, 255, 255), anchor="mm")
    d.text((540, 1650), "Huy Nguyễn Chứng Khoán", font=dx2.F("Bold", 34), fill=(255, 255, 255, 220), anchor="mm")
    im.save(out)

def bat_dau_cau(src, a):
    """QL1 11/11: dời điểm bắt đầu về đầu câu gần nhất (trong ±3 giây) theo .srt, để Short không mở giữa câu."""
    srt = os.environ.get("SRT") or os.path.splitext(src)[0] + ".srt"
    if not os.path.exists(srt): return a
    tx = open(srt, encoding="utf-8").read()
    cue = re.findall(r"(\d\d):(\d\d):(\d\d),(\d+) --> .*?\n(.+?)(?:\n\n|\Z)", tx, re.S)
    st = [(int(h) * 3600 + int(m) * 60 + int(x) + int(ms) / 1000, t) for h, m, x, ms, t in cue]
    prev = ""; tot = []
    for s, t in st:
        if not prev or re.search(r"[.?!…]$", prev.strip()): tot.append(s)
        prev = t
    gan = [s for s in tot if abs(s - a) <= 3]
    return (min(gan, key=lambda s: abs(s - a)) - 0.05) if gan else a

def cat(src, out, a, dmax, hook, cta):
    a = max(0.0, bat_dau_cau(src, a))
    d = ngat(src, a, dmax, float(os.environ.get("DMIN", 30))); png = out + ".png"; lop(hook, cta, png)
    # 14/12 NV1: khung 0 hay rơi vào lúc 2 cảnh hoà nhau (CH1712DU_S1 chữ đè) – giữ khung sạch ở giây K0 cho K0 giây đầu, sau đó khớp tiếng như cũ
    k0 = float(os.environ.get("KHUNG0", 0.6))
    fc = ("[0:v]trim=start=%.2f,setpts=PTS-STARTPTS,tpad=start_duration=%.2f:start_mode=clone[v0];[v0]split=2[b][f];" % (k0, k0) +
          "[b]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.18[bg];"
          "[f]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2+40[v1];[v1][1:v]overlay=0:0,format=yuv420p[v]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), "-t", "%.2f" % d, "-i", src, "-i", png,
                    "-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-af", "afade=t=out:st=%.2f:d=0.4,loudnorm=I=-13:TP=-1.0:LRA=9" % (d - 0.4),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-r", "30", out], check=True)
    os.remove(png); return d

if __name__ == "__main__":
    src, out, a, dm, hook, cta = sys.argv[1:7]
    print(out, "%.1fs" % cat(src, out, float(a), float(dm), hook, cta))
