# -*- coding: utf-8 -*-
# NV1 10/12/2026 22:04 – VIDEO DÀI kênh chính CH1512TP "Bắc Ninh GRDP 5.852 đô/người, thu nhập 6,02 triệu: vì sao lệch?" (đăng 15/12/2026 17:00).
# Lý do chọn: video đối thủ "10 địa phương bứt phá kinh tế 2026" ~300 nghìn view/tuần; góc mới so GIỮA CÁC TỈNH (khác CH0212TL, CH1611GDP).
# Nguồn (mở trang gốc 10/12/2026):
#  - Thời báo Tài chính VN 3/10/2026 + Tin nhanh chứng khoán 4/10/2026 (Cục Thống kê): GDP 9T/2026 +9,01%; GRDP 9T: Quảng Ninh 12,54%, Hà Tĩnh 12,36%,
#    Hải Phòng 12,08%, Bắc Ninh 11,81%, Ninh Bình 11,31%; 12/34 địa phương từ 10% trở lên.
#  - Tiền Phong 4/10/2026: Hà Nội 9T 8,85%, TP.HCM 9,06%; Cục trưởng Cục Thống kê: phân biệt tốc độ tăng với quy mô đóng góp.
#  - VTC News 1/10/2026: Bắc Ninh GRDP 9T 427.541 tỷ, công nghiệp-xây dựng 70,8% cơ cấu; chế biến chế tạo +17,1%.
#  - UBND Bắc Ninh (bacninh.gov.vn 15/1/2026): GRDP/người 2025 ước 5.852 USD/năm.
#  - Thời báo Tài chính VN 8/1/2026: Quảng Ninh GRDP/người 2025 10.402 USD.
#  - CafeF 30/7/2026 (KSMS 2025 Cục Thống kê, công bố 7/2026): thu nhập BQ đầu người/tháng 2025 (không tính 7 TP trực thuộc TW): Quảng Ninh 6,917 tr,
#    Ninh Bình 6,572, Hưng Yên 6,551, Bắc Ninh 6,020. Thông cáo KSMS 2025 (nso.gov.vn 3/7/2026): cả nước 6,0 tr, +10,9%.
#  - Cục Thống kê (nso.gov.vn, khái niệm chỉ tiêu): thu nhập BQ đầu người = tổng thu nhập năm của hộ dân cư chia tổng dân số, chia 12 tháng.
#  - Đại Đoàn Kết 5/1/2026 (Cục Thống kê): GDP/người 2025 125,5 triệu đồng = 5.026 USD.
#  - Tiền Phong 28/11/2026 (Sở Nội vụ Bắc Ninh): 2026 hơn 3.400 DN, hơn 677.600 lao động, lương BQ hơn 11 triệu/người/tháng.
#  - Tiền Phong 30/11/2026: nữ công nhân điện tử quê Lạng Sơn ở Bắc Ninh 10 năm: thu nhập khoảng 11 tr, trừ trọ ăn ở còn khoảng 6 tr, học của con khoảng 3 tr.
#  - Tạp chí Quản lý nhà nước 27/8/2026: khoảng 568.000 công nhân KCN Bắc Ninh cuối 2025, khoảng 64% ngoại tỉnh.
#  - CafeF 29/10/2026 (theo Tiền Phong): NOXH KCN Yên Phong giá bán 12,32 triệu/m² (gồm VAT, bảo trì).
#  - Nhà đầu tư 21/6/2018: Hà Tĩnh 6T/2018 tăng 32,94%, chế biến chế tạo +248,95% nhờ thép ổn định. Nhà đầu tư 9/7/2020: 2018 20,65%, 2019 gần 10%, 6T/2020 0,1% (thép giảm, Covid).
#  - VietnamPlus 3/11/2026: NĐ 399/2026/NĐ-CP, từ 1/1/2027 lương tối thiểu vùng 1 từ 5,31 lên 5,7 triệu.
# Em tự tính: tỷ lệ quy đổi Cục Thống kê dùng cho GDP 2025 = 125,5 triệu / 5.026 USD = 24.970 đ/USD; Bắc Ninh 5.852 USD x 24.970 = 146 triệu/năm = 12,2 triệu/tháng
#   (ước, tỉnh có thể dùng tỷ giá khác); 6,02 / 12,2 = 49% (khoảng một nửa). Quảng Ninh/Bắc Ninh: GRDP/người 10.402/5.852 = 1,78 lần (gần gấp đôi);
#   thu nhập/người 6,917/6,020 = 1,15 (cao hơn khoảng 15%). NOXH 50 m² x 12,32 = 616 triệu; 616/11 = 56 tháng lương BQ Bắc Ninh 2026.
#   Ví dụ giả định nhà Hằng: lương 11 tr; trọ 2 + ăn đi lại 2,5 + gửi về 4 => còn 2,5 tr (23%); ở quê lương 8 tr, góp ăn nuôi con 4 + đi lại 0,5 => còn 3,5 tr (44%).
# Hằng, Cường, mẹ chồng, chú Bảy, chị Mai là nhân vật hư cấu (chỉ ghi trong MT, KHÔNG đọc).
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261210_2204'
KEY = 'CH1512TP'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('BẮC NINH TĂNG 11,81%', 'LƯƠNG MÌNH CÓ TĂNG THEO?'), cols=CC, noti=dict(gio='20:10', ngay='Chủ nhật 6/12', items=[
        ('Tin tức', 'Tóm tắt theo Thời báo Tài chính VN · 3/10/2026', 'GRDP 9 tháng 2026: Bắc Ninh tăng 11,81%, đứng thứ 4 cả nước', V_),
        ('Mẹ', 'Cuộc gọi đến', 'Về quê mà làm, quê mình cũng tăng hai con số', R_)]),
      say=("Tỉnh anh chị đang sống tăng trưởng thật nhanh, vậy tiền lương trong túi anh chị có tăng nhanh theo không? "
           "Chín tháng năm nay, Bắc Ninh tăng trưởng hơn mười một phẩy tám phần trăm, đứng thứ tư cả nước. "
           "Tối Chủ nhật, chị Hằng vừa đọc xong tin ấy thì mẹ chồng gọi lên: về quê mà làm, quê mình cũng tăng hai con số đấy.")),
 dict(k='bignum', short=True, anh=HN, cap=('GRDP 5.852 ĐÔ MỖI NGƯỜI', 'THU NHẬP 6,02 TRIỆU MỖI THÁNG'), cols=CR,
      value=5852, fmt='{:,.0f}', unit=' ĐÔ', top='GRDP BÌNH QUÂN ĐẦU NGƯỜI BẮC NINH NĂM 2025 · MỘT NĂM · SỐ ƯỚC',
      sub='UBND tỉnh Bắc Ninh 15/1/2026 · Thu nhập đầu người 6,02 triệu/tháng: Cục Thống kê, KSMS 2025', col=R_,
      say=("GRDP là phần giá trị một địa phương làm thêm ra trong năm, sau khi trừ tiền nguyên liệu. Năm ngoái, GRDP chia đều mỗi người dân Bắc Ninh ước năm nghìn tám trăm năm mươi hai đô la, em quy đổi ra khoảng mười hai triệu đồng mỗi tháng. "
           "Nhưng thu nhập bình quân đầu người năm ấy, theo Cục Thống kê, chỉ hơn sáu triệu, khoảng một nửa. "
           "Nửa kia ở đâu? Cuối phim em gửi anh chị một phép thử, tự soi được trong năm phút.")),
 D3('pk', ('trang', 'dienthoai', 'worried'), ('hung', 'noi', 'smile'), 'TỐI CHỦ NHẬT · PHÒNG TRỌ', ('Ở LẠI, VỀ QUÊ', 'HAY LÊN HÀ NỘI?'),
    ("Em, Huy Nguyễn, kể chuyện chị Hằng, ba mươi mốt tuổi, công nhân lắp ráp linh kiện điện tử ở xã Yên Phong, Bắc Ninh, quê Nam Định cũ, nay thuộc tỉnh Ninh Bình. "
     "Chồng chị, anh Cường, làm ở Hà Nội, cuối tuần mới sang. Con trai bốn tuổi ở quê với bà nội. "
     "Cuộc gọi ấy làm hai vợ chồng tính đến khuya: ở lại, về quê, hay lên Hà Nội?")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Xe hàng chạy lúc nửa đêm', V_), ('2. Mâm cơm bốn người ở quê', V_), ('3. Tin nhắn ngày mùng mười', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần. Một, những chuyến xe hàng lúc nửa đêm. "
           "Hai, mâm cơm bốn người ở quê. Ba, tin nhắn ngày mùng mười hằng tháng.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Phong bì lương của Hằng', cap=('LƯƠNG 11 TRIỆU', 'CUỐI THÁNG CÒN 2,5 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='CHI TIÊU MỖI THÁNG CỦA HẰNG (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · lương 11 triệu', dau='VÍ DỤ', dieu=[
        ('Tiền trọ, điện nước', '2 TRIỆU'), ('Ăn uống, đi lại', '2,5 TRIỆU'), ('Gửi về quê nuôi con', '4 TRIỆU'), ('Còn lại cuối tháng', '2,5 TRIỆU')]),
      say=("Em giả định phong bì lương của Hằng mười một triệu đồng mỗi tháng. Trừ tiền trọ, ăn uống, đi lại và bốn triệu gửi về quê nuôi con, cuối tháng còn khoảng hai triệu năm trăm nghìn đồng.")),
 dict(k='noti', cap=('LƯƠNG BÌNH QUÂN BẮC NINH', 'HƠN 11 TRIỆU MỖI THÁNG'), cols=CC, moc=True, noti=dict(gio='21:30', ngay='Chủ nhật 6/12', items=[
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 28/11/2026', 'Bắc Ninh: lương bình quân 2026 hơn 11 triệu đồng/người/tháng', V_),
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 30/11/2026', 'Công nhân điện tử: thu nhập khoảng 11 triệu, trừ trọ, ăn uống còn khoảng 6 triệu', R_)]),
      say=("Theo Sở Nội vụ Bắc Ninh, lương bình quân năm nay hơn mười một triệu đồng một người mỗi tháng. "
           "Một chị công nhân điện tử kể với báo Tiền Phong: thu nhập khoảng mười một triệu, trừ trọ, ăn uống còn khoảng sáu triệu.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('trang', 'noi', 'worried'), 'SÁNG SỚM THỨ HAI · QUÁN NƯỚC', ('"HÀNG ĐI NHIỀU THẾ', 'BẮC NINH GIÀU LÀ PHẢI"'),
    ("Sáng sớm thứ Hai, chú Bảy chủ nhà trọ vừa rót trà vừa chỉ ra đường lớn. Chú bảo, đêm nào cũng nghe xe chở hàng chạy ra khỏi khu công nghiệp. Hàng đi nhiều thế, Bắc Ninh giàu là phải.")),
 # ---- Chương 2
 dict(k='bars', ch='Chương 2 – Nơi nào tăng nhanh nhất?', anh=HN, cap=('12 TỈNH, THÀNH TĂNG', 'TỪ 10% TRỞ LÊN'), cols=CC, moc=True,
      top='TĂNG TRƯỞNG GRDP 9 THÁNG 2026, % · CỤC THỐNG KÊ · THỜI BÁO TÀI CHÍNH VN 3/10/2026',
      bars=[('Quảng Ninh', 12.54, G_, '12,54%'), ('Bắc Ninh', 11.81, X_, '11,81%'), ('Ninh Bình', 11.31, V_, '11,31%')],
      say=("Ai đứng đầu? Theo Cục Thống kê, chín tháng năm nay Quảng Ninh tăng hơn mười hai phẩy năm phần trăm, đứng đầu cả nước. Bắc Ninh thứ tư, còn Ninh Bình, quê Hằng, thứ năm. "
           "Mười hai tỉnh, thành tăng từ mười phần trăm trở lên, cả nước khoảng chín phần trăm.")),
 dict(k='noti', cap=('HÀ NỘI 8,85%, TP.HCM 9,06%', 'CHẬM HƠN, QUY MÔ LỚN HƠN'), cols=CC, moc=True, noti=dict(gio='12:05', ngay='Thứ Hai 7/12', items=[
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 4/10/2026', 'GRDP 9 tháng: Hà Nội tăng 8,85%, TP.HCM tăng 9,06%', V_),
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 4/10/2026', 'Cục trưởng Cục Thống kê: cần phân biệt tốc độ tăng với quy mô', X_)]),
      say=("Hà Nội, nơi chồng Hằng làm, chín tháng tăng gần tám phẩy chín phần trăm. "
           "Cục trưởng Cục Thống kê nhắc: cần phân biệt tốc độ tăng với quy mô, tức độ lớn của cả nền kinh tế; nơi lớn thì mỗi phần trăm tăng thêm là nhiều tiền hơn.")),
 dict(k='call', cap=('"NINH BÌNH CŨNG TĂNG 11,31%', 'VỀ ĐÂY Ở VỚI MẸ"'), cols=CC, moc=True, call=dict(ten='Mẹ (ở quê)', phu='Đang gọi', mau=V_, loi=[
        'Ninh Bình cũng tăng 11,31% đấy', 'Về đây ở với mẹ, khỏi tiền trọ', 'Thằng bé nhớ mẹ lắm']),
      say=("Tối thứ Hai, mẹ chồng lại gọi. Bà nghe đài nói quê mình chín tháng tăng hơn mười một phẩy ba phần trăm. "
           "Bà bảo, về đây ở với mẹ, khỏi mất tiền trọ. "
           "Đầu dây, Hằng nghe tiếng bát đũa. Mâm cơm quê có bốn người: bà, ông nội đã nghỉ làm, em chồng đang đi học, và con trai chị. Chỉ bà còn làm ruộng.")),
 D3('pk', ('trang', 'dienthoai', 'worried'), None, 'TỐI THỨ HAI · PHÒNG TRỌ', ('NƠI TĂNG NHANH', 'CÓ PHẢI NƠI ĐÁNG ĐẾN?'),
    ("Cúp máy, Hằng ngồi một mình trong căn phòng mười hai mét vuông. Bắc Ninh tăng nhanh, quê cũng tăng nhanh, Hà Nội chậm hơn, "
     "vậy nơi nào nhà chị sống khá hơn? Chị chưa có câu trả lời, chỉ biết tăng trưởng bao nhiêu cũng không trả hộ tiền trọ."), nguoc=True),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Cú lật: nơi giàu, người có giàu?', cap=('THU NHẬP MỖI NGƯỜI 2025', 'NINH BÌNH TRÊN BẮC NINH'), cols=CR, moc=True, giay=dict(
        tieu_de='THU NHẬP BÌNH QUÂN ĐẦU NGƯỜI MỘT THÁNG · NĂM 2025', so='Khảo sát mức sống dân cư 2025, Cục Thống kê · theo CafeF 30/7/2026', dau='TIN THẬT', dieu=[
        ('Quảng Ninh', '6,917 TRIỆU'), ('Ninh Bình', '6,572 TRIỆU'), ('Hưng Yên', '6,551 TRIỆU'), ('Bắc Ninh', '6,020 TRIỆU')]),
      say=("Giờ là cú lật. Thứ Tư, Hằng đọc khảo sát mức sống năm ngoái của Cục Thống kê. "
           "Lúc khảo sát, Quảng Ninh và Bắc Ninh còn là tỉnh. Không tính bảy thành phố trực thuộc Trung ương khi ấy, Quảng Ninh có thu nhập bình quân đầu người cao nhất, hơn sáu triệu chín trăm nghìn đồng mỗi tháng. "
           "Ninh Bình mới, gồm cả Nam Định cũ quê Hằng, đứng thứ hai, gần sáu triệu sáu trăm nghìn. Bắc Ninh, nơi chị đang làm, chỉ hơn sáu triệu.")),
 dict(k='chat', short=True, cap=('"BẮC NINH TĂNG NHANH HƠN', 'MÀ THU NHẬP THẤP HƠN?"'), cols=CR, moc=True, chat=dict(ten='Anh Cường', tv='Đang hoạt động', gio='21:45', mau=X_, msgs=[
        ('me', 'Thu nhập mỗi người ở quê còn cao hơn Bắc Ninh anh ạ'),
        ('Anh Cường', 'Lạ nhỉ, Bắc Ninh nhiều nhà máy thế cơ mà'),
        ('Anh Cường', 'Hay em về quê thật?')]),
      say=("Hằng nhắn cho chồng. Anh Cường trả lời: lạ nhỉ, Bắc Ninh nhiều nhà máy thế cơ mà.")),
 dict(k='cards', anh=HN, cap=('GRDP/NGƯỜI GẤP 1,78 LẦN', 'THU NHẬP CHỈ HƠN 15%'), cols=CC, moc=True,
      cards=[('GRDP/NGƯỜI 1,78 LẦN', 'Quảng Ninh so với Bắc Ninh', '10.402 và 5.852 đô, 2025'), ('THU NHẬP HƠN 15%', 'Quảng Ninh so với Bắc Ninh', 'Năm 2025 · em tự tính')],
      say=("Năm ngoái, GRDP bình quân đầu người của Quảng Ninh gấp gần một phẩy tám lần Bắc Ninh. "
           "Vậy mà thu nhập bình quân đầu người chỉ cao hơn khoảng mười lăm phần trăm, em tự tính. "
           "Vậy phần chênh ấy đi đâu? Em để dành, cuối phim anh chị sẽ thấy.")),
 D3('cf', ('cuong', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'TỐI THỨ TƯ · QUÁN NƯỚC', ('"CHÚ CHỊU', 'CHỈ BIẾT TRỌ VẪN KÍN"'),
    ("Hằng kể chuyện bảng số cho chú Bảy. Chú gãi đầu, bảo chú chịu, chỉ biết phòng trọ của chú tháng nào cũng kín người."), nguoc=True),
 dict(k='noti', short=True, cap=('NGÀY MÙNG MƯỜI', 'BỐN TRIỆU VỀ QUÊ'), cols=CC, moc=True, noti=dict(gio='07:02', ngay='Thứ Năm 10/12', items=[
        ('Ngân hàng', 'Biến động số dư', 'TK của bạn -4.000.000 VND. Nội dung: Hang gui me nuoi chau thang 12', V_),
        ('Mẹ', 'Tin nhắn', 'Mẹ nhận rồi, mua sữa cho thằng bé', G_)]),
      say=("Sáng thứ Năm, ngày mùng mười, Hằng chuyển bốn triệu đồng về cho mẹ như mọi tháng.")),
 # ---- Chương 4
 dict(k='giay', ch='Chương 4 – Lần trước: Hà Tĩnh', cap=('6 THÁNG 2018 TĂNG 32,94%', '6 THÁNG 2020 CÒN 0,1%'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC: HÀ TĨNH VÀ MỘT DỰ ÁN THÉP LỚN', so='Nhà đầu tư 21/6/2018 · Nhà đầu tư 9/7/2020', dau='LẦN TRƯỚC', dieu=[
        ('6 tháng đầu 2018', 'TĂNG 32,94%'), ('Động lực chính', 'DỰ ÁN THÉP ỔN ĐỊNH'), ('6 tháng đầu 2020', 'TĂNG 0,1%'), ('Lý do', 'THÉP GIẢM, COVID-19')]),
      say=("Lần trước, Hà Tĩnh từng tăng như tên lửa. Sáu tháng đầu năm hai nghìn không trăm mười tám, tỉnh này tăng gần ba mươi ba phần trăm, chủ yếu nhờ một dự án gang thép lớn đi vào ổn định. "
           "Sáu tháng đầu năm hai nghìn không trăm hai mươi, khi sản lượng thép giảm và dịch bệnh ập đến, chỉ còn khoảng không phẩy một phần trăm. "
           "Nếu nhà máy Hằng làm cũng chững lại như thế, lương chị có còn mười một triệu? Còn Bắc Ninh hôm nay thì sao?")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: tăng hai con số, top đầu', V_), ('Giống: công nghiệp kéo chính', V_), ('Khác: hàng chục khu công nghiệp', G_), ('Khác: có số lương để đối chiếu', G_)],
      say=("Hai điểm giống: tăng hai con số, đứng nhóm đầu; và công nghiệp kéo chính, ở Bắc Ninh công nghiệp và xây dựng chiếm gần bảy mươi mốt phần trăm nền kinh tế. "
           "Hai điểm khác: Bắc Ninh có hàng chục khu công nghiệp, không trông vào một dự án; và lần này đã có số lương, thu nhập công bố để người làm công tự đối chiếu.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'SÁNG THỨ BẢY · VĂN PHÒNG', ('"LÀM RA NHIỀU THẾ', 'SAO NGƯỜI CẦM VỀ ÍT?"'),
    ("Sáng thứ Bảy, hai vợ chồng Hằng ghé văn phòng em ở Hà Nội. Hằng hỏi: nơi làm ra nhiều thế, sao người ở đó cầm về ít, và nhà em nên ở đâu? "
     "Em bảo chị cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHI TIẾT 1 · XE HÀNG NỬA ĐÊM', ('CHI TIẾT 1: XE HÀNG NỬA ĐÊM', 'GRDP GỒM CẢ LỢI NHUẬN, MÁY MÓC'),
    ("Chi tiết một, những chuyến xe hàng nửa đêm. GRDP là phần giá trị làm thêm ra, sau khi trừ tiền nguyên liệu; trong đó có tiền lương, lợi nhuận, hao mòn máy móc và thuế. "
     "Phần lợi nhuận thuộc về chủ đầu tư, nhiều nhà máy là vốn nước ngoài. Năm nghìn tám trăm năm mươi hai đô la mỗi người chưa phải tiền lương chia đều."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 2 · MÂM CƠM BỐN NGƯỜI', ('CHI TIẾT 2: MÂM CƠM BỐN NGƯỜI', 'THU NHẬP CHIA CẢ NHÀ'),
    ("Chi tiết hai, mâm cơm bốn người ở quê. Thu nhập bình quân đầu người, Cục Thống kê lấy tổng thu nhập các hộ chia cho toàn bộ dân số, kể cả trẻ con, người già, người đi học. "
     "Mâm cơm bốn người, chỉ một người làm ra tiền. Chi tiết này giải thích vì sao sáu triệu thấp hơn lương mười một triệu, ở nơi nào cũng vậy.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 3 · NGÀY MÙNG MƯỜI', ('CHI TIẾT 3: TIN NHẮN MÙNG MƯỜI', 'LÀM MỘT NƠI, TIÊU MỘT NƠI'),
    ("Chi tiết ba, tin nhắn ngày mùng mười. Theo một bài trên Tạp chí Quản lý nhà nước, khoảng sáu mươi tư phần trăm công nhân các khu công nghiệp Bắc Ninh là người ngoại tỉnh, như Hằng. "
     "Lương nhận ở Bắc Ninh, nhưng mỗi tháng nhiều người gửi tiền về quê nuôi con, nuôi bố mẹ, và tiền ấy được tiêu ở quê. "
     "Em không khẳng định đó là lý do quê Hằng có thu nhập đầu người cao hơn, chỉ thấy: nơi làm ra tiền và nơi tiêu tiền nhiều khi là hai nơi khác nhau."), nguoc=True),
 dict(k='checklist', anh=HN, cap=('LỜI GIẢI', 'ĐỪNG CHỌN THEO % TĂNG TRƯỞNG'), cols=CC, moc=True,
      items=[('GRDP gồm cả lợi nhuận, máy móc', V_), ('Thu nhập đầu người chia cả nhà', V_), ('Làm một nơi, tiêu một nơi', V_)],
      say=("Điều này nghĩa là gì với túi tiền anh chị? Tốc độ tăng trưởng của một địa phương cho biết nơi ấy nhiều việc, chứ không cho biết túi tiền nhà mình. Câu hỏi đúng là: ở mỗi nơi, cuối tháng nhà mình còn lại bao nhiêu.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà Hằng', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ HẰNG'), cols=CC, moc=True,
      cards=[('Ở LẠI BẮC NINH', 'Nhà ở xã hội Yên Phong', '12,32 triệu đồng/m²'), ('VỀ QUÊ NINH BÌNH', 'Ở cùng mẹ, gần con', 'Hỏi lương tận nhà máy'), ('LÊN HÀ NỘI', 'Ở cùng chồng', 'Tính tiền thuê nhà trước')],
      say=("Nhà Hằng có ba con đường. Một, ở lại Bắc Ninh, tính chuyện nhà ở xã hội. Một dự án ở Yên Phong công bố giá hơn mười hai triệu ba trăm nghìn đồng một mét vuông. "
           "Căn năm mươi mét vuông khoảng sáu trăm mười sáu triệu, em tự tính, bằng năm mươi sáu tháng lương bình quân Bắc Ninh. "
           "Hai, về quê ở cùng mẹ, gần con, nhưng phải hỏi lương tận nhà máy. Ba, lên Hà Nội ở cùng chồng, tính tiền thuê nhà trước.")),
 dict(k='chat', cap=('NHÀ MÁY GẦN QUÊ', 'LƯƠNG KHOẢNG 8 TRIỆU'), cols=CC, moc=True, chat=dict(ten='Chị Mai tuyển dụng', tv='Đang hoạt động', gio='15:20', mau=G_, msgs=[
        ('me', 'Chị ơi, bên mình lương công nhân lắp ráp khoảng bao nhiêu ạ?'),
        ('Chị Mai tuyển dụng', 'Cả phụ cấp khoảng 8 triệu một tháng'),
        ('me', 'Dạ, em cảm ơn chị, em tính rồi báo lại')]),
      say=("Chiều thứ Bảy, Hằng nhắn hỏi chị Mai, tuyển dụng của một nhà máy gần nhà mẹ chồng. Lương công nhân lắp ráp cả phụ cấp khoảng tám triệu đồng mỗi tháng.")),
 dict(k='giay', cap=('LƯƠNG ÍT HƠN 3 TRIỆU', 'CUỐI THÁNG CÒN NHIỀU HƠN?'), cols=CC, moc=True, giay=dict(
        tieu_de='SO HAI NƠI LÀM VIỆC CỦA HẰNG (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · mỗi tháng', dau='VÍ DỤ', dieu=[
        ('Bắc Ninh: lương', '11 TRIỆU'), ('Bắc Ninh: còn lại cuối tháng', '2,5 TRIỆU'), ('Quê: lương', '8 TRIỆU'), ('Quê: còn lại cuối tháng', '3,5 TRIỆU')]),
      say=("Hai vợ chồng viết lại. Ở Bắc Ninh, cuối tháng còn khoảng hai triệu năm trăm nghìn. "
           "Ở quê, em giả định lương tám triệu, góp với mẹ bốn triệu tiền ăn và nuôi con, thêm năm trăm nghìn đi lại, còn khoảng ba triệu năm trăm nghìn. "
           "Lương ít hơn ba triệu, cuối tháng lại có thể còn nhiều hơn một triệu.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'TỐI THỨ BẢY · PHÒNG TRỌ', ('SO TIỀN CÒN LẠI', 'KHÔNG SO % TĂNG TRƯỞNG'),
    ("Tối thứ Bảy, Cường bảo vợ: từ giờ hai vợ chồng so tiền còn lại cuối tháng, chứ không so phần trăm tăng trưởng nữa. "
     "Hằng ghi thêm một dòng: hỏi kỹ nhà máy gần quê về tăng lương và bảo hiểm.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'CUỐI THÁNG CÒN BAO NHIÊU?'), cols=CC, moc=True,
      items=[('A. Còn từ 30% lương trở lên', G_), ('B. Còn từ 10% đến dưới 30%', V_), ('C. Dưới 10%, hoặc phải vay thêm', R_)],
      say=("Phép thử cho nhà mình. Lấy lương thực nhận cả nhà, trừ tiền nhà, ăn uống, đi lại, nuôi con và tiền gửi về quê, xem còn bao nhiêu phần trăm. "
           "A, còn từ ba mươi phần trăm lương trở lên. B, còn từ mười phần trăm đến dưới ba mươi phần trăm. C, còn dưới mười phần trăm, hoặc phải vay thêm. Mốc này em tự đặt.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN GIỮA 2027'), cols=CC, moc=True,
      items=[('GRDP cả năm 2026 từng nơi', V_), ('Lương tối thiểu vùng 2 từ 2027', V_), ('Khảo sát mức sống năm 2026', V_)],
      say=("Ba điều nên theo dõi. Một, tăng trưởng cả năm nay của từng địa phương, năm ngoái Cục Thống kê công bố đầu tháng một. "
           "Hai, lương tối thiểu vùng, tức mức thấp nhất doanh nghiệp được trả. Xã Yên Phong, nơi Hằng làm, thuộc vùng hai; từ ngày một tháng một năm sau, mức này lên năm triệu tám mươi nghìn đồng mỗi tháng. "
           "Ba, khảo sát mức sống năm nay, năm ngoái số được công bố vào tháng bảy.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'dienthoai', 'smile'), 'KẾT · CHỦ NHẬT 13/12', ('TĂNG TRƯỞNG BAO NHIÊU', 'KHÔNG BẰNG NHÀ CÒN BAO NHIÊU'),
    ("Chủ nhật, Hằng gọi cho mẹ chồng. Chị chưa hứa về quê, chỉ nói: con làm hết Tết ở đây, hỏi kỹ nhà máy gần nhà, tháng nào cũng ghi lại còn bao nhiêu. "
     "Bên kia, bà cười: thế là con biết tính rồi."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('LƯƠNG, GIÁ NHÀ, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Tin vĩ mô, lương, giá nhà', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin vĩ mô, lương, giá nhà em cập nhật mỗi ngày trên web chứng khoán Huy Nguyễn chấm com. Muốn tính cùng, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'CUỐI THÁNG CÒN BAO NHIÊU?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: cuối tháng, nhà anh chị còn lại bao nhiêu phần trăm lương? A, từ ba mươi phần trăm trở lên. B, từ mười đến dưới ba mươi phần trăm. Hay C, dưới mười phần trăm? "
           "Anh chị đang làm ở đâu, vì sao chọn nơi ấy?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Bắc Ninh 6,02 Triệu, Quê Ninh Bình 6,57: Vì Sao Thua?'
MT = ("Bắc Ninh tăng trưởng 11,81% trong 9 tháng 2026, đứng thứ 4 cả nước. Năm 2025, GRDP bình quân đầu người Bắc Ninh ước 5.852 USD/năm (khoảng 12 triệu đồng/tháng, em quy đổi), "
      "nhưng thu nhập bình quân đầu người chỉ 6,02 triệu đồng/tháng. Chị Hằng, công nhân điện tử quê Ninh Bình, đứng giữa ba lựa chọn: ở lại, về quê, hay lên Hà Nội với chồng. "
      "Ba chi tiết, một lần trước (Hà Tĩnh 2018–2020) và một phép thử 5 phút. Hằng, Cường, mẹ chồng, chú Bảy, chị Mai là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• Thời báo Tài chính Việt Nam 3/10/2026, Tin nhanh chứng khoán 4/10/2026 (Cục Thống kê): GDP 9 tháng 2026 tăng 9,01%; GRDP 9 tháng: Quảng Ninh 12,54%, Hà Tĩnh 12,36%, Hải Phòng 12,08%, Bắc Ninh 11,81%, Ninh Bình 11,31%; 12/34 địa phương tăng từ 10% trở lên\n"
      "• Tiền Phong 4/10/2026: Hà Nội 9 tháng tăng 8,85%, TP.HCM 9,06%; Cục trưởng Cục Thống kê: cần phân biệt tốc độ tăng trưởng với quy mô đóng góp\n"
      "• VTC News 1/10/2026: Bắc Ninh GRDP 9 tháng 427.541 tỷ đồng; công nghiệp và xây dựng chiếm 70,8% cơ cấu\n"
      "• Cổng TTĐT tỉnh Bắc Ninh 15/1/2026: GRDP bình quân đầu người 2025 ước 5.852 USD/năm\n"
      "• Thời báo Tài chính Việt Nam 8/1/2026: GRDP bình quân đầu người Quảng Ninh 2025 đạt 10.402 USD\n"
      "• CafeF 30/7/2026 (Khảo sát mức sống dân cư 2025, Cục Thống kê): thu nhập bình quân đầu người một tháng 2025, không tính 7 TP trực thuộc TW: Quảng Ninh 6,917 triệu, Ninh Bình (địa giới mới sau sáp nhập, gồm Nam Định và Hà Nam cũ) 6,572 triệu, Hưng Yên 6,551 triệu, Bắc Ninh 6,020 triệu; cả nước 6,0 triệu (thông cáo KSMS 2025, 3/7/2026)\n"
      "• Cục Thống kê (khái niệm chỉ tiêu): thu nhập bình quân đầu người = tổng thu nhập trong năm của hộ dân cư chia tổng dân số, chia 12 tháng\n"
      "• Đại Đoàn Kết 5/1/2026 (Cục Thống kê): GDP bình quân đầu người 2025 125,5 triệu đồng, tương đương 5.026 USD\n"
      "• Tiền Phong 28/11/2026 (Sở Nội vụ Bắc Ninh): năm 2026 hơn 3.400 doanh nghiệp, hơn 677.600 lao động, lương bình quân hơn 11 triệu đồng/người/tháng\n"
      "• Tiền Phong 30/11/2026: công nhân điện tử quê Lạng Sơn ở Bắc Ninh, thu nhập khoảng 11 triệu/tháng, trừ trọ, ăn ở còn khoảng 6 triệu\n"
      "• Tạp chí Quản lý nhà nước 27/8/2026: khoảng 568.000 công nhân KCN Bắc Ninh cuối 2025, khoảng 64% là lao động ngoại tỉnh\n"
      "• CafeF 29/10/2026 (theo Tiền Phong): nhà ở xã hội KCN Yên Phong giá bán 12,32 triệu đồng/m² (gồm VAT, bảo trì)\n"
      "• Luật sư Việt Nam 25/8/2026: Quốc hội lập TP Quảng Ninh (hiệu lực 1/9/2026) và TP Bắc Ninh (20/9/2026) trực thuộc Trung ương; số năm 2025 tính khi hai nơi còn là tỉnh\n"
      "• Tạp chí Luật sư Việt Nam (lsvn.vn), danh mục NĐ 399/2026: xã Yên Phong (Bắc Ninh) thuộc vùng II, lương tối thiểu vùng II từ 1/1/2027 tăng từ 4,73 lên 5,08 triệu đồng/tháng (xã Yên Phong vùng II theo NĐ 293/2025; danh mục NĐ 399/2026 trên lsvn.vn vẫn xếp vùng II)\n"
      "• Lần trước – Nhà đầu tư 21/6/2018: Hà Tĩnh 6 tháng 2018 tăng 32,94% khi dự án thép ổn định; Nhà đầu tư 9/7/2020: Hà Tĩnh 2018 tăng 20,65%, 2019 gần 10%, 6 tháng 2020 khoảng 0,1% (sản lượng thép giảm, Covid-19)\n"
      "• VietnamPlus 3/11/2026: Nghị định 399/2026/NĐ-CP, từ 1/1/2027 lương tối thiểu vùng 1 từ 5,31 lên 5,7 triệu đồng/tháng\n"
      "• Em tự tính: tỷ lệ quy đổi Cục Thống kê dùng cho GDP 2025 = 125,5 triệu ÷ 5.026 USD ≈ 24.970 đồng/USD; Bắc Ninh 5.852 USD ≈ 146 triệu/năm ≈ 12,2 triệu/tháng (ước, chỉ để hình dung); "
      "6,02 ÷ 12,2 ≈ 0,49 (khoảng một nửa); Quảng Ninh/Bắc Ninh: GRDP/người 10.402 ÷ 5.852 ≈ 1,78 lần, thu nhập/người 6,917 ÷ 6,020 ≈ 1,15 (cao hơn khoảng 15%); "
      "Quảng Ninh/Bắc Ninh GRDP/người ≈ 1,78 lần; căn NOXH 50 m² × 12,32 triệu ≈ 616 triệu ≈ 56 tháng lương bình quân Bắc Ninh 2026. Lưu ý: GRDP/người, thu nhập/người và lương bình quân là ba thước đo khác nhau.\n"
      "• Ví dụ giả định nhà Hằng: lương 11 triệu, trọ 2 + ăn đi lại 2,5 + gửi về 4 → còn 2,5 triệu; ở quê lương 8 triệu, góp ăn nuôi con 4 + đi lại 0,5 → còn 3,5 triệu. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Tin vĩ mô, lương, giá nhà cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính xem nhà mình ở đâu còn lại nhiều hơn: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-15', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 duyệt gộp (duyet_CH1512TP)',
    du_phong='Nếu 15/12 đã đủ thì chuyển 16/12 17:00 (đề dùng được tới khi Cục Thống kê công bố GRDP cả năm 2026, đầu 1/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['tăng trưởng GRDP 2026', 'tỉnh tăng trưởng nhanh nhất', 'GRDP Bắc Ninh', 'GRDP Quảng Ninh', 'thu nhập bình quân đầu người', 'lương công nhân Bắc Ninh', 'có nên về quê làm việc', 'nhà ở xã hội Bắc Ninh', 'GRDP bình quân đầu người', 'chứng khoán Huy Nguyễn'],
    bia_hook=['BN 6,02 TRIỆU', 'QUÊ 6,57 TR?'], badge='THU NHẬP 2025 · KSMS', bia_anh=HN,
    bia_hook_b=['5.852 USD/NĂM', 'CẦM 6 TRIỆU?'], badge_b='GRDP VS THU NHẬP 2025',
    bia_hook_c=['TỈNH GIÀU', 'NGƯỜI GIÀU?'], badge_c='THẬT KHÔNG???',
    reel_hook='BẮC NINH 6,02 TRIỆU|SAO THUA QUÊ 6,57???',
    fb_post=("Bắc Ninh tăng trưởng 11,81% trong 9 tháng 2026 (Cục Thống kê). Năm 2025, GRDP bình quân đầu người ước 5.852 USD/năm, nhưng thu nhập bình quân đầu người chỉ 6,02 triệu đồng/tháng.\n"
             "👉 Quảng Ninh GRDP/người gần gấp đôi Bắc Ninh, thu nhập/người chỉ cao hơn khoảng 15%\n👉 Tỉnh tăng nhanh nhất có phải nơi nhà mình còn lại nhiều tiền nhất?\n"
             "Cuối tháng, nhà anh chị còn lại bao nhiêu phần trăm lương?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: GRDP 5.852 ĐÔ/NGƯỜI, THU NHẬP 6,02 TRIỆU (NV1 10/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
