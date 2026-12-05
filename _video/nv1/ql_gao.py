# -*- coding: utf-8 -*-
# NV1 6/12/2026 – VIDEO DÀI kênh chính "Lúa ruộng 7.000, gạo chợ 15.000: nông dân lời bao nhiêu?" (hạt gạo từ ruộng tới bữa cơm).
# Góc khác video tin nóng 25/11 (El Nino, mặn, Ấn Độ cấm 2023, trữ gạo): ở đây là chuỗi giá ruộng -> nhà máy -> chợ và lãi mỗi công/vụ của nông dân.
# Nguồn (mở trang gốc 5–6/12/2026):
#   Báo Tin tức – TTXVN 2/12/2026: xuất khẩu gạo 11 tháng 2026 khoảng 7,6 triệu tấn, 3,68 tỷ USD; +0,4% lượng, -4,6% giá trị; giá bình quân -4,9% còn 486,1 USD/tấn;
#     Philippines 38,6% thị phần, xuất sang Philippines -11,4%; sang Trung Quốc +78,9%.
#   Doanh nghiệp và Tiếp thị 5/12/2026 (số Bộ NN&MT): tháng 11/2026 xuất khẩu gạo 689.000 tấn, +85% so cùng kỳ.
#   VTV 1/12/2026: Philippines tạm dừng nhập khẩu gạo trong mùa thu hoạch chính cuối năm; giá chào (VFA) gạo trắng 5% tấm VN 468–472, Thái 498–502, Ấn Độ 399–403 USD/tấn.
#   Đại biểu Nhân dân 3/12/2026, Thời báo Tài chính 3/12/2026 (Cục Thống kê, CPI tháng 11/2026): lương thực -0,16%, giá gạo -0,23% so tháng trước – nguồn cung dồi dào vụ cuối năm,
#     cạnh tranh giá xuất khẩu, hệ thống phân phối khuyến mại giảm giá.
#   Thời báo Tài chính 4/12/2026 (Sở NN&MT An Giang): lúa tươi IR 50404 6.800–7.000 đ/kg; gạo thường ở chợ 14.000–15.000 đ/kg (cùng 30/11/2026).
#   Báo Văn hóa 4/12/2026: gạo nguyên liệu IR 504 9.200–9.300 đ/kg (bảng tham chiếu 3/12); VTV 1/12/2026 cùng mức (Sở NN&MT An Giang).
#   Cùng kỳ năm ngoái: Thời báo Tài chính 6/12/2025 (Sở NN&MT An Giang): lúa tươi IR 50404 5.100–5.300; Báo Văn hóa 2/12/2025: IR 50404 5.500–5.700 -> vẽ ở giữa khoảng 5.100–5.700 = 5.400.
#   Nhân Dân 15/11/2026: HTX Tường Lợi, xã Châu Phong, An Giang, hè thu 2026 (UBND xã công bố 18/8): chi phí 25,23 triệu/ha, thấp hơn đối chứng khoảng 2,2 triệu;
#     lợi nhuận 26,61 triệu/ha (lúa tươi 7.200 đ/kg), cao hơn đối chứng khoảng 760.000 đồng.
#   Dân trí 11/9/2026: nông dân Hòn Đất (3 ha ST) bán 6.000 đ/kg, mỗi công lãi chưa tới 2 triệu sau ba tháng; urê gần 1 triệu/bao 50 kg (tháng 5), DAP 1,4–1,5 triệu, NPK xấp xỉ 1 triệu.
#   Lần trước: Thời báo Tài chính 10/12/2025 (Hải quan): 11 tháng 2025 xuất khẩu 7,53 triệu tấn, 3,85 tỷ USD, -10,9% lượng, -27,4% trị giá, bình quân 511,09 USD/tấn.
#     Trung tâm WTO – VCCI 19/12/2025 (theo PNA): Philippines tạm ngừng nhập khẩu gạo 4 tháng từ 9/2025; thuế nhập khẩu gạo 15% -> 20% từ 1/1/2026; nhập 4,8 triệu tấn 2024 (kỷ lục), 3,5 triệu tấn 2025.
# EM TỰ TÍNH (python): 15.000 - 7.000 = 8.000 đ (mức cao hai khoảng); lúa 6.800 - 5.700 = 1.100 -> "cao hơn ít nhất 1.000 đồng".
#   Ruộng đối chứng (cách làm thông thường) Châu Phong: chi phí 25,23 + 2,2 = 27,43 triệu/ha; lãi 26,61 - 0,76 = 25,85 triệu/ha. 1 công = 1.000 m², 10 công = 1 ha:
#   chi phí khoảng 2,74 triệu/công; lãi khoảng 2,59 triệu/công; 3 công: 7,76 triệu (gần 8 triệu) mỗi vụ khoảng 3 tháng -> khoảng 2,6 triệu/tháng.
#   Vào mô hình HTX: chi phí giảm 2,2 triệu/ha nhưng doanh thu thấp hơn 1,44 triệu/ha -> lãi chỉ hơn 0,76 triệu/ha; 3 công = 0,228 triệu (hơn chừng 230 nghìn).
#   QUY ĐỔI (Báo Chính phủ 29/2/2016, Thông tư 04/2016/TT-BTC, định mức thu hồi xay xát thóc dự trữ quốc gia thành gạo 20% tấm: 66,5% với thóc lưu kho dưới 12 tháng):
#     1 kg gạo cần 1/0,665 = 1,50 kg thóc khô; lúa tươi còn nặng nước nên cần nhiều hơn. Tiền lúa (tính theo giá lúa TƯƠI 6.800–7.000, nên là mức THẤP) >= 1,5 x 6.800 = 10.200 -> 'hơn 10 nghìn'.
#     Phần chênh còn lại so với gạo chợ <= 15.000 - 10.200 = 4.800 -> 'chưa tới 5 nghìn' (ƯỚC). Nhà máy còn thu cám 7.900–8.000, tấm 10.600–10.700 đ/kg (Báo Văn hóa 4/12/2026).
#     Bỏ tỷ lệ '20 kg lúa tươi ra 16 kg gạo' (TTXVN 2013) vì người chấm nghi sai.
#   2025: giá trị/lượng = 0,726/0,891 = 0,815 -> giá bình quân 2025 thấp hơn 2024 khoảng 18% (dùng cho "giống: giá bán ra thấp hơn năm trước").
#   Philippines 4,8 - 3,5 = 1,3 triệu tấn -> "ít hơn hơn 1 triệu tấn".
#   Nhà Vy (giả định): 10 ký x 15.000 = 150.000 đ/tháng; giảm 0,23% -> 345 đồng; tiền ăn 4 triệu -> 150/4.000 = 3,75% (A, dưới 5%). Lương Vy giả định 12 triệu.
# Chú Tám, Vy, anh Lộc là nhân vật hư cấu; mọi số nhà chú Tám/Vy là giả định (giấy ghi "EM TÍNH"/"VÍ DỤ").
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261206_0004'
KEY = 'CH1212GA'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

