# -*- coding: utf-8 -*-
# KHO DỰ PHÒNG 21/12/2026 – VIDEO DÀI kênh chính "Bài học tiền bạc": THỔ NHĨ KỲ 2021–2024, HẠ LÃI KHI LẠM PHÁT CAO, ĐỒNG LIRA MẤT GIÁ (KEY DP2112TN, lô 20261221_dp07, không hẹn giờ)
# Nguồn (đã mở trang gốc 20/12/2026; KIỂM NĂM từng số):
#  - Anadolu Agency 31/12/2020 ("Turkish stocks down at year-end close"): USD/TRY 7,4310 (thứ Năm 31/12/2020).
#  - Reuters (đăng lại trên Gulf News, cập nhật 1/1/2022, Ankara): lira mất 44% giá trị so với đô trong năm 2021; ngân hàng trung ương hạ lãi 500 điểm cơ bản xuống 14% từ tháng 9/2021.
#  - AP (Suzan Fraser, tháng 6/2023, trang abc17news không ghi ngày, bài sau bầu cử tháng 5/2023): ngân hàng trung ương hạ lãi chính từ khoảng 19% năm 2021 xuống 8,5%;
#    lạm phát lên khoảng 85% năm trước đó; lira chạm đáy 23,54 lira/đô.
#  - Bộ Ngân khố và Tài chính Thổ Nhĩ Kỳ, bản tin 3/11/2022 dẫn TurkStat: CPI tháng 10/2022 tăng 85,51% so cùng kỳ, 3,54% so tháng trước.
#  - Reuters 3/11/2022 (đăng lại trên Cyprus Mail): lạm phát 85,51%, cao nhất 24 năm; lãi chính sách đã hạ 350 điểm trong 3 tháng xuống 10,5%; lira mất 44% năm 2021, 29% năm 2022 (tính đến bài).
#  - Ngân hàng Trung ương Thổ Nhĩ Kỳ (CBRT), thông cáo 22/6/2023: nâng lãi chính sách (repo một tuần) từ 8,5% lên 15%; thông cáo 21/3/2024: từ 45% lên 50%.
#  - CNBC 11/1/2024 (thứ Năm): lira chạm đáy kỷ lục 30,005 lira/đô; lạm phát tháng 12/2023 là 64,8%; lãi đã nâng từ 8,5% lên 42,5% từ khi đảo chiều.
#  - Cục Thống kê (NSO), Thông cáo báo chí giá năm 2025, ngày 5/1/2026: CPI bình quân năm 2025 tăng 3,31% so với năm 2024.
#  - VnEconomy 6/7/2026 (15:54): khảo sát biểu lãi suất trực tuyến ngày 6/7/2026 – lãi niêm yết kỳ hạn 12 tháng của Vietcombank, Agribank, BIDV, VietinBank khoảng 6,8%/năm.
# Em tự tính: 30,005 / 7,431 ≈ 4,04 lần; 1 – 7,431/30,005 ≈ 75% (lira mất khoảng 3/4 giá so với đô, 31/12/2020 – 11/1/2024);
#   lãi thực = lãi danh nghĩa – lạm phát: 10,5 – 85,51 ≈ âm 75 điểm; 100.000 lira gửi lãi 10,5% (giả định bằng lãi chính sách) = 110.500, chia 1,8551 ≈ 59.600 lira sức mua cũ (mất khoảng 40%);
#   300 triệu (giả định) để không kỳ hạn, giá tăng 3,31%: mất khoảng 9,9 triệu sức mua; gửi 12 tháng 6,8%: lãi 20,4 triệu, trừ lạm phát còn khoảng 10,5 triệu (hai số khác thời điểm, chỉ để hình dung).
# Chị Hạnh, Ngân, mẹ Hạnh, anh Emre là nhân vật kể chuyện; số tiền 300 triệu, 100.000 lira, đơn hàng là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261221_dp07'
KEY = 'DP2112TN'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
IST = 'ov:Istanbul skyline Bosphorus||Istanbul skyline'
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

