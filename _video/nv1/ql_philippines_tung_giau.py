# -*- coding: utf-8 -*-
# NV1 26/12/2026 – VIDEO DÀI kênh chính "Philippines từng giàu hơn Hàn Quốc, vì sao đi chậm lại – bài học túi tiền" (KEY CH0101PH, lô 20261226_0105, đăng thứ Sáu 1/1/2027 20:00)
# Nguồn (mở 26/12/2026):
#  - World Bank, WDI (api.worldbank.org, bản cập nhật 16/12/2026):
#    NY.GDP.PCAP.CD (GDP/người, USD hiện hành): 1960 PHL 269,5 / KOR 158,8 / THA 102,8; 1962 PHL 166,7 / KOR 106,6 / THA 116,2; 1969 PHL 261,1 / KOR 245,5; 1970 PHL 200,9 / KOR 281,8;
#      1982 PHL 832,5 / THA 770,4; 1983 PHL 723,4 / THA 826,9; 2017 PHL 3.038 / VNM 2.956; 2018 PHL 3.168 / VNM 3.222; 2025 PHL 4.170,7 / VNM 5.066,0 / THA 8.055,7 / KOR 36.408,3.
#    NY.GDP.PCAP.KD (USD giá cố định 2015) PHL: 1982 1.898,1; 1985 1.537,7; 2003 1.892,8; 2004 1.978,3. NY.GDP.MKTP.KD.ZG PHL 1984 -7,0; 1985 -6,9. FP.CPI.TOTL.ZG PHL 1982 10,2; 1984 50,3; VNM 2025 3,3.
#    PA.NUS.FCRF (tỷ giá bình quân năm, peso/USD): 1960 2,0; 1982 8,5; 1983 11,1; 1984 16,7; 1985 18,6; 2025 57,5.
#    BX.TRF.PWKR.DT.GD.ZS (kiều hối cá nhân % GDP) PHL 2025 8,5; NV.IND.MANF.ZS (công nghiệp chế biến % GDP) 2025 PHL 15,3 (năm 2000: 25,3) / VNM 24,5 / KOR 27,8. DT.DOD.DECT.GN.ZS (nợ nước ngoài % GNI) PHL 1982 59,3; 1983 65,6; 1985 79,2; VNM 2025 26,3. Tăng trưởng PHL 1975-1980 đều trên 5%; VNM 2022 8,5, 2023 5,0, 2024 7,0, 2025 8,0. Tỷ giá VND/USD bình quân 2022 23.271; 2024 24.165.
#  - NBER, chương về nợ Philippines (nber.org/chapters/c9053.pdf): hạ giá peso 5/10/1983; hoãn trả nợ 90 ngày tuyên bố 17/10/1983 (thứ Hai); việc làm công nghiệp giảm ~9% từ 1983 tới 1985; thất nghiệp 14% tháng 1/1985; hạn 90 ngày được gia hạn thêm sáu lần (tr. 541).
#  - CS Monitor 6/10/1983: 11 lên 14 peso/USD. GMA News 2/4/2019 (dẫn NYT 15/10/1983): hoãn 90 ngày với phần nợ GỐC đến hạn. The Philippine Star 22/4/2019: thuốc men khan hiếm vì không nhập được.
#  - Daily Tribune 22/12/2026: 64,237 peso/USD ngày 21/12, thấp kỷ lục. Daily Tribune 4/12/2026: lạm phát 11/2026 7,4%, riêng gạo 19,8%.
#  - ILOSTAT (EAR_EMTA_SEX_CUR_NB, mở 26/12/2026): lương bình quân tháng người làm công 2024: VN 355,0 USD; PHL 323,4 USD; theo sức mua (PPP) VN 1.198, PHL 893.
# Em tự tính: 269,5/158,8 = 1,70 lần; 36.408/4.171 = 8,7 lần; 1.000 USD = 8.540 peso (1982), 18.607 peso (1985) = 2,18 lần; mức 1982 trở lại năm 2004 = 22 năm.
#   Nhà ông Chính (giả định): vay 500 triệu, 10 năm, lãi 11%/năm: tháng đầu gốc 4,17 + lãi 4,58 = 8,75 triệu. Thu gửi 16 + thu khác 11 = 27, trừ chi 18 và trả nợ 8,75 còn dư 0,25 khi tiền vẫn về. Tiền gửi ngừng thì thu còn 11, để dành 60: không vay 60/7 = 8,6 tháng; có vay 60/15,75 = 3,8 tháng.
# Mốc truyện: thứ Bảy 26/12 (tối) -> Chủ nhật 27/12 (quán nước) -> thứ Hai 28/12 (ngân hàng, văn phòng) -> thứ Tư 30/12 (kết). Đăng 1/1/2027.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261226_0105'
KEY = 'CH0101PH'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
MNL = 'ov:Manila skyline night||Manila skyline'
MK1 = 'File:Makati Skyline August 2020.jpg'
MK2 = 'File:Skyline of Makati at night.jpg'
SEOUL = 'ov:Seoul skyline night||Seoul skyline'
SG = 'File:Saigon at Blue Hour.jpg'
XEMAY = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
COM = 'File:White_rice_at_a_restaurant.jpg'
KCN = 'File:Song Cong 1 Industrial Park 1.jpg'
CANG = 'File:Haiphong industrial park and docks in 2015 02.jpg'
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

