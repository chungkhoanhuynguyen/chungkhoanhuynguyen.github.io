# -*- coding: utf-8 -*-
# NV1 30/11/2026 00:36 – VIDEO DÀI kênh chính "Việt Nam tăng gần 10%, Thái Lan 2,9%: vì sao lương mình vẫn thua người Thái?"
# Lý do chọn: xu_huong tuần tới 29/11: "Vietnam's Q4 GDP to hit $160 billion, surpassing Thailand for the first time" ~285 nghìn view (top 2 cả tuần);
#   huong_noi_dung_2711: so Việt Nam với nước khác; video dài "VN có thành Thái Lan thứ hai" +76 view (top 2 kênh tuần 27/11). Góc MỚI: quy mô vs túi tiền mỗi người
#   (CH1811TL 18/11 nói bẫy thu nhập trung bình – cách 12 ngày). Không trùng 7 ngày.
# Nguồn (agent mở từng trang 30/11/2026):
#  - Cục Thống kê (NSO) 1/2026: GDP 2025 = 514 tỷ USD, tăng 8,02%; bình quân 5.026 USD/người; dân số 102,3 triệu; xuất khẩu 475,04 tỷ USD.
#  - World Bank (cập nhật 11/2026): GDP Thái Lan 2025 = 577,0 tỷ USD; bình quân Thái Lan 8.057, Việt Nam 5.066 USD/người; người 65+: Thái Lan 16,0%, Việt Nam 9,5% (2025).
#  - IMF WEO 10/2026 (DataMapper): GDP 2026 VN 542,1 – TL 599,1 tỷ USD; 2028 VN 638,3 – TL 615,7 (IMF: VN vượt năm 2028).
#  - Tuổi Trẻ 28/4/2026 (dẫn NSO): theo sức mua (PPP) 2025 VN 1.885 – TL 1.881 nghìn tỷ USD, VN nhỉnh khoảng 4 tỷ; GDP danh nghĩa có thể vượt "giữa 2027 và 2030".
#  - Báo Chính phủ 8/1/2026 (dẫn Nikkei Asia): VN có thể vượt TL "ngay năm nay".
#  - NSO 10/2026: GDP quý 3/2026 +9,95%, 9 tháng +9,01%; thu nhập bình quân lao động quý 3/2026 9,2 triệu đồng/tháng; 9 tháng xuất khẩu 434,3 tỷ USD, khu vực FDI 80,7%.
#  - The Nation 16/11/2026 (NESDC): Thái Lan quý 3/2026 +2,9%; dự báo cả năm 2,5%. The Nation 15/7/2026: nợ hộ gia đình/GDP 85,9% (quý 1/2026).
#  - Cổng TTĐT Hà Tĩnh 11/11/2025: lương tối thiểu vùng I từ 1/1/2026 = 5.310.000 đ/tháng. The Nation 1/7/2025: Bangkok 400 baht/ngày.
#  - The Nation 23/1/2026: xuất khẩu Thái Lan 2025 = 339,64 tỷ USD. VCCI 21/1/2026: xuất khẩu khu vực FDI 2025 = 365,72 tỷ USD.
#  - IMF WEO 10/2026: GDP Thái Lan/Việt Nam 1996: 183,0/31,4 tỷ USD; Thái Lan tăng 13,3% (1988), −2,8% (1997), −7,6% (1998).
# Số tự tính: 8.057 ÷ 5.066 = 1,59 ≈ 1,6 lần (cùng nguồn World Bank); 9,95 ÷ 2,9 = 3,4 lần; 400 baht × 26 ngày = 10.400 baht ≈ 306 USD (33,96 baht/USD, 29/11/2026) ≈ 7,9 triệu đồng (25.831 đ/USD) vs 5,31 triệu → khoảng 1,5 lần;
#   365,72 ÷ 475,04 = 77%; 183,0 ÷ 31,4 = 5,8 lần; 577 ÷ 514 = 1,12 lần; 599,1 − 542,1 = 57 tỷ USD.
# Cường, vợ Cường (Lan), cháu Long (làm ở Bangkok) là nhân vật hư cấu. Không dự đoán, không hô mua bán.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261130_0200'
KEY = 'CH0212TL'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
CF_L = ([-28.25, 0.15, 5.2], [-27.15, 0.15, 5.2])
CAM_CF = {'from': [[-27.4, 1.5, 2.3], [-27.7, 0.8, 5.2], 42], 'to': [[-27.6, 1.42, 3.0], [-27.7, 0.8, 5.2], 38]}
CAM_VP = {'from': [[0.9, 1.5, 4.4], [0.3, 1.3, -1.0], 44], 'to': [[0.6, 1.45, 3.4], [0.2, 1.35, -1.2], 39]}

