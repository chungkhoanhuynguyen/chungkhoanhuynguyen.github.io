# -*- coding: utf-8 -*-
# NV1 4/12/2026 01:01 – VIDEO DÀI kênh chính "Thưởng Tết cao nhất 600 triệu, thấp nhất 100 nghìn: tiền thưởng nhà mình đủ mấy tháng?"
# Lý do chọn: mùa công bố thưởng Tết Đinh Mùi 2027 (Tết đầu 2027 = Đinh Mùi; Tết 2026 = Bính Ngọ) – các Sở Nội vụ vừa công bố số dự kiến 26–29/11/2026;
#   đề tiền túi người làm công, không trùng 7 ngày (vàng, tỷ giá, lãi tiết kiệm, đất nền, lương hưu...).
# Nguồn: mở trang gốc 4/12/2026 – xem MT. TP.HCM, Hà Nội chưa thấy số Tết Đinh Mùi khi làm video -> dùng số TP.HCM Tết Bính Ngọ 2026 (ghi rõ mốc).
#   KHÔNG dùng: con số "cao nhất 1,843 tỷ / bình quân 8,91 triệu cả nước Tết Đinh Mùi" (chỉ thấy ở tiêu đề tin liên quan, chưa mở được bài gốc).
# Cách tính: 600 triệu / 100 nghìn = 6.000 lần; 8,69 / 9,76 = 0,89 tháng lương (khoảng 0,9); 8,69 - 6,86 = 1,83 triệu (gần 2 triệu).
# Phúc, Thảo, chú Tư, anh Hải là nhân vật hư cấu; mọi số nhà Phúc là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH").
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261204_0101'
KEY = 'CH0512TT'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('THƯỞNG CAO NHẤT 600 TRIỆU', 'THẤP NHẤT 100 NGHÌN'), cols=CC, noti=dict(gio='21:40', ngay='Thứ Năm 26/11', items=[
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 26/11/2026', 'Tây Ninh: thưởng Tết Đinh Mùi dự kiến cao nhất 600 triệu, thấp nhất 100 nghìn đồng', V_),
        ('Zalo', 'Nhóm Tổ lắp ráp ca 2', 'Nghe nói năm nay thưởng 1 tháng lương?', R_)]),
      say=("Tiền thưởng Tết năm nay, anh chị đã chia vào những khoản nào rồi? "
           "Tây Ninh dự kiến thưởng Tết cao nhất sáu trăm triệu, thấp nhất chỉ một trăm nghìn đồng một người. "
           "Anh Phúc đọc tin ấy đúng lúc nhóm Zalo của tổ rộ lên: nghe nói năm nay thưởng một tháng lương.")),
 dict(k='bignum', short=True, anh=HCM, cap=('NGƯỜI CAO NHẤT', 'GẤP 6.000 LẦN NGƯỜI THẤP NHẤT'), cols=CR,
      value=6000, fmt='{:,.0f}', unit=' LẦN', top='THƯỞNG CAO NHẤT SO VỚI THẤP NHẤT · TÂY NINH, TẾT ĐINH MÙI · EM TỰ TÍNH',
      sub='600 triệu chia 100 nghìn · Sở Nội vụ Tây Ninh, theo Tiền Phong 26/11/2026', col=R_,
      say=("Em tính thử: người được thưởng cao nhất nhận gấp sáu nghìn lần người thấp nhất, trong cùng một tỉnh, cùng một cái Tết. "
           "Vậy thưởng Tết nhà mình rơi vào đâu, và đủ cho mấy tháng chi tiêu? Cuối phim em gửi anh chị một phép thử, tự soi được trong năm phút.")),
 D3('pk', ('hung', 'dienthoai', 'smile'), ('trang', 'noi', 'worried'), 'TỐI THỨ NĂM · PHÒNG KHÁCH', ('CHƯA CẦM TIỀN THƯỞNG', 'ĐÃ CHIA XONG'),
    ("Em, Huy Nguyễn, kể chuyện anh Phúc. Nhân vật hư cấu, số liệu thật. Phúc ba mươi bảy tuổi, công nhân lắp ráp ở một khu công nghiệp tại Tây Ninh. "
     "Vợ anh, chị Thảo, làm kế toán cho một công ty nhỏ. Tiền thưởng chưa về, nhưng hai vợ chồng đã chia xong trên một tờ giấy dán ở cánh tủ lạnh.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Hai chữ "dự kiến" trên tin', V_), ('2. Tờ giấy dán tủ lạnh', V_), ('3. Câu của chú Tư', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, hai chữ dự kiến trong mẩu tin Phúc đọc. "
           "Hai, tờ giấy chia tiền thưởng dán trên tủ lạnh. Ba, câu chú Tư hàng xóm hay nói mỗi dịp cuối năm.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Tờ giấy trên tủ lạnh', cap=('CHIA 15 TRIỆU TIỀN THƯỞNG', 'CHƯA CẦM ĐỒNG NÀO'), cols=CR, moc=True, giay=dict(
        tieu_de='TỜ GIẤY TRÊN TỦ LẠNH (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · tổng 15 triệu', dau='VÍ DỤ', dieu=[
        ('Trả nợ thẻ tín dụng', '5 TRIỆU'), ('Biếu bố mẹ hai bên', '4 TRIỆU'), ('Sắm Tết, vé xe về quê', '4 TRIỆU'), ('Gửi tiết kiệm', '2 TRIỆU')]),
      say=("Em giả định tờ giấy ấy thế này. Năm triệu trả nợ thẻ tín dụng, khoản nợ đang chịu lãi cao. Bốn triệu biếu bố mẹ hai bên. "
           "Bốn triệu sắm Tết và mua vé xe về quê. Hai triệu gửi tiết kiệm. Tổng cộng mười lăm triệu đồng, trong khi chưa ai cầm đồng thưởng nào.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'smile'), 'PHÒNG KHÁCH · THẢO TÍNH THỬ', ('LƯƠNG 9 TRIỆU MỖI THÁNG', 'THƯỞNG 1 THÁNG LÀ 9 TRIỆU'),
    ("Thảo bấm máy tính. Em giả định lương anh Phúc chín triệu mỗi tháng, thưởng một tháng lương là chín triệu. "
     "Sáu triệu còn lại trông vào tiền thưởng của chị. Phúc gật gù, bảo công ty chị năm nào chẳng có thưởng, lo gì."), nguoc=True),
 dict(k='noti', cap=('BÌNH QUÂN HƠN 10 TRIỆU', 'NHƯNG CÓ NGƯỜI 100 NGHÌN'), cols=CC, moc=True, noti=dict(gio='22:15', ngay='Thứ Năm 26/11', items=[
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 26/11/2026', 'Tây Ninh: 720 doanh nghiệp dự kiến thưởng bình quân 10,43 triệu đồng/người', V_),
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 28/11/2026', 'Bắc Ninh: cao nhất hơn 564 triệu, thấp nhất 100 nghìn đồng/người', R_)]),
      say=("Ở Tây Ninh, thưởng bình quân dự kiến khoảng mười triệu bốn trăm nghìn đồng một người. "
           "Hai hôm sau, Bắc Ninh công bố cũng chênh như thế: cao nhất hơn năm trăm sáu mươi tư triệu, thấp nhất một trăm nghìn đồng. "
           "Bình quân nghĩa là cộng hết lại rồi chia đều, nên vài người thưởng rất cao sẽ kéo con số này lên.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'SÁNG THỨ BẢY · QUÁN NƯỚC', ('"THƯỞNG TẾT LÀ LỘC', 'CHƯA CẦM THÌ CHƯA TIÊU"'),
    ("Sáng thứ Bảy, Phúc ra quán nước đầu hẻm. Chú Tư hàng xóm, từng làm ở xưởng may, nghe chuyện tờ giấy thì cười: "
     "thưởng Tết là lộc, chưa cầm thì chưa tiêu.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Một tháng lương có phải chuyện chắc?', cap=('TẾT VỪA RỒI: BÌNH QUÂN', 'CHƯA TỚI 1 THÁNG LƯƠNG'), cols=CC, moc=True, giay=dict(
        tieu_de='THƯỞNG TẾT BÍNH NGỌ 2026 · CẢ NƯỚC', so='Bộ Nội vụ, theo Thời báo Tài chính VN 4/2/2026', dau='TIN THẬT', dieu=[
        ('Thưởng Tết bình quân', '8,69 TRIỆU'), ('Lương bình quân năm 2025', '9,76 TRIỆU MỖI THÁNG'), ('Thưởng so với lương (em tính)', 'KHOẢNG 0,9 THÁNG'), ('Số lao động có kế hoạch thưởng', 'HƠN 4,2 TRIỆU')]),
      say=("Một tháng lương có phải mức ai cũng được? Em xem số chính thức của Tết vừa rồi, Tết Bính Ngọ. "
           "Theo Bộ Nội vụ, thưởng Tết bình quân khoảng tám triệu bảy trăm nghìn đồng một người, còn lương bình quân năm ngoái gần chín triệu tám trăm nghìn đồng mỗi tháng. "
           "Em chia ra thì thấy: thưởng bình quân cả nước còn chưa tới một tháng lương.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'TỐI CHỦ NHẬT · PHÒNG KHÁCH', ('"MỘT THÁNG LƯƠNG LÀ MỨC KHÁ', 'CHỨ ĐÂU PHẢI CHẮC CHẮN"'),
    ("Phúc đọc con số ấy cho vợ nghe. Thảo nói: vậy thưởng một tháng lương là mức khá, chứ đâu phải chắc chắn. "
     "Đúng lúc đó, điện thoại chị rung. Nhóm Zalo công ty có tin nhắn của giám đốc.")),
 dict(k='chat', short=True, cap=('THƯỞNG CỦA THẢO', '1 HỘP QUÀ VÀ 1 TRIỆU'), cols=CR, moc=True, chat=dict(ten='Nhóm công ty Thảo', tv='Đang hoạt động', gio='21:30', mau=R_, msgs=[
        ('Giám đốc', 'Năm nay đơn hàng giảm, công ty cố giữ đủ lương'),
        ('Giám đốc', 'Thưởng Tết: mỗi người 1 hộp quà và 1 triệu'),
        ('me', 'Dạ, em hiểu ạ')]),
      say=("Giám đốc nhắn: năm nay đơn hàng giảm, công ty cố giữ đủ lương cho anh chị em. Thưởng Tết mỗi người một hộp quà và một triệu đồng. "
           "Sáu triệu Thảo trông vào giờ còn một triệu. Tờ giấy trên tủ lạnh hụt năm triệu đồng.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TỐI CHỦ NHẬT · CẠNH TỦ LẠNH', ('TỜ GIẤY HỤT', '5 TRIỆU ĐỒNG'),
    ("Thảo gỡ tờ giấy xuống, gạch khoản tiết kiệm trước tiên. Phúc định gạch thêm phần biếu bố mẹ, rồi lại thôi."), nguoc=True),
 dict(k='noti', cap=('TP.HCM TẾT VỪA RỒI', 'CAO NHẤT HƠN 1,8 TỶ'), cols=CC, moc=True, noti=dict(gio='06:30', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Tóm tắt theo Tuổi Trẻ · 26/12/2025', 'TP.HCM, Tết Bính Ngọ: thưởng cao nhất 1,841 tỷ đồng ở một doanh nghiệp FDI', V_),
        ('Tin tức', 'Tóm tắt theo Tuổi Trẻ · 26/12/2025', 'Mức thấp nhất khoảng 0,88 triệu đồng/người', R_)]),
      say=("Không phải chuyện riêng của Tây Ninh. Tết vừa rồi ở Thành phố Hồ Chí Minh, mức thưởng cao nhất là một tỷ tám trăm bốn mươi mốt triệu đồng, ở một doanh nghiệp vốn nước ngoài. "
           "Còn mức thấp nhất dưới chín trăm nghìn đồng một người. Số Tết Đinh Mùi của thành phố thì em chưa thấy công bố.")),
 dict(k='noti', cap=('CẦN THƠ: CÔNG TY NHÀ NƯỚC', 'BÌNH QUÂN CHỈ 2 TRIỆU'), cols=CR, moc=True, noti=dict(gio='12:05', ngay='Chủ nhật 29/11', items=[
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 29/11/2026', 'Cần Thơ: công ty TNHH MTV do Nhà nước nắm 100% vốn dự kiến thưởng bình quân 2 triệu đồng/người', R_),
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 29/11/2026', 'Mức thấp nhất 500 nghìn đồng/người, tại doanh nghiệp dân doanh', V_)]),
      say=("Ở Cần Thơ, riêng các công ty một trăm phần trăm vốn Nhà nước dự kiến thưởng bình quân chỉ hai triệu đồng một người. "
           "Mức thấp nhất của thành phố là năm trăm nghìn đồng, ở một doanh nghiệp tư nhân. "
           "Điều này nghĩa là gì với túi tiền anh chị? Cùng một cái Tết, phong bì mỗi nhà mỗi khác, và con số trên báo không nói được phong bì nhà mình.")),
 # ---- Chương 3
 dict(k='bars', ch='Chương 3 – Cú lật: ai thưởng cao?', anh=HN, cap=('Ở CẦN THƠ, KHỐI FDI', 'THẤP HƠN TƯ NHÂN'), cols=CR, moc=True,
      top='THƯỞNG TẾT ĐINH MÙI BÌNH QUÂN DỰ KIẾN, TRIỆU ĐỒNG · CẦN THƠ · TIỀN PHONG 29/11/2026',
      bars=[('Vốn NN chi phối', 11.3, G_, '11,3 triệu'), ('Tư nhân', 10.47, V_, '10,47 triệu'), ('Vốn nước ngoài', 8.4, R_, '8,4 triệu')],
      say=("Giờ là điều ngược với suy nghĩ của nhiều người. Ai cũng nghĩ doanh nghiệp vốn nước ngoài, hay gọi là FDI, thưởng cao nhất, vì mức kỷ lục thường ở khối này. "
           "Nhưng ở Cần Thơ, thưởng bình quân dự kiến của khối FDI chỉ khoảng tám triệu bốn trăm nghìn đồng, thấp hơn cả doanh nghiệp tư nhân lẫn doanh nghiệp mà Nhà nước nắm phần lớn cổ phần.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'TỐI THỨ HAI · PHÒNG KHÁCH', ('CON SỐ KỶ LỤC', 'CHỈ LÀ MỘT NGƯỜI'),
    ("Phúc ngồi lặng. Mức sáu trăm triệu chỉ là một người. "
     "Điều anh cần biết là chính công ty anh định thưởng bao nhiêu, mà cái đó anh chưa hỏi ai.")),
 dict(k='giay', cap=('THƯỞNG TẾT', 'LUẬT KHÔNG BẮT BUỘC'), cols=CC, moc=True, giay=dict(
        tieu_de='THƯỞNG TẾT CÓ BẮT BUỘC? · BỘ LUẬT LAO ĐỘNG 2019, ĐIỀU 104', so='Báo Văn hóa 3/11/2026', dau='TIN THẬT', dieu=[
        ('Luật bắt buộc thưởng Tết?', 'KHÔNG'), ('Ai quyết định mức thưởng', 'NGƯỜI SỬ DỤNG LAO ĐỘNG'), ('Dựa vào', 'KẾT QUẢ KINH DOANH, QUY CHẾ'), ('Phương án thưởng Tết 2027', 'PHẢI CÔNG KHAI')]),
      say=("Cú lật thứ hai nằm trong luật. Theo Bộ luật Lao động, thưởng là khoản do người sử dụng lao động quyết định, dựa trên kết quả kinh doanh và quy chế thưởng. "
           "Pháp luật không bắt buộc mọi doanh nghiệp phải thưởng Tết, trừ khi hợp đồng, thỏa ước hay quy chế công ty đã cam kết. Còn phương án thưởng Tết năm nay thì phải thông báo công khai tại nơi làm việc. "
           "Với túi tiền anh chị, nghĩa là tiền thưởng không tự động đến như tiền lương.")),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Lần trước: Tết Quý Mão 2023', cap=('"NĂM ĐÓ CẢ TỔ CHÚ', 'CHỈ ĐƯỢC HỘP BÁNH"'), cols=CC, moc=True, call=dict(ten='Chú Tư (hàng xóm)', phu='Đang gọi', mau=V_, loi=[
        'Năm 2023 xưởng chú hết đơn', 'Cả tổ chỉ được hộp bánh', 'Nhiều đứa vay tiền về quê']),
      say=("Tối đó chú Tư gọi sang, kể chuyện cái Tết Quý Mão, năm hai nghìn không trăm hai mươi ba. Xưởng may của chú hết đơn hàng từ giữa năm trước, cả tổ chỉ được hộp bánh. "
           "Chú Tư cũng là nhân vật hư cấu, nhưng những con số năm ấy thì có thật.")),
 dict(k='giay', short=True, cap=('THƯỞNG THẤP NHẤT 50 NGHÌN', '637 NGHÌN NGƯỜI BỊ ẢNH HƯỞNG'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (TẾT QUÝ MÃO 2023)', so='Bộ LĐTBXH, theo Tuổi Trẻ 21/1/2023 · VnExpress 15/1/2023', dau='LẦN TRƯỚC', dieu=[
        ('Doanh nghiệp bị cắt đơn hàng 2022', '528'), ('Lao động bị ảnh hưởng', '637.491 NGƯỜI'), ('Thưởng thấp nhất ghi nhận', '50.000 ĐỒNG'), ('Thưởng Tết bình quân', '6,86 TRIỆU')]),
      say=("Theo Bộ Lao động, Thương binh và Xã hội, năm hai nghìn không trăm hai mươi hai có hơn sáu trăm ba mươi bảy nghìn lao động bị ảnh hưởng vì doanh nghiệp bị cắt đơn hàng. "
           "Tết năm ấy, có nơi chỉ thưởng năm mươi nghìn đồng một người. Vậy mà bình quân cả nước vẫn tăng, lên gần sáu triệu chín trăm nghìn đồng.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 1'), cols=CC, moc=True,
      items=[('Giống: thấp nhất chỉ trăm nghìn', V_), ('Giống: bình quân che khoảng cách', V_), ('Khác: bình quân đã cao hơn', G_)],
      say=("So với lần trước, hai điểm giống: mức thấp nhất vẫn chỉ vài trăm nghìn, có nơi một trăm nghìn, và con số bình quân vẫn che đi khoảng cách giữa người cao, người thấp. "
           "Điểm khác: theo báo cáo từng năm, bình quân cả nước Tết vừa rồi cao hơn năm ấy gần hai triệu đồng. "
           "Bình quân tăng, không có nghĩa là phong bì nhà mình tăng.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ BA · VĂN PHÒNG', ('"HỤT 5 TRIỆU RỒI', 'GIỜ CẮT KHOẢN NÀO?"'),
    ("Chiều thứ Ba, Phúc ghé văn phòng em. Anh hỏi: hụt năm triệu rồi, giờ nên cắt khoản nào? "
     "Em bảo anh khoan cắt, cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · CHỮ "DỰ KIẾN"', ('CHI TIẾT 1: CHỮ "DỰ KIẾN"', 'SỐ TRÊN BÁO CHƯA PHẢI TIỀN'),
    ("Chi tiết một, hai chữ dự kiến. Sáu trăm triệu, một trăm nghìn hay bình quân hơn mười triệu đều là kế hoạch doanh nghiệp báo lên Sở Nội vụ, chưa phải tiền đã trả. "
     "Và đó là con số của cả tỉnh, không phải của công ty anh."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 2 · TỜ GIẤY', ('CHI TIẾT 2: TỜ GIẤY', 'CHIA SỐ TIỀN CHƯA CHẮC CÓ'),
    ("Chi tiết hai, tờ giấy trên tủ lạnh. Hai vợ chồng chia mười lăm triệu, nhưng lúc ấy chưa công ty nào thông báo, nên phần chắc chắn trong tay bằng con số không. "
     "Lỗi không nằm ở việc chia, mà ở việc chia số tiền chưa chắc có.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · CÂU CỦA CHÚ TƯ', ('CHI TIẾT 3: THƯỞNG LÀ LỘC', 'LỘC THÌ KHÔNG HẸN TRƯỚC'),
    ("Chi tiết ba, câu chú Tư: thưởng Tết là lộc. Theo luật, thưởng đúng là khoản không bắt buộc, phụ thuộc kết quả kinh doanh. "
     "Cái Tết Quý Mão cho thấy lộc có thể rất mỏng, đúng vào năm nhà mình cần nhất."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'CHỈ CHIA TIỀN ĐÃ CHẮC'), cols=CC, moc=True,
      items=[('Số trên báo là dự kiến cả tỉnh', V_), ('Chỉ chia số đã thông báo', V_), ('Thưởng là lộc, không phải lương', V_)],
      say=("Ghép lại, câu hỏi đúng không phải là năm nay được thưởng bao nhiêu, mà là trong tay đã chắc chắn bao nhiêu, và số ấy đủ cho nhà mình mấy tháng chi tiêu.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà Phúc', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ PHÚC'), cols=CC, moc=True,
      cards=[('BƯỚC 1', 'Hỏi phương án thưởng', 'Công ty đã công khai chưa?'), ('5 TRIỆU', 'Trả nợ lãi cao trước', 'Thẻ tín dụng, vay tiêu dùng'), ('PHẦN DƯ', 'Để riêng nếu còn', 'Cho tháng sau Tết')],
      say=("Nhà Phúc có ba con đường. Một, hỏi phòng nhân sự hoặc công đoàn xem phương án thưởng đã công khai chưa, rồi mới chia. "
           "Hai, khoản nào lãi cao như nợ thẻ tín dụng thì trả trước, vì để qua Tết tiền lãi vẫn chạy. "
           "Ba, nếu còn dư, để riêng một khoản nhỏ cho tháng sau Tết, vì tiền nhà, tiền học của con không nghỉ Tết.")),
 dict(k='chat', cap=('"TUẦN SAU DÁN THÔNG BÁO', 'THƯỞNG 1 THÁNG LƯƠNG"'), cols=CC, moc=True, chat=dict(ten='Anh Hải công đoàn', tv='Đang hoạt động', gio='19:10', mau=G_, msgs=[
        ('me', 'Anh ơi, công ty đã có phương án thưởng Tết chưa?'),
        ('Anh Hải công đoàn', 'Tuần sau dán thông báo, thưởng 1 tháng lương'),
        ('me', 'Dạ, em cảm ơn anh')]),
      say=("Tối đó Phúc nhắn hỏi anh Hải bên công đoàn công ty. Anh Hải trả lời: tuần sau dán thông báo, thưởng một tháng lương.")),
 dict(k='giay', cap=('TỜ GIẤY MỚI', 'CHỈ CHIA 10 TRIỆU ĐÃ CHẮC'), cols=CC, moc=True, giay=dict(
        tieu_de='TỜ GIẤY MỚI CỦA NHÀ PHÚC (VÍ DỤ GIẢ ĐỊNH)', so='9 triệu của Phúc + 1 triệu của Thảo', dau='VÍ DỤ', dieu=[
        ('Trả hết nợ thẻ tín dụng', '5 TRIỆU'), ('Biếu bố mẹ hai bên', '3 TRIỆU'), ('Sắm Tết gọn lại', '2 TRIỆU'), ('Gửi tiết kiệm', 'TẠM CHỜ')]),
      say=("Hai vợ chồng viết lại tờ giấy, chỉ chia mười triệu đã chắc chắn: chín triệu của anh, một triệu của chị. "
           "Năm triệu trả hết nợ thẻ trước. Phần biếu bố mẹ và sắm Tết thu gọn lại. Khoản tiết kiệm năm nay tạm chờ.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'MỘT TUẦN SAU · PHÒNG KHÁCH', ('ÍT HƠN DỰ TÍNH', 'NHƯNG KHÔNG CÒN NỢ THẺ'),
    ("Một tuần sau, thông báo được dán thật. Tờ giấy mới ngắn hơn, nhưng không còn dòng nào ghi tiền chưa có. "
     "Thảo nói, Tết này ít hơn dự tính, bù lại ra Giêng không còn nợ thẻ.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'THƯỞNG ĐỦ MẤY THÁNG CHI TIÊU?'), cols=CC, moc=True,
      items=[('A. Đủ 1 tháng chi tiêu trở lên', G_), ('B. Dưới 1 tháng, đã chia xong', V_), ('C. Chưa thông báo, đã chia trước', R_)],
      say=("Phép thử cho nhà mình. Anh chị cộng tiền thưởng Tết đã được thông báo của cả nhà, rồi so với tiền chi tiêu một tháng. "
           "A, thưởng bằng một tháng chi tiêu trở lên, và đã có kế hoạch chia. B, dưới một tháng chi tiêu, nhưng đã chia xong cho những khoản cần nhất. "
           "C, công ty chưa thông báo mà tiền thưởng đã được chia sẵn, hoặc tiêu trước. Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo nhà mình.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC TẾT ĐINH MÙI'), cols=CC, moc=True,
      items=[('Số thưởng TP.HCM, Hà Nội', V_), ('Thông báo thưởng ở công ty', V_), ('Báo cáo công đoàn 15/1/2027', V_)],
      say=("Ba điều nên theo dõi. Một, số thưởng Tết chính thức của Thành phố Hồ Chí Minh và Hà Nội khi Sở Nội vụ công bố. "
           "Hai, thông báo phương án thưởng tại chính nơi anh chị làm việc. "
           "Ba, báo cáo đợt hai về thưởng Tết và nợ lương của công đoàn các khu công nghiệp Thành phố Hồ Chí Minh, dự kiến xong trước ngày mười lăm tháng một năm sau.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('LỘC THÌ ĐỪNG TIÊU TRƯỚC', 'NỢ THÌ TRẢ TRƯỚC'),
    ("Sáng thứ Bảy cuối tháng, chú Tư lại nói câu cũ: thưởng Tết là lộc. Lần này Phúc cười, rót trà cho chú và đáp: "
     "lộc thì con không tiêu trước nữa, còn nợ thì con trả trước, chú ạ."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('LƯƠNG, THƯỞNG, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Lương thưởng, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin lương thưởng và vĩ mô cập nhật mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Muốn chia tiền thưởng nhà mình cho hợp lý, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'THƯỞNG ĐỦ MẤY THÁNG?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: thưởng Tết nhà anh chị năm nay ở mức nào? A, từ một tháng chi tiêu trở lên. B, dưới một tháng nhưng đã chia xong. Hay C, chưa thông báo mà đã chia trước? "
           "Nhà nào chọn C thì kể em nghe đang tính trả khoản nào trước nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Thưởng Tết Cao 600 Triệu, Thấp 100 Nghìn: Nhà Mình Ở Đâu?'
MT = ("Tết Đinh Mùi 2027: ở Tây Ninh, thưởng Tết dự kiến cao nhất 600 triệu đồng/người, thấp nhất 100 nghìn đồng. Anh Phúc, công nhân lắp ráp, và chị Thảo đã chia xong 15 triệu tiền thưởng trên tờ giấy dán tủ lạnh khi chưa cầm đồng nào. "
      "Một tháng lương có phải chuyện chắc? Ai thưởng cao thật? Ba chi tiết, một lần trước (Tết Quý Mão 2023) và một phép thử 5 phút. "
      "Phúc, Thảo, chú Tư, anh Hải là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• Tiền Phong 26/11/2026 (Sở Nội vụ Tây Ninh): Tết Nguyên đán 2027 – 720 doanh nghiệp, 198.264 lao động, thưởng bình quân 10,43 triệu đồng/người, cao nhất 600 triệu (doanh nghiệp FDI), thấp nhất 100.000 đồng\n"
      "• Tiền Phong 28/11/2026 (Sở Nội vụ Bắc Ninh): Tết Nguyên đán 2027 – hơn 2.950 doanh nghiệp, hơn 613.400 lao động, bình quân hơn 8,9 triệu, cao nhất hơn 564 triệu (khối FDI), thấp nhất 100 nghìn đồng/người\n"
      "• Tiền Phong 29/11/2026 (Cần Thơ): Tết Nguyên đán Đinh Mùi 2027 – 788 doanh nghiệp, bình quân gần 9,7 triệu; doanh nghiệp có vốn Nhà nước chi phối 11,3 triệu, dân doanh 10,47 triệu, FDI 8,4 triệu, công ty TNHH MTV 100% vốn Nhà nước 2 triệu; cao nhất 94,6 triệu, thấp nhất 500.000 đồng tại doanh nghiệp dân doanh\n"
      "• Tuổi Trẻ 26/12/2025 (Sở Nội vụ TP.HCM): Tết Nguyên đán Bính Ngọ 2026 – bình quân khoảng 12,02 triệu, cao nhất 1,841 tỷ đồng/người tại doanh nghiệp FDI, thấp nhất khoảng 0,88 triệu đồng\n"
      "• Thời báo Tài chính Việt Nam 4/2/2026 (Bộ Nội vụ, họp báo Chính phủ): thưởng Tết 2026 bình quân 8,69 triệu đồng/người, tăng 13%; hơn 50.000 doanh nghiệp, hơn 4,2 triệu lao động; lương bình quân 2025 là 9,76 triệu đồng/tháng\n"
      "• Báo Văn hóa 3/11/2026: Điều 104 Bộ luật Lao động 2019 – thưởng do người sử dụng lao động quyết định; pháp luật không bắt buộc mọi doanh nghiệp thưởng Tết; phương án thưởng Tết 2027 phải thông báo công khai tại nơi làm việc\n"
      "• CafeF 27/11/2026 (\"Doanh nghiệp xoay xở thưởng Tết\"): công đoàn các KCN, KCX thuộc LĐLĐ TP.HCM báo cáo sơ bộ thưởng Tết, nợ lương trước 3/12/2026, báo cáo đợt 2 trước 15/1/2027\n"
      "• Lần trước – Tuổi Trẻ 21/1/2023 (Bộ LĐTBXH): năm 2022 có 528 doanh nghiệp bị cắt giảm đơn hàng, 637.491 lao động bị ảnh hưởng; thưởng Tết Quý Mão bình quân 6,86 triệu đồng/người (tăng 11%); VnExpress 15/1/2023: mức thưởng thấp nhất một cá nhân 50.000 đồng (Thanh Hóa, Bắc Giang)\n"
      "• Em tự tính: 600 triệu ÷ 100 nghìn = 6.000 lần; 8,69 ÷ 9,76 ≈ 0,9 tháng lương; 8,69 - 6,86 ≈ 1,8 triệu (gần 2 triệu). "
      "Ví dụ giả định nhà Phúc: lương 9 triệu/tháng, thưởng 1 tháng = 9 triệu; Thảo được 1 triệu; tờ giấy cũ chia 15 triệu (5 nợ thẻ + 4 biếu + 4 sắm Tết + 2 tiết kiệm), hụt 5 triệu; tờ giấy mới chia 10 triệu. Mốc A/B/C (1 tháng chi tiêu) là mốc tự đặt để soi.\n\n"
      "Lương thưởng, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn chia tiền thưởng nhà mình cho hợp lý: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-05', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 5/12 đã đủ thì chuyển 6/12 10:00 hoặc kho dự phòng (đề dùng được tới trước Tết Đinh Mùi, 2/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['thưởng Tết 2027', 'thưởng Tết Đinh Mùi', 'thưởng Tết Tây Ninh', 'thưởng Tết Bắc Ninh', 'thưởng Tết Cần Thơ', 'tháng lương 13', 'thưởng Tết có bắt buộc', 'chia tiền thưởng Tết', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['GẤP 6.000 LẦN', 'CÙNG 1 CÁI TẾT'], badge='THƯỞNG TẾT ĐINH MÙI', bia_anh=HCM,
    bia_hook_b=['THƯỞNG TẾT', 'ĐÃ CHIA HẾT?'], badge_b='CHƯA CẦM, ĐÃ TIÊU',
    bia_hook_c=['THƯỞNG TẾT', 'CÓ BẮT BUỘC?'], badge_c='LUẬT NÓI GÌ?',
    reel_hook='THƯỞNG TẾT CAO NHẤT 600 TRIỆU|THẤP NHẤT 100 NGHÌN???',
    fb_post=("Tết Đinh Mùi 2027: Tây Ninh dự kiến thưởng Tết cao nhất 600 triệu, thấp nhất 100 nghìn đồng/người (Sở Nội vụ, theo Tiền Phong).\n"
             "👉 Tết vừa rồi, thưởng bình quân cả nước 8,69 triệu – chưa tới 1 tháng lương bình quân (Bộ Nội vụ)\n👉 Ở Cần Thơ, khối FDI thưởng bình quân thấp hơn cả tư nhân và doanh nghiệp vốn Nhà nước chi phối\n"
             "Thưởng Tết nhà anh chị đủ mấy tháng chi tiêu?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: THƯỞNG TẾT CAO NHẤT 600 TRIỆU, THẤP NHẤT 100 NGHÌN (NV1 4/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
