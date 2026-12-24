# -*- coding: utf-8 -*-
# NV1 25/12/2026 – VIDEO DÀI kênh chính "Chứng chỉ tiền gửi hay sổ tiết kiệm: 300 triệu để đâu?" (KEY CH3112CD, lô 20261225_0204, đăng thứ Năm 31/12/2026 17:00)
# Nguồn (đã mở trang 25/12/2026, đọc ngày đăng):
#  - Sài Gòn Giải Phóng 24/12/2026 17:10: tiết kiệm 1–3 tháng phổ biến 2,1–4,75%/năm, một số CCTG 6,5–9%/năm; CCTG một ngân hàng 7,8% (giữ 1–2 tháng), 8,4% (3–5 tháng), 8,8% (6 tháng), áp dụng 21–31/12/2026;
#    CCTG là giấy tờ có giá ngân hàng phát hành; tiết kiệm được rút trước hạn (thường hưởng lãi không kỳ hạn); nhiều CCTG không cho tất toán trước hạn, có thể chuyển nhượng hoặc làm tài sản bảo đảm để vay;
#    SSI Research: số dư CCTG 22 ngân hàng cuối 9/2026 vượt 1,55 triệu tỷ, tăng gần 69% so với cùng kỳ.
#  - Báo Hà Tĩnh 22/12/2026: cùng ngân hàng đó 8,8%/năm khi nắm giữ 6 tháng (21–31/12); bảng tiết kiệm trực tuyến 6 tháng: ngân hàng đó 6,05%, một ngân hàng nhà nước 6,6%; lãi không kỳ hạn 0,5%/năm trong ví dụ của báo.
#  - Báo Lâm Đồng 15/12/2026: CCTG kỳ hạn đúng 6 tháng của ngân hàng nhà nước đó tối đa 7,5%/năm (mua từ 100.000 đ); tiết kiệm trực tuyến 6 tháng 6,6%.
#  - Techcombank (trang blog của ngân hàng, "Chứng chỉ tiền gửi có được rút trước hạn không"): loại CCTG ấy kỳ hạn gốc 48 tháng; muốn lấy tiền sớm thì bán/chuyển nhượng, lợi suất phụ thuộc thoả thuận với bên mua.
#  - Thông tư 02/2025/TT-NHNN (LuatVietnam, toàn văn; hiệu lực 16/6/2025): Điều 14 khoản 3 – thanh toán trước hạn do tổ chức phát hành quy định; CCTG được làm tài sản bảo đảm, chuyển quyền sở hữu; mệnh giá từ 100.000 đ.
#  - Luật Bảo hiểm tiền gửi 111/2025/QH15 (Thư viện Pháp luật; hiệu lực 1/5/2026): Điều 17 – tiền gửi VND của cá nhân, gồm tiết kiệm, chứng chỉ tiền gửi…; Điều 18 – không bảo hiểm tiền mua giấy tờ có giá vô danh; Điều 24 – trả trong tối đa 45 ngày; Điều 25 – phần vượt hạn mức giải quyết khi xử lý tài sản của tổ chức nhận tiền gửi.
#  - VnBusiness (tọa đàm 3/12/2026, lời đại diện Bảo hiểm tiền gửi Việt Nam và NHNN): hạn mức từ 125 lên 350 triệu từ 13/7/2026, tính trên tổng gốc và lãi của một người tại một tổ chức; chia nhiều sổ, nhiều chi nhánh cùng ngân hàng không tăng hạn mức.
#  - Lần trước: VnEconomy 28/9/2024 (30.081 tỷ đồng, 35.824 người mua trái phiếu); VietNamNet 9/6/2024 (kết luận điều tra: khách được giới thiệu "một hình thức tiết kiệm linh hoạt, lãi suất cao") – đã mở ở ql_trai_phieu.py.
# Em tự tính (python): 300 triệu x 8,8%/2 = 13,2 triệu; x 6,05%/2 = 9,075 triệu; chênh 4,125 triệu (~690 nghìn/tháng). Kỳ hạn thật 6 tháng: x 7,5%/2 = 11,25; x 6,6%/2 = 9,9; chênh 1,35 triệu.
#   Rút 120 triệu sau 1 tháng, lãi không kỳ hạn 0,5%/năm: 120tr x 0,5%/12 = 50.000 đ; nếu 120 triệu ấy giữ đủ 6 tháng ở 6,05%: 3,63 triệu.
#   Cộng một ngân hàng nhà nước: 300 x (1+7,5%/2) + 50 x (1+6,6%/2) = 311,25 + 51,65 = 362,9 triệu > 350, vượt 12,9 triệu.
# Mốc truyện: thứ Sáu 25/12 -> thứ Bảy 26/12 (quán nước) -> thứ Hai 28/12 (sổ đến hạn, quầy ngân hàng) -> thứ Ba 29/12 (văn phòng) -> thứ Tư 30/12 (kết). Đăng 31/12.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261225_0204'
KEY = 'CH3112CD'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
PHOCO = 'File:Old Quarter street scene, Hanoi (9) (38441045676).jpg'
RAU = 'File:Hanoi - Vegetables for sale.jpg'
CHO = 'File:Saigon market vegetables.JPG'
RUONG = 'File:Rice paddy in Vietnam (39598961285).jpg'
SG = 'File:Saigon at Blue Hour.jpg'
CC_ = 'File:Hoang Mai apartment complexes in 2016.jpg'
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

