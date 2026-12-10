# -*- coding: utf-8 -*-
# NV1 10/12/2026 22:02 – VIDEO DÀI kênh chính "Bán Nhiều Hơn 18%, Thu Ít Hơn 5%: Cà Phê Việt Sao Vậy?" (KEY CH1512CF, đăng 15/12/2026 10:00)
# Lý do chọn: vĩ mô chạm túi tiền – giá cà phê nhân Tây Nguyên đầu 12/2026 quanh 72.800 đ/kg, thấp hơn gần 28% cùng kỳ 2025; xuất khẩu 11T/2026
#   tăng lượng 18,3% mà kim ngạch giảm 5,4% (2 số cùng kỳ, cùng nguồn – dùng cho tiêu đề). Góc nhà vườn + người uống cà phê.
# Nguồn (mở trang gốc 10/12/2026):
#  - Thời báo Tài chính VN 2/12/2026 (Bộ NN&MT): XK cà phê 11T/2026 khoảng 1,7 triệu tấn, 7,54 tỷ USD; lượng +18,3%, giá trị -5,4%; giá XK bình quân 4.524 USD/tấn, -20,1%.
#  - Báo Văn hóa 7/12/2026 (giá công bố 5/12/2026): Đắk Lắk 72.800, Gia Lai 72.800, Lâm Đồng 71.700, Đắk Nông cũ 73.000 đ/kg; robusta London kỳ hạn 1/2027 2.903 USD/tấn.
#  - Thương hiệu & Công luận 7/12/2026: USDA dự báo sản lượng VN niên vụ 2026-2027 kỷ lục 33,2 triệu bao 60 kg, +5%; chi phí nhân công có xu hướng tăng (Reuters).
#  - Tạp chí Công Thương 9/12/2025: Đắk Lắk 101.100 đ/kg; robusta ICE Europe kỳ hạn 1/2026 4.218 USD/tấn.
#  - CafeF 28/11/2026 (theo Tiền Phong): Đắk Lắk, Gia Lai khoảng 70.400 đ/kg sáng 28/11; tiền công hái khoảng 400.000 đ/người/ngày, cao hơn năm ngoái;
#    phân bón, xăng dầu, nhân công tăng; DN XK ở Đắk Lắk: 69.000-70.000 đ/kg nông dân vẫn có lãi, xuống khoảng 60.000 thì người trồng khó hơn;
#    nông dân mở rộng sản xuất sau giai đoạn giá cao.
#  - VOH 6/3/2025: Đắk Lắk, Đắk Nông, Kon Tum 135.000 đ/kg, cao nhất từ trước đến nay.
#  - Tuổi Trẻ 9/4/2024: khi giá cà phê nhân tăng mạnh, các quán vỉa hè TP.HCM tăng 1.000-2.000 đ/ly.
#  - Lần trước: VietNamNet 29/1/2019: giá quanh 33 triệu đ/tấn (33.000 đ/kg), thấp nhất 10 năm; một chủ vườn 4 ha ở Krông Năng chặt dần cà phê trồng sầu riêng.
#    VnEconomy 9/7/2019: XK 6T/2019 943 nghìn tấn, 1,6 tỷ USD, lượng -9,2%, kim ngạch -19,9%.
#  - Trung tâm WTO (VCCI), đăng lại Diễn đàn Doanh nghiệp 25/11/2026: EUDR áp dụng từ 30/12/2026 với DN lớn và vừa, 30/6/2027 với DN nhỏ, siêu nhỏ.
# Em tự tính: 101.100 - 72.800 = 28.300 đ/kg (27,99%, khoảng 28%); 135.000 / 33.000 = 4,09 lần;
#   giả định nhà Phúc: 6 tấn nhân x 100.000 = 600 triệu (kế hoạch cũ); x 72.800 = 436,8 triệu; hụt 163,2 triệu = 2,7 năm tiền gửi Ngân 5 triệu/tháng;
#   120 ngày công x 400.000 = 48 triệu; kế hoạch mới 6 tấn x 60.000 = 360 triệu.
# Phúc, Mai, Ngân, ông nội là nhân vật hư cấu; số nhà Phúc là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH").
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261210_2202'
KEY = 'CH1512CF'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
CAM = {'pk': {'from': [[1.0, 1.3, 2.6], [1.0, 0.9, -1.8], 38], 'to': [[1.0, 1.25, 2.0], [1.0, 0.9, -1.8], 33]},
       'vp': {'from': [[0.9, 1.5, 4.4], [0.3, 1.3, -1.0], 44], 'to': [[0.6, 1.45, 3.4], [0.2, 1.35, -1.2], 39]},
       'cf': {'from': [[-27.4, 1.5, 2.3], [-27.7, 0.8, 5.2], 42], 'to': [[-27.6, 1.42, 3.0], [-27.7, 0.8, 5.2], 38]}}
