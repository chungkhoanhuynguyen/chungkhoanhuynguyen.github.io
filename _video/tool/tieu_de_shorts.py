# tieu_de_shorts.py – R&D 29/11/2026: soát độ dài tiêu đề Shorts (chưa tính #hashtag) + đo lại bằng chứng từ data/view/hist.json.
# Vì sao: Shorts kênh chính 10–22/11 có số trong tiêu đề: <=45 ký tự trung vị 138 view, 46–60 → 23, >60 → 17 (kênh phụ 107/53/70);
#   bảng Shorts trên điện thoại chỉ hiện ~40 ký tự đầu. Lô reel 12 lô gần nhất: 0/51 tiêu đề <=45 (trung vị ~90).
# Dùng:  python3 _video/tool/tieu_de_shorts.py _video/queue/<LÔ>     → CẢNH BÁO từng KEY >45 ký tự (không chặn dựng)
#        python3 _video/tool/tieu_de_shorts.py --do                  → đo lại bảng bằng chứng (chạy lại mỗi tuần, ghi vào PPC nếu đổi chiều)
import json, os, re, sys, statistics as st
NGUONG = 45
def sach(t): return re.sub(r"#\S+", "", t or "").strip()
def do(goc):
    h = json.load(open(os.path.join(goc, "data/view/hist.json"), encoding="utf-8"))
    hn = max(d for x in h.values() for d in x["v"])
    for nhom in ("chinh", "phu"):
        R = []
        for x in h.values():
            t = sach(x["t"]); ds = sorted(x["v"])
            if x["l"] != "short" or not t or not ds or ds[0] > hn[:8] + "%02d" % max(1, int(hn[8:]) - 7): continue
            if (x["k"] == "chinh") != (nhom == "chinh") or not re.search(r"\d", t): continue
            R.append((len(t), x["v"][ds[-1]]))
        for ten, f in (("<=45", lambda n: n <= 45), ("46-60", lambda n: 45 < n <= 60), (">60", lambda n: n > 60)):
            a = [v for n, v in R if f(n)]
            if a: print(f"{nhom:5s} {ten:5s} n={len(a):3d} trung vị {st.median(a):6.0f} view")
def soat(lo):
    p = os.path.join(lo, "reel.json")
    if not os.path.exists(p): print("không có reel.json"); return
    m = json.load(open(p, encoding="utf-8")); dat = 0
    for x in m if isinstance(m, list) else []:
        t = sach(x.get("tieu_de") or x.get("title")); n = len(t); dat += n <= NGUONG
        print(("ĐẠT     " if n <= NGUONG else "CẢNH BÁO") + f" {x.get('key')}: {n} ký tự – {t[:70]}")
    print(f"== {dat}/{len(m)} tiêu đề Shorts <= {NGUONG} ký tự (con số + đối lập trước, giải thích để mô tả/caption)")
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "--do"
    do(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) if a == "--do" else soat(a)
