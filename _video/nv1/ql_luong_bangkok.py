# -*- coding: utf-8 -*-
# NV1 1/1/2027 – VIDEO DÀI kênh chính "Lương Thái Lan 400 baht/ngày: một tháng còn lại bao nhiêu?" (KEY CH0301BK, lô 20270102_0101, đăng Chủ nhật 3/1/2027 07:00)
# LỜI GIẢI (không để lộ trước chương ghép): 1) cuốn sổ nhỏ có ô trống = lương công nhật, ngày nghỉ tuần không có tiền nên phải nhân số ngày đi làm; 2) hộp cơm = cơm đĩa Bangkok hơn 65 baht, phải làm hơn 1 tiếng mới mua được; 3) tấm thẻ đeo cổ = giấy phép lao động gắn với đúng việc, sai việc bị phạt, trục xuất.
# Nguồn (mở 1/1/2027):
#  - Nishimura & Asahi 1/7/2025: Thông báo số 14 của Ủy ban tiền lương, hiệu lực 1/7/2025: 400 baht/ngày cho MỌI ngành ở Bangkok (trước đó 372); khách sạn loại 2–4 và cơ sở giải trí ở mọi tỉnh. RISE Asia 19/11/2026, ThaiLawOnline (sửa 5/12/2026): 400 baht còn ở Chonburi, Rayong, Chachoengsao, Phuket, Koh Samui; thấp nhất 337; áp dụng không phân biệt quốc tịch; lương THÁNG kiểm bằng mức ngày x 30 = 12.000 baht; mỗi bên đóng 5% an sinh xã hội; giúp việc nhà thuộc nhóm không áp mức này.
#  - NXT Consulting (cập nhật 22/12/2026): Thông báo số 14 vẫn là mức mới nhất; lương bình quân lao động khu vực tư nhân CẢ NƯỚC Thái 14.704 baht/tháng (Cơ quan Thống kê Quốc gia Thái Lan, quý III/2026).
#  - Siam Rath 4/12/2026 21:10: Ủy ban tiền lương họp hơn 4 tiếng, CHƯA có kết luận; chờ ủy ban mới, chưa có ngày họp; Bộ Lao động Thái nói không giảm mức hiện có. Khoảng 45 tỉnh xin tăng, 32 tỉnh xin giữ.
#  - Luật Bảo vệ lao động Thái Lan (bản tiếng Anh, samuiforsale.com): Điều 28 mỗi tuần nghỉ ít nhất 1 ngày; Điều 56 trả lương ngày nghỉ tuần, TRỪ người lĩnh lương ngày/giờ/sản phẩm; ngày lễ truyền thống vẫn có lương.
#  - Thairath (bản tiếng Anh) 11/6/2026, số của AREA: cơm đĩa bình quân hơn 30 quán khu Silom–Sathorn: 65,3 baht (5/2026), 31 baht (2012), +110,6%; lương sàn 300 lên 400, +33,3%.
#  - Thairath (bản tiếng Anh) 28/4/2026; The Standard (Thái Lan) 29/4/2026: Đại học Phòng Thương mại Thái Lan khảo sát 1.250 lao động thu nhập không quá 15.000 baht, CẢ NƯỚC: mức sàn phù hợp khoảng 495 baht/ngày.
#  - VnExpress International 30/7/2026: giấy phép lao động Thái Lan gắn với từng việc; làm không phép hoặc ngoài việc ghi trên giấy phạt 5.000–50.000 baht, có thể bị trục xuất; 27 nghề cấm người nước ngoài.
#  - Việt Nam News 9/11/2018: Thái nhận lao động Việt ngành XÂY DỰNG và ĐÁNH CÁ, hợp đồng 1 năm, qua doanh nghiệp có giấy phép đưa người đi làm nước ngoài; Dân trí (dtinews) 23/4/2016 cùng hai ngành, các ngành khác Thái 'sẽ xem xét'. Báo Hà Tĩnh 9/8/2015 chỉ nói Thái thiếu người ngành xây dựng, lao động kỹ thuật cao (không phải danh sách ngành của thỏa thuận). CHƯA tìm được văn bản mới hơn.
#  - VietnamPlus 30/12/2026: Nội các Thái họp 29/12 cho hơn 2,37 triệu lao động Lào, Myanmar, Việt Nam ĐANG có giấy phép tạm làm tiếp tới 13/2/2029, không tự động. (Không phải đợt nhận người mới.)
#  - VietnamPlus 3/11/2026 14:13: NĐ 399/2026/NĐ-CP (thay NĐ 293/2025), từ 1/1/2027 vùng I 5.310.000 lên 5.700.000 đ/tháng; 27.400 đ/giờ. Luật sư Việt Nam (lsvn.vn): thành phố Đồng Nai, vùng I gồm Biên Hòa, Trấn Biên, Long Bình, Nhơn Trạch…
#  - Báo Hà Tĩnh, bảng tỷ giá 31/12/2026 và 1/1/2027: 1 baht ngân hàng mua chuyển khoản 749 đ, bán 781 đ.
#  - Lần trước: Oxford Business Group (Thailand 2012): 1/4/2012 Bangkok và 6 tỉnh từ khoảng 220 lên 300 baht (+36%); TDRI 18/2/2013: 1/1/2013 áp 300 baht cả nước. The Nation 1/5/2026 (Bnomics, Ngân hàng Bangkok): mức 300 đứng nhiều năm; 10 năm qua lương sàn tăng bình quân 1,7%/năm, thu nhập thực tăng dưới 1%/năm.
# Em tự tính (python): 400 x 749 = 299.600 đ; x30 = 8.988.000; 26 ngày: 10.400 baht = 7.789.600 đ (giá bán 781: 8,12 triệu); tháng 2/2027 có 24 ngày trừ Chủ nhật: 9.600 baht = 7.190.400 đ;
#   7.789.600 - 5.700.000 = 2.089.600 (1,37 lần); - 5.310.000 = 2.479.600 (1,47 lần); theo giờ 50 baht = 37.450 đ / 27.400 = 1,37 lần. 65,3 baht = 48.910 đ = 78 phút công (50 baht/giờ).
#   Ví dụ chi tiêu (giả định): 10.400 - 520 (5%) = 9.880; - phòng 3.000 - ăn 4.200 - đi lại 1.000 = 1.680 baht = 1,26 triệu đ. 14.704 baht = 11,0 triệu đ. 372 lên 400 = +7,5%.
#   Phép thử: anh Khôi 9,1 triệu / 26 ngày = 350.000; / 40.000 = 8,75 suất. Tiến 380 / 65,3 = 5,8 suất.
#   Tỷ giá mua chuyển khoản 749 đ giữ nguyên cả ba ngày 29, 30, 31/12/2026 (bảng lịch sử Báo Hà Tĩnh).
# Mốc truyện: thứ Ba 29/12 (tối) -> thứ Tư 30/12 (quán nước, chiều nhắn tin, tối) -> thứ Năm 31/12 (ngân hàng sáng, văn phòng chiều) -> thứ Sáu 1/1 (kết). Đăng 3/1.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20270102_0101'
KEY = 'CH0301BK'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
BKK = 'ov:Bangkok skyline night||Bangkok skyline'
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HH = 'File:Bangkok_-_City_skyline_at_sunset.JPG'
DEM = 'File:Bangkok_Skyline_from_Movenpick_Hotel,_Asok,_Bangkok_at_night.jpg'
XEB = 'File:Bangkok traffic. (8098425276).jpg'
CHOB = 'File:Street market along Ramkhamhaeng Road (near The Mall 3), Bang Kapi District, Bangkok, Thailand.jpg'
YAO = 'File:2016 Bangkok, Dystrykt Samphanthawong, Ulica Yaowarat (12).jpg'
XEMAY = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
COM = 'File:White_rice_at_a_restaurant.jpg'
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

