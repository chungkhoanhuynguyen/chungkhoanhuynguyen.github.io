# D4 (Phòng Web 26/12/2026) – ảnh chia sẻ 1200×630 cho Zalo, Facebook: mỗi mã, mỗi công cụ, mỗi nhóm bài F0 một ảnh → img/og/<tên>.png
# Ảnh KHÔNG ghi giá hay số sẽ cũ, nên chỉ tạo 1 lần; chạy lại khi có mã mới: python3 _kiem/anh_og.py  (thêm "tat_ca" để vẽ lại hết)
# Trang tự nhận ảnh khi có tệp (hàm og() trong ma.py, hoc.py), chưa có thì dùng img/og.png.
import os, re, sys, io, html
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT)
import hncodec
OUT = os.path.join(ROOT, "img/og"); os.makedirs(OUT, exist_ok=True)
e = html.escape
TEN = {x[0]: x[2] for x in hncodec.load(os.path.join(ROOT, "data/c/syms.bin"))["s"]}
V = {}   # tên tệp: (chữ to, dòng phụ, dòng nhỏ)
for f in sorted(os.listdir(os.path.join(ROOT, "ma"))):
    s = f[:-5]
    if f.endswith(".html") and s != "index": V["ma-" + s] = (s, TEN.get(s, s) if TEN.get(s, s) != s else "Cổ phiếu " + s, "Báo cáo tài chính · Định giá · Soi 3 dòng")
V.update({
 "ma": ("Mã cổ phiếu", "Tra cứu giá, P/E, P/B, ROE từng mã", "Cập nhật mỗi phiên"),
 "ban-tin-sang": ("Bản tin sáng", "5 dòng số trước giờ mở cửa", "VN-Index · Vàng · USD · Lịch 7 ngày"),
 "gia-vang-sjc-hom-nay": ("Giá vàng SJC", "Mua vào, bán ra và chênh lệch với thế giới", "Cập nhật nhiều lần mỗi ngày"),
 "lai-suat-tiet-kiem-ngan-hang": ("Lãi suất tiết kiệm", "So sánh các ngân hàng, kỳ 6 và 12 tháng", "Nhập số tiền, ra tiền lãi"),
 "lai-suat-va-chung-khoan": ("Lãi suất 2027", "Nhóm cổ phiếu nào nhẹ, nhóm nào nặng?", "Vì sao · Con số cần theo dõi · Ba kịch bản"),
 "so-sanh-100-trieu": ("100 triệu", "Gửi tiết kiệm, mua vàng hay VN-Index?", "Số thật từ năm 2017"),
 "may-tinh-vay-mua-nha": ("Vay mua nhà", "Mỗi tháng phải trả bao nhiêu?", "Tính cả lúc hết lãi ưu đãi"),
 "phep-thu-no": ("Phép thử nợ", "3 câu để biết nhà mình nợ có nặng không", "Làm trong 1 phút"),
 "soi-ma-mien-phi": ("Soi mã miễn phí", "3 dòng báo cáo tài chính hay giấu rủi ro", "Gõ mã, xem đèn xanh, vàng, đỏ"),
 "dinh-gia-co-phieu": ("Định giá cổ phiếu", "P/E, P/B, ROE so với thị trường", "Cập nhật mỗi phiên"),
 "ket-qua-kinh-doanh-quy": ("Kết quả kinh doanh", "Lợi nhuận quý so với cùng kỳ", "Toàn thị trường"),
 "the-gioi-hang-hoa": ("Thế giới, hàng hóa", "Chứng khoán Mỹ, vàng, dầu, USD", "Cập nhật mỗi phiên"),
 "tu-van-dau-tu-chung-khoan": ("Tư vấn 1:1", "Trao đổi riêng theo danh mục của anh chị", "Qua Zalo"),
 "dich-vu-kenh-youtube": ("Kênh YouTube", "Kịch bản, giọng đọc, dựng video, hẹn giờ đăng", "Làm thử 1 video miễn phí"),
 "chu-de-vang": ("Vàng", "Các bài về vàng, có số liệu", "Đọc theo chủ đề"),
 "chu-de-lai-suat-tiet-kiem": ("Lãi suất", "Tiết kiệm, lãi vay, tiền gửi", "Đọc theo chủ đề"),
 "chu-de-nha-dat-va-vay": ("Nhà đất và vay", "Mua nhà, vay ngân hàng, đất nền", "Đọc theo chủ đề"),
 "chu-de-tin-nong-tien-tui": ("Tiền túi", "Tin nóng chạm tới chi tiêu hằng ngày", "Đọc theo chủ đề")})
src = open(os.path.join(ROOT, "hoc.py"), encoding="utf-8").read()
GN = eval(re.search(r"^GN = (\{.*?\})", src, re.M | re.S).group(1))
for g, n in GN.items(): V[f"f0-nhom-{g}"] = (n, "Cẩm nang cho người mới", "Dễ hiểu, có số liệu, miễn phí")
CSS = """*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#2a1840;font-family:'Be Vietnam Pro';color:#fff;padding:64px 84px;display:flex;flex-direction:column;border-left:22px solid #f5d27a}
.b{font-size:30px;font-weight:700;color:#cdb8e6}.b i{font-style:normal;color:#fff;font-weight:800}
.t{margin-top:auto;font-weight:800;line-height:1.12}.s{font-size:44px;font-weight:600;line-height:1.3;margin-top:14px;color:#f3ecfb}.n{font-size:32px;font-weight:600;color:#cdb8e6;margin-top:14px}
.u{margin-top:auto;align-self:flex-start;background:#f5d27a;color:#2a1840;font-weight:700;font-size:34px;padding:14px 34px;border-radius:99px}"""
lam = [k for k in V if "tat_ca" in sys.argv or not os.path.exists(os.path.join(OUT, k + ".png"))]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.set_content("<link rel=stylesheet href='https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@600;700;800&display=block'><style>" + CSS + "</style><div class=b><i>HUY NGUYỄN</i> CHỨNG KHOÁN</div><div class=t></div><div class=s></div><div class=n></div><div class=u>chungkhoanhuynguyen.com</div>", wait_until="networkidle")
    pg.evaluate("Promise.all(['600','700','800'].map(w=>document.fonts.load(w+' 40px \"Be Vietnam Pro\"','Ưễộ A')))")
    assert pg.evaluate("[...document.fonts].some(f=>f.status=='loaded')"), "không tải được phông Be Vietnam Pro"
    for k in lam:
        pg.evaluate("""([t,s,n])=>{const q=c=>document.querySelector(c);q('.t').textContent=t;q('.s').textContent=s;q('.n').textContent=n;
          let z=t.length<=4?170:120;const T=q('.t');T.style.whiteSpace='nowrap';do{T.style.fontSize=z+'px';z-=4}while(T.scrollWidth>1010&&z>60);
          const S=q('.s');let y=44;do{S.style.fontSize=y+'px';y-=2}while(S.getBoundingClientRect().height>125&&y>26)}""", list(V[k]))
        im = Image.open(io.BytesIO(pg.screenshot())).convert("RGB").quantize(24, dither=Image.Dither.NONE); im.save(os.path.join(OUT, k + ".png"), optimize=True)
    b.close()
print("anh og: ve", len(lam), "/", len(V), "tep,", sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT)) // 1024, "KB")
