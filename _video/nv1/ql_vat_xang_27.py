# -*- coding: utf-8 -*-
# NV1 25/12/2026 – VIDEO DÀI kênh chính "Giá Xăng 2027: Đề Xuất VAT 10%, Mỗi Lít Thêm 1.900 Đồng?" (KEY CH3012VX, lô 20261225_0101, đăng thứ Tư 30/12/2026 07:00)
# Góc: SỐ LÍT XĂNG CỦA NHÀ x mức tăng dự kiến. Khác CH2012XG (giá dầu, giá xăng giảm). Mốc truyện: thứ Sáu 25/12 -> thứ Ba 29/12/2026.
# Nguồn (mở trang 25/12/2026; bài VnExpress 5159291 NV1 giao KHÔNG mở được từ máy này – HTTP 406 – nên dùng các báo dưới, cùng một dự thảo):
#  - Dân trí 23/12/2026: dự thảo Nghị quyết của Bộ Tài chính. PA1 (Bộ chọn): thuế NK 0% + BVMT 0 đ/lít tới hết 31/3/2027, thu lại VAT 10% -> xăng +~1.900 đ/lít, diesel +~2.400, CPI +~0,25%.
#    PA2: thêm BVMT 1.000 đ/lít xăng + VAT 10% -> xăng +~3.000, diesel +~2.400, CPI +~0,33%.
#  - Báo Lào Cai 23/12/2026: Bộ Tài chính đang lấy ý kiến; VAT 10% từ 1/1/2027 với xăng, diesel, dầu hỏa, mazut, nhiên liệu bay; cùng mức tăng 1.900/2.400.
#  - LuatVietnam 24/12/2026: đề xuất áp lại sau 9 tháng không áp dụng; doanh nghiệp mua xăng dầu phục vụ SXKD được khấu trừ; mức thật tùy giá lúc điều hành.
#  - CafeF 24/12/2026 15:36: kỳ 24/12: E10RON95-III 18.631 (+587), E5RON92 17.903 (+561), diesel 22.357 (+169). Còn kỳ thứ Năm 31/12 (ra SAU giờ đăng).
#  - Văn bản gốc NQ 43/2026/NQ-CP (datafiles.chinhphu.vn): kéo dài ưu đãi BVMT, VAT (theo NQ 19/2026/QH16) với xăng dầu, hiệu lực 1/10 đến hết 31/12/2026.
#  - NQ 45/2026/NQ-CP: TTĐB xăng 0% từ 1/11/2026 đến hết 31/3/2027 (Báo Văn hóa 10/12/2026); 0h 1/11 E10 giảm 1.575 (VietnamPlus 31/10/2026 – đã mở ở CH2012XG).
#  - Khi hết hạn: BVMT xăng (trừ etanol) 4.000 đ/lít theo NQ 579/2018/UBTVQH14 (LuatVietnam 23/10/2018; VnExpress 17/10/2025); VAT 10% từ 1/1/2027 (LuatVietnam 8/12/2026) – nguồn đã mở ở CH2012XG 19/12/2026.
#  - Lần trước: Tạp chí Kinh tế - Tài chính 1/7/2026 00:18 (+ Thương hiệu & Công luận 2/7/2026): 0h 1/7 E10 21.203 (+1.287), diesel 21.866 không đổi; TTĐB E10 7% từ 1/7/2026. Bài đặt hai việc cùng ngày, không nói nhân quả -> lời đọc cũng chỉ nói "ngay hôm ấy".
# EM TỰ TÍNH: BVMT xăng E10 = 4.000 x 90% = 3.600 (etanol không chịu thuế); 18.631 x 10% = 1.863; 70 x 1.900 = 133.000; 15 x 1.900 = 28.500; 85 x 1.900 = 161.500; 85 x 3.000 = 255.000 (chênh 93.500); 85 x 18.631 = 1.583.635; 161.500/18.631 = 8,7 lít;
#   161.500/500.000 = 32,3%; 20 lít x 1.900 = 38.000; 50.000/18.631 = 2,68 lít; 21.203 - 1.287 = 19.916; rổ chi 10 triệu x 0,25% = 25.000; 30 x 1.900 = 57.000; 80 x 1.900 = 152.000.
#   70 lít/tháng: khoảng 120 km/ngày x 26 ngày x 2,2 lít/100 km = 68,6 (làm tròn). Mọi số của gia đình là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261225_0101'
KEY = 'CH3012VX'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
KCN = 'File:Song Cong 1 Industrial Park 1.jpg'
KCN2 = 'File:Haiphong industrial park and docks in 2015 02.jpg'
CHO = 'File:Hanoi - Vegetables for sale.jpg'
COM = 'File:White_rice_at_a_restaurant.jpg'
XE = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
PHO = 'File:Old Quarter street scene, Hanoi (9) (38441045676).jpg'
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
XE2 = 'File:Lascar Ho Chi Minh City - The capital of motorbikes (4607953274).jpg'
SG = 'File:Saigon at Blue Hour.jpg'

