# -*- coding: utf-8 -*-
# NV1 26/12/2026 – VIDEO DÀI kênh chính "Lương 2 Vợ Chồng 19 Triệu: Năm 2027 Để Dành Nổi Bao Nhiêu?" (KEY CH0101KH, lô 20261226_0101, đăng thứ Sáu 1/1/2027 07:00)
# Góc: hai vợ chồng thuê trọ tự vạch kế hoạch tiền 2027; sổ tháng nào cũng dư 3 triệu mà cuối năm chỉ còn 9 triệu.
# Nguồn (đã mở trang gốc 25–26/12/2026):
#  - Cục Thống kê (nso.gov.vn) 3/10/2026, thông cáo lao động việc làm quý III: thu nhập bình quân người lao động quý III/2026 9,2 triệu đồng/tháng, +9,9% (+823,8 nghìn) so cùng kỳ.
#  - Cục Thống kê, sách "Kết quả Khảo sát mức sống dân cư Việt Nam năm 2024" (đăng 31/3/2026; PDF tải từ nso.gov.vn, đọc trực tiếp các bảng):
#    bảng 6.2 chi tiêu bình quân 1 người/tháng 2.976,6 nghìn; thành thị 3.767,7 nghìn; ăn uống, hút 1.381,1 nghìn = 46,4% tổng chi (bảng 6.3);
#    bảng 2.6 chi giáo dục 1 người đi học/12 tháng, bậc tiểu học: cả nước 4.339 nghìn, thành thị 7.246 nghìn;
#    mục 3 (y tế): 23,3% người có khám chữa bệnh trong 12 tháng; chi bình quân 1 người có khám hơn 3,5 triệu (+41,9% so 2022); ngoại trú hơn 1,8 triệu; nội trú gần 10,2 triệu.
#    (Khảo sát 2025, công bố 3/7/2026, chỉ thu thập thu nhập, không có chi tiêu -> 2024 là số chi tiêu mới nhất.)
#  - Đại biểu Nhân dân 3/12/2026 (Cục Thống kê): bình quân 11 tháng 2026: CPI +4,44%; nhà ở, điện nước, chất đốt, VLXD +6,64%; ăn uống +4,35%; giáo dục +3,27%.
#    Thuốc và dịch vụ y tế: báo không nêu số 11 tháng; thông cáo giá Cục Thống kê 10/2026 ghi bình quân 9 tháng +1,12% (khác kỳ nên KHÔNG đưa vào phim).
#  - VietNamNet 23/12/2026: lãi niêm yết TRỰC TUYẾN kỳ hạn 12 tháng, bốn ngân hàng nhóm nhà nước 5,4–6,8%/năm.
#  - Thời báo Tài chính Việt Nam 21/6/2022 (Thông tư 04/2022/TT-NHNN, hiệu lực 1/8/2022): rút toàn bộ trước hạn hưởng tối đa bằng lãi không kỳ hạn thấp nhất của nơi gửi; rút một phần thì phần còn lại giữ lãi đang áp dụng.
#  - Hiệp hội Ngân hàng (vnba.org.vn) 13/11/2024: Quyết định 2411/QĐ-NHNN, tiền gửi đồng Việt Nam không kỳ hạn tối đa 0,5%/năm.
#  - Lần trước/nước khác: Cơ quan Nghiên cứu Quốc hội Mỹ (CRS) IF10963, bản 13/7/2022: tỷ lệ tiết kiệm cá nhân 33,7% (4/2020), 5,4% (5/2022); do hàng quán đóng cửa, ba đợt tiền hỗ trợ, phòng xa.
# Em tự tính (python): sổ tháng 3,5+6,0+2,5+1,7+1,0+1,3 = 16,0; dư 3,0; 36 tr/năm; thật còn 9 -> hụt 27; 27/12 = 2,25; nửa tiền cà phê, ăn ngoài 0,65x12 = 7,8 tr;
#   3/19 = 15,8%; 9/228 = 3,9%; 3 người x 3,77 tr = 11,3 tr (thành thị 2024); hai người x 9,2 = 18,4 tr;
#   10 tr x 6,8% = 680.000 (đủ 12 tháng); 10 tr x 0,5% x 4/12 = 16.667 (đóng sau 4 tháng, mức tối đa);
#   2027 lương đứng yên: (19 - 16x1,0444)x12 - 27x1,0444 = -0,72 tr; lương +5%: (19,95 - 16,71)x12 - 28,2 = +10,68 tr. Giả định giá giữ nhịp 4,44%, không phải dự báo.
# Mọi số của gia đình Thảo – Kiên là ví dụ giả định; thưởng Tết và tiền sắm Tết coi như bù nhau; sổ 10 tr rút 3/9 để trả đầu năm học 5 tr + sửa xe 3,5 tr (đều nằm trong 27 tr).
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261226_0101'
KEY = 'CH0101KH'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
SG = 'File:Saigon at Blue Hour.jpg'
TD = 'File:Thu Duc skyline at night 07-11-2024.jpg'
CHO = 'File:Saigon market vegetables.JPG'
COM = 'File:White_rice_at_a_restaurant.jpg'
XE = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
QUAN = 'File:Saigon Street Corner Dining (at noon).jpg'
MY = 'File:United States Capitol Building.jpg'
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

