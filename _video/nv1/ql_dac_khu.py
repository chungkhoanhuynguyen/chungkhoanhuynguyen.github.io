# -*- coding: utf-8 -*-
# NV1 6/12/2026 06:03 – VIDEO DÀI kênh chính "Đặc khu Vân Phong: ưu đãi 8,5%, thả nổi 15%, vay mua đất?" (KEY CH1412DK, đăng 14/12/2026 12:00)
# Lý do chọn: đối thủ "Đặc khu kinh tế Vân Phong 80.000 ha 2026: khác gì đặc khu 2018?" 52 nghìn view/tuần; Kết luận 128-KL/TW (20/11/2026).
# Điều ĐÃ quyết định: Bộ Chính trị ĐỒNG Ý CHỦ TRƯƠNG thành lập KKT đặc biệt Vân Phong (chưa có quyết định thành lập, chưa công bố diện tích/ranh giới khu mới).
#   Phường Vân Phong: mới lấy ý kiến người dân xong 1/12/2026, CHƯA thành lập. Không tìm thấy văn bản 2026 tạm dừng chuyển nhượng/tách thửa -> chỉ nói "em chưa thấy".
# Nguồn (mở trang gốc 6/12/2026):
#  - Bnews (TTXVN) 26/11/2026: Kết luận 128-KL/TW ngày 20/11/2026; BCT đồng ý chủ trương thành lập KKT đặc biệt Vân Phong; ưu đãi tối đa như KKT Dung Quất;
#    giao tiếp tục rà soát, hoàn thiện đề án; tỉnh phải công khai, minh bạch chính sách liên quan đời sống, quyền lợi người dân.
#  - Thanh Niên 21/11/2026: KKT Vân Phong lập năm 2006, hơn 150.000 ha, trong đó khoảng 80.000 ha mặt biển; phần đất liền thuộc Vạn Ninh cũ và Ninh Hòa; bài không nêu diện tích khu mới.
#  - Tuổi Trẻ 22/11/2026: không nêu diện tích; tỉnh còn phải đề xuất cơ chế, chính sách lên cấp trên.
#  - Tuổi Trẻ 1/12/2026: phường Vân Phong dự kiến gần 797 km2, khoảng 240.000 dân, nhập 5 xã Đại Lãnh, Tu Bông, Vạn Thắng, Vạn Ninh, Vạn Hưng + Đông Ninh Hòa + một phần Bắc Ninh Hòa, Ninh Hòa;
#    1/12 lấy ý kiến xong; tiếp theo HĐND xã, tỉnh, Bộ Nội vụ.
#  - CafeF 11/11/2026 (theo Hà Nội Mới, số DXS-FERI quý III/2026): lãi vay mua nhà cố định 12 tháng đầu phổ biến 8,5–11,5%/năm; sau ưu đãi thả nổi khoảng 13–15%/năm.
#  - Lần trước: SGGP 14/5/2018 (Vạn Thạnh tăng 10–100 lần so đầu 2017; UBND tỉnh tạm dừng chuyển mục đích, tách thửa, chuyển quyền SDĐ vùng Bắc Vân Phong);
#    VietNamNet 4/5/2019 (VB 4391 ngày 9/5/2018 bị chấm dứt hiệu lực, đóng băng gần 1 năm; nhiều lô trên dưới 100 triệu lên hàng tỷ);
#    VnExpress 16/6/2018 (hồ sơ đất đai Vạn Ninh từ 9/5 đến cuối 5/2018 giảm gần 80%; đất thôn Vĩnh Yên ~10 triệu/m2 hơn 1 tháng trước đã giảm gần một nửa, không ai mua);
#    VnEconomy 11/6/2018 (Quốc hội lùi thông qua luật đặc khu sang kỳ họp tháng 10/2018); TNCK 25/8/2018 (không xem xét tại kỳ họp tháng 10, để kỳ họp sau);
#    Dân trí 20/6/2019 (Quảng Ninh tạm dừng giao dịch đất Vân Đồn 3/5/2018; Phú Quốc dừng chuyển mục đích đất phân lô dưới 500 m2);
#    Người Lao Động 17/12/2019 (Vạn Thạnh, Vạn Thọ, Vạn Khánh: đất từ 25 triệu còn khoảng 7 triệu/m2; nhiều người vay ngân hàng đầu tư đổ nợ).
# TỰ TÍNH (giả định nhà Vinh, giấy ghi VÍ DỤ GIẢ ĐỊNH): lô 1,2 tỷ, Vinh có 400 triệu, vay 800 triệu, lương 20 triệu/tháng; 2 năm đầu chỉ tính lãi.
#   Năm 1 lãi 10% (trong khoảng 8,5–11,5%): 80 triệu/năm = 6,67 triệu/tháng. Năm 2 lãi 14% (giữa 13–15%): 112 triệu/năm = 9,33 triệu/tháng. Lãi 2 năm = 192 triệu.
#   Nếu giá giảm một nửa (như đất Vĩnh Yên 2018): bán được 600 triệu, trả nợ 800 -> mất trọn 400 triệu tự có + thêm 200 triệu, cộng 192 triệu lãi = 792 triệu.
#   797 km2 = 79.700 ha (gần 80.000 ha).
# Ông Lộc, Vinh, anh Bình là nhân vật hư cấu. Lãi vay mua nhà dùng làm mốc; vay mua đất nền có thể khác.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261206_0603'
KEY = 'CH1412DK'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

