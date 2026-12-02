# E5 (02/12/2026): tạo bản .webp cạnh mỗi ảnh .jpg trong img/ (giữ .jpg cho og:image, Facebook, máy cũ). Chỉ làm ảnh chưa có .webp hoặc .jpg mới hơn.
# hoc.py tự đổi <img src=".../x.jpg"> sang .webp khi có tệp .webp. Chạy: python3 _kiem/webp.py (cần Pillow)
import glob, os
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
n = a = b = 0
for f in glob.glob(os.path.join(ROOT, "img/**/*.jpg"), recursive=True):
    w = f[:-4] + ".webp"
    if os.path.exists(w) and os.path.getmtime(w) >= os.path.getmtime(f): continue
    Image.open(f).convert("RGB").save(w, "WEBP", quality=78, method=6)
    if os.path.getsize(w) >= os.path.getsize(f): os.remove(w); continue  # không nhẹ hơn thì bỏ
    n += 1; a += os.path.getsize(f); b += os.path.getsize(w)
print(f"webp: {n} anh moi, {a//1024} KB -> {b//1024} KB")
