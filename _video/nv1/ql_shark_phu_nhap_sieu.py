# -*- coding: utf-8 -*-
# NV1 14/12/2026 – VIDEO DÀI kênh chính, ĐẦU LOẠT "Shark Phú" (anh Huy giao): "Shark Phú: Xuất Khẩu Tăng 31% Mà Nhập Siêu 7,8 Tỷ USD?" (KEY CH1812SP, đăng 18/12/2026 10:00)
# LỜI NGƯỜI THẬT (nghe lại 14/12/2026): clip _video/nguon/sharkphu_1112/c1_nhapsieu.mp4 (14,8 giây = phút 05:07–05:22 bản gốc), ffmpeg -> wav 16 kHz mono,
#   faster-whisper 'small' + 'medium' (tiếng Việt, beam 5), đối chiếu bản máy nghe loi_thoai.txt. Trích NGUYÊN VĂN 2 câu (cả 3 bản nghe khớp, 'chúng ta' có ở 2/3 bản):
#   (1) clip 6,4–10,5 s ≈ gốc 05:13–05:18: "Xuất khẩu tăng rất là mạnh, nhưng mà thay vì xuất siêu thì chúng ta lại nhập siêu."
#   (2) clip 11,6–14,6 s ≈ gốc 05:19–05:22: "Đấy là rất là ngược đời."
#   Nguồn lời: Shark Phú – Diễn đàn Kinh tế tư nhân Việt Nam 2026, khu vực miền Bắc, Hà Nội 2/10/2026. KHÔNG ảnh/mặt ông (thẻ giấy). Ý 14:27–15:52 (giá dầu, giá đầu vào tăng) chỉ có trong bản máy nghe loi_thoai.txt (14:38 "giá xăng dầu tăng", 15:40 "giá đầu vào tăng rất mạnh") – chỉ nhắc gián tiếp, không trích nguyên văn.
# Nguồn số (đã mở trang gốc 14/12/2026):
#  - Báo Đấu thầu 3/12/2026 (Cục Thống kê): 11T/2026 XK 564,68 tỷ USD +31,0%; NK 572,49 tỷ +39,5%; nhập siêu 7,81 tỷ (cùng kỳ 2025 xuất siêu 20,63 tỷ);
#    XK khu vực trong nước 103,66 tỷ +9,0% (18,4%); FDI kể cả dầu thô 461,02 tỷ +37,3% (81,6%); NK trong nước 146,37 tỷ +23,7%; FDI 426,12 tỷ +45,9%;
#    trong nước nhập siêu 42,71 tỷ; FDI xuất siêu 34,90 tỷ; nhập tư liệu sản xuất 538,71 tỷ = 94,1% tổng nhập.
#  - Báo Đầu tư 3/12/2026 (Bộ Tài chính): (KHÔNG dùng số đỉnh 21,88 giữa tháng 8 – khác nguồn) xuất siêu 3 tháng liền từ tháng 9; tháng 11 XK 65,31 tỷ, NK 61,08 tỷ.
#  - Nhà Đầu tư, đăng lại trên VCCI 4/12/2026 (Cục Thống kê): xuất siêu tháng 9: 1,27; tháng 10: 7,31; tháng 11: 4,24 tỷ USD; nhóm máy tính, điện tử, linh kiện: XK 178,42 tỷ +83,9%, NK 243,57 tỷ +78,5%.
#  - Thuế & Hải quan Online 7/12/2026 (Cục Hải quan, sơ bộ 11T): NK máy tính, điện tử, linh kiện 243,57 tỷ +78,5%; máy móc thiết bị 67,2 tỷ +22,6%; xăng dầu 11,17 tỷ +80,5%, lượng 9,94 triệu tấn +10,2%.
#  - Báo Đấu thầu 3/9/2026 (Cục Thống kê): 8T/2026 XK 374,84 tỷ +22,4%; NK 395,3 tỷ +35,3%; nhập siêu 20,46 tỷ (số chính thức gần nhất khi Shark Phú nói 2/10).
#  - Thị trường Tài chính Tiền tệ 26/1/2026 và 11/12/2026: giá bán USD Vietcombank 26.368 (10:00 26/1) và 26.260 (9:30 11/12) đồng.
#  - Lần trước: Báo Đấu thầu 28/12/2015 (Tổng cục trưởng TCTK): nhập siêu 2015 ước 3,2 tỷ, chấm dứt 3 năm xuất siêu liên tiếp; trên 80% kim ngạch nhập là nguyên, nhiên, vật liệu cho sản xuất;
#    VietnamNet 29/12/2015: XK 2015 ước 162,4 tỷ +8,1% (thấp nhất 5 năm), NK 165,6 tỷ +12%, FDI 70,9% XK; Báo Đầu tư 26/1/2016: số chốt 2015 nhập siêu 3,5 tỷ USD.
# Em tự tính: 39,5 − 31,0 = 8,5 điểm %; giá NK xăng dầu bình quân/tấn ≈ 1,805/1,102 − 1 ≈ 64%; 243,57 − 178,42 = 65,15 tỷ (khớp số Bộ TC 65,15); 26.368 − 26.260 = 108 đồng.
# Khôi, Ngân là nhân vật hư cấu; xưởng, khách hàng, bo mạch là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261214_0102'
KEY = 'CH1812SP'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

