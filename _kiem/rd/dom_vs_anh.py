"""R&D 10/12: so token đọc trang bằng ẢNH CHỤP vs CÂY DOM (aria snapshot) ở 390px – ý tưởng Playwright CLI.
Mở file cục bộ của repo (file://), không cần mạng."""
import math, sys
from playwright.sync_api import sync_playwright
ROOT = sys.argv[1]
PAGES = ['index.html', 'soi-ma-mien-phi.html', 'gia-vang-sjc-hom-nay.html', 'dinh-gia-co-phieu.html']
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844})
    pg.set_default_timeout(15000); pg.route(lambda u: not u.startswith('file:'), lambda r: r.abort())
    print('trang | ảnh (số màn 390x844) ~token | aria snapshot ký tự ~token | tràn ngang (DOM)')
    for u in PAGES:
        try:
            pg.goto('file://%s/%s' % (ROOT, u), wait_until='domcontentloaded', timeout=20000); pg.wait_for_timeout(600)
        except Exception as e:
            print(u, 'lỗi', str(e)[:80]); continue
        h = pg.evaluate('document.documentElement.scrollHeight'); sw = pg.evaluate('document.documentElement.scrollWidth')
        man = math.ceil(h / 844); tok_anh = man * round(390 * 844 / 750)
        snap = pg.locator('body').aria_snapshot()
        print(f'{u} | {man} màn ~{tok_anh} | {len(snap)} ~{len(snap)//3} | scrollWidth {sw} {"TRÀN" if sw > 390 else "ok"}')
    b.close()
