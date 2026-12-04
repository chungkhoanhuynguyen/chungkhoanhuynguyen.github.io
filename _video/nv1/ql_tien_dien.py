# -*- coding: utf-8 -*-
# NV1 5/12/2026 – VIDEO DÀI kênh chính "Giá điện giảm 2%, sao nhà 1.000 số lại tăng 37 nghìn?" – tiền điện nhà mình, biểu giá 5 bậc và chuyện "bù chéo".
# Nguồn (đã mở trang gốc 5/12/2026, xem MT):
#   Tiền Phong 31/10/2026 (Phó Thủ tướng: giảm khoảng 2% giá bán lẻ điện từ nay đến 31/3/2027); Nhân Dân 1/11/2026 (từ 1/11/2026 đến hết 31/3/2027, giảm khoảng 44 đ/kWh);
#   VietnamPlus 31/10/2026 (QĐ 1305/QĐ-EVN: giá bình quân 2.159,9037 đ/kWh từ 1/11/2026); VnEconomy 1/11/2026 (lần đầu giảm giá bình quân sau 20 năm, không tính 5 đợt giảm tiền điện COVID-19 gần 17.000 tỷ);
#   Tiền Phong 4/11/2026 (biểu giá sinh hoạt 5 bậc: 0-100: 1.901; 101-200: 2.289; 201-400: 2.894; 401-700: 3.456; từ 701: 3.844 đ/kWh); CafeF 5/11/2026 (theo VTC News: bảng 6 bậc cũ, so hóa đơn 100 kWh -11.600, 1.000 kWh +37.300);
#   CafeF 4/11/2026 (theo VTV, EVN: tính cả giảm 2%, khoảng 98,23% hộ dùng đến 900 kWh được giảm; hộ 2.000 kWh tăng 421.300 đ); SGGP 5/11/2026 (giá kinh doanh dưới 1 kV giờ bình thường 3.089 đ/kWh);
#   Báo Đấu thầu 21/11/2026 & Bộ Công Thương (moit.gov.vn) 21/11/2026 (Luật sửa đổi Luật Điện lực thông qua 21/11/2026, 488/489 ĐB; hiệu lực 1/6/2027; từng bước xóa bỏ bù chéo giữa các nhóm khách hàng
#   chưa tham gia thị trường bán lẻ cạnh tranh, theo lộ trình do Bộ Công Thương trình Thủ tướng quyết định); Người Quan sát 22/11/2026 (giá điện theo giờ cho hộ gia đình chờ lộ trình Thủ tướng quyết định);
#   Tin nhanh chứng khoán 9/11/2023 (tăng 3% từ 4/5/2023, 4,5% từ 9/11/2023); Bộ Công Thương 14/10/2024 (tăng 4,8% từ 11/10/2024, bình quân 2.103,1159); Tuổi Trẻ 9/5/2025 (tăng 4,8% từ 10/5/2025, bình quân 2.204,06).
# Cách tính (em tự tính, python): 1,03 x 1,045 x 1,048 x 1,048 = 1,182 -> 4 lần tăng cộng dồn khoảng 18%; 2.159,9 / 2.103,1 = 1,027 -> giá sau giảm vẫn cao hơn trước 10/5/2025 khoảng 2,7%;
#   1.901 / 2.159,9 = 0,88 -> bậc 1 thấp hơn bình quân khoảng 12%; 3.844 / 2.159,9 = 1,78 -> bậc 5 cao hơn khoảng 78%; 3.089 / 2.159,9 = 1,43 -> kinh doanh giờ bình thường cao hơn khoảng 43%;
#   hóa đơn tính lại từ bảng giá cũ/mới khớp CafeF 5/11: 100 kWh 201.700 -> 190.100; 1.000 kWh 3.150.500 -> 3.187.800; hòa vốn khoảng 903 kWh. Mọi số tiền điện CHƯA gồm VAT.
#   Sửa sau chấm 5/12: bỏ số 400 kWh/20 nghìn (chỉ là phần giảm 2%, bảng giá mới hộ 400 kWh giảm 76.700); bù chéo chỉ nói giữa NHÓM khách hàng; VnEconomy 1/11/2026 đã mở lại: '20 năm', '5 đợt', 'gần 17.000 tỷ' có nguyên văn.
# Loan, Quý, bác Tám là nhân vật hư cấu; số kWh nhà Loan (1.000) và bác Tám (100) là giả định; giả định cả nhà Loan dùng giá sinh hoạt. Không dự đoán giá điện sau 31/3/2027 hay sau khi xóa bù chéo.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261205_0001'
KEY = 'CH0812DI'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('GIÁ ĐIỆN GIẢM 2%', 'NHÀ 1.000 SỐ VẪN TĂNG?'), cols=CR, noti=dict(gio='20:15', ngay='Thứ Năm 5/11', items=[
        ('Tin tức', 'Tóm tắt theo Nhân Dân · 1/11/2026', 'Giá bán lẻ điện bình quân giảm 2% từ 1/11/2026', G_),
        ('Tin tức', 'Tóm tắt theo CafeF · 5/11/2026', 'Hộ dùng 1.000 kWh/tháng: tiền điện tăng 37.300 đồng, chưa gồm VAT', R_)]),
      say=("Tiền điện nhà anh chị tháng này bao nhiêu? "
           "Từ đầu tháng mười một, giá điện bình quân giảm hai phần trăm. Vậy mà theo bảng tính báo đăng, nhà nào dùng cỡ nghìn số điện một tháng lại phải trả thêm ba mươi bảy nghìn ba trăm đồng. "
           "Giá giảm, sao hóa đơn lại tăng?")),
 dict(k='bignum', short=True, anh=HCM, cap=('HỘ 100 SỐ: GIẢM', 'HỘ 1.000 SỐ: TĂNG'), cols=CC,
      value=37300, fmt='{:,.0f}', unit=' ĐỒNG', top='TIỀN ĐIỆN 1 THÁNG CỦA HỘ DÙNG 1.000 kWh · TĂNG SO VỚI TRƯỚC 1/11/2026',
      sub='Hộ 100 kWh giảm 11.600 đồng · CafeF 5/11/2026, chưa gồm VAT', col=R_,
      say=("Cùng đợt ấy, nhà chỉ dùng một trăm số lại bớt được mười một nghìn sáu trăm đồng. "
           "Các số này chưa cộng thuế giá trị gia tăng, hóa đơn thật cao hơn một chút. Một nhà giảm, một nhà tăng. Cuối phim em gửi anh chị một phép thử năm phút để biết nhà mình đứng ở đâu.")),
 D3('pk', ('trang', 'dienthoai', 'worried'), ('hung', 'noi', 'smile'), 'TỐI THỨ NĂM · PHÒNG KHÁCH', ('BÁN BÁNH CUỐN Ở NHÀ', 'ĐIỆN CHẠY TỪ 4 GIỜ SÁNG'),
    ("Em, Huy Nguyễn, kể chuyện nhà chị Loan. Nhân vật hư cấu, số liệu thật. Chị Loan bán bánh cuốn buổi sáng ngay tại nhà. "
     "Bốn giờ sáng nồi tráng bánh đã chạy. Chồng chị, anh Quý, là thợ điện lạnh. "
     "Đọc tin giảm giá điện, anh Quý cười: tháng này đỡ được ít tiền rồi.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Chữ "bình quân" trên tin', V_), ('2. Ngày Quý khoanh trên lịch', V_), ('3. Câu "nhà bác trăm số"', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, chữ bình quân trong mẩu tin giảm giá. "
           "Hai, một ngày anh Quý khoanh đỏ trên tờ lịch treo tường. Ba, câu bác Tám hàng xóm hay nói: nhà bác tháng nào cũng chỉ trăm số.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Một nghìn số điện', cap=('NHÀ CHỊ LOAN', '1.000 SỐ MỖI THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='ĐIỆN NHÀ CHỊ LOAN (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · tổng khoảng 1.000 kWh/tháng', dau='VÍ DỤ', dieu=[
        ('Nồi tráng bánh, nồi hấp', 'MỖI SÁNG'), ('Tủ đông giữ chả, nhân thịt', 'CẢ NGÀY'), ('Hai máy lạnh, bình nóng lạnh', 'BUỔI TỐI'), ('Tổng điện một tháng', 'KHOẢNG 1.000 SỐ')]),
      say=("Em giả định thế này: sáng nồi tráng bánh và nồi hấp, tủ đông chạy suốt ngày, tối hai máy lạnh và bình nóng lạnh. "
           "Cộng lại cỡ nghìn số điện mỗi tháng. Một số điện chính là một ki lô oát giờ, đơn vị ghi trên công tơ.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'worried'), 'TỐI THỨ NĂM · ANH QUÝ ĐỌC TIẾP', ('"GIẢM HAI PHẦN TRĂM', 'SAO NHÀ MÌNH LẠI TĂNG?"'),
    ("Anh Quý đọc tiếp bài báo thì khựng lại. Bảng so sánh ghi rõ: hộ dùng nghìn số, tiền điện tăng. "
     "Chị Loan hỏi lại hai lần, giảm giá kia mà, sao lại tăng. Anh lấy bút đỏ khoanh một ngày trên tờ lịch treo tường, ngày bài báo nhắc tới. Anh Quý gãi đầu: sửa máy lạnh cả đời, vậy mà anh chưa từng đọc kỹ cái hóa đơn điện của nhà mình."), nguoc=True),
 dict(k='noti', cap=('GIẢM 2% LÀ GIẢM', 'KHOẢNG 44 ĐỒNG MỖI SỐ'), cols=CC, moc=True, noti=dict(gio='21:05', ngay='Thứ Năm 5/11', items=[
        ('Tin tức', 'Tóm tắt theo VietnamPlus · 31/10/2026', 'Giá bán lẻ điện bình quân mới: 2.159,9 đồng/kWh, chưa gồm VAT', G_),
        ('Tin tức', 'Tóm tắt theo Nhân Dân · 1/11/2026', 'Mức giảm khoảng 44 đồng/kWh', V_)]),
      say=("Mức giảm ấy tính ra chỉ vài chục đồng một số điện. "
           "Điều này nghĩa là gì với túi tiền anh chị? Riêng phần hai phần trăm thì chỉ đỡ chút ít. Nhà nào bớt được nhiều hơn thế là nhờ một thay đổi khác, lát nữa em kể.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('trang', 'noi', 'worried'), 'SÁNG THỨ BẢY · QUÁN NƯỚC', ('"NHÀ BÁC THÁNG NÀO', 'CŨNG CHỈ TRĂM SỐ"'),
    ("Sáng thứ Bảy, dọn hàng xong, chị Loan ra quán nước đầu hẻm. Bác Tám hàng xóm về hưu, sống một mình, nghe chuyện thì cười hiền. "
     "Bác bảo nhà bác tháng nào cũng chỉ trăm số, cái quạt với cái ti vi thôi.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Bù chéo là gì?', cap=('BÙ CHÉO', 'NHÓM NÀY GÁNH CHO NHÓM KIA'), cols=CC, moc=True, giay=dict(
        tieu_de='BÙ CHÉO GIÁ ĐIỆN – GIẢI THÍCH ĐỜI THƯỜNG', so='Theo cách các báo dùng từ này', dau='GIẢI THÍCH', dieu=[
        ('Giá bình quân', 'MỨC CHUNG CỦA CẢ HỆ THỐNG'), ('Có nhóm trả thấp hơn mức chung', 'ĐƯỢC BÙ'), ('Có nhóm trả cao hơn mức chung', 'GÁNH PHẦN CHÊNH'), ('Gọi chung là', 'BÙ CHÉO')]),
      say=("Muốn hiểu chuyện này, phải biết một từ: bù chéo. "
           "Anh chị hình dung đám giỗ góp tiền. Ai cũng ăn như nhau, nhưng nhà khá góp nhiều, nhà khó góp ít, vẫn đủ làm cỗ. "
           "Giá điện cũng vậy: có nhóm trả thấp hơn mức bình quân, phần chênh do nhóm khác trả cao hơn gánh. Đó là bù chéo.")),
 dict(k='bars', anh=HN, cap=('CỬA HÀNG KINH DOANH BAN NGÀY', 'TRẢ CAO HƠN MỨC CHUNG'), cols=CC, moc=True,
      top='TỪ 1/11/2026, ĐỒNG/kWh, CHƯA VAT · TIỆM NHỎ KINH DOANH, GIỜ BÌNH THƯỜNG · VIETNAMPLUS 31/10, SGGP 5/11/2026',
      bars=[('Bình quân', 2159.9, V_, '2.159,9'), ('Tiệm nhỏ', 3089, R_, '3.089')],
      say=("Tiệm nhỏ mở cửa ban ngày, giờ bình thường trả khoảng ba nghìn không trăm tám mươi chín đồng mỗi số. "
           "Em so ra thì cao hơn giá bình quân khoảng bốn mươi ba phần trăm, còn giờ cao điểm buổi tối thì đắt hơn nữa.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'TỐI CHỦ NHẬT 22/11 · PHÒNG KHÁCH', ('"LUẬT MỚI XÓA BÙ CHÉO', 'NHÀ MÌNH ĐƯỢC HAY MẤT?"'),
    ("Hơn hai tuần sau, tối Chủ nhật, anh Quý đọc tin Quốc hội vừa thông qua luật sửa đổi về điện. Báo viết luật sửa đổi nhắc lại việc xóa dần bù chéo. "
     "Chị Loan hỏi ngay: vậy nhà mình được hay mất. Anh Quý lắc đầu, bài báo không nói nhà ai.")),
 dict(k='giay', cap=('LUẬT ĐÃ THÔNG QUA', 'NHƯNG TỪ 1/6/2027 MỚI HIỆU LỰC'), cols=CC, moc=True, giay=dict(
        tieu_de='LUẬT SỬA ĐỔI, BỔ SUNG LUẬT ĐIỆN LỰC', so='Bộ Công Thương & Báo Đấu thầu · 21/11/2026', dau='TIN THẬT', dieu=[
        ('Quốc hội thông qua', '21/11/2026'), ('Có hiệu lực', '1/6/2027'), ('Bù chéo giữa nhóm khách hàng', 'XÓA BỎ TỪNG BƯỚC'), ('Lộ trình', 'BỘ CÔNG THƯƠNG TRÌNH THỦ TƯỚNG')]),
      say=("Theo Bộ Công Thương, luật thông qua ngày hai mươi mốt tháng mười một, nhưng ngày một tháng sáu năm sau mới có hiệu lực. "
           "Bù chéo giữa các nhóm khách hàng sẽ xóa bỏ từng bước, theo lộ trình do Bộ Công Thương trình Thủ tướng quyết định. "
           "Với túi tiền anh chị: luật đã có, nhưng giá từng nhóm đổi ra sao thì chưa công bố.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'SÁNG THỨ HAI 23/11 · QUÁN NƯỚC', ('"XÓA BÙ CHÉO THÌ', 'AI TRẢ THÊM?"'),
    ("Sáng hôm sau anh Quý kể chuyện luật mới cho bác Tám. Bác hỏi một câu rất thẳng: xóa bù chéo thì ai trả thêm. "
     "Anh Quý chịu. Còn bác thì vẫn câu cũ, nhà bác trăm số, chắc chẳng liên quan gì đến bác.")),
 # ---- Chương 3
 dict(k='call', ch='Chương 3 – Lần trước: năm đợt giảm tiền điện', cap=('"HỒI DỊCH COVID', 'CŨNG ĐƯỢC GIẢM TIỀN ĐIỆN"'), cols=CC, moc=True, call=dict(ten='Bác Tám (hàng xóm)', phu='Đang gọi', mau=V_, loi=[
        'Hồi dịch, bác cũng được giảm', 'Mấy đợt liền đỡ được chút', 'Bác còn nhớ mãi']),
      say=("Tối ấy bác Tám gọi sang. Bác nhớ hồi dịch Covid, tiền điện cũng từng được giảm mấy đợt. "
           "Bác Tám là nhân vật hư cấu, nhưng những đợt giảm ấy thì có thật.")),
 dict(k='giay', short=True, cap=('LẦN TRƯỚC: 5 ĐỢT GIẢM', 'GẦN 17.000 TỶ ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC: GIẢM TIỀN ĐIỆN MÙA DỊCH COVID-19', so='VnEconomy 1/11/2026', dau='LẦN TRƯỚC', dieu=[
        ('Số đợt giảm tiền điện', '5 ĐỢT'), ('Tổng hỗ trợ', 'GẦN 17.000 TỶ ĐỒNG'), ('Đợt 1/11/2026 là', 'LẦN ĐẦU GIẢM GIÁ BÌNH QUÂN'), ('Sau bao lâu', '20 NĂM')]),
      say=("Theo VnEconomy, mùa dịch có năm đợt giảm tiền điện, tổng gần mười bảy nghìn tỷ đồng. "
           "Còn đợt này là lần đầu sau hai mươi năm giá bình quân được điều chỉnh giảm, không tính năm đợt ấy.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: cả dân lẫn doanh nghiệp', V_), ('Giống: để chia sẻ khó khăn', V_), ('Khác: giảm thẳng giá bình quân', G_), ('Khác: 6 bậc thành 5', G_)],
      say=("So với lần trước, hai điểm giống: đều áp cho cả người dân lẫn doanh nghiệp, và đều nhằm chia sẻ khó khăn. "
           "Hai điểm khác: lần này giảm thẳng giá bình quân, và đổi luôn biểu giá bậc thang cho hộ gia đình, từ sáu bậc thành năm bậc.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ HAI · PHÒNG KHÁCH', ('TIỀN ĐIỆN VẪN LÀ', 'KHOẢN CHI LỚN THỨ BA'),
    ("Chị Loan ngồi cộng sổ chợ. Sau tiền nguyên liệu và tiền học của con, tiền điện là khoản chi lớn thứ ba của nhà chị. "
     "Chị chỉ muốn biết tháng sau trả bao nhiêu."), nguoc=True),
 dict(k='chat', short=True, cap=('NHÓM ZALO KHU PHỐ', 'MỖI NHÀ MỘT KIỂU'), cols=CC, moc=True, chat=dict(ten='Nhóm khu phố 4', tv='Đang hoạt động', gio='21:40', mau=G_, msgs=[
        ('Nhà số 12', 'Nhà tui tháng này bớt được chút'),
        ('Tiệm sửa xe đầu ngõ', 'Tiệm tui vẫn thấy đắt'),
        ('me', 'Nhà em thấy tăng, chưa hiểu sao')]),
      say=("Nhóm Zalo khu phố, nhà bảo bớt chút, tiệm sửa xe kêu đắt. "
           "Chị Loan nhắn: nhà chị thấy tăng, mà chưa hiểu tại sao.")),
 # ---- Chương 4
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHIỀU THỨ BA 1/12 · VĂN PHÒNG', ('"GIÁ GIẢM MÀ NHÀ EM TĂNG', 'LÀ SAO HẢ ANH?"'),
    ("Chiều thứ Ba đầu tháng mười hai, chị Loan ghé văn phòng em, mang theo mẩu báo anh Quý cắt ra. Chị hỏi: giá giảm mà nhà chị tăng là sao. "
     "Em bảo chị nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHI TIẾT 1 · CHỮ "BÌNH QUÂN"', ('CHI TIẾT 1: "BÌNH QUÂN"', 'KHÔNG PHẢI GIÁ TỪNG NHÀ'),
    ("Chi tiết một, chữ bình quân. Giảm hai phần trăm là giảm giá bình quân của cả hệ thống, không phải mỗi nhà đều giảm đúng hai phần trăm. "
     "Hóa đơn nhà chị tính theo bậc thang, dùng càng nhiều thì những số sau càng đắt."), nguoc=True),
 dict(k='giay', cap=('TỪ 1/11: CÒN 5 BẬC', 'BẬC CAO NHẤT TỪ SỐ THỨ 701'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ ĐIỆN SINH HOẠT TỪ 1/11/2026 (ĐỒNG/kWh, CHƯA VAT)', so='Tiền Phong 4/11/2026 · CafeF 5/11/2026', dau='TIN THẬT', dieu=[
        ('Bậc 1: 100 số đầu', '1.901'), ('Bậc 2: số 101 đến 200', '2.289'), ('Bậc 3 và 4: số 201 đến 700', '2.894 VÀ 3.456'), ('Bậc 5: từ số 701', '3.844')]),
      say=("Cùng ngày giảm giá, biểu giá sinh hoạt đổi từ sáu bậc xuống còn năm bậc. Bậc rẻ nhất nay rộng tới một trăm số đầu. "
           "Bậc đắt nhất nay đắt hơn bậc cao nhất cũ, nhưng chỉ tính cho những số vượt quá bảy trăm.")),
 dict(k='bars', anh=HCM, cap=('NHÀ 1.000 SỐ', 'TĂNG 37.300 ĐỒNG'), cols=CR, moc=True,
      top='TIỀN ĐIỆN 1 THÁNG HỘ DÙNG 1.000 kWh, NGHÌN ĐỒNG, CHƯA VAT · CAFEF 5/11/2026',
      bars=[('Giá cũ 6 bậc', 3150.5, V_, '3.150,5 nghìn'), ('Giá mới 5 bậc', 3187.8, R_, '3.187,8 nghìn')],
      say=("Vì thế, ba trăm số cuối nhà chị Loan rơi vào bậc đắt nhất mới, phần giảm ở các bậc dưới không bù nổi. "
           "Theo bảng tính báo đăng, nhà nghìn số trả gần ba phẩy hai triệu đồng một tháng.")),
 dict(k='noti', cap=('98% SỐ HỘ', 'ĐƯỢC GIẢM TIỀN ĐIỆN'), cols=CC, moc=True, noti=dict(gio='15:20', ngay='Thứ Ba 1/12', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 4/11/2026', 'EVN: tính cả giảm 2%, khoảng 98,23% số hộ dùng đến 900 kWh được giảm tiền điện', G_),
        ('Tin tức', 'Tóm tắt theo CafeF · 4/11/2026', 'Hộ dùng 2.000 kWh: tăng 421.300 đồng/tháng', R_)]),
      say=("Theo ngành điện, tính cả đợt giảm giá, khoảng chín mươi tám phần trăm số hộ, những nhà dùng tới chín trăm số, được giảm tiền điện. "
           "Nhà chị Loan rơi vào nhóm rất nhỏ dùng nhiều hơn thế.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHI TIẾT 2 · NGÀY KHOANH ĐỎ', ('CHI TIẾT 2: NGÀY 31/3/2027', 'ĐỢT GIẢM CÓ HẠN'),
    ("Chi tiết hai, ngày anh Quý khoanh đỏ trên lịch: ba mươi mốt tháng ba năm sau. "
     "Theo chỉ đạo của Chính phủ, mức giảm khoảng hai phần trăm áp dụng đến hết ngày ấy. Sau đó giá thế nào, đến nay em chưa thấy văn bản nào công bố."), nguoc=True),
 dict(k='bignum', anh=HN, cap=('4 LẦN TĂNG GẦN 18%', '1 LẦN GIẢM 2%'), cols=CR, moc=True,
      value=18, fmt='{:,.0f}', unit='%', top='GIÁ ĐIỆN BÌNH QUÂN: 4 LẦN TĂNG 5/2023 ĐẾN 5/2025, CỘNG DỒN · EM TỰ TÍNH',
      sub='3% · 4,5% · 4,8% · 4,8% · Tin nhanh CK 9/11/2023, Bộ Công Thương 14/10/2024, Tuổi Trẻ 9/5/2025', col=R_,
      say=("Và hai phần trăm ấy nhỏ thế nào? Từ năm hai nghìn không trăm hai mươi ba đến năm ngoái, giá điện bình quân tăng bốn lần, mỗi lần từ ba đến gần năm phần trăm. "
           "Em nhân dồn lại thì được gần mười tám phần trăm.")),
 dict(k='bars', anh=HCM, cap=('GIẢM RỒI VẪN CAO HƠN', 'TRƯỚC THÁNG 5/2025'), cols=CC, moc=True,
      top='GIÁ BÁN LẺ ĐIỆN BÌNH QUÂN, ĐỒNG/kWh, CHƯA VAT · BỘ CÔNG THƯƠNG, TUỔI TRẺ, VIETNAMPLUS',
      bars=[('Từ 11/10/2024', 2103.1, V_, '2.103,1'), ('Từ 10/5/2025', 2204.1, R_, '2.204,1'), ('Từ 1/11/2026', 2159.9, G_, '2.159,9')],
      say=("Giá bình quân sau khi giảm vẫn cao hơn mức trước đợt tăng gần nhất, hồi năm ngoái, khoảng hai phẩy bảy phần trăm, em tự tính. "
           "Điều này nghĩa là gì với túi tiền anh chị? Giảm là có thật, nhưng nhỏ, và có hạn.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 3 · "NHÀ BÁC TRĂM SỐ"', ('CHI TIẾT 3: BÁC TÁM 100 SỐ', 'GỌN TRONG BẬC RẺ NHẤT'),
    ("Chi tiết ba, câu bác Tám: nhà bác tháng nào cũng chỉ trăm số. Một trăm số ấy nằm gọn trong bậc một, bậc rẻ nhất. "
     "Em so ra, thấp hơn giá bình quân khoảng mười hai phần trăm. Bậc của bác đang trả dưới mức bình quân.")),
 dict(k='giay', cap=('BẬC 1: NHÀ BÁC TÁM', 'THẤP HƠN BÌNH QUÂN 12%'), cols=CC, moc=True, giay=dict(
        tieu_de='BẬC 1 SO VỚI GIÁ BÌNH QUÂN 2.159,9 ĐỒNG/kWh', so='Giá: Tiền Phong 4/11/2026, VietnamPlus 31/10/2026', dau='EM TỰ TÍNH', dieu=[
        ('Bậc 1: 100 số đầu', '1.901 ĐỒNG/kWh'), ('So với bình quân', 'THẤP HƠN KHOẢNG 12%'), ('Hóa đơn 100 số, giá mới', '190.100 ĐỒNG'), ('Chưa gồm', 'THUẾ GTGT')]),
      say=("Cả hóa đơn một trăm số của bác, theo giá mới, khoảng một trăm chín mươi nghìn đồng, chưa gồm thuế.")),
 dict(k='giay', cap=('BẬC 5: 300 SỐ CUỐI NHÀ LOAN', 'CAO HƠN BÌNH QUÂN 78%'), cols=CC, moc=True, giay=dict(
        tieu_de='BẬC 5 SO VỚI GIÁ BÌNH QUÂN 2.159,9 ĐỒNG/kWh', so='Giá: Tiền Phong 4/11/2026, VietnamPlus 31/10/2026', dau='EM TỰ TÍNH', dieu=[
        ('Bậc 5: từ số 701', '3.844 ĐỒNG/kWh'), ('So với bình quân', 'CAO HƠN KHOẢNG 78%'), ('Luật mới xóa dần bù chéo', 'GIỮA CÁC NHÓM KHÁCH HÀNG'), ('Biểu bậc sinh hoạt có đổi?', 'CHƯA CÓ VĂN BẢN')]),
      say=("Còn ba trăm số cuối nhà chị Loan trả giá bậc năm, cao hơn mức bình quân khoảng bảy mươi tám phần trăm. "
           "Luật mới nói xóa dần bù chéo giữa các nhóm khách hàng, như sinh hoạt, kinh doanh, sản xuất. Biểu bậc sinh hoạt có đổi theo hay không thì đến nay chưa có văn bản nào nói.")),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'NHÌN BẬC, ĐỪNG NHÌN BÌNH QUÂN'), cols=CC, moc=True,
      items=[('Giảm 2% là giá bình quân', V_), ('Mức giảm có hạn tới 31/3/2027', V_), ('Bậc 1 đang dưới mức bình quân', V_)],
      say=("Ghép lại, câu hỏi đúng không phải giá giảm bao nhiêu phần trăm, mà là những số cuối nhà mình rơi vào bậc nào.")),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường cho nhà chị Loan', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ CHỊ LOAN'), cols=CC, moc=True,
      cards=[('BƯỚC 1', 'Ghi số công tơ mỗi tuần', 'Biết số cuối rơi bậc nào'), ('300 SỐ', 'Soát bớt ở bậc đắt nhất', 'Tủ đông, máy lạnh'), ('2 MỐC', 'Ghi lịch 31/3 và 1/6/2027', 'Hết đợt giảm, luật hiệu lực')],
      say=("Nhà chị Loan có ba con đường. Một, ghi số công tơ mỗi tuần, để biết những số cuối tháng rơi vào bậc nào. "
           "Hai, soát bớt điện ở ba trăm số đắt nhất, vì bớt số nào ở đó là đỡ nhiều nhất. "
           "Ba, ghi hai mốc lên lịch: ba mươi mốt tháng ba hết đợt giảm, một tháng sáu luật mới có hiệu lực.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'TỐI THỨ TƯ 2/12 · PHÒNG KHÁCH', ('ANH QUÝ SOÁT LẠI', 'TỦ ĐÔNG VÀ MÁY LẠNH'),
    ("Tối hôm sau, anh Quý làm đúng nghề của mình. Anh vệ sinh hai máy lạnh, thay gioăng cửa tủ đông đã hở, đặt máy lạnh ở mức vừa phải. "
     "Chị Loan dán một tờ giấy nhỏ cạnh công tơ, ngày nào cũng ghi số.")),
 dict(k='chat', cap=('"NHÀ BÁC TRĂM SỐ', 'NẰM Ở BẬC RẺ NHẤT"'), cols=CC, moc=True, chat=dict(ten='Bác Tám', tv='Đang hoạt động', gio='19:30', mau=G_, msgs=[
        ('me', 'Bác ơi, nhà bác đang ở bậc rẻ nhất đó'),
        ('Bác Tám', 'Vậy là bậc của bác thấp hơn mức chung hả con'),
        ('me', 'Dạ, còn mấy trăm số cuối nhà con thì cao hơn nhiều')]),
      say=("Chị Loan nhắn cho bác Tám, nhà bác đang ở bậc rẻ nhất. Bác hỏi lại, vậy là bậc của bác thấp hơn mức chung hả con. "
           "Chị trả lời, dạ, còn mấy trăm số cuối nhà con thì cao hơn nhiều.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'NHÀ MÌNH DÙNG BAO NHIÊU SỐ?'), cols=CC, moc=True,
      items=[('A. Dưới 100 số: gọn bậc 1', G_), ('B. 100 đến 900 số: đợt này giảm', V_), ('C. Trên 900 số: có thể tăng', R_)],
      say=("Phép thử cho nhà mình. Anh chị lấy hóa đơn tháng gần nhất, xem số điện tiêu thụ. "
           "A, dưới một trăm số, nằm gọn trong bậc rẻ nhất. B, từ một trăm đến chín trăm số, theo bảng của ngành điện thì đợt này tiền điện giảm. "
           "C, trên chín trăm số, tiền điện có thể tăng như nhà chị Loan. Mốc chín trăm số là theo số liệu của ngành điện, còn mốc một trăm số là hết bậc một.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'VỀ GIÁ ĐIỆN'), cols=CC, moc=True,
      items=[('Giá điện sau 31/3/2027', V_), ('Lộ trình xóa bù chéo', V_), ('Lộ trình giá điện theo giờ', V_)],
      say=("Ba điều nên theo dõi. Một, giá điện sau ngày ba mươi mốt tháng ba năm sau. "
           "Hai, lộ trình xóa bù chéo mà Bộ Công Thương trình Thủ tướng. "
           "Ba, lộ trình giá điện theo giờ cho hộ gia đình.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('trang', 'noi', 'smile'), 'SÁNG THỨ BẢY 5/12 · QUÁN NƯỚC', ('NHÌN SỐ CÔNG TƠ', 'ĐỪNG CHỈ NHÌN TIN GIẢM GIÁ'),
    ("Sáng thứ Bảy, bác Tám lại nói câu cũ, nhà bác trăm số. Lần này chị Loan cười, rót trà cho bác: "
     "nhà con thì nghìn số, giờ con nhìn công tơ trước, rồi mới đọc tin giảm giá, bác ạ."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('GIÁ ĐIỆN, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Giá điện, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin giá điện, vĩ mô em cập nhật mỗi ngày trên web chứng khoán Huy Nguyễn chấm com. Cần tính hóa đơn theo bậc, nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'NHÀ MÌNH BAO NHIÊU SỐ?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: nhà anh chị dùng bao nhiêu số điện một tháng? A, dưới một trăm số. B, từ một trăm đến chín trăm số. Hay C, trên chín trăm số? "
           "Nhà nào chọn C thì kể em nghe, điện đang chạy nhiều nhất ở đâu nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Giá Điện Giảm 2%, Sao Nhà 1.000 Số Lại Tăng 37 Nghìn?'
MT = ("Từ 1/11/2026, giá bán lẻ điện bình quân giảm 2%. Vậy mà theo bảng tính báo đăng, hộ dùng 1.000 kWh/tháng lại trả thêm 37.300 đồng, còn hộ 100 kWh bớt 11.600 đồng. "
      "Chị Loan bán bánh cuốn ở nhà, chồng là anh Quý thợ điện lạnh, và bác Tám hàng xóm sống một mình: ba nhà, ba hóa đơn. Bù chéo giá điện là gì, luật mới nói gì? "
      "Ba chi tiết, một lần trước (5 đợt giảm tiền điện mùa COVID-19) và một phép thử 5 phút. Loan, Quý, bác Tám là nhân vật hư cấu; số liệu là thật. Mọi số tiền điện chưa gồm VAT.\n\n"
      "Nguồn số liệu:\n"
      "• Tiền Phong 31/10/2026: Phó Thủ tướng – giảm khoảng 2% giá bán lẻ điện từ nay đến 31/3/2027\n"
      "• Nhân Dân 1/11/2026: giảm 2% từ 1/11/2026 đến hết 31/3/2027, khoảng 44 đồng/kWh\n"
      "• VietnamPlus 31/10/2026: Quyết định 1305/QĐ-EVN – giá bán lẻ điện bình quân 2.159,9037 đồng/kWh (chưa VAT) từ 1/11/2026\n"
      "• Tiền Phong 4/11/2026: biểu giá sinh hoạt 5 bậc – 0-100 kWh 1.901; 101-200 kWh 2.289; 201-400 kWh 2.894; 401-700 kWh 3.456; từ 701 kWh 3.844 đồng/kWh\n"
      "• CafeF 5/11/2026 (theo VTC News): biểu giá 6 bậc cũ (cao nhất 3.460 đồng/kWh trên 400 kWh); hóa đơn 100 kWh 201.700 → 190.100 đồng; 1.000 kWh 3.150.500 → 3.187.800 đồng\n"
      "• CafeF 4/11/2026 (theo VTV, số của EVN): tính cả giảm 2%, khoảng 98,23% số hộ dùng đến 900 kWh/tháng được giảm tiền điện; hộ 2.000 kWh tăng 421.300 đồng\n"
      "• SGGP 5/11/2026: giá kinh doanh cấp điện áp dưới 1 kV giờ bình thường 3.089 đồng/kWh\n"
      "• Bộ Công Thương (moit.gov.vn) 21/11/2026 & Báo Đấu thầu 21/11/2026: Luật sửa đổi, bổ sung một số điều của Luật Điện lực thông qua 21/11/2026, hiệu lực 1/6/2027; bù chéo giữa các nhóm khách hàng chưa tham gia thị trường bán lẻ điện cạnh tranh xóa bỏ từng bước theo lộ trình do Bộ Công Thương trình Thủ tướng quyết định\n"
      "• VnEconomy 30/11/2024 (lần trước của luật): Luật Điện lực 2024, hiệu lực 1/2/2025, đã đặt mục tiêu giảm dần, tiến tới xóa bỏ bù chéo giữa các nhóm khách hàng; luật sửa đổi 2026 nhắc lại\n"
      "• Người Quan sát 22/11/2026: giá điện theo khung giờ cho hộ gia đình chờ lộ trình do Thủ tướng quyết định\n"
      "• Lần trước – VnEconomy 1/11/2026: lần đầu giá bình quân giảm sau 20 năm, không tính 5 đợt giảm tiền điện mùa COVID-19 (gần 17.000 tỷ đồng)\n"
      "• Các lần tăng: Tin nhanh chứng khoán 9/11/2023 (3% từ 4/5/2023; 4,5% từ 9/11/2023); Bộ Công Thương 14/10/2024 (4,8% từ 11/10/2024, bình quân 2.103,1159 đồng/kWh); Tuổi Trẻ 9/5/2025 (4,8% từ 10/5/2025, bình quân 2.204,06 đồng/kWh)\n"
      "• Em tự tính: 1,03 × 1,045 × 1,048 × 1,048 ≈ 1,18 (4 lần tăng cộng dồn gần 18%); 2.159,9 ÷ 2.103,1 ≈ 1,027 (sau giảm vẫn cao hơn trước 10/5/2025 khoảng 2,7%); 3.089 ÷ 2.159,9 ≈ 1,43; 1.901 ÷ 2.159,9 ≈ 0,88 (bậc 1 thấp hơn bình quân khoảng 12%); 3.844 ÷ 2.159,9 ≈ 1,78. "
      "Ví dụ giả định: nhà Loan dùng khoảng 1.000 kWh/tháng, tính giá sinh hoạt; bác Tám khoảng 100 kWh. Mốc A/B/C: 100 kWh là hết bậc 1; 900 kWh theo số của EVN (CafeF 4/11/2026: khoảng 98,23% hộ dùng đến 900 kWh được giảm).\n\n"
      "Giá điện, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính hóa đơn điện nhà mình theo bậc: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-08', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 8/12 đã đủ thì chuyển 9/12 07:00 hoặc kho dự phòng (đề dùng được tới trước 31/3/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá điện', 'giảm giá điện 2%', 'biểu giá điện 5 bậc', 'bù chéo giá điện', 'Luật Điện lực sửa đổi', 'tiền điện sinh hoạt', 'giá điện bậc thang', 'hóa đơn tiền điện', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['GIÁ GIẢM 2%', 'HÓA ĐƠN TĂNG?'], badge='TIỀN ĐIỆN NHÀ MÌNH', bia_anh=HCM,
    bia_hook_b=['100 SỐ: GIẢM', '1.000 SỐ: TĂNG'], badge_b='ĐIỆN 5 BẬC TỪ 1/11',
    bia_hook_c=['BÙ CHÉO', 'LUẬT NÓI GÌ?'], badge_c='LUẬT ĐIỆN LỰC MỚI',
    reel_hook='GIÁ ĐIỆN GIẢM 2%|SAO NHÀ 1.000 SỐ LẠI TĂNG???',
    fb_post=("Từ 1/11/2026, giá bán lẻ điện bình quân giảm 2% (EVN, theo VietnamPlus).\n"
             "👉 Nhưng hộ dùng 1.000 kWh/tháng lại trả thêm 37.300 đồng, hộ 100 kWh bớt 11.600 đồng (CafeF, chưa VAT)\n👉 Luật Điện lực sửa đổi: từng bước xóa bỏ bù chéo, hiệu lực 1/6/2027\n"
             "Nhà anh chị dùng bao nhiêu số điện một tháng?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: GIÁ ĐIỆN GIẢM 2%%, NHÀ 1.000 SỐ VẪN TĂNG (NV1 5/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