S = [
 dict(k='noti', ch='Mở đầu', cap=('VIỆT NAM TĂNG 9,95%', 'THÁI LAN 2,9%???'), cols=CR, noti=dict(gio='06:45', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Cục Thống kê · 10/2026', 'GDP quý 3/2026 tăng 9,95%', G_),
        ('Tin tức', 'The Nation · 16/11/2026', 'Thái Lan quý 3/2026 tăng 2,9%', V_),
        ('Zalo', 'Long (cháu, ở Bangkok)', 'Chú ơi, lương con bên này vẫn hơn ở nhà', R_)]),
      say=("Quý ba năm nay, kinh tế Việt Nam tăng gần mười phần trăm. Cùng quý, Thái Lan tăng hai phẩy chín phần trăm. "
           "Tuần này, nhiều video nói Việt Nam sắp vượt Thái Lan về quy mô kinh tế. "
           "Nhưng cùng buổi sáng ấy, anh Cường nhận tin nhắn của đứa cháu đang làm ở Bangkok: lương con bên này vẫn hơn ở nhà. Vậy rốt cuộc Việt Nam đang hơn hay đang thua?")),
 dict(k='bignum', short=True, anh=HCM, cap=('QUÝ 3: TĂNG NHANH GẤP 3,4', 'SAO LƯƠNG CHƯA THEO?'), cols=CR,
      value=3.4, fmt='{:,.1f}', unit=' LẦN', top='TĂNG TRƯỞNG QUÝ 3/2026: VIỆT NAM 9,95%, THÁI LAN 2,9% · EM TỰ TÍNH', sub='Cục Thống kê · cơ quan kế hoạch Thái Lan (NESDC)', col=R_,
      say=("Tăng nhanh gấp hơn ba lần, vậy mà phiếu lương của đứa cháu vẫn cao hơn ở nhà. "
           "Kinh tế lớn nhanh như thế, vì sao túi tiền chưa lớn theo? Cuối phim em gửi anh chị một phép thử để biết nhà mình đang theo kịp hay đang tụt lại.")),
 dict(k='3d', set='cafevh', light='day', cam=CAM_CF, label='SÁNG THỨ HAI · QUÁN NƯỚC',
      cast=[{'a': 'cuong', 'p': CF_L[0], 'act': 'dienthoai', 'ngoi': True, 'expr': 'worried'},
            {'a': 'hung', 'p': CF_L[1], 'act': 'noi', 'ngoi': True, 'expr': 'grin'}],
      cap=('"MÌNH SẮP VƯỢT THÁI LAN', 'SAO LƯƠNG VẪN THẾ?"'), cols=CC,
      say=("Em, Huy Nguyễn, kể chuyện anh Cường. Nhân vật hư cấu, số liệu thật. Cường làm thợ điện nước, vợ anh làm công nhân một nhà máy may xuất khẩu. "
           "Ở quán nước, Hùng chìa điện thoại: mình sắp vượt Thái Lan rồi. Cường hỏi lại: vượt thì sao lương nhà anh vẫn thế?")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Video nói "quý 4 vượt"', V_), ('2. Phiếu lương cháu ở Bangkok', V_), ('3. Thùng hàng ở xưởng của Lan', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, tiêu đề video trên điện thoại Hùng: quý bốn vượt Thái Lan. "
           "Hai, tấm ảnh phiếu lương đứa cháu gửi từ Bangkok. Ba, những thùng hàng ở xưởng may của Lan, vợ Cường.")),
 # ---- Chương 1
 dict(k='cards', ch='Chương 1 – To hơn hay chưa?', anh=HCM, cap=('NĂM 2025', 'VẪN THUA KHOẢNG 63 TỶ ĐÔ'), cols=CC, moc=True,
      cards=[('514 TỶ USD', 'GDP Việt Nam 2025', 'Cục Thống kê'), ('577 TỶ USD', 'GDP Thái Lan 2025', 'World Bank'), ('9,95%', 'Việt Nam tăng quý 3/2026', 'Thái Lan: 2,9%')],
      say=("Bắt đầu từ số chính thức. Năm ngoái, quy mô kinh tế Việt Nam khoảng năm trăm mười bốn tỷ đô la Mỹ, theo Cục Thống kê. "
           "Thái Lan khoảng năm trăm bảy mươi bảy tỷ, theo Ngân hàng Thế giới, hai nơi tính hơi khác nhau nhưng cùng một kết luận: năm ngoái Việt Nam vẫn nhỏ hơn. Quý ba năm nay Việt Nam tăng nhanh gấp hơn ba lần Thái Lan, nên khoảng cách đang thu hẹp.")),
 dict(k='bars', anh=HN, cap=('IMF DỰ BÁO', 'VIỆT NAM VƯỢT NĂM 2028'), cols=CC, top='GDP DỰ BÁO (TỶ USD) · IMF WEO THÁNG 10/2026',
      bars=[('VN 2026', 542, V_, '542'), ('Thái 2026', 599, X_, '599'), ('VN 2028', 638, G_, '638'), ('Thái 2028', 616, X_, '616')],
      say=("Bao giờ vượt thì mỗi nơi nói một khác. Quỹ Tiền tệ Quốc tế dự báo năm hai nghìn không trăm hai mươi tám. Cục Thống kê nói trong khoảng năm hai nghìn không trăm hai mươi bảy đến năm hai nghìn không trăm ba mươi. "
           "Báo Nikkei Asia hồi tháng một thì nói có thể ngay năm nay. Chưa ai chắc.")),
 dict(k='noti', cap=('TÍNH THEO GIÁ CẢ TRONG NƯỚC', 'HAI NƯỚC ĐÃ NGANG NHAU'), cols=CC, moc=True, noti=dict(gio='07:10', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Tuổi Trẻ · 28/4/2026', 'Tính theo sức mua 2025: Việt Nam 1.885, Thái Lan 1.881 nghìn tỷ', G_)]),
      say=("Có một cách đo mà hai nước đã ngang nhau: quy đổi theo giá cả hàng hoá trong mỗi nước. Theo Cục Thống kê, tính kiểu này năm ngoái Việt Nam nhỉnh hơn Thái Lan chút xíu.")),
 dict(k='chat', cap=('"QUÝ 4 VƯỢT THÁI', 'RỒI ĐẤY?"'), cols=CC, moc=True, chat=dict(ten='Hùng', tv='Đang hoạt động', gio='07:20', mau=V_, msgs=[
        ('Hùng', 'Video bảo quý 4 vượt Thái rồi đấy'),
        ('me', 'Thế là vượt thật à?'),
        ('Hùng', 'Thì video nói thế'),
        ('me', 'Để anh hỏi cậu Huy')]),
      say=("Hùng vẫn nhắn theo: video bảo quý bốn vượt Thái rồi đấy. Cường hỏi lại vượt thật à. Hùng chỉ trả lời rằng video nói thế. "
           "Nhưng câu hỏi lớn hơn vẫn còn: kể cả khi vượt thật, túi tiền nhà Cường có to hơn không?")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Phiếu lương từ Bangkok', short=True, cap=('LƯƠNG TỐI THIỂU BANGKOK', 'GẤP KHOẢNG 1,5 LẦN'), cols=CR, moc=True, giay=dict(
        tieu_de='SO LƯƠNG TỐI THIỂU (EM TỰ QUY ĐỔI)', so='The Nation 1/7/2025 · Nghị định lương tối thiểu 2026 · tỷ giá 29/11/2026', dau='SO SÁNH', dieu=[
        ('Bangkok: 400 baht/ngày', 'KHOẢNG 7,9 TRIỆU/THÁNG'),
        ('Việt Nam vùng I từ 1/1/2026', '5,31 TRIỆU/THÁNG'),
        ('Cách tính', 'GIẢ ĐỊNH 26 NGÀY CÔNG'),
        ('Chênh lệch', 'KHOẢNG 1,5 LẦN')]),
      say=("Đứa cháu của Cường gửi ảnh phiếu lương. Em quy đổi phần lương tối thiểu cho dễ so. Bangkok từ tháng bảy năm ngoái là bốn trăm baht một ngày. "
           "Tính hai mươi sáu ngày công, quy ra tiền Việt khoảng bảy triệu chín trăm nghìn mỗi tháng. Lương tối thiểu vùng một ở mình năm nay là năm triệu ba trăm mười nghìn. Mức sàn bên ấy gấp khoảng một phẩy năm lần, chưa tính tăng ca hay phụ cấp.")),
 dict(k='bignum', anh=HCM, cap=('THU NHẬP BÌNH QUÂN', 'LAO ĐỘNG VIỆT NAM QUÝ 3'), cols=CC,
      value=9.2, fmt='{:,.1f}', unit=' TRIỆU', top='THU NHẬP BÌNH QUÂN LAO ĐỘNG QUÝ 3/2026 · CỤC THỐNG KÊ', sub='Mỗi tháng · năm 2025 là 8,4 triệu', col=V_,
      say=("Còn thu nhập bình quân của người lao động Việt Nam quý ba năm nay là chín triệu hai trăm nghìn đồng mỗi tháng, theo Cục Thống kê. "
           "Bình quân cả năm ngoái là tám triệu bốn trăm nghìn. Có tăng, nhưng vẫn ở mức một người làm, khó đủ cho cả nhà.")),
 dict(k='chat', cap=('"BÊN ĐÓ CŨNG ĐẮT', 'NHƯNG CON VẪN DƯ HƠN"'), cols=CC, moc=True, chat=dict(ten='Long (cháu, ở Bangkok)', tv='Đang hoạt động', gio='12:15', mau=X_, msgs=[
        ('me', 'Bên đó giá cả chắc cũng đắt?'),
        ('Long (cháu, ở Bangkok)', 'Đắt chú ạ, tiền thuê phòng cao'),
        ('Long (cháu, ở Bangkok)', 'Nhưng cuối tháng con vẫn dư hơn'),
        ('Long (cháu, ở Bangkok)', 'Mà người Thái cũng kêu khó lắm')]),
      say=("Cường hỏi cháu: bên đó giá cả chắc cũng đắt. Long trả lời tiền thuê phòng cao, nhưng cuối tháng vẫn dư hơn ở nhà. "
           "Rồi cháu thêm một câu Cường không ngờ: mà người Thái cũng kêu khó lắm chú ạ.")),
 dict(k='cards', short=True, anh=HN, cap=('CÚ LẬT: NGƯỜI THÁI', 'CŨNG ĐANG KẸT'), cols=CR, moc=True,
      cards=[('85,9%', 'Nợ hộ gia đình so với GDP', 'Thái Lan, quý 1/2026'), ('2,5%', 'Dự báo tăng trưởng 2026', 'Cơ quan kế hoạch Thái Lan'), ('16%', 'Dân số từ 65 tuổi', 'Việt Nam: 9,5%')],
      say=("Đây là cú lật. Người Thái giàu hơn, nhưng cứ mười đồng cả nước Thái làm ra trong một năm, các gia đình bên ấy đang nợ gần chín đồng. "
           "Cả năm nay họ dự báo chỉ tăng khoảng hai phẩy năm phần trăm. Và cứ trăm người Thái thì mười sáu người đã từ sáu mươi lăm tuổi trở lên, ở Việt Nam là chưa đến mười.")),
 # ---- Chương 3: lần trước
 dict(k='call', ch='Chương 3 – Thái Lan từng như mình bây giờ', cap=('"NĂM 1988 THÁI LAN', 'TĂNG HƠN 13% ĐẤY"'), cols=CC, moc=True, call=dict(ten='Bác Tư', phu='Đang gọi', mau=V_, loi=[
        'Hồi bác sang Thái làm thuê', 'Cuối thập niên 80 họ tăng hai con số', 'Rồi năm 1997 thì sập']),
      say=("Cường gọi cho bác Tư, người sang Thái Lan làm thuê từ cuối những năm tám mươi đến sau khủng hoảng. Bác kể: cuối những năm tám mươi, Thái Lan tăng trưởng hai con số, ai cũng bảo họ sắp thành con hổ châu Á. "
           "Rồi năm một nghìn chín trăm chín mươi bảy thì sập.")),
 dict(k='giay', short=True, cap=('1988 TĂNG 13,3%', '1998 GIẢM 7,6%'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC CỦA THÁI LAN', so='IMF, số liệu kinh tế thế giới tháng 10/2026', dau='LẦN TRƯỚC', dieu=[
        ('Tăng trưởng 1988', '13,3%'),
        ('Tăng trưởng 1997', 'GIẢM 2,8%'),
        ('Tăng trưởng 1998', 'GIẢM 7,6%'),
        ('Quy mô tính bằng USD', '183 TỶ CÒN 114 TỶ')]),
      say=("Những con số lần trước, theo Quỹ Tiền tệ Quốc tế. Năm một nghìn chín trăm tám mươi tám, Thái Lan tăng hơn mười ba phần trăm. "
           "Chưa đầy mười năm sau là khủng hoảng. Tính bằng đô la, quy mô kinh tế của họ mất gần bốn mươi phần trăm chỉ trong hai năm. Bác Tư bảo, đồng nghiệp của bác bên ấy mất việc cả loạt.")),
 dict(k='bars', anh=HCM, cap=('THÁI LAN TỪNG GẤP 5,8 LẦN', 'NAY CÒN KHOẢNG 1,1 LẦN'), cols=CC, top='QUY MÔ THÁI LAN SO VỚI VIỆT NAM (LẦN) · IMF; 2025: WB VÀ CỤC THỐNG KÊ · EM TỰ TÍNH',
      bars=[('Năm 1996', 5.8, R_, '5,8 lần'), ('Năm 2010', 2.4, V_, '2,4 lần'), ('Năm 2025', 1.1, G_, '1,1 lần')],
      say=("Năm một nghìn chín trăm chín mươi sáu, kinh tế Thái Lan lớn gấp gần sáu lần Việt Nam. Năm ngoái, chỉ còn hơn Việt Nam một chút, khoảng một phẩy một lần. "
           "Ba mươi năm, mình đuổi gần kịp. Đó là thật, và đáng tự hào.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI THÁI LAN NGÀY ẤY', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: tăng nhanh nhờ nhà máy', V_), ('Giống: ai cũng nói sắp hoá rồng', V_), ('Khác: dân số mình còn trẻ hơn', G_), ('Khác: mình đã có bài học 1997', G_)],
      say=("Thái Lan ngày ấy cũng tăng nhanh nhờ nhà máy, cũng được khen sắp hoá rồng như Việt Nam bây giờ. "
           "Khác là dân số Việt Nam còn trẻ hơn, và Việt Nam đã thấy họ ngã. Giống, không có nghĩa là sẽ lặp lại.")),
 # ---- Chương 4: ghép 3 chi tiết
 dict(k='3d', ch='Chương 4 – Huy Nguyễn ghép ba chi tiết', set='vanphong', light='day', cam=CAM_VP, label='CHIỀU THỨ HAI · VĂN PHÒNG',
      cast=[{'a': 'huy', 'p': [-0.7, 0, 0.5], 'act': 'chitay', 'side': -1, 'expr': 'smile'},
            {'a': 'cuong', 'p': [0.9, 0, 0.7], 'act': 'noi', 'side': -1, 'expr': 'worried'}],
      cap=('"KINH TẾ TO RA', 'SAO NHÀ EM VẪN THẾ?"'), cols=CC,
      say=("Chiều hôm ấy Cường ghé văn phòng em. Anh hỏi: kinh tế to ra như thế, sao nhà em vẫn thế? Em ghép lại cho anh ba chi tiết, đúng theo thứ tự.")),
 dict(k='checklist', cap=('CHI TIẾT 1', 'MỘT QUÝ KHÔNG PHẢI CẢ NĂM'), cols=CC, moc=True,
      items=[('Quý 4 chưa kết thúc', V_), ('Quý 4 thường lớn nhất năm', V_), ('Cả năm 2026: dự báo kém 57 tỷ', R_)],
      say=("Chi tiết một, tiêu đề quý bốn vượt Thái Lan. Quý bốn chưa kết thúc nên chưa có số. Và quý cuối năm thường là quý lớn nhất trong năm của kinh tế Việt Nam, đem riêng quý ấy ra so dễ ra kết quả đẹp. "
           "Tính cả năm, theo dự báo của Quỹ Tiền tệ Quốc tế, năm nay mình vẫn kém khoảng năm mươi bảy tỷ đô.")),
 dict(k='checklist', cap=('CHI TIẾT 2', 'TO HƠN KHÔNG PHẢI GIÀU HƠN'), cols=CC, moc=True,
      items=[('Việt Nam: hơn 102 triệu người', V_), ('Thái Lan: khoảng 72 triệu người', V_), ('Mỗi người Thái: gấp 1,6 lần', R_)],
      say=("Chi tiết hai, phiếu lương từ Bangkok. Việt Nam có hơn một trăm lẻ hai triệu dân, đông hơn Thái Lan rất nhiều. "
           "Quy mô gần ngang nhau nhưng chia cho nhiều người hơn, mỗi người vẫn nhận ít hơn. Theo Ngân hàng Thế giới, năm ngoái mỗi người Thái làm ra khoảng tám nghìn đô la Mỹ, người Việt khoảng năm nghìn, kém khoảng một phẩy sáu lần. To hơn không có nghĩa là giàu hơn.")),
 dict(k='bignum', short=True, anh=HCM, cap=('CHI TIẾT 3', 'GẦN 81% HÀNG XUẤT KHẨU'), cols=CR,
      value=80.7, fmt='{:,.1f}', unit='%', top='XUẤT KHẨU 9 THÁNG 2026 CỦA KHU VỰC CÓ VỐN NƯỚC NGOÀI · CỤC THỐNG KÊ', sub='Năm 2025: khoảng 77%', col=R_,
      say=("Chi tiết ba, những thùng hàng ở xưởng của Lan. Xưởng ấy là của một công ty vốn nước ngoài. Theo Cục Thống kê, chín tháng năm nay, cứ mười đồng hàng xuất khẩu thì khoảng tám đồng là của doanh nghiệp vốn nước ngoài. "
           "Lan bảo: hàng em may đi khắp thế giới, còn em nhận lương tháng. Lãi của doanh nghiệp vốn ngoại thuộc về nhà đầu tư, phần người lao động Việt nhận trực tiếp chủ yếu là tiền công.")),
 dict(k='checklist', cap=('LỜI GIẢI', 'TĂNG NHANH NHƯNG CHIA MỎNG'), cols=CC, moc=True,
      items=[('Quý đẹp chưa phải năm đẹp', V_), ('Kinh tế to chưa phải người giàu', V_), ('Xuất khẩu phần lớn của vốn ngoại', R_)],
      say=("Ghép ba chi tiết: một quý đẹp chưa phải một năm đẹp, kinh tế to chưa phải người dân giàu, và phần lớn hàng xuất khẩu chưa phải của doanh nghiệp Việt. "
           "Đó là lý do quy mô đuổi kịp Thái Lan, mà phiếu lương thì chưa.")),
 dict(k='cards', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ CƯỜNG'), cols=CC, moc=True,
      cards=[('CÁCH 1', 'Học thêm một nghề có chứng chỉ', 'Lương theo tay nghề'), ('CÁCH 2', 'Đi làm ở nước ngoài', 'Tính cả tiền thuê, rủi ro'), ('CÁCH 3', 'Để dành, không vay vì tin vui', 'Giữ tiền cho lúc khó')],
      say=("Cường có ba con đường. Một, học thêm một nghề có chứng chỉ, vì lao động có chứng chỉ thường được trả cao hơn lao động phổ thông. Hai, như đứa cháu, đi làm ở nước ngoài, nhưng phải tính cả tiền thuê nhà, xa gia đình và rủi ro hợp đồng. "
           "Ba, dù kinh tế đang tốt, vẫn để dành đều, không vay mượn chỉ vì đọc tin vui.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', cap=('PHÉP THỬ', 'THU NHẬP NHÀ MÌNH TĂNG BAO?'), cols=CC, moc=True,
      items=[('Trên 10%: đang chạy cùng', G_), ('Từ 5 đến 10%: giữ nhịp', V_), ('Dưới 5%: túi chưa lớn theo', R_)],
      say=("Phép thử cho nhà mình. So số tiền cả nhà nhận về năm nay với năm ngoái. Tăng trên mười phần trăm, nhà mình đang chạy cùng nền kinh tế. "
           "Từ năm đến mười phần trăm là giữ nhịp. Dưới năm phần trăm, hoặc giảm, thì kinh tế lớn lên mà túi mình chưa lớn theo, đó là lúc nghĩ đến con đường số một. Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo nhà mình.")),
 dict(k='3d', ch='Kết', set='cafevh', light='day', cam=CAM_CF, label='QUÁN NƯỚC · TUẦN SAU',
      cast=[{'a': 'cuong', 'p': CF_L[0], 'act': 'noi', 'ngoi': True, 'expr': 'relief'},
            {'a': 'hung', 'p': CF_L[1], 'act': 'noi', 'ngoi': True, 'expr': 'smile'}],
      cap=('ĐẤT NƯỚC ĐUỔI THÁI LAN', 'NHÀ MÌNH VƯỢT CHÍNH MÌNH'), cols=CC,
      say=("Tuần sau, Cường kể với Hùng anh đã đăng ký học lấy chứng chỉ điện công nghiệp. Anh nói: chuyện bao giờ vượt Thái Lan là của cả nước, còn nhà mình thì lo vượt chính mình năm ngoái.")),
 dict(k='cards', anh=HCM, cap=('MUỐN SO THU NHẬP NHÀ MÌNH?', 'EM TÍNH CÙNG ANH CHỊ'), cols=CC, moc=True,
      cards=[('Trên web', 'Số liệu vĩ mô, tỷ giá', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Tính vẫn rối?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Số liệu vĩ mô và tỷ giá cập nhật mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. "
           "Nếu anh chị muốn tính thu nhập nhà mình đang tăng nhanh hay chậm so với giá cả, cứ nhắn Zalo cho em. Em tính cùng, anh chị tự quyết.")),
 dict(k='end', cap=('NHÀ ANH CHỊ NĂM NAY', 'THU NHẬP TĂNG BAO NHIÊU?'), cols=CC,
      say=("Kể em nghe ở phần bình luận nhé: năm nay thu nhập nhà anh chị tăng hay giảm, và anh chị chọn con đường nào?")),
]
import ql_post; S = ql_post.tach(S, max_tu=50)
for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))

