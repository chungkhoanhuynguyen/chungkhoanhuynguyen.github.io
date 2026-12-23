# -*- coding: utf-8 -*-
# NV1 24/12/2026 – VIDEO DÀI kênh chính "Lương Tối Thiểu Vùng 2027: 4,73 Lên 5,08 Triệu, Ai Thật Sự Được Tăng?" (KEY CH2912LG, lô 20261224_0101, đăng thứ Ba 29/12/2026 07:00)
# Góc: PHIẾU LƯƠNG THÁNG 1/2027 của hai vợ chồng công nhân (chị Thơm may, anh Lực điện tử, Bắc Ninh vùng II): "lương sàn tăng" khác "lương mình tăng"; phần trừ bảo hiểm; tiền trọ, ăn uống.
#   Không so nước ngoài (khác CH2412LT), không lặp CH1012LT (một người ở ghép, điện trọ, mức sống tối thiểu).
# Nguồn (đã mở trang gốc 24/12/2026):
#  - VietnamPlus 3/11/2026 14:13: Nghị định 399/2026/NĐ-CP (thay NĐ 293/2025), hiệu lực 1/1/2027; tháng: I 5.310.000->5.700.000 (+390k), II 4.730.000->5.080.000 (+350k),
#    III 4.140.000->4.450.000 (+310k), IV 3.700.000->4.040.000 (+340k); giờ II 22.700->24.400. Là "mức lương thấp nhất làm cơ sở để thỏa thuận và trả lương";
#    thỏa thuận có lợi hơn cho NLĐ tiếp tục thực hiện; NSDLĐ rà soát, không được cắt giảm chế độ làm thêm giờ, làm đêm, bồi dưỡng bằng hiện vật.
#  - Nhân Dân 3/11/2026 17:45: NĐ 399/2026 ký 2/11/2026 (Phó Thủ tướng); tăng 310.000–390.000 đồng; bình quân 7,8%.
#  - Luật sư Việt Nam (lsvn.vn) 4/11/2026: theo NĐ 399/2026, TP Bắc Ninh không có vùng I; vùng II gồm Kinh Bắc, Từ Sơn, Quế Võ, Việt Yên, Nếnh, Yên Phong, Tiên Du...
#  - LuatVietnam 23/7/2026: NLĐ đóng 10,5% = 8% quỹ hưu trí (BHXH) + 1,5% BHYT + 1% BHTN (Điều 32 Luật BHXH 2024).
#  - VnEconomy 27/6/2025: Điều 7 NĐ 158/2025 – lương đóng BHXH = mức lương theo công việc/chức danh + phụ cấp lương + khoản bổ sung khác; khoản phụ thuộc năng suất,
#    quá trình làm việc, chất lượng công việc không tính.
#  - Đại biểu Nhân dân 3/12/2026 11:27 (Cục Thống kê): bình quân 11 tháng 2026 so cùng kỳ: hàng ăn và dịch vụ ăn uống +4,35%; nhà ở, điện nước, chất đốt, VLXD +6,64%.
#    Thị trường Tài chính Tiền tệ 3/12/2026: CPI bình quân 11 tháng 2026 +4,44%.
#  - Cục Thống kê (nso.gov.vn) 3/10/2026, thông cáo giá 9 tháng 2026: chỉ số giá nhà ở thuê bình quân 9 tháng +4,91% (số mới nhất có công bố riêng về giá thuê).
#  - Lần trước: Thị trường Tài chính Tiền tệ 20/11/2019: NĐ 90/2019/NĐ-CP, từ 1/1/2020 vùng II 3.710.000->3.920.000 (+210k); bốn vùng tăng 150.000–240.000.
#    Nhà đầu tư 15/12/2019: "Không phải tất cả người lao động đều được tăng lương khi lương tối thiểu vùng tăng từ ngày 1/1/2020" – chỉ người dưới mức mới (và nhóm qua đào tạo nghề).
# Em tự tính (python): 5,08/4,73 - 1 = 7,4%; 350.000 x 10,5% = 36.750; 350.000 - 36.750 = 313.250 (về tay thêm);
#   Thơm tháng 11: 4.730.000 + 2.500.000 - 496.650 = 6.733.350; Lực: 5.600.000 + 2.400.000 - 588.000 = 7.412.000;
#   chủ trọ +100.000/1.500.000 = 6,7%; tháng 1: 313.250 - 100.000 = 213.250; SAU 12 THÁNG nếu ăn uống giữ nhịp +4,35%/năm (bình quân 11T/2026): 4.000.000 x 4,35% = 174.000 -> 313.250 - 100.000 - 174.000 = 39.250;
#   ví dụ lương HĐ 4.900.000 -> 5.080.000 = +180.000. Anh Lực nhẩm 2 x 350.000 = 700.000.
# Chị Thơm, anh Lực, anh Cường, chủ trọ là nhân vật minh hoạ; mọi số của gia đình (lương HĐ, tăng ca, phòng 1,5 triệu, ăn uống 4 triệu) là giả định.
#   Chỉ tính phần lương hợp đồng; tăng ca tính theo lương giờ mới nên cũng tăng -> số về tay thật cao hơn 313.250 nếu có tăng ca.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261224_0101'
KEY = 'CH2912LG'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
KCN = 'File:Song Cong 1 Industrial Park 1.jpg'
KCN2 = 'File:Haiphong industrial park and docks in 2015 02.jpg'
CHO = 'File:Hanoi - Vegetables for sale.jpg'
COM = 'File:White_rice_at_a_restaurant.jpg'
XE = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
PHO = 'File:Old Quarter street scene, Hanoi (9) (38441045676).jpg'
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

