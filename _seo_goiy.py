"""Gợi ý tìm kiếm Google + YouTube (miễn phí) cho từng từ khóa trong /tmp hoặc _seo_hat.txt → goiy.json"""
import json, sys, time, urllib.parse, urllib.request
def g(q, yt=False):
    u = "https://suggestqueries.google.com/complete/search?" + urllib.parse.urlencode({"client": "firefox", "hl": "vi", "gl": "vn", "q": q, **({"ds": "yt"} if yt else {})})
    for k in range(3):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=15).read().decode("utf-8", "replace"))[1]
        except Exception as e: time.sleep(3 * (k + 1)); err = e
    print("loi", q, err); return []
R = {}
for h in [x.strip() for x in open("_seo_hat.txt", encoding="utf-8") if x.strip()]:
    R[h] = {"gg": g(h), "gg2": g(h + " "), "yt": g(h, True)}; time.sleep(.4)
json.dump(R, open("goiy.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0); print(len(R), sum(1 for v in R.values() if v["gg"] or v["gg2"]))