LOC = ('cuong', 'noi', 'worried'); LOC_S = ('cuong', 'noi', 'smile'); LOC_DT = ('cuong', 'dienthoai', 'worried')
VINH = ('hung', 'noi', 'worried'); VINH_S = ('hung', 'noi', 'smile'); VINH_DT = ('hung', 'dienthoai', 'smile'); VINH_R = ('hung', 'noi', 'relief')
HUY = ('huy', 'chitay', 'smile')

S = [
 dict(k='noti', ch='Mở đầu', cap=('TIN ĐẶC KHU VÂN PHONG', 'LÔ ĐẤT 1,2 TỶ, CỌC TRƯỚC 13/12'), cols=CR, noti=dict(gio='20:15', ngay='Thứ Bảy 28/11', items=[
        ('Tin tức', 'Tóm tắt theo Thanh Niên · 21/11/2026', 'Bộ Chính trị đồng ý chủ trương thành lập Khu kinh tế đặc biệt Vân Phong', V_),
        ('Tin nhắn', 'Anh Bình (đất Vạn Ninh)', 'Lô gần vườn nhà em, 1,2 tỷ. Cọc trước 13/12 nha', R_)]),
      say=("Anh chị có dám vay tám trăm triệu để mua một lô đất, chỉ vì nghe tin đặc khu sắp về? Tối thứ Bảy, máy Vinh hiện hai tin. Một tin báo: Bộ Chính trị đồng ý chủ trương thành lập Khu kinh tế đặc biệt Vân Phong ở Khánh Hòa. Một tin của anh Bình, cò đất ở quê, tức người dắt mối mua bán đất: lô đất nền một tỷ hai trăm triệu, cọc trước ngày mười ba tháng mười hai.")),
 dict(k='bignum', short=True, anh=HCM, cap=('NĂM ĐẦU 8,5% ĐẾN 11,5%', 'SAU ĐÓ 13% ĐẾN 15%'), cols=CR,
      value=15, fmt='{:,.0f}', unit='%', top='LÃI VAY MUA NHÀ THẢ NỔI SAU ƯU ĐÃI, MỨC CAO · QUÝ III/2026',
      sub='Ưu đãi 12 tháng đầu 8,5% đến 11,5%; sau đó 13% đến 15% · DXS-FERI, theo CafeF 11/11/2026', col=R_,
      say=("Vay thì lãi bao nhiêu? Quý ba năm nay, năm đầu ngân hàng giữ lãi thấp, khoảng tám phẩy năm đến mười một phẩy năm phần trăm. Hết năm đầu, lãi thả nổi, tức đổi theo thị trường, lên tới mười lăm phần trăm. Đây là lãi vay mua nhà; vay mua đất nền em chưa thấy số công bố.")),
 D3('pk', LOC_DT, None, 'SÁNG THỨ BẢY 28/11 · VƯỜN XOÀI', ('NGƯỜI CHÀO BÁN ĐẤT CHO CON', 'CŨNG HỎI MUA VƯỜN CỦA BỐ'),
    ("Và điều lạ nhất: sáng hôm ấy, cũng chính anh Bình vừa vào vườn hỏi mua đất của bố Vinh. Cuối phim em gửi anh chị một phép thử năm phút.")),
 D3('pk', LOC_DT, None, 'SÁNG THỨ BẢY 28/11 · NHÀ ÔNG LỘC, VẠN NINH', ('ÔNG LỘC, 57 TUỔI', 'MẢNH VƯỜN XOÀI Ở VẠN NINH'),
    ("Em, Huy Nguyễn, kể chuyện nhà ông Lộc. Nhân vật hư cấu, số liệu thật. Ông Lộc năm mươi bảy tuổi, có mảnh vườn xoài ở Vạn Ninh, sát vịnh Vân Phong. Con trai ông, Vinh, hai mươi chín tuổi, làm ở Thành phố Hồ Chí Minh.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Chữ "chủ trương" trên tin', V_), ('2. Con số "80.000 ha"', V_), ('3. Tấm bảng "BÁN ĐẤT" cũ', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, hai chữ chủ trương trên tin. Hai, con số tám mươi nghìn héc ta anh Bình nhắc mãi. Ba, tấm bảng bán đất cũ ở góc vườn bên cạnh.")),
 # ---- Chương 1
 dict(k='call', ch='Chương 1 – Anh Bình về xóm', cap=('"ĐẶC KHU 80.000 HA', 'VƯỜN CHÚ NẰM TRONG ĐÓ"'), cols=CC, moc=True, call=dict(ten='Anh Bình', phu='Đang gọi', mau=V_, loi=[
        'Đặc khu 80.000 ha về rồi chú', 'Vườn chú nằm trong đó', 'Chú bán thì con trả giá tốt']),
      say=("Chiều đó anh Bình gọi lại. Anh nói đặc khu tám mươi nghìn héc ta về rồi, vườn của chú nằm gọn trong đó, chú bán thì anh trả giá tốt.")),
 D3('pk', LOC_DT, None, 'TỐI THỨ BẢY · ÔNG LỘC GỌI CON', ('"CÓ NGƯỜI HỎI MUA VƯỜN', 'BỐ CHƯA BIẾT TÍNH SAO"'),
    ("Tối đó ông gọi Vinh, kể có người hỏi mua vườn. Vinh thì sáng mắt: chính anh Bình vừa nhắn anh về một lô đất nền gần nhà. Anh bảo bố cứ giữ vườn, để anh mua thêm lô ấy."), nguoc=True),
 dict(k='chat', cap=('"LÔ 150 M2, 1,2 TỶ', 'SAU TẾT GIÁ KHÁC"'), cols=CR, moc=True, chat=dict(ten='Anh Bình (đất Vạn Ninh)', tv='Đang hoạt động', gio='21:05', mau=R_, msgs=[
        ('Anh Bình', 'Lô 150 m2 sát đường, 1,2 tỷ'),
        ('Anh Bình', 'Đặc khu về rồi, sau Tết giá khác'),
        ('me', 'Em tính rồi báo anh')]),
      say=("Anh Bình nhắn: lô một trăm năm mươi mét vuông, sát đường, một tỷ hai trăm triệu, sau Tết giá sẽ khác. Đất nền là lô đất trống đã chia sẵn để xây nhà.")),
 dict(k='giay', cap=('CÓ 400 TRIỆU', 'MUỐN VAY THÊM 800 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='KẾ HOẠCH CỦA VINH (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính', dau='VÍ DỤ', dieu=[
        ('Giá lô đất anh Bình chào', '1,2 TỶ'), ('Tiền tiết kiệm Vinh có', '400 TRIỆU'), ('Phần phải vay thêm', '800 TRIỆU'), ('Lương Vinh', '20 TRIỆU MỖI THÁNG')]),
      say=("Em giả định Vinh có bốn trăm triệu tiết kiệm sau sáu năm đi làm, lương hai mươi triệu mỗi tháng. Muốn mua lô đất, anh phải vay thêm tám trăm triệu.")),
 D3('pk', LOC, None, 'GỌI VIDEO · GÓC VƯỜN', ('TẤM BẢNG "BÁN ĐẤT"', 'CHỮ ĐÃ PHAI'),
    ("Vinh gọi video về nhà. Ông Lộc không nói gì, chỉ quay điện thoại ra góc vườn bên cạnh: một tấm bảng bán đất, chữ đã phai. Ông bảo tấm bảng ấy treo từ hồi con còn học đại học.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Điều đã được quyết định thật', cap=('KẾT LUẬN 128-KL/TW', 'NGÀY 20/11/2026'), cols=CC, moc=True, giay=dict(
        tieu_de='KẾT LUẬN CỦA BỘ CHÍNH TRỊ VỀ VÂN PHONG', so='Theo Bnews (TTXVN) 26/11/2026', dau='TIN THẬT', dieu=[
        ('Số văn bản', '128-KL/TW'), ('Ngày ký', '20/11/2026'), ('Nội dung', 'ĐỒNG Ý CHỦ TRƯƠNG THÀNH LẬP'), ('Ưu đãi', 'MỨC TỐI ĐA NHƯ KKT DUNG QUẤT')]),
      say=("Điều gì đã quyết thật? Ngày hai mươi tháng mười một, Bộ Chính trị ra Kết luận số một trăm hai mươi tám, đồng ý chủ trương thành lập Khu kinh tế đặc biệt Vân Phong. Khu được ưu đãi tối đa như Khu kinh tế Dung Quất ở Quảng Ngãi. Ưu đãi ở đây là giảm thuế, giảm tiền thuê đất cho doanh nghiệp vào khu, không phải cho người mua lô đất.")),
 D3('vp', VINH_DT, None, 'TRƯA THỨ HAI 30/11 · CHỖ LÀM CỦA VINH', ('"BỘ CHÍNH TRỊ ĐỒNG Ý RỒI', 'VẬY LÀ CHẮC CHẮN?"'),
    ("Trưa thứ Hai, Vinh đọc đi đọc lại bản tin. Bộ Chính trị đã đồng ý, anh nghĩ, vậy là chắc rồi.")),
 dict(k='noti', cap=('PHƯỜNG VÂN PHONG', 'VỪA LẤY Ý KIẾN XONG'), cols=CC, moc=True, noti=dict(gio='18:40', ngay='Thứ Ba 1/12', items=[
        ('Tin tức', 'Tóm tắt theo Tuổi Trẻ · 1/12/2026', 'Hoàn thành lấy ý kiến người dân về thành lập phường Vân Phong', V_),
        ('Tin tức', 'Tóm tắt theo Tuổi Trẻ · 1/12/2026', 'Dự kiến nhập 5 xã Đại Lãnh, Tu Bông, Vạn Thắng, Vạn Ninh, Vạn Hưng và một phần Ninh Hòa', V_)]),
      say=("Tối thứ Ba lại có tin mới. Khánh Hòa vừa lấy ý kiến người dân xong về việc lập phường Vân Phong, gộp năm xã phía bắc, trong đó có xã Vạn Ninh của ông Lộc. Sau đó còn phải qua hội đồng nhân dân và Bộ Nội vụ.")),
 dict(k='chat', cap=('"LÊN PHƯỜNG RỒI', 'LÔ BÊN CẠNH CÓ NGƯỜI ĐẶT"'), cols=CR, moc=True, chat=dict(ten='Anh Bình (đất Vạn Ninh)', tv='Đang hoạt động', gio='19:20', mau=R_, msgs=[
        ('Anh Bình', 'Thấy chưa em, lên phường rồi'),
        ('Anh Bình', 'Lô bên cạnh có người đặt rồi'),
        ('Anh Bình', 'Em quyết sớm, anh giữ cho')]),
      say=("Ít phút sau, anh Bình nhắn: lên phường rồi em, lô bên cạnh có người đặt, quyết sớm anh giữ cho.")),
 # ---- Chương 3
 dict(k='call', ch='Chương 3 – Cú lật: người bán cũng là người hỏi mua', cap=('"ANH BÌNH LẠI HỎI', 'MUA VƯỜN CỦA BỐ"'), cols=CR, moc=True, call=dict(ten='Bố', phu='Đang gọi', mau=V_, loi=[
        'Anh Bình lại hỏi mua vườn bố', 'Bảo bố bán gấp trước Tết', 'Sao vừa bán đất cho con lại mua đất của bố?']),
      say=("Tối thứ Năm, ông Lộc gọi. Anh Bình lại vào hỏi mua vườn, giục ông bán gấp trước Tết. Ông hỏi con: người vừa chào bán đất cho con, sao lại muốn mua đất của bố?")),
 D3('pk', LOC, VINH, 'THỨ BẢY 5/12 · VINH VỀ QUÊ', ('"LẦN NÀY KHÁC RỒI BỐ"', '"ĐỂ BỐ KỂ CON NGHE"'),
    ("Thứ Bảy, Vinh về quê. Người đứng ở cả hai đầu cuộc mua bán kiếm tiền khi đất sang tay, giá sau đó ra sao là chuyện người mua cuối. Nhưng Vinh vẫn nói: lần này khác rồi bố, Bộ Chính trị đồng ý rồi. Ông Lộc rót trà: năm đó cũng có người nói y như vậy. Để bố kể con nghe chuyện năm hai nghìn không trăm mười tám."), nguoc=True),
 # ---- Chương 4
 dict(k='giay', ch='Chương 4 – Lần trước: cơn sốt đặc khu 2018', cap=('VẠN THẠNH ĐẦU 2018', 'GIÁ ĐẤT TĂNG 10 ĐẾN 100 LẦN'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · BẮC VÂN PHONG 2018', so='SGGP 14/5/2018 · VietNamNet 4/5/2019', dau='ĐÃ XẢY RA', dieu=[
        ('Đất ven biển xã Vạn Thạnh', 'TĂNG 10 ĐẾN 100 LẦN'), ('So với lúc', 'ĐẦU NĂM 2017'), ('Nhiều lô trước sốt', 'TRÊN DƯỚI 100 TRIỆU'), ('Lúc đỉnh sốt', 'HÀNG TỶ ĐỒNG')]),
      say=("Đầu năm hai nghìn không trăm mười tám, dự luật đặc khu cho Vân Đồn, Bắc Vân Phong và Phú Quốc sắp ra Quốc hội. Ở ven biển xã Vạn Thạnh, giá đất được báo tăng từ mười đến một trăm lần so với đầu năm trước.")),
 dict(k='noti', cap=('THÁNG 5/2018', 'BA NƠI CÙNG TẠM DỪNG'), cols=CR, moc=True, noti=dict(gio='08:00', ngay='Tháng 5/2018', items=[
        ('Tin 3/5/2018', 'Quảng Ninh', 'Tạm dừng giao dịch, chuyển mục đích sử dụng đất ở Vân Đồn', R_),
        ('Tin 14/5/2018', 'Khánh Hòa', 'Tạm dừng chuyển nhượng, tách thửa vùng Bắc Vân Phong', R_),
        ('Tin 2018', 'Phú Quốc', 'Dừng chuyển mục đích đất phân lô dưới 500 m2', V_)]),
      say=("Rồi sang tháng năm, Quảng Ninh tạm dừng giao dịch đất ở Vân Đồn, Khánh Hòa tạm dừng chuyển nhượng, tách thửa ở Bắc Vân Phong. Tách thửa là chia một mảnh lớn thành nhiều lô nhỏ để bán.")),
 dict(k='noti', cap=('11/6/2018 QUỐC HỘI', 'LÙI THÔNG QUA LUẬT ĐẶC KHU'), cols=CR, moc=True, noti=dict(gio='09:30', ngay='Năm 2018', items=[
        ('Tin 11/6/2018', 'Theo VnEconomy', 'Quốc hội đồng ý lùi thông qua luật đặc khu sang kỳ họp tháng 10', R_),
        ('Tin 25/8/2018', 'Theo Tin nhanh chứng khoán', 'Kỳ họp tháng 10 chưa xem xét dự án luật đặc khu', R_)]),
      say=("Ngày mười một tháng sáu năm ấy, Quốc hội biểu quyết lùi thông qua luật đặc khu sang kỳ họp tháng mười. Cuối tháng tám, dự luật lại được hoãn tiếp.")),
 dict(k='giay', cap=('HỒ SƠ ĐẤT ĐAI VẠN NINH', 'GIẢM GẦN 80% SAU 9/5/2018'), cols=CR, moc=True, giay=dict(
        tieu_de='VẠN NINH SAU LỆNH TẠM DỪNG · 2018', so='Theo VnExpress 16/6/2018', dau='ĐÃ XẢY RA', dieu=[
        ('Hồ sơ đất đai, 9/5 đến cuối 5/2018', 'GIẢM GẦN 80%'), ('Đất thôn Vĩnh Yên, hơn 1 tháng trước', 'KHOẢNG 10 TRIỆU/M2'), ('Giữa tháng 6/2018', 'GIẢM GẦN MỘT NỬA'), ('Lệnh tạm dừng từ', '9/5/2018')]),
      say=("Theo VnExpress giữa tháng sáu năm ấy, hồ sơ đất đai ở Vạn Ninh giảm gần tám mươi phần trăm chỉ trong mấy tuần. Đất ở thôn Vĩnh Yên, hơn một tháng trước chào khoảng mười triệu đồng một mét vuông, đã giảm gần một nửa.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: cùng vùng Vạn Ninh', V_), ('Giống: trên nền KKT lập 2006', V_), ('Khác: nay chưa có lệnh tạm dừng', G_), ('Khác: nêu rõ ưu đãi Dung Quất', G_)],
      say=("So với lần trước, hai điểm giống: cùng vùng Vạn Ninh, cùng trên nền Khu kinh tế Vân Phong có từ năm hai nghìn không trăm lẻ sáu. Khu kinh tế là vùng doanh nghiệp vào đầu tư được ưu đãi; đặc khu là nơi áp cơ chế riêng, cao hơn khung chung. Khác một: ưu đãi lần này đã nêu rõ, tối đa như Dung Quất. Khác hai: năm hai nghìn không trăm mười tám, tỉnh ra lệnh tạm dừng chuyển nhượng, tách thửa; lúc làm video, em chưa thấy văn bản tạm dừng nào như vậy.")),
 # ---- Chương 5
 D3('vp', HUY, VINH, 'TỐI THỨ HAI 7/12 · VĂN PHÒNG', ('"CỌC TRƯỚC NGÀY 13', 'EM CÓ NÊN VAY KHÔNG?"'),
    ("Tối thứ Hai, Vinh ghé văn phòng em. Anh hỏi: hạn cọc là ngày mười ba, giờ có nên vay không? Em không trả lời nên hay không. Em bảo anh nhìn lại ba chi tiết, theo đúng thứ tự, rồi tự quyết."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, VINH, 'CHI TIẾT 1 · CHỮ "CHỦ TRƯƠNG"', ('CHI TIẾT 1: "CHỦ TRƯƠNG"', 'CHƯA PHẢI QUYẾT ĐỊNH THÀNH LẬP'),
    ("Chi tiết một, hai chữ chủ trương. Kết luận ngày hai mươi tháng mười một là đồng ý hướng đi, giao các cơ quan tiếp tục hoàn thiện đề án. Báo chưa nêu diện tích hay ranh giới khu mới. Quyết định thành lập và quy hoạch, tức bản đồ Nhà nước định mảnh đất nào dùng làm gì, vẫn ở phía trước."), nguoc=True),
 D3('vp', HUY, VINH, 'CHI TIẾT 2 · CON SỐ 80.000 HA', ('CHI TIẾT 2: 80.000 HA', 'PHẦN LỚN LÀ MẶT BIỂN'),
    ("Chi tiết hai, con số tám mươi nghìn héc ta. Theo Thanh Niên, Khu kinh tế Vân Phong lập năm hai nghìn không trăm lẻ sáu rộng hơn một trăm năm mươi nghìn héc ta, trong đó khoảng tám mươi nghìn héc ta là mặt biển. Phường Vân Phong dự kiến cũng gần tám mươi nghìn héc ta, nhưng là phường chưa thành lập, không phải đặc khu. Con số lớn ấy chưa nói gì về giá lô đất.")),
 D3('vp', HUY, VINH_R, 'CHI TIẾT 3 · TẤM BẢNG CŨ', ('CHI TIẾT 3: TẤM BẢNG CŨ', 'TREO VÌ KHÔNG CÓ NGƯỜI MUA'),
    ("Chi tiết ba, tấm bảng bán đất cũ. Sau lệnh tạm dừng năm hai nghìn không trăm mười tám, đất thôn Vĩnh Yên giảm gần một nửa mà không ai mua; khoảng một năm sau, tỉnh mới thống nhất gỡ. Cuối năm hai nghìn không trăm mười chín, người trong nghề kể với báo Người Lao Động: đất ở Vạn Thạnh, Vạn Thọ, Vạn Khánh từ hai mươi lăm triệu xuống khoảng bảy triệu đồng một mét vuông. Tấm bảng ở góc vườn là của một người mua lúc đỉnh, đến giờ chưa bán được."), nguoc=True),
 dict(k='giay', cap=('LÃI HAI NĂM ĐẦU', 'GẦN 200 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='PHÉP TÍNH CỦA VINH (VÍ DỤ GIẢ ĐỊNH)', so='Em mượn mức lãi vay mua nhà (DXS-FERI) làm mốc · vay 800 triệu, chưa tính gốc', dau='VÍ DỤ', dieu=[
        ('Năm 1, lãi 10%', '80 TRIỆU'), ('Năm 1, mỗi tháng', 'GẦN 6,7 TRIỆU'), ('Năm 2, lãi thả nổi 14%', '112 TRIỆU'), ('Năm 2, mỗi tháng', 'HƠN 9,3 TRIỆU')]),
      say=("Vay tám trăm triệu, năm đầu em giả định lãi mười phần trăm, tức gần sáu triệu bảy trăm nghìn mỗi tháng. Năm hai, lãi thả nổi em lấy mười bốn phần trăm, thành hơn chín triệu ba trăm nghìn mỗi tháng, gần nửa lương Vinh. Đó là chưa tính gốc: vay mười năm thì mỗi tháng trả thêm gần sáu triệu bảy trăm nghìn tiền gốc. Em mượn lãi vay mua nhà làm mốc; vay mua đất nền thường khó hơn, lãi có thể cao hơn. Cộng cả gốc, năm hai mỗi tháng trả khoảng mười sáu triệu, gần hết lương Vinh.")),
 dict(k='bignum', short=True, anh=HCM, cap=('GIẢ ĐỊNH GIÁ GIẢM MỘT NỬA', 'MẤT GẦN 800 TRIỆU'), cols=CR, moc=True,
      value=792, fmt='{:,.0f}', unit=' TRIỆU', top='GIẢ ĐỊNH: GIÁ LÔ ĐẤT GIẢM MỘT NỬA SAU 2 NĂM · VINH MẤT BAO NHIÊU · EM TỰ TÍNH',
      sub='Bán 600 triệu, trả nợ 800 triệu: mất 400 triệu tự có, bù thêm 200 triệu, cộng 192 triệu lãi', col=R_,
      say=("Em giả định giá giảm một nửa, mức từng xảy ra ở thôn Vĩnh Yên chỉ sau hơn một tháng năm hai nghìn không trăm mười tám. Lô đất còn sáu trăm triệu. Bán đi vẫn thiếu hai trăm triệu để trả nợ, bốn trăm triệu tiết kiệm mất trắng. Cộng gần hai trăm triệu tiền lãi hai năm, Vinh mất gần tám trăm triệu, gấp đôi tiền dành dụm sáu năm. Điều này nghĩa là gì với túi tiền anh chị? Khi vay, có thể mất nhiều hơn số tiền mình bỏ ra.")),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'TIN THẬT, NHƯNG CHƯA PHẢI GIÁ'), cols=CC, moc=True,
      items=[('Chủ trương chưa là thành lập', V_), ('80.000 ha phần lớn là biển', V_), ('Có lúc muốn bán, chẳng ai mua', V_)],
      say=("Ghép lại, tin đặc khu là thật. Nhưng câu hỏi đúng không phải đặc khu có về không, mà là nếu hai năm nữa lô đất chưa bán được, nhà mình có trả nổi tiền lãi bằng lương hay không.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà ông Lộc', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ ÔNG LỘC'), cols=CC, moc=True,
      cards=[('CON ĐƯỜNG 1', 'Chờ quyết định thành lập', 'Xem ranh giới, quy hoạch'), ('CON ĐƯỜNG 2', 'Chỉ dùng tiền sẵn có', 'Không vay theo tin'), ('CON ĐƯỜNG 3', 'Nếu vay, tính lãi 15%', 'Lương trả nổi mới làm')],
      say=("Nhà ông Lộc có ba con đường. Một, chờ quyết định thành lập, rồi lên xã hỏi quy hoạch của chính mảnh đất định mua hay bán. Hai, nếu vẫn muốn mua, chỉ dùng tiền sẵn có. Ba, nếu vay, tính lãi ở mức mười lăm phần trăm, và chỉ làm khi lương trả nổi mà không trông vào bán lại.")),
 dict(k='chat', cap=('"EM CHƯA CỌC', 'EM ĐỢI VĂN BẢN"'), cols=CC, moc=True, chat=dict(ten='Anh Bình (đất Vạn Ninh)', tv='Đang hoạt động', gio='21:45', mau=G_, msgs=[
        ('me', 'Em chưa cọc anh nhé'),
        ('me', 'Em đợi quyết định thành lập và quy hoạch'),
        ('Anh Bình', 'Ừ, sau đừng tiếc nha em')]),
      say=("Tối đó, Vinh nhắn anh Bình: em chưa cọc, em đợi quyết định thành lập và quy hoạch đã. Anh Bình trả lời gọn: ừ, sau đừng tiếc nha em.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'LƯƠNG TRẢ NỔI LÃI KHÔNG?'), cols=CC, moc=True,
      items=[('A. Trả lãi xong, chi tiêu vẫn đủ', G_), ('B. Phải cắt chi tiêu mới trả', V_), ('C. Phải vay thêm, bán thêm', R_)],
      say=("Phép thử cho nhà mình. Lấy khoản định vay nhân mười lăm phần trăm, chia mười hai, ra tiền lãi mỗi tháng. Giả sử một năm liền lô đất chưa bán được. A, trả lãi xong, chi tiêu vẫn đủ. B, trả được nhưng phải cắt chi tiêu. C, phải vay thêm hoặc bán tài sản khác. Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'VỀ VÂN PHONG'), cols=CC, moc=True,
      items=[('Quyết định thành lập, ranh giới', V_), ('Nghị quyết lập phường Vân Phong', V_), ('Thông báo về tách thửa', V_)],
      say=("Ba điều nên theo dõi. Một, quyết định thành lập khu kinh tế đặc biệt, kèm diện tích và ranh giới chính thức. Hai, biểu quyết về việc lập phường Vân Phong. Ba, thông báo của tỉnh về chuyển nhượng, tách thửa.")),
 D3('cf', LOC_S, VINH_S, 'THỨ BẢY 12/12 · QUÁN NƯỚC ĐẦU XÓM', ('VƯỜN XOÀI VẪN ĐÓ', 'SỔ TIẾT KIỆM VẪN ĐÓ'),
    ("Thứ Bảy tuần sau, hai bố con ngồi quán nước đầu xóm, nhìn sang tấm bảng bán đất cũ. Vườn xoài vẫn đó, sổ tiết kiệm của Vinh vẫn đó. Ông Lộc cười: đất không chạy đi đâu, chỉ có tiền lãi là chạy mỗi ngày."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('ĐẤT ĐAI, LÃI VAY, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Tin đất đai, lãi vay', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin đất đai, lãi vay và vĩ mô cập nhật mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Muốn tính thử khoản vay nhà mình, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'LƯƠNG TRẢ NỔI LÃI KHÔNG?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: nếu vay mua đất mà một năm liền chưa bán được, nhà anh chị ở mức nào? A, trả lãi xong vẫn đủ chi tiêu. B, phải cắt chi tiêu. Hay C, phải vay thêm, bán thêm?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Đặc Khu Vân Phong 2026: Vay Mua Đất Nền, Lần Này Khác 2018?'
MT = ("Ngày 20/11/2026, Bộ Chính trị đồng ý chủ trương thành lập Khu kinh tế đặc biệt Vân Phong (Khánh Hòa). Ông Lộc có mảnh vườn ở Vạn Ninh; con trai là Vinh muốn vay 800 triệu mua lô đất nền 1,2 tỷ mà anh Bình chào, cọc trước 13/12. Lãi vay mua nhà, dùng làm mốc (chưa có số công bố cho vay mua đất nền): ưu đãi năm đầu 8,5–11,5%, hết ưu đãi thả nổi 13–15%. Ba chi tiết, lần trước (cơn sốt đặc khu 2018) và một phép thử 5 phút. Ông Lộc, Vinh, anh Bình là nhân vật hư cấu; số liệu là thật. Video không khuyến nghị mua hay bán đất.\n\n"
      "Nguồn số liệu:\n"
      "• Bnews (TTXVN) 26/11/2026: Kết luận 128-KL/TW ngày 20/11/2026 của Bộ Chính trị – đồng ý chủ trương thành lập Khu kinh tế đặc biệt Vân Phong, ưu đãi tối đa như KKT Dung Quất; giao tiếp tục rà soát, hoàn thiện đề án; tỉnh phải công khai, minh bạch chính sách\n"
      "• Thanh Niên 21/11/2026: Bộ Chính trị đồng ý chủ trương thành lập KKT đặc biệt Vân Phong; KKT Vân Phong thành lập năm 2006, hơn 150.000 ha, trong đó khoảng 80.000 ha mặt biển\n"
      "• Tuổi Trẻ 22/11/2026: tỉnh còn phải đề xuất cơ chế, chính sách lên cấp trên; bài không nêu diện tích khu mới\n"
      "• Tuổi Trẻ 1/12/2026: hoàn thành lấy ý kiến về phường Vân Phong (dự kiến gần 797 km2, khoảng 240.000 dân; gộp Đại Lãnh, Tu Bông, Vạn Thắng, Vạn Ninh, Vạn Hưng, Đông Ninh Hòa và một phần Bắc Ninh Hòa, Ninh Hòa); bước tiếp theo HĐND xã, tỉnh, Bộ Nội vụ\n"
      "• CafeF 11/11/2026 (theo Hà Nội Mới, số liệu DXS-FERI quý III/2026): lãi vay mua nhà cố định 12 tháng đầu phổ biến 8,5–11,5%/năm; sau ưu đãi thả nổi khoảng 13–15%/năm\n"
      "• Lần trước – SGGP 14/5/2018: đất ven biển xã Vạn Thạnh tăng 10–100 lần so với đầu 2017; UBND tỉnh Khánh Hòa tạm dừng chuyển mục đích, tách thửa, chuyển quyền sử dụng đất vùng Bắc Vân Phong\n"
      "• VietNamNet 4/5/2019: chấm dứt hiệu lực văn bản 4391 ngày 9/5/2018 sau gần 1 năm đóng băng; nhiều lô trên dưới 100 triệu lên hàng tỷ đồng lúc sốt\n"
      "• VnExpress 16/6/2018: hồ sơ đất đai ở Vạn Ninh từ 9/5 đến cuối tháng 5/2018 giảm gần 80%; đất thôn Vĩnh Yên khoảng 10 triệu/m2 hơn một tháng trước đã giảm gần một nửa, không ai mua; nhà đầu tư Hà Nội hơn 10 lô, mỗi lô 3–5 tỷ, chưa bán được\n"
      "• VnEconomy 11/6/2018: Quốc hội lùi thông qua dự án luật đặc khu sang kỳ họp tháng 10/2018; Tin nhanh chứng khoán 25/8/2018: kỳ họp tháng 10 chưa xem xét, để hoàn chỉnh thông qua ở kỳ họp sau\n"
      "• Dân trí 20/6/2019: Quảng Ninh tạm dừng giao dịch, chuyển mục đích đất ở Vân Đồn (3/5/2018); Phú Quốc dừng chuyển mục đích đất phân lô dưới 500 m2\n"
      "• Người Lao Động 17/12/2019: đất Vạn Thạnh, Vạn Thọ, Vạn Khánh từ 25 triệu còn khoảng 7 triệu đồng/m2; nhiều người vay ngân hàng đầu tư đất đổ nợ\n"
      "• Em tự tính (ví dụ giả định nhà Vinh: lô 1,2 tỷ, có 400 triệu, vay 800 triệu, lương 20 triệu/tháng, 2 năm đầu chỉ tính lãi): năm 1 lãi 10% = 80 triệu (6,67 triệu/tháng); năm 2 lãi 14% = 112 triệu (9,33 triệu/tháng); lãi 2 năm 192 triệu; gốc nếu vay 10 năm: 800 triệu ÷ 120 tháng ≈ 6,67 triệu/tháng; năm 2 gốc + lãi ≈ 6,67 + 9,33 = 16 triệu/tháng (80% lương giả định). Nếu giá giảm một nửa còn 600 triệu: mất 400 triệu tự có + 200 triệu bù nợ + 192 triệu lãi = 792 triệu. 797 km2 = 79.700 ha. Lãi vay mua nhà dùng làm mốc; vay mua đất nền có thể khác. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Tin đất đai, lãi vay, vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính thử khoản vay nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-14', gio_goi_y='12:00', gio='12:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 14/12 đã đủ thì chuyển 15/12 12:00 hoặc kho dự phòng (đề dùng được tới khi có quyết định thành lập KKT đặc biệt Vân Phong)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['đặc khu Vân Phong', 'khu kinh tế đặc biệt Vân Phong', 'Kết luận 128-KL/TW', 'đất nền Vạn Ninh', 'sốt đất đặc khu 2018', 'phường Vân Phong', 'lãi vay mua nhà', 'vay mua đất', 'Khánh Hòa', 'chứng khoán Huy Nguyễn'],
    bia_hook=['NĂM ĐẦU 8,5%', 'SAU 13 ĐẾN 15%'], badge='VAY ĐÓN TIN ĐẶC KHU', bia_anh=HCM,
    bia_hook_b=['VƯỜN XOÀI', 'BÁN HAY GIỮ?'], badge_b='CÒ ĐẤT ĐÃ VỀ XÓM',
    bia_hook_c=['80.000 HA', 'THẬT KHÔNG???'], badge_c='ĐẤT NỀN VẠN NINH',
    reel_hook='TIN ĐẶC KHU VÂN PHONG|VAY 800 TRIỆU MUA ĐẤT NỀN???',
    fb_post=("Ngày 20/11/2026, Bộ Chính trị đồng ý chủ trương thành lập Khu kinh tế đặc biệt Vân Phong (Kết luận 128-KL/TW, theo Bnews).\n"
             "👉 Lãi vay mua nhà: ưu đãi năm đầu 8,5–11,5%, hết ưu đãi thả nổi 13–15% (DXS-FERI, theo CafeF)\n👉 Lần trước 2018: Khánh Hòa tạm dừng chuyển nhượng, tách thửa vùng Bắc Vân Phong; hồ sơ đất đai Vạn Ninh giảm gần 80% (VnExpress)\n"
             "Nếu vay mua đất mà một năm chưa bán được, lương nhà anh chị trả nổi lãi không?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: ĐẶC KHU VÂN PHONG, VAY MUA ĐẤT NỀN? (NV1 6/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
