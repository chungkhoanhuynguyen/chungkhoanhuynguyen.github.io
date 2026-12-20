# -*- coding: utf-8 -*-
# KHO DỰ PHÒNG 21/12/2026 – VIDEO DÀI kênh chính "Bài học tiền bạc": MỸ 1979–1983, CÚ SỐC LÃI SUẤT THỜI CHỦ TỊCH FED PAUL VOLCKER (KEY DP2112VK, lô 20261221_dp05, không hẹn giờ)
# Nguồn (đã mở trang gốc 20/12/2026; KIỂM NĂM từng số):
#  - Freddie Mac, Primary Mortgage Market Survey, tệp PMMS_history.csv (freddiemac.com/pmms/docs/PMMS_history.csv, mở 20/12/2026):
#    lãi vay mua nhà 30 năm cố định bình quân: tuần 5/1/1979 = 10,38%; cao nhất cả chuỗi tuần 9/10/1981 = 18,63%; tuần 2/12/1983 = 13,41%; thấp nhất năm 1983 = 12,55% (20/5/1983).
#    FRED (St. Louis Fed) chuỗi MORTGAGE30US ghi nguồn là Freddie Mac PMMS, tuần, %, không điều chỉnh mùa vụ.
#  - Cục Thống kê Lao động Mỹ (BLS), Beyond the Numbers tập 11 số 7 (10/2022) "Exploring price increases in 2021 and previous periods of inflation":
#    CPI toàn bộ tăng 14,8% so cùng kỳ (đỉnh, tháng 3/1980); năm 1983 CPI toàn bộ tăng 3,8% (biểu đồ 1, số năm).
#    BLS TED 18/4/2022: bảng số liệu biểu đồ ghi Mar 1980 = 14,8 (tăng 12 tháng).
#  - Federal Reserve History, "Volcker's Announcement of Anti-Inflation Measures" (viết tính đến 22/11/2013): công bố tối 6/10/1979;
#    "the federal funds rate reached a record high of 20 percent in late 1980"; lạm phát xuống 6,1% đầu 1982, 3,7% năm sau; thất nghiệp đỉnh 10,8% cuối 1982.
#  - Cục Thống kê (NSO), Thông cáo báo chí giá năm 2025, ngày 5/1/2026: CPI bình quân năm 2025 tăng 3,31% so với năm 2024.
# Em tự tính: lãi thực = lãi danh nghĩa – lạm phát; sổ lãi 5,5% (giả định) – 14,8 = âm 9,3 điểm; vay 13,41 – 3,8 ≈ 9,6 điểm (12/1983 so lạm phát năm 1983);
#   18,63 / 10,38 ≈ 1,8 lần; khoản vay 2 tỷ (giả định) 25 năm trả đều: 6% ≈ 12,89 tr/tháng; sau năm 1 dư nợ ≈ 1.964 tr, 24 năm còn lại:
#   9,5% ≈ 17,34 tr; 12,5% ≈ 21,55 tr; thu nhập hai vợ chồng 35 tr (giả định): 21,55/35 ≈ 62%.
# Khoa, Mai, chú Tám là nhân vật kể chuyện; khoản vay, lãi ưu đãi 6%, biên độ 3,5%, lãi tham chiếu 6%, sổ 5,5%, thu nhập 35 triệu là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261221_dp05'
KEY = 'DP2112VK'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
US = 'ov:suburban houses row United States||American suburb houses'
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

