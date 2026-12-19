# -*- coding: utf-8 -*-
# NV1 19/12/2026 – VIDEO DÀI kênh chính, LOẠT "Shark Phú" TẬP 2: "Shark Phú Hỏi Tiền Đâu? Chi Đầu Tư +46,5%, Tiền Đất -0,3%" (sửa theo người chấm 19/12) (KEY CH2012SD, lô 20261219_0105, đăng Chủ nhật 20/12/2026 20:00)
# LỜI NGƯỜI THẬT (nghe lại 19/12/2026): clip _video/nguon/sharkphu_1112/c2_doidat.mp4 (15,0 giây = phút 05:51–06:07 bản gốc), ffmpeg -> wav 16 kHz mono, module wave -> numpy float32,
#   faster-whisper 'small' + 'medium' (tiếng Việt, beam 5), đối chiếu bản máy nghe loi_thoai.txt.
#   (1) clip 0,0–5,1 s ≈ gốc 05:51–05:56 (small + medium khớp; loi_thoai ghi "100.000 tỷ", 2 bản whisper đều nghe "hàng trăm nghìn tỷ"):
#       "Vậy thì nguồn nó chi trả ngược lại để lo những công trình hàng trăm nghìn tỷ và triệu tỷ đấy lấy từ đâu ra?"
#       -> loi_thoai vênh nên KHÔNG để nguyên văn: thẻ ghi 'TÓM Ý, CÓ CHỮ NGHE CHƯA RÕ'; lời đọc kể gián tiếp "công trình rất lớn".
#   (2) clip 6,1–9,3 s ≈ gốc 05:57–06:01 (cả 3 bản khớp; "ký/kĩ" = "kỹ"): "Mà nếu ai để ý kỹ thì đa phần là đổi đất lấy hạ tầng."  -> trích NGUYÊN VĂN cả thẻ và lời.
#   (3) clip 10,9–14,7 s: 3 bản nghe vênh ("Vậy thì đất, nhưng mà bán…" / "Vậy thì nhưng mà đất như một bán…") -> KHÔNG trích; chỉ kể gián tiếp cụm cả 3 bản khớp "nguồn cung nó tăng đột biến".
#   Ý trước clip (05:35–05:50: thu ngân sách thường xuyên vs phần tăng đột biến) và sau clip (06:06–06:20: công trình làm dở không có tiền làm nốt; doanh nghiệp theo
#   công trình nguồn không rõ thì phải cẩn thận) chỉ có trong bản máy nghe loi_thoai.txt -> kể gián tiếp, ghi "theo bản ghi lời của phiên".
#   Nguồn lời: Shark Phú – Diễn đàn Kinh tế tư nhân Việt Nam 2026, khu vực miền Bắc, Hà Nội 2/10/2026. KHÔNG ảnh/mặt ông (thẻ giấy).
# Nguồn số (đã mở trang gốc 19/12/2026):
#  - Thời báo Tài chính Việt Nam 9/11/2026 + Báo Văn hóa 9/11/2026: sáng 9/11 Quốc hội thông qua dự toán NSNN 2027 (471/471): tổng chi 4.073.935 tỷ; chi ĐTPT 1.755.679 tỷ
#    (Báo Văn hóa: ~43% tổng chi, dự toán 2026 là 35,5%); chi thường xuyên 2.061.313 tỷ (50,6%); bội chi 739.597 tỷ = 4,5% GDP; đầu tư công ~690 nghìn tỷ.
#    VietnamNet (EN) 25/10/2026: đề xuất 43% tổng chi -> trend "dồn 43% ngân sách 2027 cho đầu tư phát triển" ĐÚNG khi tính trên TỔNG CHI DỰ TOÁN (em tính 43,1%).
#  - Thị trường Tài chính Tiền tệ 4/12/2026 (Cục Thống kê – Bộ Tài chính): 11T/2026 chi ĐTPT 810.300 tỷ, 72,3% dự toán, 34,7% tổng chi, +46,5% cùng kỳ; thu nội địa 2,303 triệu tỷ.
#  - VietnamPlus 2/12/2026: 11T/2026 tổng thu 2.673 nghìn tỷ (105,7% DT, +11,1%); thu nội địa 2.303,9 nghìn tỷ (104,7%, +11,5%);
#    tiền sử dụng đất "chiếm khoảng 19% tổng thu nội địa, ước đạt 92,8% dự toán, giảm 0,3% so với cùng kỳ".
#  - VnEconomy 5/1/2026 (Cục Thống kê): năm 2025 thu từ nhà, đất ước 575,5 nghìn tỷ, 196,4% dự toán; tổng thu 2.650,1 nghìn tỷ.
#  - VietnamPlus 1/12/2026: Hà Nội 11T/2026 tiền SDĐ gần 107.241 tỷ, vượt dự toán 29,4%, +1,8% cùng kỳ; tổng thu NSNN trên địa bàn 692.069 tỷ.
#    Người Quan Sát 11/12/2025: Hà Nội 11T/2025 tiền SDĐ hơn 105.000 tỷ, gấp 3 cùng kỳ.
#  - Người Quan Sát 11/9/2025: Luật 57/2024/QH15 và Luật 90/2025/QH15 (hiệu lực 1/7/2025) bổ sung lại hợp đồng BT (thanh toán bằng tiền, quỹ đất hoặc không yêu cầu thanh toán); BT bị bãi bỏ từ 2021.
#    Thư viện Pháp luật: Luật 90/2025/QH15 Quốc hội thông qua 25/6/2025.
#  - Báo Đấu thầu 3/10/2026 + 19/10/2026: NĐ 377/2026/NĐ-CP (hiệu lực 1/10/2026) sửa NĐ 257/2025 về dự án BT: dự án từ 20.000 tỷ được thanh toán quỹ đất một lần hoặc theo tiến độ GPMB
#    nếu nộp bảo lãnh/tiền phong tỏa; giá trị quỹ đất dự kiến căn cứ bảng giá đất và hệ số điều chỉnh (NQ 254/2025/QH15); Nhà nước chậm giao đất thì trả thêm theo lãi suất.
#  - Thời báo Tài chính VN 11/5/2026: HĐND Hà Nội duyệt trục không gian Quốc lộ 1A (Vành đai 1 – nút Cầu Giẽ, ~36,3 km), PPP hợp đồng BT thanh toán bằng quỹ đất (ví dụ công khai).
#  - VietnamPlus 3/12/2026: Hà Nội thống nhất làm trục kinh tế Bắc–Nam (Vành đai 4,5) đoạn QL32 – cao tốc Pháp Vân–Cầu Giẽ ~63 km, ~60.000 tỷ, theo BT; thành phố "nghiên cứu quỹ đất thanh toán"
#    dọc hai bên tuyến; giao Sở Tài chính hoàn thiện hồ sơ đề xuất chủ trương đầu tư (chưa nêu diện tích).
#  - Thời báo Tài chính VN 16/6/2022: Vành đai 4 Vùng Thủ đô sơ bộ 85.813 tỷ: NSNN 2021–2025 41.860 tỷ, 2026–2030 14.506 tỷ; vốn nhà đầu tư PPP 29.447 tỷ; 112,8 km; thông xe từ 2027.
#  - NQ 1656/NQ-UBTVQH15 16/6/2025 (khoản 105 Điều 1, theo Hoatieu): xã An Khánh = toàn bộ Đông La + phần còn lại An Khánh, La Phù, Song Phương, Vân Côn, An Thượng, phường Dương Nội.
#    VnEconomy 4/10/2024: Vành đai 4 đề xuất điều chỉnh vốn (giảm ~2.129 tỷ) -> phim ghi 'số duyệt 2022, sau có điều chỉnh'. 34,7% em tính lại 810,3/2.337,9.
#  - CafeF 15/12/2026: công trường nút giao Vành đai 4 – Đại lộ Thăng Long ở xã Sơn Đồng và xã An Khánh (Hà Nội). An ninh Thủ đô 19/4/2025: xã An Khánh mới gồm An Khánh, An Thượng,
#    Vân Côn, La Phù, Đông La (phần phía nam Đại lộ Thăng Long) của huyện Hoài Đức cũ (Hà Nội bỏ cấp huyện từ 1/7/2025).
#  - Báo Văn hóa 27/11/2025 + VnBusiness 27/11/2025: HĐND Hà Nội thông qua bảng giá đất áp dụng từ 1/1/2026; khu vực 9 (có An Khánh) đất ở vị trí 1 tăng khoảng 26%;
#    đất nông nghiệp các xã thuộc Hoài Đức, Đan Phượng, Đông Anh, Gia Lâm, Thanh Trì giữ mức sau sáp nhập. VnEconomy 8/1/2026: NQ 52/2025/NQ-HĐND (26/11/2025, hiệu lực 1/1/2026),
#    hệ số K = 1 làm căn cứ tính tiền bồi thường khi thu hồi đất; nếu K = 1 không phản ánh giá thị trường, UBND cấp xã có thể áp dụng phương pháp định giá.
#  - Lần trước: Báo Đấu thầu 21/5/2020 (Kiểm toán Nhà nước): kiểm toán 29 dự án BT, kiến nghị xử lý 5.228 tỷ; "hầu hết các dự án đều chỉ định nhà đầu tư";
#    "phê duyệt diện tích và giá đất tạm tính vượt giá trị dự án BT". Luật Đất đai 2024 (Điều 159): bảng giá đất công bố áp dụng từ 1/1 hằng năm (Luật 2013: 5 năm một lần).
# Em tự tính: 1.755.679 / 4.073.935 = 43,1%; 41.860 + 14.506 = 56.366 tỷ ngân sách = 65,7% của 85.813 (khoảng 2/3); 29.447 / 85.813 = 34,3%;
#   19% x 2.303,9 ≈ 438 nghìn tỷ (chỉ để tự kiểm, không đọc); 107.241 / 692.069 ≈ 15,5% (tiền SDĐ trong tổng thu trên địa bàn Hà Nội 11T/2026).
# Bác Hoà (63), con gái Vy (34), cậu Tâm, ông Tư là nhân vật hư cấu; 300 m² vườn, sổ đỏ ghi đất trồng cây lâu năm là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261219_0105'
KEY = 'CH2012SD'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
CAM = {'pk': {'from': [[1.0, 1.3, 2.6], [1.0, 0.9, -1.8], 38], 'to': [[1.0, 1.25, 2.0], [1.0, 0.9, -1.8], 33]},
       'vp': {'from': [[0.9, 1.5, 4.4], [0.3, 1.3, -1.0], 44], 'to': [[0.6, 1.45, 3.4], [0.2, 1.35, -1.2], 39]},
       'cf': {'from': [[-27.4, 1.5, 2.3], [-27.7, 0.8, 5.2], 42], 'to': [[-27.6, 1.42, 3.0], [-27.7, 0.8, 5.2], 38]},
       'nh': {'from': [[0.5, 1.55, 4.0], [0.0, 1.1, -1.5], 42], 'to': [[0.4, 1.5, 3.3], [0.0, 1.1, -1.5], 38]}}
