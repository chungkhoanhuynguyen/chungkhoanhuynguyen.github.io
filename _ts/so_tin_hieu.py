# -*- coding: utf-8 -*-
"""Sổ tín hiệu đã công bố (30/12, anh Huy: đã báo cho khách rồi thì không được tự xoá hay đổi).
data/mwh_so.bin giữ nguyên trạng thái và điểm của từng phiên đúng như lúc web công bố. Mỗi lượt cập nhật:
  python _ts/so_tin_hieu.py         -> trả số trong sổ vào data/mwh.bin cho các phiên cũ, ghi thêm phiên mới đã đóng cửa.
  python _ts/so_tin_hieu.py kiem    -> chỉ kiểm, không ghi.
Sổ chỉ được thêm, không được sửa. Sai lệch thì giữ nguyên bản đang công bố và báo lỗi đỏ."""
import datetime, hashlib, json, os, subprocess, sys, zlib
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R)
import hncodec
F, S = "data/mwh.bin", "data/mwh_so.bin"
DONG = "14:50"            # giá đóng cửa đã chốt
GOC = ("2026-12-30", "f64810335ec39f21e60efdec")  # dấu vân tay phần sổ gốc


def van_tay(so): return hashlib.sha256(json.dumps([[d, *so[d]] for d in sorted(so) if d <= GOC[0]]).encode()).hexdigest()[:24]


def doc_so(b):
    j = json.loads(zlib.decompress(hncodec._xor(b, "mwh_so")))
    assert len(j["dates"]) == len(j["sg"]) == len(j["ms"]) == len(set(j["dates"])) and j["dates"] == sorted(j["dates"]), "sổ hỏng"
    return {d: [g, m] for d, g, m in zip(j["dates"], j["sg"], j["ms"])}


def kiem(so, m, cu=None):
    """Trả về danh sách lỗi: sổ gốc bị sửa, sổ mất hoặc đổi phiên so với bản trước, bảng trên web khác sổ."""
    loi = []
    if van_tay(so) != GOC[1]: loi.append("phần sổ gốc đã bị sửa")
    for d, x in (cu or {}).items():
        if so.get(d) != x: loi.append(f"phiên {d}: sổ bị đổi so với bản đã công bố")
    w = dict(zip(m["dates"], zip(m["sg"], m["ms"])))
    for d in m["dates"]:
        if d not in so: loi.append(f"phiên {d}: đang hiện trên web nhưng chưa có trong sổ")
        elif list(w[d]) != so[d]: loi.append(f"phiên {d}: web khác sổ")
    loi += [f"phiên {d}: có trong sổ nhưng mất trên web" for d in so if d >= m["dates"][0] and d not in w]
    return loi


def ghep(so, m):
    """Trả (sổ mới, bảng mới). Phiên cũ lấy theo sổ; phiên mới chỉ nhận khi đã đóng cửa; phiên chưa đóng thì chưa công bố."""
    lon = len(m["dates"]); cot = [k for k, v in m.items() if isinstance(v, list)]
    assert lon and all(len(m[k]) == lon for k in cot), "bảng lệch độ dài"
    u = datetime.datetime.strptime(m["updated"], "%H:%M %d/%m/%Y"); nay = u.strftime("%Y-%m-%d")
    giu = [i for i, d in enumerate(m["dates"]) if d in so or d < nay or (d == nay and u.strftime("%H:%M") >= DONG)]
    m = {k: ([v[i] for i in giu] if k in cot else v) for k, v in m.items()}
    so = dict(so); cuoi = max(so)
    for i, d in enumerate(m["dates"]):
        if d in so: m["sg"][i], m["ms"][i] = so[d]; continue
        assert d > cuoi, f"phiên {d} chen vào giữa lịch sử"
        assert m["sg"][i] in (0, 1, -1, -2) and isinstance(m["ms"][i], int) and 0 <= m["ms"][i] <= 100, f"phiên {d}: số không hợp lệ"
        so[d] = [m["sg"][i], m["ms"][i]]
    return so, m


def main(chi_kiem):
    os.chdir(R)
    so, m = doc_so(open(S, "rb").read()), hncodec.load(F)
    assert m, "không đọc được " + F
    r = subprocess.run(["git", "show", "HEAD:" + S], capture_output=True); cu = doc_so(r.stdout) if r.returncode == 0 else None
    if not chi_kiem: so, m = ghep(so, m)
    loi = kiem(so, m, cu)
    if loi: raise SystemExit("; ".join(loi[:10]))
    if not chi_kiem:
        k = sorted(so); hncodec.dump({"dates": k, "sg": [so[d][0] for d in k], "ms": [so[d][1] for d in k]}, S); hncodec.dump(m, F)
    print("sổ tín hiệu: đạt,", len(so), "phiên, mới nhất", max(so))


if __name__ == "__main__":
    ck = sys.argv[1:] == ["kiem"]
    try: main(ck)
    except (Exception, SystemExit) as e:
        print("::error title=So tin hieu::" + (str(e) or type(e).__name__))
        if not ck: subprocess.run(["git", "checkout", "-q", "HEAD", "--", F, S])  # giữ nguyên bản đang công bố
        sys.exit(1)
