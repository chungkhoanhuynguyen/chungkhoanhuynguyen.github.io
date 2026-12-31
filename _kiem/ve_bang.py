# Vẽ 2 bảng ảnh có thương hiệu từ data/nhan_dinh.json → img/bang/*.png (1080×1527, gấp đôi độ nét). Chạy: python3 _kiem/ve_bang.py
import os, sys, io
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT)
import nhan_dinh
PH = "<link rel=stylesheet href='https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@500;600;700;800&family=Playfair+Display:wght@800;900&display=block'>"
os.makedirs(os.path.join(ROOT, "img/bang"), exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM") or None, args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1080, "height": 1527}, device_scale_factor=2)
    for i in (1, 2):
        pg.set_content(nhan_dinh.bang(i, PH), wait_until="networkidle")
        pg.evaluate("Promise.all(['500 20px \"Be Vietnam Pro\"','800 20px \"Be Vietnam Pro\"','900 40px \"Playfair Display\"'].map(f=>document.fonts.load(f,'Ưễộ A')))")
        assert pg.evaluate("[...document.fonts].filter(f=>f.status=='loaded').length>2"), "không tải được phông"
        nd = pg.evaluate("(()=>{const n=document.querySelector('.nd');return [n.scrollHeight,n.clientHeight,document.querySelector('.ft').getBoundingClientRect().bottom]})()")
        assert nd[2] <= 1528, f"bảng {i} tràn khổ: rút ngắn câu 'b' trong data/nhan_dinh.json ({nd})"
        im = Image.open(io.BytesIO(pg.screenshot())).convert("RGB").quantize(96, dither=Image.Dither.NONE)
        f = os.path.join(ROOT, nhan_dinh.ANH(i)); im.save(f, optimize=True); print(f, im.size, os.path.getsize(f) // 1024, "KB", nd)
    b.close()