TAM = ('cuong', 'noi', 'worried'); TAM_S = ('cuong', 'noi', 'smile')
VY = ('trang', 'noi', 'worried'); VY_S = ('trang', 'noi', 'smile'); VY_DT = ('trang', 'dienthoai', 'worried')
LOC = ('hung', 'noi', 'smile'); HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('LÚA RUỘNG 7.000 ĐỒNG', 'GẠO CHỢ 15.000 ĐỒNG'), cols=CR, noti=dict(gio='21:05', ngay='Thứ Sáu 4/12', items=[
        ('Tin tức', 'Tóm tắt theo Thời báo Tài chính · 4/12/2026', 'Miền Tây: lúa tươi IR 50404 (lúa thường) 6.800–7.000 đ/kg; gạo thường ở chợ 14.000–15.000 đ/kg', V_),
        ('Zalo', 'Ba', 'Lúa nhà mình thương lái hỏi rồi con', G_)]),
      say=("Một ký gạo anh chị mua ở chợ giá mười lăm nghìn đồng, người trồng lúa bán ra được bao nhiêu? "
           "Tối thứ Sáu, Vy đọc tin: lúa tươi loại thường, ngay tại ruộng, khoảng sáu nghìn tám trăm đến bảy nghìn đồng một ký. "
           "Gạo thường ngoài chợ, mười bốn đến mười lăm nghìn.")),
 dict(k='bignum', short=True, anh=HCM, cap=('RUỘNG VÀ CHỢ CHÊNH', 'KHOẢNG 8.000 ĐỒNG MỖI KÝ'), cols=CR,
      value=8000, fmt='{:,.0f}', unit=' ĐỒNG', top='GẠO THƯỜNG Ở CHỢ TRỪ LÚA TƯƠI IR 50404 (LÚA THƯỜNG) · MỨC CAO · EM TỰ TÍNH',
      sub='Thời báo Tài chính 4/12/2026 · giá lúa theo Sở NN&MT An Giang', col=R_,
      say=("Vy bấm máy tính: ba bán bảy nghìn, con mua mười lăm nghìn, vậy tám nghìn đồng còn lại vào túi ai? "
           "Cuối phim có phép thử năm phút cho nồi cơm nhà anh chị.")),
 D3('pk', TAM, None, 'AN GIANG · NHÀ CHÚ TÁM', ('CHÚ TÁM, 58 TUỔI', '3 CÔNG LÚA Ở AN GIANG'),
    ("Em, Huy Nguyễn, kể chuyện chú Tám. Nhân vật hư cấu, số liệu thật. Chú Tám năm mươi tám tuổi, trồng ba công lúa ở An Giang, mỗi công một nghìn mét vuông. "
     "Con gái chú là Vy, làm văn phòng ở Thành phố Hồ Chí Minh.")),
 dict(k='call', cap=('"GIÁ VẦY MÀ BA', 'CHƯA CHẮC CÓ LỜI"'), cols=CC, moc=True, call=dict(ten='Ba', phu='Đang gọi', mau=G_, loi=[
        'Giá vầy mà ba chưa chắc lời', 'Để ba coi lại cuốn sổ', 'Thứ Bảy con về rồi tính']),
      say=("Vy gọi về: lúa bảy nghìn, vậy ba đâu có lỗ hả ba? Chú Tám chậm rãi: để ba coi lại cuốn sổ, thứ Bảy con về rồi tính.")),
 dict(k='checklist', anh=HCM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Chữ "bình quân" trên tin', V_), ('2. Cuốn sổ chi phí của chú Tám', V_), ('3. Bao gạo 10 ký trong bếp Vy', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần. Một, chữ bình quân trong mẩu tin Vy đọc hai hôm trước. "
           "Hai, cuốn sổ ghi chi phí của chú Tám. Ba, bao gạo mười ký trong bếp nhà Vy.")),
 # ---- Chương 1
 dict(k='noti', ch='Chương 1 – Gạo bán ra nước ngoài rẻ đi', cap=('GIÁ GẠO XUẤT KHẨU BÌNH QUÂN', 'GIẢM 4,9% SO CÙNG KỲ'), cols=CR, moc=True, noti=dict(gio='20:30', ngay='Thứ Tư 2/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Tin tức – TTXVN · 2/12/2026', 'Xuất khẩu gạo 11 tháng khoảng 7,6 triệu tấn; giá xuất khẩu bình quân giảm 4,9%, còn 486,1 USD/tấn', R_)]),
      say=("Tối thứ Tư, Vy đọc tin: mười một tháng năm nay, gạo Việt bán ra nước ngoài khoảng bảy phẩy sáu triệu tấn, nhiều hơn cùng kỳ năm ngoái một chút. "
           "Nhưng giá bình quân giảm bốn phẩy chín phần trăm, còn hơn bốn trăm tám mươi sáu đô la một tấn.")),
 dict(k='giay', cap=('BÁN NHIỀU HƠN', 'MÀ THU VỀ ÍT HƠN'), cols=CR, moc=True, giay=dict(
        tieu_de='XUẤT KHẨU GẠO 11 THÁNG NĂM 2026', so='Báo Tin tức – TTXVN 2/12/2026', dau='TIN THẬT', dieu=[
        ('Lượng', 'KHOẢNG 7,6 TRIỆU TẤN, TĂNG 0,4%'), ('Giá trị', '3,68 TỶ USD, GIẢM 4,6%'), ('Giá bình quân', '486,1 USD/TẤN, GIẢM 4,9%'), ('Sang Philippines', '38,6% THỊ PHẦN, GIẢM 11,4%')]),
      say=("Bán nhiều hơn mà tiền thu về ít hơn, gần ba phẩy bảy tỷ đô la.")),
 dict(k='giay', short=True, cap=('KHÁCH LỚN NHẤT: PHILIPPINES', 'XUẤT SANG ĐÓ GIẢM 11,4%'), cols=CR, moc=True, giay=dict(
        tieu_de='THỊ TRƯỜNG GẠO VIỆT 11 THÁNG NĂM 2026', so='Báo Tin tức – TTXVN 2/12/2026 · DN&TT 5/12/2026', dau='TIN THẬT', dieu=[
        ('Philippines', '38,6% THỊ PHẦN'), ('Xuất sang Philippines', 'GIẢM 11,4%'), ('Trung Quốc', '17,1% THỊ PHẦN, TĂNG 78,9%')]),
      say=("Thị phần là phần của một khách trong tổng gạo mình bán ra. Philippines, khách lớn nhất, chiếm gần bốn mươi phần trăm. "
           "Nhưng xuất khẩu sang đó giảm hơn mười một phần trăm.")),
 D3('vp', VY, None, 'TỐI THỨ TƯ · VY TĂNG CA', ('"GẠO RẺ ĐI', 'CHẮC LÚA CỦA BA RỚT GIÁ"'),
    ("Vy lo. Cô nghĩ: gạo bán ra rẻ đi, vậy lúa của ba chắc cũng rớt giá. "
     "Cô định gửi về cho ba năm triệu đồng để lo vụ tới.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Hạt gạo đi đâu?', cap=('GẠO VIỆT CHÀO RẺ HƠN GẠO THÁI', 'KHOẢNG 30 ĐÔ MỖI TẤN'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ CHÀO GẠO TRẮNG 5% TẤM · ĐẦU THÁNG 12/2026', so='Hiệp hội Lương thực VN, theo VTV 1/12/2026', dau='TIN THẬT', dieu=[
        ('Thái Lan', '498–502 USD/TẤN'), ('Việt Nam', '468–472 USD/TẤN'), ('Ấn Độ', '399–403 USD/TẤN')]),
      say=("Giá xuất khẩu là giá bán sỉ cả tấn cho khách nước ngoài. Giá chào là giá người bán hỏi, chưa chốt. "
           "Đầu tháng này, gạo trắng thường của Việt Nam chào khoảng bốn trăm bảy mươi đô la một tấn, thấp hơn gạo Thái khoảng ba mươi đô.")),
 dict(k='noti', cap=('PHILIPPINES TẠM DỪNG MUA', 'TRONG MÙA GẶT CUỐI NĂM'), cols=CC, moc=True, noti=dict(gio='07:10', ngay='Thứ Năm 3/12', items=[
        ('Tin tức', 'Tóm tắt theo VTV · 1/12/2026', 'Philippines tạm dừng nhập khẩu gạo trong mùa thu hoạch chính cuối năm', R_),
        ('Tin tức', 'Tóm tắt theo Báo Tin tức – TTXVN · 2/12/2026', 'Xuất khẩu gạo sang Trung Quốc 11 tháng tăng 78,9%', G_)]),
      say=("Sáng thứ Năm, Vy đọc thêm. Philippines tạm dừng nhập gạo trong mùa thu hoạch chính cuối năm của họ. "
           "Ngược lại, gạo bán sang Trung Quốc mười một tháng tăng gần tám mươi phần trăm.")),
 dict(k='noti', cap=('GIÁ GẠO TRONG NƯỚC THÁNG 11', 'GIẢM 0,23% SO THÁNG TRƯỚC'), cols=CC, moc=True, noti=dict(gio='11:30', ngay='Thứ Năm 3/12', items=[
        ('Tin tức', 'Tóm tắt theo Đại biểu Nhân dân · 3/12/2026', 'Cục Thống kê: tháng 11 giá gạo giảm 0,23% do nguồn cung dồi dào vụ cuối năm, nhiều nơi khuyến mại', G_)]),
      say=("Trưa thứ Năm, Cục Thống kê công bố: tháng mười một, giá gạo trong nước giảm khoảng không phẩy hai phần trăm so với tháng trước. "
           "Lý do chính là nguồn cung vụ cuối năm dồi dào.")),
 D3('vp', VY_DT, None, 'TRƯA THỨ NĂM · VĂN PHÒNG', ('GIÁ RA NƯỚC NGOÀI GIẢM', 'GIÁ Ở CHỢ CHỈ NHÚC NHÍCH'),
    ("Điều này nghĩa là gì với túi tiền anh chị? Giá bán ra nước ngoài hạ, giá trong nước cũng hạ, nhưng ở chợ chỉ nhúc nhích rất ít. "
     "Vy chỉ nghĩ: gạo rẻ đi, chắc ba lỗ.")),
 # ---- Chương 3
 D3('pk', TAM, VY, 'SÁNG THỨ BẢY · NHÀ CHÚ TÁM', ('"MỘT VỤ BA THÁNG', 'BA CÔNG RUỘNG"'),
    ("Sáng thứ Bảy, Vy về An Giang. Chú Tám kể: một vụ lúa từ lúc gieo tới lúc gặt khoảng ba tháng. "
     "Hè thu gặt quanh tháng tám, thu đông gặt cuối năm như vụ chú vừa gặt, đông xuân gặt quanh tháng ba."), ch='Chương 3 – Ba công ruộng ở An Giang'),
 D3('cf', LOC, TAM_S, 'SÁNG THỨ BẢY · QUÁN NƯỚC ĐẦU KÊNH', ('THƯƠNG LÁI HỎI MUA', 'LÚA TƯƠI NGAY TẠI RUỘNG'),
    ("Ra quán nước đầu kênh, anh Lộc, thương lái trong xã, hỏi mua lúa của chú. Thương lái là người mua lúa tại ruộng, chở về bán cho nhà máy xay. Lúa tươi là lúa vừa gặt, chưa phơi.")),
 D3('cf', LOC, VY_S, 'SÁNG THỨ BẢY · QUÁN NƯỚC ĐẦU KÊNH', ('"TỪ RUỘNG TỚI CHỢ', 'ĐƯỜNG CÒN DÀI LẮM EM"'),
    ("Vy hỏi anh Lộc: tám nghìn đồng chênh ấy, ai lời? Anh Lộc chỉ cười: em đã tính một ký lúa tươi ra được bao nhiêu gạo chưa?"), nguoc=True),
 dict(k='giay', cap=('MỘT BAO PHÂN BÓN 50 KÝ', 'CÓ LOẠI GẦN 1 TRIỆU ĐỒNG'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ PHÂN BÓN NÔNG DÂN KỂ (BAO 50 KÝ)', so='Dân trí 11/9/2026', dau='TIN THẬT', dieu=[
        ('Loại phổ biến, tháng 5/2026', 'GẦN 1 TRIỆU ĐỒNG'), ('Loại đắt hơn', '1,4–1,5 TRIỆU ĐỒNG')]),
      say=("Chú Tám mở cuốn sổ, ghi đủ: giống, phân, thuốc, thuê máy. "
           "Theo nông dân kể với báo Dân trí, một bao phân bón năm mươi ký có loại gần một triệu đồng, có loại còn đắt hơn.")),
 D3('pk', TAM, VY, 'TRƯA THỨ BẢY · NHÀ CHÚ TÁM', ('"TIỀN BÁN LÚA', 'CHƯA PHẢI TIỀN LỜI"'),
    ("Chú Tám gõ cây bút lên cuốn sổ: tiền bán lúa chưa phải tiền lời con ơi. Vy hỏi: vậy một vụ ba lời được bao nhiêu?"), nguoc=True),
 # ---- Chương 4
 dict(k='noti', ch='Chương 4 – Lần trước: Philippines ngừng mua năm 2025', cap=('NĂM 2025: PHILIPPINES NGỪNG MUA', '11 THÁNG, TRỊ GIÁ GIẢM 27,4%'), cols=CR, moc=True, noti=dict(gio='20:15', ngay='Thứ Bảy 5/12', items=[
        ('Tra cứu', 'Vy lưu · Trung tâm WTO – VCCI · 19/12/2025', 'Philippines tạm ngừng nhập khẩu gạo bốn tháng từ tháng 9/2025', R_),
        ('Tra cứu', 'Vy lưu · Thời báo Tài chính · 10/12/2025', 'Xuất khẩu gạo 11 tháng 2025: 7,53 triệu tấn, giảm 10,9% về lượng, 27,4% về trị giá', R_)]),
      say=("Tối đó, chú Tám nhắc chuyện năm ngoái. Từ tháng chín năm hai nghìn không trăm hai mươi lăm, Philippines tạm ngừng nhập gạo bốn tháng. "
           "Cũng trong năm đó, mười một tháng, gạo Việt bán ra ít hơn gần mười một phần trăm, tiền thu về giảm hơn hai mươi bảy phần trăm.")),
 dict(k='giay', short=True, cap=('KHÁCH LỚN NHẤT', 'MUA ÍT ĐI HƠN 1 TRIỆU TẤN'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC: PHILIPPINES NHẬP GẠO', so='Trung tâm WTO – VCCI 19/12/2025', dau='LẦN TRƯỚC', dieu=[
        ('Năm 2024', 'KỶ LỤC 4,8 TRIỆU TẤN'), ('Năm 2025', 'KHOẢNG 3,5 TRIỆU TẤN'), ('Thuế nhập từ 1/1/2026', 'TĂNG TỪ 15% LÊN 20%')]),
      say=("Philippines nhập gạo kỷ lục năm hai nghìn không trăm hai mươi tư, sang năm sau mua ít đi hơn một triệu tấn. "
           "Từ đầu năm nay, họ còn tăng thuế nhập khẩu gạo từ mười lăm lên hai mươi phần trăm.")),
 dict(k='checklist', anh=HCM, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: Philippines dừng mua', V_), ('Giống: giá bán ra thấp hơn', V_), ('Khác: lượng 11 tháng nhích lên', G_), ('Khác: thuế Philippines 20%', R_)],
      say=("So với lần trước, hai điểm giống: khách lớn nhất tạm dừng mua cuối năm, và giá bình quân bán ra giảm. "
           "Hai điểm khác: năm ngoái lượng bán ra giảm gần mười một phần trăm, năm nay vẫn nhích lên. "
           "Và năm nay, gạo vào Philippines chịu thuế hai mươi phần trăm, thay vì mười lăm.")),
 # ---- Chương 5
 D3('vp', HUY, VY, 'SÁNG THỨ HAI · VĂN PHÒNG', ('"BA EM LỜI HAY LỖ', 'HẢ ANH?"'),
    ("Sáng thứ Hai, Vy ghé văn phòng em, mang theo ảnh chụp cuốn sổ của ba. Vy hỏi: vậy ba em lời hay lỗ, anh? Em bảo cứ ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, VY, 'CHI TIẾT 1 · CHỮ "BÌNH QUÂN"', ('CHI TIẾT 1: BÌNH QUÂN 11 THÁNG', 'KHÔNG PHẢI GIÁ HÔM NAY'),
    ("Chi tiết một, chữ bình quân trong mẩu tin. Giảm bốn phẩy chín phần trăm là giá bình quân của cả mười một tháng, tức lấy tổng tiền thu về chia cho tổng số tấn. "
     "Riêng tháng mười một, theo số của Bộ Nông nghiệp và Môi trường, lượng gạo bán ra tăng tám mươi lăm phần trăm so với cùng tháng năm ngoái."), nguoc=True),
 dict(k='bars', anh=HCM, cap=('LÚA TƯƠI TẠI RUỘNG', 'CAO HƠN NĂM NGOÁI HƠN 1.000Đ'), cols=CC, moc=True,
      top='ĐỒNG/KÝ · LÚA TƯƠI IR 50404 (LÚA THƯỜNG) · VẼ GIỮA KHOẢNG · TBTC 6/12/2025, BÁO VĂN HÓA 2/12/2025, TBTC 4/12/2026',
      bars=[('Đầu 12/2025', 5400, V_, '5.100–5.700'), ('Đầu 12/2026', 6900, G_, '6.800–7.000')],
      say=("Còn lúa tươi loại thường tại ruộng đầu tháng mười hai năm nay khoảng bảy nghìn đồng một ký, năm ngoái chỉ hơn năm nghìn. "
           "Giá bình quân giảm không có nghĩa lúa chú Tám lúc này đang rẻ.")),
 D3('vp', HUY, VY, 'CHI TIẾT 2 · CUỐN SỔ', ('CHI TIẾT 2: CUỐN SỔ', 'LỜI LÀ BÁN LÚA TRỪ CHI PHÍ'),
    ("Chi tiết hai, cuốn sổ của chú Tám. Lời là tiền bán lúa trừ hết chi phí. Báo Nhân Dân dẫn số ở xã Châu Phong, An Giang, vụ hè thu năm nay. "
     "Ruộng mô hình bán lúa tươi bảy nghìn hai trăm đồng một ký. Cùng vụ, ruộng làm kiểu cũ ở đó tốn chi phí khoảng hai mươi bảy triệu đồng cho mỗi héc ta, lãi gần hai mươi sáu triệu đồng mỗi héc ta. "
     "Sổ của chú Tám ghi chi phí gần bằng ruộng làm kiểu cũ ở Châu Phong, nên em lấy số ruộng ấy để tính.")),
 dict(k='giay', cap=('BA CÔNG MỘT VỤ', 'LÃI GẦN 8 TRIỆU ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='LÃI 3 CÔNG MỘT VỤ, THEO SỐ VỤ HÈ THU (EM TÍNH)', so='Ruộng làm kiểu cũ xã Châu Phong, theo Nhân Dân 15/11/2026', dau='EM TÍNH', dieu=[
        ('Chi phí mỗi công', 'KHOẢNG 2,7 TRIỆU'), ('Lãi mỗi công', 'KHOẢNG 2,6 TRIỆU'), ('Ba công, một vụ', 'GẦN 8 TRIỆU'), ('Chia ba tháng', 'KHOẢNG 2,6 TRIỆU MỖI THÁNG')]),
      say=("Mười công mới bằng một héc ta. Vậy mỗi công lãi khoảng hai triệu sáu trăm nghìn đồng một vụ. "
           "Ba công của chú Tám, nếu làm được như ruộng ấy, lãi gần tám triệu đồng cho cả vụ ba tháng. Lãi này chưa tính công của chính chú Tám và tiền đất.")),
 D3('vp', HUY, VY, 'CHI TIẾT 2 · KHI GIÁ THẤP', ('GIÁ 6.000 ĐỒNG: LÃI CHƯA TỚI', '2 TRIỆU MỖI CÔNG'),
    ("Đó là khi giá tốt. Hồi tháng chín, một nông dân ở Hòn Đất kể với báo Dân trí: bán lúa sáu nghìn đồng, mỗi công lãi chưa tới hai triệu."), nguoc=True),
 D3('vp', HUY, ('trang', 'noi', 'worried'), 'CHI TIẾT 2 · LƯƠNG CỦA VY', ('3 THÁNG CỦA BA', 'CHƯA BẰNG 1 THÁNG LƯƠNG CON'),
    ("Vy lặng đi. Em giả định lương của Vy mười hai triệu đồng mỗi tháng. Gần tám triệu cho ba tháng của ba cô, chưa bằng một tháng lương của cô.")),
 D3('vp', HUY, VY, 'CHI TIẾT 3 · BAO GẠO 10 KÝ', ('CHI TIẾT 3: BAO GẠO 10 KÝ', 'NHÀ MÁY BÁN KHOẢNG 9.200Đ'),
    ("Chi tiết ba, bao gạo mười ký trong bếp nhà Vy, mười lăm nghìn đồng một ký. Lúa tươi phải sấy, xay bỏ trấu và cám, nên một ký lúa không ra được một ký gạo.")),
 dict(k='giay', cap=('1 KÝ GẠO CẦN KHOẢNG 1,5 KÝ THÓC', 'TIỀN LÚA ĐÃ HƠN 10.000 ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='THÓC RA GẠO (ƯỚC, EM TỰ TÍNH)', so='Định mức Thông tư 04/2016/TT-BTC, theo Báo Chính phủ 29/2/2016', dau='ƯỚC', dieu=[
        ('1 ký thóc khô xay ra', 'KHOẢNG 0,665 KÝ GẠO'), ('1 ký gạo cần', 'KHOẢNG 1,5 KÝ THÓC KHÔ'), ('Tiền lúa trong 1 ký gạo', 'HƠN 10.000 ĐỒNG')]),
      say=("Theo định mức của Bộ Tài chính cho gạo dự trữ, một ký thóc khô xay ra khoảng sáu mươi sáu phần trăm gạo. "
           "Nghĩa là mỗi ký gạo cần khoảng một ký rưỡi thóc khô, lúa tươi còn cần nhiều hơn. "
           "Em ước, riêng tiền lúa trong một ký gạo đã hơn mười nghìn đồng.")),
 dict(k='giay', cap=('LÚA, GẠO XAY, GẠO CHỢ', 'BA NẤC GIÁ'), cols=CC, moc=True, giay=dict(
        tieu_de='TỪ RUỘNG TỚI CHỢ · ĐẦU THÁNG 12/2026', so='Thời báo Tài chính 4/12/2026 · Báo Văn hóa 4/12/2026', dau='TIN THẬT', dieu=[
        ('Lúa tươi (lúa thường)', '6.800–7.000 Đ/KÝ'), ('Gạo nguyên liệu (thường)', '9.200–9.300 Đ/KÝ'), ('Gạo thường ở chợ', '14.000–15.000 Đ/KÝ')]),
      say=("Ba nấc giá đặt cạnh nhau: lúa ngoài ruộng, gạo ở nhà máy, gạo ngoài chợ. Nhà máy còn bán thêm cám, tấm, trấu. "
           "Nên tám nghìn đồng chênh ban đầu phần lớn là hao hụt khi sấy, xay. Phần còn lại, em ước chưa tới năm nghìn, chia cho xay, lau bóng, chở và sạp gạo.")),
 dict(k='bignum', anh=HCM, cap=('GẠO GIẢM 0,23%', 'NHÀ VY ĐỠ KHOẢNG 345 ĐỒNG'), cols=CC, moc=True,
      value=345, fmt='{:.0f}', unit=' ĐỒNG', top='TIỀN GẠO NHÀ VY ĐỠ ĐƯỢC MỖI THÁNG NẾU GIẢM 0,23% · VÍ DỤ GIẢ ĐỊNH, EM TỰ TÍNH',
      sub='10 ký x 15.000 đồng = 150.000 đồng · báo cáo giá cả tháng 11/2026, Cục Thống kê', col=G_,
      say=("Em giả định Vy ăn mười ký gạo một tháng, hết một trăm năm mươi nghìn đồng. "
           "Giá gạo tháng trước giảm nhẹ như vậy, Vy chỉ đỡ chừng ba trăm bốn mươi lăm đồng. "
           "Điều này nghĩa là gì với túi tiền anh chị? Giá gạo lên xuống, bữa cơm ở thành phố gần như đứng yên.")),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'TỪ RUỘNG TỚI BỮA CƠM'), cols=CC, moc=True,
      items=[('Giảm 4,9% là bình quân 11 tháng', V_), ('3 công một vụ lãi gần 8 triệu', V_), ('1 ký gạo cần khoảng 1,5 ký thóc', V_)],
      say=("Ghép lại, câu hỏi đúng không phải gạo xuất khẩu rẻ hay đắt, mà là một vụ còn lại bao nhiêu sau chi phí.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho vụ đông xuân', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO 3 CÔNG RUỘNG'), cols=CC, moc=True,
      cards=[('LÀM NHƯ CŨ', 'Tự lo giống, phân, máy', 'Lời lỗ theo giá lúa'), ('VÀO MÔ HÌNH HTX', 'Chi phí giảm 2,2 triệu/ha', 'Lãi chỉ hơn 0,76 triệu/ha'), ('CHO THUÊ RUỘNG', 'Nhận tiền thuê cố định', 'Giá lên không được hưởng')],
      say=("Vụ đông xuân sắp xuống giống, chú Tám có ba con đường. Một, làm như cũ, lời lỗ theo giá lúa và giá phân. "
           "Hai, vào mô hình của hợp tác xã, làm theo cùng một hướng dẫn kỹ thuật để bớt giống, phân, thuốc. Báo Nhân Dân ghi chi phí giảm khoảng hai triệu hai trăm nghìn đồng mỗi héc ta. "
           "Nhưng tiền bán lúa cũng thấp hơn, nên lãi chỉ hơn ruộng kiểu cũ khoảng bảy trăm sáu mươi nghìn; ba công là hơn chừng hai trăm ba mươi nghìn đồng. "
           "Ba, cho thuê ruộng, nhận tiền cố định, nhưng lúa lên giá cũng không được hưởng.")),
 dict(k='chat', cap=('"CON KHÔNG GỬI TIỀN CỨU', 'CON GÓP TIỀN PHÂN"'), cols=CC, moc=True, chat=dict(ten='Ba', tv='Đang hoạt động', gio='19:40', mau=G_, msgs=[
        ('me', 'Ba ơi, 3 công một vụ lãi gần 8 triệu đó ba'),
        ('me', 'Con góp tiền phân cho vụ đông xuân nha'),
        ('Ba', 'Ừ, ba đã hỏi hợp tác xã trong xã rồi')]),
      say=("Tối thứ Hai, Vy nhắn ba: con góp tiền phân vụ đông xuân nha. Chú Tám đáp: ba hỏi hợp tác xã rồi.")),
 D3('pk', TAM_S, None, 'TỐI THỨ HAI · NHÀ CHÚ TÁM', ('"GIÁ LÚA LÊN XUỐNG', 'CUỐN SỔ PHẢI GHI ĐỦ"'),
    ("Ở An Giang, chú Tám ghi thêm một dòng vào cuốn sổ: lãi ước theo số vụ hè thu, gần tám triệu. Chú bảo: giá lúa ba không quyết được, chi phí thì bớt được.")),
 dict(k='giay', ch='Phép thử cho nhà mình', cap=('TIỀN GẠO CHIẾM', 'BAO NHIÊU TIỀN ĂN?'), cols=CC, moc=True, giay=dict(
        tieu_de='TỰ SOI TIỀN GẠO CỦA NHÀ MÌNH', so='Mốc em tự đặt để soi', dau='VÍ DỤ', dieu=[
        ('Bước 1', 'SỐ KÝ GẠO MỖI THÁNG'), ('Bước 2', 'NHÂN GIÁ MỘT KÝ'), ('Bước 3', 'CHIA TỔNG TIỀN ĂN MỘT THÁNG')]),
      say=("Phép thử cho nhà mình. Anh chị đếm số ký gạo cả nhà ăn một tháng, nhân giá một ký, rồi chia cho tổng tiền ăn uống của tháng đó.")),
 dict(k='checklist', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN GẠO BẰNG MẤY % TIỀN ĂN?'), cols=CC, moc=True,
      items=[('A. Dưới 5% tiền ăn', G_), ('B. Từ 5% đến 10%', V_), ('C. Hơn 10% tiền ăn', R_)],
      say=("A, dưới năm phần trăm. B, từ năm đến mười phần trăm. C, hơn mười phần trăm. "
           "Đây là mốc em tự đặt để soi. Vy rơi vào A, vì em giả định tiền ăn của Vy bốn triệu đồng một tháng.")),
 dict(k='checklist', anh=HCM, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ RUỘNG TỚI BỮA CƠM'), cols=CC, moc=True,
      items=[('Khi nào Philippines mua lại', V_), ('Giá lúa khi gặt đông xuân', V_), ('Giá gạo trong báo cáo tháng 12', V_)],
      say=("Ba điều nên theo dõi. Một, khi nào Philippines mua gạo trở lại. Hai, giá lúa khi gặt vụ đông xuân đầu năm sau. Ba, giá gạo trong báo cáo giá cả tháng mười hai của Cục Thống kê.")),
 D3('vp', ('trang', 'dienthoai', 'smile'), None, 'KẾT · VĂN PHÒNG CỦA VY', ('BỮA CƠM GẦN NHƯ ĐỨNG YÊN', 'RUỘNG LÚA THÌ KHÔNG'),
    ("Trưa hôm sau, Vy mở hộp cơm ở văn phòng. Với cô, giá gạo lên xuống chỉ vài trăm đồng mỗi tháng. Với ba cô, đó là cả một vụ lúa."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('GIÁ CẢ, NÔNG SẢN, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Giá cả, nông sản, vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin vĩ mô mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Cần tính thử chi tiêu, anh chị nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN GẠO BẰNG MẤY % TIỀN ĂN?'), cols=CC,
      say=("Tiền gạo nhà anh chị chiếm bao nhiêu phần trăm tiền ăn mỗi tháng? A, dưới năm phần trăm. B, từ năm đến mười. Hay C, hơn mười phần trăm?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Lúa Ruộng 7.000, Gạo Chợ 15.000: Nông Dân Lời Bao Nhiêu?'
MT = ("Đầu tháng 12/2026, lúa tươi loại thường ở miền Tây khoảng 6.800–7.000 đồng/kg, gạo thường ở chợ 14.000–15.000 đồng/kg. Cùng tuần, tin xuất khẩu gạo 11 tháng cho biết giá bình quân giảm 4,9%. "
      "Chú Tám, 58 tuổi, trồng 3 công lúa ở An Giang; con gái là Vy, làm văn phòng ở TP.HCM, định gửi tiền về vì nghĩ ba lỗ. Ba công ruộng một vụ thật ra còn lại bao nhiêu? Gạo rẻ đi thì bữa cơm nhà mình đỡ bao nhiêu? "
      "Ba chi tiết, một lần trước (Philippines ngừng mua gạo năm 2025) và một phép thử 5 phút. Chú Tám, Vy, anh Lộc là nhân vật hư cấu; số liệu là thật. Chia sẻ góc nhìn, không phải khuyến nghị.\n\n"
      "Nguồn số liệu:\n"
      "• Báo Tin tức – TTXVN 2/12/2026: xuất khẩu gạo 11 tháng 2026 khoảng 7,6 triệu tấn, 3,68 tỷ USD; tăng 0,4% về lượng, giảm 4,6% về giá trị; giá bình quân giảm 4,9% còn 486,1 USD/tấn; Philippines chiếm 38,6% thị phần, xuất khẩu sang Philippines giảm 11,4%, sang Trung Quốc tăng 78,9%\n"
      "• Doanh nghiệp và Tiếp thị 5/12/2026 (số liệu Bộ Nông nghiệp và Môi trường): tháng 11/2026 xuất khẩu gạo 689.000 tấn, tăng 85% so với cùng kỳ\n"
      "• VTV 1/12/2026: Philippines tạm dừng nhập khẩu gạo trong mùa thu hoạch chính cuối năm; giá chào gạo trắng 5% tấm (Hiệp hội Lương thực VN): Việt Nam 468–472, Thái Lan 498–502, Ấn Độ 399–403 USD/tấn\n"
      "• Đại biểu Nhân dân 3/12/2026, Thời báo Tài chính Việt Nam 3/12/2026 (Cục Thống kê, CPI tháng 11/2026): lương thực giảm 0,16%, giá gạo giảm 0,23% so với tháng trước do nguồn cung dồi dào vụ cuối năm, cạnh tranh giá xuất khẩu, khuyến mại giảm giá\n"
      "• Thời báo Tài chính Việt Nam 4/12/2026 (Sở NN&MT An Giang): lúa tươi IR 50404 6.800–7.000 đồng/kg; gạo thường ở chợ 14.000–15.000 đồng/kg\n"
      "• Báo Văn hóa 4/12/2026, VTV 1/12/2026: gạo nguyên liệu IR 504 9.200–9.300 đồng/kg\n"
      "• Cùng kỳ năm trước: Thời báo Tài chính Việt Nam 6/12/2025 (Sở NN&MT An Giang): lúa tươi IR 50404 5.100–5.300 đồng/kg; Báo Văn hóa 2/12/2025: IR 50404 5.500–5.700 đồng/kg\n"
      "• Nhân Dân 15/11/2026: HTX Tường Lợi, xã Châu Phong, An Giang, vụ hè thu 2026: chi phí 25,23 triệu đồng/ha, thấp hơn ruộng đối chứng khoảng 2,2 triệu; lợi nhuận 26,61 triệu đồng/ha với giá lúa tươi 7.200 đồng/kg, cao hơn đối chứng khoảng 760.000 đồng\n"
      "• Dân trí 11/9/2026: nông dân ở Hòn Đất bán lúa 6.000 đồng/kg, mỗi công lãi chưa tới 2 triệu đồng; phân urê gần 1 triệu đồng/bao 50 kg (tháng 5), DAP 1,4–1,5 triệu, NPK xấp xỉ 1 triệu\n"
      "• Lần trước – Thời báo Tài chính Việt Nam 10/12/2025 (Hải quan): 11 tháng 2025 xuất khẩu gạo 7,53 triệu tấn, 3,85 tỷ USD, giảm 10,9% về lượng và 27,4% về trị giá, bình quân 511,09 USD/tấn; Trung tâm WTO – VCCI 19/12/2025 (theo PNA): Philippines tạm ngừng nhập khẩu gạo bốn tháng từ tháng 9/2025, tăng thuế nhập khẩu gạo từ 15% lên 20% từ 1/1/2026, nhập 4,8 triệu tấn năm 2024 (kỷ lục) và 3,5 triệu tấn năm 2025\n"
      "• Em tự tính: 15.000 - 7.000 = 8.000 đồng (mức cao của hai khoảng giá). Lúa tươi cao hơn cùng kỳ ít nhất 6.800 - 5.700 = 1.100 đồng/kg. Ruộng làm kiểu cũ (đối chứng) Châu Phong: chi phí 25,23 + 2,2 ≈ 27,4 triệu/ha, lãi 26,61 - 0,76 ≈ 25,85 triệu/ha; 1 công = 1.000 m² nên mỗi công chi phí khoảng 2,7 triệu, lãi khoảng 2,6 triệu; 3 công ≈ 7,76 triệu/vụ (gần 8 triệu), chia 3 tháng ≈ 2,6 triệu/tháng. Mô hình HTX: chi phí giảm 2,2 triệu/ha nhưng doanh thu thấp hơn khoảng 1,44 triệu/ha (Nhân Dân), lãi chỉ hơn 0,76 triệu/ha, tức hơn khoảng 230.000 đồng cho 3 công. Quy đổi thóc ra gạo (ƯỚC): theo Báo Chính phủ 29/2/2016 (Thông tư 04/2016/TT-BTC), định mức thu hồi xay xát thóc dự trữ thành gạo 20% tấm là 66,5%, tức 1 kg gạo cần khoảng 1,5 kg thóc khô (lúa tươi còn cần nhiều hơn); tiền lúa trong 1 kg gạo ≥ 1,5 x 6.800 ≈ 10.200 đồng (hơn 10 nghìn); phần chênh còn lại so với gạo chợ ≤ 15.000 - 10.200 ≈ 4.800 đồng (chưa tới 5 nghìn); nhà máy còn thu tiền cám, tấm, trấu (Báo Văn hóa 4/12/2026: cám 7.900–8.000, tấm 10.600–10.700 đồng/kg). Lãi 3 công tính theo số vụ hè thu, chưa tính công của chính người trồng và tiền đất. Năm 2025: giá bình quân ≈ (1 - 27,4%)/(1 - 10,9%) ≈ 0,815 lần năm 2024. Philippines 4,8 - 3,5 = 1,3 triệu tấn. "
      "Ví dụ giả định nhà Vy: 10 kg gạo/tháng x 15.000 = 150.000 đồng; giảm 0,23% ≈ 345 đồng; tiền ăn 4 triệu/tháng nên tiền gạo ≈ 3,75%; lương Vy giả định 12 triệu/tháng. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Giá cả, nông sản, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính thử chi tiêu nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-12', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 12/12 đã đủ thì chuyển 13/12 17:00 hoặc kho dự phòng (số liệu giá lúa đầu tháng 12/2026)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá lúa hôm nay', 'giá gạo hôm nay', 'giá lúa An Giang', 'xuất khẩu gạo 2026', 'giá gạo xuất khẩu', 'nông dân trồng lúa lời bao nhiêu', 'chi phí trồng lúa', 'Philippines nhập khẩu gạo', 'giá gạo chợ', 'chứng khoán Huy Nguyễn'],
    bia_hook=['LÚA 7.000Đ', 'GẠO 15.000Đ'], badge='TỪ RUỘNG TỚI BỮA CƠM', bia_anh=HCM,
    bia_hook_b=['BA CÔNG RUỘNG', 'LỜI MẤY ĐỒNG?'], badge_b='MỘT VỤ BA THÁNG',
    bia_hook_c=['GẠO XUẤT RẺ ĐI', 'AI THIỆT???'], badge_c='GIÁ XUẤT GIẢM 4,9%',
    reel_hook='LÚA RUỘNG 7.000 ĐỒNG|GẠO CHỢ 15.000 ĐỒNG???',
    fb_post=("Đầu tháng 12/2026: lúa tươi loại thường ở miền Tây 6.800–7.000 đ/kg, gạo thường ở chợ 14.000–15.000 đ/kg (Thời báo Tài chính, Sở NN&MT An Giang).\n"
             "👉 Xuất khẩu gạo 11 tháng khoảng 7,6 triệu tấn, giá bình quân giảm 4,9% (TTXVN)\n👉 Tháng 11, giá gạo trong nước giảm 0,23% (Cục Thống kê)\n"
             "Tiền gạo nhà anh chị chiếm bao nhiêu phần trăm tiền ăn mỗi tháng?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: LÚA RUỘNG 7.000, GẠO CHỢ 15.000 (NV1 6/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