KHOA = 'cuong'; MAI = 'linh'; TAM = 'lam'
S = [
 dict(k='noti', ch='Mở đầu', cap=('LÃI ƯU ĐÃI NĂM ĐẦU 6%', 'MAI SĂN SALE ĐÃ CHỐT CĂN HỘ'), cols=CR, noti=dict(gio='21:40', ngay='Tối thứ Bảy', items=[
        ('Ngân hàng', 'Tư vấn vay', '"Lãi ưu đãi 6% năm đầu, ký trong tháng"', V_),
        ('Chú Tám Cali', 'Tin nhắn', '"Cà phê sáng mai. Mang hợp đồng theo."', R_)]),
      say=("Nếu tiền trả góp căn nhà của anh chị tự dưng tăng thêm một nửa, nhà mình gánh nổi không? "
           "Tối thứ Bảy ở Sài Gòn, Mai, ba mươi hai tuổi, được cả nhà gọi là Mai Săn Sale, khoe tin nhắn ngân hàng: lãi ưu đãi năm đầu sáu phần trăm. "
           "Cùng lúc, chú Tám Cali nhắn: sáng mai cà phê, mang hợp đồng theo.")),
 D3('cf', (TAM, 'noi', 'worried'), (MAI, 'dienthoai', 'smile'), 'SÁNG CHỦ NHẬT · QUÁN CÀ PHÊ VỈA HÈ', ('"CHÚ TỪNG THẤY LÃI VAY NHÀ', 'GẦN GẤP ĐÔI TRONG BA NĂM"'),
    ("Sáng Chủ nhật, quán cà phê vỉa hè. Mai hỏi: chú Tám ơi, sáu phần trăm là rẻ chứ chú? "
     "Chú Tám rút trong ví ra một mẩu báo cũ đã ngả vàng: con ơi, chú từng thấy lãi vay mua nhà gần gấp đôi chỉ trong chưa đầy ba năm.")),
 dict(k='bignum', short=True, anh=US, cap=('MỸ, THÁNG 10/1981', 'LÃI VAY MUA NHÀ 30 NĂM'), cols=CR,
      value=18.63, fmt='{:.2f}', unit='%', top='LÃI VAY MUA NHÀ 30 NĂM CỐ ĐỊNH BÌNH QUÂN · TUẦN 9/10/1981 · CAO NHẤT TỪ 1971',
      sub='Freddie Mac PMMS (chuỗi MORTGAGE30US trên FRED) · Tuần 5/1/1979 là 10,38%', col=R_,
      say=("Và đây là con số trên mẩu báo. Tuần mùng chín tháng Mười năm một nghìn chín trăm tám mươi mốt, lãi vay mua nhà ba mươi năm ở Mỹ lên khoảng mười tám phẩy sáu phần trăm. "
           "Đầu năm một nghìn chín trăm bảy mươi chín, nó mới khoảng mười phẩy bốn. Chuyện của Mai có giống thế không, phải xem ba thứ trên bàn.")),
 dict(k='checklist', anh=HCM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Mẩu báo cũ trong ví chú Tám', V_), ('2. Dòng chữ nhỏ trang 4 hợp đồng', V_), ('3. Cuốn sổ tiết kiệm năm 1980', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, mẩu báo cũ chú Tám giữ trong ví hơn bốn mươi năm. "
           "Hai, một dòng chữ nhỏ ở trang bốn bản hợp đồng vay của Mai. Ba, cuốn sổ tiết kiệm chú Tám mở năm một nghìn chín trăm tám mươi.")),
 # ---- Chương 1
 D3('cf', (KHOA, 'noi', 'smile'), (TAM, 'noi', 'worried'), 'SÁNG CHỦ NHẬT · QUÁN CÀ PHÊ VỈA HÈ', ('"KHOA MÁY TÍNH ĐÃ TÍNH', 'TRẢ MƯỜI HAI TRIỆU CHÍN"'),
    ("Khoa, chồng Mai, bạn bè gọi là Khoa Máy Tính, bấm điện thoại: chú ơi, vay hai tỷ, hai mươi lăm năm, mỗi tháng trả khoảng mười hai triệu chín trăm nghìn, con tính kỹ rồi. "
     "Chú Tám hỏi lại: con tính cho năm đầu, còn hai mươi bốn năm sau thì sao?"), ch='Chương 1 – Nước Mỹ những năm lãi cao'),
 D3('cf', (TAM, 'noi', 'worried'), (KHOA, 'noi', 'worried'), 'CHÚ TÁM KỂ · CALIFORNIA ĐẦU THẬP NIÊN 80', ('"MÙA XUÂN 1980, GIÁ CẢ', 'CHẠY NHANH HƠN LƯƠNG"'),
    ("Chú Tám kể. Năm một nghìn chín trăm tám mươi, chú làm thợ sửa xe ở California. "
     "Mùa xuân năm ấy, chủ tiệm than: tiền xăng, tiền chợ tháng nào cũng lên, lương thì đứng.")),
 dict(k='giay', cap=('THÁNG 3/1980: GIÁ TIÊU DÙNG', 'TĂNG 14,8% SO CÙNG KỲ'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ TIÊU DÙNG MỸ, THÁNG 3/1980', so='Cục Thống kê Lao động Mỹ (BLS), Beyond the Numbers 10/2022 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('CPI toàn bộ, so cùng kỳ năm trước', 'TĂNG 14,8%'), ('Mức này là', 'ĐỈNH CỦA ĐỢT LẠM PHÁT')]),
      say=("Theo Cục Thống kê Lao động Mỹ, tháng Ba năm một nghìn chín trăm tám mươi, giá tiêu dùng tăng mười bốn phẩy tám phần trăm so với cùng kỳ. "
           "Món hàng một trăm đô năm trước, giờ gần một trăm mười lăm đô.")),
 dict(k='giay', cap=('TỐI 6/10/1979: FED ĐỔI CÁCH', 'CHỐNG LẠM PHÁT'), cols=CR, moc=True, giay=dict(
        tieu_de='WASHINGTON, TỐI 6/10/1979', so='Federal Reserve History, Volcker\'s Announcement of Anti-Inflation Measures · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Chủ tịch Fed họp báo', 'TỐI 6/10/1979'), ('Lãi suất quỹ liên bang', 'KỶ LỤC 20%, CUỐI 1980')]),
      say=("Trước đó, tối mùng sáu tháng Mười năm một nghìn chín trăm bảy mươi chín, Chủ tịch Cục Dự trữ Liên bang Mỹ khi ấy là Paul Volcker tuyên bố đổi cách chống lạm phát. "
           "Theo trang lịch sử của Fed, lãi suất quỹ liên bang, tức lãi các ngân hàng cho nhau vay qua đêm, lên mức kỷ lục hai mươi phần trăm vào cuối năm một nghìn chín trăm tám mươi.")),
 D3('cf', (MAI, 'noi', 'worried'), (TAM, 'noi', 'worried'), 'SÁNG CHỦ NHẬT · QUÁN CÀ PHÊ VỈA HÈ', ('"ANH SÁU BẾN TRE MUA NHÀ', 'ĐÚNG LÚC LÃI ĐANG LÊN"'),
    ("Mai hỏi: thế người vay ở đó sao hả chú? "
     "Anh Sáu Bến Tre, thợ cùng tiệm với chú, mua căn nhà nhỏ đầu năm một nghìn chín trăm tám mươi mốt. Khoản vay của anh ấy tính lãi theo thị trường, cứ vài tháng lại xét lại.")),
 dict(k='bars', anh=US, cap=('LÃI VAY NHÀ 30 NĂM Ở MỸ', 'GẦN GẤP ĐÔI TRONG 3 NĂM'), cols=CR, moc=True,
      top='% MỖI NĂM · FREDDIE MAC PMMS · TUẦN ĐẦU THÁNG / TUẦN ĐỈNH · LẦN TRƯỚC',
      bars=[('1/1979', 10.38, V_, '10,38%'), ('12/1980', 14.43, R_, '14,43%'), ('10/1981', 18.63, R_, '18,63%')],
      say=("Theo khảo sát của Freddie Mac, lãi vay ba mươi năm đầu năm một nghìn chín trăm bảy mươi chín khoảng mười phẩy bốn phần trăm. "
           "Cuối năm một nghìn chín trăm tám mươi lên khoảng mười bốn phẩy bốn. Tháng Mười năm sau, khoảng mười tám phẩy sáu, cao nhất kể từ khi có khảo sát.")),
 D3('cf', (TAM, 'noi', 'worried'), (MAI, 'noi', 'worried'), 'SÁNG CHỦ NHẬT · QUÁN CÀ PHÊ VỈA HÈ', ('"ANH ẤY BÁN NHÀ', 'THẤP HƠN GIÁ MUA"'),
    ("Khoa hỏi: rồi anh Sáu trả nổi không chú? Chú Tám lắc đầu. Tiền trả mỗi tháng nuốt gần hết lương. "
     "Năm sau tiệm cắt bớt thợ, anh ấy mất việc. Anh Sáu phải bán nhà thấp hơn giá mua, dọn về ở ghép với chú.")),
 dict(k='giay', cap=('CUỐI 1982: THẤT NGHIỆP', 'LÊN ĐỈNH 10,8%'), cols=CR, moc=True, giay=dict(
        tieu_de='NƯỚC MỸ, CUỐI NĂM 1982', so='Federal Reserve History (viết tính đến 22/11/2013) · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Tỷ lệ thất nghiệp, đỉnh', '10,8%'), ('Lạm phát đầu năm 1982', 'CÒN 6,1%')]),
      say=("Theo trang lịch sử của Fed, cuối năm một nghìn chín trăm tám mươi hai, tỷ lệ thất nghiệp ở Mỹ lên đỉnh mười phẩy tám phần trăm. "
           "Lạm phát đã hạ, đầu năm ấy còn sáu phẩy một phần trăm, nhưng cái giá là nhiều người mất việc.")),
 # ---- Chương 2
 D3('nh', (KHOA, 'noi', 'smile'), (MAI, 'dienthoai', 'smile'), 'CHIỀU THỨ HAI · QUẦY TƯ VẤN VAY', ('"NĂM ĐẦU CỐ ĐỊNH 6%', 'TỪ NĂM HAI THẢ NỔI"'),
    ("Chiều thứ Hai, hai vợ chồng ra quầy tư vấn. Mai hỏi: chị ơi, sau năm đầu thì lãi bao nhiêu? "
     "Cô nhân viên đáp: từ năm thứ hai lãi thả nổi, bằng lãi tham chiếu cộng biên độ ghi ở trang bốn, chị không hứa trước được."), nv=True,
    ch='Chương 2 – Dòng chữ nhỏ ở trang bốn'),
 D3('nh', (MAI, 'noi', 'worried'), (KHOA, 'noi', 'worried'), 'CHIỀU THỨ HAI · SẢNH NGÂN HÀNG', ('"KHOA MÁY TÍNH ƠI,', 'BIÊN ĐỘ 3,5% LÀ SAO?"'),
    ("Ra sảnh, Mai lật trang bốn, chỉ dòng chữ nhỏ: biên độ ba phẩy năm phần trăm. Khoa Máy Tính ơi, cái này là sao? "
     "Khoa gãi đầu: anh chỉ tính năm đầu thôi em.")),
 dict(k='giay', cap=('GIẢ ĐỊNH: VAY 2 TỶ, 25 NĂM', 'NĂM 2 TRỞ ĐI LÃI THẢ NỔI'), cols=CC, moc=True, giay=dict(
        tieu_de='KHOẢN VAY CỦA KHOA VÀ MAI (GIẢ ĐỊNH)', so='Mọi con số trên giấy này là ví dụ giả định để tính', dau='GIẢ ĐỊNH', dieu=[
        ('Năm đầu, lãi cố định', '6% MỖI NĂM'), ('Từ năm thứ hai', 'LÃI THAM CHIẾU + 3,5%'), ('Lãi tham chiếu, giả định', '6%')]),
      say=("Em tự tính, mọi số ở đây là giả định. Năm đầu lãi sáu phần trăm, mỗi tháng trả khoảng mười hai triệu chín trăm nghìn. "
           "Từ năm hai, nếu lãi tham chiếu là sáu phần trăm, cộng biên độ ba phẩy năm, thành chín phẩy năm phần trăm.")),
 dict(k='bars', anh=HCM, cap=('CÙNG KHOẢN VAY 2 TỶ', 'TIỀN TRẢ MỖI THÁNG ĐỔI THEO LÃI'), cols=CR, moc=True,
      top='TRIỆU ĐỒNG MỖI THÁNG · GIẢ ĐỊNH · EM TỰ TÍNH, TRẢ ĐỀU GỐC LÃI',
      bars=[('Năm đầu, 6%', 12.9, G_, '12,9 tr'), ('Năm hai, 9,5%', 17.3, V_, '17,3 tr'), ('Nếu 12,5%', 21.6, R_, '21,6 tr')],
      say=("Lãi chín phẩy năm thì mỗi tháng khoảng mười bảy triệu ba trăm nghìn. "
           "Nếu lãi tham chiếu cao thêm ba điểm, như một phép thử, thành mười hai phẩy năm phần trăm, tiền trả khoảng hai mươi mốt triệu sáu trăm nghìn. "
           "Điều này nghĩa là gì với túi tiền anh chị? Thu nhập hai vợ chồng giả định ba mươi lăm triệu, phần trả góp chiếm khoảng sáu mươi hai phần trăm.")),
 D3('pk', (MAI, 'noi', 'worried'), (KHOA, 'noi', 'worried'), 'TỐI THỨ HAI · CĂN HỘ THUÊ', ('"NHƯNG LẠM PHÁT GIẢM', 'THÌ LÃI CŨNG GIẢM MÀ?"'),
    ("Tối đó, trong căn hộ thuê, Mai vẫn cãi: anh xem, chuyện Mỹ ấy rồi lạm phát cũng giảm, lãi cũng phải giảm theo chứ. "
     "Khoa không chắc. Anh gửi hết ảnh hợp đồng cho em, hẹn sáng thứ Ba.")),
 dict(k='call', cap=('"CHÚ TÁM MANG CẢ', 'CUỐN SỔ NĂM 1980"'), cols=CC, moc=True, call=dict(ten='Khoa', phu='Đang gọi', mau=G_, loi=[
        'Vợ em bảo lạm phát giảm thì lãi giảm', 'Chú Tám có cuốn sổ năm 1980', 'Sáng mai cả nhà em qua được không?']),
      say=("Khoa gọi cho em: anh Huy ơi, vợ em bảo lạm phát giảm thì lãi giảm, cứ ký. "
           "Em đáp: anh mang cả chú Tám và cuốn sổ năm một nghìn chín trăm tám mươi qua nhé.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (MAI, 'noi', 'worried'), 'SÁNG THỨ BA · VĂN PHÒNG', ('"LẠM PHÁT GIẢM', 'LÃI CÓ GIẢM THEO KHÔNG?"'),
    ("Sáng thứ Ba, cả ba người đến văn phòng em. Em bảo Mai: mình ghép ba chi tiết, theo đúng thứ tự, rồi trả lời câu của chị."),
    ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (MAI, 'noi', 'worried'), 'CHI TIẾT 1 · MẨU BÁO CŨ', ('CHI TIẾT 1: LẠM PHÁT HẠ', 'NHƯNG LÃI VAY CHƯA HẠ KỊP'),
    ("Chi tiết một, mẩu báo cũ. Đúng là lạm phát Mỹ đã giảm. Năm một nghìn chín trăm tám mươi ba, giá tiêu dùng chỉ còn tăng khoảng ba phẩy tám phần trăm. "
     "Nhưng anh chị nhìn lãi vay cùng lúc."), nguoc=True),
 dict(k='giay', cap=('NĂM 1983: LẠM PHÁT 3,8%', 'LÃI VAY NHÀ VẪN 13,41%'), cols=CR, moc=True, giay=dict(
        tieu_de='NƯỚC MỸ, CUỐI NĂM 1983', so='BLS Beyond the Numbers 10/2022 · Freddie Mac PMMS, tuần 2/12/1983 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Giá tiêu dùng năm 1983', 'TĂNG 3,8%'), ('Lãi vay nhà 30 năm, tuần 2/12/1983', '13,41%'), ('Lãi thực của người vay, em tự tính', 'KHOẢNG 9,6 ĐIỂM')]),
      say=("Tuần đầu tháng Mười Hai năm một nghìn chín trăm tám mươi ba, lãi vay nhà ba mươi năm vẫn khoảng mười ba phẩy bốn phần trăm. "
           "Đây là cú lật. Lạm phát giảm nhanh, lãi vay giảm chậm hơn nhiều. Người vay lúc ấy gánh lãi thực rất nặng.")),
 dict(k='checklist', anh=HCM, cap=('LÃI THỰC =', 'LÃI DANH NGHĨA TRỪ LẠM PHÁT'), cols=CC, moc=True,
      items=[('Lãi ghi trên giấy: danh nghĩa', V_), ('Trừ đi lạm phát cùng thời kỳ', V_), ('Ra lãi thực: sức mua thật', G_)],
      say=("Lãi thực bằng lãi danh nghĩa trừ lạm phát. Lãi danh nghĩa là con số ghi trên giấy. "
           "Em tự tính, mười ba phẩy bốn trừ ba phẩy tám, lãi thực của người vay khoảng chín phẩy sáu điểm. Tiền trả nợ mỗi tháng đắt hơn hẳn so với giá hàng hóa.")),
 D3('vp', ('huy', 'chitay', 'smile'), (KHOA, 'noi', 'worried'), 'CHI TIẾT 2 · TRANG BỐN HỢP ĐỒNG', ('CHI TIẾT 2: THỨ CỐ ĐỊNH', 'LÀ BIÊN ĐỘ, KHÔNG PHẢI LÃI'),
    ("Chi tiết hai, dòng chữ nhỏ ở trang bốn. Sáu phần trăm chỉ sống mười hai tháng. "
     "Thứ đi theo anh chị suốt hai mươi bốn năm còn lại là biên độ ba phẩy năm. "
     "Còn lãi tham chiếu thì không ai biết trước, em cũng không đoán. Đầu năm một nghìn chín trăm bảy mươi chín, người Mỹ cũng không biết chưa đầy ba năm sau sẽ là mười tám phẩy sáu."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('PHÉP THỬ SỨC CHỊU ĐỰNG', 'TRƯỚC KHI KÝ VAY THẢ NỔI'), cols=CC, moc=True,
      items=[('Hỏi lãi tham chiếu tính ra sao', V_), ('Ghi lại biên độ và phí trả trước', V_), ('Tính trả góp nếu lãi cao thêm 3', V_), ('Xem có quá nửa thu nhập không', R_)],
      say=("Phép thử trước khi ký. Một, hỏi rõ lãi tham chiếu tính theo cái gì. Hai, ghi lại biên độ và phí trả nợ trước hạn. "
           "Ba, tính tiền trả nếu lãi cao hơn ba điểm. Bốn, xem phần ấy có vượt một nửa thu nhập không. Mốc ba điểm và một nửa em tự đặt để soi.")),
 D3('vp', ('huy', 'chitay', 'smile'), (TAM, 'noi', 'worried'), 'CHI TIẾT 3 · CUỐN SỔ NĂM 1980', ('CHI TIẾT 3: NGƯỜI GỬI', 'CŨNG MẤT TIỀN, LẶNG LẼ'),
    ("Chi tiết ba, cuốn sổ của chú Tám. Năm một nghìn chín trăm tám mươi, chú gửi tiết kiệm, giả định lãi năm phẩy năm phần trăm. "
     "Giá cả lúc ấy tăng mười bốn phẩy tám. Em tự tính, lãi thực của chú là âm chín phẩy ba điểm. Số dư trên sổ tăng, nhưng mua được ít hàng hơn."), nguoc=True),
 dict(k='giay', cap=('NGƯỜI GỬI VÀ NGƯỜI VAY', 'MỖI LÚC MỘT BÊN CHỊU THIỆT'), cols=CC, moc=True, giay=dict(
        tieu_de='HAI GIAI ĐOẠN, HAI BÊN THIỆT (EM TỰ TÍNH)', so='BLS 10/2022 · Freddie Mac PMMS · Sổ 5,5% là giả định', dau='EM TÍNH', dieu=[
        ('1980: sổ 5,5% (giả định), giá tăng 14,8%', 'NGƯỜI GỬI ÂM 9,3'), ('1983: vay 13,41%, giá tăng 3,8%', 'NGƯỜI VAY GÁNH 9,6')]),
      say=("Anh chị thấy không, năm một nghìn chín trăm tám mươi người gửi tiết kiệm thiệt, vì lạm phát cao hơn lãi. "
           "Năm một nghìn chín trăm tám mươi ba, người vay lãi cao thiệt, vì lãi cao hơn lạm phát rất xa.")),

 dict(k='giay', cap=('VIỆT NAM 2025: CPI BÌNH QUÂN', 'TĂNG 3,31%'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ TIÊU DÙNG VIỆT NAM, NĂM 2025', so='Cục Thống kê, Thông cáo báo chí giá năm 2025, ngày 5/1/2026', dau='TIN THẬT', dieu=[
        ('CPI bình quân năm 2025 so 2024', 'TĂNG 3,31%'), ('Dùng để làm gì', 'TRỪ RA LÃI THỰC')]),
      say=("Còn ở mình, theo Cục Thống kê, giá tiêu dùng bình quân năm hai nghìn không trăm hai mươi lăm tăng ba phẩy ba phần trăm so với năm trước. "
           "Điều này nghĩa là gì với túi tiền anh chị? Nhìn lãi sổ tiết kiệm hay lãi vay, hãy trừ đi con số lạm phát ấy trước, rồi mới thấy mình được hay mất.")),
 D3('vp', ('huy', 'chitay', 'smile'), (MAI, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA MAI', ('LÃI CÓ THỂ GIẢM, CÓ THỂ KHÔNG', 'CHỈ PHÉP THỬ LÀ CHẮC'),
    ("Em trả lời thẳng câu của Mai. Lạm phát giảm thì lãi có thể giảm, nhưng có thể chậm, có thể không, em không đoán. "
     "Thứ anh chị nắm chắc được là biên độ trong hợp đồng, và sức chịu đựng nếu lãi cao hơn. Chịu được mức xấu thì mới yên tâm ký.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO KHOẢN VAY CỦA MAI VÀ KHOA'), cols=CC, moc=True,
      cards=[('KÝ NHƯ ĐÃ BÀN', 'Vào nhà sớm', 'Thử lãi cao trả 62% lương'), ('VAY ÍT HƠN', 'Tiền trả nhẹ hơn', 'Phải gom thêm vốn tự có'), ('CHỜ VÀ TÍCH LŨY', 'Không gánh nợ ngay', 'Thuê nhà thêm một thời gian')],
      say=("Mai và Khoa có ba con đường, em không chọn thay. Một, ký như đã bàn, vào nhà sớm, nhưng phép thử cho thấy tiền trả có thể chiếm sáu mươi hai phần trăm thu nhập. "
           "Hai, vay ít hơn, gom thêm vốn tự có để tiền trả nhẹ hơn. Ba, chờ và tích lũy thêm, thuê nhà thêm một thời gian.")),
 D3('pk', (MAI, 'noi', 'smile'), (TAM, 'noi', 'relief'), 'TỐI THỨ BA · CĂN HỘ THUÊ', ('"CHÚ ƠI, SAO CHÚ GIỮ', 'MẨU BÁO ẤY LÂU THẾ?"'),
    ("Tối thứ Ba, chú Tám ghé chơi. Mai hỏi: chú ơi, sao chú giữ mẩu báo ấy lâu thế? "
     "Chú cười buồn: để nhớ anh Sáu, và nhớ rằng con số rẻ nhất trên giấy chưa chắc là con số phải trả lâu nhất.")),
 dict(k='chat', cap=('"MÌNH HỎI LẠI NGÂN HÀNG', 'RỒI HẴNG KÝ ANH NHÉ"'), cols=CC, moc=True, chat=dict(ten='Mai Săn Sale', tv='Đang hoạt động', gio='22:15', mau=G_, msgs=[
        ('Mai Săn Sale', 'Mai em hỏi ngân hàng lãi tham chiếu tính sao'),
        ('me', 'Anh tính lại theo lãi cao thêm ba điểm rồi'),
        ('Mai Săn Sale', 'Chưa ký vội, tính xong rồi bàn tiếp anh nhé')]),
      say=("Khuya, Mai nhắn chồng: mai em hỏi ngân hàng lãi tham chiếu tính thế nào. "
           "Khoa Máy Tính đáp: anh tính lại theo lãi cao thêm ba điểm rồi.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'NẾU LÃI CAO THÊM 3 ĐIỂM'), cols=CC, moc=True,
      items=[('A. Trả góp dưới 40% thu nhập', G_), ('B. Từ 40% đến 50%', V_), ('C. Trên 50% thu nhập', R_)],
      say=("Phép thử cho nhà mình. Lấy khoản vay đang có hoặc sắp ký, tính tiền trả mỗi tháng nếu lãi cao hơn ba điểm, rồi chia cho thu nhập cả nhà. "
           "A, dưới bốn mươi phần trăm. B, từ bốn mươi đến năm mươi phần trăm. C, trên năm mươi phần trăm. Các mốc này em tự đặt để soi.")),
 D3('pk', (KHOA, 'noi', 'relief'), (MAI, 'noi', 'smile'), 'KẾT · TỐI THỨ BA · CĂN HỘ THUÊ', ('CON SỐ 18,63 VIẾT', 'LÊN BÌA HỢP ĐỒNG'),
    ("Trước khi ngủ, Mai viết con số mười tám phẩy sáu ba lên bìa bản hợp đồng. "
     "Khoa hỏi viết làm gì. Mai bảo: để lần sau nhìn thấy lãi ưu đãi, em nhớ hỏi năm thứ hai trước đã."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'NẾU LÃI CAO THÊM 3 ĐIỂM'), cols=CC,
      say=("Nếu lãi vay của nhà anh chị cao thêm ba điểm, tiền trả góp sẽ chiếm bao nhiêu phần thu nhập? "
           "A, dưới bốn mươi phần trăm. B, từ bốn mươi đến năm mươi. Hay C, trên năm mươi phần trăm? Nhà nào ở C, anh chị sẽ hỏi ngân hàng điều gì trước khi ký?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Lãi Vay Nhà Mỹ 10,38% Lên 18,63%: Vay Thả Nổi Lo Gì?'
MT = ("Nước Mỹ 1979–1983: lãi vay mua nhà 30 năm cố định từ khoảng 10,38% (đầu 1979) lên 18,63% (tuần 9/10/1981, cao nhất trong khảo sát Freddie Mac). Giá tiêu dùng tháng 3/1980 tăng 14,8% so cùng kỳ; "
      "lãi suất quỹ liên bang lên kỷ lục 20% cuối 1980 thời Chủ tịch Fed Paul Volcker; đến 1983 lạm phát còn khoảng 3,8%. "
      "Mai \"Săn Sale\" và Khoa \"Máy Tính\" ở Sài Gòn định vay mua căn hộ, chỉ nhìn lãi ưu đãi năm đầu; chú Tám Cali từng sống ở California đầu thập niên 80 kể chuyện người bạn mua nhà đúng lúc lãi lên. "
      "Một mẩu báo cũ, một dòng chữ nhỏ trong hợp đồng và một cuốn sổ năm 1980: Huy Nguyễn ghép ba chi tiết để giải thích lãi suất thực, vay lãi thả nổi, người gửi và người vay, cùng phép thử 5 phút. "
      "Video không dự báo lãi suất, không gợi ý mua bán; khoản vay 2 tỷ, lãi ưu đãi 6%, biên độ 3,5%, lãi tham chiếu 6%, sổ 5,5%, thu nhập 35 triệu là ví dụ giả định.\n\n"
      "Nguồn số liệu:\n"
      "• Freddie Mac, Primary Mortgage Market Survey (tệp lịch sử PMMS_history.csv; chuỗi MORTGAGE30US trên FRED – St. Louis Fed): lãi vay nhà 30 năm cố định tuần 5/1/1979 = 10,38%; tuần 5/12/1980 = 14,43%; "
      "tuần 9/10/1981 = 18,63% (cao nhất chuỗi); tuần 2/12/1983 = 13,41%\n"
      "• Cục Thống kê Lao động Mỹ (BLS), Beyond the Numbers tập 11 số 7 (10/2022): CPI toàn bộ tăng 14,8% so cùng kỳ tháng 3/1980 (đỉnh); năm 1983 tăng 3,8%. BLS TED 18/4/2022: tháng 3/1980 = 14,8%\n"
      "• Federal Reserve History, Volcker's Announcement of Anti-Inflation Measures (viết tính đến 22/11/2013): công bố tối 6/10/1979; lãi suất quỹ liên bang kỷ lục 20% cuối 1980; lạm phát 6,1% đầu 1982; thất nghiệp đỉnh 10,8% cuối 1982\n"
      "• Cục Thống kê, Thông cáo báo chí giá năm 2025 (5/1/2026): CPI bình quân năm 2025 tăng 3,31% so với năm 2024\n"
      "• Em tự tính: 18,63 ÷ 10,38 ≈ 1,8 lần; lãi thực = lãi danh nghĩa – lạm phát: 13,41 – 3,8 ≈ 9,6 điểm (người vay 1983); 5,5 – 14,8 = âm 9,3 (sổ giả định 1980); "
      "vay 2 tỷ 25 năm trả đều: 6% ≈ 12,9 triệu/tháng, 9,5% ≈ 17,3 triệu, 12,5% ≈ 21,6 triệu (≈ 62% thu nhập giả định 35 triệu). Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Lãi suất, tỷ giá, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Bài học tiền bạc', ngay='', gio_goi_y='', gio='', nhac='lofi', can_duyet='Kho dự phòng – tải riêng tư, chưa hẹn',
    du_phong='KHO DỰ PHÒNG (không hẹn giờ). Trước khi đăng kiểm lại: CPI bình quân Việt Nam (nếu Cục Thống kê đã công bố số năm 2026 thì cân nhắc thay số 2025)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['lãi vay mua nhà', 'lãi suất thả nổi', 'lãi suất thực', 'lạm phát Mỹ 1980', 'Paul Volcker', 'Fed tăng lãi suất', 'vay mua căn hộ', 'lãi ưu đãi năm đầu', 'bài học tiền bạc', 'chứng khoán Huy Nguyễn'],
    bia_hook=['LÃI VAY NHÀ', 'GẦN GẤP ĐÔI?'], badge='MỸ 1979 ĐẾN 1981', bia_anh=US,
    bia_hook_b=['ƯU ĐÃI 6%', 'NĂM HAI SAO?'], badge_b='DÒNG CHỮ NHỎ TRANG 4', bia_hook_c=['LẠM PHÁT HẠ', 'LÃI VẪN CAO?'], badge_c='MỸ NĂM 1983',
    reel_hook='LÃI VAY NHÀ MỸ 10,38%|RỒI 18,63% CHỈ TRONG 3 NĂM???',
    fb_post=("Nước Mỹ: lãi vay mua nhà 30 năm từ 10,38% đầu 1979 lên 18,63% tháng 10/1981 (Freddie Mac). Đến 1983 lạm phát còn 3,8% nhưng lãi vay nhà vẫn hơn 13%.\n"
             "👉 Lãi ưu đãi năm đầu chỉ sống 12 tháng – thứ đi theo người vay suốt nhiều năm là gì?\n👉 Một mẩu báo cũ, một dòng chữ nhỏ trong hợp đồng, một cuốn sổ năm 1980\n"
             "Lãi suất thực, người gửi và người vay, và phép thử 5 phút trước khi ký vay thả nổi.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Kho dự phòng: MỸ 1979–1983, LÃI VAY NHÀ 10,38%% LÊN 18,63%%, LÃI SUẤT THỰC VÀ VAY THẢ NỔI (21/12/2026). %d cảnh 3D.\n" % n3 +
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
