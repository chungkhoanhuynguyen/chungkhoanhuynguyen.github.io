# KIỂU REEL "NGƯỜI NÓI" (R&D 13/12/2026, theo chỉ đạo kieu_nguoi_noi_1312 + shorts_nguoi_noi_tieng_1312 của anh Huy).
# Học BỐ CỤC từ 2 Short mẫu anh Huy gửi (_video/tham_khao/nguoi_noi/) – chỉ học layout, không dùng lại hình/chữ của bản đó.
# Bật bằng "kieu": "nguoi_noi" trong reel.json. reel.py dùng chung giọng/nhạc/LUFS; cảnh giải thích dùng khung dieu_tra (nền = chính clip gốc phủ tím tối).
# Cảnh CLIP GỐC (giữ ÂM THANH GỐC của người nói, không đọc TTS):
#   canh[i]["clip"] = {"file": "nguon/sharkphu_1112/c5_thuanloi.mp4", "tu": 0, "den": 13,
#                      "pd": [[0.0, 4.0, "câu phụ đề đã nghe lại"], ...]}      (mốc tính từ đầu đoạn cắt; thiếu pd thì chia theo số chữ của "loi")
# Cấp reel:  "nn_tieu": ["SHARK PHÚ:", "TÔI RẤT SỢ", "GIAI ĐOẠN THUẬN LỢI"]  – dòng 1 ô vàng chữ tối, dòng 2 trắng, dòng 3+ vàng to
#            "nn_ten": ["ÔNG NGUYỄN XUÂN PHÚ", "Chủ tịch HĐQT Tập đoàn Sunhouse"], "nn_nguon": "Diễn đàn KTTN Việt Nam 2026 – Hà Nội, 2/10/2026"
# LUẬT tự kiểm (ghi LỖI vào KEY_qc.txt): mỗi clip ≤15 giây; tổng clip ≤50% thời lượng; bắt buộc có nn_nguon; lời người nói KHÔNG qua xung_ho/kiem_loi.
import os, re, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import dx2
from reel import W, H, FPS, F, fit, TRANG, VANG, TIM_S, TIM0, TIM1
HERE = os.path.dirname(os.path.abspath(__file__))
TOI = (16, 6, 32); MO = (200, 190, 226)
CW, CH = W, 608                 # clip 16:9 full ngang
CY = 600                        # mép trên clip

def _dai(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e)
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)) if m else 0.0

def _path(c): return os.path.join(HERE, c["clip"]["file"])

def am_clip(c, dst, pad=0.15):
    """Âm thanh gốc của đoạn clip → wav mono 44,1k (cùng chuẩn với giọng đọc để ghép concat)."""
    k = c["clip"]; tu, den = float(k.get("tu", 0)), float(k.get("den", 15))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "%.3f" % tu, "-i", _path(c), "-t", "%.3f" % (den - tu), "-vn",
                    "-af", "afade=t=in:d=0.04,apad=pad_dur=%.2f" % pad, "-ar", "44100", "-ac", "1", dst], check=True)

class Doc:
    """Đọc tuần tự khung hình clip (1080x608) đúng nhịp 30 fps."""
    def __init__(self): self.k = None; self.n = -9; self.pr = None; self.last = None
    def lay(self, c, i, t):
        k = c["clip"]; fi = int(round(t * FPS))
        if not (self.k == i and fi == self.n + 1 and self.pr):
            if self.pr:
                try: self.pr.kill()
                except Exception: pass
            self.pr = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", "%.3f" % (float(k.get("tu", 0)) + t), "-i", _path(c),
                "-vf", "scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,fps=%d" % (CW, CH, CW, CH, FPS),
                "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
            self.k = i
        self.n = fi
        b = self.pr.stdout.read(CW * CH * 3)
        if len(b) == CW * CH * 3: self.last = Image.frombuffer("RGB", (CW, CH), b, "raw", "RGB", 0, 1)
        return self.last if self.last is not None else Image.new("RGB", (CW, CH), TOI)
DOC = Doc()