BACH = 'hung'; CHINH = 'bohung'; HUY = ('huy', 'chitay', 'smile')
WB = 'Ngân hàng Thế giới, cập nhật 16/12/2026'
S = [
 dict(k='giay', ch='Mở đầu', cap=('MỘT NƯỚC XIN KHẤT NỢ', '90 NGÀY'), cols=CR, giay=dict(
        tieu_de='MANILA, THỨ HAI 17/10/1983', so='NBER, Cục Nghiên cứu Kinh tế Quốc gia Mỹ (ngày); GMA News 2/4/2019 (nợ gốc)', dau='NĂM 1983', dieu=[
        ('Philippines tuyên bố', 'HOÃN TRẢ NỢ NƯỚC NGOÀI'), ('Thời hạn', '90 NGÀY'), ('Phần được hoãn', 'TIỀN GỐC ĐẾN HẠN')]),
      say=("Nếu ngày mai nhà anh chị phải đi khất nợ chín mươi ngày, bữa cơm trong nhà sẽ đổi khác thế nào? "
           "Thứ Hai, ngày mười bảy tháng mười năm một nghìn chín trăm tám mươi ba, cả một đất nước đã phải làm đúng việc đó. Đó là Philippines.")),
 dict(k='bars', anh=MNL, cap=('NĂM 1960, PHILIPPINES', 'ĐỨNG TRÊN HÀN QUỐC'), cols=CC,
      top='GDP BÌNH QUÂN ĐẦU NGƯỜI NĂM 1960, USD HIỆN HÀNH, THEO TỶ GIÁ CHÍNH THỨC LÚC ĐÓ · NGÂN HÀNG THẾ GIỚI',
      bars=[('Philippines', 269.5, G_, '270 USD'), ('Hàn Quốc', 158.8, V_, '159 USD'), ('Thái Lan', 102.8, X_, '103 USD')],
      say=("Lạ ở chỗ, hai mươi ba năm trước đó, nước này còn đứng trên cả Hàn Quốc. Năm một nghìn chín trăm sáu mươi, tính theo đầu người, họ được khoảng hai trăm bảy mươi đô. Hàn Quốc chỉ một trăm năm mươi chín.")),
 D3('pk', (CHINH, 'noi', 'worried'), (BACH, 'noi', 'smile'), 'THỨ BẢY 26/12 · NHÀ ÔNG CHÍNH, HẢI PHÒNG', ('"NGÀY XƯA HỌ GIÀU THẾ', 'SAO GIỜ ĐI CHẬM LẠI?"'),
    ("Tối thứ Bảy, anh Bách, kỹ sư ở Hải Phòng, vừa đi công tác Manila về. Bố anh, ông Chính, hỏi: ngày xưa bên ấy giàu lắm cơ mà, sao giờ đi chậm lại? "
     "Anh Bách mở điện thoại, cho bố xem ba tấm ảnh.")),
 dict(k='checklist', anh=MNL, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng chữ gạch trong sổ cũ', V_), ('2. Thùng các-tông sau cánh cửa', V_), ('3. Chiếc áo xanh treo trên tường', V_)],
      say=("Cả ba chụp ở nhà bà Luz, chủ nhà trọ của anh. Một, dòng chữ bị gạch đi viết lại trong cuốn sổ cũ. "
           "Hai, cái thùng các-tông sau cánh cửa. Ba, chiếc áo xanh treo trên tường. Anh chị nhớ giúp em, cuối phim có phép thử cho nhà mình.")),
 # ---- Chương 1
 dict(k='text', ch='Chương 1 – Từ trên cao đi xuống', anh=MK1, cap=('GDP BÌNH QUÂN ĐẦU NGƯỜI', 'CẢ NƯỚC LÀM RA, CHIA ĐỀU'), cols=CC,
      say=("Con số vừa rồi là GDP bình quân đầu người: lấy tất cả những gì cả nước làm ra trong một năm, chia đều cho từng người dân. Nó không phải tiền lương, nhưng cho biết nước nào làm ra nhiều hơn.")),
 dict(k='giay', cap=('BA LẦN BỊ VƯỢT', 'TRONG GẦN SÁU MƯƠI NĂM'), cols=CR, moc=True, giay=dict(
        tieu_de='NĂM PHILIPPINES BỊ VƯỢT · GDP ĐẦU NGƯỜI, USD', so=WB + ' · em đối chiếu', dau='SỐ THẬT', dieu=[
        ('Hàn Quốc vượt, 1970', '282 SO VỚI 201'), ('Thái Lan vượt, 1983', '827 SO VỚI 723'), ('Việt Nam vượt, 2018', '3.222 SO VỚI 3.168')]),
      say=("Sau đó, từng nước đi qua họ. Hàn Quốc vượt năm một nghìn chín trăm bảy mươi. Rồi tới Thái Lan. "
           "Còn Việt Nam, theo bảng này, vượt năm hai nghìn không trăm mười tám.")),
 dict(k='bars', anh=SEOUL, cap=('NĂM 2025', 'THỨ TỰ ĐÃ ĐẢO NGƯỢC'), cols=CR, moc=True,
      top='GDP BÌNH QUÂN ĐẦU NGƯỜI NĂM 2025, USD HIỆN HÀNH · NGÂN HÀNG THẾ GIỚI',
      bars=[('Philippines', 4170.7, R_, '4.171 USD'), ('Việt Nam', 5066, G_, '5.066 USD'), ('Hàn Quốc', 36408.3, V_, '36.408 USD')],
      say=("Tới năm hai nghìn không trăm hai mươi lăm, mỗi người Philippines làm ra hơn bốn nghìn một trăm đô, người Việt hơn năm nghìn. Còn Hàn Quốc, nước từng đứng sau, lên hơn ba mươi sáu nghìn đô.")),
 D3('cf', (BACH, 'noi', 'smile'), (CHINH, 'noi', 'worried'), 'SÁNG CHỦ NHẬT 27/12 · QUÁN NƯỚC ĐẦU NGÕ', ('"BÀ LUZ LẬT SỔ', 'RỒI LẮC ĐẦU"'),
    ("Sáng Chủ nhật, hai bố con ra quán nước đầu ngõ. Anh Bách kể: hôm trả phòng, bà Luz lấy cuốn sổ cũ ra khoe. Có một dòng ghi năm tám mươi hai, về sau bị gạch đi viết lại ba lần. "
     "Hỏi thì bà chỉ lắc đầu, gấp sổ lại.")),
 dict(k='chat', cap=('ẢNH CHỤP Ở MANILA', 'SAU CÁNH CỬA NHÀ BÀ LUZ'), cols=CC, moc=True, chat=dict(ten='Bà Luz – Manila', tv='Đang hoạt động', gio='08:15', mau=G_, msgs=[
        ('me', 'Cháu về tới nhà rồi ạ'),
        ('Bà Luz', 'Tốt quá. Cháu để quên cái ô ở đây'),
        ('me', 'Cái thùng sau cửa bà vẫn giữ ạ?'),
        ('Bà Luz', 'Giữ chứ. Bọn trẻ cấm bà vứt đi')]),
      say=("Đúng lúc ấy bà Luz nhắn tin. Anh hỏi đùa: cái thùng sau cửa bà vẫn giữ ạ? Bà đáp: giữ chứ, bọn trẻ cấm bà vứt đi.")),
 D3('cf', (CHINH, 'noi', 'worried'), (BACH, 'noi', 'smile'), 'SÁNG CHỦ NHẬT 27/12 · QUÁN NƯỚC ĐẦU NGÕ', ('"CÒN CHIẾC ÁO XANH', 'LÀ CỦA AI?"'),
    ("Ông Chính phóng to tấm ảnh thứ ba: còn chiếc áo xanh này của ai? Anh Bách bảo, lúc anh hỏi, bà Luz vuốt tay áo một lúc, rồi nói sang chuyện khác. "
     "Ông Chính nhìn tấm ảnh lâu hơn hai tấm kia, tách trà trên tay nguội lúc nào chẳng hay."), nguoc=True),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Hai năm khó nhất', cap=('GIÁ CẢ NĂM 1984', 'TĂNG KHOẢNG 50%'), cols=CR, moc=True, giay=dict(
        tieu_de='PHILIPPINES, HAI NĂM SAU NGÀY KHẤT NỢ', so='NBER (số lần hoãn thêm) · ' + WB, dau='SỐ THẬT', dieu=[
        ('Hạn 90 ngày', 'HOÃN THÊM 6 LẦN'), ('Giá cả năm 1984', 'TĂNG 50,3%'), ('Kinh tế năm 1984', 'GIẢM 7,0%'), ('Kinh tế năm 1985', 'GIẢM TIẾP 6,9%')]),
      say=("Chín mươi ngày rồi vẫn chưa xong, họ phải xin hoãn thêm sáu lần nữa. Năm sau, giá cả tăng khoảng năm mươi phần trăm. Giỏ hàng đang một trăm đồng, thành một trăm năm mươi. Cùng lúc, cả nước làm ra ít đi, hai năm liền.")),
 dict(k='text', anh=COM, cap=('TIỀN VẪN CÓ TRONG TAY', 'MÀ MUA ĐƯỢC ÍT HƠN'), cols=CC,
      say=("Báo Philippines sau này nhớ lại: đến thuốc men cũng khan, vì công ty dược không nhập được hàng. Nghĩa là với một gia đình, tiền vẫn có trong tay, mà mua được ít hơn, có thứ còn chẳng có để mua.")),
 dict(k='bignum', short=True, anh=MNL, cap=('MẤT 22 NĂM', 'MỚI VỀ LẠI MỨC CŨ'), cols=CR,
      value=22, fmt='{:.0f}', unit=' NĂM', top='GDP ĐẦU NGƯỜI ĐÃ TRỪ TĂNG GIÁ: MỨC 1982 TỚI 2004 MỚI TRỞ LẠI · NGÂN HÀNG THẾ GIỚI, EM ĐỐI CHIẾU',
      sub='1982: 1.898 · 1985: 1.538 · 2004: 1.978 (USD giá cố định 2015)', col=R_,
      say=("Đây mới là con số làm em giật mình. Trừ đi phần tăng giá, mức làm ra trên đầu người của năm tám mươi hai, mãi tới năm hai nghìn không trăm linh bốn mới trở lại. Hai mươi hai năm. "
           "Đứa trẻ sinh ra lúc ấy đã đi làm rồi.")),
 D3('nh', (CHINH, 'noi', 'smile'), (BACH, 'noi', 'worried'), 'SÁNG THỨ HAI 28/12 · QUẦY NGÂN HÀNG', ('"VAY 500 TRIỆU XÂY THÊM TẦNG', 'BÁC TRẢ BẰNG KHOẢN NÀO Ạ?"'),
    ("Hoá ra ông Chính hỏi chuyện Philippines là có lý do. Sáng thứ Hai, ông rủ con ra ngân hàng, hỏi vay năm trăm triệu xây thêm một tầng. "
     "Chị nhân viên hỏi: bác định trả nợ bằng khoản thu nào ạ? Ông Chính liếc sang con trai, rồi bảo: để về nhà tính đã. Anh Bách cầm tờ hướng dẫn vay, cả đoạn đường về cứ gấp vào mở ra."), nv=True),
 dict(k='giay', cap=('BA CÂU HỎI', 'MANG TỚI VĂN PHÒNG'), cols=CC, giay=dict(
        tieu_de='BA CÂU ANH BÁCH GHI LẠI', so='Sổ tay, trưa thứ Hai 28/12', dau='SỔ TAY', dieu=[
        ('Câu 1', 'DÒNG CHỮ GẠCH THÌ LIÊN QUAN GÌ?'), ('Câu 2', 'CÁI THÙNG THÌ LIÊN QUAN GÌ?'), ('Câu 3', 'CHIẾC ÁO THÌ LIÊN QUAN GÌ?')]),
      say=("Trên đường về, anh Bách ghi ba câu. Dòng chữ gạch, cái thùng, chiếc áo thì liên quan gì tới chuyện một nước chậm lại? Và liên quan gì tới tầng nhà bố định xây?")),
 # ---- Chương 3
 D3('vp', HUY, (CHINH, 'noi', 'worried'), 'CHIỀU THỨ HAI 28/12 · VĂN PHÒNG', ('"NƯỚC MÌNH CÓ THÀNH', 'NHƯ THẾ KHÔNG?"'),
    ("Chiều hôm đó hai bố con ghé em. Ông Chính hỏi thẳng: rồi nước ta có thành như thế không, và khoản vay này có nên không? Em xin ghép ba chi tiết trước. "
     "Một nước chậm lại vì nhiều lẽ, đây chỉ là ba lẽ em hiểu được từ số liệu."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (BACH, 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG CHỮ GẠCH TRONG SỔ', ('CHI TIẾT 1: NỢ BẰNG ĐÔ LA', 'KIẾM TIỀN BẰNG PESO'),
    ("Chi tiết một, dòng chữ gạch. Anh Bách vừa gọi hỏi lại: năm ấy bà Luz vay người chị họ bên Mỹ một nghìn đô, mở tiệm may. Bà kiếm tiền bằng peso, nhưng nợ thì ghi bằng đô la."), nguoc=True),
 dict(k='call', cap=('BÀ LUZ KỂ LẠI', 'DÒNG CHỮ GẠCH BA LẦN'), cols=CR, moc=True, call=dict(ten='Bà Luz – Manila', phu='Đang gọi', mau=G_, loi=[
        'Bà vay đúng 1.000 đô thôi', 'Mà đồng peso cứ mất giá', 'Nên bà phải viết lại ba lần']),
      say=("Bà Luz cười qua điện thoại: vay đúng một nghìn đô thôi, mà đồng peso cứ mất giá. Nên số peso phải trả cứ gạch đi, viết lại, lần sau to hơn lần trước.")),
 dict(k='bars', anh=MNL, cap=('CÙNG MÓN NỢ 1.000 USD', 'PHẢI TRẢ HƠN GẤP ĐÔI'), cols=CR, moc=True,
      top='1.000 USD ĐỔI RA PESO, TỶ GIÁ BÌNH QUÂN NĂM · NGÂN HÀNG THẾ GIỚI, EM TỰ TÍNH',
      bars=[('Năm 1982', 8540, G_, '8.540 peso'), ('Năm 1983', 11113, V_, '11.113 peso'), ('Năm 1985', 18607, R_, '18.607 peso')],
      say=("Năm tám mươi hai, một nghìn đô là khoảng tám nghìn rưỡi peso. Ba năm sau, vẫn món nợ ấy, thành hơn mười tám nghìn peso. Bà chẳng vay thêm đồng nào mà nợ hơn gấp đôi.")),
 dict(k='giay', cap=('CẢ NƯỚC CŨNG NỢ NHƯ VẬY', 'TIỀN NƯỚC NGOÀI'), cols=CR, moc=True, giay=dict(
        tieu_de='NỢ NƯỚC NGOÀI SO VỚI THU NHẬP CẢ NƯỚC', so=WB + ' · tính trên tổng thu nhập quốc gia', dau='SỐ THẬT', dieu=[
        ('Philippines, năm 1983', '65,6%'), ('Philippines, năm 1985', '79,2%'), ('Việt Nam, năm 2025', '26,3%')]),
      say=("Cả nước lúc đó cũng ở thế giống bà. Cứ làm ra một trăm đồng thì nợ nước ngoài khoảng sáu mươi sáu đồng, hai năm sau lên gần tám mươi. Việt Nam năm hai nghìn không trăm hai mươi lăm thì khoảng hai mươi sáu đồng.")),
 dict(k='text', anh=MK2, cap=('SỐ NĂM 1960', 'CŨNG PHẢI ĐỌC DÈ DẶT'), cols=CC,
      say=("Cũng vì tỷ giá, con số năm sáu mươi phải đọc dè dặt. Hai năm sau, peso hạ giá, hai trăm bảy mươi đô chỉ còn một trăm sáu mươi bảy. Dù vậy, họ vẫn đứng trên Hàn Quốc và Thái Lan.")),
 D3('vp', HUY, (BACH, 'noi', 'smile'), 'CHI TIẾT 2 · THÙNG CÁC-TÔNG SAU CÁNH CỬA', ('CHI TIẾT 2: THÙNG QUÀ', 'CON GÁI GỬI TỪ DUBAI'),
    ("Chi tiết hai, cái thùng. Con gái bà Luz làm việc ở Dubai, mỗi dịp Giáng sinh lại gửi về một thùng quà. "
     "Bọn trẻ giữ cái thùng, vì trên đó có nét chữ của mẹ. Rất nhiều gia đình bên ấy sống như vậy."), nguoc=True),
 dict(k='giay', cap=('TIỀN NGƯỜI ĐI XA GỬI VỀ', 'BẰNG 8,5% GDP'), cols=CC, moc=True, giay=dict(
        tieu_de='KIỀU HỐI VỀ PHILIPPINES', so=WB, dau='SỐ THẬT', dieu=[
        ('Cả năm 2025', 'BẰNG 8,5% GDP'), ('Nghĩa là', 'LÀM RA 100 ĐỒNG, GỬI VỀ 8,5 ĐỒNG')]),
      say=("Tiền người đi làm xa gửi về, năm hai nghìn không trăm hai mươi lăm, bằng khoảng tám phẩy năm phần trăm những gì cả nước làm ra. Nhưng khoản ấy dựa vào sức khoẻ và công việc của một người ở rất xa.")),
 D3('vp', HUY, (CHINH, 'noi', 'worried'), 'CHI TIẾT 2 · CÂU HỎI Ở QUẦY NGÂN HÀNG', ('"TIỀN TRẢ NỢ', 'LÀ CON THU GỬI TỪ NHẬT"'),
    ("Nghe tới đó, ông Chính im một lúc, rồi mới nói thật. Khoản trả nợ ông định trông vào, là tiền con gái út đang làm ở Nhật gửi về mỗi tháng mười sáu triệu. "
     "Anh Bách quay sang nhìn bố: sao bố không nói với con?")),
 D3('vp', HUY, (BACH, 'noi', 'worried'), 'CHI TIẾT 3 · CHIẾC ÁO XANH TRÊN TƯỜNG', ('CHI TIẾT 3: ÁO THỢ MAY', 'CỦA XƯỞNG ĐÃ ĐÓNG CỬA'),
    ("Chi tiết ba, chiếc áo xanh. Đó là áo thợ của xưởng may nơi bà Luz làm thêm, để trả món nợ kia. Xưởng đóng cửa năm tám mươi lăm, bà giữ lại chiếc áo. "
     "Bà không phải người duy nhất. Từ năm tám mươi ba tới tám mươi lăm, việc làm trong ngành công nghiệp nước này giảm khoảng chín phần trăm."), nguoc=True),
 dict(k='bars', anh=KCN, cap=('PHẦN CỦA NHÀ MÁY', 'TRONG KINH TẾ NĂM 2025'), cols=CC, moc=True,
      top='CÔNG NGHIỆP CHẾ BIẾN, CHẾ TẠO SO VỚI GDP, NĂM 2025 · NGÂN HÀNG THẾ GIỚI',
      bars=[('Philippines', 15.3, R_, '15,3%'), ('Việt Nam', 24.5, G_, '24,5%'), ('Hàn Quốc', 27.8, V_, '27,8%')],
      say=("Tới nay, nhà máy góp khoảng mười lăm phần trăm kinh tế Philippines. Việt Nam gần hai mươi lăm, Hàn Quốc gần hai mươi tám. Em hiểu là: khi trong nước thiếu việc tốt, nhiều người sẽ phải tìm việc ở xa.")),
 dict(k='text', anh=KCN, cap=('MỘT VIỆC LÀM GẦN NHÀ', 'CŨNG LÀ CỦA ĐỂ DÀNH'), cols=CC,
      say=("Điều này nghĩa là gì với túi tiền anh chị? Một suất lương gần nhà có khi ít hơn tiền gửi từ xa. Nhưng lỡ mất việc này, còn có thể tìm việc khác ngay quanh đó, và tối về cả nhà vẫn ngồi chung một mâm.")),
 dict(k='text', anh=CANG, cap=('VAY BẰNG TIỀN GÌ', 'VÀ LẤY GÌ ĐỂ TRẢ?'), cols=CC,
      say=("Ghép lại, ba chỗ yếu: nợ đô la mà kiếm peso, sống nhờ người đi xa, và nhà máy trong nước ít dần. Vay nợ không xấu. Đáng hỏi là vay bằng tiền gì, và lấy gì để trả.")),
 # ---- Chương 4
 dict(k='giay', ch='Chương 4 – Việt Nam bây giờ thì sao?', cap=('PHILIPPINES HÔM NAY', 'PESO THẤP KỶ LỤC'), cols=CR, moc=True, giay=dict(
        tieu_de='PHILIPPINES CUỐI NĂM 2026', so='Daily Tribune 22/12/2026 và 4/12/2026', dau='TIN THẬT', dieu=[
        ('Ngày 21/12/2026', '64,237 PESO ĐỔI 1 USD'), ('Giá cả tháng 11', 'TĂNG 7,4% SO VỚI NĂM TRƯỚC'), ('Riêng giá gạo', 'TĂNG 19,8%')]),
      say=("Chuyện chưa hẳn là quá khứ. Ngày hai mươi mốt tháng mười hai vừa rồi, đồng peso xuống mức thấp kỷ lục. Tháng mười một, giá gạo bên ấy cao hơn năm trước gần hai mươi phần trăm. Nhà có người gửi đô la về thì đổi được nhiều peso hơn, nhưng ra chợ lại tốn hơn.")),
 dict(k='giay', cap=('LƯƠNG LÀM CÔNG MỘT THÁNG', 'QUY RA ĐÔ, HƠN CHƯA XA'), cols=CC, moc=True, giay=dict(
        tieu_de='LƯƠNG BÌNH QUÂN THÁNG, NGƯỜI LÀM CÔNG, NĂM 2024', so='ILOSTAT (Tổ chức Lao động Quốc tế), mở ngày 26/12/2026 · quy ra USD · so tương đối', dau='SỐ THẬT', dieu=[
        ('Việt Nam', '355 USD'), ('Philippines', '323 USD'), ('Tính theo giá cả từng nước', '1.198 SO VỚI 893 (ĐÔ LA PPP)')]),
      say=("Còn mình hơn họ bao nhiêu? Lương người làm công ở Việt Nam bình quân khoảng ba trăm năm mươi lăm đô một tháng, bên họ khoảng ba trăm hai mươi ba. Đó là số năm hai nghìn không trăm hai mươi tư, quy ra đô. Hơn, nhưng chưa xa. Tính theo giá chợ mỗi nước thì mình hơn nhiều hơn.")),
 dict(k='checklist', anh=HCM, cap=('PHILIPPINES 1982, VIỆT NAM NAY', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: từng nhiều năm tăng khá', V_), ('Giống: nội tệ yếu dần so với đô', V_), ('Khác: nợ ngoài 59%, ta 26%', G_), ('Khác: giá tăng 10%, ta 3%', G_)],
      say=("So Philippines ngay trước cơn khó với Việt Nam nay. Hai điểm giống: kinh tế từng nhiều năm tăng khá, và tiền trong nước yếu dần so với đô la. "
           "Hai điểm khác: nợ nước ngoài của ta nhẹ hơn nhiều. Và năm tám mươi hai, giá cả của họ đã tăng khoảng mười phần trăm, còn ta năm hai nghìn không trăm hai mươi lăm chỉ hơn ba phần trăm.")),
 D3('vp', HUY, (CHINH, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA ÔNG CHÍNH', ('HAI NƯỚC KHÔNG GIỐNG HẲN', 'NHÀ MÌNH THÌ TÍNH ĐƯỢC'),
    ("Vậy em trả lời thẳng. Số liệu hôm nay chưa giống Philippines năm ấy, nhưng tương lai thì không ai dám chắc. Còn khoản vay, em không quyết thay ông. "
     "Em chỉ thấy một chỗ mỏng: cả món nợ đang đặt lên vai một người ở xa."), nguoc=True),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường của ông Chính', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO TẦNG NHÀ MỚI'), cols=CC, moc=True,
      cards=[('VAY ĐỦ, XÂY NGAY', 'Có nhà rộng sớm', 'Nợ dựa vào tiền gửi về'), ('VAY ÍT, XÂY TỪNG PHẦN', 'Trả được bằng tiền trong nhà', 'Xây lâu, dọn dẹp nhiều lần'),
             ('ĐỂ DÀNH THÊM RỒI XÂY', 'Không lo nợ hằng tháng', 'Vật liệu có thể đắt lên')],
      say=("Ba con đường. Một, vay đủ, xây ngay, nợ dựa vào tiền gửi về. Hai, vay ít thôi, đủ để tiền trong nhà tự trả được. Ba, để dành thêm rồi mới xây, đổi lại vật liệu có thể đắt lên.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=SG, cap=('PHÉP THỬ 90 NGÀY', 'NHÀ MÌNH TRỤ ĐƯỢC BAO LÂU?'), cols=CC, moc=True,
      items=[('A. Trụ được trên 6 tháng', G_), ('B. Trụ được 3 đến 6 tháng', V_), ('C. Trụ được dưới 3 tháng', R_)],
      say=("Phép thử năm phút. Giả sử khoản thu lớn nhất của nhà mình ngừng lại. Lấy tiền để dành, chia cho số tiền thiếu mỗi tháng, tính cả trả nợ. "
           "A, trụ trên sáu tháng. B, từ ba đến sáu tháng. C, dưới ba tháng, tức chưa qua nổi chín mươi ngày.")),
 dict(k='giay', cap=('NHÀ ÔNG CHÍNH', 'NẾU TIỀN GỬI VỀ NGỪNG LẠI'), cols=CR, moc=True, giay=dict(
        tieu_de='ĐỂ DÀNH 60 TRIỆU · CHI 18 · THU CÒN 11 TRIỆU/THÁNG', so='Giả định vay 500 triệu, 10 năm, lãi 11%/năm: tháng đầu trả 8,75 triệu gốc và lãi · em tự tính', dau='EM TÍNH', dieu=[
        ('Không vay', 'THIẾU 7 TRIỆU, TRỤ 8,6 THÁNG'), ('Có vay', 'THIẾU 15,75 TRIỆU, TRỤ 3,8 THÁNG')]),
      say=("Nhà ông Chính để dành được sáu mươi triệu. Không có tiền con gái, còn lương hưu và phần anh Bách góp. Nếu không vay, nhà vẫn trụ hơn tám tháng. Nếu vay đủ, mỗi tháng thêm gần chín triệu trả nợ, chỉ trụ chưa đầy bốn tháng. Từ A rơi xuống B.")),
 dict(k='call', cap=('GỌI SANG NHẬT', 'HỎI Ý CON GÁI ÚT'), cols=CC, moc=True, call=dict(ten='Thu – Nhật Bản', phu='Đang gọi', mau=G_, loi=[
        'Bố tính xây thêm một tầng', 'Con định sang năm về hẳn bố ạ', 'Thế thì bố con mình tính lại']),
      say=("Tối đó ông Chính gọi cho con gái, lần đầu kể chuyện xây nhà. Đầu dây bên kia ngập ngừng: con định sang năm về hẳn, bố ạ. Ông Chính cười: thế thì tính lại.")),
 dict(k='giay', cap=('3 ĐIỀU NÊN THEO DÕI', 'TRONG NĂM 2027'), cols=CC, moc=True, giay=dict(
        tieu_de='BA DÒNG GHI VÀO SỔ NHÀ MÌNH', so='Xem lại mỗi quý một lần', dau='SỔ TAY', dieu=[
        ('1', 'TỶ GIÁ, NẾU CÓ NỢ NGOẠI TỆ'), ('2', 'LÃI VAY SAU THỜI GIAN ƯU ĐÃI'), ('3', 'VIỆC LÀM QUANH NƠI MÌNH Ở')]),
      say=("Ba điều nên theo dõi trong năm mới. Tỷ giá, nếu nhà mình có vay bằng ngoại tệ. Lãi vay, khi hết thời gian ưu đãi. Và việc làm quanh nơi mình ở, còn tuyển người hay đang bớt người.")),
 dict(k='chat', cap=('TIN NHẮN TỪ MANILA', 'THÙNG QUÀ NĂM NAY ĐÃ VỀ'), cols=CC, chat=dict(ten='Bà Luz – Manila', tv='Đang hoạt động', gio='18:20', mau=G_, msgs=[
        ('Bà Luz', 'Thùng quà năm nay về rồi cháu ạ'),
        ('Bà Luz', 'Bọn trẻ hỏi: sang năm mẹ về cùng thùng chứ?'),
        ('me', 'Cháu mong là có ạ')]),
      say=("Chiều thứ Tư, bà Luz nhắn: thùng quà năm nay về rồi. Bọn trẻ chỉ hỏi một câu: sang năm mẹ có về cùng cái thùng không?")),
 D3('pk', (CHINH, 'noi', 'relief'), (BACH, 'noi', 'smile'), 'KẾT · THỨ TƯ 30/12 · NHÀ ÔNG CHÍNH', ('BẢN VẼ CÒN MỘT PHÒNG', 'CHO NGƯỜI SẮP VỀ'),
    ("Tối thứ Tư, bản vẽ thêm một tầng được ông Chính sửa lại, chỉ còn một phòng nhỏ. Ông bảo: phòng này cho cái Thu, khỏi phải gửi thùng quà nào về nữa. Anh Bách cười, ghim bản vẽ lên tường."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'NHÀ ANH CHỊ TRỤ MẤY THÁNG?'), cols=CC,
      say=("Nếu khoản thu lớn nhất ngừng lại, nhà anh chị ở A, B hay C? Và nhà mình đang trông vào lương, vào cửa hàng, hay vào một người ở xa?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Philippines 1960 Giàu Hơn Hàn Quốc, Sao Nay Kém Gần 9 Lần?'
MT = ("Philippines từng giàu hơn Hàn Quốc và Thái Lan: năm 1960, GDP bình quân đầu người khoảng 270 USD, Hàn Quốc 159 USD, Thái Lan 103 USD. Năm 2025, Philippines 4.171 USD, Việt Nam 5.066 USD, Hàn Quốc 36.408 USD (cùng một bảng của Ngân hàng Thế giới, USD hiện hành). Chuyện gì đã xảy ra, và gia đình mình học được gì? "
      "Anh Bách, kỹ sư ở Hải Phòng, đi công tác Manila về với ba tấm ảnh chụp ở nhà trọ. Bố anh, ông Chính, thì đang tính xây thêm một tầng. "
      "Ba chi tiết và một phép thử 90 ngày cho túi tiền nhà mình.\n\n"
      "Nguồn số liệu (nên xem hết phim rồi đọc):\n"
      "• Ngân hàng Thế giới, bộ chỉ số phát triển, cập nhật 16/12/2026: GDP bình quân đầu người (USD hiện hành và giá cố định 2015), tăng trưởng, giá tiêu dùng và các chỉ số vĩ mô khác của Philippines, Hàn Quốc, Thái Lan, Việt Nam\n"
      "• Cục Nghiên cứu Kinh tế Quốc gia Mỹ (NBER), chương về Philippines (c9053): mốc 17/10/1983 và số lao động 1983–1985\n"
      "• The Christian Science Monitor 6/10/1983; GMA News 2/4/2019 (dẫn The New York Times 15/10/1983); The Philippine Star 22/4/2019\n"
      "• Daily Tribune 4/12/2026 và 22/12/2026\n"
      "• ILOSTAT: lương bình quân tháng của người làm công, số năm 2024\n"
      "• Em tự tính: các tỷ lệ, quy đổi theo tỷ giá bình quân năm và số tháng trụ được trong ví dụ (giả định vay 500 triệu, 10 năm, lãi 11%/năm). "
      "Số 1960 tính theo tỷ giá chính thức lúc đó; năm 1962 Philippines còn 167 USD, vẫn trên Thái Lan 116 USD và Hàn Quốc 107 USD. Theo bảng IMF, Việt Nam vượt Philippines năm 2020; theo bảng Ngân hàng Thế giới là 2018. "
      "Một nước đi chậm lại có nhiều nguyên nhân, video chỉ nêu ba điều đọc được từ số liệu. Mốc A/B/C là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-01', gio_goi_y='20:00', gio='20:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Kiểm lại trước khi đăng 1/1: peso 64,237 ngày 21/12 được ghi theo ngày, câu "tuần trước" tính theo mốc truyện 28/12',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Philippines', 'kinh tế Philippines', 'Philippines và Việt Nam', 'Philippines từng giàu hơn Hàn Quốc', 'GDP bình quân đầu người', 'Việt Nam vượt Philippines', 'khủng hoảng nợ 1983', 'chứng khoán Huy Nguyễn'],
    bia_hook=['270 VÀ 159 ĐÔ', 'AI GIÀU HƠN???'], badge='PHI – HÀN, NĂM 1960', bia_anh=MNL,
    bia_hook_b=['MANILA 1983', '90 NGÀY SAO???'], badge_b='CẢ NƯỚC XIN KHẤT NỢ',
    bia_hook_c=['TỪNG HƠN HÀN', 'KÉM GẦN 9 LẦN?'], badge_c='PHILIPPINES 1960–2025',
    reel_hook='PHILIPPINES TỪNG GIÀU HƠN HÀN QUỐC|CHUYỆN GÌ ĐÃ XẢY RA???',
    fb_post=("Năm 1960, GDP bình quân đầu người Philippines khoảng 270 USD, Hàn Quốc 159 USD. Năm 2025: 4.171 và 36.408 USD (Ngân hàng Thế giới, USD hiện hành). Chuyện gì đã xảy ra?\n"
             "👉 Anh kỹ sư Hải Phòng đi Manila về với ba tấm ảnh: dòng chữ gạch trong sổ cũ, cái thùng các-tông, chiếc áo xanh.\n👉 Ông bố thì đang tính xây thêm một tầng.\n"
             "Kèm phép thử 90 ngày cho túi tiền nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: PHILIPPINES TỪNG GIÀU HƠN HÀN QUỐC (NV1 26/12/2026). %d cảnh 3D.\n" % n3 +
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
