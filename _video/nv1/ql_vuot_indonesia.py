# -*- coding: utf-8 -*-
# NV1 25/12/2026 – VIDEO DÀI kênh chính "Việt Nam vượt Indonesia về GDP bình quân đầu người – túi tiền ai hơn?" (KEY CH3012IN, lô 20261225_0104, đăng thứ Tư 30/12/2026 17:00)
# Nguồn (đã mở trang 25/12/2026, đọc ngày đăng):
#  - Báo Thế giới và Việt Nam 31/10/2026 (IMF WEO 10/2026): GDP danh nghĩa/người 2026 Việt Nam 5.259, Indonesia 5.153 USD (chênh 106 USD, ~2%); 2025 VN 4.829, thấp hơn Indonesia khoảng 250; VN +8,9%; 2030 VN 7.105, Indonesia 6.944.
#  - SCMP 4/11/2026: 5.259 vs 5.153 USD; VN thứ 5 ASEAN. CafeF 6/11/2026 (dẫn SCMP, IMF): GDP Indonesia ~1.480 tỷ USD, VN ~542 tỷ; tăng trưởng Indonesia quanh 5%.
#  - IMF DataMapper WEO 10/2026 (chỉ tiêu NGDPDPC, PPPPC): NGDPDPC 2025 VN 4.829,4 / IDN 5.078,3; 2026 VN 5.259,4 / IDN 5.153,1; 2030 7.104,5 / 6.943,9;
#    2019 VN 3.439,0 / PHL 3.512,2; 2020 VN 3.548,6 / PHL 3.312,7; 2026 PHL 4.359,8. PPPPC 2026 VN 19.974 / IDN 19.091.
#  - Kontan (Indonesia) 22/12/2026: 18.446 rupiah/USD, sát mức yếu nhất lịch sử 18.448 (17/12). Bisnis.com 23/12/2025: 16.787 rupiah/USD.
#  - VietBao.vn 24/12/2026 (liên Bộ, từ 15h 24/12): diesel 22.350, E10 RON95-III 18.630, E5 RON92 17.900 đ/lít.
#  - Bisnis.com 22/12/2026: Biosolar (diesel trợ giá) 6.800, Pertalite 10.000 rupiah/lít; Dexlite (diesel không trợ giá) 23.700 rupiah/lít.
#  - Industry.co.id 11/12/2026 (Bapanas): gạo medium bình quân cả nước 13.742 rupiah/kg. Thương hiệu & Công luận 21/12/2026: chợ lẻ, gạo trắng thông dụng khoảng 16.000 đ/kg.
#  - ILOSTAT (EAR_EMTA_SEX_CUR_NB_A, mở 25/12/2026): lương bình quân tháng người làm công năm 2024: VN 355,0 USD (8.579.562 đ; 1.198 đô la PPP); Indonesia 180,5 USD (2.861.252 rupiah; 560 đô la PPP).
#  - Katadata 9/12/2026: UMP 2027 Jakarta 6.136.941 (cao nhất), Nusa Tenggara Timur 2.602.441 rupiah/tháng (thấp nhất). VietnamPlus 3/11/2026: NĐ 399/2026/NĐ-CP từ 1/1/2027 vùng I 5.700.000, vùng IV 4.040.000 đ.
#  - Thị trường Tài chính Tiền tệ 3/12/2026 (Cục Thống kê): CPI bình quân 11 tháng 2026 +4,44%.
# Em tự tính (python): tỷ giá quy đổi 22/12/2026: 26.120 đ/USD (dữ liệu tỷ giá web) : 18.446 rupiah/USD = 1,416 đ/rupiah. Biosolar 6.800 x 1,416 = 9.629 đ (43% giá VN); chênh 100 lít = 1,27 triệu;
#   Dexlite 33.560 đ; gạo medium 19.459 đ; UMP Jakarta 8,69 triệu, NTT 3,69 triệu đ. 100.000 rupiah = 5,96 USD (23/12/2025) còn 5,42 USD (22/12/2026), giảm 9,0%.
#   Mỗi người Indonesia tính bằng USD 2026/2025: +1,5%. 355,0/180,5 = 1,97 lần; PPP 1.198/560 = 2,14 lần. VN/PHL: 2020 +7,1%; 2026 +20,6%. VN/IDN 2026 +2,1%; 2030 +2,3%.
#   Phép thử: 20 triệu x 1,089 = 21,78; 20 triệu x 1,0444 = 20,89.
# Mốc truyện: thứ Sáu 25/12 (tối) -> thứ Bảy 26/12 (quán cà phê, tối ở nhà) -> thứ Hai 28/12 (quầy ngân hàng, văn phòng) -> thứ Ba 29/12 (kết). Đăng 30/12.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261225_0104'
KEY = 'CH3012IN'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
JKT = 'ov:Jakarta skyline night||Jakarta skyline'
SG = 'File:Saigon at Blue Hour.jpg'
XEMAY = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
COM = 'File:White_rice_at_a_restaurant.jpg'
KCN = 'File:Song Cong 1 Industrial Park 1.jpg'
CANG = 'File:Haiphong industrial park and docks in 2015 02.jpg'
LUA = 'File:Rice paddy in Vietnam (39598961285).jpg'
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

