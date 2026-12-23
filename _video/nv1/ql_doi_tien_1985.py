# -*- coding: utf-8 -*-
# BIÊN KỊCH 24/12/2026 – VIDEO DÀI kênh chính "Đổi Tiền 1985: 10 Đồng Cũ Lấy 1 Đồng Mới, Tiền Cất Nhà Sao?" (KEY CH2912DT, lô 20261224_0104, đăng thứ Ba 29/12/2026 17:00)
# Đề: ĐỔI TIỀN 1985 – lịch sử tiền tệ có cảnh. Bà Lài (72, năm 1985 bán vải chợ Đồng Xuân) kể cho cháu Minh (27, để dành tiền cưới). Trung tính, không bình luận chính trị.
# Nguồn (đã mở trang gốc 24/12/2026, đọc ngày đăng):
#  - Tạp chí Công Thương 3/10/2023 "Cuộc tổng điều chỉnh giá - lương - tiền năm 1985": thu đổi tiền ngày 14/9/1985 theo Quyết định 02-HĐBT/TĐ ngày 13/9/1985;
#    10 đồng tiền cũ đổi 1 đồng tiền mới; đổi ngay tối đa: mỗi hộ gia đình 2.000 đồng mới; hộ độc thân, mỗi người trong hộ tập thể 1.500; hộ kinh doanh có môn bài bậc 1 và 2: 5.000;
#    phần vượt: người lao động đổi tiếp tại ngân hàng trong một tháng, hộ kinh doanh chuyển vào tài khoản tiền gửi; lạm phát 1985 khoảng 73%, năm 1986 đỉnh 774,5%.
#  - Thư viện Pháp luật – Thông tư 8-NH/TT ngày 28/10/1985 của Ngân hàng Nhà nước: tiền gửi tiết kiệm quy đổi ưu đãi theo ngày gửi: trước 1/3/1978 1 cũ = 1 mới;
#    2/3/1978–31/5/1981 2 = 1; 1/6/1981–31/12/1984 6 = 1; 1/1–31/7/1985 9 = 1; từ 1/8/1985 10 = 1.
#  - Tạp chí Công Thương 3/10/2023 + Đại biểu Nhân dân 7/1/2017: năm 1985 giá thóc bình quân 25 đ/kg làm chuẩn quy đổi giá các hàng khác. QĐ 01-HĐBT/TĐ 13/9/1985 (luatvietnam): phát hành tiền mới, thu đổi tiền cũ.
#  - Đại biểu Nhân dân 7/1/2017 "Bài học từ cuộc cải cách giá - lương - tiền": 1 đồng mới đổi 10 đồng hiện hành; đỉnh lạm phát năm 1986 là 774%.
#  - Người Lao Động (đăng trên Tuổi Trẻ) 29/4/2019 "Vượt lên sau thất bại đổi tiền": người gửi tiết kiệm chỉ được rút 20%–30%, phải làm đơn; ít tiền lẻ nên giá bị đẩy lên
#    (quả ớt 1 đồng bán 2 đồng) – lời một chuyên gia kinh tế kể lại.
#  - Nhân Dân 3/12/2026 (Cục Thống kê, Bộ Tài chính): CPI tháng 11/2026 giảm 1,41% so tháng trước, tăng 2,94% so tháng 12/2025, tăng 3,14% so cùng kỳ; bình quân 11 tháng tăng 4,44%.
#  - VietnamBiz 22/12/2026: lãi tiết kiệm 12 tháng TẠI QUẦY nhóm bốn ngân hàng lớn có vốn nhà nước 5,4%/năm (không ghi tên ngân hàng trên màn).
# Em tự tính (python):
#   Bà Lài cất 35.000 đồng cũ tiền hàng (GIẢ ĐỊNH) -> /10 = 3.500 đồng mới trên giấy; hộ gia đình đổi ngay tối đa 2.000 -> 1.500 phải qua ngân hàng.
#   Sổ tiết kiệm ông gửi năm 1983 (GIẢ ĐỊNH) 6.000 đồng cũ -> /6 = 1.000 đồng mới; nếu là tiền mặt /10 = 600 đồng mới.
#   Giá tăng 774% trong một năm = gấp 8,74 lần -> 100 đồng còn mua được lượng hàng trước đó giá khoảng 11,4 đồng (minh hoạ cách đọc %).
#   Minh cất 120 triệu tiền mặt từ cuối 12/2025 (GIẢ ĐỊNH): CPI 11/2026 so 12/2025 +2,94% -> 120/1,0294 = 116,57 triệu sức mua -> bớt khoảng 3,4 triệu.
#   Gửi 120 triệu 12 tháng tại quầy 5,4% -> lãi 6,48 triệu sau một năm (chưa biết giá năm 2027, không đoán).
#   Mốc A/B/C trong phép thử (1 tháng, 3 tháng chi tiêu) là mốc tự đặt.
# Bà Lài, Minh là nhân vật minh hoạ; tiền của gia đình là giả định. Ý kiến cơ quan chỉ nêu chức danh/tên cơ quan; không nêu tên cá nhân lãnh đạo.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261224_0104'
KEY = 'CH2912DT'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HN = 'ov:Hanoi skyline night||Hanoi skyline'
PHO = 'File:Old Quarter street scene, Hanoi (9) (38441045676).jpg'
CHO = 'File:Hanoi - Vegetables for sale.jpg'
RUONG = 'File:Rice paddy in Vietnam (39598961285).jpg'
COM = 'File:White_rice_at_a_restaurant.jpg'
CHUNGCU = 'File:Hoang Mai apartment complexes in 2016.jpg'
PHOAN = 'File:Pho Restaurant, Hanoi, Vietnam (8120871726).jpg'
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

