# Đổi số đọc bằng chữ (cho giọng đọc) thành chữ số trong phụ đề: "bốn mươi bốn phẩy chín phần trăm" -> "44,9%"
import re
D = {"không": 0, "một": 1, "mốt": 1, "hai": 2, "ba": 3, "bốn": 4, "tư": 4, "năm": 5, "lăm": 5, "nhăm": 5, "sáu": 6, "bảy": 7, "tám": 8, "chín": 9}
M = {"nghìn": 10**3, "ngàn": 10**3, "triệu": 10**6, "tỷ": 10**9, "tỉ": 10**9}
W = set(D) | set(M) | {"mười", "mươi", "trăm", "linh", "lẻ"}
def _num(ws):
    tot = 0; grp = 0; cur = 0; seen = False; hd = False
    for i, w in enumerate(ws):
        if w in D:
            v = D[w]
            if w == "tư" and not (i and ws[i-1] == "mươi"): return None
            if w in ("mốt", "lăm", "nhăm") and not (i and ws[i-1] in ("mươi", "mười")): v = 1 if w == "mốt" else 5
            cur += v; seen = True; hd = True
        elif w == "mười": cur += 10; seen = True
        elif w == "mươi": cur = (cur or 1) * 10 if cur < 10 else cur * 10
        elif w == "trăm": grp += (cur if hd else 1) * 100; cur = 0; hd = False
        elif w in ("linh", "lẻ"): pass
        elif w in M: tot += (grp + cur) * M[w]; grp = 0; cur = 0; hd = False
    return tot + grp + cur if seen else None
# NV1 4/12: dấu ":;?!" sau số làm phụ đề vỡ ("năm hai nghìn không trăm lẻ tám:" → "2000 tám:", CH0612TM V1) – coi như dấu "," "."
_P = ",.:;?!"
def _fmt(n): return "{:,}".format(n).replace(",", ".")
def doi(s):
    s = _ma_xang(_doi0(s))
    # QL1 22/12: 'cuối năm hai nghìn' ra 'năm 2 nghìn', 'mười mấy năm' ra '10 mấy năm'
    s = re.sub(r"\b(năm) 2 (?:nghìn|ngàn)\b(?! (?:tỷ|đồng|đô|người|tấn))", r"\1 2000", s, flags=re.I)
    s = re.sub(r"\b(năm) 2000 (tỷ|triệu) (đồng|đô)", r"\1 2.000 \2 \3", s, flags=re.I)
    return re.sub(r"\b10 mấy\b", "mười mấy", s)
# NV1B 19/11: tên loại xăng đọc 'E năm', 'E mười', 'RON chín mươi lăm' → phụ đề E5, E10, RON95 (V1 NONG1911A ra 'Enăm', 'RONchín 15')
def _ma_xang(s):
    s = re.sub(r"\b(\d{3,4}) ([A-Z])\b(?![a-zà-ỹ])", r"\1\2", s)   # NV1 24/11: '991 B' → '991B' (mã đường, lô hàng)
    s = re.sub(r'\bE năm\b', 'E5', s); s = re.sub(r'\bE 10\b', 'E10', s); s = re.sub(r'\bE mười\b', 'E10', s)
    s = re.sub(r'\bRON 9([25])\b', r'RON9\1', s)
    # NV1 23/11: lời đọc qua phat_am.doc ('A péc', 'Sa com banh') → phụ đề trả về chữ gốc (APEC, Sacombank)
    try:
        from phat_am import PHAT_AM
        for a_, b_ in sorted(PHAT_AM, key=lambda x: -len(x[1])): s = s.replace(b_, a_)
    except Exception: pass
    return s
def _doi0(s):   # QL1 23/12: chèn dấu ngăn sau 'phần trăm' để 'phần trăm không phải' không thành '100', 'phần trăm một chuyến' không thành '101'
    return _doi1(re.sub(r'phần trăm (?=\w)', 'phần trăm \u2063 ', s)).replace('\u2063 ', '')