NGHIA = 'hung'; VO = 'linh'; BUDI = 'quang'
S = [
 dict(k='noti', ch='Mở đầu', cap=('VIỆT NAM VƯỢT INDONESIA', 'GDP BÌNH QUÂN ĐẦU NGƯỜI'), cols=CR, noti=dict(gio='20:40', ngay='Thứ Sáu 25/12', items=[
        ('Tin tức', 'Dẫn số IMF', 'Mỗi người Việt làm ra 5.259 USD, Indonesia 5.153 USD', V_),
        ('Tin nhắn', 'Budi – bạn hàng Jakarta', 'Nước anh giàu hơn rồi. Bớt cước cho tôi nhé?', R_)]),
      say=("Nếu nhà anh chị được gọi là giàu hơn nhà hàng xóm, tiền trong ví có dày thêm không? "
           "Tối thứ Sáu, anh Nghĩa, bốn mươi mốt tuổi, tài xế xe tải ở Bình Dương cũ, nay thuộc Thành phố Hồ Chí Minh, nhận một tin nhắn làm anh bật cười. "
           "Budi, khách quen người Indonesia, viết rằng nước anh Nghĩa vượt nước Budi rồi, chuyến tới bớt cước nhé?")),
 D3('pk', (NGHIA, 'dienthoai', 'worried'), (VO, 'noi', 'smile'), 'TỐI THỨ SÁU · NHÀ ANH NGHĨA', ('"MÌNH GIÀU HƠN HỌ', 'MÀ SAO VẪN ĐẾM TIỀN DẦU?"'),
    ("Chị Loan, vợ anh, ngó sang rồi bật cười: giàu hơn người ta mà tối nào cũng ngồi đếm tiền dầu à? "
     "Anh Nghĩa cười theo, nhưng không biết trả lời Budi thế nào.")),
 dict(k='bignum', short=True, anh=JKT, cap=('HƠN NHAU 106 USD', 'MỖI NGƯỜI, CẢ NĂM'), cols=CR,
      value=106, fmt='{:.0f}', unit=' USD', top='VIỆT NAM HƠN INDONESIA · GDP BÌNH QUÂN ĐẦU NGƯỜI 2026, TÍNH BẰNG USD · IMF ƯỚC, BẢN 10/2026',
      sub='Việt Nam 5.259 USD · Indonesia 5.153 USD · hơn khoảng 2%', col=G_,
      say=("Tin ấy có thật. Nhưng cả năm, mỗi người Việt chỉ hơn một trăm lẻ sáu đô, chưa tới ba triệu đồng. "
           "Và khi mở ví hai người ra so, có món mình thua xa, có món mình hơn hẳn. Cuối phim có phép thử năm phút cho nhà anh chị.")),
 dict(k='checklist', anh=SG, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tờ tiền cài trên kính xe', V_), ('2. Tấm ảnh cây xăng của Budi', V_), ('3. Câu Budi hỏi cậu phụ xe', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, tờ tiền Indonesia anh Nghĩa cài trên kính xe. "
           "Hai, tấm ảnh cây xăng trong điện thoại của Budi. Ba, câu Budi hỏi nhỏ cậu phụ xe.")),
 # ---- Chương 1
 dict(k='text', ch='Chương 1 – Vượt Indonesia là vượt cái gì?', anh=KCN, cap=('GDP BÌNH QUÂN ĐẦU NGƯỜI', 'CẢ NƯỚC LÀM RA, CHIA ĐỀU'), cols=CC,
      say=("GDP bình quân đầu người là lấy tất cả những gì cả nước làm ra trong một năm, chia đều cho từng người dân, kể cả em bé và cụ già.")),
 dict(k='giay', cap=('NĂM NGOÁI CÒN THUA', 'NĂM NAY NHỈNH HƠN'), cols=CC, moc=True, giay=dict(
        tieu_de='GDP BÌNH QUÂN ĐẦU NGƯỜI (TÍNH BẰNG USD)', so='IMF, Triển vọng kinh tế thế giới 10/2026 · Báo Thế giới và Việt Nam 31/10/2026', dau='TIN THẬT', dieu=[
        ('Năm 2025', 'VIỆT NAM 4.829 · INDONESIA 5.078'), ('Năm 2026', 'VIỆT NAM 5.259 · INDONESIA 5.153'), ('Loại số', 'IMF ƯỚC, NĂM CHƯA CHỐT')]),
      say=("Theo bảng tháng Mười của Quỹ Tiền tệ Quốc tế, IMF, năm ngoái người Việt còn thua khoảng hai trăm năm mươi đô. "
           "Năm nay thì nhỉnh hơn. Đây là số ước, vì năm chưa khép lại.")),
 dict(k='giay', cap=('TỔNG CẢ NƯỚC', 'INDONESIA VẪN LỚN HƠN NHIỀU'), cols=CC, moc=True, giay=dict(
        tieu_de='QUY MÔ CẢ NỀN KINH TẾ · NĂM 2026', so='IMF, theo CafeF 6/11/2026 (dẫn SCMP)', dau='TIN THẬT', dieu=[
        ('Indonesia', 'KHOẢNG 1.480 TỶ USD'), ('Việt Nam', 'KHOẢNG 542 TỶ USD'), ('Bình quân đầu người ASEAN', 'VIỆT NAM ĐỨNG THỨ 5')]),
      say=("Còn tính tổng cả nước, Indonesia vẫn lớn gần gấp ba. Họ đông dân hơn ta nhiều, nên khi chia ra từng người, hai bên mới gần bằng nhau.")),
 D3('cf', (BUDI, 'noi', 'smile'), (NGHIA, 'noi', 'smile'), 'SÁNG THỨ BẢY · QUÁN NƯỚC CẠNH KHO HÀNG', ('"BÁO NƯỚC TÔI CŨNG ĐĂNG', 'ANH GIÀU HƠN TÔI RỒI!"'),
    ("Sáng thứ Bảy, Budi sang kiểm hàng, hai người ngồi quán nước cạnh kho. Budi giơ điện thoại, khoe báo bên ấy cũng đăng, rồi bảo anh Nghĩa giàu hơn rồi thì bớt một ít tiền cước đi. "
     "Budi nói đùa, nhưng mắt thì không đùa. Anh Nghĩa rót thêm trà, cười trừ cho qua chuyện.")),
 D3('cf', (BUDI, 'noi', 'worried'), (NGHIA, 'noi', 'smile'), 'SÁNG THỨ BẢY · QUÁN NƯỚC CẠNH KHO HÀNG', ('"TỜ TIỀN TÔI TẶNG', 'ANH CÒN GIỮ KHÔNG?"'),
    ("Budi nhìn ra chiếc xe tải, thấy tờ một trăm nghìn rupiah cài trên kính lái. Đó là tiền Budi mừng anh dịp cuối năm ngoái, chúc xe chạy bình an. "
     "Budi nhìn tờ tiền một lúc, rồi thở dài, không nói gì."), nguoc=True),
 dict(k='chat', cap=('TẤM ẢNH CÂY XĂNG', 'GẦN NHÀ BUDI Ở JAKARTA'), cols=CC, moc=True, chat=dict(ten='Budi – Jakarta', tv='Đang hoạt động', gio='09:12', mau=G_, msgs=[
        ('Budi', 'Gửi anh ảnh cây xăng gần nhà tôi'),
        ('me', 'Bảng này là giá thật à?'),
        ('Budi', 'Thật. Xe tải nước tôi đổ ở đây')]),
      say=("Rồi Budi gửi sang một tấm ảnh, chụp bảng giá ở cây xăng gần nhà. Anh Nghĩa phóng to, xem đi xem lại, hỏi: bảng này là giá thật à?")),
 D3('cf', (BUDI, 'noi', 'smile'), (NGHIA, 'noi', 'worried'), 'SÁNG THỨ BẢY · QUÁN NƯỚC CẠNH KHO HÀNG', ('BUDI HỎI NHỎ', 'CẬU PHỤ XE MỘT CÂU'),
    ("Lúc cậu phụ xe chạy vào lấy chai nước, Budi kéo lại, hỏi nhỏ một câu. Cậu trả lời thật thà. "
     "Budi tròn mắt, hỏi lại lần nữa, rồi quay sang nhìn anh Nghĩa, không nói gì.")),
 dict(k='noti', cap=('GIÁ DẦU MỚI', 'VÀ KHOẢN GÓP ĐẾN HẠN'), cols=CR, noti=dict(gio='11:30', ngay='Thứ Bảy 26/12', items=[
        ('Tin tức', 'Giá xăng dầu từ 15h ngày 24/12', 'Dầu diesel 22.350 đồng một lít', V_),
        ('Nhắc lịch', 'Tiền góp xe', 'Đến hạn thứ Hai 28/12', R_)]),
      say=("Trên đường về, điện thoại anh Nghĩa báo hai tin: giá dầu vừa nhích lên, và tiền góp xe đến hạn thứ Hai. Anh lẩm bẩm: giàu hơn người ta kiểu này thì lạ thật.")),
 dict(k='text', anh=CANG, cap=('BA CHUYỆN NHỎ', 'BA CÂU TRẢ LỜI KHÁC NHAU'), cols=CC,
      say=("Một tiếng thở dài, một cái nhìn không tin, một lần tròn mắt. Ba chuyện nhỏ ấy trả lời cho câu hỏi: rốt cuộc ví ai dày hơn?")),
 D3('pk', (VO, 'noi', 'worried'), (NGHIA, 'noi', 'worried'), 'TỐI THỨ BẢY · NHÀ ANH NGHĨA', ('"BỚT CƯỚC MỘT CHUYẾN', 'NHÀ MÌNH CÒN LẠI GÌ?"'),
    ("Tối đó, chị Loan mở sổ chi tiêu. Tiền góp xe, tiền dầu, tiền học của hai đứa nhỏ. Chị hỏi: bớt cước một chuyến thì nhà còn lại gì? "
     "Anh Nghĩa chỉ bảo: để tính đã.")),
 dict(k='giay', cap=('BA CÂU HỎI', 'TRƯỚC KHI TRẢ LỜI BUDI'), cols=CC, giay=dict(
        tieu_de='BA CÂU CHỊ LOAN GHI VÀO SỔ', so='Sổ chi tiêu, tối thứ Bảy 26/12', dau='SỔ TAY', dieu=[
        ('Câu 1', 'SAO NĂM NAY LẠI VƯỢT?'), ('Câu 2', 'TIÊU TIỀN Ở ĐÂU DỄ THỞ HƠN?'), ('Câu 3', 'NGƯỜI LÀM CÔNG BÊN NÀO KHÁ HƠN?')]),
      say=("Chị ghi ba câu hỏi. Sao năm nay mình lại vượt? Tiêu tiền ở đâu dễ thở hơn? Và người làm công bên nào khá hơn?")),
 D3('nh', (NGHIA, 'noi', 'smile'), (VO, 'noi', 'smile'), 'SÁNG THỨ HAI · QUẦY NGÂN HÀNG', ('"CHỊ ƠI, TỜ NÀY', 'ĐỔI ĐƯỢC BAO NHIÊU?"'),
    ("Sáng thứ Hai, hai vợ chồng ra ngân hàng đóng tiền góp xe. Tiện tay, anh Nghĩa đưa tờ tiền của Budi hỏi đổi được bao nhiêu. "
     "Chị nhân viên xem bảng, lắc đầu: quầy em không thu đổi loại này, anh cất làm kỷ niệm đi ạ. Anh cười, gấp lại, bỏ vào túi áo."), nv=True),
 # ---- Chương 2
 D3('vp', ('huy', 'chitay', 'smile'), (NGHIA, 'noi', 'worried'), 'CHIỀU THỨ HAI · VĂN PHÒNG', ('"VƯỢT HỌ RỒI', 'EM CÓ NÊN BỚT CƯỚC?"'),
    ("Chiều thứ Hai, hai vợ chồng ghé em, mang theo ba câu hỏi. Giá cước là chuyện của anh Nghĩa, em không quyết thay. "
     "Em chỉ ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 2 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (NGHIA, 'noi', 'worried'), 'CHI TIẾT 1 · TỜ TIỀN TRÊN KÍNH XE', ('CHI TIẾT 1: ĐỒNG RUPIAH', 'YẾU ĐI SO VỚI ĐÔ LA'),
    ("Chi tiết một, tờ tiền cài trên kính xe. Lúc Budi tặng, một trăm nghìn rupiah đổi được gần sáu đô. "
     "Tuần trước, vẫn tờ ấy, chỉ còn khoảng năm đô rưỡi. Budi thở dài là vì vậy."), nguoc=True),
 dict(k='giay', cap=('MỘT NĂM, RUPIAH', 'YẾU ĐI KHOẢNG 9%'), cols=CR, moc=True, giay=dict(
        tieu_de='1 USD ĐỔI ĐƯỢC BAO NHIÊU RUPIAH?', so='Bisnis.com 23/12/2025 · Kontan 22/12/2026 · phần trăm em tự tính', dau='TIN THẬT', dieu=[
        ('Ngày 23/12/2025', '16.787 RUPIAH'), ('Ngày 22/12/2026', '18.446 RUPIAH'), ('Tờ 100.000 rupiah', 'TỪ 5,96 CÒN 5,42 USD')]),
      say=("Trong một năm, đồng rupiah yếu đi khoảng chín phần trăm so với đô la, về sát mức thấp nhất lịch sử. Tiền đồng của mình thì gần như đi ngang.")),
 dict(k='bars', anh=JKT, cap=('TÍNH BẰNG ĐÔ LA', 'AI TĂNG NHANH HƠN?'), cols=CC, moc=True,
      top='GDP BÌNH QUÂN ĐẦU NGƯỜI TÍNH BẰNG USD, NĂM 2026 SO VỚI 2025 · IMF 10/2026 · EM TỰ TÍNH TỪ BẢNG IMF',
      bars=[('Việt Nam', 8.9, G_, '+8,9%'), ('Indonesia', 1.5, R_, '+1,5%')],
      say=("Kinh tế Indonesia vẫn tăng quanh năm phần trăm. Nhưng thước của IMF tính bằng đô la, nên mỗi người Indonesia chỉ thêm khoảng một phẩy năm phần trăm. Người Việt thêm gần chín phần trăm.")),
 dict(k='text', anh=SG, cap=('MÌNH TĂNG NHANH LÀ THẬT', 'NHƯNG THƯỚC CŨNG CO GIÃN'), cols=CC,
      say=("Vậy vượt vì hai lẽ: mình tăng nhanh thật, và tiền của họ yếu đi. Khoảng cách chỉ hai phần trăm, nên tỷ giá xê dịch vài phần trăm là thứ hạng có thể đổi lại.")),
 D3('vp', ('huy', 'chitay', 'smile'), (NGHIA, 'noi', 'worried'), 'CHI TIẾT 2 · TẤM ẢNH CÂY XĂNG', ('CHI TIẾT 2: DẦU TRỢ GIÁ', 'RẺ HƠN MỘT NỬA'),
    ("Chi tiết hai, tấm ảnh cây xăng. Loại dầu xe tải trong ảnh giá sáu nghìn tám trăm rupiah một lít, đổi ra chưa tới mười nghìn đồng. "
     "Anh Nghĩa đang đổ dầu hơn hai mươi hai nghìn. Anh gật đầu: thảo nào cứ tưởng ảnh chụp từ mấy năm trước."), nguoc=True),
 dict(k='bars', anh=KCN, cap=('MỘT LÍT DẦU XE TẢI', 'QUY RA TIỀN VIỆT'), cols=CR, moc=True,
      top='DẦU DIESEL, GIÁ BÁN LẺ · VIỆT NAM TỪ 15H 24/12/2026 · INDONESIA: LOẠI ĐƯỢC TRỢ GIÁ, 22/12/2026 · QUY ĐỔI EM TỰ TÍNH',
      bars=[('Việt Nam', 22350, R_, '22.350 đ'), ('Indonesia', 9630, G_, 'Khoảng 9.630 đ')],
      say=("Đổ một trăm lít, tài xế bên đó trả ít hơn khoảng một triệu hai trăm bảy mươi nghìn đồng. Với người sống nhờ bánh xe, đó là khoản rất lớn.")),
 dict(k='giay', cap=('NẾU MỘT THÁNG CHẠY', 'HẾT 1.000 LÍT DẦU'), cols=CR, moc=True, giay=dict(
        tieu_de='TIỀN DẦU MỘT THÁNG, NẾU CHẠY HẾT 1.000 LÍT', so='Giả định 1.000 lít/tháng · giá ngày 22/12 và 24/12/2026 · em tự tính', dau='EM TÍNH', dieu=[
        ('Đổ ở Việt Nam', '22,35 TRIỆU ĐỒNG'), ('Đổ dầu trợ giá ở Indonesia', 'KHOẢNG 9,6 TRIỆU ĐỒNG')]),
      say=("Giả sử một tháng xe chạy hết một nghìn lít. Bên này tốn hơn hai mươi hai triệu, bên kia chưa tới mười triệu. Chênh hơn mười hai triệu đồng, chưa kể tiền cước bên đó có thể cũng thấp hơn.")),
 dict(k='giay', cap=('RẺ VÌ NHÀ NƯỚC BÙ', 'LOẠI KHÔNG BÙ THÌ ĐẮT HƠN TA'), cols=CC, moc=True, giay=dict(
        tieu_de='DIESEL Ở INDONESIA · 22/12/2026', so='Bisnis.com 22/12/2026 · quy đổi theo tỷ giá 22/12, em tự tính', dau='TIN THẬT', dieu=[
        ('Loại trợ giá', '6.800 RUPIAH = 9.630 Đ'), ('Loại không trợ giá', '23.700 RUPIAH = 33.560 Đ')]),
      say=("Rẻ là vì nhà nước Indonesia bù tiền, gọi là trợ giá. Cũng dầu xe tải mà loại không trợ giá thì lên hơn ba mươi ba nghìn đồng, đắt hơn bên mình.")),
 dict(k='text', anh=COM, cap=('GẠO: 16.000 Đ Ở CHỢ TA', 'KHOẢNG 19.500 Đ BÊN HỌ'), cols=CC,
      say=("Nhưng tới bữa cơm thì ngược lại. Gạo trắng thông dụng ở chợ lẻ bên mình khoảng mười sáu nghìn đồng một ký, gạo loại vừa bên họ khoảng mười chín nghìn rưỡi. Gạo hai nơi không y hệt nhau, nên chỉ so tương đối.")),
 D3('vp', ('huy', 'chitay', 'smile'), (VO, 'noi', 'worried'), 'CHI TIẾT 3 · CÂU BUDI HỎI CẬU PHỤ XE', ('CHI TIẾT 3: BUDI HỎI', '"EM LƯƠNG BAO NHIÊU?"'),
    ("Chi tiết ba, câu Budi hỏi cậu phụ xe. Budi hỏi: em lương tháng bao nhiêu? Nghe xong thì tròn mắt. "
     "Một người thì chưa nói được cả nước, nên em mở bảng của Tổ chức Lao động Quốc tế, tính lương hai nước cùng một năm."), nguoc=True),
 dict(k='bars', anh=XEMAY, cap=('LƯƠNG LÀM CÔNG MỘT THÁNG', 'BÌNH QUÂN NĂM 2024'), cols=CC, moc=True,
      top='LƯƠNG BÌNH QUÂN THÁNG CỦA NGƯỜI LÀM CÔNG, NĂM 2024 · ILO (ILOSTAT) · QUY RA USD · SO TƯƠNG ĐỐI',
      bars=[('Việt Nam', 355, G_, '355 USD'), ('Indonesia', 180, R_, '180 USD')],
      say=("Người làm công ở Việt Nam bình quân khoảng ba trăm năm mươi lăm đô một tháng. Ở Indonesia khoảng một trăm tám mươi. Gần gấp đôi, và đây mới là cú lật lớn nhất.")),
 dict(k='giay', cap=('TÍNH CẢ GIÁ CẢ TỪNG NƯỚC', 'VẪN HƠN KHOẢNG GẤP ĐÔI'), cols=CC, moc=True, giay=dict(
        tieu_de='LƯƠNG LÀM CÔNG MỘT THÁNG, NĂM 2024 · THEO SỨC MUA', so='ILOSTAT, mở ngày 25/12/2026 · đơn vị: đô la sức mua (PPP) · bình quân, từ khảo sát từng nước', dau='TIN THẬT', dieu=[
        ('Việt Nam', 'KHOẢNG 1.200'), ('Indonesia', 'KHOẢNG 560'), ('Đây là bình quân', 'KHÔNG PHẢI LƯƠNG CẬU PHỤ XE')]),
      say=("Hay là bên họ cái gì cũng rẻ, nên lương thấp vẫn sống khoẻ? Bảng ấy có một cột đã tính cả giá cả từng nước, và người Việt vẫn hơn khoảng gấp đôi. "
           "Mỗi nước khảo sát một kiểu, nên đây là so tương đối.")),
 dict(k='text', anh=CANG, cap=('LÀM RA GẦN BẰNG NHAU', 'TIỀN LƯƠNG LẠI KHÁC XA'), cols=CC,
      say=("Vì sao làm ra gần bằng nhau mà lương lại khác xa? Vì GDP không chỉ có tiền lương. Trong đó còn có lợi nhuận của công ty và phần thuế của nhà nước. Phần nào về tay người làm công thì mỗi nước mỗi khác.")),
 dict(k='giay', cap=('LƯƠNG TỐI THIỂU 2027', 'JAKARTA CAO HƠN VÙNG I'), cols=CC, moc=True, giay=dict(
        tieu_de='LƯƠNG TỐI THIỂU THÁNG, NĂM 2027 · QUY RA ĐỒNG', so='Katadata 9/12/2026 · VietnamPlus 3/11/2026 (NĐ 399/2026) · quy đổi em tự tính, tỷ giá 22/12', dau='TIN THẬT', dieu=[
        ('Cao nhất', 'JAKARTA 8,7 TRIỆU · VÙNG I 5,7 TRIỆU'), ('Thấp nhất', 'INDONESIA 3,7 TRIỆU · VÙNG IV 4,04 TRIỆU')]),
      say=("Công bằng mà nói, không phải chỗ nào mình cũng hơn. Lương tối thiểu năm tới ở Jakarta, nơi Budi sống, đổi ra khoảng tám triệu bảy trăm nghìn, cao hơn vùng một của ta. "
           "Nhưng tỉnh thấp nhất bên họ thì lại dưới vùng bốn.")),
 D3('vp', ('huy', 'chitay', 'smile'), (VO, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA CHỊ LOAN', ('LƯƠNG BÌNH QUÂN: TA HƠN', 'ĐỔ DẦU: HỌ DỄ THỞ HƠN'),
    ("Vậy em trả lời thẳng. Tính số làm ra, hai nước gần ngang nhau. Tính lương bình quân của người làm công năm hai nghìn không trăm hai mươi tư, bên mình khá hơn rõ. "
     "Nhưng riêng nghề chạy xe, tiền dầu bên mình nặng hơn nhiều. Nên con số vượt Indonesia không phải là lý do để anh Nghĩa bớt cước. Chị Loan thở phào: vậy là cứ tính theo cuốn sổ nhà mình."), nguoc=True),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: Việt Nam vượt Philippines', cap=('LẦN TRƯỚC: NĂM 2020', 'VIỆT NAM VƯỢT PHILIPPINES'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · GDP BÌNH QUÂN ĐẦU NGƯỜI (USD)', so='Bảng IMF 10/2026 (em đối chiếu)', dau='LẦN TRƯỚC', dieu=[
        ('Năm 2019', 'VIỆT NAM 3.439 · PHILIPPINES 3.512'), ('Năm 2020', 'VIỆT NAM 3.549 · PHILIPPINES 3.313'), ('Năm 2026', 'VIỆT NAM 5.259 · PHILIPPINES 4.360')]),
      say=("Chuyện này từng xảy ra. Năm hai nghìn không trăm hai mươi, năm dịch bệnh, Việt Nam vượt Philippines. Lúc ấy hơn khoảng bảy phần trăm. Sáu năm sau, khoảng cách nới ra hơn hai mươi phần trăm.")),
 dict(k='checklist', anh=HCM, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: năm trước đó còn thua', V_), ('Giống: cùng bảng IMF, theo USD', V_), ('Khác: 2020 họ tụt, nay vẫn tăng', G_), ('Khác: tới 2030 dự chỉ hơn 2%', G_)],
      say=("Hai điểm giống: ngay năm trước đó mình còn thua, và đều đo bằng đô la trên cùng một bảng. "
           "Hai điểm khác: năm ấy số của Philippines tụt xuống, còn Indonesia nay vẫn nhích lên. "
           "Và lần này IMF dự báo tới năm hai nghìn không trăm ba mươi, mình vẫn chỉ hơn Indonesia khoảng hai phần trăm.")),
 dict(k='text', anh=LUA, cap=('VƯỢT MỘT NĂM THÌ DỄ', 'BỎ XA MỚI LÀ KHÓ'), cols=CC,
      say=("Điều này nghĩa là gì với túi tiền anh chị? Thứ hạng năm nay chỉ là một tấm ảnh chụp. Lương có tăng đều nhiều năm hay không mới là thứ nằm trong ví.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường của anh Nghĩa', anh=HCM, cap=('3 CON ĐƯỜNG', 'KHI BẠN HÀNG XIN BỚT CƯỚC'), cols=CC, moc=True,
      cards=[('GIỮ NGUYÊN GIÁ', 'Mỗi chuyến vẫn đủ tiền góp', 'Có thể mất bớt chuyến'), ('BỚT, ĐỔI LẤY NHIỀU CHUYẾN', 'Xe chạy đều, ít nằm bãi', 'Phải ghi rõ số chuyến'),
             ('GẮN CƯỚC VỚI GIÁ DẦU', 'Dầu lên thì cước lên', 'Dầu xuống thì cước xuống')],
      say=("Ba con đường, em không chọn thay. Một, giữ nguyên giá, có thể mất bớt chuyến. Hai, bớt một ít, đổi lại Budi cam kết nhiều chuyến hơn. "
           "Ba, gắn cước với giá dầu: dầu lên thì cước lên, dầu xuống thì cước xuống.")),
 dict(k='call', cap=('ANH NGHĨA: DẦU VIỆT NAM ĐẮT HƠN', 'MÌNH TÍNH THEO GIÁ DẦU NHÉ'), cols=CC, moc=True, call=dict(ten='Budi – Jakarta', phu='Đang gọi', mau=G_, loi=[
        'Dầu ở Việt Nam đắt hơn gấp đôi', 'Mình gắn cước theo giá dầu nhé', 'Được, tôi gửi bản nháp']),
      say=("Tối đó anh Nghĩa gọi lại, kể rằng dầu ở Việt Nam đắt hơn gấp đôi, rồi đề nghị gắn cước theo giá dầu. Budi cười lớn, hứa gửi một bản nháp.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=SG, cap=('PHÉP THỬ 5 PHÚT', 'THU NHẬP NHÀ MÌNH TĂNG MẤY %?'), cols=CC, moc=True,
      items=[('A. Tăng trên 8,9%', G_), ('B. Tăng từ 4,4% đến 8,9%', V_), ('C. Tăng dưới 4,4%', R_)],
      say=("Phép thử cho nhà mình: lấy thu nhập một tháng của cả nhà năm nay, so với năm ngoái. "
           "A, tăng trên tám phẩy chín phần trăm, nhanh hơn mức tăng GDP bình quân đầu người mà IMF ước, tính bằng đô la. B, ở giữa. "
           "C, dưới bốn phẩy bốn phần trăm, tức chưa theo kịp giá cả tăng trong mười một tháng qua.")),
 dict(k='giay', cap=('VÍ DỤ: NĂM NGOÁI', 'NHÀ THU 20 TRIỆU MỘT THÁNG'), cols=CC, giay=dict(
        tieu_de='NHÀ NĂM NGOÁI THU 20 TRIỆU/THÁNG', so='IMF 10/2026 (tính bằng USD) · Cục Thống kê, CPI bình quân 11 tháng 2026 tăng 4,44% · mốc tự soi', dau='EM TÍNH', dieu=[
        ('A', 'NAY TRÊN 21,8 TRIỆU'), ('B', 'NAY TỪ 20,9 ĐẾN 21,8 TRIỆU'), ('C', 'NAY DƯỚI 20,9 TRIỆU')]),
      say=("Ví dụ năm ngoái nhà thu hai mươi triệu một tháng, thì năm nay phải trên hai mươi mốt triệu tám trăm nghìn mới là A. Dưới hai mươi triệu chín trăm nghìn là C.")),
 dict(k='checklist', anh=HCM, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRONG VÀI THÁNG TỚI'), cols=CC, moc=True,
      items=[('Giá xăng dầu đầu năm 2027', V_), ('Tỷ giá đồng và rupiah', V_), ('Bảng IMF tháng 4/2027', V_)],
      say=("Ba điều nên theo dõi. Một, giá xăng dầu ở các kỳ điều hành đầu năm tới. "
           "Hai, tỷ giá của hai đồng tiền. Ba, bảng IMF tháng Tư, xem thứ hạng có đổi lại không.")),
 dict(k='chat', cap=('BẢN NHÁP CỦA BUDI', 'CƯỚC ĐI THEO GIÁ DẦU'), cols=CC, chat=dict(ten='Budi – Jakarta', tv='Đang hoạt động', gio='19:30', mau=G_, msgs=[
        ('Budi', 'Cước đi theo giá dầu, ghi rõ từng tháng'),
        ('Budi', 'Tôi vẫn nghĩ anh giàu hơn tôi'),
        ('me', 'Vậy cuối năm tôi mời cà phê')]),
      say=("Chiều thứ Ba, bản nháp của Budi tới: cước đi theo giá dầu, ghi rõ từng tháng. Cuối tin, Budi vẫn đùa rằng anh Nghĩa giàu hơn. Anh hẹn mời lại một ly cà phê.")),
 D3('pk', (NGHIA, 'noi', 'relief'), (VO, 'noi', 'smile'), 'KẾT · TỐI THỨ BA · NHÀ ANH NGHĨA', ('TỜ RUPIAH LẠI Ở TRÊN KÍNH', 'SỔ CHI TIÊU THÊM MỘT DÒNG'),
    ("Tối thứ Ba, tờ rupiah lại được cài lên kính xe. Trong sổ chi tiêu, chị Loan ghi thêm một dòng: nước vượt thì mừng, nhà mình có vượt chính mình năm ngoái không?"), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'NHÀ ANH CHỊ TĂNG MẤY %?'), cols=CC,
      say=("So với năm ngoái, thu nhập nhà anh chị ở A, B hay C? Và khoản nào đang ăn mất phần tăng thêm nhiều nhất: tiền xăng, tiền chợ hay tiền học?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Việt Nam Vượt Indonesia 5.259 Vs 5.153 USD: Ai Giàu Hơn?'
MT = ("Việt Nam vượt Indonesia về GDP bình quân đầu người: IMF (bản 10/2026) ước năm 2026 mỗi người Việt 5.259 USD, mỗi người Indonesia 5.153 USD. Vậy túi tiền người Việt và người Indonesia thật ra ai hơn, vì sao? "
      "Anh Nghĩa, 41 tuổi, tài xế xe tải ở Bình Dương cũ (nay thuộc TP.HCM), được Budi, bạn hàng Indonesia, nhắn: nước anh giàu hơn rồi, bớt cước cho tôi nhé? "
      "Ba chi tiết, một lần trước (Việt Nam – Philippines năm 2020) và một phép thử 5 phút cho thu nhập nhà mình.\n\n"
      "Nguồn số liệu (nên xem hết phim rồi đọc):\n"
      "• Báo Thế giới và Việt Nam 31/10/2026; SCMP 4/11/2026; CafeF 6/11/2026: dẫn IMF, Triển vọng kinh tế thế giới 10/2026 – GDP bình quân đầu người và quy mô kinh tế 2025, 2026, 2030\n"
      "• IMF DataMapper, bản 10/2026 (imf.org): GDP bình quân đầu người Việt Nam, Indonesia, Philippines từ 2019\n"
      "• Bisnis.com 23/12/2025, Kontan 22/12/2026 (Indonesia): số liệu dùng để quy đổi rupiah\n"
      "• VietBao.vn 24/12/2026 (điều hành của liên Bộ từ 15h 24/12): giá bán lẻ trong nước; Bisnis.com 22/12/2026: giá bán lẻ tại Indonesia\n"
      "• Thương hiệu và Công luận 21/12/2026: giá gạo chợ lẻ; Industry.co.id 11/12/2026 (Cơ quan Lương thực Indonesia): giá gạo bình quân cả nước\n"
      "• ILOSTAT, số năm 2024\n"
      "• Katadata 9/12/2026, VietnamPlus 3/11/2026\n"
      "• Thị trường Tài chính Tiền tệ 3/12/2026 – Cục Thống kê: CPI bình quân 11 tháng 2026 tăng 4,44%\n"
      "• Em tự tính: quy đổi 1 rupiah = 1,416 đồng (26.120 đồng/USD chia 18.446 rupiah/USD, ngày 22/12/2026) và các tỷ lệ trên. "
      "Số năm 2026 là số ước, năm chưa chốt; năm 2030 là dự báo. Số ILO là bình quân từ khảo sát từng nước, gạo hai nước không cùng loại: chỉ để so tương đối. Mốc A/B/C là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-30', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Kiểm lại trước khi đăng 30/12: giá diesel (kỳ 24/12 còn hiệu lực tới kỳ kế tiếp, dự kiến 31/12)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Việt Nam vượt Indonesia', 'GDP bình quân đầu người', 'Việt Nam Indonesia', 'GDP Việt Nam 2026', 'IMF 2026', 'kinh tế Việt Nam', 'thu nhập người Việt', 'giá xăng dầu', 'Indonesia', 'chứng khoán Huy Nguyễn'],
    bia_hook=['CHỈ HƠN 106 ĐÔ', 'VÍ AI DÀY???'], badge='MỖI NGƯỜI, CẢ NĂM', bia_anh=HCM,
    bia_hook_b=['VƯỢT INDONESIA', 'THẬT KHÔNG???'], badge_b='TÀI XẾ VÀ BẠN HÀNG',
    bia_hook_c=['5.259 > 5.153', 'TÚI AI DÀY???'], badge_c='USD/NGƯỜI 2026 · IMF',
    reel_hook='VIỆT NAM VƯỢT INDONESIA RỒI|SAO ANH TÀI XẾ VẪN ĐẾM TIỀN DẦU???',
    fb_post=("IMF (bản 10/2026): năm 2026 GDP bình quân đầu người Việt Nam ước 5.259 USD, Indonesia 5.153 USD – Việt Nam vượt Indonesia. Nhưng túi tiền thật thì ai hơn?\n"
             "👉 Bạn hàng Indonesia nhắn tài xế xe tải: nước anh giàu hơn rồi, bớt cước nhé?\n👉 Tờ tiền trên kính xe, tấm ảnh cây xăng, câu hỏi cậu phụ xe – ba chi tiết nói gì?\n"
             "Kèm một phép thử 5 phút cho thu nhập nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: VIỆT NAM VƯỢT INDONESIA (GDP/NGƯỜI) – TÚI TIỀN AI HƠN (NV1 25/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ntp = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ntp, len(S)))
    print('ảnh thật File:', sum(1 for c in S if str(c.get('anh', '')).startswith('File:') and c['k'] == 'text'))
    from collections import defaultdict
    bc = defaultdict(int)
    for c in S:
        if c['k'] == '3d': bc[c['set']] += len(c['say'].split())
    print('bối cảnh 3D:', {k: '%.1f%%' % (100 * v / t3) for k, v in bc.items()}, '| số bối cảnh', len(bc))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
