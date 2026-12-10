# -*- coding: utf-8 -*-
# NV1 10/12/2026 22:03 – VIDEO DÀI kênh chính "Sân bay 25 triệu khách: 34 hãng ngoại hẹn từ cuối 2027?" (KEY CH1512LT, đăng 15/12/2026 12:00)
# Nguồn (mở trang gốc 10/12/2026):
#  VnExpress 2/12/2026: 3 hãng nội đề xuất lùi; kế hoạch từ 24/12; ORAT thông lệ 6-12 tháng, Long Thành khoảng 3 tháng; GĐ1 25 triệu khách + 1,2 triệu tấn/năm; khảo sát khách sẵn lòng chọn LT 12/2026-6/2027 "rất thấp"; ACV đề xuất 2027-2028.
#  Người Quan Sát 2/12/2026: Phó Thủ tướng Thường trực: khối lượng gần 90%, 4 gói thầu đường găng chậm (nhà ga hành khách, hạ tầng nội cảng, thiết bị nhà ga hàng hóa 1, nhà xe); 34 hãng quốc tế được lấy ý kiến: 24 từ lịch bay mùa đông 2027, 10 từ hè 2028 hoặc muộn hơn; tổng vốn khoảng 336.600 tỷ (không dùng trên màn).
#  Dân Việt 3/12/2026: nhà ga hành khách, nhà ga hàng hóa số 1, nhà để xe, hệ thống quản lý sân bay đến 6/2027 mới hoàn thành hoặc chạy thử.
#  Dân trí 9/12/2026: lộ trình ACV đề xuất (Cục HK đánh giá phù hợp): đến 27/3/2027 hãng muốn chuyển; đến 29/10/2027 bay đường dài + hàng hóa quốc tế; đến 25/3/2028 phần lớn quốc tế còn lại, TSN chủ yếu nội địa; Thứ trưởng: Thủ Thiêm - sân bay 30-40 phút sau khi mở rộng cao tốc.
#  Báo Đấu thầu 10/12/2026: ACV đề xuất đường bay nội địa tại Long Thành khai thác từ lịch bay mùa đông 2027-2028, mới là kiến nghị, chờ cấp có thẩm quyền.
#  Báo Văn hóa 19/11/2026: lý do 24 hãng quốc tế muốn cuối 2027 (chuẩn bị 6-12 tháng; logistics cần khoảng 12 tháng; khách sạn quá cảnh, trục giao thông); 55 kịch bản thử, khoảng 3 tháng.
#  CafeF 24/11/2026: mốc 0h 24/12; giai đoạn đầu 20-30 chuyến/ngày; (số 940 của CafeF không dẫn nguồn -> dùng VnEconomy 10/2/2026, Cảng TSN: dự kiến khoảng 940 chuyến/ngày); VCCI 23/11: Tết 30-40 chuyến/ngày; ANTĐ 19/11: Bộ XD báo cáo 34 hãng; ch-aviation: Istanbul dời 3 lần; Mùng 1 Tết Đinh Mùi thứ Bảy 6/2/2027; lịch bay mùa đông kết thúc 27/3/2027; xe buýt dự kiến 60-80 phút; Long Thành cách TSN khoảng 40-43 km.
#  CafeF 9/12/2025: Thủ tướng đặt mục tiêu khai thác thương mại "đầu năm 2026".
#  Dân trí (fica) 7/11/2020 (ngày theo đường dẫn bài): VARS – đất Long Thành 2018: 8-15 triệu/m2; cuối 2019: 15-30 triệu/m2 (gấp đôi).
#  Euronews 6/4/2019: sân bay mới Istanbul khai trương chính thức gần 6 tháng trước, dưới 20 chuyến/ngày; chuyển gần hết trong hơn 24 giờ; 2 sân bay cách khoảng 30 km; chuyến khách thương mại cuối rời Atatürk 6/4/2019.
# Em tự tính: 24 + 10 = 34 hãng -> không hãng nào chọn chuyển ngay; trả góp giả định 400 triệu, 5 năm, lãi giả định 12%/năm -> khoảng 8,9 triệu/tháng (gọi "khoảng 9 triệu"); 12 tháng x 9 triệu = 108 triệu.
# Thuận, Diệp, ông Sáu là nhân vật hư cấu (chỉ ghi trong MT); kế hoạch vay đổi xe là VÍ DỤ GIẢ ĐỊNH.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261210_2203'
KEY = 'CH1512LT'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('MỐC TỪNG DỰ KIẾN 24/12', 'NAY ĐỀ XUẤT LÙI'), cols=CC, noti=dict(gio='09:40', ngay='Thứ Tư 2/12', items=[
        ('Tin tức', 'Tóm tắt theo VnExpress · 2/12/2026', 'Ba hãng bay nội đề xuất lùi khai thác thương mại ở sân bay Long Thành', R_),
        ('Tin tức', 'Tóm tắt theo VnExpress · 2/12/2026', 'Chủ đầu tư đề xuất khai thác trong giai đoạn 2027-2028', V_)]),
      say=("Tết này nhà anh chị định bay từ sân bay nào? "
           "Sân bay Long Thành giai đoạn một thiết kế cho hai mươi lăm triệu khách mỗi năm. Mốc khai thác thương mại, tức là bán vé, chở khách thật, từng dự kiến là ngày hai mươi tư tháng mười hai. "
           "Nay chính chủ đầu tư cũng đề xuất lùi.")),
 dict(k='chat', cap=('"SÂN BAY SẮP MỞ', 'ĐẤT NHÀ MÌNH CÓ LÊN KHÔNG?"'), cols=CC, chat=dict(ten='Bố (ông Sáu)', tv='Đang hoạt động', gio='09:45', mau=V_, msgs=[
        ('Bố (ông Sáu)', 'Sân bay sắp mở rồi'),
        ('Bố (ông Sáu)', 'Đất nhà mình có lên không con?')]),
      say=("Sáng thứ Tư hai tháng mười hai, tin ba hãng bay nội đề xuất lùi vừa ra thì bố anh Thuận nhắn: sân bay sắp mở, đất nhà mình có lên không con?")),
 dict(k='bignum', short=True, anh=HCM, cap=('34 HÃNG QUỐC TẾ ĐƯỢC HỎI', 'SỚM NHẤT: CUỐI 2027'), cols=CR,
      value=34, fmt='{:,.0f}', unit=' HÃNG', top='HÃNG BAY QUỐC TẾ ĐƯỢC LẤY Ý KIẾN VỀ VIỆC CHUYỂN SANG LONG THÀNH',
      sub='Bộ Xây dựng báo cáo Chính phủ, theo An ninh Thủ đô 19/11/2026', col=R_,
      say=("Thuận lục lại tin ngày mười chín tháng mười một anh từng lướt qua. Báo cáo gửi Chính phủ ghi: ba mươi tư hãng bay quốc tế được hỏi ý kiến. "
           "Sớm nhất cũng là cuối năm hai nghìn không trăm hai mươi bảy.")),
 dict(k='noti', cap=('24 HÃNG: TỪ CUỐI THÁNG 10/2027', '10 HÃNG: TỪ HÈ 2028 TRỞ ĐI'), cols=CR, moc=True, noti=dict(gio='15:10', ngay='Thứ Năm 19/11', items=[
        ('Tin tức', 'Tóm tắt theo Báo Văn hóa · 19/11/2026', '24 hãng quốc tế dự kiến chuyển từ lịch bay mùa đông 2027', R_),
        ('Tin tức', 'Tóm tắt theo Báo Văn hóa · 19/11/2026', '10 hãng khác từ mùa hè 2028 hoặc muộn hơn', V_)]),
      say=("Hai mươi tư hãng hẹn từ lịch bay mùa đông năm sau, tức là bắt đầu từ cuối tháng mười. Mười hãng còn lại hẹn từ mùa hè năm hai nghìn không trăm hai mươi tám hoặc muộn hơn. "
           "Vì sao? Cuối phim em gửi anh chị một phép thử năm phút, soi xem kế hoạch tiền nhà mình có đang treo vào một ngày dự kiến không.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'worried'), 'SÁNG THỨ TƯ · PHÒNG TRỌ Ở TP.HCM', ('VAY ĐỔI XE ĐỂ CHẠY TẾT', 'NHƯNG HÃNG BAY XIN LÙI'),
    ("Em, Huy Nguyễn, kể chuyện anh Thuận. Thuận ba mươi chín tuổi, chạy xe công nghệ ở Thành phố Hồ Chí Minh, quê ở Long Thành. "
     "Vợ anh, chị Diệp, bán quần áo. Bố anh, ông Sáu, giữ một mảnh đất ở quê. "
     "Một tuần trước, Thuận đã lên sẵn kế hoạch vay tiền đổi xe, chỉ chờ sân bay mở.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Con số "gần 90%"', V_), ('2. Chuyện năm 2019 của ông Sáu', V_), ('3. Câu hỏi vé Tết của chị Diệp', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, con số gần chín mươi phần trăm Thuận đọc được. "
           "Hai, chuyện năm hai nghìn không trăm mười chín của ông Sáu. Ba, câu chị Diệp hỏi về vé máy bay Tết.")),
 # ---- Chương 1
 dict(k='noti', ch='Chương 1 – Kế hoạch treo vào một ngày', cap=('MỐC DỰ KIẾN', '0 GIỜ NGÀY 24/12'), cols=CC, moc=True, noti=dict(gio='20:35', ngay='Thứ Ba 24/11', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 24/11/2026', 'Sân bay Long Thành dự kiến khai thác thương mại từ 0h ngày 24/12', G_),
        ('Tin tức', 'Tóm tắt theo CafeF · 24/11/2026', 'Xe buýt vào sân bay dự kiến mất 60 đến 80 phút tùy tuyến', V_)]),
      say=("Quay lại tối thứ Ba hai mươi tư tháng mười một. Thuận đọc tin: Long Thành dự kiến khai thác thương mại từ ngày hai mươi tư tháng mười hai. "
           "Sân bay cách Tân Sơn Nhất khoảng bốn mươi cây số. Thuận nghĩ ngay: cuốc xe ra sân bay mới sẽ dài hơn hẳn.")),
 dict(k='giay', cap=('VAY 400 TRIỆU ĐỔI XE 7 CHỖ', 'TRẢ GÓP KHOẢNG 9 TRIỆU MỖI THÁNG'), cols=CR, moc=True, giay=dict(
        tieu_de='KẾ HOẠCH ĐỔI XE CỦA THUẬN (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · vay 5 năm', dau='VÍ DỤ', dieu=[
        ('Khoản vay đổi xe 7 chỗ', '400 TRIỆU'), ('Trả cả gốc lẫn lãi', 'KHOẢNG 9 TRIỆU MỖI THÁNG'), ('Thời hạn vay', '5 NĂM'), ('Trông vào', 'CUỐC XE SÂN BAY MỚI')]),
      say=("Em giả định kế hoạch của Thuận thế này. Vay bốn trăm triệu đổi sang xe bảy chỗ, trả cả gốc lẫn lãi khoảng chín triệu mỗi tháng. "
           "Khoản trả góp ấy trông vào cuốc xe ra sân bay mới, nhất là dịp Tết.")),
 D3('pk', ('trang', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'TỐI THỨ BA · PHÒNG TRỌ', ('"TẾT NÀY BAY RA THĂM NGOẠI', 'ĐẶT VÉ Ở SÂN BAY NÀO?"'),
    ("Diệp nghe chồng tính xong thì hỏi một câu khác hẳn: Tết này cả nhà bay ra Hà Nội thăm ngoại, vé đặt ở sân bay nào hả anh? "
     "Thuận cười: sân bay mới chứ còn đâu."), nguoc=True),
 # ---- Chương 2
 dict(k='noti', ch='Chương 2 – Gần 90%', cap=('KHỐI LƯỢNG ĐÃ LÀM', 'GẦN 90%'), cols=CC, moc=True, noti=dict(gio='12:10', ngay='Thứ Tư 2/12', items=[
        ('Tin tức', 'Tóm tắt theo Người Quan Sát · 2/12/2026', 'Phó Thủ tướng: khối lượng dự án sân bay Long Thành đạt gần 90%', G_),
        ('Tin tức', 'Tóm tắt theo Người Quan Sát · 2/12/2026', 'Chủ đầu tư phải báo cáo, đề xuất điều chỉnh tiến độ trước 5/12 nếu không kịp', V_)]),
      say=("Trưa thứ Tư, giữa hai cuốc xe, Thuận đọc tiếp. Phó Thủ tướng cho biết khối lượng dự án đã đạt gần chín mươi phần trăm. "
           "Nếu không kịp, chủ đầu tư phải đề xuất điều chỉnh tiến độ trước mùng năm tháng mười hai. "
           "Thuận thở ra: gần chín mươi phần trăm rồi, chắc kịp thôi.")),
 dict(k='call', cap=('"NĂM 2019 NGƯỜI TA TRẢ GẤP ĐÔI', 'BỐ KHÔNG BÁN"'), cols=CC, moc=True, call=dict(ten='Bố (ông Sáu)', phu='Đang gọi', mau=V_, loi=[
        'Năm 2019 người ta trả gấp đôi', 'Bố không bán, đợi sân bay', 'Giờ sân bay sắp mở rồi con']),
      say=("Tối đó ông Sáu gọi lên. Ông kể lại chuyện cũ: năm hai nghìn không trăm mười chín, có người trả mảnh đất gấp đôi giá năm trước, ông không bán, vì đợi sân bay. Giờ ông hỏi con có nên đợi thêm chút nữa không.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'CHỦ NHẬT 6/12 · QUÁN NƯỚC Ở LONG THÀNH', ('"BỐ ĐỢI SÂN BAY', 'ĐÃ BẢY NĂM RỒI"'),
    ("Chủ nhật, Thuận chạy xe về quê. Ở quán nước đầu xóm, ông Sáu chỉ về phía công trường: bố đợi bảy năm rồi, thêm vài tuần có sao. "
     "Thuận không trả lời. Anh đang nghĩ đến khoản trả góp chín triệu mỗi tháng.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Vì sao hãng bay chưa muốn đến?', cap=('HÃNG CẦN 6 ĐẾN 12 THÁNG', 'CHẠY THỬ CHỈ KHOẢNG 3 THÁNG'), cols=CR, moc=True, giay=dict(
        tieu_de='LÝ DO CÁC HÃNG BAY XIN LÙI', so='VnExpress 2/12/2026 · Báo Văn hóa 19/11/2026', dau='TIN THẬT', dieu=[
        ('Thông lệ chuẩn bị khai thác', '6 ĐẾN 12 THÁNG'), ('Long Thành dự kiến chạy thử', 'KHOẢNG 3 THÁNG'), ('Khách sẵn lòng chọn sân bay mới', 'RẤT THẤP'), ('Hãng chuyển phát quốc tế cần', 'KHOẢNG 12 THÁNG')]),
      say=("Vì sao hãng bay chưa muốn đến? Trước khi đón khách, sân bay mới phải chạy thử như thật, từ quầy thủ tục đến băng chuyền hành lý. "
           "Thông lệ quốc tế là sáu đến mười hai tháng, Long Thành dự kiến khoảng ba tháng. "
           "Một hãng bay nội còn khảo sát và thấy rất ít khách sẵn lòng chọn sân bay mới trong nửa năm đầu.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'TỐI CHỦ NHẬT · PHÒNG TRỌ', ('KHÁCH CHƯA MUỐN ĐI', 'THÌ CUỐC XE Ở ĐÂU?'),
    ("Tối Chủ nhật, Thuận đọc lại tờ kế hoạch. Nếu khách chưa muốn bay từ sân bay mới, thì những cuốc xe dài anh trông vào sẽ đến từ đâu? "
     "Diệp bảo, hay anh khoan ký giấy vay đã."), nguoc=True),
 dict(k='giay', cap=('LỘ TRÌNH CHUYỂN DẦN', 'KÉO SANG TẬN 2028'), cols=CC, moc=True, giay=dict(
        tieu_de='LỘ TRÌNH CHUYỂN SANG LONG THÀNH (ĐỀ XUẤT)', so='Dân trí 9/12/2026', dau='TIN THẬT', dieu=[
        ('Đến 27/3/2027', 'HÃNG CÓ NHU CẦU THÌ CHUYỂN'), ('Đến 29/10/2027', 'QUỐC TẾ ĐƯỜNG DÀI, HÀNG HÓA'), ('Đến 25/3/2028', 'PHẦN LỚN QUỐC TẾ CÒN LẠI'), ('Tân Sơn Nhất khi đó', 'CHỦ YẾU NỘI ĐỊA')]),
      say=("Theo lộ trình chủ đầu tư đề xuất, việc chuyển đi từng bước. Đến cuối tháng ba năm sau, hãng nào muốn thì chuyển. Cuối tháng mười năm sau, đến lượt các chuyến quốc tế đường dài. Phải tới tháng ba năm hai nghìn không trăm hai mươi tám, phần lớn chuyến quốc tế còn lại mới chuyển hết.")),
 dict(k='noti', cap=('ĐỀ XUẤT MỚI: NỘI ĐỊA', 'TỪ LỊCH BAY MÙA ĐÔNG 2027'), cols=CR, moc=True, noti=dict(gio='07:05', ngay='Thứ Năm 10/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Đấu thầu · 10/12/2026', 'Chủ đầu tư đề xuất bay nội địa ở Long Thành từ lịch bay mùa đông 2027-2028', R_),
        ('Tin tức', 'Tóm tắt theo Báo Đấu thầu · 10/12/2026', 'Mới là kiến nghị, cần cấp có thẩm quyền xem xét, chấp thuận', V_)]),
      say=("Sáng thứ Năm mười tháng mười hai, thêm một tin. Chủ đầu tư đề xuất bay nội địa ở Long Thành từ lịch bay mùa đông năm sau, tức là từ cuối tháng mười. Đây mới là kiến nghị, chờ cấp có thẩm quyền xem xét.")),
 dict(k='bignum', short=True, anh=HN, cap=('NẾU LÙI 1 NĂM', 'TRẢ GÓP 108 TRIỆU TRƯỚC'), cols=CR, moc=True,
      value=108, fmt='{:,.0f}', unit=' TRIỆU', top='TIỀN TRẢ GÓP 12 THÁNG NẾU CUỐC SÂN BAY CHƯA CÓ · EM TỰ TÍNH, VÍ DỤ GIẢ ĐỊNH',
      sub='9 triệu mỗi tháng nhân 12 tháng · khoản vay giả định 400 triệu, 5 năm', col=R_,
      say=("Điều này nghĩa là gì với túi tiền nhà Thuận? Em giả định nhà anh tiêu ba mươi lăm triệu mỗi tháng. Nếu cuốc xe sân bay đến chậm một năm, anh vẫn trả góp chín triệu mỗi tháng, cả năm là hơn một trăm triệu đồng, bằng khoảng ba tháng chi tiêu cả nhà.")),
 # ---- Chương 4
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ NĂM 10/12 · PHÒNG TRỌ', ('"SÂN BAY NƯỚC KHÁC', 'CÓ BỊ VẬY KHÔNG?"'),
    ("Tối đó Diệp hỏi chồng: thế sân bay nước khác có bị vậy không anh, hay chỉ ở ta? Thuận cũng không biết, anh gõ tìm thử trên điện thoại."), ch='Chương 4 – Lần trước: sân bay mới Istanbul'),
 dict(k='giay', cap=('ISTANBUL: MỞ TRƯỚC HƠN 5 THÁNG', 'DƯỚI 20 CHUYẾN MỖI NGÀY'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC: SÂN BAY MỚI ISTANBUL, THỔ NHĨ KỲ', so='Euronews 6/4/2019 · ch-aviation', dau='LẦN TRƯỚC', dieu=[
        ('Khai trương chính thức', 'HƠN 5 THÁNG TRƯỚC KHI CHUYỂN'), ('Số chuyến lúc đầu', 'DƯỚI 20 CHUYẾN MỖI NGÀY'), ('Chuyển từ sân bay cũ', 'GẦN XONG TRONG HƠN 24 GIỜ'), ('Khoảng cách hai sân bay', 'KHOẢNG 30 KM')]),
      say=("Sân bay mở trước, hãng bay đến sau, không phải chuyện lần đầu. Năm hai nghìn không trăm mười tám, sân bay mới của Istanbul, Thổ Nhĩ Kỳ, khai trương nhưng chỉ phục vụ dưới hai mươi chuyến mỗi ngày. Hơn năm tháng sau, sau nhiều lần dời ngày, mới đến cuộc chuyển nhà lớn. Hàng trăm xe tải chở thiết bị đi khoảng ba mươi cây số, gần như xong trong hơn một ngày đêm.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: mở trước, ít chuyến', V_), ('Giống: mốc bị dời nhiều lần', V_), ('Khác: Istanbul chuyển 1 lần', G_), ('Khác: hãng nhà chuyển cùng lúc', G_)],
      say=("So với lần trước, hai điểm giống: sân bay mới mở trước với ít chuyến bay, và mốc chuyển bị dời nhiều lần. Ở Long Thành, mốc đầu năm hai nghìn không trăm hai mươi sáu đã thành cuối năm. "
           "Hai điểm khác: Istanbul chuyển gần hết trong một lần, còn Long Thành dự kiến chuyển từng bước. Và ở Istanbul, hãng bay lớn nhất nước chuyển cùng lúc với sân bay, còn ở ta chính các hãng bay nội đang xin lùi.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ NĂM 10/12 · VĂN PHÒNG', ('"CÓ NÊN KÝ GIẤY VAY', 'KHI MỐC CÒN CHƯA CHỐT?"'),
    ("Chiều thứ Năm, Thuận ghé văn phòng em, hỏi có nên ký giấy vay đổi xe khi mốc còn chưa chốt. Em bảo anh nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · "GẦN 90%"', ('CHI TIẾT 1: GẦN 90%', 'NHÀ GA KHÁCH ĐẾN 6/2027'),
    ("Chi tiết một, con số gần chín mươi phần trăm. Đó là khối lượng cả dự án. Cũng theo Phó Thủ tướng, bốn hạng mục quan trọng nhất còn chậm, trong đó có nhà ga hành khách. Chủ đầu tư cho biết nhà ga hành khách và nhà để xe phải đến tháng sáu năm hai nghìn không trăm hai mươi bảy mới hoàn thành hoặc chạy thử xong. "
     "Gần chín mươi phần trăm khối lượng chưa có nghĩa là sẵn sàng đón khách."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 2 · CHUYỆN NĂM 2019', ('CHI TIẾT 2: GIÁ ĐẤT', 'ĐÃ CHẠY TRƯỚC CHUYẾN BAY'),
    ("Chi tiết hai, chuyện năm hai nghìn không trăm mười chín của ông Sáu. Theo một hiệp hội bất động sản, năm hai nghìn không trăm mười tám đất ở Long Thành khoảng tám đến mười lăm triệu đồng một mét vuông. Cuối năm hai nghìn không trăm mười chín đã lên mười lăm đến ba mươi triệu, gấp đôi. "
     "Giá đã chạy theo tin, từ khi sân bay chưa có một chuyến bay nào. Tin thì đổi được trong một sáng, còn chuyến bay phải chờ kiểm tra xong.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · VÉ TẾT CỦA DIỆP', ('CHI TIẾT 3: VÉ TẾT', 'PHẦN LỚN VẪN Ở TÂN SƠN NHẤT'),
    ("Chi tiết ba, câu chị Diệp hỏi về vé Tết. Kể cả khi mở đúng mốc cũ, dịp Tết Long Thành cũng chỉ khoảng ba mươi đến bốn mươi chuyến mỗi ngày. "
     "Tết vừa rồi, theo kế hoạch được báo trước, Tân Sơn Nhất khoảng chín trăm bốn mươi chuyến mỗi ngày, có ngày vượt mốc nghìn chuyến. Còn nếu đề xuất mới được duyệt, chuyến nội địa như vé ra Hà Nội vẫn bay ở Tân Sơn Nhất."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'ĐỪNG TREO NỢ VÀO NGÀY DỰ KIẾN'), cols=CC, moc=True,
      items=[('Gần 90% chưa phải sẵn sàng', V_), ('Giá đất đã chạy theo tin', V_), ('Tết này vẫn chủ yếu Tân Sơn Nhất', V_)],
      say=("Ghép lại, câu hỏi đúng không phải là sân bay mở ngày nào, mà là nếu mốc ấy lùi một năm, kế hoạch tiền nhà mình có còn đứng vững không. "
           "Một khoản nợ trả hàng tháng không nên treo vào một ngày còn ghi hai chữ dự kiến.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà Thuận', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ THUẬN'), cols=CC, moc=True,
      cards=[('ĐƯỜNG 1', 'Ký vay ngay', 'Chịu trả góp khi chưa có cuốc'), ('ĐƯỜNG 2', 'Giữ xe cũ, chờ mốc chính thức', 'Chờ quyết định, lịch bay thật'), ('ĐƯỜNG 3', 'Chạy thử bằng xe hiện có', 'Đếm cuốc thật rồi mới vay')],
      say=("Nhà Thuận có ba con đường. Một, ký vay ngay, chấp nhận trả góp khi cuốc xe sân bay chưa có. "
           "Hai, giữ xe cũ, chờ cấp có thẩm quyền chốt mốc và các hãng công bố lịch bay thật. "
           "Ba, khi sân bay có chuyến, chạy thử bằng xe đang có, đếm cuốc thật rồi mới tính chuyện vay.")),
 dict(k='chat', cap=('"BỐ CỨ GIỮ ĐẤT NHƯ CŨ', 'ĐỪNG ĐẶT HẸN VỚI MỘT NGÀY"'), cols=CC, moc=True, chat=dict(ten='Bố (ông Sáu)', tv='Đang hoạt động', gio='21:15', mau=G_, msgs=[
        ('me', 'Bố ơi, đất nhà mình bố cứ giữ như cũ'),
        ('me', 'Đừng đặt hẹn chuyện đất với một ngày dự kiến nữa'),
        ('Bố (ông Sáu)', 'Ừ, Tết về rồi tính')]),
      say=("Tối đó Thuận nhắn cho bố: chuyện mảnh đất, bố cứ giữ như cũ, đừng đặt hẹn với một ngày dự kiến nữa. Ông Sáu trả lời gọn: ừ, Tết về rồi tính.")),
 dict(k='giay', cap=('KẾ HOẠCH MỚI', 'CHƯA KÝ VAY, CHẠY THỬ TRƯỚC'), cols=CC, moc=True, giay=dict(
        tieu_de='KẾ HOẠCH MỚI CỦA NHÀ THUẬN (VÍ DỤ GIẢ ĐỊNH)', so='Chọn con đường 3', dau='VÍ DỤ', dieu=[
        ('Giấy vay 400 triệu', 'CHƯA KÝ'), ('Vé Tết ra Hà Nội', 'XEM KỸ SÂN BAY TRÊN VÉ'), ('Xe đang có', 'CHẠY THỬ CUỐC SÂN BAY'), ('Quyết định đổi xe', 'SAU KHI ĐẾM CUỐC THẬT')]),
      say=("Hai vợ chồng viết lại kế hoạch. Giấy vay bốn trăm triệu chưa ký. Vé Tết, Diệp xem kỹ sân bay in trên vé. Xe đang có cứ chạy, đếm được cuốc thật rồi mới tính chuyện đổi xe.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'TỐI THỨ NĂM · PHÒNG TRỌ', ('CHẬM HƠN DỰ TÍNH', 'NHƯNG KHÔNG NỢ TRƯỚC'),
    ("Diệp gấp tờ kế hoạch cũ lại. Chị nói, sân bay mở sớm thì mừng, mở muộn thì nhà mình cũng không phải gánh chín triệu mỗi tháng. "
     "Thuận gật đầu, thấy nhẹ người.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'NẾU MỐC LÙI 1 NĂM?'), cols=CC, moc=True,
      items=[('A. Không ảnh hưởng gì', G_), ('B. Hụt, nhưng tự bù được', V_), ('C. Không trả nổi nợ hàng tháng', R_)],
      say=("Phép thử cho nhà mình. Anh chị lấy một kế hoạch tiền đang trông vào một mốc dự kiến, như sân bay, con đường hay khu công nghiệp. Nếu mốc ấy lùi một năm thì sao? "
           "A, kế hoạch không ảnh hưởng gì. B, có hụt, nhưng nhà mình tự bù được bằng thu nhập hiện có. "
           "C, nếu lùi một năm thì không trả nổi khoản nợ hàng tháng. Mốc này em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC TẾT ĐINH MÙI'), cols=CC, moc=True,
      items=[('Quyết định chính thức về mốc mở', V_), ('Lịch bay, tuyến buýt Long Thành', V_), ('Tiến độ nhà ga hành khách', V_)],
      say=("Ba điều nên theo dõi. Một, quyết định chính thức của cấp có thẩm quyền về mốc khai thác thương mại. "
           "Hai, lịch bay thật và giá vé xe buýt vào sân bay. Ba, tiến độ nhà ga hành khách, hạng mục hẹn xong vào tháng sáu năm hai nghìn không trăm hai mươi bảy.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC Ở LONG THÀNH', ('SÂN BAY CỨ XÂY', 'NỢ THÌ CHƯA VỘI'),
    ("Ông Sáu vẫn ngồi quán nước đầu xóm, nhìn về phía công trường. Lần này Thuận ngồi cạnh bố, không còn đếm ngày. "
     "Sân bay cứ xây, còn khoản nợ của nhà anh thì chưa cần vội."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('HẠ TẦNG, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Tin hạ tầng, vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin hạ tầng, vĩ mô mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Muốn tính lại khoản vay của nhà mình, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'NẾU MỐC LÙI 1 NĂM?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: nếu mốc dự kiến nhà anh chị đang trông vào lùi một năm, kế hoạch tiền nhà mình ở đâu? A, không ảnh hưởng gì. B, có hụt nhưng tự bù được. Hay C, không trả nổi nợ hàng tháng? "
           "Nhà nào chọn C thì kể em nghe nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Sân Bay 25 Triệu Khách: 34 Hãng Ngoại Hẹn Từ Cuối 2027?'
MT = ("Sân bay Long Thành giai đoạn 1 thiết kế cho 25 triệu khách mỗi năm, mốc từng dự kiến khai thác thương mại 0h 24/12/2026, nay chủ đầu tư đề xuất lùi bay nội địa sang lịch bay mùa đông 2027. 34 hãng bay quốc tế được lấy ý kiến: 24 hãng hẹn từ lịch bay mùa đông 2027, 10 hãng từ hè 2028 hoặc muộn hơn; ba hãng bay nội cũng đề xuất lùi. "
      "Anh Thuận, tài xế xe công nghệ quê Long Thành, định vay 400 triệu đổi xe chỉ chờ sân bay mở. Ba chi tiết, một lần trước (sân bay mới Istanbul 2018–2019) và một phép thử 5 phút. "
      "Thuận, Diệp, ông Sáu là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• VnExpress 2/12/2026: ba hãng bay nội đề xuất lùi khai thác thương mại ở Long Thành; kế hoạch từ 24/12; ORAT theo thông lệ quốc tế 6–12 tháng, ở Long Thành khoảng 3 tháng; công suất giai đoạn 1: 25 triệu khách, 1,2 triệu tấn hàng/năm; khảo sát của một hãng: tỷ lệ khách sẵn lòng chọn Long Thành 12/2026–6/2027 'rất thấp'\n"
      "• Người Quan Sát 2/12/2026: Phó Thủ tướng Thường trực – khối lượng dự án gần 90%, 4 gói thầu đường găng còn chậm (nhà ga hành khách, hạ tầng nội cảng, thiết bị nhà ga hàng hóa 1, nhà để xe); báo cáo, đề xuất điều chỉnh trước 5/12; 34 hãng quốc tế được lấy ý kiến: 24 từ lịch bay mùa đông 2027, 10 từ hè 2028 hoặc muộn hơn\n"
      "• An ninh Thủ đô 19/11/2026: Bộ Xây dựng báo cáo Chính phủ – 34 hãng quốc tế, 10 hãng từ hè 2028 hoặc muộn hơn\n• VCCI 23/11/2026: Trưởng ban Khai thác Cảng HKQT Long Thành – cao điểm Tết Nguyên đán 2027 tăng lên 30–40 chuyến/ngày (dự kiến)\n• VnEconomy 10/2/2026 (Cảng HKQT Tân Sơn Nhất): Tết Bính Ngọ 2026 dự kiến khai thác khoảng 940 chuyến/ngày, riêng ngày 10/2/2026 khai thác 1.015 chuyến\n• ch-aviation (dẫn Hürriyet): mốc chuyển toàn bộ sang sân bay mới Istanbul bị dời nhiều lần (cuối 10/2018, 31/12/2018, 3/3/2019, đầu 4/2019); Daily Sabah 11/3/2019: hãng bay quốc gia Thổ Nhĩ Kỳ dừng mọi chuyến bay thường lệ ở Atatürk từ 2h ngày 6/4/2019 và bay từ sân bay mới chiều cùng ngày\n• Dân Việt 3/12/2026: nhà ga hành khách, nhà ga hàng hóa số 1, nhà để xe, hệ thống quản lý sân bay đến 6/2027 mới hoàn thành hoặc chạy thử xong\n"
      "• Báo Văn hóa 19/11/2026: lý do các hãng quốc tế muốn cuối 2027 (chuẩn bị 6–12 tháng; doanh nghiệp chuyển phát cần khoảng 12 tháng); 55 kịch bản chạy thử, khoảng 3 tháng\n"
      "• Dân trí 9/12/2026: lộ trình chủ đầu tư đề xuất, Cục Hàng không đánh giá phù hợp – đến 27/3/2027 hãng có nhu cầu chuyển; đến 29/10/2027 chuyến quốc tế đường dài, hàng hóa; đến 25/3/2028 phần lớn chuyến quốc tế còn lại, Tân Sơn Nhất chủ yếu nội địa\n"
      "• Báo Đấu thầu 10/12/2026: chủ đầu tư đề xuất bay nội địa ở Long Thành từ lịch bay mùa đông 2027–2028; mới là kiến nghị, cần cấp có thẩm quyền chấp thuận\n"
      "• CafeF 24/11/2026: mốc 0h 24/12; giai đoạn đầu khoảng 20–30 chuyến/ngày; Mùng 1 Tết Đinh Mùi là thứ Bảy 6/2/2027; xe buýt dự kiến 60–80 phút; Long Thành cách Tân Sơn Nhất khoảng 40–43 km\n"
      "• CafeF 9/12/2025: Thủ tướng đặt mục tiêu khai thác thương mại Long Thành đầu năm 2026\n"
      "• Dân trí 7/11/2020 (Hội VARS, theo ông Nguyễn Văn Đính): đất Long Thành năm 2018 khoảng 8–15 triệu đồng/m², cuối 2019 khoảng 15–30 triệu đồng/m²\n"
      "• Lần trước – Euronews 6/4/2019: sân bay mới Istanbul khai trương chính thức gần 6 tháng trước cuộc chuyển, lúc đầu dưới 20 chuyến/ngày; cuộc chuyển gần xong trong hơn 24 giờ, hai sân bay cách khoảng 30 km; chuyến khách thương mại cuối cùng rời Atatürk ngày 6/4/2019\n"
      "• Em tự tính: 24 + 10 = 34 hãng, không hãng nào chọn chuyển ngay; khoản vay giả định 400 triệu, 5 năm, lãi giả định 12%/năm, trả đều cả gốc lẫn lãi khoảng 8,9 triệu/tháng (làm tròn 9 triệu); 12 tháng × 9 triệu = 108 triệu; giả định chi tiêu nhà Thuận 35 triệu/tháng nên 108 triệu khoảng 3 tháng. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Tin hạ tầng, vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính lại khoản vay đang trông vào một mốc dự kiến: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-15', gio_goi_y='12:00', gio='12:00', nhac='lofi', can_duyet='QL1 duyệt gộp',
    du_phong='Nếu trước 15/12 có quyết định chính thức về mốc khai thác thì sửa cảnh noti 10/12 + MT trước khi đăng',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['sân bay Long Thành', 'Long Thành lùi khai thác', 'sân bay Long Thành khi nào mở', 'hãng bay lùi Long Thành', 'Tân Sơn Nhất Tết 2027', 'đất Long Thành', 'vay mua xe', 'tài chính gia đình', 'vĩ mô', 'chứng khoán Huy Nguyễn'],
    bia_hook=['MỐC CŨ 24/12', 'ĐỀ XUẤT LÙI'], badge='24 HÃNG NGOẠI HẸN 2027', bia_anh=HCM,
    bia_hook_b=['XONG GẦN 90%', 'HÃNG CHƯA TỚI?'], badge_b='TẾT NÀY BAY Ở ĐÂU?',
    bia_hook_c=['VAY ĐỔI XE', 'CHỜ SÂN BAY?'], badge_c='MỐC CÒN DỰ KIẾN',
    reel_hook='SÂN BAY 25 TRIỆU KHÁCH|34 HÃNG NGOẠI CHƯA ĐẾN NGAY???',
    fb_post=("Sân bay Long Thành giai đoạn 1: 25 triệu khách/năm. Nhưng 34 hãng quốc tế được hỏi: 24 hãng hẹn từ mùa đông 2027, 10 hãng từ hè 2028 trở đi (Người Quan Sát 2/12/2026).\n"
             "👉 Ba hãng bay nội cũng đề xuất lùi khai thác (VnExpress 2/12/2026)\n👉 Tết vừa rồi Tân Sơn Nhất dự kiến khoảng 940 chuyến/ngày (VnEconomy 10/2/2026)\n"
             "Kế hoạch tiền nhà anh chị có đang treo vào một ngày dự kiến?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: SÂN BAY LONG THÀNH, 34 HÃNG NGOẠI HẸN TỪ CUỐI 2027 (NV1 10/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