SET = {'pk': 'phongkhach', 'vp': 'vanphong', 'cf': 'cafevh', 'nh': 'nganhang'}
POS = {'pk': ([0.35, 0, -1.85], [1.65, 0, -1.85]), 'vp': ([-0.7, 0, 0.5], [0.9, 0, 0.7]), 'cf': ([-28.25, 0.15, 5.2], [-27.15, 0.15, 5.2]),
       'nh': ([0, 0, 0.6], [0.8, 0, 0.6])}
def D3(t, a, b, label, cap, say, nguoc=False, nv=False, **kw):
    cam = CAM[t] if not nguoc else {'from': CAM[t]['to'], 'to': CAM[t]['from']}
    cast = [{'a': 'nv', 'p': [0, 0, -2.3], 'act': 'noi'}] if nv else []
    for i, (p, x) in enumerate(zip(POS[t], (a, b))):
        if not x: continue
        c = {'a': x[0], 'p': p, 'act': x[1], 'expr': x[2]}
        if t in ('pk', 'cf'): c['ngoi'] = True
        elif t == 'nh':
            if i == 1: c['side'] = -1
        else: c['side'] = -1
        cast.append(c)
    return dict(k='3d', set=SET[t], light='day', cam=cam, label=label, cast=cast, cap=cap, cols=CC, say=say, **kw)

