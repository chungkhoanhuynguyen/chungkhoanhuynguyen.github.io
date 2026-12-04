# -*- coding: utf-8 -*-
# NV1 4/12/2026 – BẢN SỬA (đăng 8/12/2026) của ql_dat_hiem.py sau khi cổng QL1 chặn: BỎ mọi câu/thẻ/bìa về GIÁ CỔ PHIẾU (500%/70%, giả định 100→600→180, 14→75 đô),
#   thay bằng số kinh doanh/số ngành có nguồn (lãi và giải trình của một tổng công ty khoáng sản, sản lượng VN, vốn + công suất mỏ Mỹ, phá sản 2015).
# VIDEO DÀI kênh chính "22 triệu tấn thành 3,5 triệu: cơn sốt đất hiếm chạm túi ai?"
# Lý do chọn: xu_huong tuần 30/11 "Vì sao khởi công nhà máy đất hiếm là bước ngoặt…" ~221 nghìn view (top 3 tuần); tin khởi công 23/11/2026;
#   công thức 2 con số thật đối lập (22 triệu tấn – 3,5 triệu tấn) + túi tiền người thường (300 triệu tiết kiệm theo tin nóng) + lịch sử lần trước (2011).
#   Không trùng 7 ngày (chưa làm đất hiếm/khoáng sản). Không nêu tên người; không nêu tên chủ đầu tư nhà máy; không nêu mã CK, không hô mua bán.
# Nguồn (agent mở từng trang 1/12/2026):
#  - USGS Mineral Commodity Summaries 2024 (VN 22 triệu tấn, thứ 2 sau TQ 44 triệu); MCS2025 + MCS2026 (VN 3,5 triệu tấn – "revised based on company and Government reports";
#    MCS2026: TQ 44, Brazil 21, Úc 6,3, Nga 3,8, VN 3,5 triệu tấn; sản lượng VN 300 t 2024, ước 150 t 2025; TQ 270.000 t 2025, thế giới 390.000 t;
#    giá NdPr oxide bình quân 124 USD/kg 2022, 55 (2024), 69 (2025); TQ siết xuất khẩu đất hiếm 4/2025 và 10/2025).
#  - The Investor 14/3/2025: USGS hạ từ 22 triệu xuống 3,5 triệu tấn, "one-sixth".
#  (Mở lại 4/12/2026:) Reuters qua Mining.com (trang không ghi ngày): USGS hạ VN từ 22 triệu xuống 3,5 triệu tấn, từ thứ 2 xuống thứ 6.
#  - VnBusiness 24/11/2026 + VietnamNet 23/11/2026: khởi công chiều 23/11/2026 nhà máy vật liệu tinh khiết từ đất hiếm, KCN và khu phi thuế quan Xuân Cầu (Hải Phòng), vốn 1.580 tỷ.
#    Reuters qua Kitco 23/11/2026: doanh nghiệp tư nhân, 1,58 nghìn tỷ đồng (61 triệu USD), 10.000 tấn vật liệu tinh khiết/năm. Tech Node Global 23/11/2026: vận hành thương mại từ quý 4/2028.
#  - VnEconomy 11/12/2025: Quốc hội thông qua 11/12/2025, đất hiếm là khoáng sản chiến lược đặc biệt, không xuất khẩu thô. LuatVietnam: Luật 147/2025/QH15 hiệu lực 1/1/2026.
#  - Người Đưa Tin, đăng lại trên Stockbiz/DNSE 10/8/2026: một tổng công ty khoáng sản (sản phẩm gồm đồng, vàng, bạc, kẽm, đất hiếm) lãi sau thuế 6 tháng 2026 2.428 tỷ, tăng 209,2% cùng kỳ;
#    giải trình: lãi tăng chủ yếu nhờ giá bán và sản lượng đồng tấm (giá +98,7 triệu/tấn), vàng (giá +1,48 tỷ/kg, +41 kg), bạc, quặng manhetit; đất hiếm không được nêu trong giải trình. Không nêu tên/mã.
#  - Mining.com/Adamas Intelligence (4/2025): 7/2010 TQ cắt 72% hạn ngạch xuất khẩu đợt 2; oxit dysprosium 91 USD/kg (1/2009) lên 2.377 (8/2011); khoảng 180 USD/kg năm 2016.
#  - Hồ sơ 8-K gửi SEC 23/1/2013 của công ty đất hiếm Mỹ (Molycorp, không nêu tên trong phim): tổng chi phí vốn cụm dự án mỏ và chế biến Mountain Pass khoảng 1,42 tỷ USD, công suất mục tiêu 19.050 tấn/năm.
#  - Time 25/6/2015 (Fortune cùng ngày): công ty ấy nộp đơn phá sản (Chapter 11) 25/6/2015, nợ 1,7 tỷ USD. KHÔNG nói giá cổ phiếu.
# Số tự tính: 3,5 ÷ 22 = 0,16 (khoảng 1/6); 270.000 ÷ 390.000 = 69%; 2.377 ÷ 91 = 26 lần; (2.377 − 180) ÷ 2.377 = 92%; 1/2009 đến 8/2011 = 2 năm 7 tháng (khoảng 2 năm rưỡi);
#   tăng 209,2% = gấp 3,09 lần (khoảng 3 lần); 300 ÷ 150 = sản lượng VN 2025 bằng một nửa 2024; 8/2011 đến 6/2015 = 3 năm 10 tháng.
# Hùng, Cường, ông Tư là nhân vật hư cấu. 300 triệu là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261204_0603'
KEY = 'CH0812DH'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('22 TRIỆU TẤN', 'HAY 3,5 TRIỆU???'), cols=CC, noti=dict(gio='07:40', ngay='Thứ Ba 24/11', items=[
        ('Tin tức', 'Tóm tắt theo VietnamNet · 23/11/2026', 'Khởi công nhà máy vật liệu tinh khiết từ đất hiếm 1.580 tỷ ở Hải Phòng', V_),
        ('Zalo', 'Nhóm Đầu tư cùng nhau', 'Việt Nam trữ lượng đất hiếm thứ 2 thế giới! Vào ngay kẻo lỡ', R_)]),
      say=("Anh chị đã bao giờ suýt rút tiền tiết kiệm chỉ vì một tin nhắn vào ngay kẻo lỡ chưa? "
           "Sáng hôm sau lễ khởi công nhà máy đất hiếm ở Hải Phòng, nhóm chat của anh Hùng, một tài xế xe tải, nổ tin. Tin viết: Việt Nam trữ lượng đất hiếm thứ hai thế giới, vào ngay kẻo lỡ. "
           "Hùng định rút ba trăm triệu tiền tiết kiệm để dành cho con đi học, dồn vào mấy cổ phiếu mang chữ đất hiếm.")),
 dict(k='bignum', short=True, anh=HN, cap=('22 TRIỆU TẤN', 'HAY 3,5 TRIỆU TẤN?'), cols=CR,
      value=22, fmt='{:,.0f}', unit=' TRIỆU TẤN', top='TRỮ LƯỢNG ĐẤT HIẾM VIỆT NAM TRONG CÁC BÁO CÁO CỦA USGS (MỸ)',
      sub='Cùng một cơ quan, hai con số rất khác nhau', col=R_,
      say=("Nhưng có một điều lạ. Cùng một cơ quan Mỹ chuyên khảo sát khoáng sản, có báo cáo ghi trữ lượng đất hiếm Việt Nam là hai mươi hai triệu tấn. Trữ lượng là lượng còn nằm dưới đất mà người ta ước tính được. "
           "Có báo cáo lại ghi ba phẩy năm triệu tấn. Vì sao chênh, em để đến cuối phim. "
           "Vậy cơn sốt đất hiếm chạm vào túi tiền ai? Cuối phim em gửi anh chị một phép thử trước khi chuyển tiền theo tin nóng.")),
 D3('cf', ('hung', 'dienthoai', 'grin'), ('cuong', 'noi', 'worried'), 'SÁNG THỨ BA · QUÁN NƯỚC', ('"THỨ 2 THẾ GIỚI ĐẤY', 'VÀO NGAY KẺO LỠ"'),
    ("Em, Huy Nguyễn, kể chuyện anh Hùng. Nhân vật hư cấu, số liệu thật. "
     "Ở quán nước đầu ngõ, Hùng chìa điện thoại cho Cường, người chạy xe cùng tuyến, xem. Cường đọc xong, hỏi lại đúng một câu: tin này của năm nào? "
     "Hùng chưa kịp trả lời thì ông Tư chủ quán rót trà, nghe xong chỉ nói một câu: năm hai nghìn không trăm mười một, ông cũng nghe y như thế. Rồi ông quay vào bếp.")),
 dict(k='checklist', anh=HCM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. "Thứ 2 thế giới" trong chat', V_), ('2. Ngày nhà máy bắt đầu bán hàng', V_), ('3. Câu của ông Tư chủ quán', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, dòng chữ thứ hai thế giới trong nhóm chat. "
           "Hai, ngày nhà máy bắt đầu bán hàng, nằm trong tin khởi công. Ba, câu ông Tư chủ quán nói khi nghe Hùng kể.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Đất hiếm là gì, ai đang nắm', short=True, cap=('TRUNG QUỐC KHAI THÁC', 'KHOẢNG 69% THẾ GIỚI'), cols=CC, moc=True, giay=dict(
        tieu_de='SẢN LƯỢNG ĐẤT HIẾM NĂM 2025', so='USGS Mineral Commodity Summaries 2026', dau='BÁO CÁO', dieu=[
        ('Trung Quốc khai thác', '270.000 TẤN'), ('Cả thế giới', '390.000 TẤN'), ('Phần của Trung Quốc (em tự tính)', 'KHOẢNG 69%')]),
      say=("Đất hiếm là nhóm kim loại hiếm, dùng làm nam châm trong xe điện, tua bin gió, điện thoại. "
           "Theo Cơ quan Khảo sát Địa chất Mỹ, năm ngoái Trung Quốc khai thác khoảng hai trăm bảy mươi nghìn tấn, em tính ra khoảng sáu mươi chín phần trăm cả thế giới. "
           "Số tấn tính theo đất hiếm đã quy đổi, không phải đất đá.")),
 dict(k='chat', short=True, cap=('VIỆT NAM KHAI THÁC', '300 TẤN, RỒI 150 TẤN'), cols=CR, moc=True, chat=dict(ten='Cường', tv='Đang hoạt động', gio='09:10', mau=V_, msgs=[
        ('Cường', 'Cùng báo cáo ấy: Việt Nam 2024 khai thác khoảng 300 tấn'),
        ('Cường', 'Năm 2025 ước chỉ còn khoảng 150 tấn'),
        ('me', 'Nhưng nước mình mới xây nhà máy, rồi sẽ khác')]),
      say=("Về nhà, Cường nhắn thêm cho Hùng. Cũng báo cáo ấy, Việt Nam năm hai nghìn không trăm hai mươi tư khai thác khoảng ba trăm tấn. "
           "Năm ngoái ước chỉ còn khoảng một trăm năm mươi tấn, tức một nửa. Hùng nhắn lại: nhưng nước mình mới xây nhà máy, rồi sẽ khác.")),
 dict(k='bars', anh=HCM, cap=('TRỮ LƯỢNG THEO USGS 2026', 'TRUNG QUỐC DẪN ĐẦU'), cols=CC, moc=True,
      top='TRỮ LƯỢNG ĐẤT HIẾM, TRIỆU TẤN ĐÃ QUY ĐỔI · USGS MINERAL COMMODITY SUMMARIES 2026',
      bars=[('Trung Quốc', 44, R_, '44'), ('Brazil', 21, V_, '21')],
      say=("Còn trữ lượng, báo cáo năm nay của cơ quan này ghi Trung Quốc bốn mươi tư triệu tấn, Brazil hai mươi mốt triệu tấn. "
           "Việt Nam đứng đâu, và câu thứ hai thế giới lấy từ đâu? Anh chị giữ câu hỏi này lại.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Nhà máy 1.580 tỷ', short=True, cap=('NHÀ MÁY 1.580 TỶ', '10.000 TẤN MỖI NĂM'), cols=CC, moc=True, giay=dict(
        tieu_de='NHÀ MÁY ĐẤT HIẾM Ở HẢI PHÒNG', so='VietnamNet · Reuters · 23/11/2026', dau='TIN THẬT', dieu=[
        ('Khởi công', '23/11/2026'), ('Vốn đầu tư', '1.580 TỶ ĐỒNG'), ('Công suất', '10.000 TẤN MỖI NĂM'), ('Chủ đầu tư', 'MỘT DOANH NGHIỆP TƯ NHÂN')]),
      say=("Theo báo VietnamNet và hãng tin Reuters, ngày hai mươi ba tháng mười một, một doanh nghiệp tư nhân khởi công nhà máy làm vật liệu tinh khiết từ đất hiếm ở Hải Phòng. Tức là tách lọc đất hiếm thành sản phẩm sạch cho công nghệ cao. Nhà máy có "
           "vốn một nghìn năm trăm tám mươi tỷ đồng, công suất mười nghìn tấn mỗi năm. "
           "Trong các bài về lễ khởi công còn một câu về ngày vận hành, Hùng lướt qua mà chưa đọc.")),
 dict(k='noti', cap=('ĐẤT HIẾM LÀ KHOÁNG SẢN', 'CHIẾN LƯỢC, CẤM XUẤT THÔ'), cols=CC, moc=True, noti=dict(gio='12:15', ngay='Thứ Ba 24/11', items=[
        ('Tin tức', 'Tóm tắt theo VnEconomy · 11/12/2025', 'Luật sửa đổi: đất hiếm là khoáng sản chiến lược đặc biệt, không xuất khẩu thô', V_),
        ('Tin tức', 'Tóm tắt theo LuatVietnam', 'Luật 147/2025/QH15 có hiệu lực từ 1/1/2026', G_)]),
      say=("Đi kèm là chính sách. Từ đầu năm nay, luật sửa đổi coi đất hiếm là khoáng sản chiến lược đặc biệt, không được xuất khẩu thô. "
           "Nghĩa là muốn bán ra thế giới thì phải chế biến trong nước, đúng việc nhà máy kia định làm.")),
 D3('cf', ('hung', 'dienthoai', 'grin'), ('cuong', 'noi', 'worried'), 'TRƯA THỨ BA · QUÁN NƯỚC', ('"CẢ NHÀ NƯỚC LẪN DOANH NGHIỆP', 'ĐỀU VÀO, LÀM SAO MÀ LỖ?"'),
    ("Trưa ấy, Hùng quay lại quán, giọng càng chắc: cả luật lẫn nhà máy đều nói một hướng, làm sao mà lỗ được. "
     "Cường không cãi. Anh chỉ hỏi Hùng đã đọc hết bài chưa, nhất là câu nói nhà máy chạy từ bao giờ. Hùng bảo đọc tiêu đề là đủ rồi.")),
 dict(k='noti', cap=('LÃI HƠN 2.400 TỶ', 'GẤP KHOẢNG 3 LẦN'), cols=CC, moc=True, noti=dict(gio='19:30', ngay='Thứ Ba 24/11', items=[
        ('Zalo', 'Nhóm Đầu tư cùng nhau', 'Công ty khoáng sản có đất hiếm lãi gấp 3! Đất hiếm hái ra tiền rồi', R_),
        ('Tin tức', 'Tóm tắt theo Người Đưa Tin · 10/8/2026', 'Một tổng công ty khoáng sản lãi sau thuế 6 tháng hơn 2.400 tỷ, gấp khoảng 3 lần', V_)]),
      say=("Tối ấy nhóm chat gửi thêm một tin về một tổng công ty khoáng sản lớn, có đất hiếm trong danh sách sản phẩm. Nửa đầu năm nay, công ty ấy lãi sau thuế hơn hai nghìn bốn trăm tỷ đồng, gấp khoảng ba lần cùng kỳ năm ngoái. "
           "Lãi sau thuế là tiền còn lại sau chi phí và thuế. Người gửi viết thêm: đất hiếm hái ra tiền rồi.")),
 dict(k='giay', short=True, cap=('CÚ LẬT: LÃI CÓ THẬT', 'NHƯNG ĐẾN TỪ ĐÂU?'), cols=CC, moc=True, giay=dict(
        tieu_de='LÃI TĂNG NHỜ ĐÂU (THEO GIẢI TRÌNH CỦA CÔNG TY)', so='Người Đưa Tin · 10/8/2026', dau='BÀI GỐC', dieu=[
        ('Đồng tấm', 'GIÁ BÁN VÀ SẢN LƯỢNG TĂNG'), ('Vàng', 'GIÁ TĂNG GẦN 1,5 TỶ/KG'), ('Bạc, quặng sắt', 'GIÁ VÀ SẢN LƯỢNG TĂNG'), ('Đất hiếm', 'KHÔNG CÓ TRONG GIẢI TRÌNH')]),
      say=("Cú lật đây. Theo bài báo gốc, công ty giải thích lãi tăng chủ yếu nhờ giá bán và sản lượng của đồng, vàng, bạc, quặng sắt. "
           "Đất hiếm có trong danh sách sản phẩm, nhưng không được nhắc trong phần giải thích vì sao lãi tăng. "
           "Điều này nghĩa là gì với túi tiền anh chị? Lãi thật của một công ty khoáng sản chưa chắc là lãi từ đất hiếm.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), None, 'TỐI THỨ BA · NHÀ HÙNG', ('"MÃ NÀY CÓ ĐẤT HIẾM', 'HAY CHỈ CÓ TÊN?"'),
    ("Tối ấy Hùng mở danh sách mấy mã trong nhóm chat. Mã là tên viết tắt của công ty trên sàn chứng khoán. Anh gõ tên từng công ty lên mạng. Mã thì khai thác đá, mã thì làm khoáng sản khác. "
     "Anh tự hỏi: mã này có đất hiếm thật, hay chỉ có tên trong tin nhắn?")),
 # ---- Chương 3
 dict(k='call', ch='Chương 3 – Lần trước: cơn sốt 2011', cap=('"NĂM 2011 ÔNG CŨNG', 'NGHE Y NHƯ THẾ"'), cols=CC, moc=True, call=dict(ten='Ông Tư (chủ quán)', phu='Đang gọi', mau=V_, loi=[
        'Năm 2011 ông cũng nghe y như thế', 'Cháu tự tìm đọc đi', 'Đọc cho hết, đừng đọc nửa chừng']),
      say=("Sáng thứ Tư, ông Tư gọi cho Hùng. Ông không giảng giải gì, chỉ dặn: năm hai nghìn không trăm mười một ông cũng nghe y như thế, cháu tự tìm đọc đi, đọc cho hết.")),
 dict(k='giay', short=True, cap=('2011: GIÁ GẤP 26 LẦN', 'TRONG KHOẢNG 2 NĂM RƯỠI'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (2010 ĐẾN 2011)', so='Mining.com · Adamas Intelligence 2025', dau='LẦN TRƯỚC', dieu=[
        ('Trung Quốc cắt hạn ngạch xuất khẩu đợt 2, 7/2010', 'KHOẢNG 72%'), ('Dysprosium (một loại đất hiếm), 1/2009', '91 ĐÔ/KG'), ('Cùng loại ấy, 8/2011', 'HƠN 2.377 ĐÔ/KG')]),
      say=("Tháng bảy năm hai nghìn không trăm mười, Trung Quốc cắt khoảng bảy mươi hai phần trăm hạn ngạch đợt hai. Hạn ngạch ở đây là lượng đất hiếm được phép bán ra nước ngoài. "
           "Giá dysprosium, một loại đất hiếm dùng cho nam châm, tăng gấp hai mươi sáu lần trong khoảng hai năm rưỡi.")),
 dict(k='giay', short=True, cap=('MỸ: KHOẢNG 1,42 TỶ ĐÔ', 'CHO CỤM MỎ VÀ CHẾ BIẾN'), cols=CC, moc=True, giay=dict(
        tieu_de='HỒ SƠ MỘT CÔNG TY ĐẤT HIẾM MỸ (1/2013)', so='Hồ sơ 8-K gửi SEC · 23/1/2013', dau='LẦN TRƯỚC', dieu=[
        ('Cụm dự án mỏ và chế biến', 'KHOẢNG 1,42 TỶ ĐÔ'), ('Công suất mục tiêu', '19.050 TẤN MỖI NĂM')]),
      say=("Ở Mỹ, một công ty đất hiếm lao vào mở rộng. Hồ sơ gửi cơ quan quản lý chứng khoán Mỹ đầu năm hai nghìn không trăm mười ba ghi rõ. "
           "Cả cụm dự án mỏ và chế biến tốn khoảng một phẩy bốn tỷ đô la. Mục tiêu khoảng mười chín nghìn tấn mỗi năm.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), None, 'SÁNG THỨ TƯ · NHÀ HÙNG', ('TIN SIẾT XUẤT KHẨU, RÓT VỐN', 'NGHE QUEN KHÔNG?'),
    ("Hùng đọc đến đâu, thấy giống hôm nay đến đó: tin siết xuất khẩu, nhà máy mới rót vốn. Nghe quen không? "
     "Còn mấy năm sau thì sao, mấy bài anh đọc không nói tới. Anh chép vội vào sổ một câu hỏi để chiều mang đi hỏi."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: Trung Quốc siết xuất khẩu', R_), ('Giống: nhà máy mới được rót vốn', R_), ('Khác: luật cấm xuất thô', V_), ('Khác: quy mô vốn nhỏ hơn nhiều', G_)],
      say=("So với lần trước, hai điểm giống. Trung Quốc lại siết xuất khẩu đất hiếm từ năm hai nghìn không trăm hai mươi lăm, dù có đợt đã tạm hoãn. Và lại có nhà máy mới được rót vốn khi tin đang nóng. "
           "Hai điểm khác: Việt Nam đã có luật buộc chế biến trong nước, và vốn nhà máy Hải Phòng nhỏ hơn rất nhiều. Hai loại dự án khác nhau, em đặt cạnh nhau chỉ để hình dung cỡ tiền.")),
 # ---- Chương 4
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ TƯ · VĂN PHÒNG', ('"ĐẤT HIẾM THẬT MÀ', 'SAO EM VẪN THẤY SỢ?"'),
    ("Chiều thứ Tư, Hùng ghé văn phòng em, tay cầm cuốn sổ. Anh hỏi: tin thật, nhà máy thật, luật thật, sao em vẫn thấy sợ? "
     "Em bảo anh sợ là đúng. Hai anh em ghép lại ba chi tiết, theo đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ TƯ · VĂN PHÒNG', ('CHI TIẾT 1', 'THỨ 2 THẾ GIỚI LÀ SỐ CŨ'),
    ("Chi tiết một, dòng chữ thứ hai thế giới trong nhóm chat. Đó là số của báo cáo năm hai nghìn không trăm hai mươi tư. "
     "Từ báo cáo năm sau, cơ quan Mỹ đã hạ xuống ba phẩy năm triệu tấn, chỉ còn khoảng mười sáu phần trăm con số cũ. Tin nóng hay dùng số cũ, vì số cũ thường nghe hấp dẫn hơn."), nguoc=True),
 dict(k='giay', short=True, cap=('VIỆT NAM 3,5 TRIỆU TẤN', 'SAU CẢ ÚC VÀ NGA'), cols=CR, moc=True, giay=dict(
        tieu_de='TRỮ LƯỢNG ĐẤT HIẾM VIỆT NAM QUA CÁC BÁO CÁO USGS', so='USGS 2024, 2025, 2026 · The Investor 14/3/2025', dau='BÁO CÁO', dieu=[
        ('Báo cáo năm 2024', '22 TRIỆU TẤN'), ('Báo cáo năm 2025', '3,5 TRIỆU TẤN'), ('Báo cáo năm 2026', '3,5 TRIỆU TẤN')]),
      say=("Em đưa Hùng xem tờ ghi các báo cáo. Trong bảng năm nay, Việt Nam ba phẩy năm triệu tấn, đứng sau cả Úc và Nga. Đây là ước tính được sửa lại, không phải mỏ đã bị đào hết.")),
 D3('vp', ('huy', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ TƯ · VĂN PHÒNG', ('CHI TIẾT 2', 'BÁN HÀNG TỪ QUÝ 4/2028'),
    ("Chi tiết hai, ngày nhà máy bắt đầu bán hàng, câu Hùng lướt qua. Trang tin Tech Node Global ghi vận hành thương mại từ quý bốn năm hai nghìn không trăm hai mươi tám. "
     "Tức là còn khoảng hai năm nữa nhà máy mới bán hàng đều đặn. Trong hai năm ấy, giá đất hiếm thế giới có thể lên xuống rất mạnh.")),
 dict(k='bars', anh=HN, cap=('GIÁ ĐẤT HIẾM LÀM NAM CHÂM', '124 XUỐNG 55 ĐÔ/KG'), cols=CC, moc=True,
      top='GIÁ ĐẤT HIẾM LÀM NAM CHÂM (NdPr), ĐÔ LA/KG, BÌNH QUÂN NĂM · USGS 2026',
      bars=[('Năm 2022', 124, R_, '124'), ('Năm 2024', 55, V_, '55'), ('Năm 2025', 69, G_, '69')],
      say=("Lấy loại đất hiếm làm nam châm làm ví dụ. Bốn năm trước, giá bình quân cả năm hơn một trăm hai mươi đô la một ký. "
           "Hai năm sau chỉ còn khoảng năm mươi lăm đô la, chưa bằng một nửa. Nhà máy bán hàng theo giá ấy, chứ không theo tin nhắn.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHIỀU THỨ TƯ · VĂN PHÒNG', ('GIÁ MỘT LOẠI ĐẤT HIẾM 2016', 'THẤP HƠN ĐỈNH KHOẢNG 92%'),
    ("Chi tiết ba, câu ông Tư: năm hai nghìn không trăm mười một, ông cũng nghe y như thế. "
     "Đến năm hai nghìn không trăm mười sáu, giá dysprosium thấp hơn đỉnh năm hai nghìn không trăm mười một khoảng chín mươi hai phần trăm, em tự tính theo số của Mining.com. "
     "Còn công ty Mỹ kia, tháng sáu năm hai nghìn không trăm mười lăm đã nộp đơn xin bảo hộ phá sản, theo tạp chí Time. Tức là xin tòa cho tạm ngừng trả nợ để tái cơ cấu. "
     "Ông Tư không bảo đất hiếm là xấu. Ông nhắc rằng giá đất hiếm lên nhanh vì tin thì cũng có thể xuống nhanh khi tin nguội."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'TIN THẬT, TIỀN CHƯA CHẮC'), cols=CC, moc=True,
      items=[('Số trong tin là của năm nào', V_), ('Bao giờ mới có doanh thu', V_), ('Lần trước giá đất hiếm ra sao', R_)],
      say=("Ghép ba chi tiết lại: tin có thể thật, nhưng số trong tin có thể đã cũ, doanh thu có thể còn xa, "
           "và lần trước, giá đất hiếm chạy theo tin đã rơi rất sâu. Tin thật không có nghĩa là tiền lãi sẽ đến ngay.")),
 dict(k='cards', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO 300 TRIỆU CỦA HÙNG'), cols=CC, moc=True,
      cards=[('CÁCH 1', 'Giữ nguyên tiết kiệm', 'Theo dõi nhà máy tới 2028'), ('CÁCH 2', 'Chỉ dùng phần nhỏ', 'Mất hết vẫn ngủ được'), ('CÁCH 3', 'Đọc báo cáo trước', 'Mục doanh thu theo sản phẩm')],
      say=("Hùng có ba con đường. Một, giữ nguyên ba trăm triệu tiết kiệm, theo dõi nhà máy đến năm hai nghìn không trăm hai mươi tám. "
           "Hai, nếu vẫn muốn thử, chỉ dùng một khoản nhỏ, mất hết vẫn ngủ được. "
           "Ba, trước khi bỏ đồng nào, mở báo cáo tài chính, công ty đăng trên web của mình và web sàn, xem mục doanh thu theo từng sản phẩm có đất hiếm chưa.")),
 dict(k='chat', short=True, cap=('"TÔI GIỮ SỔ TIẾT KIỆM', 'ĐỌC BÁO CÁO TRƯỚC ĐÃ"'), cols=CC, moc=True, chat=dict(ten='Nhóm Đầu tư cùng nhau', tv='Đang hoạt động', gio='21:40', mau=G_, msgs=[
        ('me', 'Tôi giữ sổ tiết kiệm, đọc báo cáo trước đã'),
        ('Thành viên nhóm', 'Nhát thế, lỡ tàu thì đừng tiếc'),
        ('me', '300 triệu ấy là tiền học của con')]),
      say=("Tối ấy Hùng nhắn vào nhóm chat rằng anh giữ sổ tiết kiệm, đọc báo cáo trước đã. "
           "Có người trong nhóm chê anh nhát. Hùng chỉ trả lời rằng ba trăm triệu ấy là tiền học của con.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', cap=('PHÉP THỬ', 'TIỀN THEO TIN NÓNG BAO NHIÊU?'), cols=CC, moc=True,
      items=[('Dưới 5%: mất cũng chịu được', G_), ('5 đến 20%: phải đọc kỹ', V_), ('Trên 20%, tiền vay: đang cược', R_)],
      say=("Phép thử cho nhà mình. Lấy số tiền anh chị định chuyển theo một tin nóng, dù là vào đâu, chia cho tiền tiết kiệm và tiền nhàn rỗi cả nhà đang có. "
           "Dưới năm phần trăm, mất hết cũng không đổi cuộc sống. Từ năm phần trăm đến hai mươi phần trăm, phải đọc kỹ báo cáo trước. "
           "Trên hai mươi phần trăm, hoặc dùng tiền vay, là anh chị đang đặt cược. Mốc này em tự đặt, nhà mình tự điều chỉnh.")),
 D3('cf', ('hung', 'noi', 'smile'), ('cuong', 'noi', 'relief'), 'MỘT TUẦN SAU · QUÁN NƯỚC', ('ĐẤT HIẾM LÀ THẬT', 'TIỀN HỌC CỦA CON CŨNG THẬT'),
    ("Một tuần sau, nhóm chat đã chuyển sang bàn một tin nóng khác, cũng có chữ vào ngay kẻo lỡ. Ông Tư rót trà cho Hùng và nói: "
     "đất hiếm là chuyện thật của đất nước, còn tiền học của con là chuyện thật của nhà anh."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('NHẬN TIN "VÀO NGAY"?', 'EM XEM CÙNG ANH CHỊ'), cols=CC, moc=True,
      cards=[('Trên web', 'Tin, số liệu vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Còn phân vân?', 'Zalo 0365.188.286', 'Em xem cùng anh chị')],
      say=("Tin vĩ mô cập nhật mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. "
           "Còn phân vân, cứ nhắn Zalo cho em, em đọc số liệu cùng anh chị.")),
 dict(k='end', cap=('TIN NÓNG GẦN NHẤT', 'NHÀ MÌNH ĐÃ SUÝT MUA?'), cols=CC,
      say=("Kể em nghe nhé: tin nóng gần nhất làm anh chị suýt rút tiết kiệm là tin gì?")),
]
import ql_post; S = ql_post.tach(S, max_tu=50)
for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))

TIEU = 'Đất Hiếm 22 Triệu Tấn Hay 3,5 Triệu: Cơn Sốt Chạm Túi Ai?'
MT = ("Sau lễ khởi công nhà máy đất hiếm ở Hải Phòng (23/11/2026), nhóm chat của anh Hùng nổ tin \"Việt Nam trữ lượng thứ 2 thế giới, vào ngay kẻo lỡ\". "
      "Nhưng cùng Cơ quan Khảo sát Địa chất Mỹ (USGS), trữ lượng đất hiếm Việt Nam có báo cáo ghi 22 triệu tấn, có báo cáo ghi 3,5 triệu tấn – số nào mới? Năm 2025 Việt Nam ước khai thác khoảng 150 tấn, Trung Quốc 270.000 tấn. "
      "Ba chi tiết, một lần trước (2011) và một phép thử trước khi chuyển tiền theo tin nóng. Hùng, Cường, ông Tư là nhân vật hư cấu; số liệu là thật. Video không khuyến nghị mua bán cổ phiếu nào.\n\n"
      "Nguồn số liệu:\n"
      "• USGS Mineral Commodity Summaries 2024: trữ lượng Việt Nam 22 triệu tấn; Reuters (đăng lại trên Mining.com): USGS hạ còn 3,5 triệu tấn, Việt Nam từ thứ 2 xuống thứ 6\n"
      "• USGS MCS 2025 và 2026: Việt Nam 3,5 triệu tấn; Trung Quốc 44, Brazil 21, Úc 6,3, Nga 3,8 triệu tấn; sản lượng Việt Nam 300 tấn (2024), ước 150 tấn (2025), Trung Quốc 270.000 tấn, thế giới 390.000 tấn; giá NdPr oxide bình quân 124 USD/kg (2022), 55 (2024), 69 (2025)\n"
      "• The Investor 14/3/2025: USGS hạ trữ lượng Việt Nam còn khoảng 1/6\n"
      "• VietnamNet 23/11/2026, VnBusiness 24/11/2026: khởi công nhà máy vật liệu tinh khiết từ đất hiếm tại KCN Xuân Cầu (Hải Phòng), vốn 1.580 tỷ đồng\n"
      "• Reuters (qua Kitco) 23/11/2026: chủ đầu tư là doanh nghiệp tư nhân, 1,58 nghìn tỷ đồng (61 triệu USD), 10.000 tấn vật liệu tinh khiết mỗi năm; Tech Node Global 23/11/2026: vận hành thương mại từ quý 4/2028\n"
      "• VnEconomy 11/12/2025, LuatVietnam: Luật 147/2025/QH15 – đất hiếm là khoáng sản chiến lược đặc biệt, không xuất khẩu thô, hiệu lực 1/1/2026\n"
      "• Người Đưa Tin (đăng lại trên Stockbiz, DNSE) 10/8/2026: một tổng công ty khoáng sản (sản phẩm gồm đồng, vàng, bạc, kẽm, đất hiếm) lãi sau thuế 6 tháng 2026 đạt 2.428 tỷ đồng, tăng 209,2%; công ty giải trình lãi tăng chủ yếu nhờ giá bán và sản lượng đồng tấm (giá tăng gần 98,7 triệu đồng/tấn), vàng (giá tăng 1,48 tỷ đồng/kg, sản lượng tăng 41 kg), bạc, quặng manhetit\n"
      "• Mining.com, phân tích của Adamas Intelligence (4/2025): tháng 7/2010 Trung Quốc cắt 72% hạn ngạch xuất khẩu đợt 2; oxit dysprosium từ 91 USD/kg (1/2009) lên 2.377 USD/kg (8/2011), khoảng 180 USD/kg năm 2016\n"
      "• Hồ sơ 8-K một công ty đất hiếm Mỹ gửi SEC (23/1/2013): tổng chi phí vốn cụm dự án mỏ và chế biến khoảng 1,42 tỷ USD, công suất mục tiêu 19.050 tấn/năm\n"
      "• Time, Fortune 25/6/2015: công ty này nộp đơn xin bảo hộ phá sản (Chương 11) ngày 25/6/2015\n"
      "• Em tự tính: 3,5 ÷ 22 ≈ 1/6; 270.000 ÷ 390.000 ≈ 69%; 2.377 ÷ 91 ≈ 26 lần; (2.377 − 180) ÷ 2.377 ≈ 92%; tăng 209,2% ≈ gấp 3,1 lần; 150 ÷ 300 = một nửa.\n\n"
      "Tin vĩ mô, số liệu doanh nghiệp cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Nhận tin \"vào ngay kẻo lỡ\" mà còn phân vân: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-08', gio_goi_y='20:00', gio='20:00', nhac='lofi', can_duyet='anh Huy duyệt trước khi hẹn',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['đất hiếm Việt Nam', 'trữ lượng đất hiếm', 'nhà máy đất hiếm Hải Phòng', 'USGS đất hiếm', 'sản lượng đất hiếm', 'cơn sốt đất hiếm 2011', 'Trung Quốc đất hiếm', 'khoáng sản chiến lược', 'đầu tư theo tin nóng', 'vĩ mô Việt Nam'],
    bia_hook=['300 TRIỆU', 'THEO TIN NÓNG?'], badge='ĐẤT HIẾM: SỐT HAY THẬT', bia_anh=HN,
    bia_hook_b=['TQ 270.000 TẤN', 'VN 150 TẤN'], badge_b='KHAI THÁC NĂM 2025',
    bia_hook_c=['THỨ 2 THẾ GIỚI', 'THẬT KHÔNG???'], badge_c='CÙNG MỘT CƠ QUAN MỸ',
    reel_hook='22 TRIỆU TẤN|CÒN 3,5 TRIỆU???',
    fb_post=("Cùng một cơ quan Mỹ: có báo cáo ghi Việt Nam 22 triệu tấn đất hiếm, có báo cáo ghi 3,5 triệu tấn – số nào mới?\n"
             "👉 Năm 2025 Việt Nam ước khai thác khoảng 150 tấn, Trung Quốc 270.000 tấn\n👉 Nhà máy 1.580 tỷ ở Hải Phòng vận hành thương mại từ quý 4/2028\n👉 Lần trước (2011) giá một loại đất hiếm gấp 26 lần rồi mất khoảng 92%\n"
             "Tin nóng gần nhất khiến anh chị suýt bỏ tiền vào là tin gì?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: ĐẤT HIẾM 22 TRIỆU TẤN THÀNH 3,5 TRIỆU (NV1 4/12/2026, bản sửa bỏ giá cổ phiếu). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
