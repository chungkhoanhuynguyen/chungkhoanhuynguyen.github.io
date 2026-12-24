# -*- coding: utf-8 -*-
# NV1 25/12/2026 – VIDEO DÀI kênh chính "Năng Suất 103 Triệu, Thu Nhập 59 Triệu: Chênh Về Đâu?" (KEY CH3012NL, lô 20261225_0102, đăng thứ Tư 30/12/2026 10:00)
# Góc: làm ra nhiều hơn mà lương theo không kịp – phần chênh nằm ở đâu; VN so với nước khác.
# Nguồn (mở trang gốc 25/12/2026):
#  - Cục Thống kê + ILO, báo cáo "Năng suất, việc làm và tăng trưởng của Việt Nam giai đoạn 2010–2024" (nso.gov.vn, 12/2026; công bố 16/12/2026 theo VIR):
#    NSLĐ (giá so sánh) 50,2 -> 102,7 triệu đ/lao động (+104,4%); thu nhập thực tế bình quân 34,1 -> 59,3 triệu (+74,2%); thu nhập/NSLĐ 67,8% (2010) -> 57,8% (2024); NSLĐ tăng bình quân 5,24%/năm.
#    Thu nhập gồm cả người hưởng lương và người tự làm (phần phương pháp của báo cáo). Xây dựng: NSLĐ +57,3%, tỷ lệ thu nhập 72,9% -> 49,5%. Khai khoáng: NSLĐ khoảng +19%, thu nhập khoảng +36%.
#    Chế biến, chế tạo và tiện ích: NSLĐ +82,2%, thu nhập +69,4%, tỷ lệ khoảng 64%. Tỷ lệ thu nhập/NSLĐ cả nước quanh 60% nhiều năm, đáy 56,8% (2023), 57,8% (2024).
#  - VnBusiness 16/12/2026: cùng báo cáo; vốn đóng góp bình quân 47,3% tăng trưởng 2011–2024, chất lượng lao động 14,4%, MFP2 29,7%, số lượng lao động 8,6%; gần 2/3 lao động có việc làm là phi chính thức (2024).
#  - VnExpress 24/12/2026 (bài gợi đề): 50,2 -> gần 103 triệu; thu nhập thực tế +74% lên 59,3 triệu, bằng 57,8% năng suất.
#  - VIR (Vietnam Investment Review) 17/12/2026: Phó chủ tịch Hiệp hội Công nghiệp hỗ trợ VN nêu ví dụ đơn hàng LẮP RÁP 19,2 triệu USD: linh kiện nhập tới 55%, vật liệu ~70% của 45% còn lại = 31,5%, giá trị gia tăng thuần giữ lại 9% (~1,73 triệu USD).
#  - VnBusiness 19/9/2023: NSLĐ VN năm 2022 (PPP 2017) bằng 64,8% Thái Lan, 59% Trung Quốc, 24,7% Hàn Quốc.
#  - UN News 4/9/2024 (ILO): thế giới 2004–2024 sản lượng mỗi giờ làm +58%, thu nhập lao động +53%.
#  - Thị trường Tài chính Tiền tệ 3/12/2026 (Cục Thống kê; đã mở ở lượt 24/12): CPI bình quân 11 tháng 2026 +4,44%.
#  - Cục Thống kê (nso.gov.vn) 3/10/2026: lao động phi chính thức 9 tháng 2026 61,5%, giảm 2,0 điểm % so cùng kỳ.
# Em tự tính: 59,3/102,7 = 57,7% (báo cáo ghi 57,8% do làm tròn); 67,8 - 57,8 = 10 điểm; 102,7 x 67,8% = 69,6 -> hơn 59,3 khoảng 10,3 triệu đ/người/năm (giá so sánh); ví dụ giả định chị Duyên: 300 -> 400 bo mạch/ca = +33%, lương hợp đồng 6.000.000 -> 6.720.000 = +12% (3 năm);
#   mốc phép thử C 'từ 10%' = giá cả 4,44% + nhịp năng suất bình quân 5,24% = 9,7%, làm tròn (mốc tự soi).
# Chị Duyên, Đạt, anh Khoa là nhân vật minh hoạ; số của xưởng, phiếu lương là ví dụ giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261225_0102'
KEY = 'CH3012NL'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
KCN = 'File:Song Cong 1 Industrial Park 1.jpg'
CHO = 'File:Hanoi - Vegetables for sale.jpg'
COM = 'File:White_rice_at_a_restaurant.jpg'
XE = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
XE2 = 'File:Lascar Ho Chi Minh City - The capital of motorbikes (4607953274).jpg'
PHO = 'File:Old Quarter street scene, Hanoi (9) (38441045676).jpg'
NHA = 'File:Haiphong industrial park and docks in 2015 02.jpg'
BKK = 'File:Bangkok_-_City_skyline_at_sunset.JPG'
BKK2 = 'File:Pho Restaurant, Hanoi, Vietnam (8120871726).jpg'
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