TIEU = 'Việt Nam Tăng 9,95%, Thái Lan 2,9%: Sao Lương Mình Vẫn Thua?'
MT = ("Quý 3/2026 kinh tế Việt Nam tăng 9,95%, Thái Lan 2,9%. Nhiều video nói Việt Nam sắp vượt Thái Lan về quy mô – nhưng tính theo mỗi người, người Thái vẫn làm ra gấp khoảng 1,6 lần, lương tối thiểu Bangkok gấp khoảng 1,5 lần vùng I. "
      "Quy mô đã đuổi tới đâu, vì sao túi tiền chưa lớn theo, Thái Lan ngày xưa từng tăng 13% rồi sập năm 1997 ra sao, và phép thử cho thu nhập nhà mình. Cường, Hùng, Lan, cháu Long và bác Tư là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• Cục Thống kê 1/2026: GDP 2025 khoảng 514 tỷ USD, tăng 8,02%; bình quân 5.026 USD/người; dân số 102,3 triệu; xuất khẩu 475,04 tỷ USD\n"
      "• Cục Thống kê 10/2026: GDP quý 3/2026 +9,95%; thu nhập bình quân lao động quý 3/2026 9,2 triệu đồng/tháng (2025: 8,4 triệu); 9 tháng xuất khẩu khu vực FDI chiếm 80,7%\n"
      "• World Bank (cập nhật 11/2026): GDP Thái Lan 2025 577 tỷ USD; bình quân Thái Lan 8.057, Việt Nam 5.066 USD/người; tỷ lệ dân từ 65 tuổi: Thái Lan 16,0%, Việt Nam 9,5%\n"
      "• IMF WEO 10/2026: GDP 2026 Việt Nam 542,1 – Thái Lan 599,1 tỷ USD; 2028 Việt Nam 638,3 – Thái Lan 615,7; số lịch sử 1988, 1996–1998, 2010\n"
      "• Tuổi Trẻ 28/4/2026 (Cục Thống kê): GDP theo sức mua 2025 Việt Nam 1.885 – Thái Lan 1.881 nghìn tỷ USD; GDP danh nghĩa có thể vượt trong khoảng 2027–2030\n"
      "• Báo Chính phủ 8/1/2026 (dẫn Nikkei Asia): Việt Nam có thể vượt Thái Lan ngay năm 2026\n"
      "• The Nation 16/11/2026 (NESDC): Thái Lan quý 3/2026 +2,9%, dự báo cả năm 2,5%; The Nation 15/7/2026: nợ hộ gia đình 85,9% GDP (quý 1/2026)\n"
      "• The Nation 1/7/2025: lương tối thiểu Bangkok 400 baht/ngày; Nghị định 293/2025: lương tối thiểu vùng I 5.310.000 đồng/tháng từ 1/1/2026\n"
      "• Em tự tính: 9,95 ÷ 2,9 ≈ 3,4 lần; 8.057 ÷ 5.066 ≈ 1,6 lần; 400 baht × 26 ngày = 10.400 baht ≈ 306 USD ≈ 7,9 triệu đồng (tỷ giá 29/11/2026) ≈ 1,5 lần 5,31 triệu; Thái Lan/Việt Nam 1996: 183,0 ÷ 31,4 ≈ 5,8 lần; 2025: 577 ÷ 514 ≈ 1,1 lần.\n\n"
      "Số liệu vĩ mô, tỷ giá cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính thu nhập nhà mình tăng nhanh hay chậm so với giá cả: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-02', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='anh Huy duyệt trước khi hẹn',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Việt Nam vượt Thái Lan', 'GDP Việt Nam 2026', 'GDP quý 3 2026', 'thu nhập bình quân', 'lương tối thiểu 2026', 'kinh tế Thái Lan', 'GDP bình quân đầu người', 'FDI xuất khẩu', 'khủng hoảng 1997', 'vĩ mô Việt Nam'],
    bia_hook=['VIỆT NAM 9,95%', 'THÁI LAN 2,9%'], badge='SAO LƯƠNG VẪN THUA?', bia_anh='ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline',
    bia_hook_b=['BANGKOK 7,9 TR', 'Ở NHÀ 5,3 TR'], badge_b='LƯƠNG SÀN GẤP 1,5 LẦN',
    bia_hook_c=['1988 TĂNG 13%', '1998 GIẢM 7,6%'], badge_c='THÁI LAN TỪNG NHƯ MÌNH',
    reel_hook='VIỆT NAM TĂNG 9,95%|THÁI LAN 2,9%???',
    fb_post=("Quý 3/2026: Việt Nam tăng 9,95%, Thái Lan 2,9%.\n"
             "👉 Năm 2025: GDP Việt Nam 514 tỷ USD, Thái Lan 577 tỷ USD – IMF dự báo Việt Nam vượt năm 2028\n👉 Nhưng mỗi người Thái vẫn làm ra gấp khoảng 1,6 lần người Việt\n👉 Khoảng 81% hàng xuất khẩu 9 tháng là của khu vực vốn nước ngoài\n"
             "Năm nay thu nhập nhà anh chị tăng bao nhiêu?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: VIỆT NAM – THÁI LAN (NV1 30/11/2026). 3 cảnh 3D.\n"
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