def chuan_bi(R, WORK):
    """Nền cảnh giải thích = chính clip gốc đầu tiên (phủ tím tối qua dieu_tra), không tải b-roll ngoài."""
    import dieu_tra
    cl = [c["clip"] for c in R["canh"] if c.get("clip")]
    if cl and not R.get("broll"): R["broll"] = [{"url": cl[0]["file"], "tu": cl[0].get("tu", 0), "den": cl[0].get("den", 13), "nguon": R.get("nn_nguon", "")}]
    R.setdefault("nguon_nen_ngan", "clip gốc – " + R.get("nn_nguon", "")[:40])
    out = dieu_tra.chuan_bi(R, WORK)
    if cl and R.get("_clips"):   # chỉ giữ nền = clip người nói (bỏ b-roll cảng dự phòng của dieu_tra – lạc đề, soát 13/12)
        R["_clips"] = R["_clips"][:1]; R["_nguon_nen"] = (R.get("_nguon_nen") or [])[:1]
    return out

def kiem(R, b):
    """Luật clip gốc: ≤15s/clip, tổng ≤50%, có nguồn. Trả danh sách LỖI."""
    loi = []; tong = 0.0
    for i, c in enumerate(R["canh"]):
        if not c.get("clip"): continue
        d = b[i + 1] - b[i]; tong += d
        if d > 15.3: loi.append("LỖI clip gốc cảnh %d dài %.1fs (>15s)" % (i, d))
    if b[-1] > 0 and tong / b[-1] > 0.5: loi.append("LỖI clip gốc chiếm %.0f%% thời lượng (>50%%)" % (100 * tong / b[-1]))
    if not R.get("nn_nguon"): loi.append("LỖI thiếu nn_nguon (sự kiện, ngày, kênh gốc)")
    return loi

# ---------------------------------------------------------------- vẽ
_NEN = {}
def _nen_mo(fr):
    q = fr.resize((96, 54)).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
    a = np.asarray(q, np.float32) * 0.28 + np.array(TIM0, np.float32) * 0.72
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def ve_tieu(im, R, t):
    """Thương hiệu nhỏ + tiêu đề 3 tầng (tên trên nền vàng / câu dẫn trắng / câu đắt vàng to). Hiện đủ từ khung 0 (hook 1 giây, đọc được khi tắt tiếng)."""
    d = ImageDraw.Draw(im, "RGBA")
    fb = F("Bold", 28); s = "CHỨNG KHOÁN HUY NGUYỄN"; tw = d.textlength(s, font=fb)
    d.polygon([(W / 2 - tw / 2 - 40, 118), (W / 2 - tw / 2 - 26, 104), (W / 2 - tw / 2 - 12, 118), (W / 2 - tw / 2 - 26, 132)], fill=VANG)
    d.text((W / 2 - tw / 2, 103), s, font=fb, fill=VANG)
    tt = R.get("nn_tieu") or ["", "", ""]; y = 168
    if tt[0]:
        f = F("Black", 50); tw = d.textlength(tt[0], font=f)
        d.rounded_rectangle([W / 2 - tw / 2 - 22, y - 6, W / 2 + tw / 2 + 22, y + 64], 12, fill=VANG)
        d.text((W / 2 - tw / 2, y + 2), tt[0], font=f, fill=TOI); y += 86
    if len(tt) > 1 and tt[1]:
        f = fit(d, tt[1], "Black", W - 110, 62); tw = d.textlength(tt[1], font=f)
        d.text((W / 2 - tw / 2, y), tt[1], font=f, fill=TRANG, stroke_width=6, stroke_fill=(8, 2, 18)); y += int(f.size * 1.18)
    for s_ in tt[2:]:
        f = fit(d, s_, "Black", W - 90, 88); tw = d.textlength(s_, font=f)
        d.text((W / 2 - tw / 2, y), s_, font=f, fill=VANG, stroke_width=7, stroke_fill=(8, 2, 18)); y += int(f.size * 1.14)
    return y

def ve_ten(im, R, t):
    ten = R.get("nn_ten") or []
    if not ten: return
    d = ImageDraw.Draw(im, "RGBA"); a = dx2.ease((t - 0.2) / 0.4)
    if a <= 0: return
    f1 = F("Black", 40); f2 = F("Medium", 28)
    w_ = max(d.textlength(ten[0], font=f1), d.textlength(ten[1] if len(ten) > 1 else "", font=f2)) + 70
    x0 = W / 2 - w_ / 2 + (1 - a) * -60; y0 = CY + CH + 26
    d.rounded_rectangle([x0, y0, x0 + w_, y0 + 112], 18, fill=(14, 6, 30, int(235 * a)), outline=VANG + (int(255 * a),), width=3)
    d.text((x0 + w_ / 2, y0 + 14), ten[0], font=f1, fill=VANG + (int(255 * a),), anchor="ma")
    if len(ten) > 1: d.text((x0 + w_ / 2, y0 + 66), ten[1], font=f2, fill=TRANG + (int(255 * a),), anchor="ma")

