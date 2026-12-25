# -*- coding: utf-8 -*-
# NV1 26/12/2026 – VIDEO DÀI kênh chính "Thuế VAT 10% Từ 1/1/2027" (KEY CH0101VA, lô 20261226_0102, đăng thứ Sáu 1/1/2027 10:00)
# Góc: HOÁ ĐƠN NHÀ MÌNH thêm bao nhiêu khi thuế GTGT nhiều hàng hoá, dịch vụ từ 8% trở lại 10%. Xăng dầu chỉ 1 câu (đã có CH3012VX).
# Nguồn (mở trang 26/12/2026):
#  - Dân trí 25/12/2026 11:20; Tiền Phong 25/12/2026 11:33: Bộ Tài chính trả lời EuroCham; giảm 2 điểm % (10% -> 8%) từ 1/7/2025 hết 31/12/2026 theo NQ 204/2025/QH15; từ 1/1/2027 trở lại 10% theo Luật 48/2024.
#    Không được giảm: viễn thông; tài chính, ngân hàng, chứng khoán, bảo hiểm; KD bất động sản; kim loại; khai khoáng (trừ than); hàng chịu TTĐB (trừ xăng). Thuế GTGT xăng dầu: dự thảo đang lấy ý kiến.
#  - VOV 19/12/2026: hết 31/12/2026, nếu không gia hạn thì về mức phổ thông. Tới 26/12 tìm không thấy quyết định gia hạn.
#  - Văn bản hợp nhất Luật Thuế GTGT 12/VBHN-VPQH (datafiles.chinhphu.vn, 2/2026): Điều 5 k1 sản phẩm trồng trọt, chăn nuôi, thuỷ sản chưa chế biến: không chịu thuế; Điều 9 k2a nước sạch 5% (trừ nước đóng chai, đóng bình); k3: còn lại 10%.
#  - LuatVietnam 20/10/2025 (công văn 15881/BTC-CST): điện thuộc nhóm 10% theo luật. Điện đang tính 8%: Nhân Dân 17/6/2025, Aplus Law 8/7/2025 (đã mở ở ql_xe_dien.py, lượt này KHÔNG mở lại).
#  - VCCI 2/11/2026 (đăng lại Kinh tế Chứng khoán Việt Nam): giá điện sinh hoạt từ 1/11/2026, 5 bậc chưa thuế: 1.901/2.289/2.894/3.456/3.844; 300 kWh = 708.400 đ chưa thuế.
#  - Báo Pháp luật VN (Doanh nhân) 14/12/2026: hộ kinh doanh doanh thu năm 2026 từ 1 tỷ trở xuống không thuộc diện chịu GTGT, không nộp TNCN; thông báo doanh thu 1/1 đến 31/1/2027.
#  - Thư viện Pháp luật (tra cứu 8% hay 10%): NĐ 174/2025 – cơ sở nộp theo tỷ lệ % doanh thu được giảm 20% mức tỷ lệ (cùng thời hạn NQ 204).
#  - Lần trước: VnEconomy 29/1/2023: CPI tháng 1/2023 +0,52% so tháng trước, +4,89% so cùng kỳ; ăn uống ngoài gia đình +0,46%; giao thông +1,39%. Nguyên nhân bài nêu: Tết, xăng dầu; KHÔNG nhắc thuế GTGT.
#    LuatVietnam 29/1/2022: NĐ 15/2022/NĐ-CP giảm 10% -> 8% từ 1/2/2022 đến 31/12/2022.
#  - Nước ngọt > 5g đường/100ml: TTĐB 8% từ 1/1/2027 (Luật 66/2025/QH15; Tạp chí Công Thương – mở 5/12/2026 ở ql_thue_ttdb.py, lượt này không mở lại).
#  - Hoá đơn điện lập tháng 1 có thể đã 10%: người chấm dẫn CafeF 5/11/2026, CHƯA mở được bài -> lời đọc nói 'có thể', MT không ghi nguồn này.
# EM TỰ TÍNH: 1,10/1,08 - 1 = 1,85%; 1.000.000 -> +18.519; siêu thị 2.160.000 = 2.000.000 x 1,08 -> 2.200.000 (+40.000); điện 300 kWh 708.400: 765.072 -> 779.240 (+14.168);
#   sổ nhà: 3.500.000 + 2.160.000 + 765.000 + 150.000 + 425.000 = 7.000.000; Đạt nhẩm 7 triệu x 2% = 140.000; thật 40.000 + 14.168 = 54.168;
#   quán: đồ khô 5.400.000 -> 5.500.000 (+100.000); 50 suất x 26 ngày = 1.300 suất; 100.000/1.300 = 77 đ/suất; 1.300 x 35.000 = 45,5 triệu/tháng = 546 triệu/năm; tăng 2.000 đ/suất = 2.600.000/tháng;
#   tủ đông 10.800.000 -> 11.000.000 (+200.000). Mọi số của gia đình, của quán là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261226_0102'
KEY = 'CH0101VA'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
CHO = 'File:Saigon market vegetables.JPG'
QUAN = 'File:Saigon Street Corner Dining (at noon).jpg'
TOI = 'File:Saigon at Blue Hour.jpg'
DEM = 'File:Ho Chi Minh City skyline at night 12-10-2024 1.jpg'
COM = 'File:White_rice_at_a_restaurant.jpg'
XE = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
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