KHOI = 'hung'; LAI = 'linh'; PHUC = 'quang'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('ĐỀ XUẤT ÁP VAT 10%', 'VỚI XĂNG DẦU TỪ 1/1/2027'), cols=CC, noti=dict(gio='20:40', ngay='Thứ Sáu 25/12', items=[
        ('Tin tức', 'Tóm tắt theo Dân trí · 23/12/2026', 'DỰ THẢO: áp thuế VAT 10% với xăng dầu từ đầu 2027, xăng dự kiến tăng khoảng 1.900 đồng/lít', R_),
        ('Tin nhắn', 'Chị Lài', 'Anh ơi, tháng sau tiền xăng tính sao đây?', V_)]),
      say=("Một tháng nhà anh chị đổ bao nhiêu lít xăng? "
           "Tối thứ Sáu, anh Khôi, ba mươi tư tuổi, chạy xe giao hàng ở Biên Hòa, đọc một tin làm anh dừng tay. Bộ Tài chính đề xuất áp thuế giá trị gia tăng mười phần trăm với xăng dầu từ đầu năm sau. "
           "Nếu được thông qua, mỗi lít xăng dự kiến đắt thêm khoảng một nghìn chín trăm đồng.")),
 dict(k='bignum', short=True, anh=XE, cap=('XĂNG DỰ KIẾN THÊM', '1.900 ĐỒNG MỖI LÍT?'), cols=CR,
      value=1900, fmt='{:,.0f}', unit=' ĐỒNG/LÍT?', top='ƯỚC TÍNH CỦA BỘ TÀI CHÍNH TRONG DỰ THẢO', sub='Dân trí, Báo Lào Cai 23/12/2026 · chưa ban hành', col=V_,
      say=("Anh Khôi nói ngay: mong đề xuất này bị bác, cho xăng rẻ như cũ. "
           "Nhưng nếu tờ dự thảo ấy không được ký, xăng sẽ rẻ hơn hay đắt hơn? Câu trả lời nằm trong ba chi tiết em sắp kể. "
           "Cuối phim có phép thử năm phút, để anh chị tự tính cho nhà mình.")),
 D3('pk', (KHOI, 'dienthoai', 'worried'), (LAI, 'noi', 'worried'), 'TỐI THỨ SÁU 25/12 · NHÀ TRỌ, BIÊN HÒA', ('"MỖI THÁNG ANH ĐỔ', 'BẢY CHỤC LÍT RỒI"'),
    ("Anh Khôi nhẩm: mỗi tháng riêng xe anh đã uống bảy chục lít xăng. "
     "Chị Lài, vợ anh, với tay lấy tờ lịch treo tường, khoanh một vòng bút đỏ. Anh hỏi khoanh làm gì, chị bảo để nhớ.")),
 dict(k='checklist', anh=XE2, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Một dòng trên hóa đơn xăng', V_), ('2. Vòng bút đỏ trên tờ lịch', V_), ('3. Chiếc can nhựa của cậu Phúc', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, một dòng trên hóa đơn đổ xăng của anh Khôi. "
           "Hai, vòng bút đỏ trên tờ lịch của chị Lài. Ba, chiếc can nhựa của cậu Phúc, người chạy cùng kho với anh.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Đề xuất VAT 10% với xăng dầu nói gì?', cap=('DỰ THẢO CỦA BỘ TÀI CHÍNH', 'ĐANG LẤY Ý KIẾN, CHƯA KÝ'), cols=CC, moc=True, giay=dict(
        tieu_de='DỰ THẢO NGHỊ QUYẾT VỀ THUẾ XĂNG DẦU', so='Dân trí, Báo Lào Cai 23/12/2026 · LuatVietnam 24/12/2026', dau='DỰ THẢO', dieu=[
        ('Thuế giá trị gia tăng (VAT)', '10%'), ('Dự kiến từ ngày', '1/1/2027'), ('Tình trạng tới 25/12', 'CHƯA BAN HÀNH')]),
      say=("Thuế giá trị gia tăng, hay gọi là VAT, là khoản thuế cộng vào giá món hàng, người mua trả cùng lúc với tiền hàng. "
           "Với xăng dầu, Bộ Tài chính đang lấy ý kiến để thu khoản này từ đầu năm sau. Đây mới là dự thảo, tới ngày hai mươi lăm tháng Mười Hai em chưa thấy văn bản được ký.")),
 dict(k='bars', anh=HCM, cap=('BỘ TÀI CHÍNH ƯỚC TÍNH', 'MỖI LÍT ĐẮT THÊM BAO NHIÊU'), cols=CC, moc=True,
      top='MỨC TĂNG DỰ KIẾN THEO PHƯƠNG ÁN BỘ TÀI CHÍNH CHỌN, ĐỒNG/LÍT · DÂN TRÍ 23/12/2026',
      bars=[('Xăng', 1900, V_, '1.900 Đ'), ('Dầu diesel', 2400, R_, '2.400 Đ')],
      say=("Theo phương án Bộ chọn, xăng tăng khoảng một nghìn chín trăm đồng một lít, dầu diesel khoảng hai nghìn bốn trăm đồng. "
           "Diesel là loại dầu xe tải, xe khách hay dùng. Con số thật còn tùy giá xăng dầu lúc áp dụng.")),
 dict(k='giay', cap=('GIÁ XĂNG KỲ 24/12/2026', 'KỲ KẾ TIẾP: 31/12'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ BÁN LẺ TỐI ĐA TỪ 15H THỨ NĂM 24/12/2026', so='CafeF 24/12/2026 · còn kỳ điều hành thứ Năm 31/12', dau='TIN THẬT', dieu=[
        ('Xăng E10 RON95-III', '18.631 Đ/LÍT (+587)'), ('Xăng E5 RON92', '17.903 Đ/LÍT (+561)'), ('Dầu diesel 0,05S', '22.357 Đ/LÍT (+169)')]),
      say=("Giá xăng trong nước được điều hành mỗi tuần một lần, vào chiều thứ Năm. "
           "Kỳ ngày hai mươi tư tháng Mười Hai, xăng E mười, tức xăng pha cồn sinh học đang bán phổ biến, tối đa mười tám nghìn sáu trăm ba mươi mốt đồng một lít. "
           "Vẫn còn một kỳ nữa trong năm, nên con số này có thể đổi.")),
 dict(k='text', anh=CHO, cap=('GIÁ CẢ CHUNG DỰ KIẾN', 'THÊM KHOẢNG 0,25%'), cols=CC,
      say=("Điều này nghĩa là gì với túi tiền anh chị? Bộ Tài chính ước giá tiêu dùng chung tăng thêm khoảng không phẩy hai lăm phần trăm. "
           "Dễ hình dung: rổ chi mười triệu đồng mỗi tháng thì thêm chừng hai mươi lăm nghìn. "
           "Nhưng đó là bình quân cả nước, không phải nhà nào cũng vậy.")),
 dict(k='giay', cap=('VÌ SAO CÓ ĐỀ XUẤT NÀY?', 'LÝ DO GHI TRONG DỰ THẢO'), cols=CC, moc=True, giay=dict(
        tieu_de='LÝ DO BỘ TÀI CHÍNH NÊU', so='Dân trí 23/12/2026 · LuatVietnam 24/12/2026', dau='DỰ THẢO', dieu=[
        ('Nhà máy lọc dầu trong nước', 'GỠ VỐN ĐANG BỊ KẸT'), ('Ngân sách nhà nước', 'CÓ THÊM NGUỒN THU'), ('Xăng E5 nếu áp dụng', 'KHOẢNG 19.721 Đ/LÍT')]),
      say=("Vì sao có đề xuất này? Bộ nêu hai lý do. Một, gỡ phần vốn đang bị kẹt của nhà máy lọc dầu trong nước. Hai, ngân sách có thêm nguồn thu. "
           "Bộ tính xăng E năm khi ấy khoảng mười chín nghìn bảy trăm đồng một lít, ngang mức cuối tháng Hai năm nay.")),
 dict(k='text', anh=XE2, cap=('CÙNG MỘT MỨC TĂNG', 'MỖI NHÀ ĐAU MỘT KIỂU'), cols=CC,
      say=("Nhà đi làm gần, đổ mười lít một tháng, thêm mười chín nghìn đồng, bằng một ly cà phê. "
           "Nhà có người chạy xe cả ngày thì con số khác hẳn. Em mở sổ nhà anh Khôi cho dễ thấy.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Nhà anh Khôi trả thêm bao nhiêu?', cap=('SỔ XĂNG NHÀ ANH KHÔI', '85 LÍT MỖI THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='SỔ XĂNG MỘT THÁNG (VÍ DỤ GIẢ ĐỊNH)', so='Tính theo giá E10 kỳ 24/12/2026: 18.631 đ/lít', dau='SỔ TAY', dieu=[
        ('Xe giao hàng của anh Khôi', '70 LÍT'), ('Xe chị Lài đi làm, chở con', '15 LÍT'), ('Tiền xăng cả nhà', '1.583.635 Đ')]),
      say=("Sổ xăng nhà anh Khôi, em giả định: xe giao hàng bảy mươi lít, xe chị Lài đi làm và chở con mười lăm lít. "
           "Tám mươi lăm lít, theo giá hiện nay là gần một triệu sáu trăm nghìn đồng mỗi tháng.")),
 dict(k='bars', anh=XE, cap=('MỖI THÁNG TRẢ THÊM', '161.500 ĐỒNG NẾU ÁP DỤNG'), cols=CR, moc=True,
      top='TIỀN XĂNG TĂNG THÊM MỖI THÁNG, NGHÌN ĐỒNG · EM TỰ TÍNH: SỐ LÍT X 1.900 ĐỒNG',
      bars=[('Xe anh Khôi', 133, V_, '133.000 Đ'), ('Xe chị Lài', 28.5, X_, '28.500 Đ'), ('Cả nhà', 161.5, R_, '161.500 Đ')],
      say=("Nhân với một nghìn chín trăm đồng: xe anh Khôi thêm một trăm ba mươi ba nghìn, xe chị Lài thêm hơn hai mươi tám nghìn. "
           "Cả nhà thêm khoảng một trăm sáu mươi nghìn đồng mỗi tháng, bằng gần chín lít xăng theo giá hôm nay.")),
 D3('cf', (KHOI, 'noi', 'worried'), (PHUC, 'noi', 'smile'), 'SÁNG THỨ BẢY 26/12 · QUÁN CÀ PHÊ GẦN KHO HÀNG', ('"CHIỀU EM GHÉ CÂY XĂNG', 'EM CÓ ĐỒ NGHỀ RỒI"'),
    ("Sáng thứ Bảy, anh Khôi ngồi quán cà phê gần kho hàng, chờ chuyến đầu tiên. "
     "Cậu Phúc, người chạy cùng kho, dựng xe sát bàn, sau yên buộc một chiếc can nhựa hai mươi lít, còn mới nguyên. "
     "Phúc cười: chiều em ghé cây xăng, em có đồ nghề rồi.")),
 D3('cf', (KHOI, 'dienthoai', 'worried'), (PHUC, 'noi', 'smile'), 'SÁNG THỨ BẢY 26/12 · QUÁN CÀ PHÊ GẦN KHO HÀNG', ('"ANH KHÔI MUA KHÔNG', 'EM MUA GIÙM MỘT CÁI"'),
    ("Phúc hỏi anh Khôi có mua can không, để cậu mua giùm. Anh Khôi nhìn chiếc can một lúc, rồi bảo để về tính đã. Trên đường ra kho lấy hàng, anh ghé cây xăng quen, chờ sau ba bốn xe máy khác."), nguoc=True),
 dict(k='giay', cap=('TỜ HÓA ĐƠN TRONG CỐP XE', 'SÁNG THỨ BẢY 26/12'), cols=CC, moc=True, giay=dict(
        tieu_de='HÓA ĐƠN ĐỔ XĂNG CỦA ANH KHÔI (MINH HỌA)', so='Sáng 26/12/2026 · Biên Hòa', dau='HÓA ĐƠN', dieu=[
        ('Xăng E10, số lượng', '2,68 LÍT'), ('Thành tiền', '50.000 Đ'), ('Một dòng ở gần cuối', 'GẠCH NGANG')]),
      say=("Lần này anh đổ năm mươi nghìn, được gần hai phẩy bảy lít. Lần đầu tiên anh xin hóa đơn và đọc kỹ. "
           "Có một dòng gần cuối chỉ in dấu gạch ngang. Anh chụp lại, gửi cho vợ.")),
 dict(k='chat', cap=('ẢNH CHỤP TỜ HÓA ĐƠN', '10:15 THỨ BẢY 26/12'), cols=CC, moc=True, chat=dict(ten='Lài', tv='Đang hoạt động', gio='10:15', mau=G_, msgs=[
        ('me', 'Em xem giúp anh, dòng này sao để trống?'), ('Lài', 'Em cũng chịu, để mai mình hỏi'), ('Lài', 'Em đang ra quầy gửi quỹ Tết đây')]),
      say=("Chị Lài xem ảnh, cũng chịu. Chị nhắn lại: để mai đi hỏi, em đang ra quầy gửi quỹ Tết.")),
 D3('nh', (LAI, 'noi', 'worried'), None, 'TRƯA THỨ BẢY 26/12 · QUẦY GIAO DỊCH', ('QUỸ TẾT MỖI THÁNG 500 NGHÌN', 'THÁNG SAU CÒN ĐỦ KHÔNG?'),
    ("Ở quầy giao dịch, chị Lài gửi năm trăm nghìn vào quỹ Tết như mọi tháng. "
     "Nhân viên hỏi tháng sau có giữ mức này không. Chị ngập ngừng: thêm một trăm sáu mươi nghìn tiền xăng là bằng khoảng ba mươi hai phần trăm khoản để dành ấy."), nv=True),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: ngày 1/7/2026', cap=('LẦN TRƯỚC: 0H NGÀY 1/7/2026', 'XĂNG E10 TĂNG 1.287 ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · MỘT LOẠI THUẾ XĂNG ĐỔI MỨC', so='Tạp chí Kinh tế - Tài chính 1/7/2026', dau='LẦN TRƯỚC', dieu=[
        ('Thuế tiêu thụ đặc biệt xăng E10', '7% TỪ 1/7/2026'), ('Giá E10 cùng ngày', '21.203 Đ/LÍT (+1.287)'), ('Giá dầu diesel cùng ngày', 'KHÔNG ĐỔI')]),
      say=("Chuyện này không mới. Mùng một tháng Bảy năm nay, một loại thuế khác, thuế tiêu thụ đặc biệt, tức thuế đánh vào vài mặt hàng nhà nước muốn hạn chế, áp dụng cho xăng E mười ở mức bảy phần trăm. "
           "Ngay không giờ hôm ấy, giá xăng E mười tăng một nghìn hai trăm tám mươi bảy đồng một lít.")),
 dict(k='giay', cap=('BỐN THÁNG SAU: 0H NGÀY 1/11', 'THUẾ ẤY LẠI VỀ 0%'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · THUẾ XĂNG LẠI ĐƯỢC GIẢM', so='VietnamPlus 31/10/2026 (Nghị quyết 45/2026/NQ-CP)', dau='LẦN TRƯỚC', dieu=[
        ('Thuế tiêu thụ đặc biệt xăng', 'VỀ 0% TỪ 1/11/2026'), ('Giá E10 ngày 1/11', 'GIẢM 1.575 Đ/LÍT')]),
      say=("Bốn tháng sau, thuế ấy lại được đưa về không phần trăm, xăng E mười giảm một nghìn năm trăm bảy mươi lăm đồng. "
           "Cả hai lần, giá xăng đổi ngay trong ngày thuế đổi.")),
 dict(k='checklist', anh=SG, cap=('SO VỚI LẦN 1/7/2026', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: áp từ ngày đầu quý', V_), ('Giống: thuế tính theo phần trăm', V_), ('Khác: lần trước dầu đứng giá', G_), ('Khác: giá xăng nay thấp hơn', G_)],
      say=("Hai điểm giống: đều áp dụng từ ngày đầu quý, và đều là thuế tính theo phần trăm. "
           "Hai điểm khác: hồi tháng Bảy dầu diesel đứng giá, lần này diesel cũng dự kiến tăng. "
           "Và trước ngày mùng một tháng Bảy, xăng E mười gần hai mươi nghìn đồng một lít, còn nay dưới mười chín nghìn.")),
 D3('pk', (LAI, 'noi', 'worried'), (KHOI, 'noi', 'worried'), 'TỐI THỨ BẢY 26/12 · NHÀ TRỌ', ('BA CÂU HỎI', 'VIẾT MẶT SAU TỜ LỊCH'),
    ("Tối đó hai vợ chồng viết ba câu hỏi lên mặt sau tờ lịch: dòng gạch ngang là gì, đề xuất bị bác thì xăng có rẻ như cũ không, và có nên mua can như cậu Phúc? Tờ lịch có vòng bút đỏ được gỡ xuống, cuộn lại, bỏ vào túi chị Lài.")),
 # ---- Chương 4
 D3('vp', HUY, (KHOI, 'noi', 'worried'), 'CHIỀU CHỦ NHẬT 27/12 · VĂN PHÒNG', ('"HỌ BÁC ĐỀ XUẤT', 'THÌ XĂNG RẺ NHƯ CŨ HẢ ANH?"'),
    ("Chiều Chủ nhật, hai vợ chồng ghé văn phòng em, mang theo tờ hóa đơn và tờ lịch. "
     "Em đặt ba câu hỏi cạnh ba chi tiết, trả lời đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (KHOI, 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG GẠCH NGANG', ('CHI TIẾT 1: 18.631 X 10%', 'BẰNG 1.863 ĐỒNG MỖI LÍT'),
    ("Chi tiết một, dòng gạch ngang. Đó là dòng thuế giá trị gia tăng. Giá xăng hôm nay chưa có khoản này. "
     "Nếu dòng ấy ghi mười phần trăm, một lít mười tám nghìn sáu trăm ba mươi mốt đồng cộng thêm một nghìn tám trăm sáu mươi ba đồng, sát con số Bộ ước. "
     "Giá xăng lên thì phần thuế lên theo, giá xuống thì phần thuế xuống theo."), nguoc=True),
 dict(k='giay', cap=('CÙNG MỘT LÍT XĂNG', 'AI CHỊU TRỌN PHẦN THUẾ?'), cols=CC, moc=True, giay=dict(
        tieu_de='AI ĐƯỢC TRỪ LẠI THUẾ XĂNG?', so='LuatVietnam 24/12/2026 (theo Bộ Tài chính)', dau='TIN THẬT', dieu=[
        ('Doanh nghiệp mua để kinh doanh', 'ĐƯỢC KHẤU TRỪ'), ('Người đổ xăng cho nhà mình', 'TRẢ TRỌN')]),
      say=("Cùng một lít xăng, doanh nghiệp mua để sản xuất, kinh doanh được khấu trừ, nghĩa là được trừ lại khoản thuế ấy khi nộp thuế. "
           "Người đổ xăng cho nhà mình như anh Khôi, chị Lài thì trả trọn. Vì vậy phần thêm nằm hẳn trong ví gia đình.")),
 D3('vp', HUY, (LAI, 'noi', 'worried'), 'CHI TIẾT 2 · VÒNG BÚT ĐỎ NGÀY 31/12', ('CHI TIẾT 2: 31/12/2026', 'ƯU ĐÃI THUẾ XĂNG HẾT HẠN'),
    ("Chi tiết hai, vòng bút đỏ. Chị Lài khoanh ngày ba mươi mốt tháng Mười Hai, vì đó là thứ Năm, ngày đổi giá xăng. "
     "Nhưng ngày ấy còn một chuyện lớn hơn: nghị quyết đang miễn thuế cho xăng dầu hết hiệu lực. "
     "Nghĩa là không ai ký gì thêm, thuế mười phần trăm vẫn quay lại theo luật."), nguoc=True),
 dict(k='bars', anh=HCM, cap=('THUẾ BẢO VỆ MÔI TRƯỜNG XĂNG', '4.000Đ/LÍT, E10 KHOẢNG 3.600Đ'), cols=CR, moc=True,
      top='TỪ 1/1/2027 NẾU KHÔNG CÓ VĂN BẢN MỚI, ĐỒNG/LÍT · NQ 579/2018 · E10: EM TÍNH 90% · DỰ THẢO: 0 ĐỒNG TỚI 31/3/2027',
      bars=[('Xăng gốc', 4000, R_, '4.000 Đ'), ('Xăng E10', 3600, V_, 'KHOẢNG 3.600 Đ'), ('Theo dự thảo', 1, G_, '0 Đ')],
      say=("Chưa hết. Thuế bảo vệ môi trường, khoản thu tính thẳng trên từng lít, cũng đang tạm về không đồng tới đúng hôm ấy. "
           "Không có văn bản mới, nó về biểu thuế gốc: bốn nghìn đồng một lít xăng gốc; xăng E mười có khoảng mười phần trăm là cồn nên còn khoảng ba nghìn sáu trăm đồng. "
           "Tờ dự thảo mà anh Khôi mong bị bác lại chính là tờ giữ khoản này ở mức không đồng, tới hết tháng Ba.")),
 D3('vp', HUY, (KHOI, 'noi', 'worried'), 'CHI TIẾT 3 · CHIẾC CAN NHỰA', ('CHI TIẾT 3: 20 LÍT X 1.900', 'ĐỠ ĐÚNG 38.000 ĐỒNG'),
    ("Chi tiết ba, chiếc can nhựa. Đổ đầy hai mươi lít trước ngày thuế quay lại, cậu Phúc đỡ được ba mươi tám nghìn đồng, đúng một lần. "
     "Đổi lại là tiền mua can, và hai mươi lít chất dễ cháy nằm trong phòng trọ có người ngủ. "
     "Ba mươi tám nghìn không đáng để đánh đổi."), nguoc=True),
 D3('vp', HUY, (KHOI, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA ANH KHÔI', ('BÁC DỰ THẢO', 'XĂNG KHÔNG RẺ NHƯ CŨ'),
    ("Vậy em trả lời thẳng: nếu dự thảo bị bác mà không có gì thay thế, xăng không rẻ như cũ, mà còn đắt hơn. "
     "Theo phương án Bộ chọn, nhà anh Khôi thêm khoảng một trăm sáu mươi nghìn mỗi tháng. "
     "Còn một phương án khác thu thêm một nghìn đồng thuế môi trường, xăng khi ấy tăng khoảng ba nghìn đồng một lít.")),
 dict(k='giay', cap=('HAI PHƯƠNG ÁN TRONG DỰ THẢO', 'TỚI 25/12 CHƯA THẤY KÝ'), cols=CC, moc=True, giay=dict(
        tieu_de='NHÀ 85 LÍT MỖI THÁNG THÊM BAO NHIÊU? (EM TÍNH)', so='Mức tăng mỗi lít: Dân trí 23/12/2026 · số tiền: em tự nhân', dau='EM TÍNH', dieu=[
        ('Phương án 1 (Bộ chọn): +1.900 đ/lít', '161.500 Đ/THÁNG'), ('Phương án 2: +3.000 đ/lít', '255.000 Đ/THÁNG')]),
      say=("Điều này nghĩa là gì với túi tiền anh chị? Cùng tám mươi lăm lít, hai phương án chênh nhau hơn chín mươi nghìn đồng mỗi tháng. "
           "Vì vậy đừng vội tính theo tin đầu tiên đọc được. Đợi văn bản có chữ ký, rồi nhân với số lít nhà mình.")),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường cho nhà anh Khôi', anh=XE2, cap=('3 CON ĐƯỜNG', 'KHI XĂNG CÓ THỂ ĐẮT THÊM'), cols=CC, moc=True,
      cards=[('GHI SỐ LÍT', 'Không ghi số tiền', 'Nhân mức tăng là ra'), ('BỚT KM CHẠY RỖNG', 'Gộp đơn cùng hướng', 'Bớt 10%: đỡ 7 lít'), ('TÍNH LẠI PHÍ GIAO', 'Đưa sổ xăng cho kho', 'Xin chỉnh có căn cứ')],
      say=("Em không chọn thay nhà anh Khôi. Một, ghi số lít thay vì số tiền, giá đổi là nhân ra ngay. "
           "Hai, gộp đơn cùng hướng, bớt mười phần trăm quãng đường là đỡ bảy lít mỗi tháng. "
           "Ba, đưa sổ xăng cho kho hàng, xin tính lại phí giao, có số thì dễ nói chuyện.")),
 dict(k='call', cap=('CUỘC GỌI CHO CẬU PHÚC', 'TỐI CHỦ NHẬT 27/12'), cols=CC, moc=True, call=dict(ten='Phúc (kho hàng)', phu='Đang gọi', mau=G_, loi=[
        'Trả cái can đi em', 'Đỡ có ba mươi tám nghìn thôi', 'Mai anh em mình gộp đơn']),
      say=("Tối Chủ nhật, anh Khôi gọi cho cậu Phúc: trả cái can đi em, đỡ có ba mươi tám nghìn thôi. Mai hai anh em ngồi gộp đơn cùng hướng, đỡ hơn nhiều.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=SG, cap=('PHÉP THỬ 5 PHÚT', 'MỘT THÁNG NHÀ MÌNH ĐỔ MẤY LÍT?'), cols=CC, moc=True,
      items=[('A. Dưới 30 lít: thêm dưới 57K', G_), ('B. 30 đến 80 lít: tới 152K', V_), ('C. Trên 80 lít: hơn 152K', R_)],
      say=("Phép thử cho nhà mình: cộng số lít xăng cả nhà đổ trong một tháng, nhân với một nghìn chín trăm đồng. "
           "A, dưới ba mươi lít, thêm chưa tới sáu mươi nghìn. B, từ ba mươi tới tám mươi lít, nên ghi sổ. "
           "C, trên tám mươi lít, nên tính lại tuyến đường hoặc phí giao ngay từ bây giờ.")),
 dict(k='checklist', anh=HCM, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRONG VÀI NGÀY TỚI'), cols=CC, moc=True,
      items=[('Kỳ giá xăng thứ Năm 31/12', V_), ('Văn bản thuế xăng được ký chưa', V_), ('Mốc 31/3/2027 trong dự thảo', V_)],
      say=("Ba điều nên theo dõi. Một, kỳ giá xăng thứ Năm này. "
           "Hai, nghị quyết mới về thuế xăng dầu đã được ký chưa, ký theo phương án nào. "
           "Ba, mốc cuối tháng Ba: theo dự thảo, thuế môi trường chỉ giữ không đồng tới lúc đó.")),
 D3('cf', (KHOI, 'noi', 'smile'), (PHUC, 'noi', 'smile'), 'KẾT · SÁNG THỨ BA 29/12 · QUÁN CÀ PHÊ GẦN KHO HÀNG', ('SAU YÊN XE PHÚC', 'CHỈ CÒN MỘT CUỐN SỔ'),
    ("Sáng thứ Ba, chiếc can không còn sau yên xe cậu Phúc. Thay vào đó là một cuốn sổ nhỏ, cột đầu tiên ghi hai chữ: số lít."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'SỐ LÍT XĂNG NHÀ ANH CHỊ'), cols=CC,
      say=("Một tháng nhà anh chị đổ bao nhiêu lít xăng? A, dưới ba mươi lít. B, từ ba mươi tới tám mươi lít. Hay C, trên tám mươi lít? "
           "Và nếu mỗi lít thêm một nghìn chín trăm đồng, anh chị sẽ bớt khoản nào trước?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Giá Xăng 2027: Đề Xuất VAT 10%, Mỗi Lít Thêm 1.900 Đồng?'
MT = ("Bộ Tài chính đề xuất áp thuế VAT 10% với xăng dầu từ đầu năm 2027 (dự thảo đang lấy ý kiến, tới 25/12/2026 chưa thấy văn bản ban hành). Theo phương án Bộ chọn, xăng dự kiến tăng khoảng 1.900 đồng/lít, dầu diesel khoảng 2.400 đồng/lít. "
      "Một gia đình chạy xe giao hàng ở Biên Hòa sẽ trả thêm bao nhiêu mỗi tháng? "
      "Anh Khôi, 34 tuổi, và vợ là chị Lài. Ba chi tiết, một lần trước (1/7/2026) và một phép thử 5 phút theo số lít xăng của nhà mình. "
      "Sổ xăng, hóa đơn của gia đình anh Khôi là ví dụ giả định để minh hoạ cách tính.\n\n"
      "Nguồn số liệu:\n"
      "• Dân trí 23/12/2026; Báo Lào Cai 23/12/2026: dự thảo Nghị quyết của Bộ Tài chính về thuế xăng dầu – hai phương án, mức tăng giá dự kiến, tác động CPI\n"
      "• LuatVietnam 24/12/2026: đề xuất thuế GTGT với xăng dầu\n"
      "• CafeF 24/12/2026: giá xăng dầu kỳ điều hành 15h 24/12/2026 (E10 RON95-III 18.631; E5 RON92 17.903; diesel 22.357). Kỳ kế tiếp là thứ Năm 31/12, giá có thể khác\n"
      "• Nghị quyết 43/2026/NQ-CP (Cổng Chính phủ); Nghị quyết 45/2026/NQ-CP (Báo Văn hóa 10/12/2026; VietnamPlus 31/10/2026): các ưu đãi thuế xăng dầu đang áp dụng\n"
      "• Nghị quyết 579/2018/UBTVQH14 (LuatVietnam 23/10/2018; VnExpress 17/10/2025); LuatVietnam 8/12/2026: biểu thuế bảo vệ môi trường, thuế suất GTGT\n"
      "• Lần trước – Tạp chí Kinh tế - Tài chính 1/7/2026; Thương hiệu & Công luận 2/7/2026: giá xăng dầu từ 0h 1/7/2026\n"
      "• Em tự tính: tiền thêm = số lít x mức tăng dự kiến mỗi lít; số lít của gia đình là giả định. Mốc A/B/C là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-30', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='SÁNG 30/12 TRA LẠI: nghị quyết thuế xăng dầu mới đã ký chưa. Nếu ĐÃ KÝ thì KHÔNG đăng video này, thay bằng video kho dự phòng. Không đăng sau 15h 31/12/2026 (kỳ giá mới, bìa B ghi 18.631).',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá xăng 2027', 'giá xăng hôm nay', 'thuế VAT xăng dầu', 'VAT 10% xăng dầu', 'giá xăng tháng 1/2027', 'thuế xăng dầu 2027', 'đề xuất thuế VAT xăng', 'giá xăng E10', 'chi phí xăng xe', 'chứng khoán Huy Nguyễn'],
    bia_hook=['ĐỔ ĐẦY BÌNH', 'TỐN HƠN???'], badge='VAT 10% · ĐỀ XUẤT', bia_anh=HCM,
    bia_hook_b=['NAY 18.631Đ', 'THÁNG 1???'], badge_b='XĂNG E10 · KỲ 24/12',
    bia_hook_c=['XĂNG +1.900?', 'DẦU +2.400???'], badge_c='ƯỚC TÍNH MỖI LÍT',
    reel_hook='ĐỀ XUẤT ÁP VAT 10% XĂNG|NHÀ MÌNH TRẢ THÊM BAO NHIÊU???',
    fb_post=("Bộ Tài chính đề xuất áp thuế VAT 10% với xăng dầu từ đầu 2027. Theo dự thảo, xăng dự kiến tăng khoảng 1.900 đồng/lít, dầu diesel khoảng 2.400 đồng/lít. Đây mới là đề xuất, chưa ban hành.\n"
             "👉 Một nhà chạy xe giao hàng ở Biên Hòa mỗi tháng trả thêm bao nhiêu?\n👉 Nếu đề xuất này không được ký, xăng sẽ rẻ hơn hay đắt hơn?\n"
             "Ba chi tiết và một phép thử 5 phút theo số lít xăng nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: GIÁ XĂNG 2027 – ĐỀ XUẤT VAT (NV1 25/12/2026). %d cảnh 3D.\n" % n3 +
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
