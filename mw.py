# Thị trường trong phiên (15 phút/lần): độ rộng, nhóm dẫn dắt, bản đồ nhiệt, thanh khoản
# + bảng giá 3 sàn và nến trong phiên cho Soi chart. Dữ liệu ghi dạng .bin (đã nén, xáo trộn).
import json, time, datetime, urllib.request, os, base64
import hncodec
_h = lambda s: base64.b64decode(s).decode()
SRC = _h("aHR0cHM6Ly9zY2FubmVyLnRyYWRpbmd2aWV3LmNvbS92aWV0bmFtL3NjYW4=")
UA = {"User-Agent": "Mozilla/5.0", "Content-Type": "application/json"}
BANK = set("VCB BID CTG TCB MBB VPB ACB HDB STB SHB TPB VIB LPB MSB OCB EIB SSB NAB VAB KLB BVB ABB SGB PGB NVB BAB".split())
CK = set("SSI VND HCM VCI VIX SHS FTS CTS BSI MBS TCX VPX ORS AGR TVS DSE APG VDS BVS".split())
BDS = set("VIC VHM VRE NVL KDH NLG DXG PDR DIG KBC IDC SZC BCM NTL DXS CEO HDG KHG HDC SCR TCH CRE QCG HQC ITA SJS LHG IJC".split())
BH = set("BVH BMI PVI MIG PTI".split())
SEC = {"Finance": "Tài chính", "Non-Energy Minerals": "Khoáng sản, thép", "Energy Minerals": "Dầu khí", "Utilities": "Điện, nước",
       "Process Industries": "Hóa chất, phân bón", "Producer Manufacturing": "Sản xuất", "Consumer Non-Durables": "Tiêu dùng",
       "Retail Trade": "Bán lẻ", "Transportation": "Vận tải, cảng", "Technology Services": "Công nghệ", "Industrial Services": "Xây dựng, dịch vụ CN",
       "Commercial Services": "Dịch vụ", "Communications": "Viễn thông", "Health Technology": "Dược, y tế", "Consumer Durables": "Hàng lâu bền",
       "Distribution Services": "Phân phối", "Electronic Technology": "Điện tử", "Consumer Services": "Dịch vụ tiêu dùng", "Health Services": "Dịch vụ y tế"}
def nganh(s, sec):
    if s in BANK: return "Ngân hàng"
    if s in CK: return "Chứng khoán"
    if s in BDS: return "Bất động sản"
    if s in BH: return "Bảo hiểm"
    return SEC.get(sec or "", "Khác")

def post(body):
    err = None
    for k in range(3):
        try:
            req = urllib.request.Request(SRC, data=json.dumps(body).encode(), headers=UA)
            with urllib.request.urlopen(req, timeout=30) as r: return json.load(r)["data"]
        except Exception as e:
            err = e; time.sleep(3)
    raise SystemExit("scan lỗi %s" % err)

def scan(ex, cols):
    return post({"filter": [{"left": "exchange", "operation": "equal", "right": ex}], "columns": cols,
                 "sort": {"sortBy": "Value.Traded", "sortOrder": "desc"}, "range": [0, 2000]})

C = ["name", "close", "change", "change_abs", "open", "high", "low", "volume", "Value.Traded", "type", "market_cap_basic", "sector"]
P = lambda x: int(round(x / 10))          # giá VND -> nghìn đồng x100
rows = []; LIVE = {}
# HNX nhập HOSE 28/12/2026. Nguồn vẫn còn dòng HNX cũ của các mã đã chuyển (giá đứng từ trước ngày chuyển):
# đọc thêm sàn HNX là đếm một mã hai lần và lấy nhầm giá cũ, nên chỉ đọc HOSE và UPCoM.
for ex in ("HOSE", "UPCOM"):
    for x in scan(ex, C):
        s, c, ch, cha, o, hi, lo, vol, val, typ, mc, sec = x["d"]
        if not c: continue
        ref = c - (cha or 0)
        LIVE[s] = [P(o or c), P(hi or c), P(lo or c), P(c), int(round((vol or 0) / 100)), P(ref), int(round((val or 0) / 1e8))]
        if ex == "HOSE" and typ == "stock" and mc is not None and ch is not None:
            rows.append(dict(s=s, c=c, ch=ch, mc=mc, n=nganh(s, sec), v=val or 0))