def _doi1(s):
    toks = s.split(" "); out = []; i = 0
    while i < len(toks):
        j = i
        while j < len(toks) and toks[j].lower().strip(_P) in W and not (j > i and toks[j-1][-1:] in _P):
            w = toks[j].lower().strip(_P)
            if w == "năm":   # "năm" là số chỉ khi đứng sau từ số hoặc trước đơn vị số
                prv = toks[j-1].lower().strip(_P) if j > i else ""
                nxt = toks[j+1].lower().strip(_P) if j + 1 < len(toks) else ""
                # QL1 11/11: sau "mười/mươi" số 5 đọc là "lăm", nên "tháng mười năm hai nghìn…" / "hai mươi năm" là NĂM (thời gian), không phải 15/25
                if not (prv in ("linh", "lẻ") or nxt in ("mươi", "trăm", "nghìn", "ngàn", "triệu", "tỷ", "tỉ", "phẩy", "phần")): break
            # QL1 24/12: "chín mươi triệu không đụng" ra "90.000.000 đụng" – 'không' chỉ là số 0 khi đứng trước trăm/phẩy
            if w == "không" and j > i and (toks[j][-1:] in _P or (toks[j+1].lower().strip(_P) if j + 1 < len(toks) else "") not in ("trăm", "phẩy")): break
            if w == "không" and toks[j][-1:] in "?!": break   # "… 46% không?" là câu hỏi, không phải số 0
            if j > i and toks[j-1].lower().strip(_P) in D and w in D: break   # 2 chữ số liền nhau = 2 số khác nhau
            # QL1 11/11: "sáu triệu một tháng" = 6 triệu MỖI tháng, không phải 6.000.001
            if w == "một" and j > i and toks[j-1].lower().strip(_P) in M and j + 1 < len(toks) and (toks[j+1].lower().strip(_P) not in W or (toks[j+1].lower().strip(_P) == "năm" and (j + 2 >= len(toks) or toks[j+2].lower().strip(_P) not in ("trăm", "mươi", "nghìn", "ngàn", "triệu", "tỷ", "tỉ")))): break
            j += 1
        if j > i:
            seg = [t.lower().strip(_P) for t in toks[i:j]]
            # bỏ đơn vị lớn đứng cuối để giữ chữ (vd "hai trăm tỷ" -> "200 tỷ")
            unit = ""
            # QL1 11/11: "một tỷ một trăm triệu" -> "1 tỷ 100 triệu" (trước bị thành "1.000.000.100 triệu")
            if len(seg) > 2 and seg[-1] in M and any(w in M and M[w] > M[seg[-1]] for w in seg[:-1]):
                parts = []; grp = []
                for w in seg:
                    if w in M and grp:
                        v = _num(grp); parts.append(("%s %s" % (_fmt(v), w)) if v is not None else None); grp = []
                    else: grp.append(w)
                if all(parts) and not grp:
                    out.append(" ".join(parts) + (toks[j-1][-1] if toks[j-1][-1:] in _P else "")); i = j; continue
            # QL1 11/11: "sáu mươi nghìn tỷ" -> "60.000 tỷ" (trước mất chữ "tỷ" thành "60.000")
            if len(seg) > 2 and seg[-1] in M and seg[-2] in M and M[seg[-2]] < M[seg[-1]]: unit = " " + toks[j-1].strip(_P); seg = seg[:-1]
            elif len(seg) > 1 and seg[-1] in M and seg[-2] not in M: unit = " " + toks[j-1].strip(_P); seg = seg[:-1]
            n = _num(seg)
            nxt = toks[j].lower() if j < len(toks) else ""
            if nxt in ("phẩy", "phần") and (toks[j-1][-1:] in _P or (nxt == "phần" and (toks[j+1].lower().strip(_P) if j + 1 < len(toks) else "") not in ("trăm", "nghìn", "triệu", "vạn"))): nxt = ""   # QL1 24/12: "Hai, phần hàng…" ra "2, phần hàng"
            if n == 10 and len(seg) == 1 and i and toks[i-1].lower() == "phần": n = None   # "ba phần mười"
            if n is not None and not (n < 10 and len(seg) == 1 and not unit and nxt not in ("phẩy", "phần")):
                prv = toks[i-1].lower() if i else ""
                txt = (str(n) if prv == "năm" and 1000 <= n <= 2100 and not unit else _fmt(n)) + unit; tail = toks[j-1][-1] if toks[j-1][-1:] in _P else ""
                # phẩy + phần thập phân
                if j + 1 < len(toks) and toks[j] == "phẩy":
                    k = j + 1; dec = ""
                    while k < len(toks) and toks[k].lower().strip(_P) in D: dec += str(D[toks[k].lower().strip(_P)]); tail = toks[k][-1] if toks[k][-1:] in _P else ""; k += 1
                    if dec and not unit: txt = _fmt(n) + "," + dec; j = k
                out.append(txt + tail); i = j; continue
        out.append(toks[i]); i += 1
    r = " ".join(out)
    r = re.sub(r"(\d) phần trăm", r"\1%", r)
    return r
if __name__ == "__main__":
    for t in ["Lợi nhuận chín tháng tăng bốn mươi bốn phẩy chín phần trăm, đạt hai mươi ba nghìn hai trăm hai mươi bảy tỷ đồng.",
              "Quý ba năm ngoái lợi nhuận đã nhảy từ bốn nghìn tám trăm sáu mươi hai tỷ lên bảy nghìn hai trăm bảy mươi lăm tỷ.",
              "Năm hai nghìn không trăm hai mươi lăm, một USD đổi hai mươi lăm nghìn tám trăm linh hai đồng.", "Có ba lý do, và một bài học."]:
        print(doi(t))