def _pd_doan(c, t, T):
    pd = (c.get("clip") or {}).get("pd")
    if pd:
        cur = None
        for t0, t1, s in pd:
            if t0 <= t < t1: cur = (t0, t1, s)
        return cur
    s = c.get("loi", ""); return (0, T, s) if s else None

def ve_pd_clip(im, c, t, T):
    """Phụ đề lời người nói: 1–2 dòng, từ đang nói tô vàng (chia mốc theo số ký tự trong đoạn whisper)."""
    x = _pd_doan(c, t, T)
    if not x: return
    t0, t1, s = x; d = ImageDraw.Draw(im, "RGBA"); f = F("ExtraBold", 50); sp = d.textlength(" ", font=f)
    ws = s.split(); ls = [[]]
    for w_ in ws:
        if d.textlength(" ".join(ls[-1] + [w_]), font=f) > W - 150 and ls[-1]: ls.append([])
        ls[-1].append(w_)
    u = max(0.0, min(0.999, (t - t0) / max(t1 - t0, 0.01))); cl = [len(w_) + 1 for w_ in ws]; tot = sum(cl); acc = 0; hien = len(ws) - 1
    for j, n in enumerate(cl):
        acc += n
        if u * tot < acc: hien = j; break
    k = 0   # lật trang 2 dòng theo từ đang nói (không cắt mất chữ khi câu dài 3 dòng)
    for p0 in range(0, len(ls), 2):
        nw = sum(len(l) for l in ls[p0:p0 + 2])
        if hien < k + nw or p0 + 2 >= len(ls): ls = ls[p0:p0 + 2]; break
        k += nw
    hien -= k; k = 0
    y = CY + CH + 176
    for l in ls:
        tw = d.textlength(" ".join(l), font=f); xx = W / 2 - tw / 2
        for w_ in l:
            col = VANG if k == hien else (TRANG if k < hien else (200, 196, 214))
            d.text((xx, y), w_, font=f, fill=col, stroke_width=5, stroke_fill=(8, 2, 18)); xx += d.textlength(w_, font=f) + sp; k += 1
        y += 72

def ve_nguon(im, R):
    s = R.get("nn_nguon")
    if not s: return
    d = ImageDraw.Draw(im, "RGBA"); f = F("Medium", 24); s = "Nguồn: " + s
    d.text((W / 2, CY - 34), s, font=f, fill=MO + (230,), anchor="ma")

def khung(R, i, t, T, ph, tong_t, tong_T):
    c = R["canh"][i]
    if not c.get("clip"):
        import dieu_tra; return dieu_tra.khung(R, i, t, T, ph, tong_t, tong_T)
    fr = DOC.lay(c, i, t)
    im = _nen_mo(fr)
    yb = ve_tieu(im, R, t)
    ve_nguon(im, R)
    d = ImageDraw.Draw(im)
    d.rectangle([0, CY - 4, W, CY - 1], fill=VANG); d.rectangle([0, CY + CH, W, CY + CH + 3], fill=VANG)
    im.paste(fr, (0, CY))
    ve_ten(im, R, t)
    ve_pd_clip(im, c, t, T)
    import reel; reel.ve_cuoi(im, tong_t / max(tong_T, 0.1))
    if i > 0 and t < 0.2:   # punch-in nhẹ khi quay lại clip
        z = 1 + 0.04 * (1 - dx2.ease(t / 0.2)); cw_, ch_ = int(W / z), int(H / z)
        im = im.crop(((W - cw_) // 2, (H - ch_) // 2, (W - cw_) // 2 + cw_, (H - ch_) // 2 + ch_)).resize((W, H), Image.BILINEAR)
    return im

def ghi_nguon(R, OUT, key):
    s = R.get("nn_nguon")
    if not s: return
    p = os.path.join(OUT, key + "_mo_ta.txt")
    ten = (R.get("nn_ten") or [""])[0]
    try: open(p, "a", encoding="utf-8").write("\n🎤 Trích lời %s – %s (clip gốc ≤15 giây, phân tích riêng của kênh).\n" % (ten.title(), s))
    except Exception: pass
