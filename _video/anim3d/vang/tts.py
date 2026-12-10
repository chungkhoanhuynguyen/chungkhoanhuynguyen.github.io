# Doc kich ban bang giong chot Huy70_HaiDang30, tung cau; ra voice.wav + timing.json (moc tung cau de lam phu de + dung canh).
import json, os, re, sys, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
kb = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
from vieneu import Vieneu
vj = os.environ.get("HN_VOICE_JSON")
if vj: v = json.loads(vj)
else:
    sys.path.insert(0, ROOT); import hncodec; v = hncodec.load(os.path.join(ROOT, "_video", "engine", "giong.bin"))
VOICE = {"speaker_emb": np.asarray(v["speaker_emb"], dtype=np.float32), "codes": np.asarray(v["codes"], dtype=v.get("codes_dtype", "int64"))}
tts = Vieneu(); SR = tts.sample_rate
def sach_duoi(a):
    """10/12 anh Huy: cuoi cau hay keo 'sss' (xi tieng gio). Cat duoi khi nang luong khung 20ms
    tut duoi 15% muc giong giua cau hoac khung chu yeu la tan so cao (zero-crossing cao), roi fade 50ms."""
    f = int(SR * 0.02); n = len(a) // f
    if n < 8: return a
    fr = a[:n * f].reshape(n, f); rms = np.sqrt((fr ** 2).mean(1)) + 1e-9
    zc = (np.abs(np.diff(np.sign(fr), axis=1)) > 0).mean(1)
    ref = np.median(rms[rms > np.percentile(rms, 40)]); k = n
    while k > n // 2 and (rms[k - 1] < 0.15 * ref or (zc[k - 1] > 0.35 and rms[k - 1] < 0.6 * ref)): k -= 1
    a = a[:k * f + int(SR * 0.03)].copy(); m = min(len(a), int(SR * 0.05))
    a[-m:] *= np.linspace(1, 0, m, dtype=np.float32); return a
def cau(t):
    t = re.sub(r"\s+", " ", t.strip()); return [x.strip() for x in re.findall(r"[^.!?…]+[.!?…]*", t) if x.strip()]
def nghi(c):
    n = len(c.split())
    if c.endswith("…"): return 0.7
    if c.endswith("?"): return 0.65
    if n <= 6: return 0.72
    return 0.42
HOLD = {"S01": 1.4, "S02": 2.0, "S04": 0.8, "S06": 1.2, "S08": 1.0, "S11": 1.0, "S12": 0.8, "S14": 1.0, "S16": 1.4, "S17": 1.4, "S18": 0.8, "S19": 2.2, "S20": 1.0, "S21": 2.4, "S22": 3.5}
LEAD = {"S01": 1.2, "S02": 0.6, "S08": 1.6, "S19": 0.6, "S21": 1.2}
TEMPO = 0.95  # đọc chậm lại 5% cho giọng kể chuyện (giữ cao độ)
GRID = TEMPO / 30  # mỗi câu bắt đầu đúng mốc khung hình (sau khi đổi nhịp = 1/30 s) -> sửa một câu không làm lệch khung các cảnh sau
CACHE = os.environ.get("TTS_CACHE", "tts_cache.npz"); import hashlib, math
cache = dict(np.load(CACHE)) if os.path.exists(CACHE) else {}; used = {}; hit = 0
def push(x):
    parts.append(x); NS[0] += len(x); return NS[0] / SR
def snap(t): return math.ceil(t / GRID - 1e-6) * GRID
parts = []; NS = [0]; t = 0.0; tim = []; t0 = time.time()
for sc in kb["scenes"]:
    sa = t; lead = LEAD.get(sc["id"], 0.0); lead = snap(t + lead) - t; t = push(np.zeros(int(round(SR * lead)), np.float32))
    s0 = t; sens = []
    xs = cau(sc["say"])
    for j, c in enumerate(xs):
        n = len(c.split()); temp = 0.78 if (n <= 8 or c.endswith("?")) else 0.7
        ck = hashlib.sha1(f"{c}|{temp}|{SR}".encode()).hexdigest()[:16]
        if ck in cache: a = cache[ck].astype(np.float32) / 32767; hit += 1  # câu đã đọc rồi: dùng lại, giữ y nguyên
        else:
            a = np.asarray(tts.infer(c, voice=VOICE, temperature=temp), dtype=np.float32).reshape(-1)
            # cat khoang lang dau/cuoi cho moc phu de chinh xac
            nz = np.where(np.abs(a) > 0.012)[0]
            if len(nz): a = a[max(0, nz[0] - int(SR * 0.04)): nz[-1] + int(SR * 0.08)]
            if n <= 6 or c.endswith("?"): a = a * 1.1
        a = sach_duoi(a)
        used[ck] = np.clip(a * 32767, -32767, 32767).astype(np.int16)
        g0 = snap(t) - t; t = push(np.zeros(int(round(SR * g0)), np.float32))
        sens.append({"text": c, "a": round(t, 3), "b": round(t + len(a) / SR, 3), "fa": int(round(t / GRID)), "ns": int(len(a))})
        t = push(a)
        p = nghi(c) if j < len(xs) - 1 else 0.0
        t = push(np.zeros(int(round(SR * p)), np.float32))
    hold = sc.get("hold", 0.75 + HOLD.get(sc["id"], 0.0))  # (NV1 17/11) kịch bản tự đặt "hold" để giữ mốc các cảnh sau khi sửa 1 câu
    hold = snap(t + hold) - t; t = push(np.zeros(int(round(SR * hold)), np.float32))
    tim.append({"id": sc["id"], "a": round(sa, 3), "b": round(t, 3), "fa": int(round(sa / GRID)), "fb": int(round(t / GRID)), "sens": sens})
    print(sc["id"], "%.1fs" % (t - s0), "tong %.0fs" % t, "may %.0fs" % (time.time() - t0), flush=True)
np.savez(CACHE, **{**cache, **used}); print("cau dung lai", hit, "/", len(used))
tts.save(np.clip(np.concatenate(parts), -1, 1), os.path.join(out, "raw.wav"))
import subprocess
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(out, "raw.wav"), "-af", "atempo=%.3f,deesser=i=0.6:m=0.5:f=0.5,lowpass=f=11000" % TEMPO, os.path.join(out, "voice.wav")], check=True)
k = 1 / TEMPO; t *= k
for sc in tim:
    sc["a"] = round(sc["a"] * k, 5); sc["b"] = round(sc["b"] * k, 5)
    for z in sc["sens"]: z["a"] = round(z["a"] * k, 5); z["b"] = round(z["b"] * k, 5)
json.dump({"total": round(t, 3), "scenes": tim}, open(os.path.join(out, "timing.json"), "w"), ensure_ascii=False, indent=1)
print("XONG", round(t, 1))
