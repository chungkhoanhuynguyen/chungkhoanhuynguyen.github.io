# ohlc.py – nến ngày (mở/cao/thấp/đóng) hàng hóa & tỷ giá thế giới cho ảnh FB chart kỹ thuật (QL1 29/11, anh Huy muốn biểu đồ nến)
# Ghi data/hh_ohlc.json: {sym: [{time, open, high, low, close, volume}]} – 1 năm gần nhất. Chạy trong info.yml.
import json, datetime
from world import get, Q1
import urllib.parse
SYM = {"gold": "GC=F", "silver": "SI=F", "brent": "BZ=F", "wti": "CL=F", "dxy": "DX-Y.NYB", "usdvnd": "VND=X", "btc": "BTC-USD", "sp500": "^GSPC"}
out = {}
for k, s in SYM.items():
    j = get(f"{Q1}{urllib.parse.quote(s)}?range=1y&interval=1d")
    try:
        r = j["chart"]["result"][0]; q = r["indicators"]["quote"][0]; rows = []
        for i, t in enumerate(r["timestamp"]):
            o, h, l, c = q["open"][i], q["high"][i], q["low"][i], q["close"][i]
            if None in (o, h, l, c): continue
            rows.append(dict(time=datetime.datetime.utcfromtimestamp(t).date().isoformat(), open=round(o, 4), high=round(h, 4), low=round(l, 4), close=round(c, 4), volume=q.get("volume", [0])[i] or 0))
        if len(rows) > 50: out[k] = rows
        print(k, len(rows))
    except Exception as e:
        print("lỗi", k, e)
if out:
    json.dump(out, open("data/hh_ohlc.json", "w"), separators=(",", ":"))