MAN = 'me'; DAT = 'lam'; HUY = ('huy', 'chitay', 'smile')
NB = 'SÁNG THỨ BẢY 26/12 · QUÁN CÀ PHÊ CẠNH CHỢ'; NH_ = 'SÁNG THỨ HAI 28/12 · QUẦY GIAO DỊCH'
S = [
 dict(k='noti', ch='Mở đầu', cap=('THUẾ VAT TỪ 1/1/2027', '8% TRỞ LẠI 10%'), cols=CC, noti=dict(gio='20:40', ngay='Thứ Sáu 25/12', items=[
        ('Tin tức', 'Tóm tắt theo Dân trí · 25/12/2026', 'Từ 1/1/2027, hàng hoá, dịch vụ đang được giảm thuế GTGT còn 8% trở lại mức 10%', R_),
        ('Tin nhắn', 'Đạt', 'Mẹ ơi, tháng sau nhà mình thêm bao nhiêu tiền?', V_)]),
      say=("Tháng này, hóa đơn nhà anh chị sẽ thêm bao nhiêu tiền vì thuế? "
           "Tối thứ Sáu, cô Mận, năm mươi hai tuổi, bán quán cơm nhỏ ở Thành phố Hồ Chí Minh, đọc được một tin. Từ mùng một tháng Một, thuế giá trị gia tăng của nhiều món hàng từ tám phần trăm trở lại mười phần trăm.")),
 dict(k='bignum', short=True, anh=TOI, cap=('ĐẠT NHẨM: CẢ NHÀ THÊM', '140 NGHÌN MỖI THÁNG?'), cols=CR,
      value=140000, fmt='{:,.0f}', unit=' ĐỒNG?', top='PHÉP NHẨM CỦA ĐẠT: 7 TRIỆU X 2%', sub='Chi tiêu 7 triệu mỗi tháng là ví dụ giả định', col=V_,
      say=("Con trai cô, Đạt, nhẩm nhanh: nhà mình tiêu bảy triệu mỗi tháng, thêm hai phần trăm là một trăm bốn mươi nghìn. "
           "Phép nhẩm nghe rất gọn, nhưng mở từng tờ hóa đơn ra thì con số khác hẳn. "
           "Cuối phim có phép thử năm phút để anh chị tự tính cho nhà mình.")),
 D3('pk', (MAN, 'noi', 'worried'), (DAT, 'dienthoai', 'smile'), 'THỨ SÁU 25/12 · NHÀ CÔ MẬN', ('"CHẮC MẸ PHẢI TĂNG', 'HAI NGHÌN MỖI SUẤT CƠM"'),
    ("Cô Mận lo chuyện khác. Cô bảo: chắc quán phải tăng hai nghìn đồng mỗi suất cơm. "
     "Đạt chưa vội gật, lấy hộp giấy tờ trong bếp ra, bày lên bàn.")),
 dict(k='checklist', anh=QUAN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tờ hoá đơn siêu thị', V_), ('2. Cái giỏ đi chợ của cô Mận', V_), ('3. Cuốn sổ bán hàng của quán', V_)],
      say=("Nhớ giúp em ba chi tiết trên bàn. Một, tờ hóa đơn siêu thị. "
           "Hai, cái giỏ đi chợ của cô Mận. Ba, cuốn sổ bán hàng của quán.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Thuế VAT 10% từ 1/1/2027: đổi những gì?', cap=('GIẢM THUẾ ĐẾN 31/12/2026', 'TỪ 1/1/2027 TRỞ LẠI 10%'), cols=CC, moc=True, giay=dict(
        tieu_de='BỘ TÀI CHÍNH TRẢ LỜI VỀ THUẾ GTGT', so='Tóm tắt theo Dân trí, Tiền Phong 25/12/2026', dau='TIN THẬT', dieu=[
        ('Mức đang giảm', '8%'), ('Thời gian giảm', '1/7/2025 ĐẾN 31/12/2026'), ('Theo văn bản', 'NQ 204/2025/QH15'), ('Từ 1/1/2027', '10% · LUẬT 48/2024')]),
      say=("Thuế giá trị gia tăng, quen gọi là VAT, là khoản thuế nằm sẵn trong giá món hàng, người mua cuối cùng là người trả. "
           "Quốc hội cho giảm hai điểm phần trăm từ tháng Bảy năm hai nghìn không trăm hai mươi lăm, đến hết ngày ba mươi mốt tháng Mười Hai năm hai nghìn không trăm hai mươi sáu. "
           "Hết hạn thì trở về mức mười phần trăm ghi trong luật.")),
 dict(k='text', anh=XE, cap=('KHÔNG PHẢI THUẾ MỚI', 'MÀ LÀ HẾT HẠN GIẢM'), cols=CC,
      say=("Vậy đây là hết hạn ưu đãi, chứ mười phần trăm là mức vốn có trong luật. "
           "Riêng xăng dầu là chuyện khác: tới ngày hai mươi lăm tháng Mười Hai còn là dự thảo, em đã có video riêng.")),
 dict(k='giay', cap=('NHÓM ĐỨNG NGOÀI ĐỢT GIẢM', 'VIỄN THÔNG, NGÂN HÀNG...'), cols=CC, moc=True, giay=dict(
        tieu_de='NHÓM KHÔNG ĐƯỢC GIẢM VỀ 8%', so='NQ 204/2025/QH15 · theo Dân trí, Tiền Phong 25/12/2026', dau='TIN THẬT', dieu=[
        ('Viễn thông', 'KHÔNG GIẢM'), ('Ngân hàng, chứng khoán, bảo hiểm', 'KHÔNG GIẢM'), ('Bất động sản, kim loại', 'KHÔNG GIẢM'), ('Hàng chịu thuế TTĐB (trừ xăng)', 'KHÔNG GIẢM')]),
      say=("Có những nhóm đứng ngoài đợt giảm ngay từ đầu, như viễn thông, ngân hàng, bất động sản. "
           "Cước điện thoại nhà cô Mận chẳng hạn, suốt thời gian qua thuế vẫn mười phần trăm. Đã không giảm thì nay cũng không có gì để trở lại.")),
 dict(k='giay', cap=('SỔ CHI MỘT THÁNG', 'TỔNG CỘNG 7 TRIỆU ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='SỔ CHI NHÀ CÔ MẬN (VÍ DỤ GIẢ ĐỊNH)', so='Hai mẹ con · một tháng', dau='SỔ TAY', dieu=[
        ('Đi chợ', '3.500.000 Đ'), ('Siêu thị', '2.160.000 Đ'), ('Điện 300 số', '765.000 Đ'), ('Nước 150.000, điện thoại, mạng', '575.000 Đ')]),
      say=("Sổ chi của hai mẹ con, em giả định, cộng lại bảy triệu đồng. Nhiều nhất là tiền đi chợ, ba triệu rưỡi. "
           "Kế đó là siêu thị, hơn hai triệu một trăm nghìn. Còn lại là điện, nước, điện thoại và mạng.")),
 # ---- Chương 2
 D3('cf', (DAT, 'noi', 'smile'), (MAN, 'noi', 'worried'), NB, ('"BÀ NĂM BẢO CÁI GÌ', 'RỒI CŨNG TĂNG HAI PHẦN TRĂM"'),
    ("Sáng thứ Bảy, chợ vãn, hai mẹ con ngồi quán cà phê vỉa hè. Cô Mận đặt cái giỏ xuống chân, kể: bà Năm bán tạp hóa bảo từ đầu năm cái gì cũng tăng hai phần trăm. "
     "Đạt lấy bút, ghi con số ấy ra giấy."), ch='Chương 2 – Hộp giấy tờ trong bếp'),
 D3('cf', (DAT, 'dienthoai', 'worried'), (MAN, 'noi', 'worried'), NB, ('"VẬY QUÁN MÌNH', 'TĂNG GIÁ TỪ MÙNG MỘT NHÉ?"'),
    ("Cô hỏi con: vậy quán mình tăng giá từ mùng một nhé? Khách của cô phần lớn là thợ hồ, tài xế, ăn quen giá ba mươi lăm nghìn. "
     "Đạt nhìn cuốn sổ bán hàng, chỉ đáp: để con hỏi cho chắc đã, mẹ."), nguoc=True),
 dict(k='chat', cap=('TIN NHẮN SÁNG THỨ BẢY', 'ẢNH GỬI LÚC 9 GIỜ 12'), cols=CC, chat=dict(ten='Đạt', tv='Đang hoạt động', gio='9:12', mau=G_, msgs=[
        ('Đạt', 'Mẹ chụp giúp con tờ hoá đơn siêu thị'), ('me', 'Tờ dài dài hôm qua đó hả?'), ('Đạt', 'Dạ, con cất vào hộp nha mẹ')]),
      say=("Cô Mận về nhà trước. Đạt còn ghé chợ, nhắn mẹ chụp tờ hóa đơn siêu thị, tờ dài gấp làm ba. Cậu cất ảnh vào một chỗ.")),
 dict(k='giay', cap=('SỔ BÁN HÀNG CỦA QUÁN', '50 SUẤT MỖI NGÀY, 35 NGHÌN'), cols=CC, moc=True, giay=dict(
        tieu_de='SỔ BÁN HÀNG QUÁN CÔ MẬN (VÍ DỤ GIẢ ĐỊNH)', so='Bán 26 ngày mỗi tháng', dau='SỔ TAY', dieu=[
        ('Giá một suất cơm', '35.000 Đ'), ('Mỗi ngày', '50 SUẤT'), ('Mỗi tháng', '1.300 SUẤT')]),
      say=("Kế bên là cuốn sổ bán hàng, cô ghi tay từng ngày. Em giả định quán bán năm mươi suất mỗi ngày, nghỉ Chủ nhật, mỗi tháng khoảng một nghìn ba trăm suất. "
           "Đạt chép mấy con số ấy ra giấy, để riêng một góc.")),
 dict(k='noti', cap=('TRƯA THỨ BẢY 26/12', 'MỘT NGÀY, HAI TIN NHẮN'), cols=CC, moc=True, noti=dict(gio='12:05', ngay='Thứ Bảy 26/12', items=[
        ('Tin nhắn', 'Bà Năm tạp hoá', 'Đầu năm chị em mình tăng giá một lượt nghen', V_),
        ('Tin nhắn', 'Cửa hàng điện máy', 'Cô chốt tủ đông trước 1/1 kẻo thuế lên nha cô', R_)]),
      say=("Buổi trưa, điện thoại cô Mận báo hai tin liền. Bà Năm rủ đầu năm cùng tăng giá một lượt. "
           "Cửa hàng điện máy thì giục cô chốt cái tủ đông.")),
 dict(k='giay', cap=('TỦ ĐÔNG CHO QUÁN', 'BÁO GIÁ 10,8 TRIỆU ĐỒNG'), cols=CR, moc=True, giay=dict(
        tieu_de='BÁO GIÁ TỦ ĐÔNG (VÍ DỤ GIẢ ĐỊNH)', so='Cửa hàng điện máy · báo giá 26/12', dau='VÍ DỤ', dieu=[
        ('Phải trả nếu mua trong tháng 12', '10.800.000 Đ'), ('Người bán dặn', 'MUA TRƯỚC 1/1 KẺO THUẾ LÊN')]),
      say=("Trong hộp còn một tờ báo giá tủ đông cho quán: mười triệu tám trăm nghìn đồng. "
           "Người bán bảo mua trước mùng một kẻo thuế lên. Cô Mận sốt ruột.")),
 D3('nh', (MAN, 'noi', 'worried'), (DAT, 'noi', 'worried'), NH_, ('"RÚT SỔ RA MUA TỦ', 'CHO KỊP TRƯỚC MÙNG MỘT"'),
    ("Sáng thứ Hai, cô ra quầy, định rút cuốn sổ tiết kiệm chưa tới hạn để mua tủ cho kịp. "
     "Nhân viên quầy nhắc: rút trước hạn thì tiền lãi chỉ còn theo mức không kỳ hạn, thấp hơn nhiều."), nv=True),
 D3('nh', (MAN, 'dienthoai', 'worried'), (DAT, 'noi', 'smile'), NH_, ('"MUA SỚM ĐỠ BAO NHIÊU', 'MÀ MẤT BAO NHIÊU LÃI?"'),
    ("Đạt đứng cạnh hỏi nhỏ: mua sớm thì đỡ được bao nhiêu, còn lãi mất bao nhiêu? "
     "Cô Mận chưa trả lời được. Cô xin lại cuốn sổ, cất vào túi, hẹn hôm khác."), nguoc=True, nv=True),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: tháng Một năm 2023', cap=('LẦN TRƯỚC: THÁNG 1/2023', 'GIÁ TIÊU DÙNG TĂNG 0,52%'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · THUẾ VỀ 10% ĐẦU NĂM 2023', so='VnEconomy 29/1/2023 (số Tổng cục Thống kê)', dau='LẦN TRƯỚC', dieu=[
        ('Giảm theo NĐ 15/2022', 'HẾT 31/12/2022'), ('CPI 1/2023 so tháng trước', '+0,52%'), ('So với tháng 1/2022', '+4,89%'), ('Ăn uống ngoài gia đình', '+0,46%')]),
      say=("Chuyện này từng xảy ra. Đợt giảm thuế năm hai nghìn không trăm hai mươi hai cũng hết vào cuối năm, và mười phần trăm trở lại từ đầu năm sau. "
           "Tháng Một năm ấy, giá tiêu dùng cả nước tăng hơn không phẩy năm phần trăm so với tháng trước.")),
 dict(k='text', anh=XE, cap=('BÀI BÁO NĂM ẤY NÊU:', 'TẾT VÀ GIÁ XĂNG DẦU'), cols=CC,
      say=("Nhưng đừng vội gán con số ấy cho thuế. Bài báo năm ấy nêu hai lý do: mua sắm Tết, và giá xăng dầu. "
           "Phần nào là do thuế giá trị gia tăng, bài không nói, nên em cũng không đoán.")),
 dict(k='checklist', anh=DEM, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: 8% trở lại 10%', V_), ('Giống: đổi từ ngày 1/1', V_), ('Khác: Tết 22/1, nay Tết 6/2', G_), ('Khác: 25/12 xăng còn dự thảo', G_)],
      say=("Hai điểm giống: đều từ tám phần trăm trở lại mười phần trăm, và đều đổi từ mùng một tháng Một. "
           "Hai điểm khác: năm ấy Tết rơi ngay trong tháng Một, còn Tết này sang đầu tháng Hai. "
           "Và năm ấy thuế môi trường với xăng đã chốt tăng từ đầu năm, còn lần này, tới hai mươi lăm tháng Mười Hai, thuế xăng còn là dự thảo.")),
 D3('pk', (MAN, 'noi', 'worried'), (DAT, 'noi', 'worried'), 'THỨ HAI 28/12 · NHÀ CÔ MẬN', ('BA CÂU HỎI', 'GHI SAU TỜ BÁO GIÁ'),
    ("Tối đó Đạt ghi ba câu ra giấy. Tờ hóa đơn siêu thị thì liên quan gì? Cái giỏ đi chợ thì liên quan gì? Cuốn sổ bán hàng thì liên quan gì?")),
 # ---- Chương 4
 D3('vp', HUY, (MAN, 'noi', 'worried'), 'CHIỀU THỨ BA 29/12 · VĂN PHÒNG', ('"CÔ PHẢI TĂNG', 'HAI NGHÌN MỘT SUẤT KHÔNG CHÁU?"'),
    ("Chiều thứ Ba, hai mẹ con ghé văn phòng em. Cô Mận hỏi thẳng: nhà cô thêm bao nhiêu, và quán có phải tăng hai nghìn mỗi suất? "
     "Em mời cô đặt ba món lên bàn, đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (DAT, 'noi', 'worried'), 'CHI TIẾT 1 · TỜ HOÁ ĐƠN SIÊU THỊ', ('CHI TIẾT 1: THÊM 1,85%', 'TRÊN SỐ TIỀN ĐANG TRẢ'),
    ("Chi tiết một, tờ hóa đơn siêu thị. Mấy dòng cuối tách riêng tiền hàng và tiền thuế. Thuế tính trên giá chưa thuế, còn số cô đang trả đã có sẵn tám phần trăm bên trong. "
     "Lấy một trăm mười chia một trăm linh tám, giá phải trả tăng gần một phẩy chín phần trăm, chưa tới hai phần trăm. "
     "Cứ một triệu đồng đang trả cho món tám phần trăm thì thêm khoảng mười tám nghìn rưỡi."), nguoc=True),
 dict(k='giay', cap=('SIÊU THỊ: 2,16 LÊN 2,2 TRIỆU', 'THÊM 40 NGHÌN ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='HOÁ ĐƠN SIÊU THỊ MỘT THÁNG (EM TÍNH)', so='Ví dụ giả định: mọi món đều đang chịu 8%, không có nước ngọt', dau='EM TÍNH', dieu=[
        ('Tiền hàng chưa thuế', '2.000.000 Đ'), ('Cộng thuế 8%', '2.160.000 Đ'), ('Cộng thuế 10%', '2.200.000 Đ'), ('Thêm', '40.000 Đ')]),
      say=("Siêu thị nhà cô: đang trả hai triệu một trăm sáu mươi nghìn, sẽ thành hai triệu hai trăm nghìn, thêm bốn mươi nghìn đồng. "
           "Đó là khi siêu thị giữ nguyên giá chưa thuế. Nơi nào giữ nguyên giá trên kệ thì cô trả như cũ. "
           "Riêng nước ngọt có đường, từ cùng ngày này còn chịu thêm thuế tiêu thụ đặc biệt, nên em không tính trong ví dụ.")),
 dict(k='bignum', anh=DEM, cap=('TỦ ĐÔNG MUA SAU 1/1', 'THÊM 200 NGHÌN ĐỒNG'), cols=CC, moc=True,
      value=200000, fmt='{:,.0f}', unit=' ĐỒNG', top='10 TRIỆU CHƯA THUẾ: 10,8 LÊN 11 TRIỆU (EM TÍNH)', sub='Nếu cửa hàng giữ nguyên giá chưa thuế', col=V_,
      say=("Cái tủ đông cũng tính như vậy. Mười triệu tám trăm nghìn đã gồm thuế, sẽ thành mười một triệu, thêm hai trăm nghìn đồng, nếu cửa hàng giữ nguyên giá chưa thuế. "
           "Muốn biết có đáng rút sổ hay không, cô đặt hai trăm nghìn ấy cạnh tiền lãi bị mất khi rút sớm.")),
 D3('vp', HUY, (MAN, 'noi', 'smile'), 'CHI TIẾT 2 · CÁI GIỎ ĐI CHỢ', ('CHI TIẾT 2: RAU, THỊT, CÁ TƯƠI', 'KHÔNG CHỊU THUẾ VAT'),
    ("Chi tiết hai, cái giỏ đi chợ. Trong giỏ là rau, thịt, cá tươi. Theo luật, nông sản, thủy sản chưa chế biến thuộc diện không chịu thuế giá trị gia tăng. "
     "Nên ba triệu rưỡi tiền chợ, khoản lớn nhất trong sổ, không thêm đồng nào vì đợt đổi thuế này. "
     "Rau thịt dịp Tết vẫn có thể lên giá, nhưng đó là chuyện mùa vụ, đông người mua."), nguoc=True),
 dict(k='giay', cap=('ĐIỆN THÊM 14 NGHÌN', 'NƯỚC SẠCH VẪN 5%'), cols=CC, moc=True, giay=dict(
        tieu_de='ĐIỆN, NƯỚC, ĐIỆN THOẠI NHÀ CÔ MẬN', so='Luật Thuế GTGT · giá điện từ 1/11/2026 theo VCCI 2/11/2026 · em tính', dau='EM TÍNH', dieu=[
        ('Điện 300 số, thuế 8%', '765.072 Đ'), ('Điện 300 số, thuế 10%', '779.240 Đ'), ('Nước sạch', 'VẪN 5%'), ('Điện thoại, mạng', 'VẪN 10%')]),
      say=("Còn điện, nước. Điện đang được giảm, nên trở lại mười phần trăm: nhà cô dùng ba trăm số, thêm khoảng mười bốn nghìn đồng. "
           "Hóa đơn điện lập trong tháng Một thì cô xem kỹ dòng thuế suất, vì phần điện dùng cuối tháng Mười Hai cũng có thể đã tính mười phần trăm. "
           "Nước sạch theo luật là năm phần trăm, trước sau như một.")),
 dict(k='bars', anh=TOI, cap=('ĐẠT NHẨM 140 NGHÌN', 'TÍNH LẠI: 54 NGHÌN'), cols=CC, moc=True,
      top='PHẦN THÊM MỖI THÁNG VÌ THUẾ, NHÀ CÔ MẬN, NGHÌN ĐỒNG · EM TỰ TÍNH, VÍ DỤ GIẢ ĐỊNH',
      bars=[('Đạt nhẩm', 140, R_, '140 NGHÌN'), ('Tính lại', 54.168, G_, '54 NGHÌN')],
      say=("Bốn mươi nghìn siêu thị, mười bốn nghìn điện. Cộng lại, nhà cô thêm khoảng năm mươi tư nghìn đồng mỗi tháng, chưa bằng nửa con số Đạt nhẩm. "
           "Điều này nghĩa là gì với túi tiền anh chị? Đừng nhân hai phần trăm với tất cả. Chỉ những món đang chịu tám phần trăm mới đổi.")),
 D3('vp', HUY, (MAN, 'noi', 'worried'), 'CHI TIẾT 3 · CUỐN SỔ BÁN HÀNG', ('CHI TIẾT 3: 546 TRIỆU MỖI NĂM', 'DƯỚI NGƯỠNG 1 TỶ ĐỒNG'),
    ("Chi tiết ba, cuốn sổ bán hàng. Mỗi ngày năm mươi suất, cả năm quán thu khoảng năm trăm bốn mươi sáu triệu đồng. "
     "Hộ kinh doanh có doanh thu năm từ một tỷ đồng trở xuống không thuộc diện chịu thuế giá trị gia tăng, nhưng trong tháng Một cô vẫn phải thông báo doanh thu cả năm. "
     "Vậy suất cơm của cô không phải cộng thêm thuế này. Cái cô chịu là phần thuế nằm trong đồ khô mua vào."), nguoc=True),
 dict(k='giay', cap=('PHẦN THUẾ THÊM MỖI SUẤT CƠM', 'KHOẢNG 77 ĐỒNG'), cols=CR, moc=True, giay=dict(
        tieu_de='ĐỒ KHÔ CỦA QUÁN MỘT THÁNG (EM TÍNH)', so='Dầu ăn, gia vị, hộp đựng · ví dụ giả định, đang chịu 8%', dau='EM TÍNH', dieu=[
        ('Đang trả', '5.400.000 Đ'), ('Sau khi về 10%', '5.500.000 Đ'), ('Thêm mỗi tháng', '100.000 Đ'), ('Chia 1.300 suất cơm', 'KHOẢNG 77 Đ')]),
      say=("Dầu ăn, gia vị, hộp đựng, mỗi tháng cô trả năm triệu bốn trăm nghìn. Thuế về mười phần trăm thì thêm một trăm nghìn. "
           "Chia cho một nghìn ba trăm suất cơm, mỗi suất chưa tới tám mươi đồng.")),
 D3('vp', HUY, (MAN, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA CÔ MẬN', ('NHÀ THÊM 54 NGHÌN', 'QUÁN THÊM 100 NGHÌN MỖI THÁNG'),
    ("Em trả lời thẳng cô Mận. Nhà thêm khoảng năm mươi tư nghìn, quán thêm khoảng một trăm nghìn mỗi tháng. "
     "Tăng hai nghìn mỗi suất là thu thêm hai triệu sáu trăm nghìn, vượt xa phần thuế. "
     "Cô vẫn có thể tăng giá vì thịt cá, tiền thuê, nhưng đó là lý do khác. Còn quán nào trên một tỷ, nộp thuế theo tỷ lệ doanh thu, thì phần giảm hai mươi phần trăm trên tỷ lệ ấy cũng hết hạn, phải tính riêng.")),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường cho quán cô Mận', anh=QUAN, cap=('3 CON ĐƯỜNG', 'CHO QUÁN CƠM CÔ MẬN'), cols=CC, moc=True,
      cards=[('GIỮ GIÁ 35 NGHÌN', 'Tự chịu 100 nghìn/tháng', 'Khách quen không đổi'), ('TĂNG GIÁ, NÓI RÕ LÝ DO', 'Vì thịt cá, tiền thuê', 'Có thể mất vài khách'), ('SO LẠI CHỖ MUA ĐỒ KHÔ', 'Hỏi giá chưa thuế', 'So 2, 3 nơi bán')],
      say=("Em không chọn thay cô. Một, giữ giá, tự chịu phần thêm. "
           "Hai, tăng giá, nhưng nói rõ lý do thật với khách. Ba, đi hỏi lại hai, ba nơi bán đồ khô, so giá chưa thuế, vì đó mới là phần người bán tự đặt.")),
 dict(k='call', cap=('"MẸ GIỮ GIÁ CŨ', 'QUA TẾT TÍNH TIẾP"'), cols=CC, moc=True, call=dict(ten='Đạt', phu='Đang gọi', mau=G_, loi=[
        'Mẹ giữ giá cũ qua Tết nha con', 'Cái tủ đông mẹ chờ sổ tới hạn', 'Tối con dán ba tờ giấy lên bếp']),
      say=("Tối thứ Ba, cô Mận gọi cho con: mẹ giữ giá cũ qua Tết. Còn cái tủ đông, mẹ chờ sổ tới hạn rồi mua, chứ rút sớm mẹ tiếc lãi.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=TOI, cap=('PHÉP THỬ 5 PHÚT', 'MÓN 8% CHIẾM BAO NHIÊU?'), cols=CC, moc=True,
      items=[('A. Dưới 30% tiền chi tháng', G_), ('B. Từ 30% đến 60%', V_), ('C. Trên 60%', R_)],
      say=("Phép thử cho nhà mình: lấy hóa đơn tháng Mười Hai, cộng những món ghi thuế tám phần trăm, so với tổng tiền chi cả tháng. "
           "A, dưới ba mươi phần trăm: phần thêm rất nhỏ. B, từ ba mươi đến sáu mươi phần trăm: có thêm, nhưng vừa phải. Nhà cô Mận ở nhóm này. C, trên sáu mươi phần trăm: nên xem lại các món lớn. "
           "Rồi cứ mỗi triệu đồng tiền món tám phần trăm, tính thêm mười tám nghìn rưỡi. Đây là mốc tự soi, em đặt ra cho dễ so.")),
 dict(k='checklist', anh=DEM, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRONG THÁNG MỘT'), cols=CC, moc=True,
      items=[('Dòng thuế suất trên hoá đơn', V_), ('Giá chưa thuế có bị đẩy lên', V_), ('Quyết định về thuế xăng dầu', V_)],
      say=("Ba điều nên theo dõi. Một, dòng thuế suất trên từng hóa đơn, ghi tám phần trăm hay mười phần trăm. "
           "Hai, giá chưa thuế có bị đẩy lên theo không. Ba, quyết định chính thức về thuế xăng dầu.")),
 D3('cf', (MAN, 'noi', 'relief'), (DAT, 'noi', 'smile'), 'KẾT · SÁNG THỨ TƯ 30/12 · QUÁN CÀ PHÊ CẠNH CHỢ', ('BẢNG GIÁ QUÁN CƠM', 'VẪN GHI 35 NGHÌN'),
    ("Sáng thứ Tư, bà Năm hỏi cô Mận sao chưa sửa bảng giá. Cô chỉ cười, mở hộp giấy tờ, đưa bà coi từng tờ hóa đơn. Bảng giá quán cơm vẫn ghi ba mươi lăm nghìn đồng."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'HOÁ ĐƠN THÁNG 12 NHÀ ANH CHỊ'), cols=CC,
      say=("Trong tiền chi tháng Mười Hai của nhà anh chị, những món chịu thuế tám phần trăm chiếm bao nhiêu? "
           "A, dưới ba mươi phần trăm. B, từ ba mươi đến sáu mươi. Hay C, trên sáu mươi phần trăm?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Thuế VAT 10% Từ 1/1/2027: Hoá Đơn 1 Triệu Thêm Bao Nhiêu?'
MT = ("Từ 1/1/2027, thuế giá trị gia tăng (VAT) của nhiều hàng hoá, dịch vụ từ 8% trở lại 10% vì đợt giảm theo Nghị quyết 204/2025/QH15 hết hạn ngày 31/12/2026. Hoá đơn nhà mình thêm bao nhiêu? "
      "Cô Mận bán quán cơm nhỏ ở TP.HCM và con trai Đạt mở hộp giấy tờ trong bếp để tính lại. Ba chi tiết, một lần trước (tháng 1/2023) và một phép thử 5 phút. "
      "Sổ chi, hoá đơn và sổ bán hàng của nhà cô Mận là ví dụ giả định để minh hoạ cách tính.\n\n"
      "Nguồn số liệu:\n"
      "• Dân trí 25/12/2026; Tiền Phong 25/12/2026: Bộ Tài chính trả lời về thuế GTGT từ 1/1/2027 (Nghị quyết 204/2025/QH15, Luật 48/2024/QH15), nhóm không được giảm, dự thảo thuế xăng dầu\n"
      "• VOV 19/12/2026: chính sách giảm thuế GTGT hết hạn 31/12/2026\n"
      "• Luật Thuế giá trị gia tăng, Văn bản hợp nhất 12/VBHN-VPQH: Điều 5 và Điều 9\n"
      "• LuatVietnam 20/10/2025 (công văn 15881/BTC-CST); Nhân Dân 17/6/2025: thuế GTGT với điện\n"
      "• VCCI 2/11/2026: biểu giá điện sinh hoạt từ 1/11/2026\n"
      "• Báo Pháp luật Việt Nam 14/12/2026: quy định thuế và thông báo doanh thu với hộ kinh doanh\n"
      "• Thư viện Pháp luật: Nghị định 174/2025/NĐ-CP hướng dẫn giảm thuế GTGT\n"
      "• Tạp chí Công Thương (bài Quốc hội thông qua Luật Thuế tiêu thụ đặc biệt sửa đổi, 14/6/2025): Luật Thuế tiêu thụ đặc biệt 66/2025/QH15 – nước giải khát có đường trên 5g/100ml chịu 8% từ 1/1/2027\n"
      "• Lần trước – LuatVietnam 29/1/2022: Nghị định 15/2022/NĐ-CP, giảm thuế GTGT từ 1/2/2022 đến 31/12/2022; VnEconomy 29/1/2023: CPI tháng 1/2023 (Tổng cục Thống kê)\n"
      "• Em tự tính: giả định người bán giữ nguyên giá chưa thuế; tiền chi tiêu của gia đình và của quán là giả định. Mốc A/B/C là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-01', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Kiểm lại ngày 31/12 trước khi đăng: có nghị quyết gia hạn giảm thuế GTGT phút chót không (nếu có thì KHÔNG đăng); thuế xăng dầu đã chốt chưa; giá điện có đổi không',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['thuế VAT 10% 2027', 'thuế giá trị gia tăng 2027', 'VAT 8% hết hạn', 'thuế VAT 8% lên 10%', 'Nghị quyết 204/2025/QH15', 'hoá đơn tiền điện 2027', 'thuế hộ kinh doanh 2027', 'giá cả Tết 2027', 'chứng khoán Huy Nguyễn'],
    bia_hook=['TRƯỚC 8%', 'NAY 10%'], badge='THUẾ VAT TỪ 1/1/2027', bia_anh=HCM,
    bia_hook_b=['1 TRIỆU ĐỒNG', 'THÊM MẤY ĐỒNG?'], badge_b='HOÁ ĐƠN THÁNG 1/2027',
    bia_hook_c=['HOÁ ĐƠN 2027', 'ĐẮT HƠN MẤY?'], badge_c='HẾT HẠN GIẢM THUẾ',
    reel_hook='THUẾ VAT 8% LÊN 10%|NHÀ MÌNH THÊM BAO NHIÊU???',
    fb_post=("Từ 1/1/2027, thuế VAT của nhiều hàng hoá, dịch vụ từ 8% trở lại 10% vì hết hạn giảm.\n"
             "👉 Nhà tiêu 7 triệu mỗi tháng có thêm đúng 140 nghìn?\n👉 Quán cơm nhỏ có phải tăng giá?\n"
             "Ba chi tiết và một phép thử 5 phút với hoá đơn nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: THUẾ VAT TRỞ LẠI 10%% TỪ 1/1/2027 – HOÁ ĐƠN NHÀ MÌNH (NV1 26/12/2026). %d cảnh 3D.\n" % n3 +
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