LAI = 'mehung'; MINH = 'lam'
S = [
 dict(k='giay', ch='Mở đầu', cap=('THỨ BẢY 14/9/1985', '10 ĐỒNG CŨ ĐỔI 1 ĐỒNG MỚI'), cols=CR, giay=dict(
        tieu_de='THU ĐỔI TIỀN · THỨ BẢY 14/9/1985', so='Quyết định 02-HĐBT/TĐ ngày 13/9/1985 · Tạp chí Công Thương 3/10/2023', dau='TIN CŨ', dieu=[
        ('Tỷ lệ đổi', '10 ĐỒNG CŨ = 1 ĐỒNG MỚI')]),
      say=("Anh chị đang cất bao nhiêu tiền mặt trong nhà? "
           "Sáng thứ Bảy, mười bốn tháng Chín năm một nghìn chín trăm tám mươi lăm, cả nước thu đổi tiền: mười đồng cũ đổi một đồng mới. "
           "Hôm ấy, bà Lài đang bày sạp vải ở chợ Đồng Xuân, Hà Nội.")),
 dict(k='chat', cap=('"TIỀN CƯỚI CHÁU ĐỂ TRONG HỘP', 'CHO CHẮC, BÀ Ạ"'), cols=CC, moc=True, chat=dict(ten='Bà Lài', tv='Bà nội', gio='21:05', mau=G_, msgs=[
        ('me', 'Bà ơi, báo nói năm 1986 giá tăng hơn 700%'),
        ('Bà Lài', 'Năm ấy bà bán vải, bà nhớ chứ'),
        ('me', 'Tiền cưới cháu để trong hộp, 120 triệu, cho chắc'),
        ('Bà Lài', 'Thứ Bảy về đây, bà cho xem cái này')]),
      say=("Tối thứ Tư, cháu nội bà là Minh, hai mươi bảy tuổi, đọc báo về năm ấy rồi nhắn cho bà. "
           "Minh khoe đang để dành tiền cưới, một trăm hai mươi triệu đồng tiền mặt, cất trong hộp từ cuối năm ngoái cho chắc. "
           "Bà chỉ nhắn lại: thứ Bảy về đây, bà cho xem cái này.")),
 dict(k='bignum', short=True, anh=CHUNGCU, cap=('ĐẾM LẠI VẪN ĐỦ TỪNG TỜ', 'ĐO CÁCH KHÁC THÌ SỐ ĐỔI HẲN'), cols=CR,
      value=120, fmt='{:.0f}', unit=' TRIỆU', top='TIỀN CƯỚI MINH CẤT TRONG HỘP · VÍ DỤ GIẢ ĐỊNH',
      sub='Đếm bằng tờ tiền thì không thiếu đồng nào', col=V_,
      say=("Và đây là cú lật. Đếm bằng tờ tiền, hộp của Minh không thiếu một đồng nào. Nhưng đo theo một cách khác, con số đổi hẳn. "
           "Nói trước để anh chị yên tâm: năm nay không có đợt đổi tiền nào, đây là chuyện năm một nghìn chín trăm tám mươi lăm. Cuối phim có phép thử năm phút cho nhà anh chị.")),
 dict(k='checklist', anh=PHO, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Số bút chì trên nắp hộp bánh', V_), ('2. Cuốn sổ tiết kiệm của ông', V_), ('3. Hộp tiền cưới của Minh', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, con số viết bút chì trên nắp một hộp bánh cũ. "
           "Hai, cuốn sổ tiết kiệm của ông nội Minh. Ba, chính cái hộp tiền cưới của Minh.")),
 # ---- Chương 1
 D3('nh', (MINH, 'noi', 'smile'), None, 'TRƯA THỨ NĂM 24/12 · QUẦY GIAO DỊCH', ('"GỬI MƯỜI HAI THÁNG', 'THÌ LÃI BAO NHIÊU Ạ?"'),
    ("Trưa thứ Năm, Minh tạt qua một quầy giao dịch gần cơ quan. Cậu hỏi gửi mười hai tháng thì lãi bao nhiêu. "
     "Cậu cầm tờ biểu lãi suất về, chưa gửi."),
    nv=True, ch='Chương 1 – Cái hộp, cuốn sổ và con số bút chì'),
 dict(k='giay', cap=('LÃI GỬI 12 THÁNG TẠI QUẦY', '5,4%/NĂM (22/12/2026)'), cols=CC, moc=True, giay=dict(
        tieu_de='TỜ BIỂU LÃI MINH CẦM VỀ', so='Nhóm 4 ngân hàng lớn có vốn nhà nước · VietnamBiz 22/12/2026', dau='TIN THẬT', dieu=[
        ('Kỳ hạn 12 tháng, gửi tại quầy', '5,4%/NĂM'), ('Lãi tiết kiệm là gì', 'TIỀN NGÂN HÀNG TRẢ THÊM')]),
      say=("Lãi tiết kiệm là phần tiền ngân hàng trả thêm cho mình vì gửi tiền ở đó. "
           "Theo VietnamBiz ngày hai mươi hai tháng Mười Hai, nhóm bốn ngân hàng lớn có vốn nhà nước trả lãi suất năm phẩy bốn phần trăm cho kỳ hạn mười hai tháng, gửi tại quầy, tính theo năm.")),
 dict(k='chat', cap=('"LÃI 5,4% BÀ Ạ', 'CHÁU CHƯA GỬI ĐÂU"'), cols=CC, moc=True, chat=dict(ten='Bà Lài', tv='Bà nội', gio='20:15', mau=G_, msgs=[
        ('me', 'Cháu hỏi rồi, gửi 12 tháng lãi 5,4% bà ạ'),
        ('me', 'Nhưng cháu chưa gửi, để hộp cho tiện'),
        ('Bà Lài', 'Ừ, thứ Bảy về bà kể chuyện cái hộp')]),
      say=("Tối thứ Năm, Minh nhắn bà: cháu hỏi rồi, nhưng chưa gửi, để trong hộp cho tiện. Bà chỉ nhắn: thứ Bảy về, bà kể chuyện cái hộp.")),
 D3('pk', (LAI, 'noi', 'smile'), (MINH, 'noi', 'worried'), 'SÁNG THỨ BẢY 26/12 · NHÀ BÀ LÀI, HÀ NỘI', ('"HỘP NÀY NĂM ẤY', 'ĐỰNG CẢ VỐN NHÀ MÌNH"'),
    ("Sáng thứ Bảy, Minh về nhà bà. Bà Lài, bảy mươi hai tuổi, lấy trên nóc tủ xuống một hộp bánh sắt đã gỉ. "
     "Năm ấy, tiền hàng bà cất cả trong hộp này. Trên nắp hộp, có một con số viết bằng bút chì, đã mờ.")),
 dict(k='giay', cap=('TIỀN HÀNG CỦA BÀ LÀI', '35.000 ĐỒNG CŨ (GIẢ ĐỊNH)'), cols=CC, moc=True, giay=dict(
        tieu_de='HỘP BÁNH CỦA BÀ LÀI · THÁNG 9/1985', so='Lời bà kể · số tiền là giả định, em tính theo tỷ lệ 10 ăn 1', dau='TIN CŨ', dieu=[
        ('Tiền hàng cất trong hộp', '35.000 ĐỒNG CŨ'), ('Theo tỷ lệ 10 ăn 1', '3.500 ĐỒNG MỚI'), ('Số bút chì trên nắp hộp', '2.000')]),
      say=("Em giả định trong hộp có ba mươi lăm nghìn đồng cũ. Theo tỷ lệ mười ăn một, trên giấy là ba nghìn năm trăm đồng mới. "
           "Còn con số hai nghìn trên nắp hộp, bà bảo ghi để nhớ, rồi cười, không giải thích.")),
 dict(k='text', anh=PHO, cap=('PHỐ CỔ HÀ NỘI HÔM NAY', 'NƠI BÀ LÀI BÁN VẢI NĂM ẤY'), cols=CC,
      say=("Bà kể, sáng hôm ấy cả dãy sạp vải bàn tán, ai cũng hỏi nhau nhà mình được đổi bao nhiêu.")),
 dict(k='text', anh=RUONG, cap=('NĂM 1985: GIÁ THÓC BÌNH QUÂN', '25 ĐỒNG/KG LÀM CHUẨN'), cols=CC,
      say=("Cuộc cải cách năm ấy lấy giá thóc bình quân hai mươi lăm đồng một cân làm chuẩn để tính giá các hàng khác.")),
 D3('pk', (LAI, 'noi', 'worried'), (MINH, 'noi', 'smile'), 'SÁNG THỨ BẢY 26/12 · NHÀ BÀ LÀI, HÀ NỘI', ('"ÔNG CHỈ DẶN BÀ', 'ĐỪNG ĐỂ MẤT CUỐN SỔ NÀY"'),
    ("Rồi bà lấy ra một cuốn sổ tiết kiệm bìa đã ngả vàng của ông nội Minh, gửi từ năm một nghìn chín trăm tám mươi ba, sáu nghìn đồng cũ. "
     "Bà nhớ ông giữ cuốn sổ rất kỹ, nhưng vì sao thì bà không rõ."), nguoc=True),
 dict(k='giay', cap=('SỔ TIẾT KIỆM CỦA ÔNG', 'GỬI NĂM 1983 · 6.000 ĐỒNG CŨ'), cols=CC, moc=True, giay=dict(
        tieu_de='SỔ TIẾT KIỆM · GỬI NĂM 1983', so='Sổ của ông nội Minh · số tiền là giả định', dau='TIN CŨ', dieu=[
        ('Ngày gửi', 'NĂM 1983'), ('Số tiền trong sổ', '6.000 ĐỒNG CŨ')]),
      say=("Minh lật cuốn sổ, hỏi bà: thế năm ấy sổ này đổi ra bao nhiêu tiền mới? "
           "Bà lắc đầu, bảo cháu hỏi người biết tính.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Lần trước: năm 1986 giá tăng bao nhiêu?', cap=('NĂM 1986: LẠM PHÁT', 'KHOẢNG 774%'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ CẢ SAU ĐỔI TIỀN', so='Tạp chí Công Thương 3/10/2023 (774,5%) · Đại biểu Nhân dân 7/1/2017', dau='TIN CŨ', dieu=[
        ('Năm 1985', 'KHOẢNG 73%'), ('Năm 1986', 'KHOẢNG 774%')]),
      say=("Lạm phát là mức giá cả chung tăng lên, nên cùng một số tiền mua được ít hàng hơn. "
           "Sau đổi tiền, theo số báo chí dẫn lại, lạm phát năm một nghìn chín trăm tám mươi sáu lên khoảng bảy trăm bảy mươi tư phần trăm.")),
 dict(k='giay', cap=('GIÁ TĂNG 774% TRONG MỘT NĂM', 'TỨC LÀ GẤP GẦN 9 LẦN'), cols=CR, moc=True, giay=dict(
        tieu_de='ĐỌC CON SỐ 774% THẾ NÀO? (EM TÍNH)', so='Minh hoạ cách đọc phần trăm · không phải số đo của một mặt hàng cụ thể', dau='EM TÍNH', dieu=[
        ('Giá cũ', '100%'), ('Giá mới: 100% + 774%', '874%, TỨC 8,74 LẦN'), ('100 đồng cuối năm mua được hàng đầu năm giá', 'KHOẢNG 11 ĐỒNG')]),
      say=("Tăng bảy trăm bảy mươi tư phần trăm nghĩa là giá mới gấp gần chín lần giá cũ. "
           "Điều này nghĩa là gì với túi tiền anh chị? Một trăm đồng cuối năm chỉ mua được lượng hàng mà đầu năm giá khoảng mười một đồng.")),
 dict(k='text', anh=COM, cap=('BÁT CƠM, MÉT VẢI', 'GIÁ ĐI LÊN TỪNG THÁNG'), cols=CC,
      say=("Năm ấy, với người cầm tiền mặt, mỗi tuần chậm tiêu là mỗi tuần thiệt.")),
 D3('cf', (LAI, 'noi', 'worried'), (MINH, 'noi', 'smile'), 'SÁNG CHỦ NHẬT 27/12 · QUÁN CHÈ GẦN CHỢ ĐỒNG XUÂN', ('"CUỐI NĂM 86 BÀ THU', 'NHIỀU TIỀN HƠN HẲN"'),
    ("Sáng Chủ nhật, bà Lài bảo Minh chở ra quán chè gần chợ Đồng Xuân. "
     "Bà kể, cuối năm tám mươi sáu, mỗi phiên chợ bà thu về nhiều tiền hơn hẳn, đếm mỏi tay. Minh cười: thế là bà lãi to.")),
 D3('cf', (LAI, 'noi', 'worried'), (MINH, 'noi', 'worried'), 'SÁNG CHỦ NHẬT 27/12 · QUÁN CHÈ GẦN CHỢ ĐỒNG XUÂN', ('"NHIỀU TIỀN HƠN', 'MÀ NHẬP ĐƯỢC ÍT VẢI HƠN"'),
    ("Bà lắc đầu. Tiền thu về nhiều hơn, nhưng mang đi nhập hàng thì được ít vải hơn phiên trước. "
     "Cầm nhiều tiền hơn mà mua được ít hơn, bà bảo, đấy là cái khó của người buôn bán năm ấy."), nguoc=True),
 dict(k='giay', cap=('THIẾU TIỀN LẺ', 'QUẢ ỚT 1 ĐỒNG BÁN 2 ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='CHUYỆN TIỀN LẺ SAU ĐỔI TIỀN', so='Người Lao Động, đăng trên Tuổi Trẻ 29/4/2019 · lời một chuyên gia kinh tế kể lại', dau='TIN CŨ', dieu=[
        ('Tiền mệnh giá nhỏ', 'ĐỔI RA ÍT'), ('Quả ớt trước giá 1 đồng', 'BÁN 2 ĐỒNG')]),
      say=("Một chuyên gia kinh tế kể với báo Người Lao Động: sau đổi tiền, tiền lẻ mệnh giá nhỏ được đổi ra ít, nên giá bị làm tròn lên. "
           "Quả ớt trước giá một đồng, bán thành hai đồng.")),
 dict(k='text', anh=CHO, cap=('GIÁ ĐƯỢC LÀM TRÒN LÊN', 'NGƯỜI MUA CHỊU PHẦN LẺ'), cols=CC,
      say=("Một đồng lẻ thì nhỏ, nhưng nhân lên cả giỏ chợ mỗi ngày thì không nhỏ.")),
 dict(k='checklist', anh=PHO, cap=('NĂM 1986 VÀ NĂM 2026', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: tiền cất trong hộp ở nhà', V_), ('Giống: để dành cho việc lớn', V_), ('Khác: 1985 đổi tiền, nay không', G_), ('Khác: 1985 còn chế độ tem phiếu', G_)],
      say=("So năm ấy với năm nay, hai điểm giống: tiền để dành đều cất trong hộp ở nhà, và đều để dành cho việc lớn, năm ấy là vốn hàng, năm nay là đám cưới. "
           "Hai điểm khác: năm ấy có đổi tiền, năm nay không có đợt đổi tiền nào. "
           "Và năm ấy còn chế độ tem phiếu, tức phiếu mua hàng theo định lượng.")),
 dict(k='noti', cap=('BA CÂU HỎI', 'TRONG ĐIỆN THOẠI CỦA MINH'), cols=CC, moc=True, noti=dict(gio='12:30', ngay='Chủ nhật 27/12', items=[
        ('Ghi chú', 'Câu 1', 'Số 2.000 trên nắp hộp là gì?', V_),
        ('Ghi chú', 'Câu 2', 'Sổ của ông năm ấy đổi ra bao nhiêu?', V_),
        ('Ghi chú', 'Câu 3', 'Hộp tiền cưới của cháu có sao không?', R_)]),
      say=("Trưa Chủ nhật, Minh ghi ba câu hỏi vào điện thoại. Con số hai nghìn trên nắp hộp là gì? "
           "Sổ tiết kiệm của ông năm ấy đổi ra bao nhiêu? Và hộp tiền cưới của cháu, để đến giờ có sao không?")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (MINH, 'noi', 'worried'), 'SÁNG THỨ HAI 28/12 · VĂN PHÒNG', ('"TIỀN CƯỚI CỦA EM', 'ĐỂ TRONG HỘP CÓ SAO KHÔNG?"'),
    ("Sáng thứ Hai, Minh mang ba câu hỏi tới hỏi em. Em ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (MINH, 'noi', 'worried'), 'CHI TIẾT 1 · SỐ BÚT CHÌ TRÊN NẮP HỘP', ('CHI TIẾT 1: MỖI HỘ ĐỔI NGAY', 'TỐI ĐA 2.000 ĐỒNG MỚI'),
    ("Chi tiết một, con số hai nghìn trên nắp hộp bánh. Năm ấy, mỗi hộ gia đình đổi ngay tối đa hai nghìn đồng mới, các loại hộ khác có mức riêng, em để trên thẻ. "
     "Môn bài là thuế người buôn bán nộp, chia theo bậc. Sạp của bà nhỏ, không thuộc môn bài bậc một, bậc hai, nên nhà bà đổi theo mức hộ gia đình."), nguoc=True),
 dict(k='giay', cap=('HỘ GIA ĐÌNH ĐỔI NGAY TỐI ĐA', '2.000 ĐỒNG MỚI'), cols=CC, moc=True, giay=dict(
        tieu_de='MỨC ĐỔI NGAY ĐỢT THU ĐỔI 14/9/1985', so='Tạp chí Công Thương 3/10/2023', dau='TIN CŨ', dieu=[
        ('Mỗi hộ gia đình', '2.000 ĐỒNG MỚI'), ('Hộ độc thân, mỗi người hộ tập thể', '1.500 ĐỒNG MỚI'), ('Hộ kinh doanh môn bài bậc 1, 2', '5.000 ĐỒNG MỚI')]),
      say=("Phần vượt mức không cầm về ngay được. Người lao động đổi tiếp ở ngân hàng trong một tháng, hộ kinh doanh thì chuyển vào tài khoản tiền gửi. "
           "Điều này nghĩa là gì? Nhà bà đổi theo mức hộ gia đình, nên hộp ba nghìn năm trăm đồng mới trên giấy chỉ có hai nghìn đồng cầm về ngay.")),
 D3('vp', ('huy', 'chitay', 'smile'), (MINH, 'noi', 'smile'), 'CHI TIẾT 2 · CUỐN SỔ TIẾT KIỆM CỦA ÔNG', ('CHI TIẾT 2: SỔ GỬI 1983', '6 ĐỒNG CŨ ĐỔI 1 ĐỒNG MỚI'),
    ("Chi tiết hai, cuốn sổ của ông. Theo quyết định của Hội đồng Bộ trưởng, Ngân hàng Nhà nước hướng dẫn tính riêng cho tiền gửi tiết kiệm. Sổ còn tiền tới ngày đổi được tính theo ngày gửi, gửi càng sớm càng có lợi. "
     "Sổ gửi từ tháng Sáu năm một nghìn chín trăm tám mươi mốt đến hết năm một nghìn chín trăm tám mươi tư được tính sáu đồng cũ ăn một đồng mới. Không phải mười ăn một như tiền mặt."), nguoc=True),
 dict(k='giay', cap=('CÙNG 6.000 ĐỒNG CŨ', 'SỔ TIẾT KIỆM ĐỔI ĐƯỢC NHIỀU HƠN'), cols=CC, moc=True, giay=dict(
        tieu_de='6.000 ĐỒNG CŨ ĐỔI RA ĐỒNG MỚI (EM TÍNH)', so='QĐ 01-HĐBT/TĐ · TT 8-NH/TT 28/10/1985 · số tiền là giả định', dau='TIN CŨ', dieu=[
        ('Tiền mặt trong hộp, 10 ăn 1', '600 ĐỒNG MỚI'), ('Sổ gửi năm 1983, 6 ăn 1', '1.000 ĐỒNG MỚI')]),
      say=("Sáu nghìn đồng cũ trong sổ của ông thành một nghìn đồng mới. Nếu là tiền mặt trong hộp, chỉ được sáu trăm đồng. "
           "Nhưng phải nói đủ: theo hồi ức một chuyên gia trên báo Người Lao Động, thời đó người gửi tiết kiệm chỉ được rút hai mươi đến ba mươi phần trăm, phải làm đơn. Và giá năm sau vẫn tăng gấp nhiều lần.")),
 D3('vp', ('huy', 'chitay', 'smile'), (MINH, 'noi', 'worried'), 'CHI TIẾT 3 · HỘP TIỀN CƯỚI CỦA MINH', ('CHI TIẾT 3: GIÁ 11/2026', 'TĂNG 2,94% SO VỚI 12/2025'),
    ("Chi tiết ba, hộp tiền cưới của Minh, cất từ cuối tháng Mười Hai năm ngoái. Theo Cục Thống kê, chỉ số giá tiêu dùng tháng Mười Một năm nay tăng hai phẩy chín bốn phần trăm so với tháng Mười Hai năm ngoái. "
     "Chỉ số này đo giá một giỏ hàng hóa, dịch vụ mà gia đình hay mua."), nguoc=True),
 dict(k='bignum', anh=CHUNGCU, cap=('120 TRIỆU CẤT TỪ 12/2025', 'SỨC MUA CÒN KHOẢNG 116,6 TRIỆU'), cols=CR, moc=True,
      value=3.4, fmt='{:.1f}', unit=' TRIỆU', top='SỨC MUA HỘP TIỀN CỦA MINH BỚT ĐI TỚI THÁNG 11/2026 · EM TÍNH: 120 : 1,0294',
      sub='CPI tháng 11/2026 so tháng 12/2025: +2,94% · Cục Thống kê, Nhân Dân 3/12/2026', col=R_,
      say=("Một trăm hai mươi triệu, tính theo giá tháng Mười Một, chỉ mua được lượng hàng như khoảng một trăm mười sáu triệu sáu trăm nghìn hồi tháng Mười Hai năm ngoái. "
           "Sức mua bớt đi khoảng ba triệu bốn trăm nghìn đồng, dù đếm lại vẫn đủ từng tờ.")),
 dict(k='text', anh=PHOAN, cap=('BÁT PHỞ, TIỀN ĐIỆN, TIỀN CỖ', 'GIỎ HÀNG CỦA CHỈ SỐ GIÁ'), cols=CC,
      say=("Giỏ hàng ấy có bát phở, tiền điện, tiền nhà, cả mâm cỗ cưới sau này của Minh.")),
 dict(k='bars', anh=HN, cap=('LÃI GỬI 12 THÁNG VÀ GIÁ CẢ', 'HAI THƯỚC ĐO KHÁC NHAU'), cols=CC, moc=True,
      top='LÃI 12 THÁNG TẠI QUẦY (VIETNAMBIZ 22/12/2026) · CPI BÌNH QUÂN 11 THÁNG 2026 (CỤC THỐNG KÊ) · TIỀN CẤT NHÀ',
      bars=[('Tiền cất nhà', 0.0, R_, '0%'), ('CPI bình quân', 4.44, V_, '4,44%'), ('Lãi 12 tháng', 5.4, G_, '5,4%/NĂM')],
      say=("Bình quân mười một tháng năm nay, giá tiêu dùng tăng bốn phẩy bốn bốn phần trăm so với cùng kỳ năm trước. Con số hai phẩy chín bốn lúc nãy là từ tháng Mười Hai năm ngoái tới nay, hai cách đo khác nhau. Gửi mười hai tháng tại quầy, lãi suất là năm phẩy bốn phần trăm. Còn tiền cất trong hộp thì lãi bằng không. "
           "Lưu ý: lãi là của năm tới, giá là của năm nay. Giá năm hai nghìn không trăm hai mươi bảy chưa ai công bố, em không đoán.")),
 D3('vp', ('huy', 'chitay', 'smile'), (MINH, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA MINH', ('KHÔNG MẤT TỜ NÀO', 'NHƯNG MUA ĐƯỢC ÍT ĐI'),
    ("Vậy em trả lời thẳng câu Minh hỏi: tiền cưới để trong hộp có sao không? Không mất tờ nào. Giá năm nay tăng chậm, không giống năm một nghìn chín trăm tám mươi sáu. "
     "Nhưng mỗi tháng nằm trong hộp, số tiền ấy mua được ít đi một chút. Cùng một đồng tiền, để ở đâu và để bao lâu thì giá trị khác nhau.")),
 dict(k='call', cap=('"BÀ ƠI, HỘP CỦA CHÁU', 'KHÔNG MẤT TỜ NÀO"'), cols=CC, moc=True, call=dict(ten='Bà Lài', phu='Đang gọi', mau=G_, loi=[
        'Không mất tờ nào bà ạ', 'Nhưng mua được ít đi', 'Chiều nay cháu tính lại']),
      say=("Trưa đó, Minh gọi kể cho bà. Bà cười: thế thì cũng giống hộp bánh của bà, chỉ chậm hơn thôi.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho hộp tiền cưới', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO 120 TRIỆU TIỀN CƯỚI'), cols=CC, moc=True,
      cards=[('GIỮ TIỀN MẶT Ở NHÀ', 'Cần là có ngay', 'Sức mua mòn dần, dễ mất'), ('GỬI TIẾT KIỆM CÓ KỲ HẠN', 'Có lãi theo năm', 'Rút trước hạn có thể mất lãi'), ('CHIA HAI PHẦN', 'Giữ đủ tiêu mấy tháng', 'Phần còn lại gửi có kỳ hạn')],
      say=("Em không chọn thay Minh. Một, giữ tiền mặt ở nhà: cần là có, nhưng sức mua mòn dần. "
           "Hai, gửi tiết kiệm có kỳ hạn: có lãi, nhưng rút trước hạn có thể mất phần lớn tiền lãi. "
           "Ba, chia hai phần: giữ đủ tiền tiêu cho vài tháng trước cưới, phần còn lại gửi có kỳ hạn khớp ngày cần dùng.")),
 D3('nh', (MINH, 'noi', 'smile'), None, 'CHIỀU THỨ HAI 28/12 · QUẦY GIAO DỊCH', ('"CHÁU GIỮ LẠI MỘT PHẦN', 'PHẦN CÒN LẠI GỬI KỲ HẠN"'),
    ("Chiều thứ Hai, Minh quay lại quầy giao dịch. Cậu giữ lại số tiền đủ tiêu cho đặt cỗ và may đồ cưới, phần còn lại gửi kỳ hạn khớp với tháng cưới. "
     ""), nv=True),
 dict(k='chat', cap=('"BÀ ƠI, SỐ 2.000 TRÊN NẮP HỘP', 'CHÁU HIỂU RỒI"'), cols=CC, moc=True, chat=dict(ten='Bà Lài', tv='Bà nội', gio='18:40', mau=G_, msgs=[
        ('me', 'Bà ơi, số 2.000 trên nắp hộp cháu hiểu rồi'),
        ('me', 'Sổ của ông năm ấy đổi lợi hơn tiền mặt đấy bà'),
        ('Bà Lài', 'Ông bà già rồi mới biết. Cháu biết sớm là tốt')]),
      say=("Tối đó, Minh nhắn cho bà, kể lại con số trên nắp hộp và cuốn sổ của ông. Bà trả lời: ông bà già rồi mới biết, cháu biết sớm là tốt.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HN, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN MẶT CẤT NHÀ = MẤY THÁNG?'), cols=CC, moc=True,
      items=[('A. Dưới 1 tháng chi tiêu', G_), ('B. Từ 1 đến 3 tháng chi tiêu', V_), ('C. Trên 3 tháng chi tiêu', R_)],
      say=("Phép thử năm phút cho nhà mình: lấy số tiền mặt đang cất trong nhà, chia cho tiền chi tiêu một tháng của cả nhà. "
           "A, dưới một tháng. B, từ một đến ba tháng. C, trên ba tháng. "
           "Đây là mốc tự soi cho riêng mỗi nhà, em tự đặt, không phải quy định nào.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'CHO TIỀN ĐỂ DÀNH NHÀ MÌNH'), cols=CC, moc=True,
      items=[('Chỉ số giá tiêu dùng mỗi tháng', V_), ('Lãi tiết kiệm kỳ hạn mình cần', V_), ('Ngày cần dùng đến khoản tiền', V_)],
      say=("Ba điều nên theo dõi. Một, chỉ số giá tiêu dùng, Cục Thống kê công bố đầu mỗi tháng. "
           "Hai, lãi tiết kiệm đúng kỳ hạn nhà mình cần. Ba, ngày mình thật sự cần dùng đến khoản tiền đó.")),
 D3('pk', (LAI, 'noi', 'relief'), (MINH, 'noi', 'smile'), 'KẾT · TỐI THỨ HAI 28/12 · NHÀ BÀ LÀI', ('HỘP BÁNH CŨ', 'GIỜ ĐỰNG GIẤY TỜ'),
    ("Tối thứ Hai, Minh ghé qua nhà bà. Bà Lài đặt cuốn sổ của ông vào hộp bánh, đóng nắp. "
     "Con số hai nghìn bút chì vẫn còn đó, giờ cả hai bà cháu đều đọc được."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN MẶT NHÀ ANH CHỊ'), cols=CC,
      say=("Tiền mặt anh chị đang cất trong nhà bằng mấy tháng chi tiêu? "
           "A, dưới một tháng. B, từ một đến ba tháng. Hay C, trên ba tháng? Nếu là C, phần tiền ấy sẽ được để ở đâu?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Đổi Tiền 1985: 10 Đồng Cũ Lấy 1 Đồng Mới, Tiền Cất Nhà Sao?'
MT = ("Đổi tiền 1985: ngày 14/9/1985, 10 đồng cũ đổi 1 đồng mới. Tiền mặt cất trong nhà hôm nay thì sao? "
      "Bà Lài, 72 tuổi, năm 1985 bán vải ở chợ Đồng Xuân, kể cho cháu nội là Minh, 27 tuổi, đang để dành tiền cưới trong một chiếc hộp ở nhà. "
      "Ba chi tiết, một lần trước và một phép thử 5 phút. Số tiền của gia đình bà Lài, Minh là ví dụ giả định để minh hoạ cách tính.\n\n"
      "Nguồn số liệu (nên xem hết phim rồi đọc):\n"
      "• Tạp chí Công Thương 3/10/2023 – Cuộc tổng điều chỉnh giá - lương - tiền năm 1985 (Quyết định 02-HĐBT/TĐ ngày 13/9/1985)\n"
      "• Thư viện Pháp luật – Thông tư 8-NH/TT ngày 28/10/1985 của Ngân hàng Nhà nước\n"
      "• Đại biểu Nhân dân 7/1/2017 – Bài học từ cuộc cải cách giá - lương - tiền\n"
      "• Người Lao Động (Tuổi Trẻ đăng lại) 29/4/2019\n"
      "• Nhân Dân 3/12/2026 – Chỉ số giá tiêu dùng 11 tháng năm 2026 (Cục Thống kê, Bộ Tài chính)\n"
      "• VietnamBiz 22/12/2026 – lãi suất ngân hàng hôm nay 22/12\n"
      "• Em tự tính: quy đổi theo tỷ lệ trong văn bản trên số tiền giả định; giá tăng 774% tức gấp 8,74 lần; sức mua = số tiền chia cho (1 + mức tăng chỉ số giá). "
      "Mốc 1 tháng và 3 tháng chi tiêu trong phép thử là mốc tự đặt. Đây là mốc tự soi cho riêng mỗi nhà.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-29', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Trước khi đăng kiểm lại: lãi 12 tháng tại quầy nhóm ngân hàng lớn còn 5,4% không; Cục Thống kê đã công bố CPI tháng 12/2026 chưa (nếu đã có trước giờ đăng thì cập nhật cảnh chi tiết 3 và thanh CPI). Nếu 29/12 đã đủ thì chuyển 30/12 17:00.',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['đổi tiền 1985', 'đổi tiền năm 1985', 'giá lương tiền 1985', 'lạm phát 1986', 'lịch sử tiền Việt Nam', 'doi tien 1985', 'tiền mất giá', 'lạm phát là gì',
          'chỉ số giá tiêu dùng 2026', 'lãi suất tiết kiệm 12 tháng', 'giữ tiền mặt ở nhà', 'tiết kiệm tiền cưới', 'chứng khoán Huy Nguyễn'],
    bia_hook=['TRƯỚC: 10Đ', 'SAU 14/9: 1Đ'], badge='ĐỔI TIỀN 14/9/1985', bia_anh=HN,
    bia_hook_b=['TIỀN CẤT NHÀ', 'CÒN ĐỦ KHÔNG?'], badge_b='CHUYỆN BÀ KỂ CHO CHÁU',
    bia_hook_c=['NĂM 1986', 'GIÁ TĂNG 774%'], badge_c='LẦN TRƯỚC · BÀ BÁN VẢI',
    reel_hook='ĐỔI TIỀN 1985: 10 CŨ LẤY 1 MỚI|TIỀN CẤT NHÀ HÔM NAY SAO???',
    fb_post=("Ngày 14/9/1985, cả nước thu đổi tiền: 10 đồng cũ đổi 1 đồng mới. Năm sau, lạm phát lên khoảng 774%.\n"
             "👉 Bà Lài bán vải chợ Đồng Xuân: cuối năm 1986 thu nhiều tiền hơn mà nhập được ít vải hơn.\n"
             "👉 Cháu Minh cất 120 triệu tiền cưới trong hộp ở nhà \"cho chắc\" – thế có chắc không?\n"
             "Ba chi tiết và một phép thử 5 phút cho tiền mặt nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: ĐỔI TIỀN 1985 – TIỀN CẤT NHÀ HÔM NAY (biên kịch 24/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ntp = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ntp, len(S)))
    print('ảnh thật File:', sum(1 for c in S if str(c.get('anh', '')).startswith('File:')))
    from collections import defaultdict
    bc = defaultdict(int)
    for c in S:
        if c['k'] == '3d': bc[c['set']] += len(c['say'].split())
    print('bối cảnh 3D:', {k: '%.1f%%' % (100 * v / t3) for k, v in bc.items()}, '| số bối cảnh', len(bc))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
