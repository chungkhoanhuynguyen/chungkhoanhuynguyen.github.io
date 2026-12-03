# -*- coding: utf-8 -*-
# NV1 4/12/2026 01:04 – VIDEO DÀI kênh chính "TIỀN MẶT LÊN NGÔI": tập đoàn của nhà đầu tư huyền thoại người Mỹ ôm gần 357 tỷ USD tiền mặt, còn quỹ dự phòng nhà mình mấy tháng?
# Lý do chọn: QL giao đề (xu_huong: "Tiền mặt lên ngôi" ~209 nghìn view tuần tới 1/12); BCTC quý III/2026 của Berkshire Hathaway (công bố 7/11/2026) + khảo sát UOB ACSS 2026 (17/11/2026). Không trùng 7 ngày.
# Nguồn (đã mở trang gốc 4/12/2026, xem MT): Reuters qua The Star 9/11/2026 & The Standard 8/11/2026 (356,9 tỷ USD tiền mặt và tương đương cuối 9/2026; danh mục CP 335,5 tỷ; mua lại CP 9,6 tỷ USD quý III; CEO mới kế nhiệm); Báo Pháp luật (Doanh nhân) 8/11/2026
#   (377,4 tỷ USD gồm khoản mua tín phiếu chưa thanh toán); BBW.vn 9/11/2026 & Kiplinger 16/11/2026 (bán ròng 426 triệu USD quý III/2026; 14/15 quý bán nhiều hơn mua); Reuters qua RTE 3/11/2025 (đỉnh 381,7 tỷ USD, quý thứ 12 liên tiếp bán ròng);
#   VietnamPlus 16/10/2026 (tiền gửi dân cư cuối 8/2026 hơn 11,43 triệu tỷ, +10,6% so đầu năm); UOB 17/11/2026 (ACSS 2026, 1.000 người VN, khảo sát 6/2026: 92% có quỹ dự phòng, 59% đủ 3 đến 6 tháng trở lên);
#   Nhân Dân 3/11/2026 theo Cục Thống kê (CPI bình quân 10 tháng 2026 +4,57%); Reuters qua Insurance Journal 29/2/2008 (cuối 2007 tiền mặt 44,33 tỷ USD); thư cổ đông Berkshire 2008 trên SEC (2008 mua 14,5 tỷ USD chứng khoán nợ/ưu đãi của Wrigley, Goldman Sachs, GE);
#   Goldman Sachs 23/9/2008 (5 tỷ USD cổ phần ưu đãi cổ tức 10%); Bloomberg 18/3/2011 (Goldman mua lại với 5,65 tỷ USD, lãi khoảng 3,7 tỷ).
# Cách tính: 100% - 59% = 41% (em tự tính); 100 triệu x 1,0457 = 104,6 triệu; phần CP bán 50 triệu khi lỗ 15%: giá vốn 50/0,85 = 58,8 triệu, lỗ 8,8 triệu; 15 triệu x 3 = 45 triệu, x 6 = 90 triệu; 20 + 5 x 5 = 45 triệu.
# Nam, Thảo, chú Tư là nhân vật hư cấu; mọi số nhà Nam là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH"). Không dùng ảnh/tên người nổi tiếng trong lời; không trích dẫn lời ông. Không dự báo thị trường, không hô mua bán.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261204_0104'
KEY = 'CH0612TM'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('357 TỶ ĐÔ TIỀN MẶT', 'NHÀ MÌNH ĐỦ MẤY THÁNG?'), cols=CC, noti=dict(gio='21:10', ngay='Thứ Hai 23/11', items=[
        ('Tin tức', 'Tóm tắt theo Reuters · 9/11/2026', 'Tập đoàn do nhà đầu tư huyền thoại người Mỹ gây dựng giữ gần 357 tỷ USD tiền mặt', V_),
        ('Tin tức', 'Khảo sát UOB · 17/11/2026', '59% người được hỏi nói đủ chi tiêu ít nhất 3 đến 6 tháng', G_)]),
      say=("Tiền dự phòng nhà anh chị đủ mấy tháng? Một tập đoàn Mỹ ôm gần ba trăm năm mươi bảy tỷ đô tiền mặt, còn chỉ năm mươi chín phần trăm người được hỏi ở Việt Nam đủ ít nhất ba tháng. "
           "Cuối phim em gửi anh chị một phép thử năm phút, để tự biết quỹ dự phòng nhà mình đang ở mức nào. "
           "Tập đoàn ấy do một nhà đầu tư huyền thoại người Mỹ gây dựng.")),
 dict(k='bignum', short=True, anh=HCM, cap=('TIỀN MẶT NHIỀU HƠN', 'CẢ DANH MỤC CỔ PHIẾU'), cols=CC,
      value=357, fmt='{:,.0f}', unit=' TỶ USD', top='TIỀN MẶT VÀ TƯƠNG ĐƯƠNG CUỐI THÁNG 9/2026 · REUTERS 9/11/2026',
      sub='Cổ phiếu đang nắm cùng ngày: 335,5 tỷ USD', col=V_,
      say=("Tiền mặt và tương đương, tức tiền gửi cùng giấy nợ ngắn hạn của chính phủ Mỹ, rút ra gần như lúc nào cũng được. "
           "Khoản đó của tập đoàn còn nhiều hơn cả số cổ phiếu họ đang nắm, ba trăm ba mươi lăm phẩy năm tỷ đô.")),
 dict(k='bignum', anh=HCM, cap=('TIỀN MẶT NHIỀU HƠN', 'CẢ DANH MỤC CỔ PHIẾU'), cols=CC,
      value=357, fmt='{:,.0f}', unit=' TỶ USD', top='QUY ĐỔI RA TIỀN VIỆT · EM TỰ TÍNH, TỶ GIÁ 25.790',
      sub='Khoảng 9,2 triệu tỷ đồng, 80% tiền gửi dân cư', col=V_,
      say=("Quy đổi ra tiền Việt là hơn chín triệu tỷ đồng, bằng khoảng tám mươi phần trăm tiền gửi của dân cả nước, em tự tính. "
           "Một tập đoàn đầu tư bậc nhất lại cất nhiều tiền mặt đến vậy. Vì sao?")),
 D3('pk', ('hung', 'dienthoai', 'smile'), ('trang', 'noi', 'worried'), 'TỐI THỨ HAI 23/11 · PHÒNG KHÁCH', ('DỒN HẾT 300 TRIỆU', 'VÀO MỘT CHỖ'),
    ("Em, Huy Nguyễn, kể chuyện vợ chồng anh Nam. Nhân vật hư cấu, số liệu thật. Nam là kỹ sư, vợ là chị Thảo, con gái bốn tuổi. "
     "Đầu năm nay, hai vợ chồng dồn hết ba trăm triệu tiết kiệm vào cổ phiếu, kể cả xấp tiền trong chiếc phong bì ghi chữ dự phòng.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Chiếc phong bì dự phòng', V_), ('2. Câu "tiền nằm im là chết"', V_), ('3. Tin 9,6 tỷ đô mua lại', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, chiếc phong bì ghi chữ dự phòng. "
           "Hai, câu chú Tư hay nói: tiền nằm im là tiền chết. Ba, một dòng tin Nam lướt qua: tập đoàn kia vừa chi chín phẩy sáu tỷ đô mua lại cổ phiếu của chính mình. Tức là dùng tiền mua bớt chính cổ phiếu của tập đoàn đang có trên thị trường.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Chiếc phong bì và cuộc gọi lúc nửa đêm', cap=('300 TRIỆU VÀO CỔ PHIẾU', 'QUỸ DỰ PHÒNG: 0 ĐỒNG'), cols=CR, moc=True, giay=dict(
        tieu_de='SỔ TAY NHÀ NAM (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính', dau='VÍ DỤ', dieu=[
        ('Tiết kiệm dồn vào cổ phiếu', '300 TRIỆU'), ('Chi tiêu cả nhà mỗi tháng', '15 TRIỆU'), ('Tiền mặt còn trong tài khoản', '10 TRIỆU'), ('Phong bì dự phòng', '0 ĐỒNG')]),
      say=("Em giả định sổ tay nhà Nam thế này. Ba trăm triệu nằm trong cổ phiếu. Chi tiêu cả nhà khoảng mười lăm triệu mỗi tháng. "
           "Tiền mặt còn lại trong tài khoản chỉ khoảng mười triệu, chưa đủ một tháng chi tiêu. Còn chiếc phong bì dự phòng thì trống.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'ĐẦU NĂM · QUÁN NƯỚC', ('"TIỀN NẰM IM', 'LÀ TIỀN CHẾT"'),
    ("Đầu năm, ở quán nước, chú Tư, chú ruột của Nam, nghe cháu còn để tiền trong phong bì thì lắc đầu: tiền nằm im là tiền chết, cháu ạ. "
     "Nam về nhà, gom nốt xấp tiền ấy vào tài khoản chứng khoán.")),
 dict(k='call', cap=('BỐ VỢ PHẢI MỔ GẤP', 'CẦN 50 TRIỆU TRONG TUẦN'), cols=CR, moc=True, call=dict(ten='Mẹ', phu='Đang gọi', mau=R_, loi=[
        'Bố con bị ngã, bác sĩ bảo phải mổ', 'Cần khoảng 50 triệu trong tuần này', 'Nhà mình còn bao nhiêu hả con?']),
      say=("Tối thứ Hai, hai mươi ba tháng mười một, gần mười một giờ đêm, điện thoại Thảo đổ chuông. Mẹ chị gọi: bố bị ngã, bác sĩ bảo phải mổ, cần khoảng năm mươi triệu đồng trong tuần.")),
 dict(k='chat', cap=('"PHONG BÌ', 'CÒN KHÔNG ANH?"'), cols=CR, moc=True, chat=dict(ten='Thảo', tv='Đang hoạt động', gio='23:20', mau=V_, msgs=[
        ('Thảo', 'Phong bì dự phòng còn không anh?'),
        ('me', 'Anh cho vào cổ phiếu hết rồi'),
        ('Thảo', 'Tài khoản đang lỗ mà anh')]),
      say=("Thảo nhắn cho chồng đang trên đường về: phong bì dự phòng còn không anh? Nam trả lời: anh cho vào cổ phiếu hết rồi. "
           "Thảo nhắn lại một câu ngắn: tài khoản đang lỗ mà anh.")),
 dict(k='giay', short=True, cap=('CẦN 50 TRIỆU GẤP', 'CHỐT LỖ GẦN 9 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='PHÉP TÍNH KHI PHẢI BÁN GẤP (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định tài khoản đang lỗ 15%', dau='VÍ DỤ', dieu=[
        ('Tài khoản đang', 'LỖ 15%'), ('Cần rút ra', '50 TRIỆU'), ('Phần đó lúc mua là', 'GẦN 59 TRIỆU'), ('Khoản lỗ phải chốt', 'GẦN 9 TRIỆU')]),
      say=("Em giả định lúc đó tài khoản nhà Nam đang lỗ mười lăm phần trăm. Muốn rút năm mươi triệu, Nam phải bán phần cổ phiếu lúc mua mất gần năm mươi chín triệu. "
           "Khoản lỗ trên giấy, tức chưa bán thì chưa mất thật, giờ thành khoản lỗ thật gần chín triệu đồng.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'worried'), 'NỬA ĐÊM · PHÒNG KHÁCH', ('BẤM NÚT BÁN', 'ĐÚNG LÚC ĐANG LỖ'),
    ("Nửa đêm, Nam bấm lệnh bán. Thảo cầm chiếc phong bì trống nhìn rất lâu. "
     "Nam lướt điện thoại cho đỡ rối, và một dòng tin hiện lên: tập đoàn đầu tư lừng danh nước Mỹ đang ôm tiền mặt.")),
 # ---- Chương 2
 dict(k='noti', ch='Chương 2 – Người giỏi đầu tư cũng cất tiền', cap=('ĐỈNH 381,7 TỶ ĐÔ', '12 QUÝ LIÊN TIẾP BÁN RÒNG'), cols=CC, moc=True, noti=dict(gio='00:15', ngay='Thứ Ba 24/11', items=[
        ('Tin tức', 'Tóm tắt theo Reuters · 3/11/2025', 'Tiền mặt của tập đoàn lập kỷ lục 381,7 tỷ USD', V_),
        ('Tin tức', 'Tóm tắt theo Reuters · 3/11/2025', 'Quý thứ 12 liên tiếp bán cổ phiếu nhiều hơn mua vào', R_)]),
      say=("Nam đọc lại tin cũ. Theo Reuters, quý ba năm ngoái, tiền mặt của tập đoàn lên mức kỷ lục ba trăm tám mươi mốt phẩy bảy tỷ đô. "
           "Đó cũng là quý thứ mười hai liên tiếp họ bán ròng cổ phiếu. Bán ròng nghĩa là tổng tiền bán ra lớn hơn tổng tiền mua vào.")),
 dict(k='bignum', anh=HN, cap=('14 TRÊN 15 QUÝ', 'BÁN RA NHIỀU HƠN MUA VÀO'), cols=CC, moc=True,
      value=14, fmt='{:,.0f}', unit='/15 QUÝ', top='SỐ QUÝ BÁN CỔ PHIẾU NHIỀU HƠN MUA, 15 QUÝ GẦN NHẤT · KIPLINGER 16/11/2026',
      sub='Quý III/2026 lại bán ròng 426 triệu USD', col=V_,
      say=("Năm nay, tiền mặt có giảm bớt, nhưng vẫn ở quanh mức ba trăm năm mươi bảy tỷ đô. Quý ba vừa rồi, tập đoàn lại bán ròng khoảng bốn trăm hai mươi sáu triệu đô cổ phiếu. "
           "Tính ra, mười lăm quý gần nhất thì có mười bốn quý họ bán nhiều hơn mua.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'SÁNG THỨ BA 24/11 · PHÒNG KHÁCH', ('"NGƯỜI GIÀU ÔM TIỀN', 'LÀ SẮP CÓ BIẾN?"'),
    ("Sáng hôm sau, Nam rút ra điều nhiều người vẫn tin: người giàu ôm tiền thì chắc thị trường sắp có biến. "
     "Anh tính bán sạch, ngồi chờ. Thảo hỏi: lần trước họ ôm tiền rồi làm gì?"), nguoc=True),
 dict(k='noti', cap=('NGƯỜI VIỆT CŨNG GỬI', 'HƠN 11,4 TRIỆU TỶ ĐỒNG'), cols=CC, moc=True, noti=dict(gio='08:30', ngay='Thứ Ba 24/11', items=[
        ('Tin tức', 'Tóm tắt theo VietnamPlus · 16/10/2026', 'Tiền gửi dân cư cuối tháng 8 đạt hơn 11,43 triệu tỷ đồng', V_),
        ('Tin tức', 'Tóm tắt theo VietnamPlus · 16/10/2026', 'Tăng 10,6% so với đầu năm 2026, theo Ngân hàng Nhà nước', G_)]),
      say=("Không phải chỉ tập đoàn bên Mỹ thích giữ tiền. Theo số của Ngân hàng Nhà nước, tiền gửi của người dân tại ngân hàng cuối tháng tám đã hơn mười một phẩy bốn triệu tỷ đồng. "
           "Con số ấy tăng hơn mười phần trăm chỉ sau tám tháng.")),
 dict(k='giay', short=True, cap=('92% NÓI CÓ QUỸ DỰ PHÒNG', 'NHƯNG MẤY THÁNG?'), cols=CC, moc=True, giay=dict(
        tieu_de='KHẢO SÁT NGƯỜI TIÊU DÙNG ASEAN 2026 · UOB', so='1.000 người Việt, khảo sát tháng 6/2026 · UOB 17/11/2026', dau='TIN THẬT', dieu=[
        ('Nói có quỹ dự phòng', '92%'), ('Đủ chi tiêu 3 đến 6 tháng trở lên', '59%'), ('Chưa nói được như vậy (em tự tính)', 'KHOẢNG 41%')]),
      say=("Còn quỹ dự phòng, tức khoản tiền để riêng cho việc gấp, thì sao? Một khảo sát của ngân hàng UOB với một nghìn người Việt cho thấy chín mươi hai phần trăm nói đã có quỹ dự phòng. "
           "Nhưng chỉ năm mươi chín phần trăm nói đủ chi tiêu từ ba đến sáu tháng trở lên. "
           "Điều này nghĩa là gì với túi tiền? Cứ mười người được hỏi, khoảng bốn người chưa nói được là đủ ba tháng.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TRƯA THỨ BA 24/11 · PHÒNG KHÁCH', ('"NHÀ MÌNH CÒN CHƯA', 'ĐỦ MỘT THÁNG"'),
    ("Thảo thở dài: nhà mình còn chưa đủ một tháng chi tiêu. Nam hẹn chiều qua văn phòng em.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: năm 2008', short=True, cap=('ÔM 44 TỶ ĐÔ TRƯỚC CƠN BÃO', 'TUNG 14,5 TỶ KHI SẬP'), cols=CC, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (2007 ĐẾN 2011)', so='Reuters 29/2/2008 · Thư cổ đông 2008 · Goldman Sachs 23/9/2008 · Bloomberg 18/3/2011', dau='LẦN TRƯỚC', dieu=[
        ('Tiền mặt cuối năm 2007', '44,33 TỶ USD'), ('Rót vào 3 công ty năm 2008', '14,5 TỶ USD'), ('Riêng 1 ngân hàng đầu tư', '5 TỶ, CỔ TỨC 10%/NĂM'), ('Năm 2011 được mua lại', '5,65 TỶ USD')]),
      say=("Lần trước là năm hai nghìn không trăm lẻ tám. Cuối năm trước đó, tập đoàn đang giữ hơn bốn mươi bốn tỷ đô tiền mặt. "
           "Năm ấy, tập đoàn bỏ mười bốn phẩy năm tỷ đô mua trái phiếu và cổ phần ưu đãi của ba công ty, trong đó hai tên tuổi lớn đang cần tiền giữa khủng hoảng. "
           "Riêng một ngân hàng đầu tư lớn ở phố Wall nhận năm tỷ đô dưới dạng cổ phần ưu đãi, gần giống một khoản cho vay đặc biệt, và phải trả mười phần trăm mỗi năm. "
           "Ba năm sau, ngân hàng ấy trả lại hơn năm tỷ rưỡi đô để lấy lại phần cổ phần đó.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ BA · VĂN PHÒNG', ('NĂM 2008: TIỀN MẶT', 'LÀ TẤM VÉ VÀO CỬA'),
    ("Chiều đó, em kể Nam nghe chuyện năm hai nghìn không trăm lẻ tám: lúc ai cũng khát tiền, người đang có tiền mặt được đặt điều kiện. "
     "Nam hỏi ngay: vậy lần này họ ôm tiền là vì biết trước sắp sập à?")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: giữ rất nhiều tiền mặt', V_), ('Giống: bán nhiều hơn mua', V_), ('Khác: chưa có cú sập nào', G_), ('Khác: người điều hành đã đổi', G_)],
      say=("So với lần trước, hai điểm giống: tập đoàn giữ rất nhiều tiền mặt, và bán cổ phiếu nhiều hơn mua. "
           "Hai điểm khác: năm hai nghìn không trăm lẻ tám, khủng hoảng đã nổ ra, ai khát tiền đã rõ, còn bây giờ chưa có cú sập nào cả. "
           "Và người trực tiếp điều hành tập đoàn đã đổi, một người kế nhiệm đã thay nhà đầu tư huyền thoại. Không ai báo trước được lần này sẽ thế nào.")),
 # ---- Chương 4
 dict(k='bignum', ch='Chương 4 – Tiền mặt cũng có giá của nó', anh=HCM, cap=('TIỀN MẶT', 'CŨNG CÓ GIÁ CỦA NÓ'), cols=CR, moc=True,
      value=4.57, fmt='{:,.2f}', unit='%', top='CPI BÌNH QUÂN 10 THÁNG 2026 SO CÙNG KỲ · CỤC THỐNG KÊ, NHÂN DÂN 3/11/2026',
      sub='Giỏ hàng 100 triệu cùng kỳ năm ngoái, nay khoảng 104,6 triệu (em tự tính)', col=R_,
      say=("Nhưng tiền mặt không miễn phí. Mười tháng năm nay, giá tiêu dùng bình quân tăng gần bốn phẩy sáu phần trăm so với cùng kỳ năm ngoái. "
           "Nghĩa là một giỏ hàng năm ngoái hết một trăm triệu, nay cần khoảng một trăm lẻ bốn triệu sáu trăm nghìn. "
           "Với túi tiền anh chị: tiền để két, để tài khoản không kỳ hạn quá nhiều, mỗi năm cũng bị bớt sức mua.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ BA · VĂN PHÒNG', ('GIỮ TIỀN HAY ĐẦU TƯ?', 'HỎI SAI CÂU RỒI'),
    ("Nam gãi đầu: giữ tiền thì mất giá, dồn hết đi đầu tư thì gặp việc gấp phải bán lỗ. Rốt cuộc chọn bên nào? "
     "Em bảo anh, câu hỏi chưa đúng. Ta nhìn lại ba chi tiết, theo đúng thứ tự."), nguoc=True),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · CHIẾC PHONG BÌ', ('CHI TIẾT 1: PHONG BÌ', 'KHÔNG ĐỂ SINH LỜI'),
    ("Chi tiết một, chiếc phong bì dự phòng. Khoản tiền ấy không có nhiệm vụ sinh lời. Nhiệm vụ của nó là để anh khỏi phải bán cổ phiếu đúng lúc đang lỗ. "
     "Đêm đó, thiếu phong bì, lỗ trên giấy đã thành gần chín triệu lỗ thật."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 2 · CÂU CỦA CHÚ TƯ', ('CHI TIẾT 2: CÂU CHÚ TƯ', 'ĐÚNG MỘT NỬA'),
    ("Chi tiết hai, câu của chú Tư: tiền nằm im là tiền chết. Câu ấy đúng một nửa. Để quá nhiều thì đúng là bị giá cả ăn mòn. "
     "Nhưng phần đủ vài tháng chi tiêu không nằm im. Nó canh cho phần tiền còn lại được đầu tư yên ổn."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · DÒNG TIN 9,6 TỶ ĐÔ', ('CHI TIẾT 3: ÔM TIỀN', 'NHƯNG VẪN TIÊU'),
    ("Chi tiết ba, dòng tin chín phẩy sáu tỷ đô. Theo Reuters, ngay quý ba, tập đoàn đang ôm tiền vẫn chi chừng ấy mua bớt chính cổ phiếu của tập đoàn đang có trên thị trường. "
     "Họ không ngồi chờ đoán ngày sập. Có tiền mặt là được tự chọn lúc nào tiêu, tiêu vào đâu.")),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'TIỀN MẶT LÀ QUYỀN LỰA CHỌN'), cols=CC, moc=True,
      items=[('Phong bì: để khỏi bán lúc lỗ', V_), ('Câu chú Tư: đúng một nửa', V_), ('Ôm tiền mà vẫn tiêu đúng lúc', V_)],
      say=("Ghép lại, giữ tiền mặt không phải để đoán đỉnh, đoán đáy. Giữ tiền mặt là để giữ quyền lựa chọn, kể cả quyền không phải bán khi chưa muốn bán.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà Nam', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ NAM'), cols=CC, moc=True,
      cards=[('45 TRIỆU', 'Dùng khoản thưởng lớn', 'Lập ngay đủ 3 tháng'), ('5 TRIỆU MỖI THÁNG', 'Xây dần từ lương', '9 tháng đủ 45 triệu'), ('THẺ, VAY NÓNG', 'Khi gấp mới tính', 'Lãi cao, dễ trượt dài')],
      say=("Nhà Nam có ba con đường. Một, dùng một khoản thưởng lớn lập ngay bốn mươi lăm triệu, đủ ba tháng chi tiêu. "
           "Hai, xây dần: mỗi tháng để riêng năm triệu từ lương, chín tháng thì đủ. "
           "Ba, không giữ gì, khi gấp thì quẹt thẻ tín dụng hoặc vay nóng, lãi cao và dễ trượt dài.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'MỘT TUẦN SAU · PHÒNG KHÁCH', ('20 TRIỆU NGAY,', 'MỖI THÁNG THÊM 5 TRIỆU'),
    ("Hai vợ chồng chọn kết hợp: lấy hai mươi triệu tiền thưởng cuối năm, rồi mỗi tháng để riêng năm triệu, năm tháng nữa đủ bốn mươi lăm triệu, tức ba tháng chi tiêu. "
     "Thảo ghi lên chiếc phong bì: dự phòng, không đụng vào.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'QUỸ DỰ PHÒNG MẤY THÁNG?'), cols=CC, moc=True,
      items=[('A. Dưới 3 tháng chi tiêu', R_), ('B. Từ 3 đến 6 tháng', V_), ('C. Trên 6 tháng', G_)],
      say=("Phép thử cho nhà mình. Anh chị cộng tiền có thể rút ra trong vài ngày mà không phải bán lỗ, rồi chia cho chi tiêu một tháng của cả nhà. "
           "A, dưới ba tháng, một việc gấp là có thể phải bán đúng lúc xấu. B, từ ba đến sáu tháng, đã có chỗ dựa. "
           "C, trên sáu tháng, khá vững, phần dư nên tính xem có đang bị giá cả ăn mòn không. Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo nhà mình.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'CHO QUỸ DỰ PHÒNG'), cols=CC, moc=True,
      items=[('Giá tiêu dùng mỗi tháng', V_), ('Lãi tiền gửi kỳ hạn ngắn', V_), ('Chi tiêu thật của nhà mình', V_)],
      say=("Ba điều nên theo dõi. Một, chỉ số giá tiêu dùng Cục Thống kê công bố đầu tháng sau, để biết tiền mặt đang mất giá nhanh hay chậm. "
           "Hai, lãi tiền gửi kỳ hạn ngắn, nơi quỹ dự phòng vừa rút nhanh vừa có chút lãi. Ba, chi tiêu thật của nhà mình, vì con lớn thì mốc ba tháng cũng lớn theo.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('TIỀN DỰ PHÒNG', 'KHÔNG NẰM IM'),
    ("Cuối tuần, ở quán nước, chú Tư lại nói câu cũ: tiền nằm im là tiền chết. Lần này Nam cười, rót trà cho chú và đáp: "
     "tiền dự phòng không nằm im đâu chú, nó đang canh nhà cháu."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('GIÁ CẢ, LÃI SUẤT', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Lãi suất, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Giá cả, lãi suất và tin vĩ mô cập nhật mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Muốn tính quỹ dự phòng nhà mình nên bao nhiêu, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'QUỸ DỰ PHÒNG MẤY THÁNG?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: quỹ dự phòng nhà anh chị đang ở mức A, dưới ba tháng chi tiêu, B, từ ba đến sáu tháng, hay C, trên sáu tháng? Nhà nào chọn C thì kể thêm anh chị để quỹ ấy ở đâu nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = '357 Tỷ Đô Tiền Mặt, 59% Người Được Hỏi Đủ 3 Tháng: Nhà Mình?'
MT = ("Tập đoàn của một nhà đầu tư huyền thoại người Mỹ đang giữ gần 357 tỷ USD tiền mặt và tương đương, nhiều hơn cả số cổ phiếu họ nắm. Còn ở Việt Nam, chỉ 59% người được hỏi nói đủ tiền chi tiêu từ 3 đến 6 tháng trở lên. "
      "Vợ chồng anh Nam dồn hết 300 triệu vào cổ phiếu, rồi một đêm bố vợ phải mổ gấp. Người giàu ôm tiền có phải vì đoán thị trường sắp sập? Ba chi tiết, một lần trước (năm 2008) và một phép thử 5 phút cho quỹ dự phòng nhà mình. "
      "Nam, Thảo, chú Tư là nhân vật hư cấu; số liệu là thật. Video không dự báo thị trường.\n\n"
      "Nguồn số liệu:\n"
      "• Reuters (qua The Star, 9/11/2026) và The Standard 8/11/2026: Berkshire Hathaway cuối 9/2026 có 356,9 tỷ USD tiền mặt và tương đương (cuối 3/2026: 380,2 tỷ); cổ phiếu nắm giữ 335,5 tỷ USD; quý III/2026 mua lại 9,6 tỷ USD cổ phiếu của chính mình; Greg Abel kế nhiệm vị trí CEO\n"
      "• Báo Pháp luật Việt Nam (Doanh nhân) 8/11/2026: tính cả khoản mua tín phiếu Kho bạc Mỹ chưa thanh toán, tiền mặt cuối quý III/2026 là 377,4 tỷ USD\n"
      "• BBW.vn 9/11/2026, Kiplinger 16/11/2026: quý III/2026 bán ròng 426 triệu USD cổ phiếu; 14 trong 15 quý gần nhất bán nhiều hơn mua (trừ quý II/2026)\n"
      "• Reuters (qua RTE, 3/11/2025); 24hMoney 15/11/2025: tiền mặt kỷ lục 381,7 tỷ USD quý III/2025, quý thứ 12 liên tiếp bán ròng cổ phiếu\n"
      "• VietnamPlus 16/10/2026 (số liệu NHNN): tiền gửi dân cư tại ngân hàng cuối tháng 8/2026 hơn 11,43 triệu tỷ đồng, tăng 10,6% so với đầu năm\n"
      "• UOB 17/11/2026 – Nghiên cứu Tâm lý Người tiêu dùng ASEAN 2026 (1.000 người Việt, khảo sát tháng 6/2026); VnBusiness, Thị trường Tài chính Tiền tệ 19/11/2026: 92% nói có quỹ dự phòng; 59% đủ tiết kiệm chi tiêu ít nhất 3 đến 6 tháng. 41% = 100% - 59% (em tự tính)\n"
      "• Quy đổi (em tự tính): tỷ giá bán USD tại Vietcombank cuối phiên 10/11/2026 là 25.790 đồng (Việt Báo 11/11/2026); 357 tỷ USD × 25.790 ≈ 9,2 triệu tỷ đồng ≈ 80% của 11,43 triệu tỷ tiền gửi dân cư\n"
      "• Nhân Dân 3/11/2026 (Cục Thống kê): CPI bình quân 10 tháng 2026 tăng 4,57% so với cùng kỳ; 100 triệu × 1,0457 ≈ 104,6 triệu (em tự tính)\n"
      "• Lần trước: Reuters (qua Insurance Journal, 29/2/2008) – Berkshire kết thúc 2007 với 44,33 tỷ USD tiền mặt; Thư gửi cổ đông 2008 (SEC) – năm 2008 mua tổng 14,5 tỷ USD chứng khoán thu nhập cố định của Wrigley, Goldman Sachs và General Electric; "
      "Goldman Sachs 23/9/2008 – Berkshire mua 5 tỷ USD cổ phần ưu đãi, cổ tức 10%; Bloomberg 18/3/2011 – Goldman trả 5,65 tỷ USD để mua lại\n"
      "• Ví dụ giả định, em tự tính: nhà Nam chi tiêu 15 triệu/tháng; 3 tháng = 45 triệu, 6 tháng = 90 triệu; tài khoản lỗ giả định 15%: bán 50 triệu thì giá vốn phần đó 50/0,85 ≈ 58,8 triệu, lỗ thật ≈ 8,8 triệu; 20 triệu tiền thưởng cuối năm + 5 triệu × 5 tháng = 45 triệu. "
      "Mốc A/B/C (dưới 3 / 3 đến 6 / trên 6 tháng chi tiêu) là mốc tự đặt để soi.\n\n"
      "Lãi suất, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính quỹ dự phòng nhà mình nên bao nhiêu: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-06', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 6/12 đã đủ thì chuyển 7/12 17:00 hoặc kho dự phòng (đề không phụ thuộc ngày tới khi có BCTC quý IV/2026, khoảng cuối 2/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['tiền mặt lên ngôi', 'quỹ dự phòng', 'quỹ khẩn cấp bao nhiêu tháng', 'Berkshire Hathaway tiền mặt', 'tiền gửi dân cư', 'lạm phát 2026', 'CPI 2026', 'giữ tiền mặt hay đầu tư', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['TIỀN MẶT', 'LÊN NGÔI?'], badge='NHÀ MÌNH ĐỦ MẤY THÁNG?', bia_anh=HCM,
    bia_hook_b=['NGƯỜI GIỎI', 'ÔM TIỀN MẶT'], badge_b='CÒN NHÀ MÌNH THÌ SAO?',
    bia_hook_c=['QUỸ DỰ PHÒNG', 'MẤY THÁNG?'], badge_c='PHÉP THỬ A, B, C',
    reel_hook='357 TỶ ĐÔ TIỀN MẶT|NHÀ MÌNH ĐỦ MẤY THÁNG???',
    fb_post=("Tập đoàn của một nhà đầu tư huyền thoại người Mỹ giữ gần 357 tỷ USD tiền mặt (Reuters 9/11/2026) – nhiều hơn cả số cổ phiếu họ nắm.\n"
             "👉 Ở Việt Nam, 59% người được hỏi nói đủ tiền chi tiêu 3 đến 6 tháng trở lên (UOB 2026)\n👉 Giá tiêu dùng 10 tháng tăng 4,57%: tiền nằm im cũng mất sức mua\n"
             "Quỹ dự phòng nhà anh chị đủ mấy tháng?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: TIỀN MẶT LÊN NGÔI, 357 TỶ ĐÔ VÀ QUỸ DỰ PHÒNG (NV1 4/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
