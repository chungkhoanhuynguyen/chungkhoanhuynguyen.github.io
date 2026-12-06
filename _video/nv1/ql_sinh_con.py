# -*- coding: utf-8 -*-
# NV1 6/12/2026 06:01 – VIDEO DÀI kênh chính "Việt Nam 1,93 con, Hàn Quốc 0,8: hỗ trợ sinh con bù nổi?" (đăng 14/12/2026 07:00)
# Chủ đề: vĩ mô chạm túi tiền + so Việt Nam với nước khác – mức sinh thấp, chính sách hỗ trợ sinh con đã hiệu lực/đã thông qua, chi phí nuôi con thứ hai.
# Nguồn (mở trang gốc 6/12/2026, chi tiết trong MT):
#   VnExpress 21/11/2026 (Cục Thống kê): TFR điều tra 1/4/2025 = 1,93 (2024: 1,91); TFR từ đăng ký khai sinh 2025 = 1,66 (2024: 1,84), có thể thấp hơn thực tế; mức thay thế 2,1.
#   CafeF 2/12/2026: TFR đăng ký khai sinh 1,66; Luật Dân số 113/2025/QH15 hiệu lực 1/7/2026; Hà Nội 4 triệu từ 1/1/2027.
#   VietnamPlus 29/10/2026: HĐND Hà Nội thông qua 28/10 – phụ nữ cư trú Hà Nội sinh đủ hai con trước 35 tuổi được 4 triệu, dự kiến hiệu lực 1/1/2027; chỉ nhận mức cao nhất, không nhận đồng thời nhiều khoản cho cùng một lần sinh.
#   Báo Văn hóa 22/6/2026: Luật Dân số hiệu lực 1/7/2026 – nữ sinh con thứ hai nghỉ thai sản 7 tháng; nam nghỉ 10 ngày làm việc; NĐ 168/2026/NĐ-CP: hỗ trợ 2 triệu/trường hợp (ngân sách địa phương).
#   LSVN 20/8/2026: trợ cấp một lần = 2 lần lương cơ sở tháng sinh; tiền thai sản = bình quân tiền lương đóng BHXH 6 tháng x số tháng nghỉ; con thứ hai 7 tháng (sinh từ 1/7/2026).
#   VnEconomy 19/5/2026: NĐ 161/2026/NĐ-CP – lương cơ sở 2.530.000 đồng/tháng từ 1/7/2026.
#   VietnamPlus 3/6/2025: UBTVQH sửa Điều 10 Pháp lệnh Dân số, bỏ quy định mỗi cặp vợ chồng sinh một hoặc hai con.
#   VnExpress 14/11/2025: Hà Nội – học sinh công lập (gồm mầm non) được miễn học phí từ năm học 2025-2026; trẻ mầm non tư thục được hỗ trợ 217.000 đồng/tháng (trừ trẻ 5 tuổi 155.000).
#   Thương hiệu và Công luận 1/10/2026 (Sở GD&ĐT Hà Nội): gần 143.000 trẻ học mầm non ngoài công lập, khoảng 31%.
#   Japan Times 28/2/2024 (cơ quan thống kê Hàn Quốc): TFR 2023 = 0,72 (2022: 0,78).
#   Korea Times 26/8/2026 (Bộ Dữ liệu và Thống kê Hàn Quốc): TFR 2025 = 0,8, tăng 0,05.
#   Tuổi Trẻ News 3/6/2026 (Bộ Y tế Nhật, theo Jiji): TFR 2025 = 1,14, thấp kỷ lục.
#   Nhân Dân 5/9/2026: Thái Lan mức sinh khoảng 1 con; 2025 khoảng 416.500 trẻ sinh, 559.684 người mất, năm thứ 5 liên tiếp tử nhiều hơn sinh.
#   Lần trước – Diễn đàn Kinh tế Thế giới (WEF) 3/4/2023: Hàn Quốc chi tới khoảng 200 tỷ USD trong 16 năm; TFR 2022 = 0,78 (2021: 0,81); kế hoạch trả cha mẹ con dưới 1 tuổi 1 triệu won/tháng từ 2024.
#   VietNamNet 16/3/2023 (theo Dân trí): một bà mẹ Hà Nội kể năm đầu nuôi con khoảng 150 triệu (sữa khoảng 650 nghìn/hộp, 2–3 hộp/tháng; bỉm khoảng 350 nghìn/bịch) – chuyện một gia đình, không phải bình quân.
# Em tự tính: 2 x 2,53 = 5,06 triệu; 4 + 5,06 = 9,06 triệu (khoảng 9 triệu); 2,5 + 4 = 6,5 triệu/tháng; 9,06 / 6,5 = 1,39 tháng (chưa tới 1 tháng rưỡi);
#   6,5 / 12 = 54% (hơn một nửa lương giả định của Trâm); 7 x 12 = 84 triệu; 200 / 16 = 12,5 tỷ USD/năm.
# Trâm, Duy, bà nội là nhân vật hư cấu; lương 12 triệu, sữa bỉm 2,5 triệu, gửi trẻ 4 triệu/tháng là GIẢ ĐỊNH (giấy ghi "VÍ DỤ GIẢ ĐỊNH").
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261206_0601'
KEY = 'CH1412SC'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

