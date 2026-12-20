# -*- coding: utf-8 -*-
# KHO DỰ PHÒNG 21/12/2026 – VIDEO DÀI kênh chính "Bài học tiền bạc": VỤ MADOFF 2008 – LÃI QUÁ ĐỀU VÀ "QUỸ" TRẢ LÃI MỖI THÁNG (KEY DP2112MD, lô 20261221_dp04, không hẹn giờ)
# Nguồn (đã mở trang gốc 20/12/2026; KIỂM NĂM từng bài):
#  LẦN TRƯỚC – Mỹ:
#  - Tòa Phá sản Mỹ, quận Nam New York (thẩm phán Burton R. Lifland), quyết định ngày 1/3/2010 vụ thanh lý BLMIS (08-01789): Madoff bị bắt ngày 11/12/2008;
#    sao kê khách hàng ngày 30/11/2008 ghi khoảng 73,1 tỷ USD, trừ các tài khoản âm khoảng 8,3 tỷ => khách hàng "được nợ" trên giấy 64,8 tỷ USD;
#    chiến lược "remarkably consistent and above-average returns", chọn giao dịch để bảo đảm lợi nhuận năm "consistent annual returns of between 10-17%".
#  - Bộ Tư pháp Mỹ (Văn phòng Công tố quận Nam New York), thông cáo 29/6/2009: án 150 năm tù; 11 tội danh; nhận tội 12/3/2009; tịch thu 170,8 tỷ USD;
#    Ponzi gây thiệt hại hàng tỷ đô cho "thousands of investor-victims".
#  - SEC, Văn phòng Tổng Thanh tra, báo cáo OIG-509 (bản tóm tắt 22 trang đăng ngày 2/9/2009 theo Insurance Journal 3/9/2009): "unusually consistent returns";
#    MARHedge (2001): lỗ không quá 55 điểm cơ bản, chỉ 4 trong 139 tháng liên tiếp; Barron's: lợi nhuận bình quân kép khoảng 15%/năm hơn một thập kỷ;
#    Markopolos (2005) nêu khoảng 30 dấu hiệu cảnh báo, "the numbers really are too good to be true"; 6 khiếu nại thực chất từ 6/1992 đến 12/2008;
#    không lần kiểm tra/điều tra nào xác minh giao dịch của Madoff qua một bên thứ ba độc lập.
#  - Madoff Recovery Initiative (SIPA Trustee), thông cáo 5/7/2018: đã thu hồi 13,26 tỷ USD, khoảng 75% số tiền gốc ước tính 17,5 tỷ USD bị mất trong vụ Ponzi.
#  NAY – Việt Nam (luật, ổn định):
#  - Luật Chứng khoán 2019 (54/2019/QH14), Chương VII (hethongphapluat.com): Điều 100 khoản 1 – lập quỹ và chào bán chứng chỉ quỹ ra công chúng phải đăng ký với UBCKNN;
#    Điều 116 – ngân hàng giám sát lưu ký tài sản quỹ đại chúng, quản lý tách biệt; Điều 117 khoản 1 – ngân hàng giám sát không được là người có liên quan,
#    có quan hệ sở hữu, vay hoặc cho vay với công ty quản lý quỹ.
# Em tự tính: lãi giả định 1,5%/tháng: 200 triệu x 1,5% = 3 triệu/tháng; 12 x 1,5% = 18%/năm (cao hơn cả mức trên 10–17% của Madoff);
#   14 tháng x 3 = 42 triệu; nếu mất gốc thì 200 - 42 = 158 triệu; 300 triệu của ông Tâm đủ trả 3 triệu/tháng cho ông Sơn trong 100 tháng;
#   139 - 4 = 135 tháng không lỗ; 13,26 / 17,5 = 75,8% (khớp "khoảng 75%"); 2008 -> 2018 khoảng 10 năm.
# Ông Sơn "Thể Dục" (64), ông Tâm "Cờ Tướng" (66), bà Lan "Khiêu Vũ" (63), con gái bà Lan là Ngọc "Kế Toán" (36), "Tuấn Cà Vạt" là nhân vật trong truyện;
#   "quỹ" của Tuấn không ứng với công ty hay ứng dụng thật nào; các khoản 200, 300, 150 triệu và lãi 1,5%/tháng là giả định. Mốc truyện không gắn ngày cụ thể.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261221_dp04'
KEY = 'DP2112MD'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
NY = 'ov:New York Manhattan skyline||New York skyline'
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