THOM = 'linh'; LUC = 'hung'; CUONG = 'cuong'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('TỪ 1/1/2027 VÙNG II', '4,73 LÊN 5,08 TRIỆU'), cols=CC, noti=dict(gio='21:05', ngay='Thứ Sáu 25/12', items=[
        ('Thông báo', 'Phòng nhân sự xưởng may', 'Từ 1/1/2027 lương tối thiểu vùng II: 5.080.000 đồng/tháng', G_),
        ('Tin nhắn', 'Anh Lực', 'Hai vợ chồng mỗi người thêm 350 nghìn nhé!', V_)]),
      say=("Tháng Một tới, phiếu lương nhà anh chị sẽ thêm bao nhiêu tiền? "
           "Tối thứ Sáu, chị Thơm, ba mươi hai tuổi, công nhân may ở Bắc Ninh, đọc thông báo của phòng nhân sự. Từ mùng một tháng Một, lương tối thiểu vùng hai lên năm triệu tám mươi nghìn đồng. "
           "Chồng chị, anh Lực, công nhân điện tử, nhắn ngay: hai vợ chồng, mỗi người thêm ba trăm năm mươi nghìn.")),
 dict(k='bignum', short=True, anh=KCN, cap=('ANH LỰC NHẨM: CẢ NHÀ THÊM', '700 NGHÌN MỖI THÁNG?'), cols=CR,
      value=700000, fmt='{:,.0f}', unit=' ĐỒNG?', top='PHÉP NHẨM CỦA ANH LỰC: 2 NGƯỜI X 350 NGHÌN', sub='Sàn vùng II tăng 350 nghìn · Nghị định 399/2026', col=V_,
      say=("Anh Lực nhẩm: cả nhà thêm bảy trăm nghìn mỗi tháng. "
           "Nhưng đếm bằng cách khác, con số đổi hẳn. "
           "Cuối phim có phép thử năm phút để anh chị tự soi phiếu lương nhà mình.")),
 D3('pk', (THOM, 'dienthoai', 'smile'), (LUC, 'noi', 'smile'), 'TỐI THỨ SÁU 25/12 · PHÒNG TRỌ, BẮC NINH', ('"BẢY TRĂM NGHÌN MỖI THÁNG', 'TẾT NÀY GỬI BÀ THÊM"'),
    ("Hai vợ chồng thuê một phòng trọ gần khu công nghiệp, con gái năm tuổi gửi bà ngoại ở quê. "
     "Anh Lực bảo: từ tháng Một, tháng nào cũng gửi bà thêm được. "
     "Chị Thơm lấy hai tờ phiếu lương tháng Mười Một trong ngăn kéo ra, định so cho chắc.")),
 dict(k='checklist', anh=KCN2, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Một dòng trên phiếu anh Lực', V_), ('2. Dòng trừ trên phiếu chị Thơm', V_), ('3. Tờ giấy chủ trọ dán ở cửa', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, một dòng trên phiếu lương của anh Lực. "
           "Hai, một dòng khoản trừ trên phiếu lương của chị Thơm. Ba, tờ giấy chủ trọ dán ở cửa phòng.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Lương tối thiểu vùng tăng bao nhiêu?', cap=('NGHỊ ĐỊNH 399/2026/NĐ-CP', 'ÁP DỤNG TỪ 1/1/2027'), cols=CC, moc=True, giay=dict(
        tieu_de='LƯƠNG TỐI THIỂU THÁNG TỪ 1/1/2027', so='NĐ 399/2026/NĐ-CP ký 2/11/2026 · VietnamPlus, Nhân Dân 3/11/2026', dau='TIN THẬT', dieu=[
        ('Vùng I', '5.310.000 LÊN 5.700.000'), ('Vùng II', '4.730.000 LÊN 5.080.000'), ('Vùng III', '4.140.000 LÊN 4.450.000'), ('Vùng IV', '3.700.000 LÊN 4.040.000')]),
      say=("Lương tối thiểu vùng là mức lương thấp nhất doanh nghiệp được trả cho người làm theo hợp đồng lao động, chia bốn vùng theo nơi làm việc. "
           "Chính phủ ký Nghị định ba trăm chín mươi chín ngày mùng hai tháng Mười Một, áp dụng từ mùng một tháng Một năm hai nghìn không trăm hai mươi bảy.")),
 dict(k='text', anh=KCN, cap=('MỖI THÁNG TĂNG THÊM', '310 ĐẾN 390 NGHÌN ĐỒNG'), cols=CC,
      say=("Tùy vùng, mức sàn mỗi tháng tăng từ ba trăm mười nghìn đến ba trăm chín mươi nghìn đồng. "
           "Vùng một là các đô thị lớn, vùng bốn là nơi có mức thấp nhất; mức cụ thể từng vùng, anh chị xem trên thẻ.")),
 dict(k='noti', cap=('BẮC NINH KHÔNG CÓ VÙNG I', 'VIỆT YÊN, NẾNH, QUẾ VÕ: VÙNG II'), cols=CC, moc=True, noti=dict(gio='21:30', ngay='Thứ Sáu 25/12', items=[
        ('Tin tức', 'Tóm tắt theo Luật sư Việt Nam · 4/11/2026', 'Theo NĐ 399/2026, Bắc Ninh không có vùng I; Kinh Bắc, Từ Sơn, Quế Võ, Việt Yên, Nếnh, Yên Phong... thuộc vùng II', V_),
        ('Tin nhắn', 'Anh Lực', 'Xưởng anh với xưởng em đều vùng II', G_)]),
      say=("Chỗ hai vợ chồng làm, phường Việt Yên và phường Nếnh, đều thuộc vùng hai. Bắc Ninh không có vùng một. "
           "Vùng hai tăng ba trăm năm mươi nghìn, tức khoảng bảy phẩy bốn phần trăm.")),
 dict(k='giay', cap=('SỔ CHI THÁNG 11 NHÀ CHỊ THƠM', 'PHÒNG 1,5 TRIỆU, ĂN UỐNG 4 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='SỔ CHI CỦA CHỊ THƠM (VÍ DỤ GIẢ ĐỊNH)', so='Hai vợ chồng ở trọ · con gửi bà ngoại', dau='SỔ TAY', dieu=[
        ('Tiền phòng trọ', '1.500.000 Đ'), ('Ăn uống hai người', '4.000.000 Đ'), ('Gửi bà nuôi cháu', '3.000.000 Đ')]),
      say=("Điều này nghĩa là gì với túi tiền anh chị? Trước hết xem tiền phòng, tiền ăn đang chiếm bao nhiêu. "
           "Sổ chi của chị Thơm, em giả định: phòng trọ một triệu năm trăm nghìn, ăn uống hai người bốn triệu mỗi tháng. Còn tiền gửi bà nuôi cháu, anh chị xem trên thẻ.")),
 dict(k='noti', cap=('11 THÁNG 2026: GIÁ CẢ TĂNG 4,44%', 'ĂN UỐNG TĂNG 4,35%'), cols=CR, moc=True, noti=dict(gio='19:40', ngay='Thứ Năm 3/12', items=[
        ('Tin tức', 'Tóm tắt theo Thị trường Tài chính Tiền tệ · 3/12/2026', 'Cục Thống kê: CPI bình quân 11 tháng năm 2026 tăng 4,44% so với cùng kỳ', V_),
        ('Tin tức', 'Tóm tắt theo Đại biểu Nhân dân · 3/12/2026', 'Bình quân 11 tháng: hàng ăn và dịch vụ ăn uống tăng 4,35%', R_)]),
      say=("Đầu tháng Mười Hai, Cục Thống kê công bố: bình quân mười một tháng, giá tiêu dùng tăng hơn bốn phẩy bốn phần trăm so với cùng kỳ. "
           "Riêng nhóm hàng ăn và dịch vụ ăn uống tăng hơn bốn phẩy ba phần trăm.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Hai tờ phiếu lương', cap=('PHIẾU LƯƠNG CHỊ THƠM', 'LƯƠNG HỢP ĐỒNG 4,73 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='PHIẾU LƯƠNG THÁNG 11 · CHỊ THƠM (VÍ DỤ GIẢ ĐỊNH)', so='Xưởng may, phường Việt Yên · vùng II', dau='VÍ DỤ', dieu=[
        ('Mức lương theo hợp đồng', '4.730.000'), ('Tăng ca, chuyên cần', '2.500.000'), ('Trừ bảo hiểm', '496.650'), ('Thực nhận', '6.733.350')]),
      say=("Phiếu lương tháng Mười Một của chị Thơm, em giả định: mức lương theo hợp đồng bốn triệu bảy trăm ba mươi nghìn, đúng bằng sàn vùng hai năm nay. "
           "Cộng tăng ca, chuyên cần, trừ bảo hiểm, chị nhận khoảng sáu triệu bảy trăm ba mươi nghìn đồng.")),
 dict(k='giay', cap=('PHIẾU LƯƠNG ANH LỰC', 'LƯƠNG HỢP ĐỒNG 5,6 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='PHIẾU LƯƠNG THÁNG 11 · ANH LỰC (VÍ DỤ GIẢ ĐỊNH)', so='Xưởng điện tử, phường Nếnh · vùng II', dau='VÍ DỤ', dieu=[
        ('Mức lương theo hợp đồng', '5.600.000'), ('Phụ cấp, tăng ca', '2.400.000'), ('Trừ bảo hiểm', '588.000'), ('Thực nhận', '7.412.000')]),
      say=("Phiếu của anh Lực: mức lương theo hợp đồng năm triệu sáu trăm nghìn, vì anh đã làm ở chuyền điện tử sáu năm. "
           "Thực nhận khoảng bảy triệu bốn trăm nghìn đồng. Để dễ so, em chỉ tính phần lương hợp đồng, chưa tính tăng ca.")),
 D3('cf', (LUC, 'noi', 'smile'), (CUONG, 'noi', 'smile'), 'SÁNG THỨ BẢY 26/12 · QUÁN CÀ PHÊ CỔNG KHU CÔNG NGHIỆP', ('"ĐỢI PHIẾU THÁNG MỘT', 'RỒI HẴNG KHOE, CHÚ Ạ"'),
    ("Sáng thứ Bảy, anh Lực ngồi quán cà phê trước cổng khu công nghiệp với anh Cường, tổ trưởng, làm ở xưởng mười hai năm. "
     "Anh Lực khoe cả nhà sắp thêm bảy trăm nghìn. Anh Cường chỉ cười: đợi phiếu tháng Một rồi hẵng khoe, chú ạ.")),
 D3('cf', (LUC, 'dienthoai', 'worried'), (CUONG, 'noi', 'smile'), 'SÁNG THỨ BẢY 26/12 · QUÁN CÀ PHÊ CỔNG KHU CÔNG NGHIỆP', ('"PHIẾU CỦA ANH THÌ SAO', 'ANH CŨNG CHƯA BIẾT"'),
    ("Anh Lực hỏi lại, phiếu của anh Cường có thêm không. Anh Cường chỉ cười, không nói gì thêm. "
     "Anh Lực chụp lại phiếu lương của mình, gửi vợ."), nguoc=True),
 dict(k='text', anh=XE, cap=('CA SÁNG THỨ BẢY', 'HAI NGƯỜI, HAI TỜ PHIẾU'), cols=CC,
      say=("Cùng một nghị định, hai tờ phiếu lương, và một câu hỏi chưa ai trả lời.")),
 D3('nh', (THOM, 'noi', 'smile'), (LUC, 'noi', 'smile'), 'SÁNG THỨ BẢY 26/12 · QUẦY GIAO DỊCH GẦN KHU TRỌ', ('"MỞ GÓI GỬI GÓP', 'BẢY TRĂM NGHÌN MỖI THÁNG"'),
    ("Sáng thứ Bảy, chị Thơm ra quầy giao dịch gần khu trọ, hỏi gói gửi góp hằng tháng để dành học phí cho con. "
     "Anh Lực đến sau, đề nghị gửi đúng bảy trăm nghìn mỗi tháng, bằng phần tăng lương."), nv=True),
 D3('nh', (THOM, 'dienthoai', 'worried'), (LUC, 'noi', 'worried'), 'SÁNG THỨ BẢY 26/12 · QUẦY GIAO DỊCH GẦN KHU TRỌ', ('"ĐỢI PHIẾU THÁNG MỘT', 'RỒI MÌNH MỚI KÝ, ANH"'),
    ("Chị Thơm cầm tờ đăng ký, ngập ngừng. Chị bảo đợi cầm phiếu lương tháng Một rồi hãy ký, kẻo đăng ký mức góp mà tháng nào cũng phải rút ra. "
     "Hai vợ chồng về, đến cửa phòng thì thấy chủ trọ vừa dán một tờ giấy."), nguoc=True, nv=True),
 dict(k='giay', cap=('THÔNG BÁO CỦA CHỦ TRỌ', 'TỪ 1/1/2027 PHÒNG 1,6 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='THÔNG BÁO GỬI CÁC PHÒNG (TRUYỆN MINH HOẠ)', so='Dán cửa ngày 26/12', dau='CHỦ TRỌ', dieu=[
        ('Tiền phòng từ 1/1/2027', '1.600.000 Đ'), ('Lý do chủ trọ ghi', 'LƯƠNG CÔNG NHÂN ĐÃ TĂNG')]),
      say=("Tờ giấy ghi: từ mùng một tháng Một, tiền phòng lên một triệu sáu trăm nghìn, vì lương công nhân đã tăng. "
           "Anh Lực đứng lặng một lúc, rồi rút điện thoại ra tính lại.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: tháng Một năm 2020', cap=('MỘT LẦN TĂNG TỪ 1/1: NĂM 2020', 'VÙNG II 3,71 LÊN 3,92 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · LƯƠNG TỐI THIỂU TỪ 1/1/2020', so='NĐ 90/2019/NĐ-CP · Thị trường Tài chính Tiền tệ 20/11/2019', dau='LẦN TRƯỚC', dieu=[
        ('Vùng II', '3.710.000 LÊN 3.920.000'), ('Bốn vùng tăng', '150.000 ĐẾN 240.000 Đ'), ('Nghị định', '90/2019/NĐ-CP')]),
      say=("Năm nay lương sàn cũng đã tăng từ mùng một tháng Một. Em lùi xa hơn, về một lần tăng đầu năm cách đây bảy năm: năm hai nghìn không trăm hai mươi. "
           "Vùng hai khi ấy thêm hai trăm mười nghìn đồng mỗi tháng.")),
 dict(k='giay', cap=('NĂM 2020: KHÔNG PHẢI AI', 'CŨNG ĐƯỢC TĂNG LƯƠNG'), cols=CC, moc=True, giay=dict(
        tieu_de='BÀI HỌC TỪ PHIẾU LƯƠNG NĂM 2020', so='Tạp chí Nhà đầu tư 15/12/2019', dau='LẦN TRƯỚC', dieu=[
        ('Tin cũ, trước đợt tăng 1/1/2020', 'KHÔNG PHẢI AI CŨNG ĐƯỢC TĂNG'), ('Bài nêu rõ', 'NHÓM NÀO ĐƯỢC, NHÓM NÀO KHÔNG')]),
      say=("Ngay trước đợt tăng ấy, tạp chí Nhà đầu tư đã viết: không phải tất cả người lao động đều được tăng lương khi lương tối thiểu vùng tăng. "
           "Nhiều người năm ấy mở phiếu lương tháng Một, thấy dòng lương hợp đồng vẫn y nguyên. Nhóm nào được, nhóm nào không, em để tới chương ghép chi tiết.")),
 dict(k='checklist', anh=COM, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: áp dụng từ ngày 1/1', V_), ('Giống: chia 4 vùng lương', V_), ('Khác: vùng tính theo xã, phường', G_), ('Khác: Việt Yên nay ở Bắc Ninh', G_)],
      say=("Hai điểm giống: cả hai lần đều áp dụng từ mùng một tháng Một, và đều chia bốn vùng lương. "
           "Hai điểm khác: nay không còn cấp huyện, vùng lương xếp theo từng xã, phường. "
           "Và năm hai nghìn không trăm hai mươi, khu Việt Yên còn thuộc Bắc Giang, nay đã thuộc Bắc Ninh, nên phải tra đúng phường nơi xưởng đặt.")),
 D3('pk', (THOM, 'noi', 'worried'), (LUC, 'noi', 'worried'), 'TỐI THỨ BẢY 26/12 · PHÒNG TRỌ', ('BA CÂU HỎI', 'TRÊN MẶT SAU TỜ PHIẾU LƯƠNG'),
    ("Tối đó, chị Thơm viết ba câu lên mặt sau tờ phiếu lương. Phiếu của anh Lực tháng Một có chắc thêm ba trăm năm mươi nghìn? "
     "Phiếu của chị thêm ba trăm năm mươi nghìn, nhưng về tay bao nhiêu? Và tiền phòng tăng, có đúng là vì lương?")),
 # ---- Chương 4
 D3('vp', HUY, (LUC, 'noi', 'worried'), 'CHIỀU CHỦ NHẬT 27/12 · VĂN PHÒNG', ('"NHÀ EM THÊM', 'BẢY TRĂM NGHÌN THẬT KHÔNG ANH?"'),
    ("Chiều Chủ nhật, hai vợ chồng ghé văn phòng em. Anh Lực hỏi thẳng: nhà em tháng Một thêm bảy trăm nghìn, đúng không anh? "
     "Em bảo anh chị đặt ba câu hỏi cạnh ba chi tiết, theo đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (LUC, 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG LƯƠNG HỢP ĐỒNG CỦA ANH LỰC', ('CHI TIẾT 1: 5,6 TRIỆU', 'ĐÃ CAO HƠN SÀN MỚI 5,08'),
    ("Chi tiết một, dòng mức lương theo hợp đồng của anh Lực: năm triệu sáu trăm nghìn, đã cao hơn sàn mới năm triệu tám mươi nghìn. "
     "Theo nghị định, lương tối thiểu là mức thấp nhất làm cơ sở để thỏa thuận trả lương, và thỏa thuận có lợi hơn cho người lao động thì tiếp tục giữ. "
     "Nghị định không buộc nâng mức lương của anh. Tăng hay không là do công ty. Anh xem quy chế lương, tức bảng công ty quy định bậc nào lương bao nhiêu. Anh xem cả thỏa ước lao động tập thể, tức bản thỏa thuận chung giữa công ty với công đoàn. "
     "Công đoàn là tổ chức đại diện cho người lao động ngay trong công ty."), nguoc=True),
 dict(k='giay', cap=('LƯƠNG SÀN TĂNG', 'CHƯA CHẮC LƯƠNG ANH CHỊ TĂNG'), cols=CC, moc=True, giay=dict(
        tieu_de='AI CHẮC CHẮN ĐƯỢC KÉO LÊN? (VÙNG II)', so='NĐ 399/2026 theo VietnamPlus 3/11/2026 · ví dụ 4,9 triệu là em tính', dau='TIN THẬT', dieu=[
        ('Lương hợp đồng dưới 5.080.000', 'NÂNG ÍT NHẤT BẰNG SÀN MỚI'), ('Ví dụ đang 4.900.000 (em tính)', 'CHỈ THÊM 180.000'), ('Từ 5.080.000 trở lên', 'DO CÔNG TY, THỎA ƯỚC')]),
      say=("Người được kéo lên chắc chắn là người có lương hợp đồng thấp hơn sàn mới, và chỉ kéo lên tới sàn. "
           "Ai đang bốn triệu chín trăm nghìn thì chỉ thêm một trăm tám mươi nghìn. "
           "Nghị định cũng cấm doanh nghiệp cắt chế độ tăng ca, làm đêm để bù vào phần lương sàn tăng.")),
 D3('vp', HUY, (THOM, 'noi', 'worried'), 'CHI TIẾT 2 · DÒNG TRỪ BẢO HIỂM CỦA CHỊ THƠM', ('CHI TIẾT 2: 8% + 1,5% + 1%', 'BẰNG 10,5% LƯƠNG ĐÓNG BẢO HIỂM'),
    ("Chi tiết hai, dòng trừ bảo hiểm trên phiếu chị Thơm. Người lao động đóng tổng cộng mười phẩy năm phần trăm cho ba thứ: bảo hiểm xã hội, bảo hiểm y tế, bảo hiểm thất nghiệp. Từng phần anh chị xem trên thẻ. "
     "Mức ấy tính trên lương đóng bảo hiểm, tức phần lương ghi trong hợp đồng dùng để tính tiền bảo hiểm: mức lương, phụ cấp lương, khoản bổ sung, không gồm tiền tăng ca. "
     "Lương hợp đồng của chị lên ba trăm năm mươi nghìn thì tiền trừ cũng tăng theo."), nguoc=True),
 dict(k='bars', anh=KCN2, cap=('SÀN TĂNG 350 NGHÌN', 'VỀ TAY THÊM 313.250 ĐỒNG'), cols=CC, moc=True,
      top='PHẦN TĂNG TRÊN PHIẾU LƯƠNG THÁNG 1 CỦA CHỊ THƠM, NGHÌN ĐỒNG · EM TỰ TÍNH, VÍ DỤ GIẢ ĐỊNH',
      bars=[('Lương sàn tăng', 350, V_, '350 NGHÌN'), ('Trừ thêm 10,5%', 36.75, R_, '36.750 Đ'), ('Về tay thêm', 313.25, G_, '313.250 Đ')],
      say=("Ba trăm năm mươi nghìn, trừ thêm gần ba mươi bảy nghìn, chị Thơm về tay thêm khoảng ba trăm mười ba nghìn đồng. "
           "Phần trừ ấy không mất đi: nó vào quỹ hưu trí và thẻ bảo hiểm y tế của chính chị.")),
 D3('vp', HUY, (THOM, 'noi', 'worried'), 'CHI TIẾT 3 · TỜ GIẤY CHỦ TRỌ', ('CHI TIẾT 3: GIÁ THUÊ NHÀ', '9 THÁNG TĂNG 4,91%'),
    ("Chi tiết ba, tờ giấy chủ trọ. Phòng từ một triệu năm trăm nghìn lên một triệu sáu trăm nghìn là tăng khoảng sáu phẩy bảy phần trăm. "
     "Theo Cục Thống kê, chỉ số giá nhà ở thuê bình quân chín tháng năm nay tăng gần bốn phẩy chín phần trăm. "
     "Nghị định lương không nói gì về giá trọ. Lý do vì lương tăng là của chủ trọ, không phải của nghị định."), nguoc=True),
 dict(k='giay', cap=('SAU 12 THÁNG (EM TÍNH)', 'CÒN DƯ KHOẢNG 40 NGHÌN'), cols=CR, moc=True, giay=dict(
        tieu_de='THÁNG 1/2027 VÀ SAU 12 THÁNG · NHÀ CHỊ THƠM (EM TÍNH)', so='Ăn uống giữ nhịp tăng bình quân 11 tháng 2026 · chỉ tính lương hợp đồng', dau='EM TÍNH', dieu=[
        ('Tháng 1: hai phiếu về tay thêm', '+313.250 Đ'), ('Tháng 1: tiền phòng tăng', '-100.000 Đ'), ('Sau 12 tháng: ăn uống 4 tr x 4,35%', '-174.000 Đ'), ('Còn dư sau 12 tháng', 'KHOẢNG 39.000 Đ')]),
      say=("Ghép ba chi tiết vào sổ. Tháng Một, cả nhà về tay thêm khoảng ba trăm mười ba nghìn, còn tiền phòng thêm một trăm nghìn ngay. "
           "Giá ăn uống một năm qua tăng hơn bốn phẩy ba phần trăm; giữ nhịp ấy, sau một năm tiền ăn đắt thêm khoảng một trăm bảy mươi tư nghìn mỗi tháng. "
           "Khi ấy phần dư chỉ còn khoảng ba mươi chín nghìn đồng mỗi tháng.")),
 D3('vp', HUY, (LUC, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA ANH LỰC', ('KHÔNG PHẢI 700 NGHÌN', 'MÀ KHOẢNG 313 NGHÌN'),
    ("Vậy em trả lời thẳng câu anh Lực hỏi. Tháng Một, hai tờ phiếu cộng lại thêm khoảng ba trăm mười ba nghìn, không phải bảy trăm nghìn, nếu công ty anh Lực giữ nguyên lương. "
     "Nếu chị có tăng ca, phần tăng ca cũng tăng theo lương giờ mới, nên con số thật cao hơn ba trăm mười ba nghìn; em chỉ tính phần lương hợp đồng. "
     "Điều này nghĩa là gì với túi tiền anh chị? Phần tăng lương là có thật, nhưng phần dư phải đếm sau khi trừ hết.")),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường cho nhà chị Thơm', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO PHIẾU LƯƠNG THÁNG MỘT'), cols=CC, moc=True,
      cards=[('HỎI PHÒNG NHÂN SỰ', 'Lương anh Lực có nâng?', 'Xem quy chế, thỏa ước'), ('NÓI CHUYỆN CHỦ TRỌ', 'Đưa chỉ số giá thuê nhà', 'Xin tăng ít hơn'), ('TÁCH PHẦN DƯ NGAY', 'Ngày lương tách ra trước', 'Rồi mới chi tiêu')],
      say=("Em không chọn thay nhà chị Thơm. Một, anh Lực hỏi phòng nhân sự và công đoàn: quy chế lương có nâng cả bậc trên sàn không. "
           "Hai, nói chuyện với chủ trọ, đưa chỉ số giá thuê nhà, xin tăng ít hơn. "
           "Ba, ngày nhận lương, tách phần dư ra trước, rồi mới tiêu.")),
 dict(k='call', cap=('"TẾT NÀY CON GỬI', 'NHƯ CŨ, MẸ Ạ"'), cols=CC, moc=True, call=dict(ten='Mẹ (quê)', phu='Đang gọi', mau=G_, loi=[
        'Tết này con gửi như cũ mẹ ạ', 'Đợi phiếu lương tháng Một', 'Rồi con mới tính gửi thêm']),
      say=("Tối Chủ nhật, chị Thơm gọi về cho mẹ: Tết này vẫn gửi như cũ. Đợi cầm phiếu lương tháng Một, chị mới tính chuyện gửi thêm, và mới quay lại quầy đăng ký gói gửi góp.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=PHO, cap=('PHÉP THỬ 5 PHÚT', 'DÒNG LƯƠNG HỢP ĐỒNG CỦA ANH CHỊ'), cols=CC, moc=True,
      items=[('A. Thấp hơn sàn mới vùng mình', G_), ('B. Bằng hoặc cao hơn sàn mới', V_), ('C. Không có hợp đồng lao động', R_)],
      say=("Phép thử cho nhà mình: lấy phiếu lương gần nhất, tìm dòng mức lương theo hợp đồng, so với sàn mới của vùng nơi xưởng đặt. "
           "A, thấp hơn sàn mới: chắc chắn được nâng ít nhất bằng sàn. B, bằng hoặc cao hơn: tăng hay không do công ty. "
           "C, không có hợp đồng lao động: nghị định này khó bảo vệ anh chị. Đây là mốc tự soi cho riêng mỗi nhà.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ PHIẾU LƯƠNG THÁNG MỘT'), cols=CC, moc=True,
      items=[('Dòng mức lương theo hợp đồng', V_), ('Dòng trừ bảo hiểm 10,5%', V_), ('Giá thuê nhà, ăn uống tháng tới', V_)],
      say=("Ba điều nên theo dõi. Một, dòng mức lương theo hợp đồng trên phiếu tháng Một. "
           "Hai, dòng trừ bảo hiểm có khớp mười phẩy năm phần trăm. Ba, chỉ số giá thuê nhà và ăn uống Cục Thống kê công bố đầu năm.")),
 D3('pk', (THOM, 'noi', 'relief'), (LUC, 'noi', 'smile'), 'KẾT · TỐI THỨ HAI 28/12 · PHÒNG TRỌ', ('TỜ PHIẾU THÁNG MỘT', 'SẼ ĐƯỢC SOÁT TỪNG DÒNG'),
    ("Tối thứ Hai, anh Lực dán tờ giấy ba câu hỏi lên tường, cạnh lịch. Chị Thơm khoanh tròn ngày nhận lương tháng Một."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'PHIẾU LƯƠNG NHÀ ANH CHỊ'), cols=CC,
      say=("Dòng mức lương theo hợp đồng trên phiếu của anh chị đang ở đâu? "
           "A, thấp hơn sàn mới. B, bằng hoặc cao hơn. Hay C, chưa có hợp đồng lao động? Nếu là B, tháng Một này phiếu lương nhà anh chị sẽ thêm bao nhiêu?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Lương Tối Thiểu Vùng 2027 4,73 Lên 5,08 Triệu: Ai Được Tăng?'
MT = ("Lương tối thiểu vùng tăng từ 1/1/2027 theo Nghị định 399/2026/NĐ-CP: vùng II từ 4,73 lên 5,08 triệu đồng/tháng, mức thấp nhất cả nước 4,04 triệu (vùng IV). "
      "Phiếu lương tháng 1/2027 của hai vợ chồng công nhân thực nhận thêm bao nhiêu? "
      "Chị Thơm, 32 tuổi, công nhân may ở Bắc Ninh, và chồng là anh Lực, công nhân điện tử. Ba chi tiết, một lần trước (1/1/2020) và một phép thử 5 phút. "
      "Phiếu lương, sổ chi của gia đình chị Thơm là ví dụ giả định để minh hoạ cách tính.\n\n"
      "Nguồn số liệu:\n"
      "• VietnamPlus 3/11/2026; Nhân Dân 3/11/2026: Nghị định 399/2026/NĐ-CP (ký 2/11/2026, hiệu lực 1/1/2027, thay NĐ 293/2025) – mức lương tối thiểu tháng 4 vùng, tăng 310.000–390.000 đồng, bình quân 7,8%; quy định áp dụng\n"
      "• Luật sư Việt Nam 4/11/2026: danh mục địa bàn theo Nghị định 399/2026 – Bắc Ninh\n"
      "• LuatVietnam 23/7/2026: tỷ lệ người lao động đóng BHXH, BHYT, BHTN (Điều 32 Luật BHXH 2024)\n"
      "• VnEconomy 27/6/2025: tiền lương đóng BHXH bắt buộc (Điều 7 Nghị định 158/2025/NĐ-CP)\n"
      "• Thị trường Tài chính Tiền tệ 3/12/2026; Đại biểu Nhân dân 3/12/2026 (Cục Thống kê): CPI bình quân 11 tháng 2026, nhóm hàng ăn và dịch vụ ăn uống\n"
      "• Cục Thống kê 3/10/2026: thông cáo giá 9 tháng 2026 (chỉ số giá nhà ở thuê)\n"
      "• Lần trước – Thị trường Tài chính Tiền tệ 20/11/2019: Nghị định 90/2019/NĐ-CP, lương tối thiểu vùng từ 1/1/2020; Nhà đầu tư 15/12/2019: không phải mọi người lao động đều được tăng lương khi lương tối thiểu vùng tăng\n"
      "• Em tự tính: phần về tay = phần lương tăng trừ phần bảo hiểm người lao động đóng trên phần tăng; chỉ tính phần lương hợp đồng (có tăng ca thì phần tăng ca cũng tăng theo lương giờ mới); tiền phòng, ăn uống là giả định; "
      "phần giá ăn uống là khung sau 12 tháng, giả định giữ nhịp tăng bình quân 11 tháng 2026. Mốc A/B/C là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-29', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 29/12 07:00 đã đủ thì chuyển 30/12 07:00 (kiểm lại trước khi đăng: có văn bản sửa NĐ 399/2026 hay hướng dẫn mới về lương đóng BHXH không; Cục Thống kê đã công bố CPI tháng 12/2026 chưa – nếu có thì thay số 11 tháng)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['lương tối thiểu vùng 2027', 'lương tối thiểu vùng', 'Nghị định 399/2026', 'tăng lương tối thiểu 1/1/2027', 'lương tối thiểu vùng II', 'lương công nhân Bắc Ninh', 'phiếu lương', 'tiền đóng bảo hiểm xã hội', 'lương đóng BHXH', 'chứng khoán Huy Nguyễn'],
    bia_hook=['TRƯỚC 4,73TR', 'SAU 5,08TR'], badge='LƯƠNG SÀN TỪ 1/1/2027', bia_anh=HN,
    bia_hook_b=['SÀN TĂNG 350K', 'THẬT KHÔNG???'], badge_b='PHIẾU LƯƠNG THÁNG 1',
    bia_hook_c=['2 PHIẾU LƯƠNG', 'CÙNG TĂNG?'], badge_c='NĐ 399/2026 · VÙNG II',
    reel_hook='LƯƠNG SÀN TĂNG 350 NGHÌN|PHIẾU LƯƠNG THÁNG 1 THÊM BAO NHIÊU???',
    fb_post=("Từ 1/1/2027 lương tối thiểu vùng II lên 5,08 triệu đồng (từ 4,73 triệu), mức thấp nhất cả nước 4,04 triệu – Nghị định 399/2026/NĐ-CP.\n"
             "👉 Hai vợ chồng công nhân ở Bắc Ninh, mỗi người tăng 350 nghìn – phiếu lương tháng 1 thật sự thêm bao nhiêu?\n👉 Lương sàn tăng, lương của anh chị có chắc tăng?\n"
             "Ba chi tiết và một phép thử 5 phút cho phiếu lương nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: LƯƠNG TỐI THIỂU VÙNG 2027 – PHIẾU LƯƠNG THÁNG 1 (NV1 24/12/2026). %d cảnh 3D.\n" % n3 +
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