DUYEN = 'trang'; DAT = 'hung'; KHOA = 'cuong'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('2024: MỖI NGƯỜI LÀM RA 103 TR', 'THU NHẬP THỰC TẾ 59 TRIỆU'), cols=CC, noti=dict(gio='20:10', ngay='Thứ Năm 24/12', items=[
        ('Tin tức', 'Tóm tắt theo VnExpress · 24/12/2026', 'Năm 2024: năng suất gần 103 triệu đồng/lao động, thu nhập thực tế 59,3 triệu', V_),
        ('Tin nhắn', 'Đạt (em trai)', 'Chị ơi, thế phần còn lại đi đâu?', G_)]),
      say=("Ba năm nay anh chị làm nhanh hơn, mà lương có tăng kịp không? "
           "Tối thứ Năm, chị Duyên, ba mươi tám tuổi, công nhân điện tử ở Thái Nguyên, đọc một mẩu tin. "
           "Năm hai nghìn không trăm hai mươi tư, bình quân một người lao động làm ra gần một trăm linh ba triệu đồng. Thu nhập thực tế chỉ hơn năm mươi chín triệu.")),
 dict(k='bignum', short=True, anh=KCN, cap=('CỨ 100 ĐỒNG LÀM RA', 'NGƯỜI LÀM NHẬN 58 ĐỒNG'), cols=CR,
      value=58, fmt='{:,.0f}', unit=' ĐỒNG', top='PHẦN VỀ NGƯỜI LÀM TRONG 100 ĐỒNG LÀM RA, NĂM 2024', sub='Năm 2010 là 68 đồng · Cục Thống kê và ILO', col=V_,
      say=("Cứ một trăm đồng làm ra, người làm nhận khoảng năm mươi tám đồng. Mười bốn năm trước là gần sáu mươi tám đồng. "
           "Mười đồng ấy đi đâu? Câu trả lời khác điều nhiều người vẫn nghĩ. Cuối phim có phép thử năm phút với phiếu lương nhà mình.")),
 D3('pk', (DUYEN, 'dienthoai', 'worried'), (DAT, 'noi', 'worried'), 'TỐI THỨ NĂM 24/12 · PHÒNG TRỌ, THÁI NGUYÊN', ('"CHỊ LÀM NHANH HƠN HẲN', 'SAO LƯƠNG NHÍCH ÍT THẾ?"'),
    ("Em trai chị, Đạt, hai mươi chín tuổi, thợ xây, sang ăn cơm. Đạt hỏi: chị làm nhanh hơn hẳn ba năm trước, sao lương nhích ít thế? "
     "Chị Duyên không trả lời được. Chị mở ngăn kéo, lấy hai tờ phiếu lương cách nhau ba năm.")),
 dict(k='checklist', anh=XE, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Chiếc máy ở chuyền chị Duyên', V_), ('2. Tờ nhãn trên thùng hàng', V_), ('3. Chiếc cặp giấy tờ của Đạt', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, chiếc máy ở chuyền chị Duyên. "
           "Hai, tờ nhãn dán trên thùng hàng trong xưởng. Ba, chiếc cặp giấy tờ của Đạt.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Năng suất là gì, thu nhập là gì?', cap=('2010 ĐẾN 2024', 'HAI ĐƯỜNG CÙNG LÊN, LỆCH NHAU'), cols=CC, moc=True, giay=dict(
        tieu_de='NĂNG SUẤT VÀ THU NHẬP, MỖI NGƯỜI MỘT NĂM', so='Cục Thống kê và ILO, 12/2026 · đã bỏ phần giá cả tăng', dau='TIN THẬT', dieu=[
        ('Năng suất 2010', '50,2 TRIỆU Đ'), ('Năng suất 2024', '102,7 TRIỆU Đ'), ('Thu nhập thực tế 2010', '34,1 TRIỆU Đ'), ('Thu nhập thực tế 2024', '59,3 TRIỆU Đ')]),
      say=("Năng suất lao động là giá trị mới một người làm ra trong một năm, sau khi trừ tiền nguyên liệu. "
           "Mười bốn năm, năng suất tăng hơn gấp đôi. Thu nhập thực tế, tức thu nhập đã bỏ phần giá cả tăng, cũng tăng, nhưng chậm hơn.")),
 dict(k='bars', anh=HN, cap=('NĂNG SUẤT TĂNG 104%', 'THU NHẬP TĂNG 74%'), cols=CC, moc=True,
      top='MỨC TĂNG 2010–2024, ĐÃ BỎ PHẦN GIÁ CẢ TĂNG · CỤC THỐNG KÊ VÀ ILO',
      bars=[('Năng suất', 104.4, V_, '+104,4%'), ('Thu nhập', 74.2, G_, '+74,2%')],
      say=("Năng suất tăng khoảng một trăm linh bốn phần trăm. Thu nhập tăng khoảng bảy mươi tư phần trăm. "
           "Nói công bằng: đời sống người làm có khá lên. Chỉ là phần của họ trong chiếc bánh nhỏ lại.")),
 dict(k='text', anh=CHO, cap=('59 TRIỆU LÀ GIÁ ĐÃ BỎ LẠM PHÁT', 'KHÔNG PHẢI TIỀN TRÊN PHIẾU'), cols=CC,
      say=("Anh chị đừng lấy năm mươi chín triệu so thẳng với phiếu lương nhà mình. Con số ấy đã quy về giá cũ, nên thấp hơn tiền mặt đang nhận. "
           "Nó cũng tính chung cả người làm công lẫn người tự làm, như bác bán hàng, anh xe ôm.")),
 dict(k='giay', cap=('NẾU PHẦN CHIA VẪN NHƯ 2010', 'MỖI NGƯỜI THÊM 10 TRIỆU/NĂM'), cols=CR, moc=True, giay=dict(
        tieu_de='NẾU NGƯỜI LÀM VẪN NHẬN 67,8 ĐỒNG TRÊN 100 ĐỒNG', so='Em tự tính từ số Cục Thống kê và ILO · năng suất giữ như 2024', dau='EM TÍNH', dieu=[
        ('102,7 triệu x 67,8%', '69,6 TRIỆU Đ'), ('Thu nhập thực tế 2024', '59,3 TRIỆU Đ'), ('Chênh một người một năm', 'KHOẢNG 10,3 TRIỆU Đ')]),
      say=("Đổi ra tiền cho dễ thấy. Nếu phần chia vẫn như mười bốn năm trước, và năng suất vẫn như bây giờ, thu nhập mỗi người đã là gần bảy mươi triệu. "
           "Tức hơn hiện nay khoảng mười triệu đồng một năm, tính theo giá đã bỏ phần tăng. Đây là phép tính của em, để anh chị hình dung khoảng chênh lớn cỡ nào.")),
 dict(k='noti', cap=('MƯỜI TRIỆU MỘT NĂM', 'ĐẠT NHẮN LÚC GẦN NỬA ĐÊM'), cols=CC, moc=True, noti=dict(gio='23:20', ngay='Thứ Năm 24/12', items=[
        ('Tin nhắn', 'Đạt (em trai)', 'Mười triệu là gần đủ tiền em học nghề', G_), ('Tin nhắn', 'Đạt (em trai)', 'Chị chụp xưởng chị cho em xem với', G_)]),
      say=("Gần nửa đêm, Đạt nhắn: mười triệu, gần đủ tiền em học nghề. Rồi Đạt nhờ chị mai chụp cho xem chỗ chị làm.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Hai tờ phiếu cách nhau ba năm', cap=('HÀNG LÀM RA TĂNG 33%', 'LƯƠNG HỢP ĐỒNG TĂNG 12%'), cols=CR, moc=True, giay=dict(
        tieu_de='SỔ TAY CHỊ DUYÊN (VÍ DỤ GIẢ ĐỊNH)', so='Tháng 11/2023 so với tháng 11/2026', dau='SỔ TAY', dieu=[
        ('Bo mạch mỗi ca, 2023', '300 CÁI'), ('Bo mạch mỗi ca, 2026', '400 CÁI'), ('Lương hợp đồng 2023', '6.000.000 Đ'), ('Lương hợp đồng 2026', '6.720.000 Đ')]),
      say=("Đây là sổ tay của chị Duyên, em lấy làm ví dụ. Ba năm, số bo mạch mỗi ca từ ba trăm lên bốn trăm cái, tức thêm khoảng ba mươi ba phần trăm. "
           "Lương hợp đồng chỉ thêm mười hai phần trăm.")),
 dict(k='chat', cap=('ẢNH CHỤP TRONG XƯỞNG', 'SÁNG THỨ SÁU 25/12'), cols=CC, moc=True, chat=dict(ten='Đạt', tv='Đang hoạt động', gio='09:15', mau=G_, msgs=[
        ('me', 'Chuyền chị đây. Ảnh 1: chiếc máy, chạy từ năm ngoái'), ('me', 'Ảnh 2: thùng hàng, có dán tờ nhãn'), ('Đạt', 'Chiều gặp em tính tiếp')]),
      say=("Sáng thứ Sáu, chị gửi em trai hai tấm ảnh. Một tấm chụp chiếc máy ở chuyền, chạy từ năm ngoái. "
           "Một tấm chụp thùng hàng cạnh lối đi, có dán tờ nhãn. Đạt chỉ nhắn lại: chiều gặp rồi em tính tiếp.")),
 D3('cf', (DUYEN, 'noi', 'worried'), (KHOA, 'noi', 'smile'), 'TRƯA THỨ SÁU 25/12 · QUÁN CÀ PHÊ CỔNG KHU CÔNG NGHIỆP', ('"HỎI AI CŨNG BẢO', 'TẠI ÔNG CHỦ"'),
    ("Tan ca, chị Duyên ngồi quán cà phê cổng khu công nghiệp với anh Khoa, làm cùng xưởng. "
     "Chị kể chuyện hai tờ phiếu. Anh Khoa cười: ở xưởng này, hỏi ai cũng bảo tại ông chủ. Chị hỏi lại: thế anh nghĩ sao? Anh Khoa chỉ khuấy cốc cà phê.")),
 D3('cf', (DUYEN, 'dienthoai', 'worried'), (KHOA, 'noi', 'worried'), 'TRƯA THỨ SÁU 25/12 · QUÁN CÀ PHÊ CỔNG KHU CÔNG NGHIỆP', ('ANH KHOA NHÌN HAI TẤM ẢNH', 'RỒI IM LẶNG'),
    ("Chị đưa anh xem hai tấm ảnh. Anh Khoa nhìn lâu, rồi chỉ bảo: em giữ hai tấm này lại. "
     "Chị hỏi giữ làm gì, anh đứng dậy trả tiền nước."), nguoc=True),
 dict(k='giay', cap=('NGÀNH XÂY DỰNG CỦA ĐẠT', 'PHẦN NGƯỜI LÀM: 73 XUỐNG 50'), cols=CR, moc=True, giay=dict(
        tieu_de='PHẦN NGƯỜI LÀM NHẬN TRONG 100 ĐỒNG LÀM RA', so='Cục Thống kê và ILO, 12/2026', dau='TIN THẬT', dieu=[
        ('Xây dựng, năm 2010', '72,9 ĐỒNG'), ('Xây dựng, năm 2024', '49,5 ĐỒNG'), ('Chế biến, chế tạo, tiện ích 2024', 'KHOẢNG 64 ĐỒNG')]),
      say=("Còn ngành xây dựng của Đạt thì sao? Năm hai nghìn không trăm mười, cứ một trăm đồng làm ra, người làm nhận gần bảy mươi ba đồng. "
           "Mười bốn năm sau, chưa tới năm mươi đồng. Điều này nghĩa là gì với túi tiền? Công trình làm nhanh hơn, mà ngày công nhích chậm hơn nhiều.")),
 dict(k='text', anh=NHA, cap=('KHAI KHOÁNG THÌ NGƯỢC LẠI', 'THU NHẬP 36%, NĂNG SUẤT 19%'), cols=CC,
      say=("Cũng có ngành đi ngược. Khai khoáng, tức khai thác than, dầu, quặng: thu nhập tăng khoảng ba mươi sáu phần trăm, còn năng suất chỉ tăng khoảng mười chín phần trăm. "
           "Nhưng đây là ngành ít người, số lên xuống mạnh, nên chỉ cho thấy không phải ngành nào cũng giống nhau.")),
 D3('nh', (DUYEN, 'noi', 'smile'), (DAT, 'noi', 'worried'), 'CHIỀU THỨ SÁU 25/12 · QUẦY GIAO DỊCH, THÁI NGUYÊN', ('"CHÁU MUỐN VAY', 'TIỀN HỌC NGHỀ CHO EM"'),
    ("Chiều thứ Sáu, hai chị em ra quầy giao dịch hỏi vay tiền cho Đạt học nghề. "
     "Nhân viên xin xem giấy tờ. Đạt đặt lên quầy chiếc cặp cũ, mở ra, lật từng ngăn."), nv=True),
 D3('nh', (DUYEN, 'noi', 'worried'), (DAT, 'noi', 'worried'), 'CHIỀU THỨ SÁU 25/12 · QUẦY GIAO DỊCH, THÁI NGUYÊN', ('"ĐỂ HÔM KHÁC', 'CHÁU QUAY LẠI Ạ"'),
    ("Nhân viên xem xong, hẹn Đạt hôm khác quay lại. Đạt gấp cặp, không nói gì. "
     "Ra tới cửa, chị Duyên mới hỏi: trong cặp có những gì? Đạt bảo: về nhà em nói."), nguoc=True, nv=True),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Nước khác thì sao?', cap=('CẢ THẾ GIỚI CŨNG LỆCH', '20 NĂM: 58% VÀ 53%'), cols=CC, moc=True, giay=dict(
        tieu_de='THẾ GIỚI 2004–2024 · BÁO CÁO CỦA ILO', so='UN News 4/9/2024 · tính theo giờ làm việc', dau='TIN CŨ 2024', dieu=[
        ('Làm ra mỗi giờ', 'TĂNG 58%'), ('Thu nhập của người làm', 'TĂNG 53%'), ('Khoảng lệch', '5 ĐIỂM PHẦN TRĂM')]),
      say=("Chuyện này có riêng ở mình không? Không. Tổ chức Lao động Quốc tế, cơ quan của Liên Hợp Quốc về việc làm, từng tính cho cả thế giới. "
           "Hai mươi năm, giá trị làm ra mỗi giờ tăng năm mươi tám phần trăm, thu nhập của người làm tăng năm mươi ba phần trăm.")),
 dict(k='bars', anh=BKK, cap=('MỘT NGƯỜI VIỆT LÀM RA', 'SO VỚI MỘT NGƯỜI NƯỚC KHÁC'), cols=CC, moc=True,
      top='NĂNG SUẤT VIỆT NAM SO VỚI TỪNG NƯỚC, NĂM 2022, THEO SỨC MUA · VNBUSINESS 19/9/2023',
      bars=[('So với Thái Lan', 64.8, G_, '64,8%'), ('So Trung Quốc', 59, V_, '59%'), ('So với Hàn Quốc', 24.7, R_, '24,7%')],
      say=("Còn mức làm ra thì mình vẫn đi sau. Sức mua là cách tính đã bù chênh lệch giá giữa các nước. Theo cách ấy, năm hai nghìn không trăm hai mươi hai, "
           "một người Việt làm ra bằng gần sáu mươi lăm phần trăm người Thái, và gần hai mươi lăm phần trăm người Hàn.")),
 dict(k='text', anh=BKK2, cap=('BÁNH NHỎ HƠN', 'PHẦN CẮT MỎNG HƠN NĂM 2010'), cols=CC,
      say=("Hiểu nôm na: chiếc bánh của mình còn nhỏ hơn, mà miếng cắt cho người làm mỏng hơn năm hai nghìn không trăm mười. Năm hai nghìn không trăm hai mươi tư mới nhích lên một chút. "
           "Em chưa tìm được bảng cùng một cách đo cho từng nước về phần lương, nên em không xếp hạng ai hơn ai.")),
 dict(k='checklist', anh=HCM, cap=('VIỆT NAM VÀ THẾ GIỚI', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: thu nhập có tăng', V_), ('Giống: tăng chậm hơn năng suất', V_), ('Khác: mình tăng nhanh hơn', G_), ('Khác: mình đi từ mức thấp hơn', G_)],
      say=("Hai điểm giống: thu nhập đều có tăng, và đều tăng chậm hơn năng suất. "
           "Hai điểm khác: năng suất nước mình tăng nhanh hơn hẳn bình quân thế giới, còn Việt Nam đi lên từ mức thấp hơn. "
           "Cách đo hai bên không trùng nhau, nên em chỉ so hướng đi, không trừ thẳng hai con số.")),
 D3('pk', (DUYEN, 'noi', 'worried'), (DAT, 'noi', 'worried'), 'TỐI THỨ SÁU 25/12 · PHÒNG TRỌ', ('CHIẾC MÁY? TỜ NHÃN?', 'CHIẾC CẶP CỦA ĐẠT?'),
    ("Tối đó, chị Duyên viết ba câu sau tờ phiếu lương. Chiếc máy thì liên quan gì tới phiếu lương? "
     "Tờ nhãn trên thùng hàng nói điều gì? Và sao Đạt cứ im lặng về chiếc cặp?")),
 # ---- Chương 4
 D3('vp', HUY, (DUYEN, 'noi', 'worried'), 'CHIỀU CHỦ NHẬT 27/12 · VĂN PHÒNG', ('"PHẦN CHÊNH ẤY', 'CÓ PHẢI CHỦ GIỮ HẾT KHÔNG?"'),
    ("Chiều Chủ nhật, hai chị em ghé văn phòng em. Chị Duyên hỏi thẳng: phần chênh ấy có phải chủ giữ hết không? "
     "Em xin ghép ba chi tiết theo đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (DUYEN, 'noi', 'worried'), 'CHI TIẾT 1 · CHIẾC MÁY Ở CHUYỀN', ('CHI TIẾT 1: VỐN GÓP 47,3%', 'CHẤT LƯỢNG LAO ĐỘNG 14,4%'),
    ("Chi tiết một, chiếc máy. Một trăm bo mạch tăng thêm phần lớn nhờ máy mới, mà máy là tiền vốn bỏ ra. "
     "Báo cáo tính cho cả nước: vốn góp hơn bốn mươi bảy phần trăm vào tăng trưởng, còn chất lượng lao động, tức tay nghề, góp hơn mười bốn phần trăm. "
     "Máy làm ra thêm thì phần thêm phải trả tiền máy trước: khấu hao, tức tiền máy hao mòn, rồi lãi vay."), nguoc=True),
 dict(k='giay', cap=('TĂNG TRƯỞNG ĐẾN TỪ ĐÂU?', 'BÌNH QUÂN 2011–2024'), cols=CC, moc=True, giay=dict(
        tieu_de='AI GÓP BAO NHIÊU VÀO TĂNG TRƯỞNG CẢ NƯỚC', so='Cục Thống kê và ILO · VnBusiness 16/12/2026', dau='TIN THẬT', dieu=[
        ('Vốn: máy móc, nhà xưởng', '47,3%'), ('Tổ chức, công nghệ tốt hơn', '29,7%'), ('Tay nghề người làm', '14,4%'), ('Thêm người làm', '8,6%')]),
      say=("Anh chị nhìn bảng này: phần của tiền vốn đứng đầu, phần của tay nghề đứng thứ ba. "
           "Vậy muốn lương đuổi kịp, tay nghề phải góp nhiều hơn, chứ không chỉ đứng nhanh hơn bên cạnh máy.")),
 D3('vp', HUY, (DUYEN, 'noi', 'worried'), 'CHI TIẾT 2 · TỜ NHÃN TRÊN THÙNG HÀNG', ('CHI TIẾT 2: ĐƠN LẮP RÁP', 'CHỈ GIỮ LẠI 9% GIÁ TRỊ'),
    ("Chi tiết hai, tờ nhãn trên thùng hàng: linh kiện nhập khẩu. Xưởng chị lắp ráp từ đồ người khác làm. "
     "Lãnh đạo Hiệp hội Công nghiệp hỗ trợ nêu một ví dụ: đơn hàng lắp ráp hơn mười chín triệu đô la, giá trị doanh nghiệp giữ lại chỉ chín phần trăm.")),
 dict(k='giay', cap=('MỘT ĐƠN HÀNG LẮP RÁP', 'TIỀN NẰM Ở ĐÂU?'), cols=CC, moc=True, giay=dict(
        tieu_de='VÍ DỤ ĐƠN HÀNG LẮP RÁP 19,2 TRIỆU USD', so='Hiệp hội Công nghiệp hỗ trợ VN nêu · VIR 17/12/2026', dau='TIN THẬT', dieu=[
        ('Linh kiện nhập khẩu', 'TỚI 55%'), ('Vật liệu (70% của 45% còn lại)', 'GẦN 32%'), ('Giá trị giữ lại sau khấu hao', '9%'), ('Tính ra tiền', 'KHOẢNG 1,73 TRIỆU USD')]),
      say=("Hơn nửa trả cho linh kiện nhập, gần ba mươi hai phần trăm nữa trả vật liệu. Trừ thêm hao mòn máy, chỉ còn chín phần trăm để chia cho lương, lãi và thuế. "
           "Đây là một ví dụ, không phải bình quân cả ngành. Nhưng nó cho thấy: miếng giữ lại mỏng thì khó chia lương dày. "
           "Chi tiết này không nằm trong khoảng chênh một trăm linh ba và năm mươi chín. Nó cho biết vì sao chiếc bánh của xưởng nhỏ ngay từ đầu.")),
 D3('vp', HUY, (DAT, 'noi', 'worried'), 'CHI TIẾT 3 · CHIẾC CẶP CỦA ĐẠT', ('CHI TIẾT 3: CỨ 3 NGƯỜI', 'GẦN 2 LÀM PHI CHÍNH THỨC'),
    ("Chi tiết ba, chiếc cặp của Đạt. Trong cặp không có tờ hợp đồng lao động nào. "
     "Cả nước, cứ ba người đi làm thì gần hai người là lao động phi chính thức, hiểu đơn giản là việc làm không được hợp đồng và bảo hiểm che chở đầy đủ. "
     "Tỷ lệ này đang giảm, và báo cáo không nói đó là nguyên nhân. Em chỉ nói chuyện của Đạt: không giấy tờ thì khó mặc cả. Công trình xong sớm, Đạt vẫn lĩnh đúng giá ngày công đã nói miệng."), nguoc=True),
 D3('vp', HUY, (DUYEN, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA CHỊ DUYÊN', ('KHÔNG AI GIỮ HẾT', 'PHẦN CHÊNH CHIA BỐN CHỖ'),
    ("Vậy em trả lời thẳng. Không phải chủ giữ hết. Phần ngoài thu nhập người làm chia cho bốn chỗ: hao mòn máy móc, lãi vay, thuế, và lợi nhuận của chủ. "
     "Báo cáo không tách riêng từng chỗ, nên em không đoán chỗ nào lớn nhất. "
     "Điều này nghĩa là gì với túi tiền anh chị? Làm nhanh hơn chưa đủ, phải chứng minh được phần nhanh ấy là của mình.")),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường cho hai chị em', anh=PHO, cap=('3 CON ĐƯỜNG', 'ĐỂ LƯƠNG ĐUỔI KỊP'), cols=CC, moc=True,
      cards=[('GHI SỔ SẢN LƯỢNG', 'Trước và nay làm bao nhiêu', 'Đưa công đoàn thương lượng'), ('HỌC VẬN HÀNH MÁY', 'Từ người đứng cạnh máy', 'Thành người chỉnh máy'), ('ĐÒI TỜ HỢP ĐỒNG', 'Đạt hỏi chủ thầu', 'Ngày công ghi trên giấy')],
      say=("Em không chọn thay hai chị em. Một, ghi sổ sản lượng, rồi nhờ công đoàn, tức tổ chức đại diện người lao động, mang ra thương lượng. "
           "Hai, học vận hành máy, để từ người đứng cạnh máy thành người chỉnh máy. "
           "Ba, Đạt hỏi chủ thầu một tờ hợp đồng, ghi rõ giá ngày công.")),
 dict(k='call', cap=('"ANH KÝ GIẤY', 'CHO EM NHÉ?"'), cols=CC, moc=True, call=dict(ten='Chủ thầu', phu='Đang gọi', mau=G_, loi=[
        'Anh ký hợp đồng cho em nhé?', 'Mai qua lán, anh em mình nói']),
      say=("Tối Chủ nhật, Đạt gọi cho chủ thầu, hỏi một câu mà mấy năm nay chưa dám hỏi. Đầu dây bên kia im một lúc, rồi hẹn sáng mai qua lán.")),
 dict(k='noti', cap=('GIÁ CẢ NĂM NAY', '11 THÁNG TĂNG 4,44%'), cols=CR, moc=True, noti=dict(gio='21:30', ngay='Chủ Nhật 27/12', items=[
        ('Tin tức', 'Tóm tắt theo Thị trường Tài chính Tiền tệ · 3/12/2026', 'Cục Thống kê: CPI bình quân 11 tháng năm 2026 tăng 4,44% so với cùng kỳ', V_),
        ('Tin nhắn', 'Chị Duyên', 'Phiếu lương nhà mình có qua nổi mốc này không?', G_)]),
      say=("Trước khi làm phép thử, anh chị nhớ một mốc. Mười một tháng năm nay, giá tiêu dùng bình quân tăng hơn bốn phẩy bốn phần trăm. "
           "Lương tăng ít hơn mức ấy thì cầm nhiều tiền hơn mà mua được ít hơn.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=COM, cap=('PHÉP THỬ 5 PHÚT', 'LƯƠNG NAY SO VỚI NĂM NGOÁI'), cols=CC, moc=True,
      items=[('A. Tăng dưới 4,4%', R_), ('B. Tăng từ 4,4% đến dưới 10%', V_), ('C. Tăng từ 10% trở lên', G_)],
      say=("Phép thử cho nhà mình: lấy phiếu lương tháng này đặt cạnh phiếu cùng tháng năm ngoái, xem tăng bao nhiêu phần trăm. "
           "A, dưới bốn phẩy bốn phần trăm: lương đang thua giá cả năm nay. B, hơn giá cả, nhưng chưa theo kịp nhịp năng suất chung. "
           "C, từ mười phần trăm trở lên: cả giá cả lẫn năng suất đều theo kịp. Đây là mốc tự soi, không phải chuẩn của cơ quan nào.")),
 dict(k='checklist', anh=XE2, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRONG NĂM 2027'), cols=CC, moc=True,
      items=[('Số hàng mỗi ca của chính mình', V_), ('Lương hợp đồng, trừ tăng ca ra', V_), ('Báo cáo năng suất lần tới', V_)],
      say=("Ba điều nên theo dõi. Một, số hàng mỗi ca của chính mình, ghi lại hằng tháng. "
           "Hai, dòng lương hợp đồng, đừng chỉ nhìn tiền tăng ca. Ba, báo cáo năng suất lần tới, xem phần người làm có nhích lên từ mức năm mươi tám đồng không.")),
 dict(k='noti', cap=('TIN NHẮN TỪ CÔNG ĐOÀN', 'SÁNG THỨ HAI 28/12'), cols=CC, moc=True, noti=dict(gio='10:05', ngay='Thứ Hai 28/12', items=[
        ('Tin nhắn', 'Công đoàn xưởng', 'Chị gửi sổ sản lượng, tháng Một họp thương lượng lương', G_)]),
      say=("Sáng thứ Hai, công đoàn xưởng nhắn chị Duyên: chị gửi sổ sản lượng lên nhé, tháng Một có buổi họp thương lượng lương.")),
 D3('cf', (DUYEN, 'noi', 'relief'), (DAT, 'noi', 'smile'), 'KẾT · CHIỀU THỨ BA 29/12 · QUÁN CÀ PHÊ', ('TỜ GIẤY ĐẦU TIÊN', 'TRONG CHIẾC CẶP CŨ'),
    ("Chiều thứ Ba, Đạt đặt chiếc cặp cũ lên bàn cà phê. Trong ngăn trống nay có một tờ giấy ghi giá ngày công, có chữ ký hai bên. "
     "Chị Duyên thì ghi thêm một dòng vào sổ: hôm nay, bốn trăm cái."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'LƯƠNG NHÀ ANH CHỊ TĂNG BAO NHIÊU'), cols=CC,
      say=("So với cùng tháng năm ngoái, lương nhà anh chị tăng bao nhiêu? A, dưới bốn phẩy bốn phần trăm. B, từ mức đó đến dưới mười. Hay C, từ mười phần trăm trở lên? "
           "Và phần làm nhanh hơn của anh chị, ai đang giữ?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Năng Suất 103 Triệu, Thu Nhập 59 Triệu: Chênh Về Đâu?'
MT = ("Năm 2024, bình quân một người lao động Việt Nam làm ra 102,7 triệu đồng, còn thu nhập thực tế là 59,3 triệu (giá so sánh, đã bỏ phần giá cả tăng). Từ 2010, năng suất tăng 104,4%, thu nhập tăng 74,2%. "
      "Vì sao năng suất lao động tăng mà lương không tăng tương xứng, và Việt Nam so với nước khác ra sao? "
      "Chuyện chị Duyên, 38 tuổi, công nhân điện tử ở Thái Nguyên, và em trai tên Đạt, thợ xây. Ba chi tiết và một phép thử 5 phút với phiếu lương nhà mình. "
      "Sổ tay, phiếu lương trong chuyện là ví dụ giả định để minh hoạ cách tính.\n\n"
      "Nguồn số liệu:\n"
      "• Cục Thống kê và ILO, báo cáo “Năng suất, việc làm và tăng trưởng của Việt Nam giai đoạn 2010–2024” (12/2026): năng suất, thu nhập thực tế (gồm người hưởng lương và người tự làm), số theo ngành\n"
      "• VnBusiness 16/12/2026; VnExpress 24/12/2026: tóm tắt báo cáo trên\n"
      "• Vietnam Investment Review 17/12/2026: ví dụ đơn hàng của Hiệp hội Công nghiệp hỗ trợ Việt Nam\n"
      "• VnBusiness 19/9/2023: năng suất lao động Việt Nam năm 2022 so với các nước, theo sức mua (PPP 2017)\n"
      "• UN News 4/9/2024 (ILO): thế giới 2004–2024, sản lượng mỗi giờ làm việc tăng 58%, thu nhập lao động tăng 53%\n"
      "• Thị trường Tài chính Tiền tệ 3/12/2026 (Cục Thống kê): CPI bình quân 11 tháng 2026 tăng 4,44%\n"
      "• Cục Thống kê 3/10/2026: tỷ lệ lao động có việc làm phi chính thức 9 tháng 2026 là 61,5%, giảm 2 điểm phần trăm so với cùng kỳ\n"
      "• Em tự tính: 100 đồng làm ra có khoảng 58 đồng là thu nhập người làm (năm 2010 khoảng 68 đồng); nếu tỷ lệ vẫn 67,8% thì thu nhập 2024 là 102,7 x 67,8% = 69,6 triệu, hơn khoảng 10,3 triệu. Mốc A/B/C là mốc tự soi: 4,4% theo giá cả 11 tháng 2026; 10% là giá cả cộng nhịp tăng năng suất bình quân 5,24%/năm (2010–2024), làm tròn. "
      "Số thế giới tính theo giờ, số Việt Nam tính theo người, kỳ khác nhau nên chỉ so hướng.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-30', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 30/12 10:00 đã đủ thì chuyển ngày kế tiếp (kiểm lại: Cục Thống kê đã công bố CPI cả năm 2026 chưa – nếu có thì thay mốc 4,4% ở phép thử)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['năng suất lao động', 'năng suất lao động Việt Nam', 'lương không tăng', 'thu nhập người lao động', 'ILO', 'Cục Thống kê', 'lương công nhân điện tử', 'năng suất Việt Nam so với Thái Lan', 'phiếu lương', 'chứng khoán Huy Nguyễn'],
    bia_hook=['LÀM RA 103TR', 'NHẬN 59TR'], badge='MỖI NGƯỜI, NĂM 2024', bia_anh=HN,
    bia_hook_b=['LÀM TĂNG 104%', 'TIỀN TĂNG 74%'], badge_b='VIỆT NAM 2010–2024',
    bia_hook_c=['LÀM NHANH HƠN', 'SAO CHƯA GIÀU?'], badge_c='HAI TỜ PHIẾU LƯƠNG',
    reel_hook='LÀM RA 103 TRIỆU, NHẬN 59 TRIỆU|PHẦN CHÊNH VỀ ĐÂU???',
    fb_post=("Năm 2024, một người lao động Việt Nam làm ra bình quân 102,7 triệu đồng, thu nhập thực tế 59,3 triệu – theo Cục Thống kê và ILO.\n"
             "👉 Từ 2010, năng suất tăng 104%, thu nhập tăng 74%. Phần chênh về đâu, có phải chủ giữ hết?\n👉 Người Thái, người Hàn làm ra gấp mấy lần mình?\n"
             "Ba chi tiết và một phép thử 5 phút với phiếu lương nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: NĂNG SUẤT TĂNG, LƯƠNG TĂNG CHẬM (NV1 25/12/2026). %d cảnh 3D.\n" % n3 +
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