SET = {'pk': 'phongkhach', 'vp': 'vanphong', 'cf': 'cafevh'}
POS = {'pk': ([0.35, 0, -1.85], [1.65, 0, -1.85]), 'vp': ([-0.7, 0, 0.5], [0.9, 0, 0.7]), 'cf': ([-28.25, 0.15, 5.2], [-27.15, 0.15, 5.2])}
def D3(t, a, b, label, cap, say, nguoc=False, **kw):
    cam = CAM[t] if not nguoc else {'from': CAM[t]['to'], 'to': CAM[t]['from']}
    cast = []
    for p, x in zip(POS[t], (a, b)):
        if not x: continue
        c = {'a': x[0], 'p': p, 'act': x[1], 'expr': x[2]}
        if t in ('pk', 'cf'): c['ngoi'] = True
        else: c['side'] = -1
        cast.append(c)
    return dict(k='3d', set=SET[t], light='day', cam=cam, label=label, cast=cast, cap=cap, cols=CC, say=say, **kw)

S = [
 dict(k='noti', ch='Mở đầu', cap=('BÁN NHIỀU HƠN 18,3%', 'THU VỀ ÍT HƠN 5,4%'), cols=CC, noti=dict(gio='06:30', ngay='Thứ Hai 7/12', items=[
        ('Tin tức', 'Tóm tắt theo Thời báo Tài chính VN · 2/12/2026', 'Cà phê 11 tháng: lượng xuất khẩu tăng 18,3%, giá trị giảm 5,4%', V_),
        ('Tin tức', 'Tóm tắt theo Báo Văn hóa · 7/12/2026', 'Cà phê nhân Đắk Lắk 72.800 đồng/kg (giá công bố 5/12)', R_)]),
      say=("Ly cà phê sáng nay anh chị trả bao nhiêu tiền, và nó có rẻ hơn năm ngoái không? "
           "Mười một tháng năm nay, Việt Nam bán cà phê ra nước ngoài nhiều hơn mười tám phẩy ba phần trăm, nhưng tiền thu về lại ít hơn năm phẩy bốn phần trăm. "
           "Sáu giờ rưỡi sáng thứ Hai, anh Phúc ở Đắk Lắk đọc thêm một tin: cà phê nhân ở tỉnh anh còn bảy mươi hai nghìn tám trăm đồng một ký.")),
 dict(k='bignum', short=True, anh=HCM, cap=('MỖI KÝ CÀ PHÊ NHÂN', 'ÍT HƠN 28.300 ĐỒNG'), cols=CR,
      value=28300, fmt='{:,.0f}', unit=' Đ/KG', top='GIÁ CÀ PHÊ NHÂN ĐẮK LẮK · 5/12/2026 SO VỚI 9/12/2025 · EM TỰ TÍNH',
      sub='101.100 trừ 72.800 · Tạp chí Công Thương 9/12/2025, Báo Văn hóa 7/12/2026', col=R_,
      say=("Đầu tháng mười hai năm ngoái, một ký cà phê nhân ở Đắk Lắk bán được hơn một trăm nghìn đồng. Em tính ra, năm nay mỗi ký ít hơn hai mươi tám nghìn ba trăm đồng. "
           "Vậy ly cà phê ngoài quán có rẻ theo không? Cuối phim có một phép thử năm phút cho nhà mình.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'worried'), 'SÁNG THỨ HAI · NHÀ ANH PHÚC, ĐẮK LẮK', ('TRÚNG MÙA', 'NHƯNG GIÁ THẤP HƠN NĂM NGOÁI'),
    ("Em, Huy Nguyễn, kể chuyện anh Phúc, bốn mươi tám tuổi, có hai héc ta cà phê ở Đắk Lắk. Vợ anh, chị Mai, lo sổ sách. "
     "Con gái Ngân học đại học ở Thành phố Hồ Chí Minh. Năm nay vườn trúng mùa, vậy mà sáng nay anh ngồi im nhìn điện thoại.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Con số trên tờ kế hoạch', V_), ('2. Cuốn sổ của ông nội', V_), ('3. Tin nhắn của Ngân', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, con số ở dòng đầu tờ kế hoạch của chị Mai. "
           "Hai, cuốn sổ ghi tay của ông nội. Ba, tin nhắn Ngân gửi về từ quán cà phê gần trường.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Tờ kế hoạch viết lúc giá cao', cap=('KẾ HOẠCH VỤ NÀY', 'VIẾT LÚC GIÁ CÒN CAO'), cols=CR, moc=True, giay=dict(
        tieu_de='TỜ KẾ HOẠCH CỦA CHỊ MAI (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · 6 tấn cà phê nhân', dau='VÍ DỤ', dieu=[
        ('Giá ghi ở dòng đầu', '100 NGHÌN MỖI KÝ'), ('Tiền dự thu cả vụ', '600 TRIỆU'), ('Gửi Ngân đi học', '5 TRIỆU MỖI THÁNG'), ('Dự định vay mua thêm vườn', '500 TRIỆU')]),
      say=("Em giả định tờ kế hoạch chị Mai viết cuối năm ngoái, lúc giá còn quanh một trăm nghìn. Vụ này bán khoảng sáu tấn cà phê nhân. "
           "Dòng đầu ghi giá một trăm nghìn đồng một ký, nên dự thu sáu trăm triệu đồng. "
           "Gửi Ngân năm triệu mỗi tháng. Và một dòng gạch chân: vay năm trăm triệu mua thêm một héc ta vườn bên cạnh.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'PHÒNG KHÁCH · CHỊ MAI TÍNH LẠI', ('6 TẤN Ở GIÁ HÔM NAY', 'GẦN 437 TRIỆU'),
    ("Chị Mai bấm máy tính. Nếu bán cả sáu tấn ở giá hôm nay, tiền thu về gần bốn trăm ba mươi bảy triệu đồng, ít hơn tờ kế hoạch hơn một trăm sáu mươi ba triệu."), nguoc=True),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'PHÒNG KHÁCH · SỐ HỤT', ('SỐ HỤT BẰNG GẦN 3 NĂM', 'TIỀN GỬI NGÂN ĐI HỌC'),
    ("Số hụt ấy bằng gần ba năm tiền gửi Ngân đi học. Phúc gãi đầu: năm ngoái giá cao thế, sao năm nay lại rơi nhanh vậy?")),
 dict(k='noti', cap=('VIỆT NAM CÓ THỂ', 'TRÚNG MÙA KỶ LỤC'), cols=CC, moc=True, noti=dict(gio='07:10', ngay='Thứ Hai 7/12', items=[
        ('Tin tức', 'Tóm tắt theo Thương hiệu và Công luận · 7/12/2026', 'USDA dự báo sản lượng cà phê VN vụ thu hoạch năm nay kỷ lục 33,2 triệu bao, tăng 5%', V_),
        ('Tin tức', 'Tóm tắt theo Thương hiệu và Công luận · 7/12/2026', 'Thời tiết thuận lợi, nông dân đẩy nhanh thu hoạch; chi phí nhân công có xu hướng tăng', R_)]),
      say=("Phúc đọc tiếp. Bộ Nông nghiệp Mỹ dự báo vụ thu hoạch năm nay Việt Nam có thể đạt ba mươi ba phẩy hai triệu bao cà phê, mỗi bao sáu mươi ký, mức kỷ lục. "
           "Không chỉ vườn nhà Phúc sai quả. Hàng nhiều lên thì người mua không cần trả giá cao để giành hàng.")),
 dict(k='chat', short=True, cap=('NGÂN NHẮN VỀ', 'TỪ QUÁN CÀ PHÊ GẦN TRƯỜNG'), cols=CC, moc=True, chat=dict(ten='Ngân', tv='Đang hoạt động', gio='09:20', mau=X_, msgs=[
        ('Ngân', 'Bố ơi, con đọc tin cà phê giảm giá rồi'),
        ('Ngân', 'Ly cà phê sữa ở quán gần trường con vẫn giá cũ'),
        ('me', 'Ừ, để bố xem')]),
      say=("Đúng lúc ấy Ngân nhắn về từ quán cà phê gần trường: ly cà phê sữa ở quán con vẫn bán giá cũ, bố ạ.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ HAI · QUÁN NƯỚC ĐẦU THÔN', ('"CON MỞ CUỐN SỔ NÀY', 'RỒI HẴNG ĐI VAY"'),
    ("Chiều đó, Phúc chở ông nội ra quán nước đầu thôn. Nghe chuyện năm trăm triệu tiền vay, ông lấy trong túi áo ra một cuốn sổ cũ. "
     "Ông bảo: con đọc cuốn sổ này rồi hẵng đi vay. Phúc cầm sổ, nhưng chưa mở.")),
 # ---- Chương 2
 dict(k='cards', ch='Chương 2 – Bán nhiều hơn, thu ít hơn', anh=HN, cap=('XUẤT KHẨU CÀ PHÊ', '11 THÁNG NĂM 2026'), cols=CC, moc=True,
      cards=[('TĂNG 18,3%', 'Khối lượng bán ra', '11 tháng năm 2026'), ('GIẢM 5,4%', 'Tiền thu về', '7,54 tỷ USD'), ('BỘ NN VÀ MT', 'Thời báo Tài chính VN', 'Đăng ngày 2/12/2026')],
      say=("Theo Bộ Nông nghiệp và Môi trường, mười một tháng năm nay lượng cà phê Việt Nam xuất khẩu nhiều hơn cùng kỳ mười tám phẩy ba phần trăm. "
           "Nhưng kim ngạch, tức tổng tiền thu về, hơn bảy phẩy năm tỷ đô la, ít hơn năm phẩy bốn phần trăm.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ HAI · PHÒNG KHÁCH', ('"CẢ NƯỚC BÁN NHIỀU HƠN', 'SAO TIỀN LẠI ÍT ĐI?"'),
    ("Tối đó chị Mai hỏi: cả nước bán nhiều hơn, sao tiền lại ít đi hả anh? Phúc chỉ biết mỗi sáng thương lái báo giá theo sàn, và giá ấy không nhà nào trong thôn quyết.")),
 dict(k='giay', cap=('CÙNG ĐẦU THÁNG 12', 'HAI NĂM HAI MỨC GIÁ'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ CÀ PHÊ ĐẦU THÁNG 12 · HAI NĂM', so='Tạp chí Công Thương 9/12/2025 · Báo Văn hóa 7/12/2026', dau='TIN THẬT', dieu=[
        ('Cà phê nhân Đắk Lắk 9/12/2025', '101.100 Đ/KG'), ('Cà phê nhân Đắk Lắk 5/12/2026', '72.800 Đ/KG'), ('Loại cà phê chủ yếu', 'CÀ PHÊ VỐI (ROBUSTA)'), ('Giá thế giới giao dịch ở', 'SÀN LONDON')]),
      say=("Em đặt hai năm cạnh nhau: đầu tháng mười hai năm ngoái hơn một trăm nghìn một ký, năm nay bảy mươi hai nghìn tám trăm. "
           "Cà phê Tây Nguyên chủ yếu là cà phê vối, giá thế giới giao dịch ở sàn London. "
           "Điều này nghĩa là gì với túi tiền anh chị? Giá nhà vườn đi theo giá thế giới, không theo công sức nhà mình bỏ ra.")),
 dict(k='noti', cap=('TIỀN CÔNG HÁI', 'CAO HƠN NĂM NGOÁI'), cols=CC, moc=True, noti=dict(gio='06:00', ngay='Thứ Ba 8/12', items=[
        ('Tin tức', 'Tóm tắt theo CafeF/Tiền Phong · 28/11/2026', 'Tiền công hái cà phê khoảng 400.000 đồng/người/ngày, cao hơn năm ngoái', R_),
        ('Tin tức', 'Tóm tắt theo CafeF/Tiền Phong · 28/11/2026', 'Lợi nhuận không còn cao như trước vì phân bón, xăng dầu, nhân công đều tăng', V_)]),
      say=("Sáng thứ Ba, Phúc đọc lại một tin cũ: tiền công hái cà phê khoảng bốn trăm nghìn đồng một người một ngày, cao hơn năm ngoái. "
           "Một doanh nghiệp xuất khẩu ở Đắk Lắk cho biết phân bón, xăng dầu, nhân công đều tăng.")),
 dict(k='giay', short=True, cap=('CHỈ TIỀN CÔNG HÁI', 'ĐÃ 48 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='TIỀN CÔNG HÁI NHÀ PHÚC (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định: 6 người hái trong 20 ngày', dau='VÍ DỤ', dieu=[
        ('Số ngày công', '120 NGÀY CÔNG'), ('Tiền công mỗi ngày', '400 NGHÌN ĐỒNG'), ('Tổng tiền công hái', '48 TRIỆU ĐỒNG'), ('Phân, nước, xăng', 'CHƯA TÍNH')]),
      say=("Em giả định nhà Phúc thuê sáu người hái trong hai mươi ngày. Riêng tiền công đã bốn mươi tám triệu đồng, chưa tính phân, nước, xăng. "
           "Giá bán giảm, chi phí thì không.")),
 # ---- Chương 3
 dict(k='chat', ch='Chương 3 – Cú lật: ly cà phê không rẻ theo', cap=('"HẠT RẺ ĐI', 'SAO LY KHÔNG RẺ HẢ BỐ?"'), cols=CC, moc=True, chat=dict(ten='Ngân', tv='Đang hoạt động', gio='21:05', mau=X_, msgs=[
        ('Ngân', 'Hạt rẻ đi mà sao ly không rẻ hả bố?'),
        ('me', 'Chắc người bán lời phần chênh'),
        ('Ngân', 'Con hỏi chị chủ quán rồi, chị bảo không đơn giản vậy')]),
      say=("Tối thứ Ba, Ngân lại nhắn: hạt rẻ đi mà sao ly không rẻ hả bố? Phúc đáp: chắc người bán lời phần chênh. "
           "Ngân bảo con hỏi chị chủ quán rồi, chị ấy nói không đơn giản vậy.")),
 dict(k='giay', cap=('NĂM 2024 GIÁ HẠT VỌT', 'LY VỈA HÈ TĂNG 1 ĐẾN 2 NGHÌN'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN GIÁ HẠT TĂNG MẠNH · QUÁN VỈA HÈ TP.HCM', so='Tuổi Trẻ 9/4/2024', dau='TIN THẬT', dieu=[
        ('Một xe đẩy ở quận 5', 'TĂNG 1.000 Đ/LY'), ('Một quán ở quận 1', 'TĂNG 2.000 Đ/LY'), ('Lời chủ quán', 'CHÊNH 1 ĐẾN 2 NGHÌN LÀ MẤT KHÁCH'), ('Giá hạt khi đó', 'TĂNG VỌT')]),
      say=("Đây là cú lật. Tháng tư năm hai nghìn không trăm hai mươi tư, giá cà phê nhân tăng vọt, vậy mà quán vỉa hè ở Thành phố Hồ Chí Minh chỉ tăng một nghìn hoặc hai nghìn đồng mỗi ly. "
           "Một chủ quán nói với báo Tuổi Trẻ: khách bình dân, chênh một nghìn, hai nghìn là mất khách. Lúc lên, giá ly đã không chạy theo giá hạt.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'smile'), 'TỐI THỨ BA · PHÒNG KHÁCH', ('GIÁ HẠT VÀ GIÁ LY', 'KHÔNG ĐI CÙNG NHAU'),
    ("Phúc đọc cho vợ nghe. Chị Mai hỏi lại: nếu giá ly không đi cùng giá hạt, vậy giá hạt nhà mình theo cái gì?")),
 dict(k='noti', cap=('SAU GIAI ĐOẠN GIÁ CAO', 'NÔNG DÂN MỞ RỘNG SẢN XUẤT'), cols=CC, moc=True, noti=dict(gio='06:15', ngay='Thứ Tư 9/12', items=[
        ('Tin tức', 'Tóm tắt theo CafeF/Tiền Phong · 28/11/2026', 'Doanh nghiệp xuất khẩu ở Đắk Lắk: nông dân mở rộng sản xuất sau giai đoạn giá cao', V_),
        ('Tin tức', 'Tóm tắt theo CafeF/Tiền Phong · 28/11/2026', 'Nguồn cung phục hồi khi Việt Nam, Brazil và nhiều nước được mùa', R_)]),
      say=("Doanh nghiệp xuất khẩu ấy còn nói: sau giai đoạn giá cao, nông dân nhiều nơi tăng đầu tư, mở rộng sản xuất, khiến sản lượng toàn cầu tăng. "
           "Phúc nhìn lại dòng vay mua thêm vườn trên tờ kế hoạch.")),
 # ---- Chương 4
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ TƯ · QUÁN NƯỚC', ('LẦN TRƯỚC: NĂM 2019', '"BA ĐÃ THẤY RỒI"'),
    ("Chiều thứ Tư, ông nội kể chuyện lần trước, năm hai nghìn không trăm mười chín, khi ông còn tự đi hái. "
     "Giá xuống thấp, có người chặt bớt cà phê trồng cây khác. Ông bảo: năm ấy ba ghi hết vào sổ rồi, con tự đọc."), ch='Chương 4 – Lần trước: năm 2019'),
 dict(k='giay', short=True, cap=('NĂM 2019', 'GIÁ THẤP NHẤT 10 NĂM'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (NĂM 2019)', so='VietNamNet 29/1/2019 · VnEconomy 9/7/2019', dau='LẦN TRƯỚC', dieu=[
        ('Giá cà phê nhân đầu 2019', 'THẤP NHẤT 10 NĂM'), ('Một vườn 4 ha ở Krông Năng', 'CHẶT DẦN, TRỒNG SẦU RIÊNG'), ('Kim ngạch nửa đầu 2019', 'GIẢM 19,9%'), ('Lượng xuất nửa đầu 2019', 'GIẢM 9,2%')]),
      say=("Theo báo VietNamNet cuối tháng một năm hai nghìn không trăm mười chín, giá cà phê nhân xuống thấp nhất mười năm. "
           "Một chủ vườn bốn héc ta ở Krông Năng chặt dần cà phê để trồng sầu riêng. Nửa đầu năm ấy, kim ngạch xuất khẩu cà phê giảm mười chín phẩy chín phần trăm.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: giá thấp nối sau giá tốt', V_), ('Giống: nhà vườn phải tính lại', V_), ('Khác: 2019 lượng bán giảm', G_), ('Khác: nay có luật EU về rừng', G_)],
      say=("Hai điểm giống: giá thấp nối ngay sau một thời giá tốt, và nhà vườn nào cũng phải tính lại chuyện giữ, bỏ hay mở thêm vườn. "
           "Hai điểm khác. Nửa đầu năm hai nghìn không trăm mười chín, lượng xuất khẩu giảm chín phẩy hai phần trăm; còn mười một tháng năm nay, lượng tăng. "
           "Và từ ngày ba mươi tháng mười hai, quy định chống phá rừng của châu Âu áp dụng với doanh nghiệp lớn và vừa. Cà phê bán vào châu Âu phải chứng minh vườn không nằm trên đất rừng bị phá.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ SÁU · VĂN PHÒNG', ('"CÒN VAY', 'MUA THÊM VƯỜN NỮA KHÔNG?"'),
    ("Thứ Sáu, Phúc xuống Thành phố Hồ Chí Minh thăm con, rồi ghé văn phòng em hỏi: giá thế này, còn nên vay mua thêm vườn không? "
     "Em bảo việc vay là nhà anh quyết, em chỉ cùng anh nhìn lại ba chi tiết."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · TỜ KẾ HOẠCH', ('CHI TIẾT 1: MỐC 100 NGHÌN', 'XUỐNG 60 NGHÌN THÌ KHÓ HƠN'),
    ("Chi tiết một, con số một trăm nghìn ở dòng đầu tờ kế hoạch. Đó là giá lúc cao, không phải giá thường. "
     "Doanh nghiệp xuất khẩu ở Đắk Lắk nói với báo Tiền Phong: quanh bảy mươi nghìn một ký nông dân vẫn có lãi, xuống khoảng sáu mươi nghìn thì người trồng khó hơn. "
     "Kế hoạch nên dựng từ mốc khó ấy."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 2 · CUỐN SỔ CỦA ÔNG NỘI', ('CHI TIẾT 2: TỪ 33 NGHÌN', 'LÊN 135 NGHÌN TRONG 6 NĂM'),
    ("Chi tiết hai, cuốn sổ của ông nội. Phúc mở ra ở văn phòng em: đầu năm hai nghìn không trăm mười chín ông ghi ba mươi ba nghìn. "
     "Tháng ba năm hai nghìn không trăm hai mươi lăm, giá ở Đắk Lắk lên một trăm ba mươi lăm nghìn, cao nhất tính đến lúc ấy. "
     "Cùng một cây cà phê, giá chênh hơn bốn lần trong sáu năm. Khoản vay thì cố định, còn giá thì không.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · TIN NHẮN CỦA NGÂN', ('CHI TIẾT 3: GIÁ XUẤT KHẨU', 'BÌNH QUÂN GIẢM 20,1%'),
    ("Chi tiết ba, tin nhắn của Ngân. Giá ly ở quán còn gồm tiền thuê, công pha, sữa, đá; em chưa có số tách riêng tiền hạt. "
     "Còn giá hạt nhà Phúc thì đi theo giá cà phê Việt Nam bán ra thế giới. Mười một tháng năm nay, giá xuất khẩu bình quân chỉ bốn nghìn năm trăm hai mươi tư đô la một tấn, giảm hai mươi phẩy một phần trăm. "
     "Đó là lý do bán nhiều hơn mà tiền về vẫn ít hơn."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'TÍNH THEO GIÁ THẤP, VAY THEO SỨC'), cols=CC, moc=True,
      items=[('Kế hoạch dựng từ mốc khó', V_), ('Giá có chu kỳ, nợ thì không', V_), ('Thu nhập theo giá thế giới', V_)],
      say=("Ghép lại, câu hỏi đúng không phải giá năm sau lên hay xuống, mà là: nếu giá về mức khó, nhà mình vẫn trả được nợ và gửi được tiền cho con không?")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà Phúc', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ PHÚC'), cols=CC, moc=True,
      cards=[('ĐƯỜNG 1', 'Tính giá vốn mỗi ký', 'Công hái, phân, nước, xăng'), ('ĐƯỜNG 2', 'Kế hoạch theo giá thấp', 'Không theo giá đỉnh'), ('ĐƯỜNG 3', 'Để dành trước khi vay', 'Đủ trả nợ năm giá xấu')],
      say=("Nhà Phúc có ba con đường. Một, tính giá vốn mỗi ký: cộng tiền công, phân, nước, xăng rồi chia cho số ký bán được. "
           "Hai, viết lại kế hoạch theo mốc giá khó. "
           "Ba, nếu vẫn muốn mở vườn, để riêng khoản đủ trả nợ một năm giá xấu rồi mới tính vay.")),
 dict(k='giay', cap=('TỜ KẾ HOẠCH MỚI', 'TÍNH Ở MỐC 60 NGHÌN'), cols=CC, moc=True, giay=dict(
        tieu_de='TỜ KẾ HOẠCH MỚI CỦA CHỊ MAI (VÍ DỤ GIẢ ĐỊNH)', so='6 tấn x 60.000 đồng/kg', dau='VÍ DỤ', dieu=[
        ('Giá ghi ở dòng đầu', '60 NGHÌN MỖI KÝ'), ('Tiền dự thu cả vụ', '360 TRIỆU'), ('Gửi Ngân đi học', 'GIỮ 5 TRIỆU MỖI THÁNG'), ('Vay mua thêm vườn', 'TẠM GÁC')]),
      say=("Tối thứ Bảy, chị Mai viết lại tờ kế hoạch. Dòng đầu giờ ghi sáu mươi nghìn đồng một ký, sáu tấn là ba trăm sáu mươi triệu. "
           "Tiền gửi Ngân giữ nguyên, dòng vay tạm gác, phần thu cao hơn mốc này thì để riêng.")),
 D3('pk', ('hung', 'dienthoai', 'smile'), ('trang', 'noi', 'relief'), 'TỐI THỨ BẢY · PHÒNG KHÁCH', ('ÍT HƠN TỜ CŨ', 'NHƯNG KHÔNG DỰA VÀO GIÁ ĐỈNH'),
    ("Phúc gọi cho Ngân. Ngân cười, bảo từ giờ con tự pha cà phê ở nhà trọ. "
     "Tờ giấy mới ít tiền hơn, nhưng không còn dòng nào dựa vào giá lúc cao nhất.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'THU GIẢM 28%, TRỤ MẤY THÁNG?'), cols=CC, moc=True,
      items=[('A. Trụ từ 6 tháng trở lên', G_), ('B. Trụ được 2 đến 6 tháng', V_), ('C. Dưới 2 tháng, nợ theo đỉnh', R_)],
      say=("Phép thử cho nhà mình, dù anh chị trồng cà phê, buôn bán hay đi làm công. Giả sử khoản thu lớn nhất nhà mình giảm hai mươi tám phần trăm như giá cà phê năm nay, tiền để dành bù được mấy tháng? "
           "A, từ sáu tháng trở lên. B, hai đến sáu tháng. "
           "C, dưới hai tháng, hoặc đang có khoản vay tính theo thu nhập lúc cao nhất. Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'VỚI GIÁ CÀ PHÊ'), cols=CC, moc=True,
      items=[('Số xuất khẩu cả năm 2026', V_), ('Luật chống phá rừng EU 30/12', V_), ('Sản lượng thật của vụ này', V_)],
      say=("Ba điều nên theo dõi. Một, số xuất khẩu cà phê cả năm khi cơ quan thống kê công bố, nhất là giá xuất khẩu bình quân. "
           "Hai, quy định chống phá rừng của châu Âu từ ngày ba mươi tháng mười hai: nhà vườn có thể hỏi nơi thu mua cần giấy tờ gì để chứng minh vườn không phá rừng. "
           "Ba, sản lượng thật của vụ này, vì con số kỷ lục mới là dự báo.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC ĐẦU THÔN', ('GIÁ LÊN RỒI XUỐNG', 'NỢ THÌ KHÔNG'),
    ("Chủ nhật, Phúc trả cuốn sổ cho ông nội. Ông hỏi: thế còn vay không? "
     "Phúc rót trà, đáp: con chưa vay ba ạ, con ghi thêm giá năm nay vào sổ, để mười năm nữa Ngân đọc."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('GIÁ NÔNG SẢN, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Giá nông sản, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin vĩ mô mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com, cần tính cùng thì nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'THU GIẢM 28%, TRỤ MẤY THÁNG?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: nếu khoản thu lớn nhất giảm hai mươi tám phần trăm, nhà anh chị trụ được bao lâu? A, từ sáu tháng trở lên. B, hai đến sáu tháng. Hay C, dưới hai tháng?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Bán Nhiều Hơn 18%, Thu Ít Hơn 5%: Cà Phê Việt Sao Vậy?'
MT = ("Mười một tháng năm 2026, Việt Nam xuất khẩu cà phê nhiều hơn 18,3% về lượng nhưng thu về ít hơn 5,4% (Bộ NN&MT). Cà phê nhân Đắk Lắk đầu tháng 12 còn 72.800 đồng/kg, thấp hơn khoảng 28% so với cùng thời điểm năm ngoái. "
      "Anh Phúc, 2 ha cà phê ở Đắk Lắk, trúng mùa mà tờ kế hoạch hụt hơn 160 triệu; con gái Ngân hỏi: hạt rẻ đi, sao ly cà phê không rẻ? Ba chi tiết, một lần trước (năm 2019) và một phép thử 5 phút. "
      "Phúc, chị Mai, Ngân, ông nội là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• Thời báo Tài chính Việt Nam 2/12/2026 (Bộ Nông nghiệp và Môi trường): xuất khẩu cà phê 11 tháng 2026 khoảng 1,7 triệu tấn, 7,54 tỷ USD; lượng +18,3%, giá trị -5,4%; giá xuất khẩu bình quân 4.524 USD/tấn, -20,1%\n"
      "• Báo Văn hóa 7/12/2026 (giá công bố 5/12/2026): cà phê nhân Đắk Lắk 72.800, Gia Lai 72.800, Lâm Đồng 71.700, Đắk Nông cũ 73.000 đồng/kg; robusta London kỳ hạn 1/2027 2.903 USD/tấn\n"
      "• Tạp chí Công Thương 9/12/2025: cà phê nhân Đắk Lắk 101.100 đồng/kg; robusta kỳ hạn 1/2026 4.218 USD/tấn\n"
      "• Thương hiệu và Công luận 7/12/2026: USDA dự báo sản lượng cà phê Việt Nam niên vụ 2026-2027 kỷ lục 33,2 triệu bao 60 kg, tăng 5%; chi phí nhân công có xu hướng tăng\n"
      "• CafeF 28/11/2026 (theo Tiền Phong): tiền công hái khoảng 400.000 đồng/người/ngày, cao hơn năm ngoái; phân bón, xăng dầu, nhân công tăng; doanh nghiệp xuất khẩu ở Đắk Lắk: 69.000-70.000 đồng/kg nông dân vẫn có lãi, xuống khoảng 60.000 đồng/kg người trồng khó hơn; nguồn cung phục hồi khi Việt Nam, Brazil và nhiều nước được mùa; nông dân mở rộng sản xuất sau giai đoạn giá cao, khiến sản lượng toàn cầu tăng\n"
      "• VOH 6/3/2025: cà phê nhân Đắk Lắk, Đắk Nông, Kon Tum 135.000 đồng/kg, cao nhất từ trước đến nay\n"
      "• Tuổi Trẻ 9/4/2024: khi giá cà phê nhân tăng mạnh, quán vỉa hè TP.HCM tăng 1.000-2.000 đồng/ly\n"
      "• Lần trước – VietNamNet 29/1/2019: giá cà phê quanh 33 triệu đồng/tấn, thấp nhất 10 năm; một chủ vườn 4 ha ở Krông Năng chặt dần cà phê trồng sầu riêng. VnEconomy 9/7/2019: xuất khẩu 6 tháng 2019 lượng -9,2%, kim ngạch -19,9%\n"
      "• Trung tâm WTO và Hội nhập (VCCI) 25/11/2026: Quy định chống phá rừng của EU (EUDR) áp dụng từ 30/12/2026 với doanh nghiệp lớn và vừa, 30/6/2027 với doanh nghiệp nhỏ và siêu nhỏ\n"
      "• Em tự tính: 101.100 - 72.800 = 28.300 đồng/kg (khoảng 28%); 135.000 ÷ 33.000 ≈ 4,1 lần. "
      "Ví dụ giả định nhà Phúc: 6 tấn nhân; kế hoạch cũ 6 tấn × 100.000 = 600 triệu; ở giá 72.800 = 436,8 triệu, hụt 163,2 triệu (gần 3 năm tiền gửi con 5 triệu/tháng); 120 ngày công × 400.000 = 48 triệu; kế hoạch mới 6 tấn × 60.000 = 360 triệu. Mốc A/B/C là mốc tự đặt để soi. Video không dự đoán giá, không khuyến nghị bán hay giữ hàng.\n\n"
      "Giá nông sản, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính kế hoạch chi tiêu nhà mình theo mốc giá khó: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-15', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 15/12 đã đủ thì chuyển 16/12 10:00 (số giá đầu 12/2026 còn dùng được tới khi có số xuất khẩu cả năm, đầu 1/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá cà phê hôm nay', 'giá cà phê 2026', 'xuất khẩu cà phê', 'cà phê Đắk Lắk', 'giá cà phê giảm', 'robusta', 'EUDR cà phê', 'nông dân Tây Nguyên', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['72.800 Đ/KG', 'LY VẪN GIÁ CŨ?'], badge='CÀ PHÊ ĐẮK LẮK 5/12', bia_anh=HCM,
    bia_hook_b=['BÁN THÊM 18%', 'THU GIẢM 5%'], badge_b='XUẤT KHẨU 11 THÁNG',
    bia_hook_c=['CÀ PHÊ RẺ', 'THẬT KHÔNG???'], badge_c='NHÀ VƯỜN TÂY NGUYÊN',
    reel_hook='BÁN NHIỀU HƠN 18%|THU VỀ ÍT HƠN 5%???',
    fb_post=("11 tháng 2026: Việt Nam xuất khẩu cà phê nhiều hơn 18,3% về lượng nhưng thu về ít hơn 5,4% (Bộ NN&MT, theo Thời báo Tài chính VN).\n"
             "👉 Cà phê nhân Đắk Lắk 5/12/2026: 72.800 đồng/kg, đầu 12/2025 hơn 101.000\n👉 Năm 2024 giá hạt vọt, quán vỉa hè chỉ tăng 1-2 nghìn/ly – vậy giờ ly có rẻ theo?\n"
             "Nếu khoản thu lớn nhất nhà anh chị giảm 28%, nhà mình trụ được mấy tháng?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: CÀ PHÊ BÁN NHIỀU HƠN 18%%, THU ÍT HƠN 5%% (NV1 10/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