HOA = 'thuyto'; VY = 'linh'; TU = 'tu'
S = [
 dict(k='noti', ch='Mở đầu', cap=('CẬU TÂM NHẮN: VƯỜN CHỊ', 'CẠNH VÀNH ĐAI 4, COI CHỪNG!'), cols=CR, noti=dict(gio='20:45', ngay='Thứ Tư 16/12', items=[
        ('Nhóm gia đình', 'Cậu Tâm', 'Clip Shark Phú: "đa phần là đổi đất lấy hạ tầng"', V_),
        ('Nhóm gia đình', 'Cậu Tâm', 'Vành đai 4,5 làm BT, đổi đất hai bên đường. Vườn chị cạnh Vành đai 4 đấy, coi chừng!', R_)]),
      say=("Nhà anh chị có đất cạnh một con đường lớn đang làm, anh chị mong đất lên giá, hay lo bị lấy đất? "
           "Bác Hoà, sáu mươi ba tuổi, có ba trăm mét vuông đất vườn sát đường Vành đai 4, ở xã An Khánh, Hà Nội; mảnh vườn trước sáp nhập thuộc huyện Hoài Đức. "
           "Tối thứ Tư, cậu Tâm, em trai bác, gửi vào nhóm gia đình một clip Shark Phú, kèm dòng: vườn chị cạnh Vành đai 4 đấy, coi chừng!")),
 dict(k='giay', cap=('SHARK PHÚ NÓI', 'EM NGHE LẠI CLIP'), cols=CC, moc=True, giay=dict(
        tieu_de='SHARK PHÚ NÓI – DIỄN ĐÀN KTTN 2/10/2026', so='Diễn đàn Kinh tế tư nhân Việt Nam 2026 · Hà Nội 2/10/2026', dau='TRÍCH LỜI', dieu=[
        ('Ngay trước đó ông hỏi tiền cho các công trình rất lớn lấy từ đâu', 'TÓM Ý, CÓ CHỮ NGHE CHƯA RÕ'),
        ('"Mà nếu ai để ý kỹ thì đa phần là đổi đất lấy hạ tầng."', 'NGUYÊN VĂN'),
        ('Khu vực miền Bắc, phút 05:57 đến 06:01 của phiên thảo luận', '')]),
      say=("Clip từ Diễn đàn Kinh tế tư nhân Việt Nam, Hà Nội, ngày hai tháng mười. "
           "Ông hỏi tiền để lo những công trình rất lớn lấy từ đâu ra, rồi nói nguyên văn: mà nếu ai để ý kỹ thì đa phần là đổi đất lấy hạ tầng. "
           "Đổi đất lấy hạ tầng là nhà đầu tư bỏ tiền làm đường, Nhà nước trả lại bằng một khu đất, gọi là hợp đồng BT. "
           "Em lấy số chính thức ra kiểm.")),
 D3('pk', (HOA, 'dienthoai', 'worried'), (VY, 'noi', 'smile'), 'TỐI THỨ TƯ · NHÀ BÁC HOÀ', ('BÁC HOÀ HỎI: VƯỜN CỦA MẸ', 'CÓ BỊ LẤY ĐỔI ĐƯỜNG KHÔNG?'),
    ("Bác Hoà lục tủ lấy cuốn sổ đỏ, đeo kính đọc từng dòng chữ nhỏ. Bác hỏi con gái: vườn của mẹ có bị lấy đổi đường không, mà lấy thì đền bao nhiêu? "
     "Vy, ba mươi tư tuổi, nhân viên văn phòng, lại nghĩ ngược: đường xong thì đất lên giá, hay mẹ để con vay ngân hàng xây phòng trọ. "
     "Bác kể chiều nay qua công trường ở nút giao, thấy dựng một tấm biển to. Vy đọc lại tin cậu Tâm, dừng ở cụm Vành đai bốn phẩy năm.")),
 dict(k='bars', anh=HN, cap=('CÙNG 11 THÁNG 2026', 'CHI ĐẦU TƯ TĂNG, TIỀN ĐẤT GIẢM'), cols=CR, moc=True,
      top='11 THÁNG 2026 SO CÙNG KỲ, % · CHI ĐT: CỤC THỐNG KÊ (TTTCTT 4/12) · TIỀN ĐẤT: BỘ TÀI CHÍNH (VIETNAMPLUS 2/12)',
      bars=[('Chi đầu tư', 46.5, G_, 'TĂNG 46,5%'), ('Tiền sử dụng đất', 0.3, R_, 'GIẢM 0,3%')],
      say=("Mười một tháng năm nay, tiền ngân sách chi cho đầu tư phát triển, tức tiền xây đường, cầu, trường, tăng bốn mươi sáu phẩy năm phần trăm so với cùng kỳ. "
           "Còn tiền sử dụng đất, tức tiền người dùng đất nộp Nhà nước, lại giảm nhẹ. Vậy đường lấy tiền đâu?")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng chữ nhỏ trên sổ đỏ', V_), ('2. Cụm "Vành đai 4,5" trong tin', V_), ('3. Tấm biển ở công trường', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, dòng chữ nhỏ bác Hoà đọc trên sổ đỏ. "
           "Hai, cụm Vành đai bốn phẩy năm trong tin cậu Tâm gửi. Ba, tấm biển to ở công trường nút giao.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Shark Phú nói đúng ở đâu?', cap=('DỰ TOÁN 2027 ĐÃ THÔNG QUA', 'TREND 43% LÀ ĐÚNG'), cols=CC, moc=True, giay=dict(
        tieu_de='DỰ TOÁN NGÂN SÁCH NĂM 2027', so='Quốc hội thông qua 9/11/2026, theo Thời báo Tài chính VN và Báo Văn hóa 9/11/2026', dau='TIN THẬT', dieu=[
        ('Tổng chi', '4.073.935 TỶ ĐỒNG'), ('Chi đầu tư phát triển', '1.755.679 TỶ · KHOẢNG 43%'), ('Bội chi (chi nhiều hơn thu)', '739.597 TỶ · 4,5% GDP')]),
      say=("Tuần này mạng lan câu: Việt Nam dồn bốn mươi ba phần trăm ngân sách năm sau cho đầu tư phát triển. Em mở dự toán, tức bản kế hoạch thu chi năm sau mà Quốc hội đã thông qua. "
           "Đúng: cứ một trăm đồng định chi, khoảng bốn mươi ba đồng để xây đường, cầu, trường.")),
 dict(k='bars', anh=HN, cap=('43% LÀ KẾ HOẠCH', 'CHI THẬT 11 THÁNG: 34,7%'), cols=CC, moc=True,
      top='CHI ĐẦU TƯ PHÁT TRIỂN TRONG TỔNG CHI, % · BÁO VĂN HÓA 9/11/2026 · TTTCTT 4/12/2026 (EM TỰ TÍNH LẠI 810,3/2.337,9) · 2027 EM TỰ TÍNH',
      bars=[('Dự toán 2026', 35.5, X_, '35,5%'), ('Đã chi 11T/2026', 34.7, G_, '34,7%'), ('Dự toán 2027', 43.1, V_, '43,1%')],
      say=("Nhưng bốn mươi ba là kế hoạch. Kế hoạch năm nay là ba mươi lăm phẩy năm phần trăm; mười một tháng đã chi thật khoảng ba mươi lăm phần trăm, và còn một tháng nữa mới hết năm. "
           "Năm sau tiền cho công trình nhiều hơn hẳn, nên câu hỏi lấy tiền đâu của Shark Phú là đúng lúc.")),
 dict(k='giay', cap=('TIỀN TỪ ĐẤT', 'LÀ NGUỒN LỚN THẬT'), cols=CC, moc=True, giay=dict(
        tieu_de='THU TỪ ĐẤT TRONG NGÂN SÁCH', so='Cục Thống kê, theo VnEconomy 5/1/2026 · Bộ Tài chính, theo VietnamPlus 2/12/2026', dau='TIN THẬT', dieu=[
        ('Năm 2025 (năm ngoái): thu từ nhà, đất', '196,4% DỰ TOÁN'), ('11 tháng 2026: riêng tiền sử dụng đất', 'KHOẢNG 19% THU NỘI ĐỊA')]),
      say=("Đất đúng là nguồn lớn. Năm ngoái, thu từ nhà, đất gần gấp đôi dự toán. "
           "Mười một tháng năm nay, riêng tiền sử dụng đất chiếm khoảng mười chín phần trăm thu nội địa, tức tiền thu trong nước, trừ dầu thô và thuế xuất nhập khẩu. "
           "Ngay trước clip, theo bản ghi lời, ông nói thu ngân sách hai năm nay mới tăng đột biến, và hỏi phần tăng ấy có lâu dài không. Số năm ngoái ủng hộ ý ấy.")),
 dict(k='giay', cap=('ĐỔI ĐẤT LẤY ĐƯỜNG', 'ĐÃ CÓ LUẬT CHO LÀM LẠI'), cols=CC, moc=True, giay=dict(
        tieu_de='HỢP ĐỒNG BT ĐANG CÓ HIỆU LỰC', so='Người Quan Sát 11/9/2025 · Báo Đấu thầu 3/10 và 19/10/2026 · Thời báo Tài chính VN 11/5/2026', dau='TIN THẬT', dieu=[
        ('Luật 90/2025/QH15, hiệu lực 1/7/2025', 'BT TRẢ BẰNG TIỀN HOẶC ĐẤT'), ('Nghị định 377/2026, hiệu lực 1/10/2026', 'GIÁ ĐẤT THEO BẢNG GIÁ, HỆ SỐ'),
        ('Ví dụ: trục Quốc lộ 1A, Hà Nội', 'BT TRẢ BẰNG QUỸ ĐẤT')]),
      say=("Đổi đất lấy hạ tầng cũng đang có hiệu lực. Luật sửa đổi năm hai nghìn không trăm hai mươi lăm cho làm lại hợp đồng BT, trả bằng tiền hoặc bằng quỹ đất, tức những khu đất Nhà nước dành ra để trả. "
           "Nghị định ba trăm bảy mươi bảy, sửa nghị định cũ về BT, từ tháng mười tính giá khu đất theo bảng giá đất. "
           "Ví dụ: tháng năm, Hà Nội duyệt trục Quốc lộ 1A theo hợp đồng BT, trả bằng quỹ đất.")),
 D3('cf', (TU, 'noi', 'smile'), (HOA, 'noi', 'worried'), 'SÁNG THỨ NĂM · QUÁN NƯỚC GẦN NÚT GIAO', ('"ĐỔI ĐẤT LẤY ĐƯỜNG', 'NGÀY TRƯỚC CŨNG LÀM RỒI"'),
    ("Sáng thứ Năm, bác Hoà ra quán nước đầu xóm, kể với ông Tư, hàng xóm bảy mươi tuổi. Ông Tư bảo: đổi đất lấy đường à, ngày trước làm rồi, rồi dừng mấy năm vì kiểm toán ra nhiều chuyện. "
     "Bác Hoà hỏi: thế lần này có khác không ông? Ông Tư bảo ông không biết số, chỉ biết giữ sổ đỏ thì phải đọc cho kỹ.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Lần trước: hợp đồng BT trước năm 2021', cap=('LẦN TRƯỚC: 29 DỰ ÁN BT', 'KIẾN NGHỊ XỬ LÝ 5.228 TỶ'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · KIỂM TOÁN DỰ ÁN BT 2020', so='Kiểm toán Nhà nước, theo Báo Đấu thầu 21/5/2020 · Người Quan Sát 11/9/2025', dau='LẦN TRƯỚC', dieu=[
        ('Số dự án BT được kiểm toán', '29 DỰ ÁN'), ('Kiến nghị xử lý tài chính', '5.228 TỶ ĐỒNG'), ('Kiểm toán nêu', 'HẦU HẾT CHỈ ĐỊNH NHÀ ĐẦU TƯ'), ('Từ năm 2021', 'HỢP ĐỒNG BT BỊ BỎ')]),
      say=("Tháng năm của năm hai nghìn không trăm hai mươi, Kiểm toán Nhà nước công bố kết quả soát hai mươi chín dự án BT, kiến nghị xử lý hơn năm nghìn hai trăm tỷ đồng. "
           "Hầu hết dự án chỉ định nhà đầu tư, có nơi duyệt giá đất tạm tính vượt giá trị công trình. Từ năm hai nghìn không trăm hai mươi mốt, hợp đồng BT bị bỏ.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: trả công trình bằng đất', V_), ('Giống: giá đất định trước', V_), ('Khác: bảng giá đất ra hằng năm', G_), ('Khác: chậm giao, NN trả thêm', V_)],
      say=("Hai điểm giống: công trình vẫn trả bằng đất, và giá khu đất vẫn định trước khi giao. "
           "Hai điểm khác. Một, theo Luật Đất đai mới, bảng giá đất nay ra hằng năm, trước kia một bảng dùng nhiều năm liền. "
           "Hai, nghị định năm nay ghi: Nhà nước chậm giao đất thì trả thêm cho nhà đầu tư một khoản theo lãi suất ngân hàng. Chậm thì ngân sách tốn thêm.")),
 D3('nh', (VY, 'noi', 'smile'), None, 'CHIỀU THỨ NĂM · QUẦY TƯ VẤN VAY', ('"CHO EM VAY THẾ CHẤP', 'MẢNH VƯỜN CỦA MẸ"'),
    ("Chiều thứ Năm, Vy ghé một ngân hàng gần cơ quan, hỏi vay thế chấp mảnh vườn của mẹ để xây phòng trọ. "
     "Cô nhân viên dặn Vy mang sổ đỏ để xem mục đích sử dụng đất, và xin thông tin quy hoạch ở xã, xem đất có trong diện thu hồi không. "
     "Ngân hàng tự thẩm định, tức tự định giá mảnh đất, rồi mới nói vay được bao nhiêu."), nv=True),
 dict(k='chat', cap=('"MẸ CHỤP SỔ ĐỎ', 'GỬI CON NGAY NHÉ"'), cols=CC, moc=True, chat=dict(ten='Mẹ', tv='Đang hoạt động', gio='16:20', mau=G_, msgs=[
        ('me', 'Ngân hàng hỏi sổ ghi mục đích gì, mẹ chụp gửi con nhé'),
        ('Mẹ', '[Ảnh] Mẹ chụp rồi, chữ nhỏ quá mẹ đọc không rõ'),
        ('me', 'Con xem rồi, mai con hỏi anh Huy')]),
      say=("Vy nhắn mẹ chụp sổ đỏ. Bác Hoà gửi ảnh: chữ nhỏ quá mẹ đọc không rõ. Vy nhắn: mai con hỏi anh Huy.")),
 dict(k='giay', cap=('CHỖ SỐ LIỆU', 'CHƯA ĐỦ ĐỂ KẾT LUẬN'), cols=CC, moc=True, giay=dict(
        tieu_de='EM CHƯA KẾT LUẬN ĐƯỢC', so='Em đối chiếu các bảng số công khai', dau='CHƯA ĐỦ', dieu=[
        ('Bao nhiêu công trình trả bằng đất', 'CHƯA CÓ SỐ CÔNG BỐ'), ('Đầu tư năm 2027 trả bằng đất bao nhiêu', 'DỰ TOÁN KHÔNG TÁCH'), ('Số 11 tháng 2026', 'SỐ ƯỚC, CUỐI NĂM CHỐT')]),
      say=("Chỗ chưa đủ dữ liệu: em chưa thấy bảng số công khai nào đếm bao nhiêu công trình trả bằng đất. "
           "Dự toán năm sau cũng không tách phần đầu tư trả bằng đất. Số mười một tháng là số ước, tức số tạm. "
           "Ngay sau clip, ông nhắc doanh nghiệp cẩn thận với công trình nguồn tiền không rõ; lời nhắc ấy không có số để chấm.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'worried'), 'CHIỀU THỨ SÁU · VĂN PHÒNG', ('"VƯỜN CỦA MẸ EM', 'CÓ BỊ LẤY ĐỔI ĐƯỜNG KHÔNG?"'),
    ("Chiều thứ Sáu, Vy ghé văn phòng em, mang ảnh sổ đỏ và tin nhắn của cậu Tâm. Vy hỏi lại đúng câu của mẹ. "
     "Em bảo Vy cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG CHỮ TRÊN SỔ ĐỎ', ('CHI TIẾT 1: SỔ GHI', '"ĐẤT TRỒNG CÂY LÂU NĂM"'),
    ("Chi tiết một, dòng chữ nhỏ trên sổ đỏ: mục đích sử dụng, đất trồng cây lâu năm. Tức là đất nông nghiệp, không phải đất ở. "
     "Vy mong đường làm xong đất lên giá, nhưng bảng giá của Nhà nước tính hai loại đất này khác hẳn."), nguoc=True),
 dict(k='giay', cap=('BẢNG GIÁ ĐẤT HÀ NỘI 2026', 'ĐẤT Ở KHÁC ĐẤT VƯỜN'), cols=CC, moc=True, giay=dict(
        tieu_de='BẢNG GIÁ ĐẤT HÀ NỘI TỪ 1/1/2026', so='NQ 52/2025/NQ-HĐND · Báo Văn hóa, VnBusiness 27/11/2025 · VnEconomy 8/1/2026', dau='TIN THẬT', dieu=[
        ('Đất ở vị trí 1, khu vực 9 (có An Khánh)', 'TĂNG KHOẢNG 26%'), ('Đất nông nghiệp các xã Hoài Đức cũ', 'GIỮ MỨC SAU SÁP NHẬP'), ('Hệ số tính bồi thường khi thu hồi', 'K = 1')]),
      say=("Bảng giá đất Hà Nội năm nay: đất ở mặt đường khu vực có An Khánh tăng khoảng hai mươi sáu phần trăm, còn đất nông nghiệp các xã Hoài Đức cũ giữ mức cũ. "
           "Nếu bị thu hồi, bồi thường tính theo bảng giá nhân hệ số, Hà Nội để hệ số bằng một; chưa sát giá thị trường thì xã có thể định giá lại.")),
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'worried'), 'CHI TIẾT 2 · CỤM "VÀNH ĐAI 4,5"', ('CHI TIẾT 2: "VÀNH ĐAI 4,5"', 'LÀ MỘT TUYẾN KHÁC'),
    ("Chi tiết hai, cụm Vành đai bốn phẩy năm trong tin cậu Tâm. Đó là một tuyến khác, không phải Vành đai 4 chạy cạnh vườn bác. "
     "Báo gọi nó là trục kinh tế Bắc Nam.")),
 dict(k='giay', cap=('VÀNH ĐAI 4,5: MỚI Ở BƯỚC', 'HOÀN THIỆN HỒ SƠ CHỦ TRƯƠNG'), cols=CC, moc=True, giay=dict(
        tieu_de='TRỤC KINH TẾ BẮC – NAM (VÀNH ĐAI 4,5)', so='VietnamPlus 3/12/2026', dau='TIN THẬT', dieu=[
        ('Đoạn làm theo BT', 'QL32 ĐẾN PHÁP VÂN – CẦU GIẼ'), ('Chiều dài, vốn dự kiến', 'KHOẢNG 63 KM · 60.000 TỶ'), ('Quỹ đất thanh toán', 'ĐANG NGHIÊN CỨU')]),
      say=("Theo bài báo, đoạn BT dài khoảng sáu mươi ba cây số, vốn khoảng sáu mươi nghìn tỷ đồng. "
           "Thành phố mới giao lập hồ sơ chủ trương, tức hồ sơ xin quyết có làm dự án hay không; quỹ đất trả nhà đầu tư còn đang nghiên cứu, chưa nêu khu nào. Em không đoán.")),
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'relief'), 'CHI TIẾT 3 · TẤM BIỂN Ở CÔNG TRƯỜNG', ('CHI TIẾT 3: TẤM BIỂN', 'VÀNH ĐAI 4 LÀM BẰNG TIỀN GÌ?'),
    ("Chi tiết ba, tấm biển ở công trường nút giao Vành đai 4 với Đại lộ Thăng Long, ngay xã An Khánh. Biển ghi tên dự án Vành đai 4. "
     "Vậy chính con đường cạnh vườn bác được làm bằng tiền gì?"), nguoc=True),
 dict(k='bars', anh=HN, cap=('VÀNH ĐAI 4: GẦN 66% NGÂN SÁCH', 'SỐ DUYỆT 2022, SAU CÓ ĐIỀU CHỈNH'), cols=CC, moc=True,
      top='VỐN VÀNH ĐAI 4 VÙNG THỦ ĐÔ, SỐ DUYỆT 2022, SAU CÓ ĐIỀU CHỈNH, TỶ ĐỒNG · THỜI BÁO TÀI CHÍNH VN 16/6/2022 · VNECONOMY 4/10/2024 · CỘNG NGÂN SÁCH: EM TỰ TÍNH',
      bars=[('Ngân sách', 56366, G_, '56.366'), ('Nhà đầu tư PPP', 29447, X_, '29.447')],
      say=("Theo số duyệt năm hai nghìn không trăm hai mươi hai, Vành đai 4 có vốn sơ bộ hơn tám mươi lăm nghìn tỷ; sau đó có điều chỉnh. Em cộng lại: gần sáu mươi sáu phần trăm là tiền ngân sách. "
           "Phần còn lại là vốn nhà đầu tư theo hình thức PPP, tức Nhà nước và tư nhân cùng góp vốn; nhà đầu tư thu hồi dần trong hai mươi mốt năm, không phải đổi đất.")),
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA BÁC HOÀ', ('CHƯA THẤY VĂN BẢN NÀO', 'LẤY VƯỜN BÁC ĐỔI ĐƯỜNG'),
    ("Vậy câu hỏi của bác Hoà, em trả lời thẳng. Em chưa thấy văn bản công khai nào đưa vườn ven Vành đai 4 ở An Khánh vào quỹ đất trả cho dự án BT. "
     "Nếu sau này có thu hồi, bác được báo trước và bồi thường theo bảng giá đất nông nghiệp năm ấy nhân hệ số, chứ không theo giá đất ở mặt đường. "
     "Riêng con đường cạnh vườn bác thì không làm theo kiểu đổi đất. Còn chữ đa phần ông nói về cả nước, em chưa đủ số để chấm."), nguoc=True),
 dict(k='bars', anh=HN, cap=('TIỀN ĐẤT HÀ NỘI', 'THÔI TĂNG VỌT'), cols=CR, moc=True,
      top='TIỀN SỬ DỤNG ĐẤT HÀ NỘI, SO CÙNG KỲ · NGƯỜI QUAN SÁT 11/12/2025 · VIETNAMPLUS 1/12/2026',
      bars=[('11 tháng 2025', 200, V_, 'GẤP 3 CÙNG KỲ'), ('11 tháng 2026', 1.8, R_, 'TĂNG 1,8%')],
      say=("Còn ngân sách dựa vào tiền đất thì sao? Ở Hà Nội, mười một tháng năm ngoái tiền sử dụng đất gấp ba cùng kỳ; năm nay chỉ tăng một phẩy tám phần trăm. "
           "Điều này nghĩa là gì với túi tiền anh chị? Tiền đất đã thôi tăng vọt, đúng điều ông lo, còn chi công trình năm sau lớn hơn hẳn. Phần chênh lấy từ đâu, báo cáo chưa tách, em không đoán.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho nhà bác Hoà', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO MẢNH VƯỜN BÁC HOÀ'), cols=CC, moc=True,
      cards=[('HỎI XÃ', 'Xin thông tin quy hoạch', 'mang sổ đỏ, hỏi bằng giấy'), ('CHƯA VAY', 'Chưa thế chấp xây trọ', 'chờ rõ quy hoạch đã'), ('GIỮ GIẤY', 'Giữ sổ đỏ, biên lai thuế', 'cần khi có bồi thường')],
      say=("Nhà bác Hoà có ba con đường. Một, lên xã hỏi quy hoạch mảnh vườn, bằng giấy. "
           "Hai, chưa vay thế chấp xây trọ khi chưa rõ quy hoạch. Ba, giữ kỹ sổ đỏ và biên lai thuế đất, cần khi có bồi thường.")),
 dict(k='call', cap=('"BÁC MANG SỔ LÊN', 'LÀM PHIẾU HỎI QUY HOẠCH"'), cols=CC, moc=True, call=dict(ten='Bộ phận một cửa xã', phu='Gọi lúc 08:10 sáng thứ Bảy', mau=G_, loi=[
        'Bác mang sổ đỏ lên xã', 'Làm phiếu hỏi thông tin quy hoạch', 'Có trả lời bằng văn bản']),
      say=("Sáng thứ Bảy, bác Hoà gọi bộ phận một cửa của xã. Cán bộ dặn mang sổ đỏ lên, làm phiếu hỏi quy hoạch.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'ĐẤT NHÀ MÌNH Ở BƯỚC NÀO?'), cols=CC, moc=True,
      items=[('A. Ngoài quy hoạch thu hồi', G_), ('B. Có quy hoạch, chưa thông báo', V_), ('C. Đã có thông báo thu hồi', R_)],
      say=("Phép thử cho nhà mình. Anh chị đọc sổ đỏ, rồi tra quy hoạch ở xã, phường. "
           "A, ngoài quy hoạch thu hồi. B, có trong quy hoạch, chưa có thông báo. C, đã có thông báo thu hồi. Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN ĐẦU 2027'), cols=CC, moc=True,
      items=[('Thu tiền sử dụng đất cả năm', V_), ('Hồ sơ Vành đai 4,5 và quỹ đất', V_), ('Bảng giá đất Hà Nội năm 2027', V_)],
      say=("Ba điều nên theo dõi. Một, số thu tiền sử dụng đất cả năm. "
           "Hai, danh mục quỹ đất của tuyến Vành đai bốn phẩy năm. Thứ ba, bảng giá đất Hà Nội năm hai nghìn không trăm hai mươi bảy.")),
 D3('cf', (HOA, 'dienthoai', 'relief'), (TU, 'noi', 'smile'), 'KẾT · QUÁN NƯỚC GẦN NÚT GIAO', ('ĐỌC SỔ ĐỎ TRƯỚC', 'RỒI HẴNG TIN NHÓM'),
    ("Trưa thứ Bảy, bác Hoà ngồi lại quán nước, khoe ông Tư tờ phiếu hẹn của xã. Bác nhắn vào nhóm: Vành đai bốn phẩy năm là đường khác nhé cậu Tâm, vườn chị là đất trồng cây, chị đã lên xã làm phiếu hỏi rồi. "
     "Ông Tư cười, bảo: thế là đọc sổ đỏ trước, rồi hẵng tin nhóm."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'ĐẤT NHÀ MÌNH Ở BƯỚC NÀO'), cols=CC,
      say=("Bình luận một chữ nhé: đất nhà anh chị đang ở bước nào? A, ngoài quy hoạch thu hồi, B, có quy hoạch, chưa thông báo, hay C, đã có thông báo thu hồi?")),
]
for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Shark Phú Hỏi Tiền Đâu? Chi Đầu Tư +46,5%, Tiền Đất -0,3%'
MT = ("Shark Phú nói tại Diễn đàn Kinh tế tư nhân Việt Nam 2026 (khu vực miền Bắc, Hà Nội 2/10/2026): \"Mà nếu ai để ý kỹ thì đa phần là đổi đất lấy hạ tầng.\" "
      "Em kiểm câu này bằng số chính thức: 11 tháng 2026 chi đầu tư phát triển tăng 46,5%, còn tiền sử dụng đất giảm 0,3% so với cùng kỳ. Dự toán 2027 dành khoảng 43% tổng chi cho đầu tư phát triển – đúng hay không, và đổi đất lấy hạ tầng chạm gì tới mảnh vườn cạnh Vành đai 4? "
      "Câu chuyện bác Hoà và con gái Vy; ba chi tiết, một lần trước (hợp đồng BT trước 2021) và một phép thử 5 phút.\n\n"
      "Trích lời: Shark Phú – Diễn đàn Kinh tế tư nhân Việt Nam 2026, Hà Nội 2/10/2026 (khoảng phút 05:57–06:01 phiên thảo luận). Kênh nghe lại nguyên văn từ clip, chỉ trích 1 câu, không dùng hình ảnh của ông. "
      "Câu hỏi tiền cho các công trình rất lớn lấy từ đâu (ngay trước câu trích, có chữ nghe chưa rõ), ý về thu ngân sách hai năm nay tăng đột biến (trước clip) và lời nhắc doanh nghiệp cẩn thận với công trình nguồn tiền không rõ (sau clip) là tóm ý theo bản ghi lời của phiên, không trích nguyên văn.\n\n"
      "Nguồn số liệu:\n"
      "• Thời báo Tài chính Việt Nam và Báo Văn hóa 9/11/2026: Quốc hội thông qua dự toán NSNN 2027 – tổng chi 4.073.935 tỷ đồng; chi đầu tư phát triển 1.755.679 tỷ (khoảng 43% tổng chi; dự toán 2026 là 35,5%); bội chi 739.597 tỷ (4,5% GDP)\n"
      "• Thị trường Tài chính Tiền tệ 4/12/2026 (Cục Thống kê, Bộ Tài chính): 11 tháng 2026 chi đầu tư phát triển 810.300 tỷ đồng, 72,3% dự toán, 34,7% tổng chi (em tính lại 810,3 / 2.337,9 nghìn tỷ ≈ 34,7%), tăng 46,5% so với cùng kỳ\n"
      "• VietnamPlus 2/12/2026: 11 tháng 2026 thu nội địa 2.303,9 nghìn tỷ đồng; tiền sử dụng đất chiếm khoảng 19% thu nội địa, ước đạt 92,8% dự toán, giảm 0,3% so với cùng kỳ\n"
      "• VnEconomy 5/1/2026 (Cục Thống kê): năm 2025 thu từ nhà, đất ước 575,5 nghìn tỷ đồng, bằng 196,4% dự toán\n"
      "• VietnamPlus 1/12/2026: Hà Nội 11 tháng 2026 thu tiền sử dụng đất gần 107.241 tỷ đồng, tăng 1,8% so với cùng kỳ. Người Quan Sát 11/12/2025: Hà Nội 11 tháng 2025 hơn 105.000 tỷ, gấp 3 cùng kỳ\n"
      "• Người Quan Sát 11/9/2025: Luật 90/2025/QH15 (hiệu lực 1/7/2025) bổ sung lại hợp đồng BT (thanh toán bằng tiền, quỹ đất hoặc không yêu cầu thanh toán); BT bị bãi bỏ từ năm 2021\n"
      "• Báo Đấu thầu 3/10 và 19/10/2026: Nghị định 377/2026/NĐ-CP (hiệu lực 1/10/2026) sửa Nghị định 257/2025/NĐ-CP về dự án BT – giá trị quỹ đất căn cứ bảng giá đất và hệ số điều chỉnh; Nhà nước chậm giao đất thì nhà đầu tư được trả thêm khoản tính theo lãi suất\n"
      "• Thời báo Tài chính Việt Nam 11/5/2026: HĐND Hà Nội duyệt trục không gian Quốc lộ 1A theo hợp đồng BT thanh toán bằng quỹ đất\n"
      "• VietnamPlus 3/12/2026: trục kinh tế Bắc–Nam (Vành đai 4,5) đoạn QL32 – cao tốc Pháp Vân–Cầu Giẽ khoảng 63 km, khoảng 60.000 tỷ đồng, theo BT; quỹ đất thanh toán đang nghiên cứu\n"
      "• Thời báo Tài chính Việt Nam 16/6/2022: Vành đai 4 Vùng Thủ đô sơ bộ 85.813 tỷ đồng (số duyệt 2022) – ngân sách 41.860 tỷ (2021–2025) và 14.506 tỷ (2026–2030), vốn nhà đầu tư PPP 29.447 tỷ. VnEconomy 4/10/2024: đề xuất điều chỉnh, tổng mức giảm khoảng 2.129 tỷ (phần PPP giảm 3.319 tỷ) – số trong phim là số duyệt 2022\n"
      "• CafeF 15/12/2026: công trường nút giao Vành đai 4 – Đại lộ Thăng Long tại xã Sơn Đồng và xã An Khánh. Nghị quyết 1656/NQ-UBTVQH15 (16/6/2025): xã An Khánh mới lập từ toàn bộ xã Đông La và phần còn lại của các xã An Khánh, La Phù, Song Phương, Vân Côn, An Thượng (huyện Hoài Đức cũ) và phường Dương Nội\n"
      "• Báo Văn hóa và VnBusiness 27/11/2025: bảng giá đất Hà Nội áp dụng từ 1/1/2026, đất ở vị trí 1 khu vực 9 tăng khoảng 26%, đất nông nghiệp các xã Hoài Đức cũ giữ mức sau sáp nhập. "
      "VnEconomy 8/1/2026: Nghị quyết 52/2025/NQ-HĐND, hệ số K = 1 làm căn cứ tính bồi thường khi thu hồi đất\n"
      "• Lần trước: Báo Đấu thầu 21/5/2020 (Kiểm toán Nhà nước): kiểm toán 29 dự án BT, kiến nghị xử lý 5.228 tỷ đồng; hầu hết chỉ định nhà đầu tư; có dự án duyệt diện tích, giá đất tạm tính vượt giá trị dự án. "
      "Luật Đất đai 2024: bảng giá đất áp dụng từ 1/1 hằng năm\n"
      "• Em tự tính: 1.755.679 / 4.073.935 ≈ 43,1%; ngân sách cho Vành đai 4 = 41.860 + 14.506 = 56.366 tỷ ≈ 65,7% tổng vốn sơ bộ (khoảng 2/3). "
      "Mảnh vườn 300 m², sổ đỏ ghi đất trồng cây lâu năm của nhà bác Hoà là ví dụ giả định. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Tin vĩ mô, ngân sách, đất đai cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Shark Phú', ngay='2026-12-20', gio_goi_y='20:00', gio='20:00', nhac='lofi',
    nguon_loi='Shark Phú – Diễn đàn Kinh tế tư nhân Việt Nam 2026, khu vực miền Bắc, Hà Nội 2/10/2026 (clip c2_doidat, gốc 05:51–06:07; trích nguyên văn 05:57–06:01)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Shark Phú', 'Shark Phú đổi đất lấy hạ tầng', 'đổi đất lấy hạ tầng', 'hợp đồng BT', 'dự toán ngân sách 2027', 'chi đầu tư phát triển 43%', 'tiền sử dụng đất 2026', 'Vành đai 4 Hà Nội', 'Vành đai 4,5', 'bảng giá đất Hà Nội 2026', 'bồi thường thu hồi đất', 'chứng khoán Huy Nguyễn'],
    bia_hook=['CHI XÂY +46,5%', 'ĐẤT NỘP -0,3%'], badge='CÙNG 11 THÁNG 2026', bia_anh=HN,
    bia_hook_b=['ĐỔI ĐẤT', 'LẤY ĐƯỜNG?'], badge_b='SHARK PHÚ NÓI ĐÚNG?',
    bia_hook_c=['VƯỜN CẠNH', 'VÀNH ĐAI 4???'], badge_c='CÓ BỊ LẤY ĐẤT KHÔNG',
    reel_hook='SHARK PHÚ: ĐA PHẦN LÀ|ĐỔI ĐẤT LẤY HẠ TẦNG???',
    fb_post=("Shark Phú (Diễn đàn Kinh tế tư nhân VN 2026, Hà Nội 2/10): \"Mà nếu ai để ý kỹ thì đa phần là đổi đất lấy hạ tầng.\"\n"
             "👉 11 tháng 2026: chi đầu tư phát triển +46,5%, tiền sử dụng đất giảm 0,3% (Bộ Tài chính)\n👉 Dự toán 2027: khoảng 43% tổng chi cho đầu tư phát triển – đúng, nhưng là kế hoạch\n"
             "Nhà có vườn cạnh đường vành đai: có bị lấy đổi đường không, đền thế nào?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – loạt Shark Phú #2: ĐỔI ĐẤT LẤY HẠ TẦNG (NV1 19/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ntp = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ntp, len(S)))
    from collections import defaultdict
    bc = defaultdict(int)
    for c in S:
        if c['k'] == '3d': bc[c['set']] += len(c['say'].split())
    print('bối cảnh 3D:', {k: '%.1f%%' % (100 * v / t3) for k, v in bc.items()}, '| số bối cảnh', len(bc))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