# Mã HOSE nguồn trên chưa có dòng mới (phần lớn là mã HNX vừa chuyển): lấy giá từ bảng giá VPS, lỗi thì dùng phiên gần nhất trong recent.bin
def bu():
    thieu = [x[0] for x in (hncodec.load("data/c/syms.bin", {}) or {}).get("s", []) if x[1] == "H" and x[0] not in LIVE]
    cu = (hncodec.load("data/sec.bin", {}) or {}).get("m", {}); fd = (hncodec.load("data/fund.bin", {}) or {}).get("v", {})
    rc = (hncodec.load("data/c/recent.bin", {}) or {}).get("b", {}); im = fd["f"].index("mc") if fd.get("f") else 0; co = 0
    for i in range(0, len(thieu), 100):
        try:
            u = urllib.request.Request("https://bgapidatafeed.vps.com.vn/getliststockdata/" + ",".join(thieu[i:i+100]), headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(u, timeout=20) as q: L = json.load(q)
        except Exception as e:
            print("VPS lỗi", type(e).__name__); L = []
        for x in L:
            try:
                f = lambda k: float(x.get(k) or 0)
                s, ref = x["sym"], f("r"); c = f("lastPrice") or ref; v = f("lot") * 10; val = v * (f("avePrice") or c) * 1000
                if s not in thieu or ref <= 0: continue
            except Exception: continue
            Z = lambda y: int(round(y * 100))
            LIVE[s] = [Z(f("openPrice") or c), Z(f("highPrice") or c), Z(f("lowPrice") or c), Z(c), int(round(v / 100)), Z(ref), int(round(val / 1e8))]
            mc = (fd.get("d", {}).get(s) or [None] * (im + 1))[im]; co += 1
            if v > 0 and mc and not s.startswith(("FU", "E1")):
                rows.append(dict(s=s, c=c * 1000, ch=(c / ref - 1) * 100, mc=mc * 1e9, n=cu.get(s) or nganh(s, None), v=val))
    for s in thieu:
        b = rc.get(s) or []
        if s not in LIVE and len(b) > 1:
            LIVE[s] = b[-1][1:5] + [b[-1][5], b[-2][4], int(round(b[-1][5] * b[-1][4] / 1e5))]
    print("bù", len(thieu), "mã, VPS có", co)
bu()
if len({r["s"] for r in rows}) != len(rows): raise SystemExit("một mã bị đếm hai lần, giữ bản cũ")
rows.sort(key=lambda r: -r["mc"])
now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) + datetime.timedelta(hours=7)
today = now.strftime("%Y-%m-%d"); hm = now.strftime("%H:%M")
adv = sum(1 for r in rows if r["ch"] > 0.0001); dec = sum(1 for r in rows if r["ch"] < -0.0001); unc = len(rows) - adv - dec
os.makedirs("data/c", exist_ok=True)
old = hncodec.load("data/mw.bin", None)
if old is None:
    try: old = json.load(open("data/mw.json"))
    except Exception: old = {}
vn = old.get("vn_prev")
vn_close = vn_ch = None
try:
    IX = {"HOSE:VNINDEX": "VNINDEX", "HOSE:VN30": "VN30", "HOSE:VN100": "VN100", "HNX:HNXINDEX": "HNX"}
    dd = {x["s"]: x["d"] for x in post({"symbols": {"tickers": list(IX)}, "columns": ["close", "change", "change_abs", "open", "high", "low", "volume"]})}
    for k, d in dd.items():
        c = d[0]
        if not c: continue
        Q = lambda v: int(round(v * 100))   # chỉ số: điểm x100
        LIVE[IX[k]] = [Q(d[3] or c), Q(d[4] or c), Q(d[5] or c), Q(c), int(round((d[6] or 0) / 100)), Q(c - (d[2] or 0)), 0]
    d = dd["HOSE:VNINDEX"]
    vn_close, vn_ch = d[0], d[1]; vn = vn_close / (1 + vn_ch / 100)
except Exception as e:
    print("chỉ số lỗi", e)
# (2/1/2027 Phòng Web) Hôm nay có phiên không? Ngày lễ, cuối tuần, trước giờ mở cửa: nguồn vẫn trả giá phiên trước. Bản cũ chỉ so cao/thấp/đóng
# của VN-Index; hai nguồn lệch nhau giá thấp nhất (31/12: 1.565,89 và 1.568,01) nên ngày lễ 1/1 bị ghi thành "Phiên 01/01". Giờ so giá đóng cửa của mọi mã.
def last_bar(sym):
    r = (hncodec.load("data/c/recent.bin", {}) or {}).get("b", {}).get(sym)
    if r: return r[-1]
    j = hncodec.load("data/c/%s.bin" % sym)
    if j:
        d = datetime.date.fromisoformat(j["d0"]) + datetime.timedelta(days=sum(j["g"]))
        return [d.isoformat(), j["o"][-1], j["h"][-1], j["l"][-1], j["c"][-1]]
    return None
