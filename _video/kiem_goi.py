"""Kiem goi tieu de + bia (hoc tu youtube-agent-skill/yt-package, viet lai cho tieng Viet). QL1 20/11/2026.
Luat: tieu de <=60 ky tu (desktop), y chinh trong 40 ky tu dau (mobile); co con so/ten/ngay;
<=2 tu IN HOA trong tieu de; bia KHONG lap lai tieu de (trung <50% tu); bia <=2 dong, moi dong <=4 tu."""
import re, sys, json
def _w(s): return [x for x in re.findall(r"[\wÀ-ỹ+.,%]+", s.lower()) if len(x) > 1]
def kiem(title, bia):
    L = []; t = str(title or ""); b = [str(x) for x in (bia or [])]
    if len(t) > 60: L.append("LỖI tiêu đề %d ký tự > 60 (desktop cắt)" % len(t))
    if not re.search(r"\d", t[:40]): L.append("CẢNH BÁO 40 ký tự đầu (mobile) chưa có con số")
    hoa = [w for w in re.findall(r"\b[A-ZÀ-Ỹ]{3,}\b", t) if not re.fullmatch(r"[A-Z]{2,5}", w)]
    if len(hoa) > 2: L.append("CẢNH BÁO tiêu đề có %d từ IN HOA (>2 trông như spam)" % len(hoa))
    if len(b) > 2: L.append("LỖI bìa %d dòng > 2" % len(b))
    for x in b:
        if len(x.split()) > 4: L.append("CẢNH BÁO bìa dòng '%s' > 4 từ – nhỏ trên điện thoại" % x)
    try:  # R&D 20/12: đo cỡ chữ bìa thật (bia._wrap, vùng 820px) – <84 thì chữ cao <8px ở ô gợi ý 168px
        import os as _os; sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "engine"))
        import bia as _bia; from PIL import Image as _I, ImageDraw as _D
        if b:
            _st = _bia._wrap(_D.Draw(_I.new("RGB", (8, 8))), _bia._lines({}, {"bia": b}), 820)[1]
            if _st < 84: L.append("CẢNH BÁO chữ bìa cỡ %d (<84) – nhỏ ở ô gợi ý 168px, rút bia_hook còn ≤12 ký tự/dòng" % _st)
    except Exception: pass
    tw, bw = set(_w(t)), set(_w(" ".join(b)))
    if bw and len(tw & bw) / len(bw) > 0.5: L.append("CẢNH BÁO bìa lặp lại tiêu đề (%d%% từ trùng) – cùng lời hứa, khác chữ" % (100 * len(tw & bw) // len(bw)))
    return L
if __name__ == "__main__":
    m = json.load(open(sys.argv[1], encoding="utf-8"))
    for k, v in m.items():
        if isinstance(v, dict) and (v.get("title") or v.get("tieu_de")):
            for l in kiem(v.get("title") or v.get("tieu_de"), v.get("bia_hook")): print(k, l)
