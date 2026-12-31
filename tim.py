# Tạo tim.json cho ô "Tìm nhanh" trên trang chủ: mọi trang + các mục của trang chủ (tiêu đề, đường dẫn, nhóm)
import os, re, glob, json, html
ROOT = os.path.dirname(os.path.abspath(__file__)); out = []
MUC = [("Top 10 cổ phiếu khỏe nhất", "/#top-10-co-phieu-khoe"), ("Sức mạnh dòng tiền", "/#dongtien"),
       ("Bảng giá chứng khoán HOSE, UPCoM", "/#banggia"), ("Soi chart cổ phiếu", "/#soichart"), ("So sánh 2 mã cổ phiếu", "/#sosanh"), ("Vĩ mô Việt Nam", "/#vimo"),
       ("Suy luận kinh tế: lãi suất 2027 và chứng khoán", "/lai-suat-va-chung-khoan.html"), ("Bản tin sáng 5 dòng, lịch sự kiện 7 ngày", "/ban-tin-sang.html"), ("Thị trường thế giới, hàng hóa", "/the-gioi-hang-hoa.html"), ("Đánh giá BCTC kết quả kinh doanh quý", "/#bctc"), ("Kết quả kinh doanh quý toàn thị trường: xếp hạng lợi nhuận", "/ket-qua-kinh-doanh-quy.html"), ("Tin tức doanh nghiệp và vĩ mô", "/#tintuc"),
       ("Báo cáo phân tích công ty chứng khoán", "/#baocao"), ("Lịch sự kiện, cổ tức, họp ĐHCĐ", "/#lichsk"), ("Bảng theo dõi cổ phiếu", "/#bang"),
       ("Hỏi đáp chuyên sâu PRO", "/#hoidap"), ("Tư vấn đầu tư 1:1", "/tu-van-dau-tu-chung-khoan.html"), 
       ("Cộng đồng Zalo miễn phí", "/#congdong"), ("Công cụ quản trị rủi ro, tính lãi lỗ", "/#congcu"), ("Seri phân tích cơ bản cho người mới", "/#seri"),
       ("Học chứng khoán từ số 0: lộ trình 7 bước", "/f0/"), ("Lịch sử và câu chuyện chứng khoán", "/#lichsu"), ("Định giá cổ phiếu", "/dinh-gia-co-phieu.html"),
       ("Tra cứu mã cổ phiếu A–Z", "/ma/"), ("Mở tài khoản chứng khoán", "/mo-tai-khoan-chung-khoan.html"), ("Bài học có video", "/hoc/"),
       ("Từ điển thuật ngữ chứng khoán", "/f0/tu-dien-thuat-ngu-chung-khoan.html"), ("Giới thiệu Huy Nguyễn", "/gioi-thieu.html"), ("Liên hệ", "/lien-he.html")]
for t, u in MUC:
    if "#" in u or u.endswith("/") or os.path.exists(os.path.join(ROOT, u.lstrip("/"))): out.append([t, u, "Mục"])  # bỏ mục chưa có trang
NH = {"f0": "Cẩm nang F0", "hoc": "Bài học", "ma": "Mã cổ phiếu"}
for p in sorted(glob.glob(ROOT + "/**/*.html", recursive=True)):
    rel = p.replace(ROOT, "").replace("\\", "/")
    if rel.startswith(("/_", "/node_modules")) or rel in ("/index.html", "/bao-cao-2026.html", "/404.html"): continue
    s = open(p, encoding="utf-8", errors="ignore").read(8000)
    m = re.search(r"<title>([^<]*)</title>", s)
    if not m: continue
    t = re.sub(r"\s*\|\s*(Chứng Khoán )?Huy Nguyễn\s*$", "", html.unescape(m.group(1))).strip()  # chỉ bỏ đuôi thương hiệu; "Đọc BCTC 5 phút | VPB…" giữ cả phần sau
    u = rel[:-10] or "/" if rel.endswith("/index.html") else rel
    out.append([t, u, NH.get(rel.split("/")[1], "Trang")])
json.dump(out, open(os.path.join(ROOT, "tim.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(out), "muc")