KHOI = 'thang'; LAI = 'kieu'; TIEN = 'lam'
S = [
 dict(k='noti', ch='Mở đầu', cap=('BANGKOK: 400 BAHT MỘT NGÀY', 'MỘT THÁNG RA BAO NHIÊU?'), cols=CC, noti=dict(gio='20:30', ngay='Thứ Ba 29/12', items=[
        ('Tin nhắn', 'Tiến – bạn học cũ, làm ở Bangkok', 'Bên đó sàn 400 baht một ngày nha', G_),
        ('Tin nhắn', 'Tiến – bạn học cũ, làm ở Bangkok', 'Tôi vừa về quê nghỉ, mai gặp nhé', V_)]),
      say=("Nếu sang Bangkok làm, mỗi tháng anh chị mang về được bao nhiêu tiền? "
           "Tối thứ Ba, anh Khôi, ba mươi tư tuổi, thợ xây ở Đồng Nai, nhận tin của Tiến, bạn học cũ đang làm bên đó: lương sàn bốn trăm baht một ngày.")),
 D3('pk', (KHOI, 'dienthoai', 'smile'), (LAI, 'noi', 'worried'), 'TỐI THỨ BA · NHÀ ANH KHÔI', ('"NHÂN BA MƯƠI NGÀY', 'LÀ CHÍN TRIỆU!"'),
    ("Anh Khôi bấm máy: bốn trăm baht khoảng ba trăm nghìn đồng, nhân ba mươi ngày, vậy là chín triệu. "
     "Chị Lài, vợ anh, hỏi lại: thế Tiến có cầm đủ chín triệu không?")),
 dict(k='bignum', short=True, anh=BKK, cap=('KHÔNG TỚI 9 TRIỆU', 'VẬY CÓ ĐỦ SỐNG?'), cols=CR,
      value=400, fmt='{:.0f}', unit=' BAHT', top='LƯƠNG SÀN MỘT NGÀY Ở BANGKOK, THÁI LAN · TỪ 1/7/2025',
      sub='Khoảng 300 nghìn đồng một ngày', col=G_,
      say=("Tiến nhắn lại: không tới chín triệu đâu. Hụt đi đâu? Và phần còn lại, ở Bangkok thì sống được không? Cuối phim có phép thử năm phút cho nhà mình.")),
 dict(k='checklist', anh=DEM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Cuốn sổ nhỏ của Tiến', V_), ('2. Hộp cơm của Tiến', V_), ('3. Tấm thẻ Tiến đeo ở cổ', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, cuốn sổ nhỏ tối nào Tiến cũng ghi. "
           "Hai, hộp cơm của Tiến. Ba, tấm thẻ Tiến đeo ở cổ.")),
 # ---- Chương 1
 dict(k='text', ch='Chương 1 – 400 baht áp dụng ở đâu, cho ai?', anh=HH, cap=('LƯƠNG SÀN: MỨC THẤP NHẤT', 'CHỦ ĐƯỢC PHÉP TRẢ'), cols=CC,
      say=("Lương sàn, hay lương tối thiểu, là mức thấp nhất chủ được phép trả. Nó chưa phải mức mọi người đang lĩnh.")),
 dict(k='giay', cap=('400 BAHT KHÔNG PHẢI', 'CẢ NƯỚC THÁI ĐỀU CÓ'), cols=CC, moc=True, giay=dict(
        tieu_de='LƯƠNG SÀN THÁI LAN, TỪ 1/7/2025', so='Nishimura & Asahi 1/7/2025 · RISE Asia 19/11/2026', dau='TIN THẬT', dieu=[
        ('Bangkok, mọi ngành', '400 BAHT MỘT NGÀY'), ('Phuket, Chonburi, Rayong', 'CŨNG 400 BAHT'), ('Nơi thấp nhất', '337 BAHT MỘT NGÀY')]),
      say=("Bangkok áp mức bốn trăm baht cho mọi ngành từ tháng Bảy năm hai nghìn không trăm hai mươi lăm. Vài nơi như Phuket, Chonburi, Rayong cũng vậy. "
           "Còn lại thấp hơn, trừ một số khách sạn và nơi giải trí. Nơi thấp nhất là ba trăm ba mươi bảy baht.")),
 dict(k='noti', cap=('NĂM 2027 CÓ TĂNG KHÔNG?', 'ĐẾN NAY CHƯA CHỐT'), cols=CR, moc=True, noti=dict(gio='07:10', ngay='Thứ Tư 30/12', items=[
        ('Tin tức', 'Theo Siam Rath · 4/12/2026', 'Ủy ban tiền lương Thái họp hơn 4 tiếng, chưa có kết luận', V_),
        ('Tin tức', 'Theo Siam Rath · 4/12/2026', 'Chờ lập ủy ban mới, chưa có ngày họp', R_)]),
      say=("Sang năm mới có tăng không? Đầu tháng Mười Hai, ủy ban tiền lương bên Thái họp hơn bốn tiếng mà chưa chốt, còn phải chờ lập ủy ban mới. "
           "Tới hôm em làm phim này, em chưa thấy mức nào mới hơn.")),
 dict(k='giay', cap=('CÒN BÊN MÌNH', 'VÙNG MỘT VỪA LÊN 5,7 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='LƯƠNG TỐI THIỂU VÙNG I CỦA VIỆT NAM', so='Nghị định 399/2026/NĐ-CP · VietnamPlus 3/11/2026', dau='TIN THẬT', dieu=[
        ('Tới hết 31/12/2026', '5.310.000 ĐỒNG MỘT THÁNG'), ('Từ 1/1/2027', '5.700.000 ĐỒNG MỘT THÁNG'), ('Mức tăng', '390.000 ĐỒNG')]),
      say=("Bên mình, mức tối thiểu cao nhất là ở vùng một, có nhiều nơi của Đồng Nai. Từ mùng một tháng Một, mức này lên năm triệu bảy trăm nghìn đồng một tháng.")),
 dict(k='bars', anh=YAO, cap=('LƯƠNG SÀN MỘT GIỜ', 'BANGKOK HƠN KHOẢNG 37%'), cols=CC, moc=True,
      top='LƯƠNG SÀN MỘT GIỜ, QUY RA ĐỒNG · BANGKOK: 400 BAHT CHIA 8 GIỜ, TỶ GIÁ 749 ĐỒNG, CUỐI THÁNG 12/2026, EM TỰ TÍNH · VIỆT NAM: VÙNG I TỪ 1/1/2027, NĐ 399/2026',
      bars=[('Bangkok', 37450, G_, '37.450 đ'), ('Việt Nam, vùng I', 27400, V_, '27.400 đ')],
      say=("Đặt sàn cạnh sàn, tính theo giờ cho công bằng. Bangkok khoảng ba mươi bảy nghìn đồng, vùng một bên mình hơn hai mươi bảy nghìn. Họ hơn khoảng ba mươi bảy phần trăm. Nhưng đó là tiền chưa tiêu đồng nào ở Bangkok.")),
 D3('cf', (TIEN, 'noi', 'smile'), (KHOI, 'noi', 'smile'), 'SÁNG THỨ TƯ · QUÁN NƯỚC GẦN NHÀ', ('"SỔ NÀY TỐI NÀO', 'TÔI CŨNG GHI"'),
    ("Sáng thứ Tư, Tiến đang về quê nghỉ, hẹn anh Khôi ra quán nước. Tiến đặt lên bàn một cuốn sổ nhỏ, bìa đã sờn. "
     "Anh Khôi lật vài trang, thấy toàn những ô kẻ tay. Anh định hỏi thì Tiến đã gập sổ, gọi thêm ly cà phê.")),
 D3('cf', (KHOI, 'noi', 'worried'), (TIEN, 'noi', 'smile'), 'SÁNG THỨ TƯ · QUÁN NƯỚC GẦN NHÀ', ('"BÊN ĐÓ', 'SỐNG THẾ NÀO?"'),
    ("Anh Khôi hỏi sống bên đó ra sao. Tiến kể công trình đông người, chiều về kẹt xe, tối gọi điện cho mẹ. "
     "Lúc đứng dậy, tấm thẻ đeo ở cổ thò ra khỏi áo. Về tới quê rồi mà Tiến vẫn đeo. Tiến nhét vội vào trong, cười trừ."), nguoc=True),
 dict(k='chat', cap=('TẤM ẢNH', 'TIẾN GỬI BUỔI CHIỀU'), cols=CC, moc=True, chat=dict(ten='Tiến – Bangkok', tv='Đang hoạt động', gio='15:20', mau=G_, msgs=[
        ('Tiến', 'Ảnh cũ, bữa trưa ở công trình nè'),
        ('me', 'Hộp cơm to vậy, ông ăn hết hả?'),
        ('Tiến', 'Ngày nào cũng vậy đó')]),
      say=("Chiều, Tiến gửi một tấm ảnh cũ chụp bữa trưa ở công trình, ở giữa là một hộp cơm rất to. Anh Khôi trêu: ông ăn hết hả? Tiến chỉ nhắn: ngày nào cũng vậy.")),
 D3('pk', (LAI, 'noi', 'worried'), (KHOI, 'noi', 'worried'), 'TỐI THỨ TƯ · NHÀ ANH KHÔI', ('"ANH TÍNH KỸ', 'RỒI HÃY QUYẾT"'),
    ("Tối đó, chị Lài đặt tờ giấy trắng trước mặt chồng, bảo tính kỹ rồi hãy quyết. Con gái nhỏ hỏi: bố sắp đi đâu hả mẹ? Không ai trả lời.")),
 dict(k='giay', cap=('BA CÂU CHỊ LÀI', 'GHI RA GIẤY'), cols=CC, giay=dict(
        tieu_de='BA CÂU HỎI CỦA CHỊ LÀI', so='Tối thứ Tư 30/12', dau='SỔ TAY', dieu=[
        ('Câu 1', 'CUỐN SỔ THÌ LIÊN QUAN GÌ?'), ('Câu 2', 'HỘP CƠM THÌ LIÊN QUAN GÌ?'), ('Câu 3', 'TẤM THẺ THÌ LIÊN QUAN GÌ?')]),
      say=("Chị ghi ba câu. Cuốn sổ thì liên quan gì? Hộp cơm thì liên quan gì? Tấm thẻ thì liên quan gì?")),
 D3('nh', (LAI, 'noi', 'smile'), (KHOI, 'noi', 'smile'), 'SÁNG THỨ NĂM · QUẦY NGÂN HÀNG', ('MỘT BAHT, HAI GIÁ', 'MUA 749, BÁN 781 ĐỒNG'),
    ("Sáng thứ Năm, hai vợ chồng ra ngân hàng hỏi tỷ giá. Chị nhân viên chỉ lên bảng: một baht có hai giá. Người gửi baht về, ngân hàng mua vào bảy trăm bốn mươi chín đồng. "
     "Còn ai cần mua baht thì trả bảy trăm tám mươi mốt đồng. Anh Khôi ghi giá mua vào lên tờ giấy, vì tiền làm ra rồi cũng phải đổi về tiền Việt mới nuôi được nhà."), nv=True),
 # ---- Chương 2
 D3('vp', ('huy', 'chitay', 'smile'), (KHOI, 'noi', 'worried'), 'CHIỀU THỨ NĂM · VĂN PHÒNG', ('"SANG ĐÓ LÀM', 'CÓ ĐỦ SỐNG KHÔNG?"'),
    ("Chiều thứ Năm, hai vợ chồng ghé em. Đi hay ở là chuyện của nhà anh. Em chỉ ghép ba chi tiết theo đúng thứ tự, rồi trả lời thẳng: đủ sống không."), ch='Chương 2 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (LAI, 'noi', 'smile'), 'CHI TIẾT 1 · CUỐN SỔ NHỎ', ('CHI TIẾT 1: Ô TRỐNG', 'LÀ NGÀY KHÔNG CÓ TIỀN'),
    ("Chi tiết một, cuốn sổ nhỏ. Đó là sổ chấm công. Ô đánh dấu là ngày đi làm, ô trống là ngày nghỉ. "
     "Tiến lĩnh lương công nhật, tức làm ngày nào tính tiền ngày đó. Theo luật lao động Thái Lan, người lĩnh lương ngày không được trả tiền cho ngày nghỉ hằng tuần. Ngày lễ theo luật thì vẫn có."), nguoc=True),
 dict(k='giay', cap=('ĐỪNG NHÂN 30', 'HÃY NHÂN SỐ NGÀY ĐI LÀM'), cols=CR, moc=True, giay=dict(
        tieu_de='400 BAHT MỘT NGÀY, MỘT THÁNG RA BAO NHIÊU?', so='Luật Bảo vệ lao động Thái Lan, Điều 56 · tỷ giá 749 đồng, 31/12/2026', dau='EM TÍNH', dieu=[
        ('Lương ngày, 26 ngày công', '10.400 BAHT, CỠ 7,8 TRIỆU'), ('Tháng Hai, 24 ngày công', '9.600 BAHT, CỠ 7,2 TRIỆU'), ('Nếu ký lương tháng', 'SÀN 12.000 BAHT, CỠ 9 TRIỆU')]),
      say=("Nên đừng nhân ba mươi, hãy nhân số ngày đi làm. Nghỉ Chủ nhật, tháng hai mươi sáu công ra gần tám triệu. "
           "Riêng ai ký lương tháng, mức sàn là khoảng chín triệu. Cùng bốn trăm baht, khác nhau ở cách trả.")),
 dict(k='bars', anh=BKK, cap=('TÍNH CẢ THÁNG', 'BANGKOK HƠN 2,1 TRIỆU'), cols=CC, moc=True,
      top='LƯƠNG SÀN MỘT THÁNG, CHƯA TRỪ BẢO HIỂM · BANGKOK: LƯƠNG NGÀY, 26 NGÀY CÔNG, TỶ GIÁ CUỐI THÁNG 12/2026 · VIỆT NAM: VÙNG I, MỨC THÁNG',
      bars=[('Bangkok', 7.79, G_, '7,8 triệu'), ('VN từ 1/1/2027', 5.7, V_, '5,7 triệu'), ('VN năm 2026', 5.31, R_, '5,31 triệu')],
      say=("Vậy tính cả tháng, sàn Bangkok hơn mức tối thiểu mới ở vùng một bên mình khoảng hai triệu một trăm nghìn đồng.")),
 D3('vp', ('huy', 'chitay', 'smile'), (KHOI, 'noi', 'worried'), 'CHI TIẾT 2 · HỘP CƠM', ('CHI TIẾT 2: HỘP CƠM TO', 'LÀ CÁCH TIẾN GIỮ TIỀN'),
    ("Chi tiết hai, hộp cơm. Tiến không ăn khỏe. Hộp to vì cậu ấy nấu từ sáng, chia ăn cả trưa lẫn chiều, khỏi phải ra quán."), nguoc=True),
 dict(k='text', anh=COM, cap=('MỘT ĐĨA CƠM: 65,3 BAHT', 'KHOẢNG 49 NGHÌN ĐỒNG'), cols=CR, moc=True,
      say=("Một cuộc khảo sát ở khu trung tâm Bangkok hồi tháng Năm cho thấy, một đĩa cơm bình quân hơn sáu mươi lăm baht, khoảng bốn mươi chín nghìn đồng. "
           "Người lĩnh lương sàn phải làm hơn một tiếng mười lăm phút mới mua được một đĩa.")),
 dict(k='giay', cap=('THỬ TRỪ DẦN', 'PHÒNG, ĂN, ĐI LẠI: GIẢ ĐỊNH'), cols=CC, moc=True, giay=dict(
        tieu_de='TIỀN CÔNG 10.400 BAHT, TRỪ DẦN', so='Phòng, ăn, đi lại: số giả định, mỗi người mỗi khác · an sinh xã hội 5%: RISE Asia 19/11/2026', dau='VÍ DỤ', dieu=[
        ('An sinh xã hội 5%', 'TRỪ 520 BAHT'), ('Phòng ghép 3.000, đi lại 1.000', 'TRỪ 4.000 BAHT'), ('Ăn, phần lớn tự nấu', 'TRỪ 4.200 BAHT'), ('Còn lại', '1.680 BAHT, CỠ 1,26 TRIỆU')]),
      say=("Em thử trừ dần; tiền phòng, đi lại và ăn là số em giả định. Trước hết là tiền an sinh xã hội, giống bảo hiểm xã hội bên mình. Rồi tới phòng ở ghép, đi lại, cơm tự nấu. "
           "Cuối tháng còn hơn một triệu hai trăm nghìn đồng, chưa tính lúc ốm đau và vé về quê.")),
 dict(k='text', anh=XEB, cap=('NGƯỜI THU NHẬP THẤP MUỐN', 'KHOẢNG 495 BAHT MỘT NGÀY'), cols=CC,
      say=("Chính người lao động Thái cũng thấy chật. Một trường đại học ở Bangkok hỏi hơn một nghìn hai trăm người thu nhập thấp trên cả nước. Mức họ cho là phù hợp: khoảng bốn trăm chín mươi lăm baht một ngày.")),
 D3('vp', ('huy', 'chitay', 'smile'), (KHOI, 'noi', 'worried'), 'CHI TIẾT 3 · TẤM THẺ ĐEO CỔ', ('CHI TIẾT 3: TẤM THẺ', 'LÀ GIẤY PHÉP LAO ĐỘNG'),
    ("Chi tiết ba, tấm thẻ đeo ở cổ. Đó là thẻ giấy phép lao động, Tiến giữ kỹ tới mức về quê cũng không rời. "
     "Giấy phép gắn với đúng công việc ghi trên đó. Có giấy rồi vẫn không được tự ý nhảy sang việc khác. Bên ấy còn cấm người nước ngoài làm hai mươi bảy nghề. Với người Việt, thỏa thuận hai nước, theo tin năm hai nghìn không trăm mười tám, mở cho xây dựng và đánh cá. Nay còn nhận thợ xây hay không, phải hỏi cơ quan lao động trước."), nguoc=True),
 dict(k='giay', cap=('LÀM KHÔNG PHÉP, SAI PHÉP', 'MẤT NHIỀU HƠN ĐƯỢC'), cols=CR, moc=True, giay=dict(
        tieu_de='LAO ĐỘNG NƯỚC NGOÀI Ở THÁI LAN', so='VnExpress International 30/7/2026 · VietnamPlus 30/12/2026', dau='TIN THẬT', dieu=[
        ('Không phép hoặc sai việc', 'PHẠT 5.000 TỚI 50.000 BAHT'), ('Ngoài tiền phạt', 'CÓ THỂ BỊ TRỤC XUẤT'), ('Đợt cho làm tới 13/2/2029', 'CHỈ NGƯỜI ĐANG CÓ PHÉP')]),
      say=("Không có phép hoặc làm sai việc, mức phạt từ năm nghìn tới năm mươi nghìn baht, và có thể bị trục xuất. Mức cao nhất gần bằng năm tháng công của Tiến. "
           "Cuối tháng Mười Hai, Thái Lan cho hơn hai triệu lao động ba nước, có Việt Nam, được làm tiếp nếu đủ điều kiện. Nhưng đó là người đang có phép, chưa phải đợt nhận người mới.")),
 D3('vp', ('huy', 'chitay', 'smile'), (LAI, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA ANH KHÔI', ('MỘT MÌNH: VỪA ĐỦ', 'NUÔI CẢ NHÀ: RẤT KHÓ'),
    ("Vậy em trả lời thẳng. Theo ví dụ ấy, với mức sàn ở Bangkok, một người ở ghép, tự nấu ăn thì vừa đủ sống, để ra được một chút. Nuôi vợ con ở quê thì rất khó. "
     "Còn anh Khôi là thợ có tay nghề, mỗi tháng đang cầm về chín triệu một trăm nghìn. Lấy lương sàn bên đó so với lương thật của anh là so lệch. Chị Lài thở phào, anh Khôi gãi đầu cười."), nguoc=True),
 dict(k='bars', anh=DEM, cap=('MỨC SÀN KHÁC', 'MỨC BÌNH QUÂN'), cols=CC, moc=True,
      top='BAHT MỘT THÁNG · SÀN BANGKOK TÍNH 26 NGÀY CÔNG · BÌNH QUÂN: LAO ĐỘNG KHU VỰC TƯ NHÂN CẢ NƯỚC THÁI, QUÝ III/2026, CƠ QUAN THỐNG KÊ THÁI LAN',
      bars=[('Sàn Bangkok', 10400, V_, '10.400 baht'), ('Bình quân Thái', 14704, G_, '14.704 baht')],
      say=("Lương bình quân khu vực tư nhân của cả nước Thái là hơn mười bốn nghìn bảy trăm baht, khoảng mười một triệu đồng. Muốn so cho công bằng, phải hỏi đúng lương thợ xây bên đó, ký theo ngày hay theo tháng, rồi trừ tiền sống.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: 300 baht, năm 2012–2013', cap=('LẦN TRƯỚC: NĂM 2012–2013', 'THÁI LAN LÊN 300 BAHT'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · LƯƠNG SÀN THÁI LAN', so='Oxford Business Group 2012 · TDRI 18/2/2013', dau='LẦN TRƯỚC', dieu=[
        ('Bangkok trước 4/2012', 'KHOẢNG 220 BAHT'), ('Bangkok từ 1/4/2012', '300 BAHT'), ('Cả nước Thái từ 1/1/2013', '300 BAHT')]),
      say=("Lần trước Thái Lan tăng mạnh là năm hai nghìn không trăm mười hai. Bangkok và sáu tỉnh từ khoảng hai trăm hai mươi baht lên ba trăm baht. "
           "Đầu năm hai nghìn không trăm mười ba, cả nước theo cùng mức ấy.")),
 dict(k='bars', anh=BKK, cap=('TỪ 2012 TỚI 2026', 'CƠM CHẠY NHANH HƠN LƯƠNG'), cols=CR, moc=True,
      top='MỨC TĂNG Ở BANGKOK, 2012 TỚI 5/2026 · CƠM ĐĨA: HƠN 30 QUÁN KHU SILOM–SATHORN, AREA · LƯƠNG SÀN: 300 LÊN 400 BAHT · THAIRATH 11/6/2026',
      bars=[('Đĩa cơm', 110.6, R_, 'Tăng 110%'), ('Lương sàn', 33.3, G_, 'Tăng 33%')],
      say=("Rồi sao nữa? Mức ba trăm đứng yên mấy năm liền. Tính tới năm ngoái, lương sàn Bangkok tăng khoảng ba mươi ba phần trăm, còn đĩa cơm khu trung tâm tăng hơn gấp đôi.")),
 dict(k='text', anh=CHOB, cap=('MƯỜI NĂM QUA Ở THÁI LAN', 'SỨC MUA CỦA LƯƠNG TĂNG ÍT'), cols=CR,
      say=("Một nhóm nghiên cứu ở Bangkok tính: mười năm qua, lương sàn Thái Lan bình quân mỗi năm chỉ tăng khoảng một phẩy bảy phần trăm. Trừ phần giá cả tăng, sức mua của đồng lương còn tăng chậm hơn nữa.")),
 dict(k='checklist', anh=HH, cap=('LẦN NÀY SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: vài nơi lên trước', V_), ('Giống: lên rồi đứng yên', V_), ('Khác: lần này tăng ít hơn', R_), ('Khác: mỗi nơi một mức', G_)],
      say=("Hai điểm giống: đều cho vài nơi lên trước, và lên xong thì đứng yên, lần này đã mười tám tháng. "
           "Hai điểm khác: lần trước Bangkok tăng hơn ba mươi phần trăm, lần này chưa tới tám. Và ngày ấy cuối cùng cả nước chung một mức, nay mỗi nơi một khác.")),
 dict(k='text', anh=XEMAY, cap=('VỚI TÚI TIỀN NHÀ MÌNH', 'ĐẾM SUẤT CƠM, ĐỪNG ĐẾM SỐ'), cols=CC,
      say=("Điều này nghĩa là gì với túi tiền anh chị? Con số lương to lên chưa chắc đã sống dễ hơn. Ở bên nào cũng vậy, phải xem một ngày công mua được mấy suất cơm, rồi cuối tháng còn lại bao nhiêu.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường của anh Khôi', anh=DEM, cap=('3 CON ĐƯỜNG', 'CỦA ANH KHÔI'), cols=CC, moc=True,
      cards=[('Ở LẠI, LÊN BẬC THỢ', 'Gần vợ con, nghề chắc thêm', 'Lương chưa lên ngay'), ('ĐI, NẾU CÒN ĐƯỢC NHẬN', 'Có giấy phép, hợp đồng rõ', 'Xa nhà, thêm tiền phòng'),
             ('CHỜ THÊM VÀI THÁNG', 'Xem Thái có mức sàn mới', 'Chưa biết ngày nào có')],
      say=("Ba con đường, em không chọn thay. Một, ở lại, học lên bậc thợ cao hơn, lương chưa tăng ngay. Hai, đi, nhưng chỉ khi hỏi chắc bên đó còn nhận thợ xây, có giấy phép và hợp đồng rõ. "
           "Ba, chờ thêm vài tháng, xem Thái Lan có mức sàn mới không.")),
 dict(k='call', cap=('ANH KHÔI GỌI TIẾN', 'HỎI HAI CÂU'), cols=CC, moc=True, call=dict(ten='Tiến – Bangkok', phu='Đang gọi', mau=G_, loi=[
        'Trả theo ngày hay theo tháng?', 'Nay còn cấp phép cho thợ Việt không?', 'Để tôi hỏi chủ rồi báo ông']),
      say=("Anh Khôi gọi cho Tiến, hỏi hai câu: thợ xây bên đó trả theo ngày hay theo tháng, và nay còn cấp phép cho thợ Việt không. Tiến bảo để hỏi chủ rồi báo.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', '1 NGÀY CÔNG, MẤY SUẤT CƠM?'), cols=CC, moc=True,
      items=[('A. Từ 10 suất trở lên', G_), ('B. Từ 5 tới dưới 10 suất', V_), ('C. Dưới 5 suất', R_)],
      say=("Phép thử cho nhà mình. Lấy tiền lương thực nhận tháng Mười Hai, chia cho số ngày đi làm. Rồi chia tiếp cho giá một suất cơm trưa anh chị hay ăn. "
           "A, từ mười suất trở lên. B, từ năm tới dưới mười suất. C, dưới năm suất.")),
 dict(k='giay', cap=('THỬ VỚI ANH KHÔI', 'VÀ VỚI TIẾN'), cols=CC, giay=dict(
        tieu_de='MỘT NGÀY CÔNG MUA ĐƯỢC MẤY SUẤT CƠM?', so='Ví dụ giả định · cơm khu trung tâm Bangkok 65,3 baht: Thairath 11/6/2026 · mốc tự soi', dau='EM TÍNH', dieu=[
        ('Anh Khôi', '9,1 TRIỆU, 26 CÔNG, CƠM 40.000'), ('Kết quả', 'GẦN 9 SUẤT, NHÓM B'), ('Tiến, nếu ăn quán trung tâm', 'GẦN 6 SUẤT, NHÓM B')]),
      say=("Thử với anh Khôi. Một ngày công thực nhận ba trăm năm mươi nghìn, cơm trưa bốn mươi nghìn, vậy là gần chín suất, nhóm B. "
           "Tiến mà ăn quán ở khu trung tâm thì chỉ được gần sáu suất, cũng nhóm B. Ai ở nhóm C thì nên soi lại tiền ăn và tay nghề trước.")),
 dict(k='checklist', anh=BKK, cap=('3 ĐIỀU NÊN THEO DÕI', 'ĐẦU NĂM 2027'), cols=CC, moc=True,
      items=[('Mức sàn mới của Thái Lan', V_), ('Giá ngân hàng mua baht', V_), ('Phiếu lương tháng 1 nhà mình', V_)],
      say=("Ba điều nên theo dõi. Một, Thái Lan có chốt mức sàn mới không. Hai, giá ngân hàng mua baht, nếu nhà có người gửi tiền về. "
           "Ba, phiếu lương tháng Một của mình: ở vùng một, làm đủ giờ cả tháng, thì lương không được dưới năm triệu bảy trăm nghìn đồng.")),
 dict(k='chat', cap=('TIN NHẮN', 'NGÀY ĐẦU NĂM'), cols=CC, chat=dict(ten='Tiến – Bangkok', tv='Đang hoạt động', gio='15:40', mau=G_, msgs=[
        ('Tiến', 'Chủ nói thợ xây trả theo ngày'),
        ('Tiến', 'Còn giấy phép, ông hỏi cơ quan lao động nhé'),
        ('me', 'Ừ, hết lễ tôi đi hỏi')]),
      say=("Chiều mùng một tháng Một, Tiến nhắn: chủ nói thợ xây trả theo ngày, còn giấy phép thì phải hỏi cơ quan lao động. Anh Khôi hẹn hết lễ sẽ đi hỏi.")),
 D3('cf', (KHOI, 'noi', 'relief'), (LAI, 'noi', 'smile'), 'KẾT · CHIỀU 1/1 · QUÁN NƯỚC GẦN NHÀ', ('CHƯA CHỐT ĐI HAY Ở', 'NHƯNG BIẾT CÁCH TÍNH'),
    ("Hai vợ chồng ngồi lại quán nước hôm trước. Chưa chốt đi hay ở, nhưng anh Khôi đã thôi nhân ba mươi, và biết phải hỏi gì trước khi gật đầu. Chị Lài đẩy sang một cuốn sổ nhỏ mới mua, bảo từ tháng này nhà mình cũng ghi."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'MỘT NGÀY CÔNG, MẤY SUẤT CƠM?'), cols=CC,
      say=("Một ngày công của anh chị mua được mấy suất cơm trưa, A, B hay C? Và nếu có người rủ sang Thái Lan làm, anh chị sẽ hỏi câu gì đầu tiên?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Lương Thái Lan 400 Baht/Ngày: Một Tháng Còn Lại Bao Nhiêu?'
MT = ("Lương tối thiểu ở Bangkok, Thái Lan đang là 400 baht một ngày. Một tháng còn lại bao nhiêu sau khi trừ tiền phòng, tiền ăn, đi lại, và hơn lương tối thiểu vùng I của Việt Nam (5,7 triệu đồng từ 1/1/2027) bao nhiêu? "
      "Anh Khôi, thợ xây ở Đồng Nai, nhận tin nhắn của Tiến, bạn học cũ đang làm ở Bangkok. Chị Lài, vợ anh, hỏi một câu làm anh phải tính lại từ đầu. "
      "Ba chi tiết, một lần trước (Thái Lan lên 300 baht năm 2012–2013) và một phép thử 5 phút cho lương nhà mình.\n\n"
      "Nguồn số liệu (nên xem hết phim rồi đọc):\n"
      "• Nishimura & Asahi 1/7/2025; RISE Asia 19/11/2026; ThaiLawOnline 5/12/2026; NXT Consulting 22/12/2026: mức 400 baht/ngày, nơi áp dụng, lương bình quân khu vực tư nhân Thái Lan quý III/2026 (Cơ quan Thống kê Quốc gia Thái Lan)\n"
      "• Siam Rath 4/12/2026: Ủy ban tiền lương Thái Lan chưa chốt mức mới\n"
      "• Luật Bảo vệ lao động Thái Lan, Điều 28 và Điều 56 (bản tiếng Anh)\n"
      "• Nghị định 399/2026/NĐ-CP, theo VietnamPlus 3/11/2026 và Tạp chí Luật sư Việt Nam: lương tối thiểu vùng I 5.310.000 đồng tới 31/12/2026, 5.700.000 đồng từ 1/1/2027\n"
      "• Thairath 11/6/2026 (số của AREA): giá cơm đĩa ở hơn 30 quán khu Silom–Sathorn, Bangkok\n"
      "• Thairath 28/4/2026, The Standard (Thái Lan) 29/4/2026: khảo sát 1.250 lao động của Đại học Phòng Thương mại Thái Lan\n"
      "• VnExpress International 30/7/2026; VietnamPlus 30/12/2026: quy định với lao động nước ngoài ở Thái Lan\n"
      "• Việt Nam News 9/11/2018: thỏa thuận lao động Việt Nam – Thái Lan nhận người Việt ở hai ngành xây dựng và đánh cá. Đây là tin cũ; nay còn nhận không, cần hỏi lại cơ quan lao động\n"
      "• Báo Hà Tĩnh, bảng tỷ giá 31/12/2026: 1 baht mua chuyển khoản 749 đồng, bán 781 đồng\n"
      "• Lần trước: Oxford Business Group (Thái Lan 2012); TDRI 18/2/2013; The Nation 1/5/2026\n"
      "• Em tự tính: các phép quy đổi dùng 749 đồng một baht; một giờ sàn Bangkok = 400 baht chia 8 giờ = 50 baht, khoảng 37.450 đồng; tiền một tháng tính theo số ngày đi làm. Mức chênh với Việt Nam chưa trừ bảo hiểm hai bên. "
      "Tiền phòng, tiền ăn, tiền đi lại, lương của từng người trong phim là ví dụ giả định. Mốc A/B/C là mốc tự soi.\n"
      "• Ai muốn đi làm ở nước ngoài nên hỏi Sở Nội vụ nơi mình ở hoặc Cục Quản lý lao động ngoài nước về đường đi hợp pháp trước khi nộp bất kỳ khoản tiền nào.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-03', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Kiểm lại trước khi đăng 3/1: Thái Lan có công bố mức lương sàn mới không; tỷ giá baht (trên màn đã ghi ngày 31/12/2026)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['lương Thái Lan', 'lương tối thiểu Thái Lan', '400 baht', 'lương Bangkok', 'lương tối thiểu vùng 2027', 'làm việc ở Thái Lan', 'tỷ giá baht', 'chi phí sống ở Bangkok', 'xuất khẩu lao động Thái Lan', 'chứng khoán Huy Nguyễn'],
    bia_hook=['THÁI 37 NGHÌN', 'VIỆT 27 NGHÌN'], badge='LƯƠNG SÀN MỘT GIỜ', bia_anh=BKK,
    bia_hook_b=['SANG THÁI LÀM', 'NÊN HAY ĐỪNG?'], badge_b='THỢ XÂY ĐỒNG NAI',
    bia_hook_c=['THÁI 400 BAHT', 'ĐỦ SỐNG KHÔNG?'], badge_c='LƯƠNG SÀN 1 NGÀY',
    reel_hook='LƯƠNG SÀN BANGKOK 400 BAHT MỘT NGÀY|MỘT THÁNG CÒN LẠI BAO NHIÊU???',
    fb_post=("Lương sàn Bangkok đang là 400 baht một ngày, khoảng 300 nghìn đồng. Trừ tiền phòng, tiền ăn, đi lại thì một tháng còn lại bao nhiêu, có đủ sống không?\n"
             "👉 Thợ xây Đồng Nai được bạn cũ nhắn tin từ Bangkok, vợ hỏi một câu làm anh phải tính lại từ đầu.\n👉 Cuốn sổ nhỏ, hộp cơm, tấm thẻ đeo cổ – ba chi tiết nói gì?\n"
             "Kèm một phép thử 5 phút cho lương nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}

os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: LƯƠNG THÁI LAN 400 BAHT/NGÀY, MỘT THÁNG CÒN LẠI BAO NHIÊU (NV1 1/1/2027). %d cảnh 3D.\n" % n3 +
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