SON = 'thang'; TAM = 'tu'; LAN = 'me'; NGOC = 'linh'
S = [
 dict(k='noti', ch='Mở đầu', cap=('LÃI THÁNG THỨ 14', 'CHƯA TRỄ MỘT NGÀY'), cols=CR, noti=dict(gio='08:02', ngay='Sáng mùng 5', items=[
        ('Ngân hàng', 'Biến động số dư', '+3.000.000đ – nội dung: "Lãi tháng 14"', G_),
        ('Zalo', 'Tuấn Cà Vạt', '"Quỹ còn 2 suất cuối, bác vào thì báo cháu"', R_)]),
      say=("Nếu có nơi trả lãi cho anh chị đều đặn mỗi tháng, chưa trễ ngày nào, anh chị có dám đưa tiền hưu vào không? "
           "Sáng mùng năm, ông Sơn, sáu mươi tư tuổi, hưu trí ở Gò Vấp, lại nhận ba triệu đồng tiền lãi. "
           "Đó là tháng thứ mười bốn liên tiếp, đúng tám giờ sáng.")),
 D3('cf', (SON, 'dienthoai', 'smile'), (TAM, 'noi', 'smile'), 'SÁNG THỨ NĂM · QUÁN CÀ PHÊ VỈA HÈ', ('"ÔNG TÂM CỜ TƯỚNG,', 'XEM TIN NHẮN NÀY ĐI"'),
    ("Sáng thứ Năm, ở quán cà phê vỉa hè, hội bạn bè hưu trí ngồi đủ. Ông Sơn, cả hội gọi là Sơn Thể Dục, chìa điện thoại: ông Tâm Cờ Tướng ơi, xem tin nhắn này đi. "
     "Hai trăm triệu góp vào quỹ của cậu Tuấn, tháng nào cũng ba triệu, đều như vắt chanh.")),
 dict(k='bignum', short=True, anh=NY, cap=('SAO KÊ CUỐI 11/2008:', 'TỔNG CỘNG 64,8 TỶ ĐÔ'), cols=CR,
      value=64.8, fmt='{:.1f}', unit=' TỶ ĐÔ', top='SỐ KHÁCH HÀNG CỦA MADOFF "ĐƯỢC NỢ" TRÊN SAO KÊ 30/11/2008 · LẦN TRƯỚC',
      sub='Tòa Phá sản Mỹ, quận Nam New York, 1/3/2010 · Gốc thật bị mất ước tính 17,5 tỷ đô (người thu hồi tài sản, 5/7/2018)', col=R_,
      say=("Và đây là con số đắt nhất. Cuối tháng Mười Một năm hai nghìn không trăm lẻ tám, khách hàng của Bernard Madoff ở New York cầm sao kê ghi tổng cộng khoảng sáu mươi tư phẩy tám tỷ đô. "
           "Mười một ngày sau, ông ta bị bắt. Vậy tiền lãi đều đặn của ông Sơn có gì đáng lo?")),
 dict(k='checklist', anh=HCM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Lãi về đúng mùng 5, 14 tháng', V_), ('2. Bản sao kê in màu từ Tuấn', V_), ('3. Câu "chỗ quen, khỏi hợp đồng"', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, tiền lãi về đúng mùng năm, mười bốn tháng liền. "
           "Hai, bản sao kê in màu do chính cậu Tuấn gửi qua Zalo. Ba, câu cậu Tuấn hay nói: chỗ quen cả, khỏi hợp đồng cho mất thời gian.")),
 # ---- Chương 1
 D3('cf', (TAM, 'noi', 'smile'), (LAN, 'noi', 'smile'), 'SÁNG THỨ NĂM · QUÁN CÀ PHÊ VỈA HÈ', ('"TỚ CŨNG ĐỊNH GÓP', 'BA TRĂM TRIỆU TIỀN HƯU"'),
    ("Ông Tâm, sáu mươi sáu tuổi, nhẩm tính rồi gật gù: sổ tiết kiệm ba trăm triệu của tớ sắp đến hạn, thứ Hai này rút ra góp luôn. "
     "Bà Lan, cả hội gọi là Lan Khiêu Vũ, cũng định góp một trăm năm mươi triệu. Bà bảo: lãi tháng nào cũng về, còn sợ gì nữa."), ch='Chương 1 – New York, tháng 12/2008'),
 dict(k='giay', cap=('11/12/2008 BỊ BẮT', '29/6/2009: ÁN 150 NĂM TÙ'), cols=CR, moc=True, giay=dict(
        tieu_de='VỤ MADOFF, NEW YORK', so='Tòa Phá sản Mỹ 1/3/2010 · Bộ Tư pháp Mỹ, thông cáo 29/6/2009 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Bị bắt', '11/12/2008'), ('Nhận 11 tội danh', '12/3/2009'), ('Bản án, ngày 29/6/2009', '150 NĂM TÙ')]),
      say=("Ngày mười một tháng Mười Hai năm hai nghìn không trăm lẻ tám, Madoff bị đặc vụ liên bang Mỹ bắt. Tháng Ba năm sau, ông ta nhận cả mười một tội danh. "
           "Ngày hai mươi chín tháng Sáu năm hai nghìn không trăm lẻ chín, theo Bộ Tư pháp Mỹ, tòa tuyên án một trăm năm mươi năm tù. "
           "Đó là một mô hình Ponzi, tức lấy tiền người vào sau trả lãi cho người vào trước, gây thiệt hại cho hàng nghìn nhà đầu tư.")),
 dict(k='giay', cap=('LÃI MADOFF HỨA:', '10 ĐẾN 17% MỖI NĂM, RẤT ĐỀU'), cols=CR, moc=True, giay=dict(
        tieu_de='LỢI NHUẬN "ĐỀU MỘT CÁCH LẠ THƯỜNG"', so='Tòa Phá sản Mỹ 1/3/2010 · SEC, báo cáo Tổng Thanh tra OIG-509 (2/9/2009) · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Lợi nhuận năm được hứa', '10 ĐẾN 17%'), ('Báo Barron\'s, bình quân hơn 10 năm', 'KHOẢNG 15% MỖI NĂM'), ('Tháng lỗ, theo MARHedge 2001', '4 TRONG 139 THÁNG')]),
      say=("Madoff hứa gì với khách? Theo tòa phá sản, ông ta chọn giao dịch để bảo đảm lợi nhuận đều đặn, từ mười đến mười bảy phần trăm mỗi năm. "
           "Báo cáo của Tổng Thanh tra Ủy ban Chứng khoán và Giao dịch Mỹ còn dẫn một tạp chí năm hai nghìn không trăm lẻ một. Tạp chí ấy đếm được chỉ bốn tháng lỗ trong một trăm ba mươi chín tháng liên tiếp.")),
 dict(k='bars', anh=NY, cap=('139 THÁNG LIÊN TIẾP', 'CHỈ 4 THÁNG LỖ'), cols=CR, moc=True,
      top='THÁNG LỖ VÀ THÁNG KHÔNG LỖ CỦA MADOFF · MARHEDGE 2001, THEO BÁO CÁO SEC OIG-509 · LẦN TRƯỚC',
      bars=[('Tháng không lỗ', 135, G_, '135 tháng'), ('Tháng lỗ', 4, R_, '4 tháng, mỗi lần dưới 1%')],
      say=("Điều này nghĩa là gì với túi tiền anh chị? Hơn mười một năm mà chỉ bốn tháng lỗ, mỗi lần lỗ chưa tới một phần trăm. "
           "Trong khi thị trường thật thì có năm lên, có năm xuống. Một đường lợi nhuận phẳng lì như thế không phải điều tốt, mà là điều lạ.")),
 D3('cf', (SON, 'noi', 'worried'), (NGOC, 'noi', 'worried'), 'SÁNG THỨ NĂM · QUÁN CÀ PHÊ VỈA HÈ', ('"MƯỜI BỐN THÁNG CHƯA TRỄ,', 'LỪA THÌ LỪA AI HẢ CHÁU?"'),
    ("Đúng lúc ấy, Ngọc, ba mươi sáu tuổi, con gái bà Lan, đến đón mẹ. Ngọc làm kế toán, cả hội quen gọi là Ngọc Kế Toán. "
     "Nghe chuyện, Ngọc hỏi: tiền của các bác đang nằm ở ngân hàng nào ạ? "
     "Ông Sơn phật ý: mười bốn tháng chưa trễ ngày nào, lừa thì lừa ai hả cháu?")),
 D3('pk', (LAN, 'dienthoai', 'smile'), (NGOC, 'noi', 'worried'), 'TỐI THỨ NĂM · NHÀ BÀ LAN', ('"CẬU TUẤN GIỮ HỘ,', 'SAO KÊ ĐÂY CON XEM"'),
    ("Tối thứ Năm, bà Lan mở Zalo khoe bản sao kê in màu cậu Tuấn gửi, có logo, có con dấu đỏ. "
     "Ngọc hỏi: tiền nằm ở tài khoản ai hả mẹ? Bà Lan bảo: cậu Tuấn giữ hộ cả hội, chỗ quen cả mà con.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Vì sao không ai phát hiện sớm', cap=('6 KHIẾU NẠI TỪ 1992', 'KHÔNG AI KIỂM BÊN THỨ BA'), cols=CR, moc=True, giay=dict(
        tieu_de='SEC VÀ VỤ MADOFF', so='SEC, báo cáo Tổng Thanh tra OIG-509, bản tóm tắt đăng 2/9/2009 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Khiếu nại thực chất, 6/1992 đến 12/2008', '6 LẦN'), ('Dấu hiệu cảnh báo trong thư năm 2005', 'KHOẢNG 30'), ('Kiểm qua bên thứ ba độc lập', 'CHƯA LẦN NÀO')]),
      say=("Vì sao không ai phát hiện sớm? Báo cáo của Tổng Thanh tra cho biết, từ năm một nghìn chín trăm chín mươi hai đến khi Madoff bị bắt, cơ quan này nhận sáu khiếu nại thực chất. "
           "Năm hai nghìn không trăm lẻ năm, chuyên gia tài chính Harry Markopolos chỉ ra khoảng ba mươi dấu hiệu cảnh báo. "
           "Nhưng chưa lần kiểm tra nào xác minh giao dịch của Madoff qua một bên thứ ba độc lập.")),
 dict(k='giay', cap=('GỐC THẬT BỊ MẤT', 'KHOẢNG 17,5 TỶ ĐÔ'), cols=CR, moc=True, giay=dict(
        tieu_de='TRÊN GIẤY VÀ TIỀN THẬT', so='Tòa Phá sản Mỹ 1/3/2010 · Madoff Recovery Initiative, thông cáo 5/7/2018 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Sao kê ghi, ngày 30/11/2008', '64,8 TỶ ĐÔ'), ('Tiền gốc bị mất, ước tính', '17,5 TỶ ĐÔ'), ('Thu hồi được đến 7/2018', '13,26 TỶ ĐÔ, KHOẢNG 75%')]),
      say=("Trên sao kê là sáu mươi tư phẩy tám tỷ đô, phần lớn là tiền lãi chỉ có trên giấy. Còn tiền gốc thật nhà đầu tư bỏ vào và bị mất là khoảng mười bảy phẩy năm tỷ đô. Đó là ước tính của người được tòa chỉ định thu hồi tài sản. "
           "Gần mười năm sau vụ bắt, họ mới thu hồi được khoảng bảy mươi lăm phần trăm số gốc ấy.")),
 D3('nh', (TAM, 'noi', 'worried'), (LAN, 'noi', 'worried'), 'SÁNG THỨ HAI · QUẦY GIAO DỊCH', ('"BÁC CHUYỂN CHO CÁ NHÂN', 'HAY CHO CÔNG TY Ạ?"'),
    ("Sáng thứ Hai, ông Tâm ra ngân hàng tất toán sổ ba trăm triệu, bà Lan đi cùng. Cô nhân viên hỏi: bác chuyển tiền cho cá nhân hay cho công ty ạ? "
     "Ông Tâm đáp: cho cậu Tuấn, người quen. Cô nhân viên ngập ngừng, khuyên bác hỏi kỹ giấy tờ trước khi chuyển."), nv=True),
 D3('nh', (LAN, 'noi', 'worried'), (TAM, 'noi', 'worried'), 'SÁNG THỨ HAI · SẢNH NGÂN HÀNG', ('"CON NGỌC DẶN', 'ĐỢI NÓ NỬA TIẾNG"'),
    ("Ngồi ở sảnh, điện thoại bà Lan rung. Ngọc gọi: mẹ bảo bác Tâm khoan chuyển, con hẹn được anh Huy rồi. "
     "Ông Tâm cầm phiếu chuyển tiền, thở dài: thôi, đợi con bé nửa tiếng thì đợi.")),
 dict(k='call', cap=('"TIỀN CÁC BÁC NẰM', 'Ở NGÂN HÀNG NÀO?"'), cols=CC, moc=True, call=dict(ten='Ngọc', phu='Đang gọi', mau=G_, loi=[
        'Các bác em góp tiền vào quỹ trả lãi tháng', 'Mười bốn tháng chưa trễ, không có hợp đồng', 'Trưa nay em đưa các bác qua được không anh']),
      say=("Ngọc gọi cho em: các bác góp tiền vào một quỹ trả lãi hằng tháng, mười bốn tháng chưa trễ, nhưng không có hợp đồng. "
           "Em hẹn mọi người mười một giờ trưa, mang theo bản sao kê.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (SON, 'noi', 'worried'), 'TRƯA THỨ HAI · VĂN PHÒNG', ('"LÃI VỀ ĐỀU THẾ,', 'SAO GỌI LÀ ĐÁNG NGỜ?"'),
    ("Trưa thứ Hai, ông Sơn đi cùng ông Tâm, bà Lan và Ngọc đến văn phòng em. Ông Sơn hỏi thẳng: lãi về đều thế, sao lại gọi là đáng ngờ? "
     "Em xin ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (SON, 'noi', 'worried'), 'CHI TIẾT 1 · LÃI VỀ ĐÚNG MÙNG 5', ('CHI TIẾT 1: 1,5% MỖI THÁNG', 'TỨC 18% MỖI NĂM'),
    ("Chi tiết một, tiền lãi về đúng mùng năm suốt mười bốn tháng. Ba triệu trên hai trăm triệu là một phẩy năm phần trăm mỗi tháng, tức mười tám phần trăm mỗi năm. "
     "Con số ấy còn cao hơn mức trên của Madoff, mà lại đều hơn. Tiền làm ăn thật thì có tháng lời, có tháng lỗ."), nguoc=True),
 dict(k='giay', cap=('300 TRIỆU CỦA ÔNG TÂM', 'ĐỦ TRẢ LÃI ÔNG SƠN 100 THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='TIỀN NGƯỜI SAU TRẢ LÃI NGƯỜI TRƯỚC (GIẢ ĐỊNH)', so='Số tiền và lãi 1,5% mỗi tháng là giả định trong truyện', dau='EM TÍNH', dieu=[
        ('Lãi ông Sơn nhận mỗi tháng', '3 TRIỆU'), ('Tiền ông Tâm định góp', '300 TRIỆU'), ('Đủ trả lãi cho ông Sơn trong', '100 THÁNG')]),
      say=("Em tự tính. Ba trăm triệu ông Tâm định góp, nếu đem trả lãi cho ông Sơn, đủ trả ba triệu mỗi tháng trong một trăm tháng. "
           "Mô hình Ponzi sống được chừng nào còn người mới góp vào. Lãi về đều không chứng minh được tiền đang sinh lời.")),
 D3('vp', ('huy', 'chitay', 'smile'), (LAN, 'noi', 'worried'), 'CHI TIẾT 2 · BẢN SAO KÊ IN MÀU', ('CHI TIẾT 2: NGƯỜI GIỮ TIỀN', 'TỰ IN SAO KÊ'),
    ("Chi tiết hai là bản sao kê in màu. Ai in nó? Người in chính là người đang giữ tiền. Madoff cũng thế, công ty của ông ta tự giữ tiền và tự gửi sao kê cho khách. "
     "Không có ai đứng ngoài đối chiếu, nên sáu mươi tư phẩy tám tỷ đô trên giấy cứ thế đẹp lên từng tháng."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), (TAM, 'noi', 'worried'), 'CHI TIẾT 3 · "CHỖ QUEN, KHỎI HỢP ĐỒNG"', ('CHI TIẾT 3: KHÔNG GIẤY PHÉP,', 'KHÔNG NGÂN HÀNG GIÁM SÁT'),
    ("Chi tiết ba, câu chỗ quen cả, khỏi hợp đồng. Ở mình, một quỹ đầu tư chứng khoán chào bán ra công chúng phải theo Luật Chứng khoán năm hai nghìn không trăm mười chín. "
     "Luật ấy có hai lớp khóa mà quỹ của cậu Tuấn không có lớp nào.")),
 dict(k='giay', cap=('LUẬT CHỨNG KHOÁN 2019:', 'TIỀN QUỸ DO NGÂN HÀNG GIỮ'), cols=CC, moc=True, giay=dict(
        tieu_de='QUỸ ĐẦU TƯ CHỨNG KHOÁN ĐẠI CHÚNG Ở VIỆT NAM', so='Luật Chứng khoán 2019 (54/2019/QH14), Điều 100, 116, 117', dau='TIN THẬT', dieu=[
        ('Chào bán chứng chỉ quỹ ra công chúng', 'PHẢI ĐĂNG KÝ VỚI UBCKNN'), ('Tài sản của quỹ', 'NGÂN HÀNG GIÁM SÁT GIỮ'), ('Ngân hàng giám sát và công ty quỹ', 'KHÔNG ĐƯỢC CÓ LIÊN QUAN')]),
      say=("Lớp khóa thứ nhất, quỹ chào bán ra công chúng phải đăng ký với Ủy ban Chứng khoán Nhà nước. "
           "Lớp khóa thứ hai, tài sản của quỹ do một ngân hàng giám sát lưu ký, quản lý tách biệt, và ngân hàng ấy không được là người có liên quan với công ty quản lý quỹ. "
           "Tức là người quản lý tiền không tự giữ tiền.")),
 D3('vp', ('huy', 'chitay', 'smile'), (SON, 'noi', 'worried'), 'TRẢ LỜI CÂU HỎI CỦA ÔNG SƠN', ('EM KHÔNG KẾT LUẬN THAY AI', 'NHƯNG BA DẤU HIỆU ĐỀU CÓ'),
    ("Em trả lời thẳng câu của ông Sơn. Em không có đủ giấy tờ để kết luận quỹ của cậu Tuấn là gì. "
     "Nhưng ba dấu hiệu của vụ Madoff đều có mặt: lãi quá đều, người giữ tiền tự in sao kê, và không ai đứng ngoài giám sát. "
     "Ông Sơn im lặng rất lâu.")),
 dict(k='giay', cap=('NẾU GỐC KHÔNG VỀ:', 'ÔNG SƠN MẤT KHOẢNG 158 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='KHOẢN GÓP CỦA ÔNG SƠN (GIẢ ĐỊNH)', so='Số tiền trong truyện là giả định', dau='EM TÍNH', dieu=[
        ('Tiền gốc đã góp', '200 TRIỆU'), ('Lãi đã nhận, 14 tháng', '42 TRIỆU'), ('Nếu không lấy lại được gốc', 'MẤT KHOẢNG 158 TRIỆU')]),
      say=("Em tự tính. Ông Sơn góp hai trăm triệu, mười bốn tháng nhận được bốn mươi hai triệu. Nếu gốc không về, ông mất khoảng một trăm năm mươi tám triệu. "
           "Mà bốn mươi hai triệu ấy, rất có thể chỉ là tiền của chính ông và của người góp sau trả ngược lại.")),
 # ---- Chương 4
 dict(k='checklist', ch='Chương 4 – Bài học trước khi góp tiền', anh=HCM, cap=('4 BÀI HỌC', 'TỪ VỤ MADOFF'), cols=CC, moc=True,
      items=[('Lãi quá đều là dấu hiệu lạ', V_), ('Tiền ở nơi lưu ký độc lập', V_), ('Tra giấy phép trước khi góp', V_), ('Sao kê đẹp chưa phải là tiền', V_)],
      say=("Có bốn bài học em rút ra từ vụ Madoff. Một, lợi nhuận quá đều, tháng nào cũng như tháng nào, là dấu hiệu lạ chứ không phải dấu hiệu tốt. "
           "Hai, tiền phải nằm ở một nơi lưu ký độc lập, không nằm trong tay người quản lý. "
           "Ba, tra giấy phép trên trang của Ủy ban Chứng khoán Nhà nước trước khi góp. Bốn, sao kê đẹp chưa phải là tiền, rút được mới là tiền.")),
 dict(k='cards', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO 300 TRIỆU CỦA ÔNG TÂM'), cols=CC, moc=True,
      cards=[('CHUYỂN CHO TUẤN', 'Lãi 1,5% mỗi tháng', 'Không phép, không hợp đồng'), ('HỎI GIẤY TỜ TRƯỚC', 'Xin giấy phép, hợp đồng', 'Chậm vài hôm'),
             ('GỬI LẠI SỔ', 'Tiền ở ngân hàng', 'Lãi thấp hơn')],
      say=("Ông Tâm có ba con đường, em không chọn thay. Một, chuyển cho cậu Tuấn, lãi một phẩy năm phần trăm mỗi tháng, không giấy phép, không hợp đồng. "
           "Hai, hỏi giấy tờ trước, chậm vài hôm. Ba, gửi lại sổ ở ngân hàng, lãi thấp hơn.")),
 dict(k='chat', cap=('"CHÁU GỬI GIẤY PHÉP', 'CHO BÁC XEM ĐƯỢC KHÔNG?"'), cols=CC, moc=True, chat=dict(ten='Tuấn Cà Vạt', tv='Hoạt động 3 giờ trước', gio='14:30', mau=G_, msgs=[
        ('me', 'Cháu gửi bác giấy phép của quỹ với tên ngân hàng giữ tiền nhé'),
        ('Tuấn Cà Vạt', 'Chỗ quen cả bác ơi, giấy tờ rườm rà lắm'),
        ('me', 'Không có giấy thì bác chưa chuyển')]),
      say=("Chiều đó, ông Tâm nhắn cậu Tuấn xin giấy phép của quỹ và tên ngân hàng giữ tiền. Cậu Tuấn trả lời: chỗ quen cả bác ơi, giấy tờ rườm rà lắm. "
           "Ông Tâm nhắn lại: không có giấy thì bác chưa chuyển.")),
 dict(k='noti', cap=('MÙNG 5 THÁNG SAU:', 'LÃI THÁNG 15 KHÔNG VỀ'), cols=CR, moc=True, noti=dict(gio='17:45', ngay='Mùng 5 tháng sau', items=[
        ('Zalo', 'Tuấn Cà Vạt', '"Hệ thống bảo trì, lãi tháng này về chậm vài hôm ạ"', R_),
        ('Zalo', 'Hội cà phê sáng', 'Ông Sơn: "Các ông có ai nhận được chưa?"', V_)]),
      say=("Mùng năm tháng sau, đến chiều, tiền lãi tháng thứ mười lăm của ông Sơn vẫn không về. "
           "Cậu Tuấn nhắn: hệ thống bảo trì, lãi về chậm vài hôm. Ông Sơn hỏi trong nhóm, chưa ai nhận được.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'KHOẢN ĐANG TRẢ LÃI ĐỀU'), cols=CC, moc=True,
      items=[('A. Giấy phép, ngân hàng giữ tiền', G_), ('B. Có hợp đồng, chưa tra phép', V_), ('C. Chỉ có sao kê người nhận gửi', R_)],
      say=("Đây là phép thử cho nhà mình. Lấy khoản tiền đang trả lãi đều cho anh chị hoặc bố mẹ, hỏi ba câu. "
           "A, có giấy phép và có ngân hàng độc lập giữ tiền. B, có hợp đồng nhưng chưa tra giấy phép. C, chỉ có sao kê do chính người nhận tiền gửi.")),
 D3('pk', (LAN, 'noi', 'relief'), (NGOC, 'noi', 'smile'), 'KẾT · TỐI MÙNG 5 · NHÀ BÀ LAN', ('MỘT TRĂM NĂM MƯƠI TRIỆU', 'VẪN NẰM TRONG SỔ'),
    ("Tối hôm ấy, bà Lan lấy cuốn sổ một trăm năm mươi triệu ra, đặt lên bàn, vuốt mãi bìa sổ. Bà gọi cho ông Sơn, rủ sáng mai cả hội cùng đi hỏi luật sư. "
     "Ngọc đặt lại tên nhóm Zalo của hội: tiền thật, giấy thật."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'KHOẢN ĐANG TRẢ LÃI ĐỀU'), cols=CC,
      say=("Khoản tiền đang trả lãi đều cho nhà anh chị thuộc loại nào? A, có giấy phép và ngân hàng độc lập giữ tiền. "
           "B, có hợp đồng nhưng chưa tra giấy phép. Hay C, chỉ có sao kê do người nhận tiền gửi? Nếu là C, anh chị sẽ hỏi họ câu gì đầu tiên?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Madoff: Sao Kê 64,8 Tỷ Đô, Gốc Mất 17,5 Tỷ – Lãi Đều Có Ổn?'
MT = ("Vụ Madoff (lộ ngày 11/12/2008): cuối tháng 11/2008, sao kê khách hàng của Bernard Madoff ghi tổng cộng khoảng 64,8 tỷ đô; tiền gốc thật bị mất ước tính khoảng 17,5 tỷ đô. "
      "Ông Sơn, 64 tuổi, hưu trí ở Gò Vấp, góp tiền vào một \"quỹ\" trả lãi đều mỗi tháng suốt 14 tháng; hội bạn bè hưu trí của ông định góp thêm tiền hưu. "
      "Tiền lãi về đúng ngày, một bản sao kê in màu và một câu \"chỗ quen, khỏi hợp đồng\": Huy Nguyễn ghép ba chi tiết với vụ Madoff, đối chiếu Luật Chứng khoán 2019, rút 4 bài học và một phép thử 5 phút. "
      "\"Quỹ\" trong truyện không ứng với công ty hay ứng dụng thật nào; các khoản tiền và lãi 1,5% mỗi tháng là ví dụ giả định. Video không gợi ý mua bán.\n\n"
      "Nguồn số liệu:\n"
      "• Tòa Phá sản Mỹ, quận Nam New York, quyết định ngày 1/3/2010 (vụ thanh lý BLMIS): Madoff bị bắt ngày 11/12/2008; sao kê ngày 30/11/2008 ghi khoảng 73,1 tỷ đô, trừ tài khoản âm còn 64,8 tỷ đô khách hàng \"được nợ\" trên giấy; "
      "lợi nhuận hứa hẹn đều đặn 10–17% mỗi năm\n"
      "• Bộ Tư pháp Mỹ (Văn phòng Công tố quận Nam New York), thông cáo 29/6/2009: án 150 năm tù, 11 tội danh, nhận tội ngày 12/3/2009, mô hình Ponzi gây thiệt hại cho hàng nghìn nhà đầu tư\n"
      "• SEC, báo cáo Tổng Thanh tra OIG-509 (bản tóm tắt đăng ngày 2/9/2009): lợi nhuận \"đều một cách lạ thường\"; MARHedge 2001: chỉ 4 tháng lỗ trong 139 tháng liên tiếp, mỗi lần không quá 0,55%; "
      "Barron's: bình quân khoảng 15% mỗi năm hơn 10 năm; 6 khiếu nại thực chất từ 6/1992 đến 12/2008; thư năm 2005 của Harry Markopolos nêu khoảng 30 dấu hiệu cảnh báo; chưa lần nào xác minh giao dịch qua bên thứ ba độc lập\n"
      "• Madoff Recovery Initiative (người được tòa chỉ định thu hồi tài sản), thông cáo 5/7/2018: thu hồi 13,26 tỷ đô, khoảng 75% số gốc ước tính 17,5 tỷ đô bị mất\n"
      "• Luật Chứng khoán 2019 (54/2019/QH14): Điều 100 – chào bán chứng chỉ quỹ ra công chúng phải đăng ký với Ủy ban Chứng khoán Nhà nước; Điều 116 – ngân hàng giám sát lưu ký, quản lý tách biệt tài sản quỹ đại chúng; "
      "Điều 117 – ngân hàng giám sát không được là người có liên quan với công ty quản lý quỹ\n"
      "• Em tự tính (số giả định trong truyện): 3 triệu ÷ 200 triệu = 1,5% mỗi tháng ≈ 18% mỗi năm; 14 × 3 = 42 triệu; 200 − 42 = 158 triệu; 300 ÷ 3 = 100 tháng; 139 − 4 = 135 tháng không lỗ. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Lãi suất, tỷ giá, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Bài học tiền bạc', ngay='', gio_goi_y='', gio='', nhac='lofi', can_duyet='Kho dự phòng – tải riêng tư, chưa hẹn',
    du_phong='KHO DỰ PHÒNG (không hẹn giờ). Trước khi đăng kiểm lại: Luật Chứng khoán 2019 Điều 100, 116, 117 còn hiệu lực, chưa bị sửa (cảnh luật ở chương 3); số thu hồi 13,26 tỷ là mốc 7/2018',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Madoff', 'vụ Madoff', 'mô hình Ponzi', 'lừa đảo đầu tư', 'lãi suất cao bất thường', 'quỹ trả lãi hằng tháng', 'ngân hàng giám sát', 'Luật Chứng khoán 2019', 'bài học tiền bạc', 'chứng khoán Huy Nguyễn'],
    bia_hook=['LÃI VỀ ĐỀU', '14 THÁNG???'], badge='CHỈ 4 THÁNG LỖ', bia_anh=NY,
    bia_hook_b=['TIỀN HƯU', 'GÓP VÀO QUỸ'], badge_b='CHỖ QUEN, KHỎI GIẤY',
    bia_hook_c=['150 NĂM TÙ', 'VÌ LÃI ĐỀU'], badge_c='NEW YORK, 12/2008',
    reel_hook='SAO KÊ GHI 64,8 TỶ ĐÔ|GỐC THẬT MẤT 17,5 TỶ???',
    fb_post=("Cuối tháng 11/2008, sao kê khách hàng của Madoff ghi khoảng 64,8 tỷ đô. Mười một ngày sau ông ta bị bắt; tiền gốc thật bị mất ước tính khoảng 17,5 tỷ đô.\n"
             "👉 Chỉ 4 tháng lỗ trong 139 tháng liên tiếp – đều đến mức lạ thường (báo cáo SEC 2009)\n👉 Lãi về đúng ngày, bản sao kê in màu, câu \"chỗ quen, khỏi hợp đồng\" – khoản trả lãi đều của nhà mình thì sao?\n"
             "Ba chi tiết, Luật Chứng khoán 2019, 4 bài học và một phép thử 5 phút.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Kho dự phòng: VỤ MADOFF 2008, SAO KÊ 64,8 TỶ ĐÔ, GỐC MẤT 17,5 TỶ VÀ QUỸ TRẢ LÃI ĐỀU (21/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ntp = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ntp, len(S)))
    from collections import defaultdict
    bc = defaultdict(int)
    for c in S:
        if c['k'] == '3d': bc[c['set']] += len(c['say'].split())
    print('bối cảnh 3D:', {k: '%.1f%%' % (100 * v / t3) for k, v in bc.items()}, '| số bối cảnh', len(bc))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
