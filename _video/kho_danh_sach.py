#!/usr/bin/env python3
"""Sinh _video/kho_du_phong_v2.tsv cho file tải kho trên máy anh Huy.
Dòng KENH CHINH / video dài kênh phụ: sửa tay trong _video/kho_dai.tsv (cột trạng thái: kho | da_dang).
Dòng Short kênh phụ: lấy từ _video/yt/kp_lich_2312_2201.json (có `xong` = đã hẹn). Size + sha256 lấy từ Release, nhớ ở _video/kho_ma.json."""
import json, re, subprocess, os, unicodedata
G = os.path.dirname(os.path.abspath(__file__)); R = "repos/chungkhoanhuynguyen/chungkhoanhuynguyen.github.io"
P = json.load(open(G + "/yt/kp_lich_2312_2201.json")); P = P if isinstance(P, list) else P["rows"]
# Bài ghi "CHUYEN sang" chưa chắc đã tải: xem `xong` ở danh sách mới.
N = {r["key"]: r for r in json.load(open(G + "/yt/kp_lich_3012_0901.json"))}
def dang(r): return bool(N[r["key"]].get("xong")) if r["key"] in N else bool(r.get("xong")) and "CHUYEN" not in str(r["xong"])
C = G + "/kho_ma.json"; M = json.load(open(C)) if os.path.exists(C) else {}
for lo in sorted({r["lo"] for r in P if r["lo"] + "/" + r["key"] not in M}):
    o = subprocess.run(["gh", "api", f"{R}/releases/tags/{lo}", "--jq", '.assets[]|select(.name|endswith(".mp4"))|[.name,.size,.digest]|@tsv'], capture_output=True, text=True).stdout
    can = {r["key"] for r in P if r["lo"] == lo}
    for l in o.splitlines():
        n, s, d = l.split("\t")
        if n[:-4] in can and d.startswith("sha256:"): M[lo + "/" + n[:-4]] = [int(s), d[7:]]
json.dump(M, open(C, "w"), indent=0, sort_keys=True)
def ten(s):
    s = unicodedata.normalize("NFC", s.replace("#shorts", "").replace("%", " phần trăm"))
    s = re.sub(r"[^\w\s.,-]", " ", s); return re.sub(r"\s+", " ", s)[:75].rsplit(" ", 1)[0].strip(" .,-") if len(s) > 75 else re.sub(r"\s+", " ", s).strip(" .,-")
o = ["#duong_dan\ttag\ttep\tsize\tsha256\ttrang_thai\ttieu_de"] + [l.rstrip("\n") for l in open(G + "/kho_dai.tsv") if l.strip() and l[0] != "#"]
thieu = []
for r in P:
    k = r["lo"] + "/" + r["key"]
    if k not in M: thieu.append(k); continue
    s, h = M[k]
    o.append("\t".join([f"KENH PHU - CHUA DANG\\KENH {r['kenh'][1:]} - {ten(r['ten_kenh'])}\\{r['ngay']} - {ten(r['title'])}.mp4", r["lo"], r["key"] + ".mp4", str(s), h, "da_dang" if dang(r) else "kho", r["title"]]))
p = [l.split("\t")[0].lower() for l in o]; assert len(p) == len(set(p)), "trùng tên"
open(G + "/kho_du_phong_v2.tsv", "w").write("\n".join(o) + "\n")
k = [l.split("\t") for l in o[1:] if "\tkho\t" in l]
print(len(k), "tệp chưa đăng,", round(sum(int(x[3]) for x in k) / 1e6), "MB, thiếu", sorted(set(thieu)), "dài nhất", max(len(x[0]) for x in k))