THAO = 'linh'; KIEN = 'hung'; QUANG = 'quang'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('SỔ GHI: THÁNG NÀO CŨNG DƯ', 'CUỐI NĂM CÒN 9 TRIỆU'), cols=CR, noti=dict(gio='20:40', ngay='Thứ Hai 28/12', items=[
        ('Ghi chú', 'Sổ chi tiêu của Thảo (ví dụ)', 'Mỗi tháng dư 3 triệu, 12 tháng là 36 triệu', V_),
        ('Tài khoản', 'Tiền để dành cả nhà', 'Số dư: 9.000.000 đồng', R_)]),
      say=("Cả năm đi làm, cuối năm nhà anh chị để dành được bao nhiêu? "
           "Tối thứ Hai, Thảo, nhân viên siêu thị, mở sổ chi tiêu. Sổ ghi tháng nào cũng dư ba triệu, vậy cả năm phải có ba mươi sáu triệu đồng. "
           "Thế mà tài khoản chỉ còn chín triệu.")),
 dict(k='bignum', short=True, anh=SG, cap=('27 TRIỆU ĐỒNG', 'ĐI ĐÂU MẤT?'), cols=CR,
      value=27, fmt='{:,.0f}', unit=' TRIỆU ĐỒNG?', top='SỔ GHI 36 TRIỆU, TÀI KHOẢN CÒN 9 TRIỆU', sub='Ví dụ: hai vợ chồng thu 19 triệu mỗi tháng', col=R_,
      say=("Hai mươi bảy triệu đồng biến mất, mà không ai trong nhà tiêu hoang. "
           "Thủ phạm không phải khoản cả nhà đang nghi. "
           "Cuối phim có phép thử năm phút để anh chị tự soi sổ nhà mình.")),
 D3('pk', (THAO, 'dienthoai', 'worried'), (KIEN, 'noi', 'worried'), 'THỨ HAI 28/12 · PHÒNG TRỌ', ('"CHẮC TẠI CÀ PHÊ', 'VỚI TRÀ SỮA THÔI"'),
    ("Chồng Thảo là Kiên, công nhân cơ khí. Hai vợ chồng thuê trọ, có con gái sáu tuổi, thu nhập cộng lại mười chín triệu đồng mỗi tháng. "
     "Kiên đoán ngay: chắc tại cà phê, trà sữa với mấy bữa ăn ngoài. Sang năm cắt hết là xong.")),
 dict(k='checklist', anh=TD, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Hộp bánh cũ trên nóc tủ', V_), ('2. Tờ giấy gấp tư trong cặp con', V_), ('3. Con dấu 3/9 trên tờ phiếu', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, hộp bánh cũ trên nóc tủ. "
           "Hai, tờ giấy gấp tư trong cặp của con. Ba, con dấu ngày mùng ba tháng Chín trên một tờ phiếu.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – 19 triệu một tháng là nhiều hay ít?', cap=('LAO ĐỘNG CẢ NƯỚC QUÝ III/2026', 'BÌNH QUÂN 9,2 TRIỆU MỖI THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='THU NHẬP BÌNH QUÂN NGƯỜI LAO ĐỘNG', so='Cục Thống kê · 3/10/2026', dau='SỐ THẬT', dieu=[
        ('Quý III/2026, một người', '9,2 TRIỆU Đ/THÁNG'), ('So với cùng kỳ 2025', 'TĂNG 9,9%'), ('Hai người (em nhân đôi)', '18,4 TRIỆU Đ/THÁNG')]),
      say=("Mười chín triệu là nhiều hay ít? Cục Thống kê cho biết, quý Ba năm nay, một người lao động thu nhập bình quân chín phẩy hai triệu đồng mỗi tháng. "
           "Hai người là hơn mười tám triệu. Nhà Thảo nằm quanh mức ấy.")),
 dict(k='giay', cap=('MỘT NGƯỜI TIÊU BAO NHIÊU?', 'GẦN 3 TRIỆU MỖI THÁNG (2024)'), cols=CC, moc=True, giay=dict(
        tieu_de='CHI TIÊU BÌNH QUÂN MỘT NGƯỜI MỖI THÁNG', so='Cục Thống kê · Khảo sát mức sống dân cư 2024 (kỳ mới nhất có số chi tiêu)', dau='SỐ NĂM 2024', dieu=[
        ('Cả nước', 'GẦN 3 TRIỆU Đ'), ('Thành thị', 'GẦN 3,8 TRIỆU Đ'), ('Trong đó ăn uống, hút (cả nước)', '46,4%')]),
      say=("Còn chi ra? Kỳ khảo sát mới nhất có số chi tiêu là năm hai nghìn không trăm hai mươi tư: mỗi người gần ba triệu đồng một tháng. "
           "Gần một nửa số ấy là tiền ăn uống. Ở thành thị thì cao hơn, anh chị xem trên thẻ.")),
 dict(k='giay', cap=('SỔ THÁNG CỦA THẢO', 'THU 19, CHI 16, DƯ 3 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='SỔ CHI MỘT THÁNG (VÍ DỤ GIẢ ĐỊNH)', so='Hai vợ chồng thuê trọ, một con', dau='SỔ TAY', dieu=[
        ('Phòng trọ, điện nước', '3.500.000 Đ'), ('Ăn uống ở nhà', '6.000.000 Đ'), ('Con, xe cộ, gửi bà', '5.200.000 Đ'), ('Cà phê, trà sữa, ăn ngoài', '1.300.000 Đ')]),
      say=("Đây là sổ một tháng của Thảo, em giả định. Tiền trọ, tiền ăn, tiền con, gửi bà nội, cộng cả cà phê, ăn ngoài, hết mười sáu triệu. "
           "Thu mười chín triệu, vậy dư ba triệu. Sổ ghi cẩn thận, cộng đi cộng lại vẫn đúng. Thưởng Tết và tiền sắm Tết coi như vừa đủ bù nhau, em để riêng ra ngoài.")),
 dict(k='noti', cap=('11 THÁNG 2026: GIÁ CẢ TĂNG 4,44%', 'NHÀ Ở, ĐIỆN NƯỚC TĂNG 6,64%'), cols=CR, moc=True, noti=dict(gio='21:05', ngay='Thứ Hai 28/12', items=[
        ('Tin đã lưu', 'Tóm tắt theo Đại biểu Nhân dân · 3/12/2026', 'Bình quân 11 tháng 2026 so cùng kỳ: giá tiêu dùng chung tăng 4,44%', V_),
        ('Tin đã lưu', 'Số liệu Cục Thống kê · 3/12/2026', 'Nhà ở, điện nước, chất đốt +6,64%; ăn uống +4,35%', R_)]),
      say=("Hay là tại giá cả? Bình quân mười một tháng năm nay, giá tiêu dùng tăng hơn bốn phẩy bốn phần trăm so với cùng kỳ. "
           "Riêng nhóm nhà ở, điện nước tăng hơn sáu phẩy sáu phần trăm.")),
 dict(k='text', anh=CHO, cap=('GIÁ TĂNG ĐÃ NẰM TRONG SỔ', 'VẪN CHƯA RA 27 TRIỆU'), cols=CC,
      say=("Điều này nghĩa là gì với túi tiền anh chị? Cùng một giỏ chợ, năm nay trả nhiều tiền hơn. "
           "Nhưng Thảo ghi đúng số tiền đã trả mỗi ngày. Giá tăng đã nằm sẵn trong mười sáu triệu, nên chưa giải thích được phần hụt.")),
 # ---- Chương 2
 D3('cf', (KIEN, 'noi', 'smile'), (QUANG, 'noi', 'smile'), 'SÁNG THỨ BA 29/12 · QUÁN CÀ PHÊ VỈA HÈ', ('"EM CẮT CÀ PHÊ', 'LÀ RA TIỀN NGAY ANH Ạ"'),
    ("Sáng thứ Ba, Kiên ngồi với anh Quang, tổ trưởng ở xưởng. Kiên khoe kế hoạch năm mới: bỏ cà phê, bỏ trà sữa, cuối năm chắc chắn có ba mươi sáu triệu. "
     "Anh Quang bấm máy tính trên điện thoại, rồi đẩy sang cho Kiên xem."), ch='Chương 2 – Cắt cà phê có đủ không?'),
 dict(k='bars', anh=QUAN, cap=('CẮT MỘT NỬA: 7,8 TRIỆU', 'PHẦN HỤT: 27 TRIỆU'), cols=CR, moc=True,
      top='MỘT NĂM, TRIỆU ĐỒNG · EM TỰ TÍNH TRÊN SỔ VÍ DỤ',
      bars=[('Cắt nửa cà phê', 7.8, G_, '7,8 TRIỆU'), ('Phần bị hụt', 27, R_, '27 TRIỆU')],
      say=("Cà phê, trà sữa, ăn ngoài hết một triệu ba trăm nghìn mỗi tháng. Cắt đi một nửa, cả năm giữ được bảy triệu tám trăm nghìn. "
           "Có ích thật. Nhưng phần hụt tới hai mươi bảy triệu, và tiền cà phê thì sổ đã ghi rồi.")),
 D3('cf', (KIEN, 'dienthoai', 'worried'), (QUANG, 'noi', 'smile'), 'SÁNG THỨ BA 29/12 · QUÁN CÀ PHÊ VỈA HÈ', ('"VỀ NHÀ LỤC LẠI', 'XEM CÓ GÌ KHÔNG"'),
    ("Kiên gãi đầu: vậy tiền đi đâu hả anh? Anh Quang chỉ bảo, về nhà lục lại xem. "
     "Kiên nhắn cho vợ đúng một câu: tối nay mình tìm tiền."), nguoc=True),
 dict(k='chat', cap=('TỐI THỨ BA 29/12', 'HAI VỢ CHỒNG LỤC TỦ'), cols=CC, moc=True, chat=dict(ten='Kiên', tv='Đang hoạt động', gio='17:20', mau=V_, msgs=[
        ('Kiên', 'Trên nóc tủ có cái hộp bánh cũ'), ('me', 'Hộp đó em cất giấy tờ linh tinh'), ('Kiên', 'Trong cặp con có tờ giấy gấp tư'), ('me', 'Để đó tối em về xem')]),
      say=("Chiều hôm ấy Kiên về trước. Anh thấy hộp bánh cũ trên nóc tủ, bên trong đầy giấy. "
           "Trong cặp của con còn một tờ giấy gấp tư, mép đã sờn. Thảo nhắn lại: cứ để đó, tối em về xem.")),
 D3('nh', (THAO, 'noi', 'smile'), (KIEN, 'noi', 'smile'), 'SÁNG THỨ TƯ 30/12 · QUẦY GIAO DỊCH', ('"NĂM NAY MỞ LẠI', 'MỘT CUỐN SỔ MỚI"'),
    ("Sáng thứ Tư, hai vợ chồng xin nghỉ nửa buổi, ra quầy giao dịch. Thảo muốn hỏi chuyện gửi chín triệu còn lại để khởi đầu năm mới. "
     "Trong túi cô có một tờ phiếu cũ của quầy, mang theo để hỏi cho tiện."), nv=True),
 D3('nh', (THAO, 'dienthoai', 'worried'), (KIEN, 'noi', 'worried'), 'SÁNG THỨ TƯ 30/12 · QUẦY GIAO DỊCH', ('TRÊN TỜ PHIẾU CŨ', 'CÓ DẤU NGÀY 3/9/2026'),
    ("Nhân viên cầm tờ phiếu, nhìn con dấu ngày mùng ba tháng Chín, rồi trả lại. "
     "Thảo nhìn con dấu, im một lúc, rồi bảo Kiên: để em về nghĩ lại đã. Hai vợ chồng ra về, chưa gửi đồng nào."), nguoc=True, nv=True),
 dict(k='text', anh=XE, cap=('MỘT HỘP BÁNH, MỘT TỜ GIẤY', 'MỘT CON DẤU'), cols=CC,
      say=("Một hộp bánh, một tờ giấy, một con dấu. Muốn biết hai mươi bảy triệu đi đâu, phải hiểu ba thứ ấy trước đã.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Nước Mỹ từng để dành 33,7%', cap=('MỸ, THÁNG 4/2020', 'ĐỂ DÀNH 33,7% THU NHẬP'), cols=CC, moc=True, giay=dict(
        tieu_de='TỶ LỆ TIẾT KIỆM CÁ NHÂN Ở MỸ', so='Cơ quan Nghiên cứu Quốc hội Mỹ · bản 13/7/2022', dau='LẦN TRƯỚC', dieu=[
        ('Tháng 4/2020', '33,7% THU NHẬP'), ('Tháng 5/2022', '5,4% THU NHẬP')]),
      say=("Chuyện để dành rồi vơi mất, cả một nước lớn cũng từng trải qua. Tháng Tư năm hai nghìn không trăm hai mươi, người Mỹ để dành tới ba mươi ba phẩy bảy phần trăm thu nhập. "
           "Tức là cứ một trăm đồng sau thuế, họ giữ lại gần ba mươi tư đồng.")),
 dict(k='text', anh=MY, cap=('HAI NĂM SAU', 'CHỈ CÒN 5,4%'), cols=CR,
      say=("Hai năm sau, tháng Năm năm hai nghìn không trăm hai mươi hai, tỷ lệ ấy chỉ còn năm phẩy bốn phần trăm. "
           "Theo cơ quan nghiên cứu của Quốc hội Mỹ, lúc dịch bệnh họ để dành nhiều vì hàng quán đóng cửa, lại có ba đợt tiền hỗ trợ. "
           "Cuộc sống trở lại bình thường, phần để dành cũng tụt xuống theo.")),
 dict(k='checklist', anh=SG, cap=('SO VỚI NHÀ THẢO', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: có lúc để dành trên 15%', V_), ('Giống: sau đó còn dưới 6%', V_), ('Khác: Mỹ có tiền hỗ trợ', G_), ('Khác: hàng quán Mỹ đóng cửa', G_)],
      say=("Hai điểm giống. Nhà Thảo có những tháng để dành được gần mười sáu phần trăm thu nhập, vậy mà tính cả năm thì chưa tới bốn phần trăm. "
           "Hai điểm khác: nhà Thảo không có tiền hỗ trợ, chỉ trông vào lương, và năm nay hàng quán vẫn mở cửa bình thường.")),
 D3('pk', (THAO, 'noi', 'worried'), (KIEN, 'noi', 'worried'), 'THỨ TƯ 30/12 · PHÒNG TRỌ', ('BA CÂU HỎI', 'VIẾT SAU TỜ LỊCH CŨ'),
    ("Tối thứ Tư, Thảo viết ba câu lên mặt sau tờ lịch cũ. Hộp bánh thì liên quan gì? Tờ giấy trong cặp con thì liên quan gì? Con dấu thì liên quan gì?")),
 # ---- Chương 4
 D3('vp', HUY, (KIEN, 'noi', 'worried'), 'CHIỀU THỨ NĂM 31/12 · VĂN PHÒNG', ('"NHÀ EM CÓ TIÊU HOANG', 'ĐÂU HẢ ANH?"'),
    ("Chiều cuối năm, hai vợ chồng mang cả ba thứ tới văn phòng em. Kiên hỏi: nhà em có tiêu hoang đâu, sao vẫn hụt? "
     "Em xếp ba thứ lên bàn, đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (THAO, 'noi', 'worried'), 'CHI TIẾT 1 · HỘP BÁNH CŨ', ('CHI TIẾT 1: TIỀN KHÁM BỆNH', 'HƠN 3,5 TRIỆU MỖI NGƯỜI CÓ KHÁM'),
    ("Chi tiết một, hộp bánh cũ. Trong hộp là đơn thuốc, hóa đơn khám bệnh, lẫn với mấy tấm thiệp cưới. "
     "Khảo sát của Cục Thống kê năm hai nghìn không trăm hai mươi tư cho thấy, người nào có đi khám chữa bệnh thì cả năm tốn bình quân hơn ba triệu rưỡi. "
     "Không phải tháng nào nhà cũng có người ốm, nên Thảo chẳng ghi vào sổ tháng. Mỗi lần trả tiền khám xong, cô bỏ tờ hóa đơn vào hộp, rồi quên luôn."), nguoc=True),
 D3('vp', HUY, (THAO, 'noi', 'worried'), 'CHI TIẾT 2 · TỜ GIẤY GẤP TƯ', ('CHI TIẾT 2: TIỀN ĐẦU NĂM HỌC', 'TIỂU HỌC 4,3 TRIỆU MỘT NĂM'),
    ("Chi tiết hai, tờ giấy trong cặp con là bảng thu đầu năm học: đồng phục, sách vở, bảo hiểm, các khoản đóng góp. Con gái Thảo vừa vào lớp Một. "
     "Cũng khảo sát ấy, một học sinh tiểu học tốn bình quân hơn bốn triệu ba trăm nghìn đồng cho cả năm. Ở thành thị là hơn bảy triệu hai trăm nghìn. "
     "Phần nặng của nhà Thảo rơi đúng vào đầu tháng Chín, trong khi lương tháng Chín vẫn y như mọi tháng.")),
 D3('vp', HUY, (KIEN, 'noi', 'worried'), 'CHI TIẾT 3 · CON DẤU NGÀY 3/9', ('CHI TIẾT 3: SỔ ĐÓNG SỚM', 'TRẦN 0,5% (QĐ 2411, 2024)'),
    ("Chi tiết ba, con dấu ngày mùng ba tháng Chín nằm trên phiếu tất toán, tức là phiếu đóng sổ tiết kiệm, lấy tiền ra. Đó là cuốn sổ mười triệu, kỳ hạn mười hai tháng, mới gửi được bốn tháng. Thảo rút ra vì tiền đầu năm học và tiền sửa xe tới cùng lúc. "
     "Đóng sổ trước hạn thì chỉ được hưởng lãi không kỳ hạn, là mức lãi của tiền muốn rút lúc nào cũng được. "
     "Theo mức trần em tra được của Ngân hàng Nhà nước, lãi ấy cao nhất chỉ nửa phần trăm."), nguoc=True),
 dict(k='giay', cap=('10 TRIỆU: GIỮ ĐỦ HẠN 680 NGHÌN', 'ĐÓNG SỚM CHƯA TỚI 17 NGHÌN'), cols=CR, moc=True, giay=dict(
        tieu_de='CÙNG 10 TRIỆU ĐỒNG (EM TÍNH)', so='Lãi trực tuyến 12 tháng, VietNamNet 23/12/2026 · trần không kỳ hạn: QĐ 2411, từ 20/11/2024', dau='EM TÍNH', dieu=[
        ('Nhóm ngân hàng nhà nước niêm yết', '5,4% ĐẾN 6,8%/NĂM'), ('Giữ đủ 12 tháng, mức 6,8%', '680.000 Đ'), ('Đóng sau 4 tháng, theo trần 0,5%', '16.667 Đ')]),
      say=("Lấy mức lãi niêm yết trực tuyến tuần này để dễ hình dung. Mười triệu giữ đủ mười hai tháng, cao nhất trong nhóm ngân hàng nhà nước, được sáu trăm tám mươi nghìn đồng tiền lãi. "
           "Đóng sau bốn tháng, lãi chưa tới mười bảy nghìn đồng. Nghĩa là tiền gốc còn nguyên, nhưng phần lãi gần như mất hết.")),
 dict(k='giay', cap=('KHOẢN MỘT NĂM VÀI LẦN', 'CỘNG LẠI ĐÚNG 27 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG KHOẢN KHÔNG CÓ TRONG SỔ THÁNG (VÍ DỤ)', so='Nhà Thảo và Kiên · cả năm 2026', dau='TÌM RA', dieu=[
        ('Cưới hỏi, giỗ, thăm ốm', '8.000.000 Đ'), ('Đầu năm học', '5.000.000 Đ'), ('Khám bệnh, thuốc', '5.000.000 Đ'), ('Về quê hè, lễ 5,5 tr; sửa xe 3,5 tr', '9.000.000 Đ')]),
      say=("Đây rồi. Khám bệnh, đầu năm học, cưới hỏi, về quê, sửa xe. Mỗi khoản một năm chỉ gặp vài lần, nên không khoản nào có tên trong sổ tháng. "
           "Cộng lại vừa đúng hai mươi bảy triệu đồng.")),
 D3('vp', HUY, (KIEN, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA KIÊN', ('KHÔNG PHẢI CÀ PHÊ', 'MÀ LÀ KHOẢN "LÂU LÂU MỚI CÓ"'),
    ("Vậy em trả lời thẳng câu Kiên hỏi. Nhà mình không tiêu hoang. Sổ tháng của Thảo cũng ghi đúng. "
     "Chỉ là sổ thiếu một dòng: những khoản lâu lâu mới có. Đem chia đều cho mười hai tháng, đó là hai triệu hai trăm năm mươi nghìn mỗi tháng. "
     "Mỗi tháng tưởng dư ba triệu, thật ra chỉ dư bảy trăm năm mươi nghìn.")),
 dict(k='giay', cap=('NĂM 2027 ĐỂ DÀNH ĐƯỢC', 'TỪ HỤT 0,7 ĐẾN DƯ 10,7 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='NHÀ THẢO NĂM 2027 (EM TÍNH, KHÔNG PHẢI DỰ BÁO)', so='Giả định giá mọi khoản giữ nhịp tăng 4,44% như 11 tháng 2026', dau='EM TÍNH', dieu=[
        ('Lương đứng yên 19 triệu', 'HỤT KHOẢNG 0,7 TRIỆU'), ('Lương tăng 5%', 'DƯ KHOẢNG 10,7 TRIỆU'), ('Cắt nửa cà phê, ăn ngoài', 'THÊM 7,8 TRIỆU')]),
      say=("Còn năm hai nghìn không trăm hai mươi bảy? Giả sử giá cả giữ nhịp tăng như năm nay. Lương đứng yên thì nhà Thảo gần như không để dành được đồng nào, còn hụt chừng bảy trăm nghìn. "
           "Lương tăng năm phần trăm thì cả năm dư khoảng mười triệu bảy trăm nghìn đồng.")),
 dict(k='text', anh=COM, cap=('CON SỐ NHỎ HƠN MONG ĐỢI', 'NHƯNG ĐÃ TRỪ HẾT MỌI KHOẢN'), cols=CC,
      say=("Mười triệu nghe ít hơn ba mươi sáu triệu nhiều. Nhưng đó là số còn lại sau khi đã trừ cả những khoản lâu lâu mới có, nếu lương tăng năm phần trăm. "
           "Lúc này, bớt cà phê mới có nghĩa, vì tiền bớt ra không bị khoản khác nuốt mất.")),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba bước giữ tiền nhà mình', anh=TD, cap=('3 BƯỚC GIỮ TIỀN', 'LÀM NGAY TRONG THÁNG MỘT'), cols=CC, moc=True,
      cards=[('1. GHI RA', 'Khoản một năm vài lần', 'Cộng lại, chia cho 12'), ('2. TÁCH TRƯỚC', 'Ngày nhận lương cất riêng', 'Nhà Thảo: 2,25 triệu'), ('3. CHIA NHỎ', 'Đừng dồn vào 1 cuốn sổ', 'Cần gấp chỉ đụng phần nhỏ')],
      say=("Ba bước, làm được ngay trong tháng Một. Một, ghi ra mọi khoản một năm chỉ gặp vài lần, cộng lại, chia cho mười hai. "
           "Hai, ngày nhận lương, cất riêng đúng số ấy trước khi tiêu. "
           "Ba, đừng dồn hết tiền để dành vào một cuốn sổ. Chia nhỏ ra, lúc cần gấp chỉ phải đụng tới phần nhỏ thôi.")),
 dict(k='text', anh=QUAN, cap=('NHÀ THẢO CÓ 3 CON ĐƯỜNG', 'THU THÊM, CHI BỚT, HOẶC CẢ HAI'), cols=CC,
      say=("Muốn dư hơn mười triệu, nhà Thảo có ba con đường: xin tăng thu, bớt chi hằng tháng, hoặc làm mỗi bên một ít. "
           "Đường nào là do hai vợ chồng chọn, em không chọn thay.")),
 dict(k='call', cap=('"NĂM SAU CON GỬI ĐỀU', 'NHƯ CŨ MẸ NHÉ"'), cols=CC, moc=True, call=dict(ten='Bà nội (quê)', phu='Đang gọi', mau=G_, loi=[
        'Năm sau con gửi đều như cũ', 'Tiền về quê con cất riêng rồi', 'Mẹ đừng lo nhé']),
      say=("Tan buổi, Kiên gọi về cho mẹ: năm sau con vẫn gửi đều như cũ, còn tiền tàu xe về quê thì từ tháng Một đã có chỗ cất riêng.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'KHOẢN LÂU LÂU MỚI CÓ, CHIA 12'), cols=CC, moc=True,
      items=[('A. Chưa tới nửa tiền dư tháng', G_), ('B. Từ một nửa tới bằng tiền dư', V_), ('C. Lớn hơn tiền dư tháng', R_)],
      say=("Phép thử cho nhà mình. Mở tin nhắn ngân hàng năm qua, cộng những khoản lâu lâu mới có, chia cho mười hai, rồi so với số tiền dư mỗi tháng. "
           "A, chưa tới một nửa tiền dư: kế hoạch đang vững. B, từ một nửa tới bằng tiền dư: còn dư, nhưng mỏng. "
           "C, lớn hơn tiền dư: cuối năm dễ phải rút tiền để dành. Đây là mốc tự soi, không phải quy định.")),
 dict(k='checklist', anh=SG, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRONG NĂM 2027'), cols=CC, moc=True,
      items=[('Phiếu lương tháng Một', V_), ('Giá tiêu dùng công bố hằng tháng', V_), ('Tháng 9: tiền đầu năm học', V_)],
      say=("Ba điều nên theo dõi. Một, phiếu lương tháng Một có tăng thêm đồng nào. "
           "Hai, số giá tiêu dùng Cục Thống kê công bố hằng tháng. Ba, tháng Chín, tháng của tiền đầu năm học.")),
 D3('pk', (THAO, 'noi', 'relief'), (KIEN, 'noi', 'smile'), 'KẾT · THỨ NĂM 31/12 · PHÒNG TRỌ', ('HỘP BÁNH CŨ', 'NAY CÓ NHÃN MỚI'),
    ("Đêm cuối năm, Thảo dọn hộp bánh cũ, dán lên nắp một mẩu giấy: tiền lâu lâu mới cần. Kiên bỏ vào đó tờ tiền đầu tiên."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'KHOẢN LÂU LÂU MỚI CÓ NHÀ MÌNH'), cols=CC,
      say=("Năm qua, khoản lâu lâu mới có của nhà anh chị chia cho mười hai là bao nhiêu? "
           "A, chưa tới nửa tiền dư. B, từ một nửa tới bằng. Hay C, lớn hơn cả tiền dư? Và khoản nào làm anh chị bất ngờ nhất?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Lương 2 Vợ Chồng 19 Triệu: Năm 2027 Để Dành Nổi Bao Nhiêu?'
MT = ("Lương hai vợ chồng 19 triệu đồng mỗi tháng, thuê trọ, nuôi một con: năm 2027 để dành nổi bao nhiêu? "
      "Thảo và Kiên ghi sổ tháng nào cũng dư 3 triệu, vậy mà cuối năm 2026 chỉ còn 9 triệu. 27 triệu đi đâu? "
      "Ba chi tiết, một lần nhìn sang nước Mỹ, 3 bước giữ tiền và một phép thử 5 phút cho kế hoạch chi tiêu gia đình năm mới. "
      "Sổ chi tiêu của gia đình Thảo là ví dụ giả định để minh hoạ cách tính; giả định thưởng Tết và tiền sắm Tết vừa đủ bù nhau nên không tính vào sổ.\n\n"
      "Nguồn số liệu:\n"
      "• Cục Thống kê 3/10/2026: thu nhập bình quân người lao động quý III/2026 là 9,2 triệu đồng/tháng, tăng 9,9% so với cùng kỳ\n"
      "• Cục Thống kê, Kết quả Khảo sát mức sống dân cư Việt Nam năm 2024 (đăng 31/3/2026): các bảng chi tiêu bình quân một người (kỳ mới nhất có số chi tiêu)\n"
      "• Đại biểu Nhân dân 3/12/2026 (Cục Thống kê): giá tiêu dùng bình quân 11 tháng 2026 tăng 4,44%; nhà ở, điện nước, chất đốt và vật liệu xây dựng 6,64%; ăn uống 4,35%\n"
      "• VietNamNet 23/12/2026: lãi suất niêm yết trực tuyến kỳ hạn 12 tháng\n"
      "• Thời báo Tài chính Việt Nam 21/6/2022: Thông tư 04/2022/TT-NHNN; Hiệp hội Ngân hàng Việt Nam 13/11/2024: Quyết định 2411/QĐ-NHNN, áp dụng từ 20/11/2024 (văn bản gần nhất em tra được)\n"
      "• Lần trước – Cơ quan Nghiên cứu Quốc hội Mỹ (CRS, IF10963) 13/7/2022: tỷ lệ tiết kiệm cá nhân ở Mỹ 33,7% (4/2020) và 5,4% (5/2022)\n"
      "• Em tự tính: số để dành = (thu trừ chi tháng) x 12 trừ các khoản còn lại trong năm; năm 2027 giả định mọi khoản chi tăng 4,44% như bình quân 11 tháng 2026, lương đứng yên hoặc tăng 5% – không phải dự báo. "
      "Mốc A/B/C là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-01', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 1/1/2027 07:00 đã đủ thì chuyển 2/1/2027 07:00 (kiểm lại trước khi đăng: Cục Thống kê đã công bố CPI cả năm và thu nhập quý IV/2026 chưa – nếu có thì thay số 11 tháng/quý III)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['lương hai vợ chồng 19 triệu', 'kế hoạch tài chính gia đình 2027', 'cách tiết kiệm tiền', 'quản lý chi tiêu gia đình', 'lương 19 triệu để dành', 'chi tiêu gia đình 3 người', 'cách để dành tiền', 'thu nhập bình quân 2026', 'chứng khoán Huy Nguyễn'],
    bia_hook=['1 NGƯỜI 9,2 TR', 'CẢ NHÀ DƯ MẤY?'], badge='BÌNH QUÂN QUÝ III/2026', bia_anh=HCM,
    bia_hook_b=['GIÁ TĂNG 4,44%', 'TIỀN ĐI ĐÂU???'], badge_b='KẾ HOẠCH TIỀN 2027',
    bia_hook_c=['CẮT CÀ PHÊ', 'CÓ ĐỦ KHÔNG???'], badge_c='2 VỢ CHỒNG · 1 CON',
    reel_hook='LƯƠNG 2 VỢ CHỒNG 19 TRIỆU|27 TRIỆU ĐI ĐÂU MẤT???',
    fb_post=("Lương hai vợ chồng 19 triệu, sổ ghi tháng nào cũng dư 3 triệu, cuối năm chỉ còn 9 triệu. 27 triệu đi đâu?\n"
             "👉 Cắt cà phê, trà sữa có đủ bù không?\n👉 Năm 2027, nhà như vậy để dành nổi bao nhiêu?\n"
             "Ba chi tiết, 3 bước và một phép thử 5 phút cho sổ chi tiêu nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: KẾ HOẠCH TIỀN 2027 CỦA HAI VỢ CHỒNG (NV1 26/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ntp = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ntp, len(S)))
    print('ảnh thật File:', sum(1 for c in S if str(c.get('anh', '')).startswith('File:')))
    from collections import defaultdict
    bc = defaultdict(int)
    for c in S:
        if c['k'] == '3d': bc[c['set']] += len(c['say'].split())
    print('bối cảnh 3D:', {k: '%.1f%%' % (100 * v / t3) for k, v in bc.items()}, '| số bối cảnh', len(bc))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