def phien_cu(live, rc, ngay, today):
    """True nếu bảng giá lấy về vẫn là của phiên `ngay` (trước hôm nay): ≥ 97% mã có giao dịch phiên đó có giá đúng bằng giá đóng cửa."""
    if not ngay or ngay >= today: return False
    so = [abs(live[s][3] - b[-1][4]) <= 1 for s, b in rc.items() if b and b[-1][0] == ngay and s in live and live[s][4] > 0]
    return len(so) >= 200 and sum(so) >= 0.97 * len(so)
lb = last_bar("VNINDEX")
stale = phien_cu(LIVE, (hncodec.load("data/c/recent.bin", {}) or {}).get("b", {}), lb and lb[0], today)
phien, gio = (lb[0], "15:00") if stale else (today, hm)   # nhãn phiên ghi lên web
# đóng góp điểm (ước tính theo vốn hóa, không tính free-float)
prev_tot = sum(r["mc"] / (1 + r["ch"] / 100) for r in rows)
for r in rows: r["pt"] = (vn or 1700) * (r["mc"] / (1 + r["ch"] / 100)) / prev_tot * (r["ch"] / 100)
lead = sorted(rows, key=lambda r: -r["pt"])
up = [[r["s"], round(r["pt"], 2)] for r in lead[:10] if r["pt"] > 0]
dn = [[r["s"], round(r["pt"], 2)] for r in lead[::-1][:10] if r["pt"] < 0]
heat = [[r["s"], round(r["mc"] / 1e9), round(r["ch"], 2), r["n"]] for r in rows[:60]]
topv = [[r["s"], round(r["v"] / 1e9, 1), round(r["ch"], 2)] for r in sorted(rows, key=lambda r: -r["v"])[:10]]
intr = old.get("intraday", []) if old.get("date") == phien else []
in_session = not stale and now.weekday() < 5 and ("09:00" <= hm <= "15:05")
if in_session and (not intr or intr[-1][0] != hm): intr.append([hm, adv, unc, dec])
nganh_ch = {}
for r in rows[:150]:
    g = nganh_ch.setdefault(r["n"], [0, 0]); g[0] += r["mc"] * r["ch"]; g[1] += r["mc"]
sec = sorted([[k, round(v[0] / v[1], 2)] for k, v in nganh_ch.items() if v[1] > 0], key=lambda x: -x[1])
hncodec.dump(dict(updated=gio + datetime.date.fromisoformat(phien).strftime(" %d/%m/%Y"), date=phien, n=len(rows), breadth=[adv, unc, dec], intraday=intr,
                  up=up, dn=dn, heat=heat, topv=topv, sec=sec,
                  vn=[round(vn_close, 2) if vn_close else None, round(vn_ch, 2) if vn_ch is not None else None], vn_prev=vn),
             "data/mw.bin")
hncodec.drop("data/mw.json")
if len(rows) > 100:  # bản đồ ngành cho trang /ma/ (mục "Cổ phiếu cùng ngành")
    hncodec.dump({"updated": now.strftime("%H:%M %d/%m/%Y"), "m": {**(hncodec.load("data/sec.bin", {}) or {}).get("m", {}), **{r["s"]: r["n"] for r in rows}}}, "data/sec.bin")

# Bảng giá + nến trong phiên
write = now.weekday() < 5 and hm >= "09:00" and bool(LIVE) and not stale
why = "ghi bảng giá"
if stale and LIVE:
    hncodec.dump({"d": phien, "t": gio, "b": LIVE}, "data/c/live.bin"); why = "chưa có phiên mới, ghi đúng phiên %s" % phien
elif write:
    hncodec.dump({"d": today, "t": hm, "b": LIVE}, "data/c/live.bin")
elif not os.path.exists("data/c/live.bin") and LIVE and lb:
    hncodec.dump({"d": lb[0], "t": "15:00", "b": LIVE}, "data/c/live.bin"); why = "tạo bảng giá phiên %s" % lb[0]
else:
    why = "ngoài giờ, giữ bảng cũ"
hncodec.drop("data/c/live.json")
print("ok", len(rows), adv, unc, dec, len(intr), len(LIVE), why)