MAN = 'me'; HIEU = 'thang'; BANHANG = 'linh'
S = [
 dict(k='noti', ch='Mở đầu', cap=('300 TRIỆU ĐẾN HẠN', '6,05% HAY 8,8%?'), cols=CR, noti=dict(gio='20:15', ngay='Thứ Sáu 25/12', items=[
        ('Nhắc lịch', 'Sổ tiết kiệm của mẹ', '300 triệu đến hạn thứ Hai 28/12', V_),
        ('Tin nhắn', 'Hiếu – con trai', 'Mẹ ơi, chỗ này 8,8% một năm, sao mẹ gửi 6,05%?', R_)]),
      say=("Sổ tiết kiệm nhà anh chị sắp đến hạn, anh chị định gửi tiếp hay chuyển sang chỗ lãi cao hơn? "
           "Tối thứ Sáu, cô Mận, năm mươi lăm tuổi, bán tạp hoá ở Vinh, Nghệ An, nhận tin nhắn của con trai tên Hiếu. "
           "Cùng một ngân hàng: sổ sáu tháng hơn sáu phần trăm, còn chứng chỉ tiền gửi tới tám phẩy tám phần trăm, mức ưu đãi chỉ tới hết ngày ba mươi mốt tháng Mười Hai.")),
 dict(k='giay', cap=('NGÂN HÀNG KHÁC', '7,5% VÀ 6,6%'), cols=CC, giay=dict(
        tieu_de='MỘT NGÂN HÀNG NHÀ NƯỚC · KỲ HẠN 6 THÁNG', so='Báo Lâm Đồng 15/12/2026 · gửi trực tuyến', dau='TIN THẬT', dieu=[
        ('Chứng chỉ tiền gửi', 'CAO NHẤT 7,5%/NĂM'), ('Sổ tiết kiệm', '6,6%/NĂM')]),
      say=("Ngân hàng khác thì bảy phẩy năm phần trăm và sáu phẩy sáu phần trăm. Cả hai nơi, chứng chỉ đều trả cao hơn sổ.")),
 D3('pk', (MAN, 'dienthoai', 'worried'), (HIEU, 'noi', 'smile'), 'TỐI THỨ SÁU · NHÀ CÔ MẬN, Ở VINH', ('"BA TRĂM TRIỆU NÀY', 'LÀ MƯỜI NĂM BÁN HÀNG"'),
    ("Cô Mận nhìn con số, mừng thì ít, lo thì nhiều. Ba trăm triệu là tiền mười năm bán từng gói mì, chai nước mắm. "
     "Cô hỏi con: cũng ngân hàng ấy, sao lại có hai giá? Bán hàng cả đời, cô biết món nào rẻ bất ngờ thì phải lật xem hạn dùng.")),
 dict(k='bignum', short=True, anh=SG, cap=('CHÊNH HƠN 4 TRIỆU', 'SAU 6 THÁNG'), cols=CR,
      value=4.1, fmt='{:.1f}', unit=' TRIỆU', top='300 TRIỆU, ĐỂ 6 THÁNG · 8,8% (CHỨNG CHỈ, 21–31/12/2026) VÀ 6,05% (SỔ TRỰC TUYẾN) · EM TÍNH',
      sub='13,2 triệu và 9,1 triệu tiền lãi · trước khi đọc điều kiện', col=G_,
      say=("Chênh nhau hơn bốn triệu đồng sau sáu tháng. Nhưng hai tờ giấy ấy không giống nhau, và chỗ khác thì không in to như con số lãi. "
           "Cuối phim có phép thử năm phút cho khoản tiền nhà anh chị.")),
 dict(k='checklist', anh=PHOCO, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng chữ nhỏ trong tấm ảnh', V_), ('2. Chuyến hàng Tết của cô Mận', V_), ('3. Tấm biển nhỏ ở quầy', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, dòng chữ nhỏ trong tấm ảnh Hiếu gửi. "
           "Hai, chuyến hàng Tết cô Mận đã đặt. Ba, tấm biển nhỏ treo ở quầy ngân hàng.")),
 # ---- Chương 1
 dict(k='text', ch='Chương 1 – Hai tờ giấy, hai mức lãi', anh=PHOCO, cap=('CHỨNG CHỈ TIỀN GỬI', 'GIẤY NGÂN HÀNG NỢ MÌNH'), cols=CC,
      say=("Chứng chỉ tiền gửi là tờ giấy ngân hàng phát hành, ghi rằng ngân hàng nợ mình bao nhiêu, lãi bao nhiêu, ngày nào trả. Nay nhiều nơi bán ngay trên điện thoại, không có tờ giấy cầm tay.")),
 dict(k='bars', anh=HN, cap=('CÙNG NGÂN HÀNG', 'HAI MỨC LÃI'), cols=CR, moc=True,
      top='LÃI MỘT NĂM · MỘT NGÂN HÀNG TƯ NHÂN · CHỨNG CHỈ: THEO QUẢNG CÁO, ƯU ĐÃI 21–31/12/2026 · SỔ: TRỰC TUYẾN 6 THÁNG, 22/12/2026',
      bars=[('Chứng chỉ', 8.8, G_, '8,8%'), ('Sổ tiết kiệm', 6.05, V_, '6,05%')],
      say=("Con số Hiếu gửi là thật, theo báo Hà Tĩnh ngày hai mươi hai tháng Mười Hai. Nhưng đó là mức ưu đãi, chỉ áp dụng tới hết ngày ba mươi mốt. Còn mức của sổ là mức gửi qua điện thoại, gửi tại quầy có thể khác.")),
 dict(k='bars', anh=HCM, cap=('Ở MỘT NGÂN HÀNG NHÀ NƯỚC', 'CHÊNH LỆCH NHỎ HƠN'), cols=CC, moc=True,
      top='LÃI MỘT NĂM · MỘT NGÂN HÀNG NHÀ NƯỚC · KỲ HẠN 6 THÁNG, CÙNG KÊNH TRỰC TUYẾN · BÁO LÂM ĐỒNG 15/12/2026',
      bars=[('Chứng chỉ', 7.5, G_, '7,5%'), ('Sổ tiết kiệm', 6.6, V_, '6,6%')],
      say=("Mỗi nơi chênh một kiểu. Ở một ngân hàng nhà nước, cũng sáu tháng, chứng chỉ cao nhất bảy phẩy năm phần trăm, sổ sáu phẩy sáu phần trăm. Với ba trăm triệu, chênh khoảng một triệu ba trăm năm mươi nghìn đồng.")),
 dict(k='giay', cap=('NGÂN HÀNG CẦN VỐN', 'NÊN MỜI RẤT NHIỀU'), cols=CC, moc=True, giay=dict(
        tieu_de='CHỨNG CHỈ TIỀN GỬI ĐANG NÓNG', so='SSI Research, 22 ngân hàng niêm yết · Sài Gòn Giải Phóng 24/12/2026', dau='TIN THẬT', dieu=[
        ('Số dư so với năm trước', 'TĂNG GẦN 69%'), ('Tính tới', 'CUỐI THÁNG 9/2026'), ('Lý do báo nêu', 'NHU CẦU VỐN CUỐI NĂM')]),
      say=("Vì sao lãi cao hơn? Cuối năm ngân hàng cần thêm vốn. Ở hai mươi hai ngân hàng được thống kê, số tiền để ở chứng chỉ tiền gửi tăng gần sáu mươi chín phần trăm so với cùng kỳ.")),
 dict(k='chat', cap=('TẤM ẢNH HIẾU GỬI', 'CÓ MỘT DÒNG RẤT NHỎ'), cols=CC, moc=True, chat=dict(ten='Hiếu – con trai', tv='Đang hoạt động', gio='20:32', mau=G_, msgs=[
        ('Hiếu', 'Con gửi mẹ ảnh chụp bảng lãi'),
        ('me', 'Dòng chữ nhỏ ở dưới ghi gì con?'),
        ('Hiếu', 'Con phóng to mà vẫn mờ mẹ ạ')]),
      say=("Hiếu gửi tấm ảnh chụp bảng lãi. Cô Mận đeo kính lão, nhìn xuống dòng chữ nhỏ dưới cùng, hỏi con ghi gì. Hiếu phóng to mà ảnh vẫn mờ.")),
 D3('cf', (BANHANG, 'noi', 'smile'), (MAN, 'noi', 'smile'), 'SÁNG THỨ BẢY · QUÁN NƯỚC ĐẦU CHỢ', ('"CHỊ GỬI HẾT ĐI', 'LÃI CAO THẾ CÒN GÌ!"'),
    ("Sáng thứ Bảy, ở quán nước đầu chợ, cô Thắm bán vải nghe xong thì vỗ tay: gửi hết đi, lãi cao thế còn gì! Cháu cô Thắm vừa mua một tờ, khoe trên điện thoại cả buổi. Cô Mận nhấp ngụm chè xanh, chưa nói gì.")),
 D3('cf', (BANHANG, 'noi', 'smile'), (MAN, 'dienthoai', 'worried'), 'SÁNG THỨ BẢY · QUÁN NƯỚC ĐẦU CHỢ', ('CUỘC GỌI TỪ ĐẠI LÝ', 'CHUYẾN HÀNG TẾT ĐÃ LÊN LỊCH'),
    ("Điện thoại reo. Đại lý bánh kẹo báo: chuyến hàng Tết của cô đã lên lịch, cuối tháng Một xe về tới Vinh. "
     "Cô Mận ghi vào cuốn sổ bán hàng, khoanh tròn hai chữ cuối tháng."), nguoc=True),
 dict(k='giay', cap=('CUỐN SỔ BÁN HÀNG', 'CHUYẾN HÀNG TẾT'), cols=CC, giay=dict(
        tieu_de='HÀNG TẾT ĐÃ ĐẶT · CỬA HÀNG CÔ MẬN', so='Sổ bán hàng, ghi thứ Bảy 26/12', dau='SỔ TAY', dieu=[
        ('Bánh kẹo, mứt, nước ngọt', 'ĐÃ ĐẶT ĐỦ'), ('Xe về tới Vinh', 'CUỐI THÁNG 1/2027')]),
      say=("Trong sổ, chuyến hàng Tết chiếm trọn một trang. Năm nào cô cũng nhập một chuyến lớn như thế, rồi bán tới tận chiều ba mươi Tết.")),
 dict(k='text', anh=RAU, cap=('CÙNG MỘT KHOẢN TIỀN', 'MỖI NGƯỜI KHUYÊN MỘT KIỂU'), cols=CC,
      say=("Con trai thì bảo lãi cao. Bà hàng vải thì bảo gửi hết. Còn cô Mận chỉ hỏi một câu rất thật: tiền này có mất được không?")),
 D3('nh', (MAN, 'noi', 'worried'), (HIEU, 'noi', 'smile'), 'SÁNG THỨ HAI · QUẦY NGÂN HÀNG', ('"SỔ CỦA CÔ ĐẾN HẠN RỒI', 'CÔ MUỐN GỬI TIẾP KHÔNG Ạ?"'),
    ("Sáng thứ Hai, hai mẹ con ra ngân hàng. Chị nhân viên đưa hai tờ giới thiệu, một xanh một vàng, nhìn qua giống nhau như chị em. Chị hỏi cô muốn gửi tiếp, hay chuyển sang chứng chỉ. "
     "Ở đây cô còn một sổ khác, năm mươi triệu, để dành cho đứa cháu ngoại."), nv=True),
 D3('nh', (MAN, 'noi', 'worried'), (HIEU, 'noi', 'worried'), 'SÁNG THỨ HAI · QUẦY NGÂN HÀNG', ('TẤM BIỂN NHỎ', 'NGAY CẠNH QUẦY'),
    ("Trong lúc chờ, cô Mận để ý một tấm biển nhỏ ngay cạnh quầy. Cô bảo Hiếu chụp lại, rồi nói với chị nhân viên: cho cô về nghĩ thêm một hôm. Chị nhân viên dặn: cô hỏi kỹ xem sổ có tự gửi tiếp kỳ mới không nhé."), nguoc=True, nv=True),
 dict(k='noti', cap=('SỔ ĐÃ ĐẾN HẠN', 'ƯU ĐÃI CÒN 3 NGÀY'), cols=CR, noti=dict(gio='10:40', ngay='Thứ Hai 28/12', items=[
        ('Ngân hàng', 'Sổ tiết kiệm 300 triệu', 'Đã đến hạn hôm nay', V_),
        ('Tin nhắn', 'Cô Thắm bán vải', 'Hết tháng là hết lãi đẹp đấy, nhanh lên!', R_)]),
      say=("Vừa về tới cửa hàng, cô Thắm đã nhắn: hết tháng là hết lãi đẹp, nhanh lên! Cô Mận úp điện thoại xuống bàn. Bị giục, cô càng muốn chậm.")),
 dict(k='giay', cap=('BA CÂU HỎI', 'CÔ MẬN GHI RA GIẤY'), cols=CC, moc=True, giay=dict(
        tieu_de='BA CÂU HỎI CỦA CÔ MẬN', so='Mặt sau tờ lịch, trưa thứ Hai 28/12', dau='SỔ TAY', dieu=[
        ('Câu 1', 'KHÁC GÌ SỔ TIẾT KIỆM?'), ('Câu 2', 'TẾT NÀY CÓ VƯỚNG GÌ KHÔNG?'), ('Câu 3', 'TIỀN NÀY CÓ MẤT ĐƯỢC KHÔNG?')]),
      say=("Trưa đó cô ghi ba câu lên mặt sau tờ lịch. Nó khác gì sổ tiết kiệm? Tết này có vướng gì không? Và tiền này có mất được không?")),
 # ---- Chương 2
 D3('vp', ('huy', 'chitay', 'smile'), (MAN, 'noi', 'worried'), 'SÁNG THỨ BA · VĂN PHÒNG', ('"BA TRĂM TRIỆU', 'CÔ NÊN ĐỂ CHỖ NÀO?"'),
    ("Sáng thứ Ba, hai mẹ con tìm tới em, mang theo ba câu hỏi. Tiền của cô, em không chọn thay. Em chỉ ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 2 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (HIEU, 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG CHỮ NHỎ', ('CHI TIẾT 1: "NẾU GIỮ ĐỦ', 'SÁU THÁNG"'),
    ("Chi tiết một, dòng chữ nhỏ. Em mở bảng gốc thì đọc được: mức tám phẩy tám phần trăm là khi nắm giữ đủ sáu tháng. "
     "Nắm giữ, chứ không phải kỳ hạn. Hiếu ngạc nhiên: hai chữ ấy khác nhau ạ?"), nguoc=True),
 dict(k='bignum', anh=CC_, cap=('GIẤY GỐC CÓ LOẠI', 'DÀI TỚI 48 THÁNG'), cols=CR, moc=True,
      value=48, fmt='{:.0f}', unit=' THÁNG', top='KỲ HẠN GỐC CỦA MỘT LOẠI CHỨNG CHỈ TIỀN GỬI ĐANG BÁN · THEO TRANG CỦA NGÂN HÀNG PHÁT HÀNH',
      sub='Muốn ra sau 6 tháng: bán lại cho người khác', col=R_,
      say=("Khác nhiều. Có loại chứng chỉ, tờ giấy gốc dài tới bốn mươi tám tháng. Muốn lấy tiền sau sáu tháng thì phải bán lại cho người khác, gọi là chuyển nhượng. Tiền lãi nhận được tuỳ giá thoả thuận với người mua.")),
 dict(k='text', anh=SG, cap=('HỎI ĐÚNG MỘT CÂU', '"KỲ HẠN GỐC BAO LÂU?"'), cols=CC,
      say=("Cũng có loại kỳ hạn gốc đúng sáu tháng, tới ngày thì ngân hàng trả cả gốc lẫn lãi. Nên câu đầu tiên cần hỏi là: kỳ hạn gốc bao lâu?")),
 D3('vp', ('huy', 'chitay', 'smile'), (MAN, 'noi', 'worried'), 'CHI TIẾT 2 · CHUYẾN HÀNG TẾT', ('CHI TIẾT 2: CUỐI THÁNG MỘT', 'CÔ CẦN 120 TRIỆU'),
    ("Chi tiết hai, chuyến hàng Tết. Cuối tháng Một xe về là cô phải trả tiền hàng, một trăm hai mươi triệu. "
     "Tức là chỉ một tháng sau khi gửi, cô đã cần rút. Cô Mận vỗ trán: ừ nhỉ, cô quên khuấy mất."), nguoc=True),
 dict(k='giay', cap=('RÚT TRƯỚC HẠN', 'SỔ KHÁC CHỨNG CHỈ'), cols=CR, moc=True, giay=dict(
        tieu_de='CẦN TIỀN TRƯỚC NGÀY ĐẾN HẠN', so='Sài Gòn Giải Phóng 24/12/2026 · Thông tư 02/2025/TT-NHNN, Điều 14', dau='TIN THẬT', dieu=[
        ('Sổ tiết kiệm', 'RÚT ĐƯỢC, THƯỜNG MẤT LÃI KỲ HẠN'), ('Chứng chỉ', 'TUỲ NGÂN HÀNG, NHIỀU LOẠI KHÔNG'), ('Lối khác của chứng chỉ', 'BÁN LẠI HOẶC CẦM CỐ ĐỂ VAY')]),
      say=("Sổ tiết kiệm thì rút trước được, rút hết hay rút bớt đều được. Khoản rút ra thường chỉ còn lãi không kỳ hạn, tức lãi rất thấp. "
           "Chứng chỉ thì theo quy định, rút sớm hay không là do từng ngân hàng, và nhiều loại không cho. Khi đó chỉ còn cách bán lại, hoặc cầm cố để vay.")),
 dict(k='giay', cap=('RÚT 120 TRIỆU', 'SAU MỘT THÁNG TỪ SỔ'), cols=CC, moc=True, giay=dict(
        tieu_de='RÚT SỚM 120 TRIỆU TỪ SỔ 6 THÁNG', so='Ví dụ: sổ 6,05%/năm, lãi không kỳ hạn 0,5%/năm (mức nêu trên Báo Hà Tĩnh 22/12/2026)', dau='EM TÍNH', dieu=[
        ('Lãi nhận sau 1 tháng', 'KHOẢNG 50.000 Đ'), ('Nếu giữ đủ 6 tháng', 'KHOẢNG 3,6 TRIỆU Đ'), ('Tiền gốc', 'CÒN NGUYÊN')]),
      say=("Ví dụ rút một trăm hai mươi triệu từ sổ sau một tháng: tiền lãi phần đó chỉ còn khoảng năm mươi nghìn đồng, thay vì khoảng ba triệu sáu trăm nghìn. Mất lãi, nhưng gốc vẫn còn nguyên và có tiền trả hàng.")),
 D3('vp', ('huy', 'chitay', 'smile'), (MAN, 'noi', 'worried'), 'CHI TIẾT 2 · CHUYẾN HÀNG TẾT', ('"THẾ LỠ CÔ MUA CHỨNG CHỈ', 'RỒI MỚI NHỚ RA THÌ SAO?"'),
    ("Cô Mận hỏi tiếp: lỡ mua chứng chỉ rồi mới nhớ ra tiền hàng thì sao? Em đáp: khi đó cô phải tìm người mua lại, hoặc cầm chứng chỉ đi vay, và trả lãi vay cho mấy tháng còn lại."), nguoc=True),
 dict(k='text', anh=CHO, cap=('LÃI CAO NHẤT', 'LÀ LÃI LẤY ĐƯỢC ĐÚNG LÚC'), cols=CC,
      say=("Điều này nghĩa là gì với túi tiền anh chị? Trước khi so lãi, hãy khoanh ngày mình cần tiền. Ngày cần tiền đến trước ngày đáo hạn thì con số lãi in trên bảng không còn là lãi của mình.")),
 D3('vp', ('huy', 'chitay', 'smile'), (HIEU, 'noi', 'smile'), 'CHI TIẾT 3 · TẤM BIỂN Ở QUẦY', ('CHI TIẾT 3: TẤM BIỂN GHI', '"BẢO HIỂM TIỀN GỬI"'),
    ("Chi tiết ba, tấm biển nhỏ cạnh quầy. Hiếu mở ảnh ra: chứng nhận tham gia bảo hiểm tiền gửi. "
     "Cô Mận hỏi ngay: thế nó bảo hiểm cho sổ thôi, hay cho cả chứng chỉ?"), nguoc=True),
 dict(k='giay', cap=('CHỨNG CHỈ TIỀN GỬI', 'CÓ ĐƯỢC BẢO HIỂM'), cols=CC, moc=True, giay=dict(
        tieu_de='LUẬT BẢO HIỂM TIỀN GỬI 111/2025/QH15', so='Hiệu lực từ 1/5/2026 · Điều 17, 18, 24 · Thư viện Pháp luật', dau='LUẬT ĐANG ÁP DỤNG', dieu=[
        ('Được bảo hiểm', 'SỔ VÀ CHỨNG CHỈ, TIỀN ĐỒNG, CÁ NHÂN'), ('Không được', 'GIẤY VÔ DANH, KHÔNG GHI TÊN'), ('Thời hạn trả', 'TỐI ĐA 45 NGÀY')]),
      say=("Cả hai. Luật Bảo hiểm tiền gửi mới, áp dụng từ đầu tháng Năm vừa rồi, ghi rõ chứng chỉ tiền gửi bằng tiền đồng của cá nhân cũng được bảo hiểm. Loại vô danh, tức không ghi tên người mua, thì không được.")),
 dict(k='giay', cap=('TỐI ĐA 350 TRIỆU', 'MỘT NGƯỜI, MỘT NGÂN HÀNG'), cols=CR, moc=True, giay=dict(
        tieu_de='HẠN MỨC BẢO HIỂM TIỀN GỬI', so='VnBusiness, tọa đàm ngày 3/12/2026 · hạn mức áp dụng từ 13/7/2026', dau='TIN THẬT', dieu=[
        ('Trước đây', '125 TRIỆU ĐỒNG'), ('Hiện nay', '350 TRIỆU, CẢ GỐC VÀ LÃI'), ('Nhiều sổ cùng ngân hàng', 'VẪN CỘNG CHUNG')]),
      say=("Mức trả tối đa hiện là ba trăm năm mươi triệu cho một người ở một ngân hàng, tính cả gốc lẫn lãi. Chia thành nhiều sổ trong cùng ngân hàng thì vẫn cộng chung.")),
 dict(k='giay', cap=('CỘNG CẢ SỔ CỦA CHÁU', 'THÌ VƯỢT HẠN MỨC'), cols=CR, moc=True, giay=dict(
        tieu_de='TIỀN CÔ MẬN Ở MỘT NGÂN HÀNG, SAU 6 THÁNG', so='Giả định cả 300 triệu vào chứng chỉ 7,5%, sổ 50 triệu lãi 6,6%, cùng 6 tháng · em tự tính', dau='EM TÍNH', dieu=[
        ('Chứng chỉ, gốc và lãi', '311,25 TRIỆU'), ('Sổ của cháu, gốc và lãi', '51,65 TRIỆU'), ('Cộng lại', '362,9 TRIỆU, VƯỢT 350')]),
      say=("Riêng ba trăm triệu cộng lãi thì vẫn nằm trong hạn mức. Nhưng cô còn sổ năm mươi triệu cho cháu, cũng đứng tên cô. Cộng lại gần ba trăm sáu mươi ba triệu, vượt gần mười ba triệu. Khoản vượt ấy không mất ngay, nhưng phải chờ xử lý tài sản của ngân hàng.")),
 D3('vp', ('huy', 'chitay', 'smile'), (MAN, 'noi', 'relief'), 'TRẢ LỜI BA CÂU CỦA CÔ MẬN', ('LÃI CAO HƠN LÀ THẬT', 'KHÓ RÚT HƠN CŨNG LÀ THẬT'),
    ("Vậy em trả lời thẳng. Chứng chỉ thường lãi cao hơn, đổi lại khó lấy tiền ra sớm hơn. Còn chuyện mất tiền: trong hạn mức thì cả hai đều được bảo hiểm chi trả. "
     "Còn để đâu thì tuỳ ngày cần tiền: phần tiền hàng Tết nên nằm ở nơi rút được, phần còn lại mới ngồi so lãi. Cô Mận cười: hoá ra phải hỏi cuốn sổ bán hàng trước."), nguoc=True),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: tờ giấy lãi cao năm 2022', cap=('LẦN TRƯỚC: TỜ GIẤY', 'KHÔNG PHẢI TIỀN GỬI'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · VỤ ÁN TRÁI PHIẾU, KHỞI TỐ NĂM 2022', so='VnEconomy 28/9/2024 · VietNamNet 9/6/2024 (kết luận điều tra)', dau='LẦN TRƯỚC', dieu=[
        ('Số người mua bị hại', '35.824 NGƯỜI'), ('Số tiền', 'HƠN 30.081 TỶ ĐỒNG'), ('Lời mời khi đó', '"TIẾT KIỆM LINH HOẠT"')]),
      say=("Lần trước, cũng ở quầy ngân hàng, nhiều người được mời một thứ gọi là tiết kiệm linh hoạt, lãi cao. Thật ra đó là trái phiếu của doanh nghiệp. "
           "Gần ba mươi sáu nghìn người bị hại, với hơn ba mươi nghìn tỷ đồng.")),
 dict(k='text', anh=RUONG, cap=('CÁI TÊN NGHE GIỐNG NHAU', 'NGƯỜI NỢ MÌNH THÌ KHÁC'), cols=CC,
      say=("Bài học không phải là sợ mọi tờ giấy lãi cao. Bài học là đọc xem ai đứng tên nợ mình trên tờ giấy đó.")),
 dict(k='giay', cap=('BA TỜ GIẤY', 'AI NỢ MÌNH?'), cols=CC, moc=True, giay=dict(
        tieu_de='BA TỜ GIẤY HAY GẶP Ở QUẦY', so='Em tóm tắt để phân biệt · bảo hiểm tiền gửi theo Luật 111/2025/QH15', dau='PHÂN BIỆT', dieu=[
        ('Chứng chỉ tiền gửi', 'NGÂN HÀNG NỢ MÌNH'), ('Trái phiếu doanh nghiệp', 'CÔNG TY NỢ MÌNH'), ('Hợp đồng bảo hiểm', 'ĐÓNG PHÍ MUA SỰ BẢO VỆ')]),
      say=("Nên phân biệt ba tờ giấy. Chứng chỉ tiền gửi: ngân hàng nợ mình. Trái phiếu doanh nghiệp: công ty nợ mình, công ty không trả được thì mình chịu. "
           "Hợp đồng bảo hiểm: mình đóng phí để mua sự bảo vệ, dừng sớm có thể mất phần lớn tiền đã đóng.")),
 dict(k='checklist', anh=HCM, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: được mời ngay ở quầy', V_), ('Giống: lãi cao hơn sổ tiết kiệm', V_), ('Khác: ngân hàng là bên nợ', G_), ('Khác: không phải vụ chiếm đoạt', G_)],
      say=("Hai điểm giống: đều được mời ngay ở quầy, và lãi đều cao hơn sổ tiết kiệm. "
           "Hai điểm khác: lần này ngân hàng là bên nợ mình, chứ không phải một công ty khác. Và lần trước là một vụ chiếm đoạt tiền đã ra toà, còn chứng chỉ tiền gửi là sản phẩm được phát hành theo thông tư của Ngân hàng Nhà nước.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường của cô Mận', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO 300 TRIỆU ĐẾN HẠN'), cols=CC, moc=True,
      cards=[('GỬI TIẾP SỔ', 'Cần thì rút được', 'Lãi thấp hơn'), ('CHIA HAI PHẦN', 'Tiền hàng để nơi dễ rút', 'Phần còn lại mới so lãi'),
             ('DỒN HẾT VÀO CHỨNG CHỈ', 'Lãi cao hơn nếu giữ đủ', 'Cần tiền sớm thì kẹt')],
      say=("Ba con đường, em không chọn thay cô. Một, gửi tiếp sổ: dễ rút, lãi thấp hơn. Hai, chia hai phần: tiền hàng để nơi dễ rút, phần còn lại mới so lãi. "
           "Ba, dồn hết vào chứng chỉ: lãi cao hơn nếu giữ đủ ngày, nhưng cần tiền sớm thì kẹt.")),
 dict(k='call', cap=('"CON HỎI KỲ HẠN GỐC', 'TRƯỚC KHI HỎI LÃI NHÉ"'), cols=CC, moc=True, call=dict(ten='Mẹ', phu='Đang gọi', mau=G_, loi=[
        'Con hỏi kỳ hạn gốc bao lâu nhé', 'Hỏi cả rút sớm thì được gì', 'Dạ, con ghi lại từng câu']),
      say=("Chiều đó cô Mận gọi cho Hiếu, dặn con hỏi ngân hàng hai câu trước khi hỏi lãi: kỳ hạn gốc bao lâu, và rút sớm thì được gì.")),
 dict(k='chat', cap=('HIẾU HỎI NGÂN HÀNG', 'GHI LẠI TỪNG CÂU'), cols=CC, moc=True, chat=dict(ten='Mẹ', tv='Đang hoạt động', gio='16:50', mau=G_, msgs=[
        ('me', 'Con hỏi rồi, loại này gốc 48 tháng'),
        ('me', 'Cần sớm thì bán lại, giá tuỳ người mua'),
        ('Mẹ', 'Ừ, thế mẹ biết đường tính rồi')]),
      say=("Cuối giờ chiều, Hiếu nhắn lại: loại trong ảnh gốc bốn mươi tám tháng, cần sớm thì phải bán lại. Cô Mận trả lời: thế là mẹ biết đường tính rồi.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=SG, cap=('PHÉP THỬ 5 PHÚT', 'BAO GIỜ CẦN TỚI TIỀN NÀY?'), cols=CC, moc=True,
      items=[('A. Hơn 6 tháng nữa mới cần', G_), ('B. Cần một phần trong 6 tháng', V_), ('C. Có thể cần bất cứ lúc nào', R_)],
      say=("Phép thử cho nhà mình: lấy cuốn lịch, khoanh những ngày chắc chắn phải chi trong sáu tháng tới. Học phí, tiền hàng, đám cưới. "
           "A, không khoanh ngày nào. B, có khoanh, nhưng chỉ cần rút bớt ra. C, có thể cần bất cứ lúc nào. "
           "Càng gần C thì chuyện rút được càng quan trọng hơn chuyện lãi cao.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KHI KÝ'), cols=CC, moc=True,
      items=[('Mức ưu đãi hết hạn ngày nào', V_), ('Tổng gốc, lãi ở một ngân hàng', V_), ('Tên bên nợ ghi trên giấy', V_)],
      say=("Ba điều nên theo dõi. Một, mức lãi ưu đãi hết hạn ngày nào, vì sang tháng Một có thể khác. "
           "Hai, tổng cả gốc lẫn lãi của mình ở một ngân hàng so với hạn mức bảo hiểm. Ba, tên bên nợ ghi trên giấy: ngân hàng, hay một công ty khác.")),
 D3('pk', (MAN, 'noi', 'relief'), (HIEU, 'noi', 'smile'), 'KẾT · TỐI THỨ TƯ · NHÀ CÔ MẬN', ('CUỐN LỊCH MỚI', 'CÓ MỘT VÒNG TRÒN ĐỎ'),
    ("Tối thứ Tư, cô Mận treo cuốn lịch mới, khoanh một vòng đỏ vào cuối tháng Một. "
     "Hiếu hỏi: vậy mẹ chọn chỗ nào? Cô cười: chọn ngày trước, chọn lãi sau. Rồi cô kẹp tờ lịch cũ vào cuốn sổ bán hàng."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'KHOẢN TIỀN NHÀ ANH CHỊ'), cols=CC,
      say=("Khoản tiền để dành của nhà anh chị đang ở A, B hay C? Nếu là B, ngày nào trên lịch anh chị sẽ khoanh tròn đầu tiên?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Chứng Chỉ Tiền Gửi 7,5% Hay Sổ 6,6%: 300 Triệu Để Đâu?'
MT = ("Chứng chỉ tiền gửi 7,5%/năm hay sổ tiết kiệm 6,6%/năm, cùng một ngân hàng, cùng kỳ hạn 6 tháng (mức tháng 12/2026, hỏi lại trước khi gửi). 300 triệu để đâu, khác gì nhau? "
      "Cô Mận, 55 tuổi, bán tạp hoá ở Vinh, có sổ 300 triệu vừa đến hạn; con trai tên Hiếu nhắn: sao mẹ không gửi chỗ lãi cao hơn? "
      "Ba chi tiết, một lần trước (vụ án trái phiếu khởi tố năm 2022) và một phép thử 5 phút cho khoản tiền nhà mình.\n\n"
      "Nguồn số liệu (nên xem hết phim rồi đọc):\n"
      "• Sài Gòn Giải Phóng 24/12/2026: ngân hàng đẩy mạnh huy động qua chứng chỉ tiền gửi; số liệu SSI Research tới cuối tháng 9/2026\n"
      "• Báo Hà Tĩnh 22/12/2026: mức 8,8%/năm và bảng lãi tiết kiệm trực tuyến kỳ hạn 6 tháng của cùng ngân hàng\n"
      "• Báo Lâm Đồng 15/12/2026: chứng chỉ kỳ hạn 6 tháng 7,5%/năm và tiết kiệm trực tuyến 6,6%/năm ở một ngân hàng nhà nước\n"
      "• Trang thông tin của ngân hàng phát hành: điều khoản của một loại chứng chỉ tiền gửi\n"
      "• Thông tư 02/2025/TT-NHNN (hiệu lực 16/6/2025) về phát hành chứng chỉ tiền gửi – LuatVietnam\n"
      "• Luật số 111/2025/QH15 (hiệu lực 1/5/2026) – Thư viện Pháp luật; VnBusiness, tọa đàm ngày 3/12/2026\n"
      "• VnEconomy 28/9/2024, VietNamNet 9/6/2024: vụ án trái phiếu, 35.824 người mua, hơn 30.081 tỷ đồng\n"
      "• Em tự tính: tiền lãi = tiền gốc × lãi suất năm × 6/12, chưa tính lãi nhập gốc. 300 triệu: 13,2 triệu (8,8%) và 9,075 triệu (6,05%); 11,25 triệu (7,5%) và 9,9 triệu (6,6%). "
      "Lãi suất thay đổi theo ngày, theo số tiền và chương trình; anh chị hỏi lại mức đang áp dụng. Khoản tiền, chuyến hàng trong phim là ví dụ. Mốc A/B/C là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-31', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Kiểm lại sáng 31/12: cặp tiêu đề 7,5% và 6,6% (kỳ hạn 6 tháng, một ngân hàng nhà nước) còn áp dụng không; mức 8,8% trong phim là ưu đãi 21–31/12',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['chứng chỉ tiền gửi', 'chứng chỉ tiền gửi là gì', 'lãi suất tiết kiệm', 'lãi suất ngân hàng', 'gửi tiết kiệm 300 triệu', 'lãi suất chứng chỉ tiền gửi', 'gửi tiết kiệm ở đâu', 'sổ tiết kiệm', 'tiền gửi ngân hàng 2026', 'chứng khoán Huy Nguyễn'],
    bia_hook=['LÃI CAO HƠN', 'THẬT KHÔNG???'], badge='CÔ BÁN TẠP HOÁ Ở VINH', bia_anh=HCM,
    bia_hook_b=['7,5% & 6,6%', 'KHÁC GÌ???'], badge_b='KỲ HẠN 6 THÁNG 12/2026',
    bia_hook_c=['300 TRIỆU', 'ĐỂ ĐÂU???'], badge_c='SỔ VỪA ĐẾN HẠN',
    reel_hook='CÙNG MỘT NGÂN HÀNG, CÙNG 300 TRIỆU|SAO LẠI CÓ HAI MỨC LÃI???',
    fb_post=("Cùng một ngân hàng, cùng kỳ hạn 6 tháng: chứng chỉ tiền gửi cao nhất 7,5%/năm, sổ tiết kiệm trực tuyến 6,6%/năm (mức tháng 12/2026). 300 triệu của cô bán tạp hoá ở Vinh để đâu?\n"
             "👉 Con trai bảo chọn chỗ lãi cao, bạn chợ bảo gửi hết\n👉 Dòng chữ nhỏ, chuyến hàng Tết, tấm biển ở quầy – ba chi tiết nói gì?\n"
             "Kèm một phép thử 5 phút cho khoản tiền nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: CHỨNG CHỈ TIỀN GỬI HAY SỔ TIẾT KIỆM – 300 TRIỆU ĐỂ ĐÂU (NV1 25/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ntp = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ntp, len(S)))
    print('ảnh thật File:', sum(1 for c in S if str(c.get('anh', '')).startswith('File:') and c['k'] == 'text'))
    from collections import defaultdict
    bc = defaultdict(int)
    for c in S:
        if c['k'] == '3d': bc[c['set']] += len(c['say'].split())
    print('bối cảnh 3D:', {k: '%.1f%%' % (100 * v / t3) for k, v in bc.items()}, '| số bối cảnh', len(bc))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
