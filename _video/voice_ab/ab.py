# Thử A/B giọng: A = VieNeu Huy70_HaiDang30 (đang dùng) · B = OmniVoice nhân bản từ mẫu giọng thật 14s.
import base64, json, os, subprocess, sys, time, traceback, numpy as np, soundfile as sf
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")); sys.path.insert(0, ROOT); import hncodec
OUT = "ab_out"; os.makedirs(OUT, exist_ok=True)
CAU = [
    "Chào anh chị, hôm nay thị trường giằng co khá mạnh, dòng tiền vẫn đang đứng ngoài quan sát.",
    "Lương ba mươi triệu một tháng, vậy mà mới đến ngày mùng năm, tài khoản chỉ còn ba trăm mười hai nghìn đồng.",
    "Thị trường chưa đẹp thì mình giữ tiền, kiên nhẫn chờ điểm mua an toàn, anh chị đừng sốt ruột nhé.",
]
ref = hncodec.load(os.path.join(ROOT, "_video/engine/ref_mau.bin"))
open("ref.ogg", "wb").write(base64.b64decode(ref["ogg_b64"]))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "ref.ogg", "-ac", "1", "-ar", "24000", "ref.wav"], check=True)
def norm(i, o, af=""):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", i, "-af", af + "loudnorm=I=-16:TP=-1.5", "-ar", "24000", "-ac", "1", o], check=True)
def sach_duoi(a, SR):  # chép từ _video/anim3d/vang/tts.py (commit 555c0e2, anh Huy 10/12: cắt đuôi 'sss')
    f = int(SR * 0.02); n = len(a) // f
    if n < 8: return a
    fr = a[:n * f].reshape(n, f); rms = np.sqrt((fr ** 2).mean(1)) + 1e-9
    zc = (np.abs(np.diff(np.sign(fr), axis=1)) > 0).mean(1)
    ref = np.median(rms[rms > np.percentile(rms, 40)]); k = n
    while k > n // 2 and (rms[k - 1] < 0.15 * ref or (zc[k - 1] > 0.35 and rms[k - 1] < 0.6 * ref)): k -= 1
    a = a[:k * f + int(SR * 0.03)].copy(); m = min(len(a), int(SR * 0.05))
    a[-m:] *= np.linspace(1, 0, m, dtype=np.float32); return a
def noi(files, out):  # ghép 3 câu, nghỉ 0,6s, để anh Huy nghe 1 file
    xs = []
    for f in files:
        a, sr = sf.read(f, dtype="float32"); xs += [a, np.zeros(int(sr * 0.6), np.float32)]
    sf.write(out, np.concatenate(xs), sr)
mode = sys.argv[1]
if mode == "A":
    from vieneu import Vieneu
    vj = os.environ.get("HN_VOICE_JSON")
    v = json.loads(vj) if vj else hncodec.load(os.path.join(ROOT, "_video", "engine", "giong.bin"))
    V = {"speaker_emb": np.asarray(v["speaker_emb"], np.float32), "codes": np.asarray(v["codes"], dtype=v.get("codes_dtype", "int64"))}
    tts = Vieneu()
    for i, c in enumerate(CAU, 1):
        a = np.asarray(tts.infer(c, voice=V, temperature=0.7), np.float32).reshape(-1)
        a = sach_duoi(a, tts.sample_rate); tts.save(a, "t.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "t.wav", "-af", "atempo=0.95", "t2.wav"], check=True)
        norm("t2.wav", f"{OUT}/A_vieneu_{i}.wav", "deesser=i=0.6:m=0.5:f=0.5,lowpass=f=11000,"); print("A", i, flush=True)
    noi([f"{OUT}/A_vieneu_{i}.wav" for i in range(1, 4)], f"{OUT}/A_VieNeu_Huy70_HaiDang30.wav")
elif mode == "C":
    # VieNeu nhân bản 100% từ mẫu thật của anh Huy (thư viện tự cắt ≤8s): thử 2 khúc mẫu
    from vieneu import Vieneu
    tts = Vieneu()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "ref.wav", "-t", "8", "r1.wav"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "6", "-i", "ref.wav", "-t", "8", "r2.wav"], check=True)
    for tag, r in [("dau", "r1.wav"), ("cuoi", "r2.wav")]:
        for i, c in enumerate(CAU, 1):
            try:
                a = np.asarray(tts.infer(c, ref_audio=r, denoise=True), np.float32).reshape(-1)
            except TypeError:
                a = np.asarray(tts.infer(c, ref_audio=r), np.float32).reshape(-1)
            tts.save(a, "t.wav")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "t.wav", "-af", "atempo=0.95", "t2.wav"], check=True)
            norm("t2.wav", f"{OUT}/C_vieneu100_{tag}_{i}.wav"); print("C", tag, i, flush=True)
else:
    from faster_whisper import WhisperModel
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "ref.ogg", "-ac", "1", "-ar", "16000", "ref16.wav"], check=True)
    w16, _ = sf.read("ref16.wav", dtype="float32")
    seg, _ = WhisperModel("medium", device="cpu", compute_type="int8").transcribe(w16, language="vi", beam_size=5)
    rt = " ".join(s.text.strip() for s in seg).strip(); print("REF_TEXT:", rt, flush=True)
    open(f"{OUT}/ref_text.txt", "w").write(rt)
    import torch
    from omnivoice import OmniVoice
    for mid in ["termanteus/omnivoice-vietnamese", "k2-fsa/OmniVoice"]:
        try:
            t0 = time.time(); tts = OmniVoice.from_pretrained(mid, device_map="cpu", dtype=torch.float32)
            tag = "vn" if "viet" in mid else "goc"
            for i, c in enumerate(CAU, 1):
                r = tts.generate(text=c, language="vietnamese", ref_audio="ref.wav", ref_text=rt)
                a = r[0] if isinstance(r, (list, tuple)) else r
                a = a.detach().cpu().numpy() if hasattr(a, "detach") else np.asarray(a)
                sf.write("t.wav", a.reshape(-1).astype(np.float32), 24000)
                norm("t.wav", f"{OUT}/B_omni_{tag}_{i}.wav"); print("B", tag, i, "%.0fs" % (time.time() - t0), flush=True)
            noi([f"{OUT}/B_omni_{tag}_{i}.wav" for i in range(1, 4)], f"{OUT}/B_OmniVoice_{tag}.wav")
            del tts
        except Exception:
            traceback.print_exc()