HANH = 'thuyto'; NGAN = 'trang'; ME = 'me'
S = [
 dict(k='noti', ch='Mở đầu', cap=('BẠN HÀNG Ở ISTANBUL NHẮN', '"LƯƠNG ANH TĂNG MÀ VẪN NGHÈO"'), cols=CR, noti=dict(gio='22:10', ngay='Cuối tháng', items=[
        ('Emre · Istanbul', 'Tin nhắn', '"Lương anh tăng hai lần một năm mà vẫn nghèo đi"', R_),
        ('Ngân hàng', 'Số dư', 'Tài khoản thanh toán: 300.000.000 đ', V_)]),
      say=("Tiền nhà anh chị để trong tài khoản suốt hai năm, con số không đổi, nhưng có thật là không mất gì? "
           "Cuối tháng, chị Hạnh, ba mươi tám tuổi, bán thảm và đồ gốm Thổ Nhĩ Kỳ qua mạng, nhận tin nhắn của đối tác ở Istanbul: lương anh tăng hai lần một năm mà vẫn nghèo đi.")),
 D3('cf', (NGAN, 'noi', 'smile'), (HANH, 'dienthoai', 'worried'), 'SÁNG THỨ BẢY · QUÁN CÀ PHÊ VỈA HÈ', ('"HẠNH THẢM BAY ƠI,', 'HÀNG THỔ RẺ ĐI MÀ!"'),
    ("Sáng thứ Bảy, quán cà phê vỉa hè. Ngân, cô em làm cùng, cả chợ mạng gọi là Ngân Chốt Đơn, reo lên: Hạnh Thảm Bay ơi, hàng Thổ năm nay tính ra đô còn rẻ đi mà chị! "
     "Chị Hạnh không cười. Chị đưa Ngân xem tin nhắn của anh Emre.")),
 dict(k='bignum', short=True, anh=IST, cap=('CUỐI 2020: 1 ĐÔ = 7,43 LIRA', 'THÁNG 1/2024: 1 ĐÔ = 30 LIRA'), cols=CR,
      value=30, fmt='{:.0f}', unit=' LIRA', top='1 ĐÔ LA MỸ ĐỔI RA LIRA THỔ NHĨ KỲ · 30,005 NGÀY 11/1/2024, THẤP KỶ LỤC · LẦN TRƯỚC',
      sub='CNBC 11/1/2024 · Cuối năm 2020 là 7,4310 (Anadolu Agency 31/12/2020)', col=R_,
      say=("Và đây là con số giải thích vì sao. Ngày cuối năm hai nghìn không trăm hai mươi, một đô la Mỹ đổi được khoảng bảy phẩy bốn lira Thổ Nhĩ Kỳ. "
           "Tháng Một năm hai nghìn không trăm hai mươi tư, một đô đổi được hơn ba mươi lira. Nhưng tiền của chị Hạnh có sao không, phải xem ba thứ trên bàn.")),
 dict(k='checklist', anh=HCM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Hóa đơn in hai dòng giá', V_), ('2. Bảng lương Emre gửi kèm', V_), ('3. Số dư 300 triệu nằm im', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, tờ hóa đơn anh Emre gửi, in hai dòng giá: lira và đô. "
           "Hai, tấm ảnh bảng lương anh ấy chụp gửi kèm. Ba, ba trăm triệu nằm im trong tài khoản thanh toán của chị Hạnh suốt hai năm.")),
 # ---- Chương 1
 D3('cf', (HANH, 'noi', 'worried'), (NGAN, 'noi', 'worried'), 'SÁNG THỨ BẢY · QUÁN CÀ PHÊ VỈA HÈ', ('"MỖI ĐƠN, GIÁ LIRA LẠI ĐỔI', 'GIÁ ĐÔ THÌ ĐỨNG"'),
    ("Chị Hạnh kể: từ năm hai nghìn không trăm hai mươi mốt, mỗi lần đặt hàng, giá tính bằng lira lại tăng, có tháng sửa hai lần. Giá tính bằng đô thì gần như đứng yên. "
     "Ngân hỏi: thế bên đó có chuyện gì hả chị?"), ch='Chương 1 – Istanbul, những năm lira rơi'),
 dict(k='giay', cap=('TỪ 9/2021: VẪN HẠ LÃI', 'DÙ GIÁ CẢ ĐANG LÊN'), cols=CR, moc=True, giay=dict(
        tieu_de='THỔ NHĨ KỲ, 2021 ĐẾN ĐẦU 2023', so='AP 6/2023 · Reuters 1/1/2022 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Lãi chính sách năm 2021', 'KHOẢNG 19%'), ('Cuối năm 2021', 'HẠ XUỐNG 14%'), ('Sau đó tiếp tục hạ', 'CÒN 8,5%')]),
      say=("Theo hãng tin AP, năm hai nghìn không trăm hai mươi mốt, lãi suất chính sách của ngân hàng trung ương Thổ Nhĩ Kỳ khoảng mười chín phần trăm. "
           "Giá cả đang lên, nhưng họ vẫn hạ lãi, từng bước xuống tám phẩy năm phần trăm. Riêng năm ấy, theo Reuters, đồng lira mất bốn mươi bốn phần trăm giá trị so với đô.")),
 dict(k='call', cap=('"HỒI TRƯỚC LƯƠNG ANH', 'MUA ĐƯỢC CẢ THÁNG THỊT"'), cols=CR, moc=True, call=dict(ten='Emre · Istanbul', phu='Gọi video', mau=G_, loi=[
        'Giá chợ đổi từng tuần', 'Lương tăng rồi vẫn không đuổi kịp', 'Mẹ anh để dành tiền lira cả đời']),
      say=("Chiều đó chị Hạnh gọi video cho anh Emre. Chị hỏi: anh ơi, bên đó giá chợ thế nào? "
           "Anh Emre cười buồn: giá đổi từng tuần, em ạ. Công ty tăng lương cho anh rồi, nhưng tháng sau tiền chợ lại vượt lên trước.")),
 dict(k='giay', cap=('THÁNG 10/2022: GIÁ TIÊU DÙNG', 'TĂNG 85,51% SO CÙNG KỲ'), cols=CR, moc=True, giay=dict(
        tieu_de='THỔ NHĨ KỲ, THÁNG 10/2022', so='TurkStat, theo Bộ Ngân khố và Tài chính 3/11/2022 · Reuters 3/11/2022 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('CPI so cùng kỳ năm trước', 'TĂNG 85,51%'), ('So với tháng trước', 'TĂNG 3,54%'), ('Lãi chính sách lúc ấy', '10,5%')]),
      say=("Theo cơ quan thống kê Thổ Nhĩ Kỳ, tháng Mười năm hai nghìn không trăm hai mươi hai, giá tiêu dùng tăng tám mươi lăm phẩy năm phần trăm so với cùng kỳ. Đó là mức cao nhất hai mươi tư năm. "
           "Đúng lúc ấy, theo Reuters, lãi chính sách chỉ còn mười phẩy năm phần trăm.")),
 D3('cf', (NGAN, 'noi', 'worried'), (HANH, 'noi', 'worried'), 'SÁNG THỨ BẢY · QUÁN CÀ PHÊ VỈA HÈ', ('"MẸ ANH EMRE ĐỂ DÀNH', 'CẢ ĐỜI BẰNG LIRA"'),
    ("Ngân hỏi: thế còn mẹ anh Emre, chị? Chị Hạnh lặng đi. Bà cụ dành dụm cả đời, gửi tiết kiệm bằng lira, định để dành sửa nhà. "
     "Số tiền trên sổ vẫn còn nguyên, còn có lãi. Nhưng đến lúc rút ra, nó chỉ đủ thay mấy ô cửa sổ.")),
 dict(k='bars', anh=IST, cap=('100.000 LIRA GỬI LÃI 10,5%', 'SAU 1 NĂM CÒN SỨC MUA BAO NHIÊU?'), cols=CR, moc=True,
      top='LIRA THEO SỨC MUA CŨ · GIẢ ĐỊNH LÃI GỬI = LÃI CHÍNH SÁCH 10,5% · GIÁ TĂNG 85,51% · EM TỰ TÍNH',
      bars=[('Gửi vào', 100000, V_, '100.000'), ('Rút ra, trên sổ', 110500, G_, '110.500'), ('Sức mua thật', 59600, R_, 'khoảng 59.600')],
      say=("Em tự tính với một ví dụ giả định. Gửi một trăm nghìn lira, lãi mười phẩy năm phần trăm, cuối năm trên sổ có một trăm mười nghìn năm trăm. "
           "Nhưng giá cả tăng tám mươi lăm phẩy năm phần trăm. Số tiền ấy chỉ còn mua được lượng hàng khoảng năm mươi chín nghìn sáu trăm lira năm trước. "
           "Điều này nghĩa là gì với túi tiền anh chị? Sổ dày lên, nhưng giỏ hàng mỏng đi khoảng bốn mươi phần trăm.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Đảo chiều', cap=('6/2023: ĐẢO CHIỀU', '3/2024: LÃI LÊN 50%'), cols=CR, moc=True, giay=dict(
        tieu_de='NGÂN HÀNG TRUNG ƯƠNG THỔ NHĨ KỲ', so='Thông cáo CBRT 22/6/2023 và 21/3/2024 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Ngày 22/6/2023', 'TỪ 8,5% LÊN 15%'), ('Ngày 21/3/2024', 'TỪ 45% LÊN 50%')]),
      say=("Rồi đến ngày hai mươi hai tháng Sáu năm hai nghìn không trăm hai mươi ba, ngân hàng trung ương Thổ Nhĩ Kỳ đảo chiều, nâng lãi từ tám phẩy năm lên mười lăm phần trăm. "
           "Họ nâng tiếp nhiều lần. Ngày hai mươi mốt tháng Ba năm hai nghìn không trăm hai mươi tư, lãi chính sách lên năm mươi phần trăm.")),
 dict(k='giay', cap=('THÁNG 1/2024: 30 LIRA MỘT ĐÔ', 'LẠM PHÁT VẪN 64,8%'), cols=CR, moc=True, giay=dict(
        tieu_de='THỔ NHĨ KỲ, ĐẦU NĂM 2024', so='CNBC 11/1/2024 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Lira, ngày 11/1/2024', '30,005 LIRA MỘT ĐÔ'), ('Lạm phát tháng 12/2023', '64,8%'), ('Lira mất so với đô, 5 năm', 'HƠN 80%')]),
      say=("Nhưng sửa sai thì chậm. Theo CNBC, ngày mười một tháng Một năm hai nghìn không trăm hai mươi tư, một đô đổi được hơn ba mươi lira, mức thấp kỷ lục. "
           "Lạm phát tháng Mười Hai năm trước vẫn sáu mươi tư phẩy tám phần trăm.")),
 D3('nh', (HANH, 'noi', 'worried'), (NGAN, 'dienthoai', 'worried'), 'SÁNG THỨ HAI · QUẦY GIAO DỊCH', ('"BA TRĂM TRIỆU ĐỂ ĐÂY', 'HAI NĂM RỒI EM Ạ"'),
    ("Sáng thứ Hai, chị Hạnh ra ngân hàng. Chị hỏi: em ơi, ba trăm triệu chị để tài khoản thanh toán hai năm nay, có lãi không? "
     "Cô nhân viên đáp: tài khoản thanh toán chỉ có lãi không kỳ hạn, rất thấp chị ạ. Gửi có kỳ hạn thì lãi cao hơn, nhưng rút trước hạn sẽ thiệt lãi."), nv=True),
 D3('nh', (NGAN, 'noi', 'worried'), (HANH, 'noi', 'worried'), 'SÁNG THỨ HAI · SẢNH NGÂN HÀNG', ('"HAY CHỊ ĐỔI HẾT RA ĐÔ', 'CHO GIỐNG ANH EMRE?"'),
    ("Ra sảnh, Ngân Chốt Đơn hỏi nhỏ: hay chị đổi hết ra đô cho chắc? "
     "Chị Hạnh lắc đầu: chị không biết tỷ giá sẽ ra sao, mà cũng chẳng ai biết trước. Chị chỉ sợ tiền của chị đang mòn đi mà chị không thấy.")),
 D3('pk', (ME, 'noi', 'worried'), (HANH, 'noi', 'worried'), 'TỐI THỨ HAI · NHÀ MẸ CHỊ HẠNH', ('"TIỀN ĐỂ YÊN MỘT CHỖ', 'LÀ YÊN TÂM NHẤT"'),
    ("Tối đó về nhà mẹ, bà cụ bảo: tiền để yên một chỗ là yên tâm nhất con ạ, đừng nghe ai. "
     "Chị Hạnh nhớ đến mẹ anh Emre, cũng từng yên tâm như thế.")),
 dict(k='chat', cap=('"MAI EM QUA', 'MANG CẢ HÓA ĐƠN NHÉ"'), cols=CC, moc=True, chat=dict(ten='Huy Nguyễn', tv='Đang hoạt động', gio='21:30', mau=G_, msgs=[
        ('me', 'Em ơi, chị để ba trăm triệu suốt hai năm có sao không?'),
        ('Huy Nguyễn', 'Sáng mai chị qua, mang cả hóa đơn và ảnh bảng lương nhé')]),
      say=("Chị Hạnh nhắn cho em: chị để ba trăm triệu suốt hai năm có sao không? "
           "Em hẹn sáng hôm sau, mang theo hóa đơn và ảnh bảng lương của anh Emre.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (HANH, 'noi', 'worried'), 'SÁNG THỨ BA · VĂN PHÒNG', ('"TIỀN CỦA CHỊ', 'CÓ ĐANG MÒN ĐI KHÔNG?"'),
    ("Sáng thứ Ba, chị Hạnh và Ngân đến văn phòng em. Em bảo: mình ghép ba chi tiết, theo đúng thứ tự, rồi trả lời câu hỏi của chị."),
    ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'worried'), 'CHI TIẾT 1 · HÓA ĐƠN HAI DÒNG GIÁ', ('CHI TIẾT 1: HÀNG KHÔNG RẺ ĐI', 'ĐỒNG LIRA YẾU ĐI'),
    ("Chi tiết một, hóa đơn in hai dòng giá. Ngân tưởng hàng Thổ rẻ đi. Thật ra cái thảm vẫn thế, chỉ có đồng lira yếu đi. "
     "Em tự tính, từ cuối năm hai nghìn không trăm hai mươi đến tháng Một năm hai nghìn không trăm hai mươi tư, lira mất khoảng bảy mươi lăm phần trăm giá trị so với đô. "
     "Người cầm đô thấy rẻ, người cầm lira thì thấy mọi thứ đắt lên."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), (HANH, 'noi', 'worried'), 'CHI TIẾT 2 · BẢNG LƯƠNG CỦA EMRE', ('CHI TIẾT 2: LƯƠNG LUÔN', 'ĐI SAU GIÁ MỘT BƯỚC'),
    ("Chi tiết hai, bảng lương của anh Emre. Lương được tăng hai lần một năm, nghe thì nhiều. "
     "Nhưng giá cả tăng mỗi tuần, còn lương chỉ tăng sau khi giá đã lên. Khoảng trống giữa hai lần tăng lương chính là phần sức mua người làm công mất đi."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LÃI THỰC =', 'LÃI DANH NGHĨA TRỪ LẠM PHÁT'), cols=CC, moc=True,
      items=[('Lãi ghi trên sổ: danh nghĩa', V_), ('Trừ đi lạm phát cùng thời kỳ', V_), ('Âm là sức mua đang mòn', R_)],
      say=("Đây là cú lật. Vấn đề không nằm ở việc có lãi hay không, mà ở lãi thực. Lãi thực bằng lãi danh nghĩa trừ lạm phát. "
           "Ở Thổ Nhĩ Kỳ tháng Mười năm hai nghìn không trăm hai mươi hai, em tự tính, mười phẩy năm trừ tám mươi lăm phẩy năm, lãi thực khoảng âm bảy mươi lăm điểm.")),
 D3('vp', ('huy', 'chitay', 'smile'), (HANH, 'noi', 'worried'), 'CHI TIẾT 3 · SỐ DƯ NẰM IM', ('CHI TIẾT 3: CON SỐ KHÔNG ĐỔI', 'NHƯNG GIỎ HÀNG NHỎ LẠI'),
    ("Chi tiết ba, ba trăm triệu nằm im trong tài khoản thanh toán của chị Hạnh. Ở mình lạm phát thấp hơn Thổ Nhĩ Kỳ rất nhiều, nhưng nguyên lý thì giống hệt. "
     "Lãi không kỳ hạn gần như bằng không, còn giá cả vẫn tăng mỗi năm."), nguoc=True),
 dict(k='giay', cap=('VIỆT NAM: CPI 2025 TĂNG 3,31%', 'LÃI 12 THÁNG BIG4 KHOẢNG 6,8%'), cols=CC, moc=True, giay=dict(
        tieu_de='SỐ CHÍNH THỨC Ở VIỆT NAM, CÓ NGÀY', so='Cục Thống kê 5/1/2026 · VnEconomy, khảo sát niêm yết ngày 6/7/2026', dau='TIN THẬT', dieu=[
        ('CPI bình quân năm 2025 so 2024', 'TĂNG 3,31%'), ('Lãi niêm yết 12 tháng, 4 ngân hàng lớn', 'KHOẢNG 6,8%/NĂM'), ('Thời điểm lãi suất', 'NGÀY 6/7/2026')]),
      say=("Theo Cục Thống kê, giá tiêu dùng bình quân năm hai nghìn không trăm hai mươi lăm tăng ba phẩy ba phần trăm. "
           "Còn lãi tiết kiệm mười hai tháng niêm yết ở bốn ngân hàng lớn có vốn nhà nước khoảng sáu phẩy tám phần trăm mỗi năm. Đây là khảo sát của VnEconomy ngày sáu tháng Bảy năm hai nghìn không trăm hai mươi sáu.")),
 dict(k='bars', anh=HCM, cap=('300 TRIỆU TRONG MỘT NĂM', 'NẰM IM HAY GỬI CÓ KỲ HẠN'), cols=CC, moc=True,
      top='TRIỆU ĐỒNG · SỐ TIỀN GIẢ ĐỊNH · EM TỰ TÍNH · HAI SỐ KHÁC THỜI ĐIỂM, CHỈ ĐỂ HÌNH DUNG',
      bars=[('Nằm im, mất', 9.9, R_, 'mất khoảng 9,9 tr'), ('Gửi 12 tháng', 20.4, V_, 'lãi 20,4 tr'), ('Trừ lạm phát', 10.5, G_, 'khoảng 10,5 tr')],
      say=("Em tự tính, chỉ để hình dung vì hai con số khác thời điểm. Ba trăm triệu nằm im một năm, giá tăng ba phẩy ba phần trăm, sức mua mất khoảng chín triệu chín trăm nghìn. "
           "Gửi kỳ hạn mười hai tháng ở mức sáu phẩy tám, tiền lãi khoảng hai mươi triệu bốn trăm nghìn. Trừ phần lạm phát, phần dôi ra thật khoảng mười triệu năm trăm nghìn.")),
 D3('vp', ('huy', 'chitay', 'smile'), (HANH, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA CHỊ HẠNH', ('TIỀN NẰM IM CŨNG CÓ GIÁ', 'NHÌN LÃI THỰC TRƯỚC'),
    ("Em trả lời thẳng câu của chị Hạnh. Tiền của chị không mất đồng nào trên màn hình, nhưng sức mua có mòn, dù chậm hơn Thổ Nhĩ Kỳ rất nhiều. "
     "Em không đoán lãi suất hay tỷ giá đi đâu. Em chỉ gợi ý chị nhìn lãi thực, và tách rõ tiền nào cần dùng ngay, tiền nào để lâu.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Giữ tiền bằng gì', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO BA TRĂM TRIỆU CỦA CHỊ HẠNH'), cols=CC, moc=True,
      cards=[('ĐỂ NGUYÊN NHƯ CŨ', 'Rút lúc nào cũng được', 'Lãi gần như bằng không'), ('TÁCH VỐN NHẬP HÀNG', 'Giữ đủ tiền xoay vòng', 'Phần còn lại gửi kỳ hạn'), ('GỬI HẾT CÓ KỲ HẠN', 'Lãi cao hơn', 'Rút trước hạn thì thiệt lãi')],
      say=("Chị Hạnh có ba con đường, em không chọn thay. Một, để nguyên như cũ, rút lúc nào cũng được, lãi gần như bằng không. "
           "Hai, tách vốn nhập hàng ra để xoay vòng, phần còn lại gửi có kỳ hạn. Ba, gửi hết có kỳ hạn, lãi cao hơn, nhưng cần tiền gấp thì thiệt lãi.")),
 dict(k='checklist', anh=HCM, cap=('BÀI HỌC TỪ THỔ NHĨ KỲ', 'CHẠM TÚI TIỀN NHÀ MÌNH'), cols=CC, moc=True,
      items=[('Lãi dưới lạm phát: mất sức mua', R_), ('Lương tăng thường đi sau giá', V_), ('Nhập hàng trả đô: xem tỷ giá', V_)],
      items_note='',
      say=("Ba điều rút ra. Một, khi lãi tiết kiệm thấp hơn lạm phát, tiền gửi mất sức mua dù số dư vẫn tăng. "
           "Hai, lương tăng thường đi sau giá, nên phần để dành cần được nhìn theo lãi thực. Ba, ai nhập hàng trả bằng đô như chị Hạnh thì giá vốn phụ thuộc tỷ giá, cần theo dõi chứ không đoán.")),
 D3('pk', (HANH, 'noi', 'smile'), (ME, 'noi', 'relief'), 'TỐI THỨ BA · NHÀ MẸ CHỊ HẠNH', ('"MẸ ƠI, TIỀN NẰM YÊN', 'CHƯA CHẮC ĐÃ YÊN"'),
    ("Tối thứ Ba, chị Hạnh kể cho mẹ chuyện mẹ anh Emre. Bà cụ im một lúc rồi hỏi: thế tiền của mẹ trong tủ thì sao con? "
     "Chị Hạnh cười: mai con chở mẹ ra ngân hàng hỏi thử, mẹ tự quyết nhé.")),
 dict(k='call', cap=('"CẢM ƠN EM ĐÃ HỎI', 'CHUYỆN MẸ ANH"'), cols=CC, moc=True, call=dict(ten='Emre · Istanbul', phu='Gọi video', mau=G_, loi=[
        'Lô thảm mới anh gửi tuần sau', 'Mẹ anh dạo này khỏe hơn rồi', 'Cảm ơn em đã hỏi chuyện mẹ anh']),
      say=("Khuya, anh Emre gọi lại báo lô thảm mới. Chị Hạnh hỏi thăm mẹ anh. "
           "Anh Emre nói: mẹ anh khỏe hơn rồi, cảm ơn em đã hỏi.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN NHÀ MÌNH ĐANG NẰM Ở ĐÂU?'), cols=CC, moc=True,
      items=[('A. Phần lớn nằm im, không kỳ hạn', R_), ('B. Khoảng một nửa nằm im', V_), ('C. Phần lớn có kỳ hạn, kế hoạch', G_)],
      say=("Phép thử cho nhà mình. Cộng hết tiền để dành, xem bao nhiêu đang nằm im trong tài khoản thanh toán hay trong tủ. "
           "A, phần lớn nằm im. B, khoảng một nửa nằm im. C, phần lớn đã có kỳ hạn và có kế hoạch dùng. Các mốc này em tự đặt để soi.")),
 D3('pk', (HANH, 'noi', 'relief'), (NGAN, 'noi', 'smile'), 'KẾT · TỐI THỨ BA · NHÀ MẸ CHỊ HẠNH', ('TỜ HÓA ĐƠN HAI DÒNG GIÁ', 'DÁN LÊN CỬA TỦ HÀNG'),
    ("Trước khi về, chị Hạnh dán tờ hóa đơn hai dòng giá lên cửa tủ hàng. Ngân hỏi dán làm gì. "
     "Chị bảo: để nhớ rằng con số trên giấy đứng yên, nhưng giá trị của nó thì không."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN NHÀ MÌNH NẰM Ở ĐÂU'), cols=CC,
      say=("Tiền để dành của nhà anh chị đang nằm ở đâu? "
           "A, phần lớn nằm im. B, khoảng một nửa nằm im. Hay C, phần lớn đã có kỳ hạn và có kế hoạch? Nhà nào ở A, anh chị sẽ tính lãi thực của mình thế nào?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Thổ Nhĩ Kỳ: 1 Đô Từ 7,43 Lên 30 Lira – Giữ Tiền Bằng Gì?'
MT = ("Thổ Nhĩ Kỳ 2021–2024: cuối năm 2020 một đô la Mỹ đổi khoảng 7,43 lira; ngày 11/1/2024 lên mức thấp kỷ lục 30,005 lira một đô. Ngân hàng trung ương hạ lãi chính sách từ khoảng 19% (2021) xuống 8,5% trong khi giá cả tăng; "
      "tháng 10/2022 lạm phát lên 85,51%, cao nhất 24 năm. Từ 22/6/2023 đảo chiều, nâng lãi lên 15%, rồi lên 50% ngày 21/3/2024. "
      "Chị Hạnh \"Thảm Bay\", 38 tuổi, bán thảm và đồ gốm Thổ Nhĩ Kỳ qua mạng ở Sài Gòn, nghe đối tác ở Istanbul kể chuyện lương tăng mà vẫn nghèo đi, còn 300 triệu của chị nằm im hai năm trong tài khoản thanh toán. "
      "Một hóa đơn hai dòng giá, một bảng lương và một số dư nằm im: Huy Nguyễn ghép ba chi tiết để giải thích lãi thực, lương chạy theo giá, giữ tiền bằng gì, và một phép thử 5 phút. "
      "Video không dự báo lãi suất hay tỷ giá, không gợi ý mua bán; số tiền 300 triệu và 100.000 lira là ví dụ giả định.\n\n"
      "Nguồn số liệu:\n"
      "• Anadolu Agency 31/12/2020: tỷ giá 7,4310 lira một đô (31/12/2020)\n"
      "• Reuters (Gulf News đăng lại, 1/1/2022): lira mất 44% giá trị so với đô trong năm 2021; lãi hạ 500 điểm cơ bản xuống 14% từ tháng 9/2021\n"
      "• AP (tháng 6/2023): lãi chính sách hạ từ khoảng 19% năm 2021 xuống 8,5%; lạm phát lên khoảng 85% năm 2022\n"
      "• TurkStat, theo Bộ Ngân khố và Tài chính Thổ Nhĩ Kỳ (3/11/2022): CPI tháng 10/2022 tăng 85,51% so cùng kỳ, 3,54% so tháng trước; Reuters 3/11/2022: cao nhất 24 năm, lãi chính sách 10,5%\n"
      "• Ngân hàng Trung ương Thổ Nhĩ Kỳ: thông cáo 22/6/2023 nâng lãi từ 8,5% lên 15%; thông cáo 21/3/2024 nâng từ 45% lên 50%\n"
      "• CNBC 11/1/2024: lira thấp kỷ lục 30,005 lira một đô; lạm phát tháng 12/2023 là 64,8%; lira mất hơn 80% so với đô trong 5 năm\n"
      "• Cục Thống kê, Thông cáo báo chí giá năm 2025 (5/1/2026): CPI bình quân năm 2025 tăng 3,31% so với năm 2024\n"
      "• VnEconomy 6/7/2026: khảo sát biểu lãi suất trực tuyến ngày 6/7/2026, lãi niêm yết kỳ hạn 12 tháng của Vietcombank, Agribank, BIDV, VietinBank khoảng 6,8%/năm\n"
      "• Em tự tính: 30,005 ÷ 7,431 ≈ 4,04 lần → lira mất khoảng 75% so với đô (31/12/2020 – 11/1/2024); lãi thực = lãi danh nghĩa – lạm phát: 10,5 – 85,51 ≈ âm 75 điểm; "
      "100.000 lira lãi 10,5% (giả định lãi gửi bằng lãi chính sách) = 110.500 ÷ 1,8551 ≈ 59.600 lira sức mua cũ; 300 triệu nằm im, giá tăng 3,31% → mất khoảng 9,9 triệu sức mua; "
      "gửi 12 tháng 6,8% → lãi 20,4 triệu, trừ lạm phát còn khoảng 10,5 triệu (hai số khác thời điểm, chỉ để hình dung). Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Lãi suất, tỷ giá, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Bài học tiền bạc', ngay='', gio_goi_y='', gio='', nhac='lofi', can_duyet='Kho dự phòng – tải riêng tư, chưa hẹn',
    du_phong='KHO DỰ PHÒNG (không hẹn giờ). Trước khi đăng kiểm lại: lãi tiết kiệm 12 tháng niêm yết 4 ngân hàng lớn (số 6,8% là ngày 6/7/2026) và CPI bình quân Việt Nam (nếu đã có số năm 2026)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['lạm phát Thổ Nhĩ Kỳ', 'đồng lira mất giá', 'lãi suất thực', 'lãi tiết kiệm và lạm phát', 'mất sức mua', 'giữ tiền bằng gì', 'tiền nhàn rỗi', 'bài học tiền bạc', 'kinh tế Thổ Nhĩ Kỳ', 'chứng khoán Huy Nguyễn'],
    bia_hook=['LƯƠNG TĂNG', 'VẪN NGHÈO?'], badge='THỔ NHĨ KỲ 2021–2024', bia_anh=IST,
    bia_hook_b=['GIÁ TĂNG 85%', 'LÃI 10,5%?'], badge_b='THÁNG 10/2022', bia_hook_c=['300 TRIỆU', 'NẰM IM SAO?'], badge_c='TIỀN CÓ ĐANG MÒN?',
    reel_hook='CUỐI 2020: 7,43 LIRA MỘT ĐÔ|ĐẦU 2024: HƠN 30 LIRA???',
    fb_post=("Thổ Nhĩ Kỳ: cuối 2020 một đô đổi 7,43 lira; ngày 11/1/2024 là 30 lira. Tháng 10/2022 lạm phát 85,51% trong khi lãi chính sách chỉ 10,5%.\n"
             "👉 Gửi tiết kiệm có lãi, sổ dày lên – vì sao giỏ hàng vẫn mỏng đi?\n👉 Một hóa đơn hai dòng giá, một bảng lương, một số dư nằm im hai năm\n"
             "Lãi thực, lương chạy theo giá, giữ tiền bằng gì, và phép thử 5 phút cho nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Kho dự phòng: THỔ NHĨ KỲ 2021–2024, LIRA 7,43 LÊN 30 MỘT ĐÔ, LÃI THỰC VÀ GIỮ TIỀN BẰNG GÌ (21/12/2026). %d cảnh 3D.\n" % n3 +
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
