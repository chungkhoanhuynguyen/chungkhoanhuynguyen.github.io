# -*- coding: utf-8 -*-
# NV1 1/12/2026 00:36 – VIDEO DÀI kênh chính "22 triệu tấn thành 3,5 triệu: cơn sốt đất hiếm chạm túi ai?"
# Lý do chọn: xu_huong tuần 30/11 "Vì sao khởi công nhà máy đất hiếm là bước ngoặt…" ~221 nghìn view (top 3 tuần); tin khởi công 23/11/2026;
#   công thức 2 con số thật đối lập (22 triệu tấn – 3,5 triệu tấn) + túi tiền người thường (300 triệu tiết kiệm theo tin nóng) + lịch sử lần trước (2011).
#   Không trùng 7 ngày (chưa làm đất hiếm/khoáng sản). Không nêu tên người; không nêu tên chủ đầu tư nhà máy; không nêu mã CK, không hô mua bán.
# Nguồn (agent mở từng trang 1/12/2026):
#  - USGS Mineral Commodity Summaries 2024 (VN 22 triệu tấn, thứ 2 sau TQ 44 triệu); MCS2025 + MCS2026 (VN 3,5 triệu tấn – "revised based on company and Government reports";
#    MCS2026: TQ 44, Brazil 21, Úc 6,3, Nga 3,8, VN 3,5 triệu tấn; sản lượng VN 300 t 2024, ước 150 t 2025; TQ 270.000 t 2025, thế giới 390.000 t;
#    giá NdPr oxide bình quân 124 USD/kg 2022, 55 (2024), 69 (2025); TQ siết xuất khẩu đất hiếm 4/2025 và 10/2025).
#  - The Investor 14/3/2025: USGS hạ từ 22 triệu xuống 3,5 triệu tấn, "one-sixth".
#  - Tuổi Trẻ 23/11/2026 + CafeF 24/11/2026: khởi công 23/11/2026 nhà máy chế biến sâu đất hiếm tại KCN Xuân Cầu (Hải Phòng), 1.580 tỷ, 10.000 t/năm, chạy thử quý 4/2027, thương mại quý 4/2028.
#  - VnEconomy 11/12/2025 + LuatVietnam: Luật 147/2025/QH15 – đất hiếm là khoáng sản chiến lược đặc biệt, không xuất khẩu thô; hiệu lực 1/1/2026.
#  - Kinh tế Chứng khoán 6/1/2026: cổ phiếu DN quản lý mỏ đất hiếm lớn nhất cả nước tăng hơn 500% cuối 2024–đầu 2025, rồi giảm gần 70% từ đỉnh.
#  - Vietstock 8/10/2026: DN ấy lãi sau thuế nửa đầu 2026 2.426 tỷ, gấp khoảng 3 lần cùng kỳ. Người Quan Sát 29/1/2026: nhiều mã khai khoáng tăng trần khi luật có hiệu lực.
#  - Mining.com (2025): hạn ngạch TQ đợt 2/2010 cắt 72%; Dysprosium oxide 91 USD/kg (1/2009) lên 2.377 (8/2011) – gấp 26 lần; khoảng 180 USD/kg năm 2016.
#  - IndustryWeek/Bloomberg 30/5/2019: Molycorp niêm yết 14 USD, đỉnh trên 75 USD 5/2011, phá sản 6/2015.
# Số tự tính: 3,5 ÷ 22 = 0,16 (khoảng 1/6); 270.000 ÷ 390.000 = 69%; 2.377 ÷ 91 = 26 lần; (2.377 − 180) ÷ 2.377 = 92%; 1/2009 đến 8/2011 = 2 năm 7 tháng (khoảng 2 năm rưỡi).
# Hùng, Cường, ông Tư là nhân vật hư cấu. 300 triệu là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261201_0200'
KEY = 'CH0412DH'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('22 TRIỆU TẤN', 'CÒN 3,5 TRIỆU???'), cols=CC, noti=dict(gio='07:40', ngay='Thứ Ba 24/11', items=[
        ('Tin tức', 'Tóm tắt theo Tuổi Trẻ · 23/11/2026', 'Khởi công nhà máy chế biến sâu đất hiếm 1.580 tỷ ở Hải Phòng', V_),
        ('Zalo', 'Nhóm Đầu tư cùng nhau', 'Việt Nam trữ lượng đất hiếm thứ 2 thế giới! Vào ngay kẻo lỡ', R_)]),
      say=("Anh chị đã bao giờ suýt rút tiền tiết kiệm chỉ vì một tin nhắn vào ngay kẻo lỡ chưa? "
           "Sáng hôm sau lễ khởi công nhà máy đất hiếm ở Hải Phòng, nhóm chat của anh Hùng, một tài xế xe tải, nổ tin. Tin viết: Việt Nam trữ lượng đất hiếm thứ hai thế giới, vào ngay kẻo lỡ. "
           "Hùng định rút ba trăm triệu tiền tiết kiệm để dành cho con đi học, dồn vào mấy cổ phiếu mang chữ đất hiếm.")),
 dict(k='bignum', short=True, anh=HN, cap=('TỪ 22 TRIỆU TẤN', 'XUỐNG 3,5 TRIỆU TẤN'), cols=CR,
      value=3.5, fmt='{:,.1f}', unit=' TRIỆU TẤN', top='TRỮ LƯỢNG ĐẤT HIẾM VIỆT NAM TRONG CÁC BÁO CÁO CỦA USGS (MỸ)',
      sub='Cùng một cơ quan, hai con số: 22 triệu tấn và 3,5 triệu tấn', col=R_,
      say=("Nhưng có một điều lạ. Cùng một cơ quan Mỹ chuyên khảo sát khoáng sản, có báo cáo ghi trữ lượng đất hiếm Việt Nam, tức lượng còn nằm dưới đất ước tính được, là hai mươi hai triệu tấn. "
           "Có báo cáo lại ghi ba phẩy năm triệu tấn. Đây là ước tính được sửa lại, không phải mỏ đã bị đào hết. "
           "Vậy cơn sốt đất hiếm chạm vào túi tiền ai? Cuối phim em gửi anh chị ba câu hỏi, hỏi trước khi mua theo bất cứ tin nóng nào.")),
 D3('cf', ('hung', 'dienthoai', 'grin'), ('cuong', 'noi', 'worried'), 'SÁNG THỨ BA · QUÁN NƯỚC', ('"THỨ 2 THẾ GIỚI ĐẤY', 'VÀO NGAY KẺO LỠ"'),
    ("Em, Huy Nguyễn, kể chuyện anh Hùng. Nhân vật hư cấu, số liệu thật. "
     "Ở quán nước, Hùng chìa điện thoại cho Cường xem. Cường hỏi lại: tin này của năm nào? Ông Tư chủ quán rót trà, nghe xong chỉ nói một câu: năm hai nghìn không trăm mười một, ông cũng nghe y như thế.")),
 dict(k='checklist', anh=HCM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. "Thứ 2 thế giới" trong chat', V_), ('2. Dòng cuối bài báo khởi công', V_), ('3. Câu của ông Tư chủ quán', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, dòng chữ thứ hai thế giới trong nhóm chat. "
           "Hai, dòng cuối cùng của bài báo về lễ khởi công. Ba, câu ông Tư chủ quán nói khi nghe Hùng kể.")),
 # ---- Chương 1
 dict(k='cards', ch='Chương 1 – Đất hiếm là gì, ai đang nắm', anh=HN, cap=('TRUNG QUỐC KHAI THÁC', 'KHOẢNG 69% THẾ GIỚI'), cols=CC, moc=True,
      cards=[('270.000 TẤN', 'Trung Quốc khai thác 2025', 'USGS 2026'), ('150 TẤN', 'Việt Nam, ước 2025', 'USGS 2026'), ('69%', 'Phần của Trung Quốc', 'Em tự tính')],
      say=("Đất hiếm là nhóm kim loại hiếm, dùng làm nam châm trong xe điện, tua bin gió, điện thoại. "
           "Theo Cơ quan Khảo sát Địa chất Mỹ, năm ngoái Trung Quốc khai thác khoảng hai trăm bảy mươi nghìn tấn, em tính ra khoảng sáu mươi chín phần trăm cả thế giới. "
           "Việt Nam ước chỉ khoảng một trăm năm mươi tấn.")),
 D3('cf', ('hung', 'noi', 'worried'), ('cuong', 'noi', 'smile'), 'QUÁN NƯỚC · CƯỜNG TÍNH THỬ', ('MỘT BÊN 270.000 TẤN', 'MỘT BÊN 150 TẤN'),
    ("Cường bấm máy tính: một bên hai trăm bảy mươi nghìn tấn, một bên một trăm năm mươi tấn. "
     "Hùng gãi đầu. Anh bảo nhưng mình mới xây nhà máy, rồi sẽ khác."), nguoc=True),
 dict(k='bars', anh=HCM, cap=('TRỮ LƯỢNG THEO USGS 2026', 'VIỆT NAM 3,5 TRIỆU TẤN'), cols=CC, moc=True,
      top='TRỮ LƯỢNG ĐẤT HIẾM (TRIỆU TẤN OXIT) · USGS MINERAL COMMODITY SUMMARIES 2026',
      bars=[('Trung Quốc', 44, R_, '44'), ('Brazil', 21, V_, '21'), ('Úc', 6.3, V_, '6,3'), ('Việt Nam', 3.5, G_, '3,5')],
      say=("Còn trữ lượng, theo báo cáo năm nay của cơ quan này, Trung Quốc bốn mươi tư triệu tấn, Brazil hai mươi mốt triệu tấn. "
           "Việt Nam ba phẩy năm triệu tấn, đứng sau cả Úc, và sau cả Nga với ba phẩy tám triệu tấn. Vậy câu thứ hai thế giới trong nhóm chat lấy từ đâu? Anh chị giữ câu hỏi này lại.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Nhà máy 1.580 tỷ', short=True, cap=('NHÀ MÁY 1.580 TỶ', '10.000 TẤN MỖI NĂM'), cols=CC, moc=True, giay=dict(
        tieu_de='NHÀ MÁY ĐẤT HIẾM Ở HẢI PHÒNG', so='Tuổi Trẻ 23/11/2026 · CafeF 24/11/2026', dau='TIN THẬT', dieu=[
        ('Khởi công', '23/11/2026'), ('Vốn đầu tư', '1.580 TỶ ĐỒNG'), ('Công suất', '10.000 TẤN MỖI NĂM'), ('Chủ đầu tư', 'MỘT DOANH NGHIỆP TƯ NHÂN')]),
      say=("Tin khởi công là thật. Theo báo Tuổi Trẻ, ngày hai mươi ba tháng mười một, một doanh nghiệp tư nhân khởi công nhà máy chế biến sâu đất hiếm ở Hải Phòng. Chế biến sâu tức là tách lọc quặng thành sản phẩm tinh khiết. Nhà máy có "
           "vốn một nghìn năm trăm tám mươi tỷ đồng, công suất mười nghìn tấn mỗi năm. "
           "Bài báo còn một dòng cuối, Hùng lướt qua mà chưa đọc.")),
 dict(k='noti', cap=('ĐẤT HIẾM LÀ KHOÁNG SẢN', 'CHIẾN LƯỢC, CẤM XUẤT THÔ'), cols=CC, moc=True, noti=dict(gio='12:15', ngay='Thứ Ba 24/11', items=[
        ('Tin tức', 'Tóm tắt theo VnEconomy · 11/12/2025', 'Luật sửa đổi: đất hiếm là khoáng sản chiến lược đặc biệt, không xuất khẩu thô', V_),
        ('Tin tức', 'Tóm tắt theo LuatVietnam', 'Luật 147/2025/QH15 có hiệu lực từ 1/1/2026', G_)]),
      say=("Đi kèm là chính sách. Từ đầu năm nay, luật sửa đổi coi đất hiếm là khoáng sản chiến lược đặc biệt, không được xuất khẩu thô. "
           "Nghĩa là muốn bán ra thế giới thì phải chế biến trong nước, đúng việc nhà máy kia định làm.")),
 D3('cf', ('hung', 'dienthoai', 'grin'), ('cuong', 'noi', 'worried'), 'TRƯA THỨ BA · QUÁN NƯỚC', ('"CẢ NHÀ NƯỚC LẪN DOANH NGHIỆP', 'ĐỀU VÀO, LÀM SAO MÀ LỖ?"'),
    ("Hùng càng tin: cả luật lẫn nhà máy đều nói một hướng, làm sao mà lỗ được. "
     "Cường nhắc anh đọc hết bài báo, đến tận dòng cuối cùng.")),
 dict(k='bignum', short=True, anh=HN, cap=('TĂNG HƠN 500%', 'RỒI GIẢM GẦN 70%'), cols=CR,
      value=500, fmt='{:,.0f}', unit='%', top='MỘT CỔ PHIẾU QUẢN LÝ MỎ ĐẤT HIẾM, CUỐI 2024 ĐẾN ĐẦU 2025 · KINH TẾ CHỨNG KHOÁN 6/1/2026',
      sub='Sau đó giảm gần 70% từ đỉnh', col=R_,
      say=("Thị trường đã từng sốt vì đất hiếm. Theo báo Kinh tế Chứng khoán, cổ phiếu của doanh nghiệp quản lý mỏ đất hiếm lớn nhất cả nước "
           "tăng hơn năm trăm phần trăm. Đó là từ cuối năm hai nghìn không trăm hai mươi tư đến đầu năm sau. Rồi cổ phiếu ấy giảm gần bảy mươi phần trăm từ đỉnh. Ai mua ở đỉnh thì mất gần bảy mươi phần trăm.")),
 dict(k='bars', short=True, cap=('LÃI THÀNH 600 TRIỆU', 'RỒI CÒN 180 TRIỆU'), cols=CR, moc=True,
      top='GIẢ ĐỊNH 100 TRIỆU THEO ĐÚNG ĐƯỜNG ĐI CỦA CỔ PHIẾU ẤY · EM TỰ TÍNH TỪ +500% VÀ -70%',
      bars=[('Trước cơn sốt', 100, V_, '100 triệu'), ('Lúc đỉnh', 600, G_, '600 triệu'), ('Giảm 70% từ đỉnh', 180, R_, '180 triệu')],
      say=("Em tính thử cho dễ hình dung. Một trăm triệu mua từ trước cơn sốt, lúc đỉnh thành khoảng sáu trăm triệu. "
           "Nếu cứ giữ đến khi giá giảm bảy mươi phần trăm từ đỉnh, sáu trăm triệu chỉ còn khoảng một trăm tám mươi triệu. "
           "Còn ai nghe tin rồi mới mua đúng đỉnh, một trăm triệu chỉ còn khoảng ba mươi triệu. Người nghe tin muộn thường là người chịu lỗ.")),
 dict(k='cards', anh=HCM, cap=('CÚ LẬT: CÓ NƠI CÓ LÃI', 'CÓ NƠI CHỈ CÓ TIN'), cols=CC, moc=True,
      cards=[('2.426 TỶ', 'Lãi nửa đầu 2026', 'Gấp khoảng 3 lần cùng kỳ'), ('29/1/2026', 'Sau một quyết sách mới', 'Nhiều mã khai khoáng tăng trần'), ('CHƯA BIẾT', 'Mã nào có doanh thu đất hiếm', 'Phải đọc báo cáo')],
      say=("Nhưng đây là cú lật. Cũng doanh nghiệp ấy, nửa đầu năm nay lãi sau thuế hơn hai nghìn tỷ đồng, gấp khoảng ba lần nửa đầu năm ngoái, theo Vietstock. Lãi sau thuế là tiền lãi sau khi trừ hết chi phí và thuế. Lãi thật, nhưng lãi từ đất hiếm hay mảng khác thì phải mở báo cáo ra đọc. "
           "Còn phiên hai mươi chín tháng một năm nay, sau một quyết sách mới về khoáng sản, hàng loạt cổ phiếu khai khoáng khác cùng tăng trần. Tăng trần tức là tăng hết mức cho phép trong một phiên. Dù vậy, chưa chắc mã nào có đồng doanh thu nào từ đất hiếm.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), None, 'TỐI THỨ BA · NHÀ HÙNG', ('"MÃ NÀY CÓ ĐẤT HIẾM', 'HAY CHỈ CÓ TÊN?"'),
    ("Tối ấy Hùng mở danh sách mấy mã trong nhóm chat, gõ tên từng công ty. Mã thì khai thác đá, mã thì làm khoáng sản khác. "
     "Anh tự hỏi: mã này có đất hiếm thật, hay chỉ có tên trong tin nhắn?")),
 # ---- Chương 3
 D3('pk', ('hung', 'dienthoai', 'worried'), None, 'SÁNG THỨ TƯ · NHÀ HÙNG', ('"NĂM 2011 ÔNG CŨNG', 'NGHE Y NHƯ THẾ"'),
    ("Sáng hôm sau, câu của ông Tư vẫn lởn vởn trong đầu Hùng. Anh tìm xem năm hai nghìn không trăm mười một đã có chuyện gì với đất hiếm."), ch='Chương 3 – Lần trước: cơn sốt 2011'),
 dict(k='giay', short=True, cap=('2011: GIÁ GẤP 26 LẦN', 'TRONG KHOẢNG 2 NĂM RƯỠI'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (2010 ĐẾN 2011)', so='Mining.com 2025 · IndustryWeek 30/5/2019', dau='LẦN TRƯỚC', dieu=[
        ('Trung Quốc cắt hạn ngạch, đợt 2/2010', 'KHOẢNG 72%'), ('Một loại đất hiếm 1/2009 đến 8/2011', 'GẤP 26 LẦN'), ('Cổ phiếu một công ty Mỹ', '14 LÊN HƠN 75 ĐÔ')]),
      say=("Những con số lần trước. Trong một đợt cấp phép năm hai nghìn không trăm mười, Trung Quốc cắt khoảng bảy mươi hai phần trăm lượng đất hiếm được phép bán ra nước ngoài. "
           "Giá một loại đất hiếm tăng gấp hai mươi sáu lần trong khoảng hai năm rưỡi.")),
 dict(k='bignum', short=True, anh=HN, cap=('CỔ PHIẾU ĐẤT HIẾM MỸ', 'TỪ 14 LÊN HƠN 75 ĐÔ'), cols=CR,
      value=75, fmt='{:,.0f}', unit=' ĐÔ', top='MỘT CÔNG TY ĐẤT HIẾM MỸ: NIÊM YẾT 14 ĐÔ, ĐỈNH THÁNG 5/2011 · INDUSTRYWEEK 30/5/2019',
      sub='Gấp hơn 5 lần trong vài tháng', col=R_,
      say=("Ở Mỹ, cổ phiếu một công ty đất hiếm vừa lên sàn ở giá mười bốn đô la, đã lên hơn bảy mươi lăm đô la vào giữa năm hai nghìn không trăm mười một.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), None, 'SÁNG THỨ TƯ · NHÀ HÙNG', ('TIN CẮT HẠN NGẠCH, GIÁ VỌT', 'NGHE QUEN KHÔNG?'),
    ("Hùng đọc đến đâu, thấy giống hôm nay đến đó: tin siết xuất khẩu, giá vọt, cổ phiếu vọt. "
     "Còn mấy năm sau thì sao, mấy bài anh đọc không nói tới."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: Trung Quốc siết xuất khẩu', R_), ('Giống: giá chạy theo tin', R_), ('Khác: luật cấm xuất thô', V_), ('Khác: có nơi đã có lãi', G_)],
      say=("So với lần trước, hai điểm giống: Trung Quốc lại siết xuất khẩu đất hiếm từ năm hai nghìn không trăm hai mươi lăm, và giá cổ phiếu chạy theo tin trước khi có kết quả kinh doanh. "
           "Hai điểm khác: Việt Nam đã có luật buộc chế biến trong nước, và có doanh nghiệp đã có lãi. Khác, không có nghĩa là giá chỉ có lên.")),
 # ---- Chương 4
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ TƯ · VĂN PHÒNG', ('"ĐẤT HIẾM THẬT MÀ', 'SAO EM VẪN THẤY SỢ?"'),
    ("Chiều thứ Tư, Hùng ghé văn phòng em. Anh hỏi: tin thật, nhà máy thật, luật thật, sao em vẫn thấy sợ? "
     "Em bảo anh sợ là đúng. Mình ghép lại ba chi tiết, theo đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ TƯ · VĂN PHÒNG', ('CHI TIẾT 1', 'THỨ 2 THẾ GIỚI LÀ SỐ CŨ'),
    ("Chi tiết một, dòng chữ thứ hai thế giới trong nhóm chat. Đó là số của báo cáo năm hai nghìn không trăm hai mươi tư. "
     "Hai báo cáo sau đã hạ xuống ba phẩy năm triệu tấn, chỉ còn khoảng mười sáu phần trăm con số cũ. Tin nóng hay dùng số cũ, vì số cũ thường nghe hấp dẫn hơn."), nguoc=True),
 D3('vp', ('huy', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ TƯ · VĂN PHÒNG', ('CHI TIẾT 2', 'BÁN HÀNG TỪ QUÝ 4/2028'),
    ("Chi tiết hai, dòng cuối bài báo khởi công: vận hành thương mại từ quý bốn năm hai nghìn không trăm hai mươi tám. "
     "Tức là còn khoảng hai năm nữa nhà máy mới bán hàng đều đặn. Trong hai năm ấy, giá đất hiếm thế giới có thể lên xuống rất mạnh.")),
 dict(k='bars', anh=HN, cap=('GIÁ ĐẤT HIẾM LÀM NAM CHÂM', '124 XUỐNG 55 ĐÔ/KG'), cols=CC, moc=True,
      top='GIÁ ĐẤT HIẾM LÀM NAM CHÂM, ĐÔ LA/KG, BÌNH QUÂN NĂM · USGS 2026',
      bars=[('Năm 2022', 124, R_, '124'), ('Năm 2024', 55, V_, '55'), ('Năm 2025', 69, G_, '69')],
      say=("Lấy loại đất hiếm dùng nhiều nhất cho nam châm làm ví dụ. Ba năm trước, giá bình quân cả năm hơn một trăm hai mươi đô la một ký. "
           "Hai năm sau chỉ còn khoảng năm mươi lăm đô la, chưa bằng một nửa. Nhà máy bán hàng theo giá ấy, chứ không theo tin nhắn.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHIỀU THỨ TƯ · VĂN PHÒNG', ('CHI TIẾT 3: LẦN TRƯỚC', 'MẤT KHOẢNG 92% TỪ ĐỈNH'),
    ("Chi tiết ba, câu ông Tư: năm hai nghìn không trăm mười một, ông cũng nghe y như thế. "
     "Đến năm hai nghìn không trăm mười sáu, giá loại đất hiếm ấy mất khoảng chín mươi hai phần trăm so với đỉnh, em tự tính theo số của Mining.com. Chưa đầy bốn năm sau đỉnh, công ty Mỹ kia phá sản. "
     "Ông Tư không bảo đất hiếm là xấu. Ông nhắc rằng giá lên nhanh vì tin thì cũng có thể xuống nhanh khi tin nguội."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'TIN THẬT, GIÁ CHƯA CHẮC'), cols=CC, moc=True,
      items=[('Số trong tin là của năm nào', V_), ('Bao giờ mới có doanh thu', V_), ('Lần trước giá đi thế nào', R_)],
      say=("Ghép ba chi tiết lại: tin có thể thật, nhưng số trong tin có thể đã cũ, doanh thu có thể còn xa, "
           "và lần trước, giá chạy theo tin đã rơi rất sâu. Tin thật không có nghĩa là giá cổ phiếu hôm nay hợp lý.")),
 dict(k='cards', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO 300 TRIỆU CỦA HÙNG'), cols=CC, moc=True,
      cards=[('CÁCH 1', 'Giữ nguyên tiết kiệm', 'Theo dõi nhà máy tới 2028'), ('CÁCH 2', 'Chỉ dùng phần nhỏ', 'Mất hết vẫn ngủ được'), ('CÁCH 3', 'Đọc báo cáo trước', 'Có doanh thu đất hiếm chưa?')],
      say=("Hùng có ba con đường. Một, giữ nguyên ba trăm triệu tiết kiệm, theo dõi nhà máy đến năm hai nghìn không trăm hai mươi tám. "
           "Hai, nếu vẫn muốn thử, chỉ dùng một khoản nhỏ, mất hết vẫn ngủ được. "
           "Ba, trước khi bỏ đồng nào, đọc báo cáo tài chính xem công ty có doanh thu từ đất hiếm hay chưa.")),
 D3('cf', ('hung', 'noi', 'relief'), ('cuong', 'noi', 'smile'), 'TỐI THỨ TƯ · QUÁN NƯỚC', ('"TÔI GIỮ SỔ TIẾT KIỆM', 'ĐỌC BÁO CÁO TRƯỚC ĐÃ"'),
    ("Tối ấy Hùng nhắn vào nhóm chat rằng anh giữ sổ tiết kiệm, đọc báo cáo trước đã. "
     "Có người trong nhóm chê anh nhát. Hùng chỉ trả lời rằng ba trăm triệu ấy là tiền học của con.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', cap=('PHÉP THỬ', 'TIỀN THEO TIN NÓNG BAO NHIÊU?'), cols=CC, moc=True,
      items=[('Dưới 5%: mất cũng chịu được', G_), ('5 đến 20%: phải đọc kỹ', V_), ('Trên 20%, tiền vay: đang cược', R_)],
      say=("Phép thử cho nhà mình. Lấy số tiền anh chị định bỏ vào một cổ phiếu theo tin nóng, chia cho tiền tiết kiệm và tiền nhàn rỗi cả nhà đang có. "
           "Dưới năm phần trăm, mất hết cũng không đổi cuộc sống. Từ năm phần trăm đến hai mươi phần trăm, phải đọc kỹ báo cáo trước. "
           "Trên hai mươi phần trăm, hoặc dùng tiền vay, là anh chị đang đặt cược. Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo nhà mình.")),
 D3('cf', ('hung', 'noi', 'smile'), ('cuong', 'noi', 'relief'), 'MỘT TUẦN SAU · QUÁN NƯỚC', ('ĐẤT HIẾM LÀ THẬT', 'TIỀN HỌC CỦA CON CŨNG THẬT'),
    ("Một tuần sau, nhóm chat đã chuyển sang bàn một tin nóng khác. Ông Tư rót trà cho Hùng và nói: "
     "đất hiếm là chuyện thật của đất nước, còn tiền học của con là chuyện thật của nhà anh."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('NHẬN TIN "VÀO NGAY"?', 'EM XEM CÙNG ANH CHỊ'), cols=CC, moc=True,
      cards=[('Trên web', 'Tin, số liệu vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Còn phân vân?', 'Zalo 0365.188.286', 'Em xem cùng anh chị')],
      say=("Tin vĩ mô và số liệu doanh nghiệp cập nhật mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. "
           "Nhận tin nhắn kiểu vào ngay kẻo lỡ mà còn phân vân, cứ nhắn Zalo cho em, em đọc số liệu cùng anh chị.")),
 dict(k='end', cap=('TIN NÓNG GẦN NHẤT', 'NHÀ MÌNH ĐÃ SUÝT MUA?'), cols=CC,
      say=("Kể em nghe một dòng thôi nhé: tin nóng gần nhất làm anh chị suýt rút tiết kiệm là tin gì?")),
]
import ql_post; S = ql_post.tach(S, max_tu=50)
for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))

TIEU = 'Đất Hiếm 22 Triệu Tấn Thành 3,5 Triệu: Cơn Sốt Chạm Túi Ai?'
MT = ("Sau lễ khởi công nhà máy đất hiếm ở Hải Phòng (23/11/2026), nhóm chat của anh Hùng nổ tin \"Việt Nam trữ lượng thứ 2 thế giới, vào ngay kẻo lỡ\". "
      "Nhưng Cơ quan Khảo sát Địa chất Mỹ (USGS) đã hạ trữ lượng đất hiếm Việt Nam từ 22 triệu tấn xuống 3,5 triệu tấn từ báo cáo 2025; năm 2025 Việt Nam ước khai thác khoảng 150 tấn, Trung Quốc 270.000 tấn. "
      "Ba chi tiết, một lần trước (2011) và ba câu hỏi trước khi bỏ tiền theo tin nóng. Hùng, Cường, ông Tư là nhân vật hư cấu; số liệu là thật. Video không khuyến nghị mua bán cổ phiếu nào.\n\n"
      "Nguồn số liệu:\n"
      "• USGS Mineral Commodity Summaries 2024: trữ lượng Việt Nam 22 triệu tấn (thứ 2 sau Trung Quốc 44 triệu tấn)\n"
      "• USGS MCS 2025 và 2026: Việt Nam 3,5 triệu tấn; Trung Quốc 44, Brazil 21, Úc 6,3, Nga 3,8 triệu tấn; sản lượng Việt Nam ước 150 tấn (2025), Trung Quốc 270.000 tấn, thế giới 390.000 tấn; giá NdPr oxide bình quân 124 USD/kg (2022), 55 (2024), 69 (2025)\n"
      "• The Investor 14/3/2025: USGS hạ trữ lượng Việt Nam còn khoảng 1/6\n"
      "• Tuổi Trẻ 23/11/2026, CafeF 24/11/2026: nhà máy chế biến sâu đất hiếm tại Hải Phòng, vốn 1.580 tỷ, 10.000 tấn/năm, chạy thử quý 4/2027, vận hành thương mại quý 4/2028\n"
      "• VnEconomy 11/12/2025, LuatVietnam: Luật 147/2025/QH15 – đất hiếm là khoáng sản chiến lược đặc biệt, không xuất khẩu thô, hiệu lực 1/1/2026\n"
      "• Kinh tế Chứng khoán 6/1/2026: cổ phiếu doanh nghiệp quản lý mỏ đất hiếm lớn nhất tăng hơn 500% (cuối 2024 – đầu 2025) rồi giảm gần 70% từ đỉnh\n"
      "• Vietstock 8/10/2026: doanh nghiệp này lãi sau thuế nửa đầu 2026 2.426 tỷ, gấp khoảng 3 lần cùng kỳ; Người Quan Sát 29/1/2026: nhiều mã khai khoáng tăng trần sau một quyết sách mới về khoáng sản\n"
      "• Mining.com (2025): Trung Quốc cắt hạn ngạch xuất khẩu khoảng 72% (đợt 2 năm 2010); oxit dysprosium từ 91 USD/kg (1/2009) lên 2.377 USD/kg (8/2011), khoảng 180 USD/kg năm 2016\n"
      "• IndustryWeek/Bloomberg 30/5/2019: một công ty đất hiếm Mỹ niêm yết 14 USD, đỉnh trên 75 USD (5/2011), phá sản 6/2015\n"
      "• Em tự tính: 3,5 ÷ 22 ≈ 1/6; 270.000 ÷ 390.000 ≈ 69%; 2.377 ÷ 91 ≈ 26 lần; (2.377 − 180) ÷ 2.377 ≈ 92%.\n\n"
      "Tin vĩ mô, số liệu doanh nghiệp cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Nhận tin \"vào ngay kẻo lỡ\" mà còn phân vân: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-04', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='anh Huy duyệt trước khi hẹn',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['đất hiếm Việt Nam', 'trữ lượng đất hiếm', 'nhà máy đất hiếm Hải Phòng', 'USGS đất hiếm', 'cổ phiếu đất hiếm', 'cơn sốt đất hiếm 2011', 'Trung Quốc đất hiếm', 'khoáng sản chiến lược', 'đầu tư theo tin nóng', 'vĩ mô Việt Nam'],
    bia_hook=['300 TRIỆU', 'THEO TIN NÓNG?'], badge='ĐẤT HIẾM: SỐT HAY THẬT', bia_anh=HN,
    bia_hook_b=['TĂNG 500%', 'RỒI GIẢM 70%'], badge_b='CỔ PHIẾU ĐẤT HIẾM',
    bia_hook_c=['THỨ 2 THẾ GIỚI', 'SỐ CŨ RỒI???'], badge_c='USGS ĐÃ SỬA TỪ 2025',
    reel_hook='22 TRIỆU TẤN|CÒN 3,5 TRIỆU???',
    fb_post=("USGS từng ghi Việt Nam có 22 triệu tấn đất hiếm – từ báo cáo 2025 chỉ còn 3,5 triệu tấn.\n"
             "👉 Năm 2025 Việt Nam ước khai thác khoảng 150 tấn, Trung Quốc 270.000 tấn\n👉 Nhà máy 1.580 tỷ ở Hải Phòng vận hành thương mại từ quý 4/2028\n👉 Lần trước (2011) giá một loại đất hiếm gấp 26 lần rồi mất khoảng 92%\n"
             "Tin nóng gần nhất khiến anh chị suýt bỏ tiền vào là tin gì?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: ĐẤT HIẾM 22 TRIỆU TẤN THÀNH 3,5 TRIỆU (NV1 1/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