KHOI = 'hung'; NGAN = 'trang'
S = [
 dict(k='noti', ch='Mở đầu', cap=('XUẤT KHẨU TĂNG 31%', 'MÀ VẪN NHẬP SIÊU?'), cols=CR, noti=dict(gio='21:10', ngay='Thứ Năm 3/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Đấu thầu · 3/12/2026', '11 tháng 2026: xuất khẩu tăng 31%, nhập khẩu tăng 39,5%, nhập siêu 7,81 tỷ USD', R_),
        ('Zalo', 'Nhóm chủ xưởng cơ khí', 'Clip Shark Phú: "thay vì xuất siêu thì chúng ta lại nhập siêu"', V_)]),
      say=("Xuất khẩu cả nước tăng hơn ba mươi phần trăm, vậy đơn hàng ở chỗ anh chị làm có tăng theo không? "
           "Tối thứ Năm đầu tháng mười hai, anh Khôi đọc tin: mười một tháng năm nay, xuất khẩu tăng ba mươi mốt phần trăm, mà cả nước vẫn nhập siêu hơn bảy phẩy tám tỷ đô la. "
           "Cùng lúc, nhóm chủ xưởng gửi một clip của Shark Phú.")),
 dict(k='giay', cap=('SHARK PHÚ NÓI', 'EM NGHE LẠI NGUYÊN VĂN'), cols=CC, moc=True, giay=dict(
        tieu_de='SHARK PHÚ NÓI – DIỄN ĐÀN KTTN 2/10/2026', so='Diễn đàn Kinh tế tư nhân Việt Nam 2026 · Hà Nội 2/10/2026', dau='TRÍCH LỜI', dieu=[
        ('"Xuất khẩu tăng rất là mạnh, nhưng mà thay vì xuất siêu thì chúng ta lại nhập siêu."', 'NGUYÊN VĂN'),
        ('"Đấy là rất là ngược đời."', 'NGUYÊN VĂN'),
        ('Khu vực miền Bắc, phút 05:13 đến 05:22 của phiên thảo luận', '')]),
      say=("Đây là nguyên văn em nghe lại từ clip, ở Diễn đàn Kinh tế tư nhân Việt Nam năm hai nghìn không trăm hai mươi sáu, tại Hà Nội ngày hai tháng mười. "
           "Shark Phú nói: xuất khẩu tăng rất là mạnh, nhưng mà thay vì xuất siêu thì chúng ta lại nhập siêu. Đấy là rất là ngược đời. Ông nêu đây là một trong ba chỉ số khiến ông quan ngại, và nhắc doanh nghiệp cần nhận diện rõ. Xuất siêu là bán ra nước ngoài nhiều hơn mua vào, nhập siêu là ngược lại. Hôm nay em lấy số chính thức ra kiểm câu này, và cuối phim gửi anh chị một phép thử năm phút.")),
 D3('pk', (KHOI, 'dienthoai', 'worried'), (NGAN, 'noi', 'worried'), 'TỐI THỨ NĂM · NHÀ SAU XƯỞNG', ('"NHẬP SIÊU THÌ', 'NHÀ TA CÓ SAO KHÔNG ANH?"'),
    ("Khôi bốn mươi hai tuổi, chủ một xưởng cơ khí sáu thợ ở ngoại thành Hà Nội, chuyên làm đồ gá và chi tiết máy cho các nhà máy quanh khu công nghiệp. "
     "Thép thì mua trong nước, nhưng bo mạch điều khiển và động cơ nhỏ thì phải mua hàng nhập, nhà cung cấp báo giá theo đô la. "
     "Vợ anh là chị Ngân, giữ sổ sách cho xưởng. Nghe chồng đọc tin, Ngân hỏi đúng một câu: nhập siêu thì nhà ta có sao không anh?")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Hai chữ "mười một" trên tin', V_), ('2. Tấm bo mạch trong hóa đơn', V_), ('3. Khách lớn nhất trong sổ Ngân', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, hai chữ mười một trong bản tin Khôi đọc. "
           "Hai, tấm bo mạch điều khiển trong hóa đơn nhập hàng. Ba, tên khách hàng lớn nhất trong cuốn sổ của Ngân.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Shark Phú nói đúng ở đâu?', cap=('11 THÁNG 2026', 'XUẤT TĂNG MẠNH, VẪN NHẬP SIÊU'), cols=CC, moc=True, giay=dict(
        tieu_de='XUẤT NHẬP KHẨU 11 THÁNG 2026', so='Cục Thống kê, theo Báo Đấu thầu 3/12/2026', dau='TIN THẬT', dieu=[
        ('Xuất khẩu', '564,68 TỶ USD · TĂNG 31%'), ('Nhập khẩu', '572,49 TỶ USD · TĂNG 39,5%'), ('Cán cân 11 tháng', 'NHẬP SIÊU 7,81 TỶ USD')]),
      say=("Em mở bài gốc. Theo Cục Thống kê, mười một tháng, xuất khẩu gần năm trăm sáu mươi lăm tỷ đô la, nhập khẩu hơn năm trăm bảy mươi hai tỷ. "
           "Xuất khẩu tăng rất mạnh, và đúng là vẫn nhập siêu.")),
 dict(k='bars', anh=HN, cap=('CÙNG KỲ NĂM NGOÁI XUẤT SIÊU', 'NĂM NAY ĐẢO CHIỀU'), cols=CR, moc=True,
      top='CÁN CÂN HÀNG HÓA 11 THÁNG, TỶ USD · CỤC THỐNG KÊ, THEO BÁO ĐẤU THẦU 3/12/2026',
      bars=[('Xuất siêu 11T/25', 20.63, G_, '+20,63'), ('Nhập siêu 11T/26', 7.81, R_, '7,81')],
      say=("Cán cân là phần chênh giữa bán ra và mua vào. Cùng kỳ năm ngoái, Việt Nam còn xuất siêu hơn hai mươi tỷ đô la. Năm nay đảo chiều. Về chiều đi của cán cân, Shark Phú nói đúng.")),
 dict(k='noti', cap=('LÚC SHARK PHÚ NÓI', 'SỐ 8 THÁNG CŨNG NHẬP SIÊU'), cols=CR, moc=True, noti=dict(gio='08:15', ngay='Thứ Năm 3/9', items=[
        ('Tin tức', 'Tóm tắt theo Báo Đấu thầu · 3/9/2026', '8 tháng 2026: xuất khẩu tăng 22,4%, nhập khẩu tăng 35,3%, cán cân nhập siêu', R_)]),
      say=("Lúc ông nói, đầu tháng mười, số chính thức gần nhất là số tám tháng, và số ấy cũng cho thấy cả nước đang nhập siêu.")),
 D3('pk', (NGAN, 'noi', 'worried'), (KHOI, 'noi', 'smile'), 'TỐI THỨ NĂM · NHÀ SAU XƯỞNG', ('"ĐÚNG RỒI', 'NHƯNG NHẬP GÌ MÀ NHIỀU THẾ?"'),
    ("Khôi gật gù, bảo ông ấy nói đúng quá còn gì. Ngân vẫn chưa yên, hỏi: đúng thì đúng rồi, nhưng nước ta nhập cái gì mà nhiều thế? "
     "Khôi không trả lời được. Anh chỉ biết hóa đơn bo mạch của xưởng tháng nào cũng dày thêm một tờ.")),
 dict(k='giay', cap=('XĂNG DẦU NHẬP VỀ', 'LƯỢNG TĂNG 10%, TIỀN TĂNG 80%'), cols=CR, moc=True, giay=dict(
        tieu_de='XĂNG DẦU NHẬP KHẨU 11 THÁNG 2026', so='Cục Hải quan, theo Thuế & Hải quan Online 7/12/2026', dau='TIN THẬT', dieu=[
        ('Giá trị nhập khẩu', '11,17 TỶ USD · TĂNG 80,5%'), ('Lượng nhập khẩu', '9,94 TRIỆU TẤN · TĂNG 10,2%'), ('Giá nhập bình quân mỗi tấn (em tính)', 'TĂNG KHOẢNG 64%')]),
      say=("Thứ Hai, Khôi tìm được bảng mặt hàng của Cục Hải quan. Xăng dầu: lượng nhập tăng ít, tiền trả tăng hơn tám mươi phần trăm. "
           "Em tự chia ra, giá nhập bình quân mỗi tấn tăng khoảng sáu mươi tư phần trăm. Đó là giá ở cửa khẩu, chưa phải giá ở cây xăng.")),
 dict(k='giay', cap=('NHÓM NHẬP LỚN NHẤT', 'MÁY TÍNH, ĐIỆN TỬ, LINH KIỆN'), cols=CC, moc=True, giay=dict(
        tieu_de='HAI NHÓM NHẬP LỚN NHẤT · 11 THÁNG 2026', so='Cục Hải quan, theo Thuế & Hải quan Online 7/12/2026', dau='TIN THẬT', dieu=[
        ('Máy tính, điện tử, linh kiện', '243,57 TỶ USD · TĂNG 78,5%'), ('Máy móc, thiết bị, phụ tùng', '67,2 TỶ USD · TĂNG 22,6%'), ('Hàng cho sản xuất trong tổng nhập (Cục Thống kê)', '94,1%')]),
      say=("Nhưng xăng dầu chỉ là nhóm nhỏ. Lớn nhất là máy tính, điện tử và linh kiện, hơn hai trăm bốn mươi ba tỷ đô la, tăng bảy mươi tám phẩy năm phần trăm. "
           "Tính chung, chín mươi tư phẩy một phần trăm hàng nhập là máy móc, nguyên liệu để sản xuất.")),
 dict(k='giay', cap=('CHỖ SỐ LIỆU', 'CHƯA ĐỦ ĐỂ KẾT LUẬN'), cols=CC, moc=True, giay=dict(
        tieu_de='EM CHƯA KẾT LUẬN ĐƯỢC', so='Em đối chiếu các bảng số công khai', dau='CHƯA ĐỦ', dieu=[
        ('Linh kiện tăng do giá đắt hay do nhập nhiều hơn', 'CHƯA TÁCH'), ('Máy móc nhập cho công trình hay cho nhà máy', 'CHƯA TÁCH'), ('Số 11 tháng là số sơ bộ', 'CUỐI NĂM CHỐT')]),
      say=("Em nói rõ chỗ chưa đủ dữ liệu. Nhóm điện tử chỉ có tổng tiền, chưa tách bao nhiêu do linh kiện đắt lên, bao nhiêu do nhập nhiều hơn. "
           "Máy móc dùng cho công trình hay cho nhà máy, bảng số cũng không tách. Và đây là số sơ bộ, tức số tạm, có thể sửa khi chốt năm. Những chỗ này em chưa kết luận. Ở phần sau cùng phiên, ông cũng nêu giá dầu, giá chip tăng và máy móc nhập cho đầu tư công, và nói ông chưa có số tách khu vực trong nước với FDI. Bảng của Cục Thống kê ở chương sau tách giúp phần ấy.")),
 # ---- Chương 2
 dict(k='call', ch='Chương 2 – Cuộc gọi từ nhà máy', cap=('"BÊN EM CẦN THÊM', 'ĐỒ GÁ CHO CHUYỀN MỚI"'), cols=CC, moc=True, call=dict(ten='Chị Lan – phòng mua hàng', phu='Nhà máy điện tử, khách của xưởng', mau=G_, loi=[
        'Nhà máy bên em mở thêm chuyền', 'Cần thêm đồ gá trước Tết', 'Anh báo giá sớm giúp em']),
      say=("Điện thoại Khôi đổ chuông. Chị Lan, phòng mua hàng của một nhà máy điện tử vốn nước ngoài, báo nhà máy mở thêm chuyền, cần thêm đồ gá trước Tết. "
           "Đồ gá là khung giữ cố định linh kiện khi lắp ráp.")),
 D3('pk', (KHOI, 'dienthoai', 'smile'), (NGAN, 'noi', 'worried'), 'TỐI THỨ HAI · NHÀ SAU XƯỞNG', ('ĐƠN MỚI VỀ', 'NHƯNG BO MẠCH PHẢI NHẬP'),
    ("Khôi mừng ra mặt. Nhưng Ngân mở sổ, chỉ vào dòng bo mạch điều khiển: mỗi bộ đồ gá cần một bo mạch nhập, báo giá bằng đô la. "
     "Chị bảo: đơn càng nhiều, tiền đô phải trả càng nhiều. Vậy xưởng ta đang góp vào xuất khẩu hay góp vào nhập siêu đây anh? "
     "Khôi gãi đầu, bảo chuyện này phải hỏi người hiểu số.")),
 dict(k='noti', cap=('GIÁ ĐÔ Ở QUẦY VÀ TỶ GIÁ', 'NGÂN GHI HAI NGÀY'), cols=CC, moc=True, noti=dict(gio='11:05', ngay='Thứ Sáu 11/12', items=[
        ('Tin tức', 'Tóm tắt theo Thị trường Tài chính Tiền tệ · 26/1/2026', 'Giá bán USD ở quầy một ngân hàng lớn: 26.368 đồng', X_),
        ('Tin tức', 'Tóm tắt theo Thị trường Tài chính Tiền tệ · 11/12/2026', 'Giá bán USD ở quầy một ngân hàng lớn: 26.260 đồng', X_),
        ('Tin tức', 'Tỷ giá trung tâm NHNN · 26/1 và 11/12/2026', 'Tỷ giá trung tâm 25.113 / 25.689 đồng', V_)]),
      say=("Thứ Sáu, Ngân xem giá bán đô la ở một ngân hàng lớn: hai mươi sáu nghìn hai trăm sáu mươi đồng, còn thấp hơn cuối tháng một khoảng một trăm đồng. "
           "Em chỉ so hai ngày, và giá đô còn chịu lãi suất, đồng đô thế giới, nên em không gán nó cho nhập siêu. Nhưng tỷ giá trung tâm của Ngân hàng Nhà nước thì tăng khoảng hai phẩy ba phần trăm cùng thời gian, nên em không nói đô đã rẻ đi.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: năm 2015', cap=('2015 CŨNG NHẬP SIÊU', 'SAU 3 NĂM XUẤT SIÊU'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · NĂM 2015', so='Báo Đấu thầu 28/12/2015 · VietnamNet 29/12/2015 · Báo Đầu tư 26/1/2016', dau='LẦN TRƯỚC', dieu=[
        ('Xuất khẩu 2015 (số ước 12/2015)', 'TĂNG 8,1%'), ('Nhập khẩu 2015 (số ước 12/2015)', 'TĂNG 12%'), ('Nhập siêu cả năm (số chốt 1/2016)', '3,5 TỶ USD'), ('Trước đó', '3 NĂM XUẤT SIÊU LIÊN TIẾP')]),
      say=("Việt Nam từng gặp chuyện này. Năm hai nghìn không trăm mười lăm, sau ba năm xuất siêu liên tiếp, cả nước nhập siêu trở lại, số chốt khoảng ba phẩy năm tỷ đô la. "
           "Khi ấy, Tổng cục trưởng Tổng cục Thống kê nói không đáng lo, vì trên tám mươi phần trăm hàng nhập là nguyên liệu, nhiên liệu, vật liệu để sản xuất.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: xuất siêu rồi đảo chiều', V_), ('Giống: nhập tăng nhanh hơn xuất', V_), ('Khác: XK +8% (2015), +31% (11T)', G_), ('Khác: FDI 71% (2015), 82% (11T)', G_)],
      say=("Hai điểm giống: trước đó đều là những năm xuất siêu, và nhập khẩu đều tăng nhanh hơn xuất khẩu. "
           "Hai điểm khác: năm ấy xuất khẩu chỉ tăng tám phẩy một phần trăm, năm nay tăng ba mươi mốt phần trăm. "
           "Và năm ấy, theo số ước, khu vực vốn nước ngoài, gọi tắt là FDI, chiếm gần bảy mươi mốt phần trăm xuất khẩu; mười một tháng năm nay hơn tám mươi mốt.")),
 D3('cf', ('cuong', 'noi', 'smile'), (KHOI, 'noi', 'worried'), 'SÁNG THỨ BẢY · QUÁN NƯỚC', ('"NĂM ẤY XƯỞNG CHÚ', 'CŨNG NHẬP MÁY VỀ"'),
    ("Sáng thứ Bảy, Khôi kể chuyện với chú Bảy, chủ xưởng tiện đầu ngõ, làm nghề đã ba chục năm. "
     "Chú Bảy nhớ năm ấy xưởng chú cũng nhập máy về làm hàng, bị kêu tốn đô, mà nhờ cái máy ấy mới có đơn mấy năm sau. "
     "Chú bảo: nhập để làm ra hàng thì khác nhập để tiêu xài.")),
 # ---- Chương 4
 D3('vp', ('huy', 'chitay', 'smile'), (KHOI, 'noi', 'worried'), 'CHIỀU THỨ HAI · VĂN PHÒNG', ('"XƯỞNG EM ĐANG GÓP', 'VÀO NHẬP SIÊU À?"'),
    ("Chiều thứ Hai, Khôi ghé văn phòng em, mang theo cuốn sổ của Ngân. Anh hỏi: xưởng em nhận đơn cho hàng xuất khẩu mà lại mua bo mạch nhập, vậy là đang góp vào nhập siêu à? "
     "Em bảo anh cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (KHOI, 'noi', 'worried'), 'CHI TIẾT 1 · HAI CHỮ "MƯỜI MỘT"', ('CHI TIẾT 1: "MƯỜI MỘT THÁNG"', 'KHÁC "THÁNG MƯỜI MỘT"'),
    ("Chi tiết một, hai chữ mười một. Bản tin nói mười một tháng, tức là cộng dồn từ tháng một đến hết tháng mười một. "
     "Còn nếu tách riêng từng tháng gần đây thì bức tranh khác hẳn. Anh xem bảng này."), nguoc=True),
 dict(k='bars', anh=HN, cap=('BA THÁNG LIỀN', 'XUẤT SIÊU'), cols=CC, moc=True,
      top='XUẤT SIÊU TỪNG THÁNG NĂM 2026, TỶ USD · CỤC THỐNG KÊ, THEO NHÀ ĐẦU TƯ 4/12/2026 · BÁO ĐẤU THẦU 3/9',
      bars=[('Tháng 9', 1.27, G_, '1,27'), ('Tháng 10', 7.31, G_, '7,31'), ('Tháng 11', 4.24, G_, '4,24')],
      say=("Từ tháng chín, cả nước xuất siêu ba tháng liền. Theo số tám tháng của Cục Thống kê, hết tháng tám nhập siêu cộng dồn hơn hai mươi tỷ đô la; nay còn hơn bảy phẩy tám tỷ. "
           "Ông nói đúng với số lúc ấy, còn số mới cho thấy khoảng chênh đang hẹp lại. Cả năm xuất siêu hay nhập siêu thì chưa ai công bố, em không đoán.")),
 D3('vp', ('huy', 'chitay', 'smile'), (KHOI, 'noi', 'relief'), 'CHI TIẾT 2 · TẤM BO MẠCH', ('CHI TIẾT 2: TẤM BO MẠCH', 'NHẬP VÀO ĐỂ LÀM HÀNG BÁN RA'),
    ("Chi tiết hai, tấm bo mạch trong hóa đơn. Anh nhập bo mạch để làm đồ gá, đồ gá giúp nhà máy lắp hàng điện tử, rồi hàng ấy xuất đi. "
     "Cả nhóm điện tử của nền kinh tế cũng chạy đúng vòng ấy: muốn xuất nhiều thì phải nhập linh kiện nhiều.")),
 dict(k='giay', cap=('MÁY TÍNH, ĐIỆN TỬ, LINH KIỆN', 'XUẤT TĂNG MẠNH, NHẬP CÒN LỚN HƠN'), cols=CC, moc=True, giay=dict(
        tieu_de='MÁY TÍNH, ĐIỆN TỬ, LINH KIỆN · 11 THÁNG 2026', so='Cục Thống kê, theo Nhà Đầu tư (đăng trên VCCI) 4/12/2026', dau='TIN THẬT', dieu=[
        ('Xuất khẩu', '178,42 TỶ USD · TĂNG 83,9%'), ('Nhập khẩu', '243,57 TỶ USD · TĂNG 78,5%'), ('Nhập nhiều hơn xuất', 'HƠN 65 TỶ USD')]),
      say=("Mười một tháng, nhóm này xuất khẩu hơn một trăm bảy mươi tám tỷ đô la, nhưng nhập về hơn hai trăm bốn mươi ba tỷ. "
           "Với nhóm này, xuất tăng mạnh thì nhập cũng lớn: linh kiện phải vào trước thì hàng mới ra được.")),
 D3('vp', ('huy', 'chitay', 'smile'), (KHOI, 'noi', 'worried'), 'CHI TIẾT 3 · KHÁCH LỚN NHẤT', ('CHI TIẾT 3: KHÁCH LỚN NHẤT', 'LÀ NHÀ MÁY VỐN NƯỚC NGOÀI'),
    ("Chi tiết ba, khách lớn nhất trong sổ của Ngân là một nhà máy vốn nước ngoài. Nhà máy ấy xuất khẩu. "
     "Còn xưởng anh là doanh nghiệp trong nước, mua hàng nhập rồi bán đồ gá ngay trong nước. Hai bên nằm ở hai cột khác nhau của bảng số."), nguoc=True),
 dict(k='giay', cap=('AI XUẤT SIÊU, AI NHẬP SIÊU', '11 THÁNG 2026'), cols=CR, moc=True, giay=dict(
        tieu_de='CÁN CÂN THEO KHU VỰC · 11 THÁNG 2026', so='Cục Thống kê, theo Báo Đấu thầu 3/12/2026', dau='TIN THẬT', dieu=[
        ('Khu vực FDI (xuất khẩu tăng 37,3%)', 'XUẤT SIÊU 34,90 TỶ USD'), ('Khu vực trong nước (xuất khẩu tăng 9%)', 'NHẬP SIÊU 42,71 TỶ USD'), ('Cộng lại', 'NHẬP SIÊU 7,81 TỶ USD')]),
      say=("Khu vực FDI xuất siêu gần ba mươi lăm tỷ đô la. Khu vực trong nước nhập siêu hơn bốn mươi hai tỷ. "
           "Điều này nghĩa là gì với túi tiền anh chị? Xuất khẩu tăng ba mươi mốt phần trăm là con số chung, phần lớn nằm ở nhà máy vốn nước ngoài. Xuất khẩu của doanh nghiệp trong nước chỉ tăng chín phần trăm.")),
 D3('vp', ('huy', 'chitay', 'smile'), (KHOI, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA NGÂN', ('NHẬP SIÊU CẢ NƯỚC', 'CHẠM TÚI QUA 3 ĐƯỜNG'),
    ("Vậy câu hỏi của Ngân, nhập siêu thì nhà ta có sao không, em trả lời thẳng. Nhập siêu cả nước không trừ thẳng vào tài khoản nhà anh. "
     "Nó chạm túi qua ba đường. Một là giá hàng nhập như dầu, bo mạch tính bằng đô. Hai là giá đô ở quầy. Ba là đơn hàng từ nhà máy vốn nước ngoài, nơi xưởng anh đang sống nhờ. "
     "Số liệu ủng hộ nhận định của ông, và tách thêm: chín mươi tư phần trăm hàng nhập là để sản xuất."), nguoc=True),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường cho xưởng Khôi', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO XƯỞNG KHÔI'), cols=CC, moc=True,
      cards=[('BÁO GIÁ', 'Tách riêng phần linh kiện nhập', 'ghi rõ giá đô ngày nào'), ('NHIỀU KHÁCH', 'Không dồn hết vào 1 nhà máy', 'chuyền đóng là xưởng đói'), ('DỰ PHÒNG', 'Giữ tiền đủ mua 2 lô bo mạch', 'không vay ngắn để mua dồn')],
      say=("Xưởng Khôi có ba con đường. Một, báo giá thì tách riêng phần linh kiện nhập, ghi rõ tính theo giá đô ngày nào. "
           "Hai, tìm thêm khách, vì chuyền đóng là xưởng đói. Ba, giữ sẵn tiền đủ mua hai lô bo mạch, không vay ngắn hạn để mua dồn.")),
 dict(k='chat', cap=('"ĐƠN TRƯỚC TẾT', 'BÁO GIÁ TÁCH RIÊNG LINH KIỆN"'), cols=CC, moc=True, chat=dict(ten='Chị Lan – phòng mua hàng', tv='Đang hoạt động', gio='20:30', mau=G_, msgs=[
        ('me', 'Em gửi báo giá đồ gá, phần bo mạch tách riêng theo giá đô'),
        ('Chị Lan – phòng mua hàng', 'Ok anh, bên em chốt đơn trước Tết'),
        ('me', 'Dạ, em cảm ơn chị')]),
      say=("Tối hôm ấy Khôi gửi báo giá cho chị Lan, phần bo mạch tách riêng theo giá đô. Chị Lan trả lời: được anh, bên em chốt đơn trước Tết.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'HÀNG NHẬP CHIẾM BAO NHIÊU?'), cols=CC, moc=True,
      items=[('A. Dưới 10% tổng chi', G_), ('B. Từ 10% đến 30%', V_), ('C. Trên 30%', R_)],
      say=("Phép thử cho nhà mình. Anh chị cộng tiền chi một tháng, rồi khoanh những khoản là hàng nhập hoặc tính giá theo đô, như xăng dầu, linh kiện, đồ điện tử. "
           "A, dưới mười phần trăm tổng chi. B, từ mười đến ba mươi phần trăm. C, trên ba mươi phần trăm. Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN ĐẦU 2027'), cols=CC, moc=True,
      items=[('Số xuất nhập khẩu cả năm 2026', V_), ('Nhập linh kiện điện tử tháng 12', V_), ('Giá nhập xăng dầu, giá đô', V_)],
      say=("Ba điều nên theo dõi. Một, số xuất nhập khẩu cả năm, Cục Thống kê thường công bố đầu tháng một. "
           "Hai, nhập khẩu linh kiện điện tử tháng mười hai. Ba, giá nhập xăng dầu và giá đô ở quầy.")),
 D3('pk', (NGAN, 'noi', 'relief'), (KHOI, 'noi', 'smile'), 'KẾT · NHÀ SAU XƯỞNG', ('NHẬP ĐỂ LÀM RA HÀNG', 'THÌ SỔ PHẢI GHI RÕ'),
    ("Tối ấy, Ngân kẻ thêm một cột trong sổ: tiền đô đã trả cho hàng nhập. Chị bảo: nhập để làm ra hàng thì không sợ, chỉ sợ không biết nhà ta đang trả bao nhiêu. "
     "Khôi gửi lại clip Shark Phú vào nhóm chủ xưởng, kèm một dòng: xem thêm số từng tháng nữa nhé anh em."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'HÀNG NHẬP TRONG CHI TIÊU'), cols=CC,
      say=("Bình luận một chữ thôi nhé: hàng nhập và khoản tính theo đô chiếm bao nhiêu trong chi tiêu nhà anh chị? A, dưới mười phần trăm, B, từ mười đến ba mươi, hay C, trên ba mươi phần trăm?")),
]
for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Shark Phú: 11 Tháng Xuất Tăng 31% Mà Nhập Siêu 7,8 Tỷ USD?'
MT = ("Shark Phú nói tại Diễn đàn Kinh tế tư nhân Việt Nam 2026 (khu vực miền Bắc, Hà Nội 2/10/2026): \"Xuất khẩu tăng rất là mạnh, nhưng mà thay vì xuất siêu thì chúng ta lại nhập siêu. Đấy là rất là ngược đời.\" "
      "Em kiểm câu này bằng số chính thức 11 tháng 2026: xuất khẩu tăng 31%, nhập khẩu tăng 39,5%, nhập siêu 7,81 tỷ USD. Chỗ nào đúng, chỗ nào số liệu nói thêm, và nhập siêu chạm gì tới túi tiền một xưởng cơ khí nhỏ? "
      "Câu chuyện vợ chồng anh Khôi, chị Ngân; ba chi tiết, một lần trước (năm 2015) và một phép thử 5 phút.\n\n"
      "Trích lời: Shark Phú – Diễn đàn Kinh tế tư nhân Việt Nam 2026, Hà Nội 2/10/2026 (khoảng phút 05:13–05:22 phiên thảo luận). Kênh nghe lại nguyên văn từ clip, chỉ trích 2 câu, không dùng hình ảnh của ông.\n\n"
      "Nguồn số liệu:\n"
      "• Báo Đấu thầu 3/12/2026 (Cục Thống kê): 11 tháng 2026 xuất khẩu 564,68 tỷ USD (+31,0%), nhập khẩu 572,49 tỷ USD (+39,5%), nhập siêu 7,81 tỷ USD (cùng kỳ 2025 xuất siêu 20,63 tỷ USD); "
      "khu vực trong nước xuất 103,66 tỷ (+9,0%), nhập siêu 42,71 tỷ; khu vực FDI (kể cả dầu thô) xuất 461,02 tỷ (+37,3%, 81,6%), xuất siêu 34,90 tỷ; tư liệu sản xuất chiếm 94,1% kim ngạch nhập\n"
      "• Báo Đầu tư 3/12/2026 (Bộ Tài chính): xuất siêu 3 tháng liên tiếp từ tháng 9\n"
      "• Nhà Đầu tư, đăng lại trên VCCI 4/12/2026 (Cục Thống kê): xuất siêu tháng 9: 1,27 tỷ; tháng 10: 7,31 tỷ; tháng 11: 4,24 tỷ USD; máy tính, điện tử, linh kiện xuất 178,42 tỷ (+83,9%), nhập 243,57 tỷ (+78,5%), nhập nhiều hơn xuất hơn 65 tỷ USD\n"
      "• Thuế & Hải quan Online 7/12/2026 (Cục Hải quan, số sơ bộ 11 tháng): máy móc, thiết bị nhập 67,2 tỷ USD (+22,6%); xăng dầu nhập 11,17 tỷ USD (+80,5%), lượng 9,94 triệu tấn (+10,2%)\n"
      "• Báo Đấu thầu 3/9/2026 (Cục Thống kê): 8 tháng 2026 xuất khẩu +22,4%, nhập khẩu +35,3%, nhập siêu 20,46 tỷ USD\n"
      "• Thị trường Tài chính Tiền tệ 26/1/2026 và 11/12/2026: giá bán USD niêm yết tại Vietcombank 26.368 đồng (10:00 26/1) và 26.260 đồng (9:30 11/12); tỷ giá trung tâm NHNN 25.113 (26/1) và 25.689 (11/12), tăng khoảng 2,3% (em tự tính)\n"
      "• Lần trước: Báo Đấu thầu 28/12/2015 (Tổng cục trưởng Tổng cục Thống kê): năm 2015 nhập siêu, chấm dứt 3 năm xuất siêu liên tiếp; trên 80% kim ngạch nhập là nguyên, nhiên, vật liệu cho sản xuất. "
      "VietnamNet 29/12/2015: xuất khẩu 2015 ước +8,1% (thấp nhất 5 năm), nhập khẩu ước +12%, FDI chiếm 70,9% xuất khẩu. Báo Đầu tư 26/1/2016: số chốt 2015 nhập siêu 3,5 tỷ USD\n"
      "• Em tự tính: nhập khẩu tăng nhanh hơn xuất khẩu 39,5 − 31,0 = 8,5 điểm %; giá nhập xăng dầu bình quân mỗi tấn ≈ (1 + 80,5%) / (1 + 10,2%) − 1 ≈ 64%; "
      "giá bán USD 11/12 thấp hơn 26/1 là 108 đồng (chỉ so 2 ngày). Xưởng, khách hàng, bo mạch của nhà anh Khôi là ví dụ giả định. Mốc A/B/C (10%, 30%) là mốc tự đặt để soi. Ý giá dầu, giá chip tăng, máy móc nhập cho đầu tư công và chưa có số tách khu vực ở phần sau cùng phiên (khoảng 14:27–15:52) là tóm ý theo bản ghi lời của phiên, không trích nguyên văn.\n\n"
      "Tin vĩ mô, xuất nhập khẩu cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Shark Phú nói – số liệu nói', ngay='2026-12-18', gio_goi_y='10:00', gio='10:00', nhac='lofi',
    nguon_loi='Shark Phú – Diễn đàn Kinh tế tư nhân Việt Nam 2026, khu vực miền Bắc, Hà Nội 2/10/2026 (clip c1_nhapsieu, gốc 05:07–05:22; trích 05:13–05:22)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Shark Phú', 'Shark Phú nhập siêu', 'nhập siêu 2026', 'xuất khẩu 2026', 'cán cân thương mại', 'xuất nhập khẩu 11 tháng 2026', 'Diễn đàn Kinh tế tư nhân 2026', 'FDI', 'linh kiện điện tử', 'giá đô', 'chứng khoán Huy Nguyễn'],
    bia_hook=['11T: XUẤT +31%', 'NHẬP +39,5%'], badge='SHARK PHÚ NÓI ĐÚNG?', bia_anh=HN,
    bia_hook_b=['SHARK PHÚ', 'NÓI ĐÚNG KHÔNG?'], badge_b='SỐ 11 THÁNG 2026',
    bia_hook_c=['NHẬP SIÊU', 'TÚI MÌNH SAO?'], badge_c='XƯỞNG NHỎ SOI SỔ',
    reel_hook='SHARK PHÚ: XUẤT KHẨU TĂNG MẠNH|MÀ LẠI NHẬP SIÊU???',
    fb_post=("Shark Phú (Diễn đàn Kinh tế tư nhân VN 2026, Hà Nội 2/10): \"Xuất khẩu tăng rất là mạnh, nhưng mà thay vì xuất siêu thì chúng ta lại nhập siêu.\"\n"
             "👉 Số 11 tháng 2026 (Cục Thống kê): xuất khẩu +31%, nhập khẩu +39,5%, nhập siêu 7,81 tỷ USD\n👉 Nhưng có 3 chi tiết số liệu nói thêm – và nó chạm túi tiền một xưởng nhỏ thế nào?\n"
             "🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – loạt Shark Phú #1: XUẤT KHẨU TĂNG 31%% MÀ NHẬP SIÊU (NV1 14/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ntp = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ntp, len(S)))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