TRAM_LO = ('trang', 'noi', 'worried'); TRAM_VUI = ('trang', 'noi', 'smile'); TRAM_NHE = ('trang', 'noi', 'relief')
DUY_LO = ('hung', 'noi', 'worried'); DUY_VUI = ('hung', 'noi', 'smile'); DUY_NHE = ('hung', 'noi', 'relief')
HUY = ('huy', 'chitay', 'smile')

S = [
 dict(k='noti', ch='Mở đầu', cap=('HÀ NỘI CHỐT HỖ TRỢ 4 TRIỆU', 'SINH ĐỦ 2 CON TRƯỚC 35 TUỔI'), cols=CC, noti=dict(gio='21:40', ngay='Thứ Tư 2/12', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 2/12/2026', 'Mức sinh giảm sâu; Hà Nội hỗ trợ 4 triệu đồng cho phụ nữ sinh đủ hai con trước 35 tuổi, từ 1/1/2027', V_),
        ('Zalo', 'Duy', 'Vợ ơi, có tiền thưởng sinh con thứ hai rồi này', G_)]),
      say=("Nuôi thêm một đứa con, theo anh chị, mỗi tháng nhà mình phải chi thêm bao nhiêu tiền? "
           "Tối thứ Tư, chị Trâm đọc tin Hà Nội chốt hỗ trợ bốn triệu đồng cho phụ nữ sinh đủ hai con trước ba mươi lăm tuổi. "
           "Chồng chị nhắn ngay: vợ ơi, có tiền thưởng sinh con rồi này.")),
 dict(k='bars', short=True, anh=HN, cap=('VIỆT NAM 1,93 CON', 'HÀN QUỐC 0,8 DÙ CHI RẤT NHIỀU'), cols=CR,
      top='TỔNG TỶ SUẤT SINH, CON MỖI PHỤ NỮ · VN: ĐIỀU TRA 1/4/2025 · NHẬT, HÀN: KHAI SINH 2025',
      bars=[('Việt Nam', 1.93, G_, '1,93'), ('Nhật Bản', 1.14, V_, '1,14'), ('Hàn Quốc', 0.8, R_, '0,8')],
      say=("Tổng tỷ suất sinh là số con bình quân một phụ nữ sinh trong đời. Theo điều tra tháng tư năm hai nghìn không trăm hai mươi lăm, phụ nữ Việt Nam sinh khoảng một phẩy chín con. "
           "Năm hai nghìn không trăm hai mươi lăm, Hàn Quốc chỉ không phẩy tám, dù đã chi rất nhiều tiền cho chuyện sinh con. "
           "Vậy vài triệu đồng hỗ trợ ở Hà Nội có bù nổi? Cuối phim em gửi anh chị một phép thử năm phút.")),
 D3('pk', TRAM_LO, DUY_VUI, 'TỐI THỨ TƯ · PHÒNG KHÁCH, HÀ ĐÔNG', ('BÉ LỚN 3 TUỔI', 'TÍNH CÓ THÊM BÉ THỨ HAI'),
    ("Em, Huy Nguyễn, kể chuyện nhà chị Trâm. Nhân vật hư cấu, số liệu thật. Trâm ba mươi mốt tuổi, làm kế toán ở Hà Đông, Hà Nội. "
     "Chồng chị, anh Duy, là nhân viên kinh doanh. Hai vợ chồng có một bé ba tuổi và đang tính chuyện có thêm con thứ hai.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Phép cộng trên giấy của Duy', V_), ('2. Dòng trừ trên phiếu lương', V_), ('3. Câu hứa của bà nội', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, phép cộng anh Duy viết trên giấy nháp. "
           "Hai, dòng trừ tiền trên phiếu lương Trâm. Ba, câu bà nội hứa qua điện thoại.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Phép cộng của anh Duy', cap=('DUY CỘNG: 2 TRIỆU + 4 TRIỆU', 'RA 6 TRIỆU TIỀN THƯỞNG'), cols=CC, moc=True, giay=dict(
        tieu_de='GIẤY NHÁP CỦA DUY', so='Viết tối thứ Tư 2/12', dau='NHÁP', dieu=[
        ('Nhà nước hỗ trợ', '2 TRIỆU'), ('Hà Nội hỗ trợ', '4 TRIỆU'), ('Cộng (Duy tính)', '6 TRIỆU'), ('Ghi chú của Duy', 'SINH NĂM SAU LÀ ĂN CHẮC')]),
      say=("Duy nhớ đã đọc Nhà nước hỗ trợ hai triệu đồng, giờ Hà Nội thêm bốn triệu. "
           "Anh cộng thành sáu triệu, gạch chân hai lần, viết bên cạnh: sinh năm sau là ăn chắc.")),
 D3('pk', TRAM_LO, DUY_VUI, 'PHÒNG KHÁCH · TRÂM HỎI LẠI', ('"SÁU TRIỆU NUÔI ĐƯỢC', 'MẤY THÁNG HẢ ANH?"'),
    ("Trâm cười, nhưng không gật. Chị làm kế toán nên quen hỏi câu thứ hai: sáu triệu thì nuôi được mấy tháng hả anh? "
     "Duy bảo thì cũng là lộc. Trâm không cãi."), nguoc=True),
 dict(k='giay', cap=('CHÍNH SÁCH ĐÃ CÓ', 'PHÂN BIỆT ĐÃ VÀ SẮP HIỆU LỰC'), cols=CC, moc=True, giay=dict(
        tieu_de='HỖ TRỢ SINH CON: ĐÃ CÓ VĂN BẢN', so='VietnamPlus 3/6/2025, 29/10/2026 · Báo Văn hóa 22/6/2026', dau='TIN THẬT', dieu=[
        ('Bỏ giới hạn 1 hoặc 2 con', 'TỪ 3/6/2025'), ('Nghỉ thai sản con thứ hai', '7 THÁNG, TỪ 1/7/2026'), ('Chồng nghỉ khi vợ sinh con thứ hai', '10 NGÀY LÀM VIỆC'), ('Hà Nội hỗ trợ 4 triệu', 'DỰ KIẾN TỪ 1/1/2027')]),
      say=("Em tách rõ cái đã hiệu lực và cái mới thông qua. Từ tháng sáu năm hai nghìn không trăm hai mươi lăm, quy định chỉ sinh một hoặc hai con đã được bỏ. "
           "Từ ngày một tháng bảy năm nay, Luật Dân số có hiệu lực: sinh con thứ hai, mẹ nghỉ thai sản bảy tháng, chồng nghỉ mười ngày làm việc. "
           "Còn mức bốn triệu của Hà Nội đã được thông qua, dự kiến áp dụng từ đầu năm sau.")),
 dict(k='noti', cap=('MỨC SINH 1,93 HAY 1,66?', 'HAI CÁCH ĐẾM KHÁC NHAU'), cols=CC, moc=True, noti=dict(gio='22:10', ngay='Thứ Tư 2/12', items=[
        ('Tin tức', 'Tóm tắt theo VnExpress · 21/11/2026', 'Điều tra 1/4/2025 của Cục Thống kê: mức sinh 1,93 con/phụ nữ', G_),
        ('Tin tức', 'Tóm tắt theo VnExpress · 21/11/2026', 'Tính từ đăng ký khai sinh năm 2025: 1,66, có thể thấp hơn thực tế', R_)]),
      say=("Theo điều tra của Cục Thống kê, mức sinh khoảng một phẩy chín. "
           "Tính từ giấy khai sinh đã đăng ký thì gần một phẩy bảy, nhưng dữ liệu đăng ký chưa đủ nên có thể thấp hơn thực tế. "
           "Cả hai đều dưới hai phẩy một, mức để dân số giữ nguyên lâu dài.")),
 D3('cf', ('cuong', 'noi', 'smile'), DUY_LO, 'SÁNG THỨ NĂM · QUÁN CÀ PHÊ', ('"NUÔI MỘT ĐỨA ĐÃ HẾT LƯƠNG', 'HAI ĐỨA THÌ TÍNH SAO?"'),
    ("Sáng thứ Năm, Duy khoe chuyện sáu triệu với anh Cường, đồng nghiệp. "
     "Cường có hai con, chỉ cười: nuôi hai đứa thì phải tính đủ ba năm đầu, chứ đừng tính ba tháng.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Nuôi thêm một đứa tốn bao nhiêu?', cap=('MỘT NHÀ Ở HÀ NỘI KỂ', 'NĂM ĐẦU HẾT KHOẢNG 150 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='NĂM ĐẦU NUÔI CON CỦA MỘT GIA ĐÌNH HÀ NỘI', so='VietNamNet 16/3/2023, theo Dân trí · chuyện một nhà', dau='NĂM 2023', dieu=[
        ('Sữa công thức', 'KHOẢNG 650 NGHÌN MỘT HỘP'), ('Bỉm', 'KHOẢNG 350 NGHÌN MỘT BỊCH'), ('Có thuê giúp việc', '6,5 TRIỆU MỖI THÁNG'), ('Cả năm đầu', 'KHOẢNG 150 TRIỆU')]),
      say=("Năm hai nghìn không trăm hai mươi ba, một bà mẹ ở Hà Nội kể trên báo: năm đầu nuôi con hết khoảng một trăm năm mươi triệu đồng, có cả tiền thuê giúp việc. "
           "Đó là chuyện một gia đình, không phải mức chung.")),
 dict(k='giay', cap=('TRÂM TÍNH CHO NHÀ MÌNH', 'KHOẢNG 6,5 TRIỆU MỖI THÁNG'), cols=CR, moc=True, giay=dict(
        tieu_de='BẢNG TÍNH CỦA TRÂM (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · khi Trâm đi làm lại', dau='VÍ DỤ', dieu=[
        ('Sữa, bỉm, khám cho bé thứ hai', '2,5 TRIỆU MỖI THÁNG'), ('Gửi nhóm trẻ tư thục', '4 TRIỆU MỖI THÁNG'), ('Cộng (em tự tính)', '6,5 TRIỆU MỖI THÁNG'), ('Lương Trâm (giả định)', '12 TRIỆU MỖI THÁNG')]),
      say=("Em giả định bảng tính của Trâm: sữa, bỉm, khám bệnh cho bé thứ hai khoảng hai triệu rưỡi mỗi tháng. "
           "Khi Trâm đi làm lại, gửi nhóm trẻ tư thục khoảng bốn triệu mỗi tháng. Cộng lại sáu triệu rưỡi, hơn một nửa mức lương giả định mười hai triệu mỗi tháng của chị.")),
 D3('pk', TRAM_LO, DUY_LO, 'TỐI THỨ NĂM · PHÒNG KHÁCH', ('6 TRIỆU CỦA DUY', 'CHƯA TỚI MỘT THÁNG CHI'),
    ("Trâm đặt tờ giấy nháp của Duy cạnh bảng tính của mình. Sáu triệu, nếu đúng là sáu triệu, còn chưa đủ một tháng chi cho bé thứ hai khi chị đi làm lại. "
     "Duy im một lúc rồi hỏi: vậy người ta sinh con thứ hai bằng cách nào?"), nguoc=True),
 dict(k='call', cap=('"CỨ SINH ĐI', 'MẸ LÊN TRÔNG CHO"'), cols=CC, moc=True, call=dict(ten='Bà nội (mẹ Duy)', phu='Đang gọi', mau=V_, loi=[
        'Cứ sinh đi các con', 'Mẹ lên trông cho', 'Sau Tết mẹ lên được']),
      say=("Đúng lúc ấy bà nội ở quê gọi lên. Nghe con trai kể, bà nói ngay: cứ sinh đi các con, mẹ lên trông cho. "
           "Trâm ghi câu ấy vào cuối bảng tính.")),
 dict(k='noti', cap=('THÁI LAN: KHOẢNG 1 CON', 'NGƯỜI MẤT NHIỀU HƠN TRẺ SINH'), cols=CR, moc=True, noti=dict(gio='22:40', ngay='Thứ Năm 3/12', items=[
        ('Tin tức', 'Tóm tắt theo Nhân Dân · 5/9/2026', 'Thái Lan năm 2025: khoảng 416.500 trẻ chào đời, 559.684 người qua đời', R_),
        ('Tin tức', 'Tóm tắt theo Nhân Dân · 5/9/2026', 'Năm thứ 5 liên tiếp số người mất nhiều hơn số trẻ sinh', V_)]),
      say=("Ở Thái Lan, mức sinh đã xuống khoảng một con mỗi phụ nữ. Năm ngoái, số người qua đời ở nước này nhiều hơn số trẻ chào đời, năm thứ năm liên tiếp.")),
 # ---- Chương 3: Lần trước
 dict(k='giay', ch='Chương 3 – Lần trước: Hàn Quốc chi nhiều, mức sinh từng xuống đáy', cap=('HÀN QUỐC: KHOẢNG 200 TỶ USD', 'TRONG 16 NĂM'), cols=CR, moc=True, giay=dict(
        tieu_de='HÀN QUỐC VÀ TIỀN KHUYẾN SINH', so='WEF 3/4/2023 · Japan Times 28/2/2024 · Korea Times 26/8/2026', dau='LẦN TRƯỚC', dieu=[
        ('Đã chi trong 16 năm', 'KHOẢNG 200 TỶ USD'), ('Mức sinh năm 2023', '0,72, THẤP KỶ LỤC'), ('Mức sinh năm 2025', 'NHÍCH LÊN 0,8')]),
      say=("Giờ là lần trước, ở nước khác. Theo Diễn đàn Kinh tế Thế giới, trong mười sáu năm Hàn Quốc đã chi tới khoảng hai trăm tỷ đô la Mỹ để khuyến khích sinh con. "
           "Vậy mà năm hai nghìn không trăm hai mươi hai, mức sinh của họ chưa tới không phẩy tám. Sang năm hai nghìn không trăm hai mươi ba, con số còn xuống thấp hơn nữa. "
           "Hai năm gần đây mới nhích lên, năm ngoái đạt không phẩy tám.")),
 D3('pk', DUY_LO, TRAM_LO, 'TỐI THỨ SÁU · PHÒNG KHÁCH', ('CHI 16 NĂM', 'MỨC SINH MỚI NHÍCH LẠI'),
    ("Duy đọc đến đó thì gãi đầu: người ta chi nhiều thế mà mãi gần đây mới nhích lên, bốn triệu một lần thì thấm vào đâu. "
     "Trâm bảo đừng vội kết luận. Tiền không phải lý do duy nhất người ta sinh hay không sinh, nhưng nhà mình thì phải tính bằng tiền trước."), nguoc=True),
 dict(k='checklist', anh=HN, cap=('SO VỚI HÀN QUỐC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: mức sinh dưới 2,1', V_), ('Giống: Nhà nước chi tiền', V_), ('Khác: VN mới bỏ giới hạn số con', G_), ('Khác: VN hỗ trợ một lần', G_)],
      say=("Hai điểm giống: mức sinh đều dưới hai phẩy một, dù Hàn Quốc thấp hơn nhiều, và Nhà nước đều dùng tiền để khuyến khích sinh con. "
           "Hai điểm khác: Việt Nam mới bỏ giới hạn số con năm ngoái, còn Hàn Quốc đã khuyến sinh gần hai mươi năm. "
           "Và tiền hỗ trợ của Hà Nội trả một lần khi sinh, không trả hằng tháng như Hàn Quốc.")),
 # ---- Chương 4: cú lật
 dict(k='chat', ch='Chương 4 – Đọc kỹ chữ nhỏ', short=True, cap=('"CHỊ ĐỌC HẾT', 'CHỮ NHỎ CHƯA?"'), cols=CR, moc=True, chat=dict(ten='Chị Hà (phòng kế toán)', tv='Đang hoạt động', gio='12:15', mau=R_, msgs=[
        ('me', 'Chị ơi, hỗ trợ sinh con được cộng dồn không chị?'),
        ('Chị Hà', 'Em đọc kỹ chữ nhỏ cuối nghị quyết chưa?'),
        ('me', 'Dạ, để em đọc lại')]),
      say=("Trưa thứ Bảy, Trâm nhắn hỏi chị Hà ở phòng kế toán: hỗ trợ sinh con có được cộng dồn không? "
           "Chị Hà trả lời: em đọc kỹ chữ nhỏ cuối nghị quyết chưa?")),
 D3('pk', TRAM_LO, DUY_LO, 'TỐI THỨ BẢY · PHÒNG KHÁCH', ('PHIẾU LƯƠNG THÁNG 11', 'DÒNG DUY HAY CÀU NHÀU'),
    ("Tối thứ Bảy, Trâm in phiếu lương tháng mười một ra soát. "
     "Duy lại chỉ vào dòng trừ tiền quen thuộc, càu nhàu: tháng nào cũng mất khoản này, chẳng thấy được gì. Trâm không nói, chỉ khoanh tròn dòng ấy.")),
 # ---- Chương 5
 D3('vp', HUY, TRAM_LO, 'CHIỀU THỨ BA · VĂN PHÒNG', ('"SINH THÊM CON', 'NHÀ EM CÓ GÁNH NỔI KHÔNG?"'),
    ("Chiều thứ Ba, Trâm ghé văn phòng em, mang theo cả tờ giấy nháp, bảng tính và phiếu lương. "
     "Chị hỏi: sinh thêm một đứa, nhà em có gánh nổi không? Em bảo sinh hay không là chuyện của hai vợ chồng, em chỉ giúp ghép ba chi tiết."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, TRAM_LO, 'CHI TIẾT 1 · PHÉP CỘNG CỦA DUY', ('CHI TIẾT 1: MỨC CAO NHẤT', 'KHÔNG CỘNG 2 TRIỆU VỚI 4 TRIỆU'),
    ("Chi tiết một, phép cộng của Duy. Theo nghị quyết Hà Nội, giữa khoản bốn triệu và khoản hai triệu theo nghị định của Chính phủ, Trâm chỉ nhận mức cao nhất thôi. "
     "Nên Trâm có thể nhận bốn triệu, không phải sáu triệu, dự kiến từ ngày một tháng một năm sau. Còn tiền thai sản của bảo hiểm xã hội là khoản riêng."), nguoc=True),
 D3('vp', HUY, TRAM_NHE, 'CHI TIẾT 2 · DÒNG TRỪ TIỀN', ('CHI TIẾT 2: BẢO HIỂM XÃ HỘI', 'TRẢ TIỀN THAI SẢN'),
    ("Chi tiết hai, dòng trừ tiền Duy hay càu nhàu: đó là tiền đóng bảo hiểm xã hội. Nếu đóng đủ điều kiện, Trâm được nghỉ bảy tháng và nhận tiền thai sản bằng bình quân lương đóng bảo hiểm sáu tháng gần nhất. "
     "Với lương giả định mười hai triệu, em tính ra khoảng tám mươi tư triệu đồng trong bảy tháng. "
     "Thêm trợ cấp một lần khi sinh bằng hai lần lương cơ sở. Lương cơ sở là mức Nhà nước dùng để tính các khoản trợ cấp, hiện hai triệu năm trăm ba mươi nghìn đồng.")),
 D3('vp', HUY, TRAM_LO, 'CHI TIẾT 3 · CÂU HỨA CỦA BÀ NỘI', ('CHI TIẾT 3: AI TRÔNG BÉ', 'KHOẢN TỐN NHẤT LÀ GỬI TRẺ'),
    ("Chi tiết ba, câu bà nội hứa: sau Tết mẹ lên trông. Khoản lớn nhất trong bảng tính là bốn triệu gửi trẻ, và nó chỉ bắt đầu khi Trâm hết bảy tháng thai sản. "
     "Trường mầm non công lập được miễn học phí từ năm học trước. Nhưng ở Hà Nội, khoảng ba mươi mốt phần trăm trẻ vẫn học trường mầm non tư. "
     "Từ năm học khai giảng năm hai nghìn không trăm hai mươi lăm, Hà Nội đỡ khoảng hai trăm nghìn mỗi tháng cho trẻ học trường tư. "
     "Bà trông được bao lâu quyết định nhà Trâm có phải trả khoản ấy hay không. Bảng tính của Trâm vẫn để mức trường tư, để tính phương án tốn nhất."), nguoc=True),
 dict(k='giay', cap=('TIỀN MẶT MỘT LẦN: KHOẢNG 9 TRIỆU', 'BÙ CHƯA TỚI 1 THÁNG RƯỠI'), cols=CC, moc=True, giay=dict(
        tieu_de='GHÉP LẠI CHO NHÀ TRÂM (EM TỰ TÍNH)', so='Lương, chi phí là giả định · mức hỗ trợ theo văn bản', dau='EM TÍNH', dieu=[
        ('Hà Nội hỗ trợ (mức cao nhất)', '4 TRIỆU'), ('Trợ cấp một lần (2 x 2,53 triệu)', '5,06 TRIỆU'), ('Cộng tiền mặt một lần', 'KHOẢNG 9 TRIỆU'), ('Chi khi đi làm lại (giả định)', '6,5 TRIỆU MỖI THÁNG')]),
      say=("Ghép lại, tiền mặt một lần nhà Trâm có thể nhận khoảng chín triệu đồng, chỉ bù được chưa tới một tháng rưỡi chi phí khi chị đi làm lại. "
           "Điều này nghĩa là gì với túi tiền anh chị? Khoản đỡ lớn nhất không phải tiền thưởng, mà là bảy tháng thu nhập giữ được nhờ bảo hiểm xã hội. "
           "Còn khoản phải tự lo lâu nhất là người trông con.")),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'TÍNH ĐỦ 3 NĂM ĐẦU'), cols=CC, moc=True,
      items=[('Hỗ trợ không cộng dồn', V_), ('Bảo hiểm xã hội: 7 tháng có tiền', V_), ('Người trông con: khoản lâu nhất', V_)],
      say=("Câu hỏi đúng không phải là sinh con được thưởng bao nhiêu, mà là ba năm đầu ai trông bé, và nhà mình có đủ thu nhập để chi suốt quãng ấy không.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà Trâm', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ TRÂM'), cols=CC, moc=True,
      cards=[('ĐƯỜNG 1', 'Sinh khi bà trông được', 'Hỏi rõ bà ở được bao lâu'), ('ĐƯỜNG 2', 'Để dành trước 1 năm', 'Đủ tiền gửi trẻ vài tháng'), ('ĐƯỜNG 3', 'Dừng ở một con', 'Cũng là lựa chọn đáng quý')],
      say=("Nhà Trâm có ba con đường. Một, hỏi rõ bà nội trông được bao lâu rồi mới quyết. "
           "Hai, để dành thêm một năm, đủ tiền gửi trẻ vài tháng đầu rồi mới sinh. "
           "Ba, dừng ở một con, dồn sức cho bé lớn. Đó cũng là lựa chọn trọn vẹn, không ai có quyền phán xét.")),
 dict(k='call', cap=('"MẸ Ở ĐƯỢC HẾT NĂM ĐẦU', 'RỒI TÍNH TIẾP"'), cols=CC, moc=True, call=dict(ten='Bà nội (mẹ Duy)', phu='Đang gọi', mau=G_, loi=[
        'Mẹ ở được hết năm đầu', 'Ông ở nhà cũng cần người', 'Năm sau các con tính tiếp']),
      say=("Tối thứ Tư, Duy gọi hỏi kỹ mẹ. Bà nói thật: mẹ ở được hết năm đầu, ông ở quê cũng cần người, năm sau các con tính tiếp.")),
 dict(k='giay', cap=('BẢNG TÍNH MỚI', 'CÓ CỘT AI TRÔNG BÉ'), cols=CC, moc=True, giay=dict(
        tieu_de='BẢNG TÍNH MỚI CỦA NHÀ TRÂM (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính', dau='VÍ DỤ', dieu=[
        ('7 tháng đầu', 'TRÂM NGHỈ THAI SẢN'), ('Đến hết năm đầu', 'BÀ NỘI TRÔNG'), ('Năm thứ hai, thứ ba', 'GỬI TRẺ 4 TRIỆU MỖI THÁNG'), ('Để dành từ bây giờ', 'MỖI THÁNG MỘT ÍT')]),
      say=("Hai vợ chồng viết lại bảng tính, thêm cột ai trông bé. Bảy tháng đầu Trâm nghỉ thai sản, đến hết năm đầu có bà nội, sau đó mới phải gửi trẻ.")),
 D3('pk', DUY_VUI, TRAM_VUI, 'CHỦ NHẬT 13/12 · PHÒNG KHÁCH', ('CHƯA VỘI SINH', 'NHƯNG ĐÃ BIẾT CẦN BAO NHIÊU'),
    ("Chủ nhật, Duy gỡ tờ giấy nháp có chữ ăn chắc, gấp lại bỏ vào ngăn kéo. "
     "Hai vợ chồng chưa quyết sinh hay không, nhưng giờ cả hai cùng nhìn một bảng tính, chứ không còn mỗi người một con số.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'THÊM MỘT CON, NHÀ MÌNH Ở ĐÂU?'), cols=CC, moc=True,
      items=[('A. Dư hơn gấp đôi chi phí bé', G_), ('B. Dư vừa đủ, cần người trông', V_), ('C. Chưa đủ, chưa rõ ai trông', R_)],
      say=("Phép thử cho nhà mình. Anh chị ước chi phí một tháng cho một bé nhỏ theo giá nơi mình ở, gồm sữa, bỉm và gửi trẻ. "
           "Rồi so với số tiền còn dư mỗi tháng. A, phần dư hơn gấp đôi chi phí ấy. B, vừa đủ, nhưng cần ông bà trông giúp. "
           "C, chưa đủ và chưa rõ ai trông bé. Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KHI QUYẾT'), cols=CC, moc=True,
      items=[('Hướng dẫn nhận 4 triệu ở Hà Nội', V_), ('Điều kiện thai sản của bảo hiểm', V_), ('Số mức sinh mới của Cục Thống kê', V_)],
      say=("Ba điều nên theo dõi. Một, hướng dẫn thủ tục nhận bốn triệu ở Hà Nội. "
           "Hai, điều kiện hưởng thai sản của chính mình, hỏi phòng nhân sự trước khi mang thai. "
           "Ba, số mức sinh mới khi Cục Thống kê công bố kết quả điều tra tiếp theo.")),
 dict(k='chat', ch='Kết', cap=('"BẢNG TÍNH NÀY', 'ĐÁNG GIÁ HƠN 6 TRIỆU"'), cols=CC, moc=True, chat=dict(ten='Trâm', tv='Đang hoạt động', gio='21:05', mau=G_, msgs=[
        ('Trâm', 'Em cảm ơn anh, hai vợ chồng đã tính lại'),
        ('Trâm', 'Bảng tính này đáng giá hơn 6 triệu của Duy'),
        ('me', 'Quyết thế nào cũng là quyết định đúng của nhà mình')]),
      say=("Tối Chủ nhật, Trâm nhắn cho em: bảng tính này đáng giá hơn sáu triệu của Duy. "
           "Em trả lời: quyết thế nào cũng là quyết định của nhà chị, miễn hai người cùng nhìn một con số.")),
 dict(k='cards', anh=HCM, cap=('VĨ MÔ CHẠM TÚI TIỀN', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Chính sách, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin vĩ mô chạm túi tiền em cập nhật mỗi ngày trên web chứng khoán Huy Nguyễn chấm com. Muốn tính cho nhà mình, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'THÊM MỘT CON, NHÀ MÌNH Ở ĐÂU?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: nếu có thêm một con, nhà anh chị ở mức nào? A, phần dư hơn gấp đôi chi phí. B, vừa đủ nhưng cần người trông. Hay C, chưa đủ và chưa rõ ai trông?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Việt Nam 1,93 Con, Hàn Quốc 0,8: Hỗ Trợ Sinh Con Bù Nổi?'
MT = ("Năm 2025, mức sinh Việt Nam khoảng 1,93 con/phụ nữ (điều tra của Cục Thống kê), Hàn Quốc chỉ 0,8. Hà Nội vừa chốt hỗ trợ 4 triệu đồng cho phụ nữ sinh đủ hai con trước 35 tuổi. "
      "Chị Trâm, kế toán ở Hà Đông, và anh Duy, nhân viên kinh doanh, có một bé 3 tuổi và đang tính có thêm con thứ hai. Khoản hỗ trợ có bù nổi chi phí nuôi thêm một đứa trẻ? "
      "Ba chi tiết, một lần trước (Hàn Quốc) và một phép thử 5 phút. Chọn sinh thêm hay dừng ở một con đều là lựa chọn đáng tôn trọng. "
      "Trâm, Duy, bà nội, anh Cường, chị Hà là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• VnExpress 21/11/2026 (Cục Thống kê): Điều tra biến động dân số 1/4/2025 – tổng tỷ suất sinh 1,93 con/phụ nữ (2024: 1,91); tính từ đăng ký khai sinh năm 2025 là 1,66 (2024: 1,84), dữ liệu đăng ký chưa đầy đủ nên có thể thấp hơn thực tế; mức sinh thay thế 2,1\n"
      "• CafeF 2/12/2026: Luật Dân số số 113/2025/QH15 hiệu lực 1/7/2026; Hà Nội hỗ trợ 4 triệu đồng cho phụ nữ sinh đủ hai con trước 35 tuổi từ 1/1/2027; TP.HCM hỗ trợ 3–5 triệu đồng\n"
      "• VietnamPlus 29/10/2026: HĐND Hà Nội thông qua nghị quyết ngày 28/10 – phụ nữ cư trú tại Hà Nội sinh đủ hai con trước 35 tuổi được hỗ trợ 4 triệu đồng/người, dự kiến hiệu lực 1/1/2027; người thụ hưởng chỉ nhận mức hỗ trợ cao nhất, không nhận đồng thời nhiều khoản hỗ trợ cho cùng một lần sinh (em hiểu: 4 triệu Hà Nội không cộng với 2 triệu theo NĐ 168; trợ cấp thai sản BHXH là chế độ riêng)\n"
      "• Báo Văn hóa 22/6/2026: Luật Dân số hiệu lực 1/7/2026 – lao động nữ sinh con thứ hai nghỉ thai sản 7 tháng; lao động nam có vợ sinh con thứ hai nghỉ 10 ngày làm việc; Nghị định 168/2026/NĐ-CP hỗ trợ 2 triệu đồng/trường hợp (gồm phụ nữ sinh đủ hai con trước 35 tuổi)\n"
      "• Luật sư Việt Nam (lsvn.vn) 20/8/2026: trợ cấp một lần khi sinh bằng 2 lần lương cơ sở tại tháng sinh; tiền thai sản tính theo bình quân tiền lương đóng BHXH 6 tháng liền kề x số tháng nghỉ; con thứ hai (sinh từ 1/7/2026) nghỉ 7 tháng\n"
      "• VnEconomy 19/5/2026: Nghị định 161/2026/NĐ-CP – lương cơ sở 2.530.000 đồng/tháng từ 1/7/2026\n"
      "• VietnamPlus 3/6/2025: Ủy ban Thường vụ Quốc hội sửa Điều 10 Pháp lệnh Dân số, bỏ quy định mỗi cặp vợ chồng sinh một hoặc hai con\n"
      "• VnExpress 14/11/2025: Hà Nội – học sinh công lập được miễn học phí từ năm học 2025-2026; trẻ mầm non tư thục được hỗ trợ 155.000–217.000 đồng/tháng\n"
      "• Thương hiệu và Công luận 1/10/2026 (Sở GD&ĐT Hà Nội): gần 143.000 trẻ học mầm non ngoài công lập năm học 2026-2027, khoảng 31%\n"
      "• VietNamNet 16/3/2023 (theo Dân trí): một bà mẹ ở Hà Nội kể năm đầu nuôi con khoảng 150 triệu đồng (sữa khoảng 650 nghìn/hộp, bỉm khoảng 350 nghìn/bịch, giúp việc 6,5 triệu/tháng) – chuyện một gia đình, không phải bình quân\n"
      "• Nhân Dân 5/9/2026: Thái Lan mức sinh khoảng 1 con/phụ nữ; năm 2025 khoảng 416.500 trẻ chào đời, 559.684 người qua đời, năm thứ 5 liên tiếp\n"
      "• Tuổi Trẻ News 3/6/2026 (Bộ Y tế Nhật Bản, theo Jiji): tổng tỷ suất sinh năm 2025 là 1,14, thấp kỷ lục\n"
      "• Japan Times 28/2/2024 (cơ quan thống kê quốc gia Hàn Quốc): tổng tỷ suất sinh 2023 là 0,72, giảm từ 0,78 năm 2022\n"
      "• Korea Times 26/8/2026 (Bộ Dữ liệu và Thống kê Hàn Quốc): tổng tỷ suất sinh năm 2025 là 0,8, tăng 0,05\n"
      "• Lần trước – Diễn đàn Kinh tế Thế giới 3/4/2023: Hàn Quốc chi tới khoảng 200 tỷ USD trong 16 năm; tổng tỷ suất sinh 2022 là 0,78 (2021: 0,81); kế hoạch trả cha mẹ có con dưới 1 tuổi 1 triệu won/tháng từ 2024\n"
      "• Em tự tính: 200 tỷ USD ÷ 16 năm ≈ 12,5 tỷ USD/năm; trợ cấp một lần 2 x 2,53 triệu = 5,06 triệu; 4 + 5,06 ≈ 9 triệu; 9,06 ÷ 6,5 ≈ 1,4 tháng. "
      "Ví dụ giả định nhà Trâm: lương đóng BHXH 12 triệu/tháng → 7 tháng thai sản ≈ 84 triệu; sữa, bỉm, khám 2,5 triệu/tháng; gửi nhóm trẻ tư thục 4 triệu/tháng; cộng 6,5 triệu/tháng (hơn một nửa lương giả định). "
      "Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Chính sách, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính chi phí cho nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-14', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Đề dùng được tới trước khi Hà Nội áp dụng hỗ trợ 1/1/2027; sau đó sửa "dự kiến" thành "đã áp dụng"',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['mức sinh Việt Nam', 'hỗ trợ sinh con', 'sinh đủ hai con trước 35 tuổi', 'Hà Nội hỗ trợ 4 triệu', 'Luật Dân số 2025', 'nghỉ thai sản 7 tháng', 'Hàn Quốc mức sinh', 'chi phí nuôi con', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['1,93 VỚI 0,8', 'CÒN NHÀ MÌNH?'], badge='MỨC SINH NĂM 2025', bia_anh=HN,
    bia_hook_b=['TIỀN SINH CON', 'BÙ NỔI KHÔNG?'], badge_b='SỮA, BỈM, GỬI TRẺ',
    bia_hook_c=['CON THỨ HAI', 'TÍNH SAO ĐÂY?'], badge_c='CHUYỆN NHÀ HÀ ĐÔNG',
    reel_hook='VIỆT NAM 1,93 CON, HÀN QUỐC 0,8|HỖ TRỢ SINH CON BÙ NỔI???',
    fb_post=("Năm 2025, mức sinh Việt Nam khoảng 1,93 con/phụ nữ, Hàn Quốc 0,8 (Cục Thống kê; cơ quan thống kê Hàn Quốc).\n"
             "👉 Hà Nội đã thông qua hỗ trợ 4 triệu đồng cho phụ nữ sinh đủ hai con trước 35 tuổi, dự kiến từ 1/1/2027\n👉 Hàn Quốc chi khoảng 200 tỷ USD trong 16 năm, mức sinh xuống 0,72 năm 2023 rồi mới nhích lên 0,8\n"
             "Nuôi thêm một đứa trẻ, khoản hỗ trợ có bù nổi?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: MỨC SINH VIỆT NAM 1,93, HÀN QUỐC 0,8 – HỖ TRỢ SINH CON BÙ NỔI? (NV1 6/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
