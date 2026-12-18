# -*- coding: utf-8 -*-
# NV1 19/12/2026 – VIDEO DÀI kênh chính "Giá xăng từ 25.734 còn 18.044 đồng: Ví mình bớt bao nhiêu?" (KEY CH2012XG, đăng Chủ nhật 20/12/2026 17:00). Mốc truyện 17/12 (thứ Năm) -> 19/12 (thứ Bảy).
# Nguồn (mở trang gốc 19/12/2026):
#  - WTI: Thethao247 31/10/2026 05:32 + Báo Lào Cai 31/10/2026 05:38: phiên 30/10 WTI đóng cửa 104,12 USD/thùng. Thethao247 16/12/2026 06:58: phiên 15/12 WTI 76,08, "thấp nhất bốn tháng".
#    Khớp data/hh_ohlc.json (giá đóng cửa HĐ tương lai WTI, 252 phiên tới 18/12/2026): 30/10 = 104,12; 15/12 = 76,08; 11/12 = 77,20 (10/12 = 81,91); 17/12 = 81,51 (Thanh Niên 18/12/2026 08:49: +4,05%).
#    (Số WiData "75,8 USD ngày 15/12, giảm 25,3% so với tháng" KHÔNG khớp: đóng cửa 15/12 = 76,08; so 13/11 (88,56) chỉ -14,1%; -26,9% là so đỉnh 30/10 – em không dùng số WiData.)
#  - Kỳ 15h thứ Năm 17/12/2026: Tạp chí Công Thương 17/12/2026 15:18 + LuatVietnam 17/12/2026 14:47: E5RON92 <= 17.342 (-586), E10RON95-III <= 18.044 (-689), diesel 22.188 (-1.617);
#    TG bình quân kỳ (10/12–17/12): RON92 92,898 USD/thùng (-3,73%), RON95 96,180 (-4,512 USD, -4,48%), diesel 120,940 (-8,25%); trích quỹ diesel 200 đ/lít, không chi quỹ.
#    LuatVietnam 17/12: Bộ Công Thương đang soạn nghị định kinh doanh xăng dầu mới thay NĐ 83/2014, dự kiến trình Chính phủ trong tháng 12.
#  - Kỳ 15h 19/11/2026 (thứ Năm): moit.gov.vn 19/11/2026 15:08 + Tạp chí Công Thương 19/11: E5 18.576, E10RON95-III 19.100, diesel 26.347; TG bình quân RON92 100,784, RON95 103,216, diesel 148,730.
#  - Kỳ 15h 29/10/2026 (thứ Năm): Tạp chí Công Thương 29/10/2026 14:58: E5 26.027, E10RON95-III 25.734, diesel 30.246; TG bình quân RON95 139,118 USD/thùng (22/10–29/10); không trích, không chi quỹ.
#  - 0h 1/11/2026: VietnamPlus 31/10/2026 23:53 (NQ 45/2026/NQ-CP): thuế TTĐB xăng 0% từ 1/11/2026 đến hết 31/3/2027; E5 24.223 (-1.804), E10RON95-III 24.159 (-1.575).
#  - Thuế khác: Mekong ASEAN 30/9/2026 22:37 + An ninh Thủ đô 1/10/2026 (NQ 43/2026/NQ-CP, 1/10–31/12/2026): thuế BVMT xăng 0 đ/lít; xăng dầu không phải kê khai, tính nộp VAT (theo NQ 19/2026/QH16); thuế NK ưu đãi 0%.
#    KHI HẾT HẠN (nếu không có văn bản mới): LuatVietnam 23/10/2018 (NQ 579/2018/UBTVQH14, từ 1/1/2019) + VnExpress 17/10/2025: BVMT xăng 4.000 đ/lít từ 2027 (2026 mức 2.000 rồi giảm 0);
#    LuatVietnam 8/12/2026: hết giảm 2% VAT 31/12/2026 (NQ 204/2025/QH15), thuế suất 10% từ 1/1/2027; ANTĐ 1/10/2026: TTĐB theo Luật 66/2025: E10 7%. Em tìm 19/12: chưa thấy văn bản gia hạn.
#  - Công thức giá cơ sở: LuatVietnam 9/3/2026 (Điều 38a NĐ 83/2014 bổ sung bởi NĐ 95/2021): giá TG + chi phí về cảng + chi phí kinh doanh định mức + trích quỹ + lợi nhuận định mức + thuế, phí;
#    chi phí kinh doanh định mức và lợi nhuận định mức do Bộ Tài chính công bố hằng năm. Nhân Dân 17/11/2023: NĐ 80/2023 rút kỳ điều hành còn 7 ngày, vào thứ Năm hằng tuần.
#    Bộ Công Thương 29/5/2026 (85 câu hỏi về xăng E10): E10 là hỗn hợp xăng nền và cồn sinh học E100.
#  - Lần trước 2020: VnExpress 21/4/2020 14:36: WTI giao tháng 5 xuống dưới 0 (người bán trả gần 40 USD để có người nhận); xăng thành phẩm Singapore khoảng 25 USD/thùng;
#    ông Nguyễn Việt Sơn, Vụ trưởng Vụ Dầu khí và Than (Bộ Công Thương): giá xăng VN không theo WTI; giá cơ sở bình quân 15 ngày; thuế BVMT RON95 4.000 đ/lít; thuế phí trên 60% giá bán lẻ.
#    moit.gov.vn 28/4/2020 + Thanh Niên 28/4/2020: 15h 28/4/2020 E5RON92 10.942, RON95-III 11.631 đ/lít; TG bình quân RON95 19,735 USD/thùng. Diễn đàn Doanh nghiệp 28/4/2020: lần giảm thứ 8 liên tiếp năm 2020.
# EM TỰ TÍNH: WTI 76,08/104,12 - 1 = -26,9%. E10: 25.734 -> 18.044 = -7.690 đ (-29,9%); trong đó 1.575 đ do TTĐB về 0% (0h 1/11); 24.159 -> 18.044 = -6.115 đ (-25,3%).
#   RON95 TG bình quân 139,118 -> 96,180 = -30,9%. Một tháng (kỳ 19/11 -> 17/12): RON95 TG -6,8%, E10 -5,5%; diesel TG -18,7%, diesel ở cây -15,8%. Kỳ 17/12: RON95 TG -4,48%, E10 -689/18.733 = -3,7%.
#   Ví dụ giả định nhà anh Phong: chạy khoảng 150 km/ngày, xe tiêu khoảng 2 lít/100 km -> 3 lít/ngày x 26 ngày ≈ 80 lít/tháng (làm tròn).
#   80 x 25.734 = 2.058.720 đ; 80 x 18.044 = 1.443.520 đ; bớt 615.200 đ/tháng; phần nhờ thuế TTĐB: 80 x 1.575 = 126.000 đ.
#   50.000 đ / 25.734 = 1,94 lít; 50.000 / 18.044 = 2,77 lít (thêm khoảng 43%). Thu nhập giả định 12 triệu: 1,44/12 = 12% (mốc A/B/C 8% và 15% là mốc tự đặt).
# Phong (41 tuổi, xe ôm công nghệ, Cầu Giấy), Nga (công nhân may), anh Tùng là nhân vật hư cấu. Không nêu tên hãng xăng, ứng dụng xe ôm, ngân hàng. Không dự đoán giá dầu.
import os, sys, json, datetime
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261219_0104'
KEY = 'CH2012XG'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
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

# ---- nến NGÀY dầu WTI từ data/hh_ohlc.json (giá HĐ tương lai, có đủ mở/cao/thấp/đóng) ----
_H = json.load(open(CW + '/data/hh_ohlc.json'))['wti']
WD = [[r['time'], r['open'], r['high'], r['low'], r['close'], r.get('volume', 0)] for r in _H]   # cũ -> mới
assert WD[-1][0] == '2026-12-18' and WD[-1][1] < WD[-1][3]   # phiên 18/12 hỏng OHLC (mở 78,69 < thấp 79,85) -> bỏ, cắt ở 17/12
WD = WD[:-1]; assert WD[-1][0] == '2026-12-17' and all(r[3] <= min(r[1], r[4]) and r[2] >= max(r[1], r[4]) for r in WD[-80:])
_ix = {r[0]: i for i, r in enumerate(WD)}
assert WD[_ix['2026-10-30']][4] == 104.12 and WD[_ix['2026-12-15']][4] == 76.08 and WD[_ix['2026-12-17']][4] == 81.51
N1 = 60; G1 = WD[-N1:]; i1 = lambda d: [r[0] for r in G1].index(d)
N2 = 16; G2 = WD[-N2:]; i2 = lambda d: [r[0] for r in G2].index(d)
assert max(G1, key=lambda r: r[4])[0] == '2026-10-30'

PHONG = 'hung'; NGA = 'trang'; TUNG = 'cuong'
S = [
 dict(k='noti', ch='Mở đầu', cap=('DẦU WTI 30/10: 104 USD', '15/12 CÓ LÚC CÒN 76 USD'), cols=CR, noti=dict(gio='06:40', ngay='Thứ Sáu 18/12', items=[
        ('Tin tức', 'Tóm tắt theo Thethao247, Báo Lào Cai · 31/10/2026', 'Phiên 30/10: dầu WTI đóng cửa 104,12 USD/thùng', R_),
        ('Tin tức', 'Tóm tắt theo Thethao247 · 16/12/2026', 'Phiên 15/12: dầu WTI 76,08 USD/thùng, thấp nhất bốn tháng', G_),
        ('Nhóm tài xế', 'Anh Tùng', 'Dầu rớt thế mà xăng hôm qua bớt có mấy trăm?', V_),
        ('Nhóm tài xế · 23:58 31/10', 'Anh Tùng', 'Nửa đêm nay xăng giảm', V_)]),
      say=("Tiền xăng một tháng nhà anh chị đang hết bao nhiêu? "
           "Sáng thứ Sáu, nhóm tài xế xe ôm công nghệ ở Cầu Giấy chuyền nhau một tin về dầu WTI, loại dầu chuẩn của Mỹ. Cuối tháng mười, giá còn hơn một trăm đô la một thùng. Ngày mười lăm tháng mười hai, chỉ còn khoảng bảy mươi sáu đô la.")),
 dict(k='hook', cap=('30/10 ĐẾN 15/12', 'DẦU WTI MẤT GẦN 27%'), cols=CR, moc=True,
      label='Dầu WTI, USD/thùng – nến ngày, 60 phiên tới 17/12/2026 · giá chốt phiên',
      top='EM TỰ TÍNH TỪ GIÁ CHỐT PHIÊN',
      chart=dict(sym='WTID', weeks=N1, mas=[(10, (255, 196, 0))],
                 circles=[[i1('2026-10-30'), 104.12, '30/10: 104,12 USD', 2.0], [i1('2026-12-15'), 76.08, '15/12: 76,08 USD', 5.0]]),
      say=("Mỗi cây nến là giá một phiên. Vòng thứ nhất, ngày ba mươi tháng mười. Vòng thứ hai, ngày mười lăm tháng mười hai. "
           "Em tự tính, giá dầu thô mất gần hai mươi bảy phần trăm. Câu cả quán hỏi: vậy xăng ở cây giảm bao nhiêu?")),
 D3('cf', (TUNG, 'noi', 'worried'), (PHONG, 'dienthoai', 'worried'), 'SÁNG THỨ SÁU 18/12 · QUÁN CAFE VỈA HÈ', ('"DẦU RỚT GẦN 27%', 'MÀ XĂNG BỚT CÓ MẤY TRĂM?"'),
    ("Ở quán cafe vỉa hè, anh Tùng đập tay xuống bàn: dầu rớt gần hai mươi bảy phần trăm mà chiều qua xăng chỉ bớt sáu trăm tám mươi chín đồng. "
     "Nhưng em mở bảng giá từng kỳ, và thấy chuyện ngược lại.")),
 dict(k='bars', anh=HN, cap=('XĂNG E10 Ở CÂY', 'TỪ CUỐI THÁNG 10 ĐÃ GIẢM GẦN 30%'), cols=CC, moc=True,
      top='GIÁ TRẦN XĂNG E10RON95-III, ĐỒNG/LÍT · TẠP CHÍ CÔNG THƯƠNG 29/10 VÀ 17/12/2026 · EM TỰ TÍNH',
      bars=[('Kỳ 15h 29/10', 25734, R_, '25.734'), ('Kỳ 15h 17/12', 18044, G_, '18.044')],
      say=("Kỳ điều hành là lần Nhà nước chỉnh giá xăng, chiều thứ Năm hằng tuần. Kỳ chiều hai mươi chín tháng mười, giá trần xăng E mười là hơn hai mươi lăm nghìn bảy trăm đồng một lít. Kỳ chiều thứ Năm vừa rồi, hơn mười tám nghìn đồng. "
           "Giảm gần ba mươi phần trăm, trong đó có phần nhờ thuế, chi tiết ba em sẽ nói. Vậy sao cả quán vẫn thấy xăng không giảm? Cuối phim có phép thử năm phút.")),
 D3('pk', (PHONG, 'noi', 'worried'), (NGA, 'noi', 'worried'), 'TỐI THỨ SÁU · NHÀ PHONG Ở CẦU GIẤY', ('"BỚT NHIỀU THẾ', 'SAO NHÀ MÌNH KHÔNG THẤY?"'),
    ("Anh Phong bốn mươi mốt tuổi, chạy xe ôm công nghệ ở Cầu Giấy, Hà Nội. Vợ anh, chị Nga, làm công nhân may. Chiếc xe máy vẫn đang trả góp. "
     "Nghe chồng kể chuyện ở quán, chị Nga hỏi: nếu xăng giảm nhiều thế, mỗi tháng nhà ta bớt được bao nhiêu, và có giữ được lâu không?")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Thói quen đổ tròn 50 nghìn', V_), ('2. Hai chữ trên điện thoại Tùng', V_), ('3. Tin nhắn lúc nửa đêm 31/10', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, thói quen lần nào cũng đổ tròn năm mươi nghìn của anh Phong. "
           "Hai, hai chữ trên màn hình điện thoại anh Tùng. Ba, tin nhắn nhóm tài xế lúc nửa đêm ba mươi mốt tháng mười.")),
 # ---- Chương 1
 D3('cf', (TUNG, 'dienthoai', 'worried'), (PHONG, 'noi', 'smile'), 'SÁNG THỨ SÁU · QUÁN CAFE VỈA HÈ', ('"TIN BÁO DẦU RỚT', 'SAO CÂY XĂNG CHẲNG THẤY?"'),
    ("Anh Tùng giơ điện thoại, hai chữ in đậm ngay đầu bản tin. "
     "Anh Phong thì vẫn đổ xăng như mọi ngày, đưa tờ năm mươi nghìn, không hỏi mấy lít."), ch='Chương 1 – Vì sao cả quán không thấy?'),
 dict(k='giay', cap=('KỲ ĐIỀU HÀNH 15H 17/12', 'XĂNG E10 GIẢM 689 ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ TRẦN TỪ 15H THỨ NĂM 17/12/2026', so='Liên Bộ Công Thương – Tài chính, theo Tạp chí Công Thương 17/12/2026', dau='TIN THẬT', dieu=[
        ('Xăng E10RON95-III', '18.044 Đ/LÍT · GIẢM 689'), ('Áp dụng từ', '15 GIỜ THỨ NĂM 17/12')]),
      say=("Đây là giá trần, tức giá bán lẻ cao nhất được phép, từ ba giờ chiều thứ Năm. "
           "Xăng E mười giảm sáu trăm tám mươi chín đồng một lít.")),
 dict(k='hook', cap=('16 PHIÊN GẦN NHẤT', 'DẦU THÔ KHÔNG ĐI MỘT CHIỀU'), cols=CR, moc=True,
      label='Dầu WTI, USD/thùng – nến ngày, 16 phiên tới 17/12/2026 · giá chốt phiên',
      chart=dict(sym='WTID', weeks=N2, mas=[(5, (255, 196, 0))],
                 circles=[[i2('2026-12-11'), 77.20, '11/12: 77,20 USD', 2.0], [i2('2026-12-17'), 81.51, '17/12: 81,51 USD', 5.0]]),
      say=("Phóng gần mười sáu phiên. Phiên thứ Sáu, ngày mười một tháng mười hai, dầu thô rơi từ gần tám mươi hai xuống hơn bảy mươi bảy đô la. "
           "Nhưng tới phiên thứ Năm, ngày mười bảy, giá lại bật lên hơn tám mươi mốt đô. Em không đoán phiên sau.")),
 dict(k='noti', cap=('THẾ GIỚI TĂNG', 'TRONG NƯỚC VẪN GIẢM'), cols=CC, moc=True, noti=dict(gio='09:05', ngay='Thứ Sáu 18/12', items=[
        ('Tin tức', 'Tóm tắt theo Thanh Niên · 18/12/2026', 'Phiên 17/12: dầu WTI tăng 4,05% lên 81,51 USD/thùng', R_),
        ('Tin tức', 'Tóm tắt theo Thanh Niên · 18/12/2026', 'Trong nước: xăng E10RON95-III giảm 689 đồng/lít', G_)]),
      say=("Sáng thứ Sáu, anh Phong đọc thêm một tin làm cả quán rối hơn: thế giới tăng hơn bốn phần trăm, mà trong nước vẫn giảm.")),
 # ---- Chương 2
 D3('nh', (PHONG, 'noi', 'worried'), None, 'TRƯA THỨ SÁU · QUẦY GIAO DỊCH NGÂN HÀNG', ('KỲ GÓP XE THÁNG 12', 'TIỀN XĂNG BỚT CÓ ĐỠ ĐƯỢC?'),
    ("Trưa thứ Sáu, anh Phong ghé ngân hàng đóng kỳ góp xe tháng mười hai. "
     "Đứng chờ ở quầy, anh nhẩm: nếu xăng thật sự rẻ đi chừng ấy, phần bớt ra có đủ để góp nhanh hơn không?"), nv=True, ch='Chương 2 – Kỳ góp xe ở quầy ngân hàng'),
 dict(k='giay', cap=('TIỀN XĂNG MỘT THÁNG', 'NHÀ ANH PHONG (VÍ DỤ GIẢ ĐỊNH)'), cols=CC, moc=True, giay=dict(
        tieu_de='80 LÍT XĂNG E10 MỖI THÁNG (VÍ DỤ GIẢ ĐỊNH)', so='Giá trần kỳ 29/10 và 17/12/2026 · em tự tính', dau='VÍ DỤ', dieu=[
        ('Theo giá kỳ 29/10 (25.734 đ/lít)', 'KHOẢNG 2,06 TRIỆU ĐỒNG'), ('Theo giá kỳ 17/12 (18.044 đ/lít)', 'KHOẢNG 1,44 TRIỆU ĐỒNG'), ('Nếu cả tháng giữ giá kỳ 17/12, bớt', 'KHOẢNG 615 NGHÌN ĐỒNG')]),
      say=("Em tự tính, giả định anh chạy khoảng một trăm năm mươi cây số một ngày, xe tiêu khoảng hai lít cho một trăm cây số. Hai mươi sáu ngày công, làm tròn tám mươi lít một tháng. "
           "Theo giá cuối tháng mười, tám mươi lít hết khoảng hai triệu không trăm sáu mươi nghìn đồng. Theo giá kỳ này, khoảng một triệu bốn trăm bốn mươi nghìn. Nếu cả tháng giữ giá kỳ này, bớt khoảng sáu trăm mười lăm nghìn đồng.")),
 D3('nh', (PHONG, 'noi', 'worried'), None, 'TRƯA THỨ SÁU · QUẦY GIAO DỊCH NGÂN HÀNG', ('"MUỐN TRẢ TRƯỚC HẠN', 'ANH ĐỌC KỸ ĐIỀU KHOẢN PHÍ"'),
    ("Cô giao dịch viên dặn: muốn trả trước hạn thì đọc kỹ điều khoản phí trong hợp đồng. "
     "Anh Phong vẫn vướng một câu: bớt hơn sáu trăm nghìn mỗi tháng, sao ví anh không thấy dày lên chút nào?"), nv=True, nguoc=True),
 dict(k='chat', cap=('"TIỀN XĂNG THÁNG NÀY', 'EM GHI THẾ NÀO?"'), cols=CC, moc=True, chat=dict(ten='Nga', tv='Đang hoạt động', gio='12:40', mau=G_, msgs=[
        ('me', 'Tiền xăng tháng này em ghi thế nào?'),
        ('Nga', 'Em ghi số lần anh đổ, mỗi lần năm chục'),
        ('Nga', 'Tối về em đếm lại sổ cho')]),
      say=("Anh nhắn hỏi vợ. Chị Nga trả lời: chị chỉ ghi số lần anh đổ, mỗi lần năm chục nghìn, tối về chị đếm lại sổ.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: năm 2020, dầu thô xuống dưới 0', cap=('LẦN TRƯỚC: THÁNG 4/2020', 'DẦU DƯỚI 0, XĂNG VẪN 11.631'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · THÁNG 4 NĂM 2020', so='VnExpress 21/4/2020 · Bộ Công Thương 28/4/2020 · Diễn đàn Doanh nghiệp 28/4/2020', dau='LẦN TRƯỚC', dieu=[
        ('Dầu WTI giao tháng 5/2020', 'CÓ LÚC XUỐNG DƯỚI 0 USD'), ('Xăng RON95-III từ 15h 28/4/2020', '11.631 Đ/LÍT'), ('Năm 2020 tới lúc đó', 'GIẢM 8 LẦN LIÊN TIẾP')]),
      say=("Chuyện này từng xảy ra. Tháng tư năm hai nghìn không trăm hai mươi, có hợp đồng dầu thô WTI xuống dưới không đô la, người bán phải trả tiền để có người nhận hàng. "
           "Vậy mà ở Việt Nam, kỳ hai mươi tám tháng tư năm ấy, xăng RON chín lăm vẫn hơn mười một nghìn sáu trăm đồng một lít, sau tám lần giảm liên tiếp.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: dầu thô lao dốc vài tuần', V_), ('Giống: xăng ở cây giảm nhiều kỳ', V_), ('Khác: kỳ 15 ngày, nay 7 ngày', G_), ('Khác: BVMT 4.000đ (2020), nay 0đ', G_)],
      say=("Hai điểm giống: dầu thô đều lao dốc trong vài tuần, và giá ở cây đều giảm qua nhiều kỳ điều hành. "
           "Hai điểm khác: năm ấy giá tính theo kỳ mười lăm ngày, nay bảy ngày. Và năm ấy, thuế bảo vệ môi trường với xăng RON chín lăm là bốn nghìn đồng một lít, thuế phí chiếm trên sáu mươi phần trăm giá bán lẻ. Nay thuế này đang tạm là không đồng.")),
 D3('pk', (NGA, 'noi', 'smile'), (PHONG, 'noi', 'worried'), 'TỐI THỨ SÁU · NHÀ PHONG', ('"NĂM 2020 XĂNG RẺ', 'MÀ ĐƯỜNG VẮNG KHÁCH"'),
    ("Tối ấy, chị Nga nhắc năm hai nghìn không trăm hai mươi: xăng rẻ thật, mà đường vắng, chẳng có khách. "
     "Chị đếm sổ mà chưa chắc tháng này anh đổ nhiều hay ít lần. Anh Phong quyết định đi hỏi người hiểu số.")),
 # ---- Chương 4
 D3('vp', ('huy', 'chitay', 'smile'), (PHONG, 'noi', 'worried'), 'SÁNG THỨ BẢY 19/12 · VĂN PHÒNG', ('"DẦU GIẢM, XĂNG GIẢM', 'SAO VÍ EM KHÔNG THẤY?"'),
    ("Sáng thứ Bảy, anh Phong ghé văn phòng em. Anh hỏi: xăng giảm gần ba mươi phần trăm, sao ví không thấy, và vì sao chiều thứ Năm xăng chỉ bớt vài trăm? "
     "Em bảo anh nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (PHONG, 'noi', 'worried'), 'CHI TIẾT 1 · TỜ NĂM MƯƠI NGHÌN', ('CHI TIẾT 1: ĐỔ TRÒN 50 NGHÌN', 'GIÁ GIẢM THÌ LÍT TĂNG'),
    ("Chi tiết một, thói quen đổ tròn năm mươi nghìn. Anh trả cùng một số tiền mỗi lần, nên giá giảm không hiện ra ở tờ tiền, mà hiện ra ở số lít trong bình. "
     "Bình đầy hơn, anh đổ thưa hơn, nhưng không ai ngồi đếm số lần."), nguoc=True),
 dict(k='giay', cap=('CÙNG TỜ 50 NGHÌN', 'NAY THÊM KHOẢNG 43% SỐ LÍT'), cols=CC, moc=True, giay=dict(
        tieu_de='50.000 ĐỒNG MUA ĐƯỢC BAO NHIÊU LÍT E10?', so='Giá trần kỳ 29/10 và 17/12/2026 · em tự tính', dau='EM TÍNH', dieu=[
        ('Kỳ 29/10 (25.734 đ/lít)', 'KHOẢNG 1,94 LÍT'), ('Kỳ 17/12 (18.044 đ/lít)', 'KHOẢNG 2,77 LÍT'), ('Cùng số tiền, thêm', 'KHOẢNG 43% SỐ LÍT')]),
      say=("Cuối tháng mười, năm mươi nghìn mua được chưa tới hai lít. Nay được gần hai phẩy tám lít, nhiều hơn khoảng bốn mươi ba phần trăm. "
           "Điều này nghĩa là gì với túi tiền anh chị? Muốn thấy tiền xăng giảm, đừng đếm tiền mỗi lần đổ, hãy cộng tiền xăng cả tháng.")),
 D3('vp', ('huy', 'chitay', 'smile'), (PHONG, 'noi', 'relief'), 'CHI TIẾT 2 · HAI CHỮ "DẦU THÔ"', ('CHI TIẾT 2: HAI CHỮ "DẦU THÔ"', 'CÂY XĂNG BÁN XĂNG ĐÃ LỌC'),
    ("Chi tiết hai, hai chữ dầu thô trên màn hình anh Tùng. Giá ở cây tính theo giá xăng thành phẩm, tức xăng đã lọc xong, lấy bình quân trên thị trường thế giới giữa hai kỳ. "
     "Năm hai nghìn không trăm hai mươi, ông Vụ trưởng Vụ Dầu khí và Than của Bộ Công Thương cũng nói giá xăng Việt Nam không đi theo WTI. Khi WTI xuống dưới không, xăng thành phẩm ở Singapore vẫn khoảng hai mươi lăm đô một thùng.")),
 dict(k='giay', cap=('GIÁ XĂNG RON95 THẾ GIỚI', 'BÌNH QUÂN KỲ, USD/THÙNG'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ THẾ GIỚI BÌNH QUÂN DÙNG TÍNH GIÁ E10', so='Bộ Công Thương, theo Tạp chí Công Thương 29/10 và 17/12/2026', dau='TIN THẬT', dieu=[
        ('Kỳ 29/10/2026', '139,118 USD/THÙNG'), ('Kỳ 17/12/2026', '96,180 USD/THÙNG'), ('Từ kỳ 29/10 tới kỳ 17/12 (em tính)', 'GIẢM 30,9%')]),
      say=("Giá xăng RON chín lăm thế giới, loại dùng pha xăng E mười, kỳ cuối tháng mười bình quân hơn một trăm ba mươi chín đô la một thùng. Kỳ này hơn chín mươi sáu đô. "
           "Em tự tính, giảm gần ba mươi mốt phần trăm. Giá ở cây đi theo đường này, không theo đường dầu thô.")),
 dict(k='bars', anh=HN, cap=('MỘT THÁNG QUA', 'THẾ GIỚI GIẢM 6,8%, Ở CÂY 5,5%'), cols=CR, moc=True,
      top='KỲ 19/11 (RON95 TG 103,216 USD; E10 19.100 Đ) SO KỲ 17/12/2026 · BỘ CÔNG THƯƠNG · EM TỰ TÍNH',
      bars=[('RON95 thế giới', 6.8, X_, 'Giảm 6,8%'), ('E10 ở cây', 5.5, G_, 'Giảm 5,5%')],
      say=("Còn vì sao phần trăm ở cây thường giảm ít hơn? Một tháng qua, RON chín lăm thế giới giảm sáu phẩy tám phần trăm, E mười ở cây giảm năm phẩy năm phần trăm. "
           "Trong mỗi lít có những khoản cố định tính bằng đồng, gọi là định mức, Bộ Tài chính công bố hằng năm. Giá thế giới giảm, các khoản ấy đứng yên, nên tính ra phần trăm, giá ở cây giảm chậm hơn.")),
 D3('vp', ('huy', 'chitay', 'smile'), (PHONG, 'noi', 'worried'), 'CHI TIẾT 3 · TIN NHẮN NỬA ĐÊM', ('CHI TIẾT 3: NỬA ĐÊM 31/10', 'MỘT PHẦN NHỜ THUẾ TẠM'),
    ("Chi tiết ba, tin nhắn nửa đêm ba mươi mốt tháng mười. Đêm ấy không phải kỳ điều hành thứ Năm. Xăng giảm lúc không giờ ngày một tháng mười một vì thuế tiêu thụ đặc biệt với xăng về không phần trăm. "
     "Thuế tiêu thụ đặc biệt là khoản thuế Nhà nước đánh thêm trên một số mặt hàng."), nguoc=True),
 dict(k='giay', cap=('THUẾ XĂNG ĐANG TẠM VỀ 0', 'CÓ HẠN CHÓT'), cols=CR, moc=True, giay=dict(
        tieu_de='CÁC MỨC THUẾ XĂNG ĐANG TẠM GIẢM', so='VietnamPlus 31/10/2026 (NQ 45/2026) · Mekong ASEAN 30/9/2026 (NQ 43/2026)', dau='TIN THẬT', dieu=[
        ('Thuế tiêu thụ đặc biệt xăng 0%', 'TỚI HẾT 31/3/2027'), ('Ngày 1/11: xăng E10 giảm vì thuế này', '1.575 Đ/LÍT'), ('Thuế bảo vệ môi trường 0 đ/lít', 'TỚI HẾT 31/12/2026'), ('Xăng không bị tính VAT', 'TỚI HẾT 31/12/2026')]),
      say=("Đêm ấy, xăng E mười giảm một nghìn năm trăm bảy mươi lăm đồng chỉ nhờ thuế này, mức không phần trăm kéo dài tới hết tháng ba năm sau. "
           "Thêm hai khoản nữa đang tạm: thuế bảo vệ môi trường đang là không đồng, và xăng đang không bị tính thuế giá trị gia tăng, cả hai tới hết ba mươi mốt tháng mười hai năm nay.")),
 dict(k='giay', cap=('NẾU KHÔNG CÓ VĂN BẢN MỚI', 'THUẾ VỀ MỨC THEO LUẬT'), cols=CR, moc=True, giay=dict(
        tieu_de='MỨC THUẾ XĂNG KHI HẾT HẠN GIẢM', so='Luật Việt Nam 23/10/2018 (NQ 579/2018) · VnExpress 17/10/2025 · Luật Việt Nam 8/12/2026 · An ninh Thủ đô 1/10/2026', dau='THEO LUẬT', dieu=[
        ('Thuế bảo vệ môi trường, từ 1/1/2027', '4.000 Đ/LÍT XĂNG'), ('Thuế giá trị gia tăng, từ 1/1/2027', '10%'), ('Thuế tiêu thụ đặc biệt E10, sau 31/3/2027', '7%')]),
      say=("Nếu không có văn bản mới, từ một tháng một năm sau, thuế bảo vệ môi trường về mức trong biểu thuế, bốn nghìn đồng một lít xăng. Thuế giá trị gia tăng về mười phần trăm. "
           "Thuế tiêu thụ đặc biệt với xăng E mười về bảy phần trăm sau ngày ba mươi mốt tháng ba. Em chưa thấy văn bản gia hạn, và em không đoán.")),
 D3('vp', ('huy', 'chitay', 'smile'), (PHONG, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA CHỊ NGA', ('GIỮ GIÁ KỲ NÀY: BỚT 615 NGHÌN', 'TRONG ĐÓ 126 NGHÌN NHỜ THUẾ TẠM'),
    ("Vậy câu hỏi của chị Nga, em trả lời thẳng. Với tám mươi lít một tháng, nếu cả tháng giữ giá kỳ này, so với giá cuối tháng mười, nhà anh bớt khoảng sáu trăm mười lăm nghìn đồng. "
     "Trong đó khoảng một trăm hai mươi sáu nghìn nhờ thuế tiêu thụ đặc biệt về không phần trăm. Cả hai mức giá đều đang hưởng thuế môi trường không đồng và không tính thuế giá trị gia tăng, mà hai khoản này hết hạn ba mươi mốt tháng mười hai. "
     "Phần còn lại đi theo giá xăng thế giới, em không đoán giá dầu."), nguoc=True),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường cho nhà anh Phong', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO TIỀN XĂNG NHÀ PHONG'), cols=CC, moc=True,
      cards=[('GHI LÍT', 'Ghi số lít, không chỉ số tiền', 'cộng cả tháng mới thấy'), ('TÁCH RIÊNG', 'Phần bớt ra để riêng một ví', 'dành cho kỳ góp xe'), ('DỰ PHÒNG', 'Phần nhờ thuế đừng tiêu hết', 'thuế có hạn chót')],
      say=("Nhà anh Phong có ba con đường. Một, ghi số lít chứ không chỉ ghi số tiền. "
           "Con đường thứ hai, phần bớt ra để riêng một ví, dành cho kỳ góp xe. Con đường thứ ba, phần nhờ thuế tạm thì đừng tiêu hết, vì thuế có hạn chót.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN XĂNG CHIẾM BAO NHIÊU?'), cols=CC, moc=True,
      items=[('A. Dưới 8% thu nhập tháng', G_), ('B. Từ 8% đến 15%', V_), ('C. Trên 15%', R_)],
      say=("Phép thử cho nhà mình. Anh chị cộng tiền xăng cả tháng của cả nhà, chia cho thu nhập tháng. "
           "A, dưới tám phần trăm. B, từ tám đến mười lăm phần trăm. C, trên mười lăm phần trăm. Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN ĐẦU 2027'), cols=CC, moc=True,
      items=[('Kỳ điều hành thứ Năm 24/12', V_), ('Thuế môi trường, VAT sau 31/12', V_), ('Nghị định kinh doanh xăng mới', V_)],
      say=("Ba điều nên theo dõi. Một, kỳ điều hành thứ Năm hai mươi tư tháng mười hai. "
           "Hai, thuế bảo vệ môi trường và thuế giá trị gia tăng với xăng sau ngày ba mươi mốt tháng mười hai. "
           "Ba, nghị định kinh doanh xăng dầu mới, dự kiến trình Chính phủ trong tháng mười hai.")),
 dict(k='chat', cap=('"TỪ MAI EM GHI THÊM', 'MỘT CỘT SỐ LÍT"'), cols=CC, moc=True, chat=dict(ten='Nga', tv='Đang hoạt động', gio='11:20', mau=G_, msgs=[
        ('me', 'Anh hiểu rồi, bớt thật, nhưng có phần nhờ thuế tạm'),
        ('Nga', 'Vậy từ mai em ghi thêm một cột số lít'),
        ('Nga', 'Phần bớt ra em để riêng cho kỳ góp xe')]),
      say=("Trưa thứ Bảy, anh Phong nhắn vợ: xăng bớt thật, nhưng có phần nhờ thuế tạm. Chị Nga trả lời: từ mai chị ghi thêm một cột số lít, phần bớt ra để riêng cho kỳ góp xe.")),
 D3('pk', (NGA, 'noi', 'relief'), (PHONG, 'noi', 'smile'), 'KẾT · NHÀ PHONG', ('ĐẾM LÍT, KHÔNG CHỈ ĐẾM TIỀN', 'THUẾ TẠM CÓ HẠN CHÓT'),
    ("Tối thứ Bảy, cuốn sổ của chị Nga có thêm cột số lít. Anh Phong gửi vào nhóm tài xế một dòng: dầu thô với xăng ở cây là hai thứ, anh em cộng tiền xăng cả tháng rồi hẵng kêu."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN XĂNG TRONG THU NHẬP'), cols=CC,
      say=("Bình luận một chữ thôi nhé: tiền xăng cả tháng chiếm bao nhiêu thu nhập nhà anh chị? A, dưới tám phần trăm, B, từ tám đến mười lăm, hay C, trên mười lăm phần trăm?")),
]
for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Giá xăng từ 25.734 còn 18.044 đồng: Ví mình bớt bao nhiêu?'
MT = ("Giá trần xăng E10RON95-III: 25.734 đồng/lít (kỳ 29/10/2026), 18.044 đồng/lít (kỳ 17/12/2026). Dầu WTI chốt phiên 30/10 ở 104,12 USD/thùng, phiên 15/12 có lúc còn 76,08 USD. Vì sao kỳ 17/12 xăng chỉ bớt 689 đồng, phần nào nhờ thuế tạm, "
      "và một tháng tiền xăng nhà chạy xe ôm công nghệ bớt được bao nhiêu? Câu chuyện vợ chồng anh Phong, chị Nga ở Cầu Giấy; ba chi tiết, một lần trước (tháng 4/2020) và một phép thử 5 phút.\n\n"
      "Nguồn số liệu:\n"
      "• Dầu WTI: Thethao247 và Báo Lào Cai 31/10/2026 (phiên 30/10 đóng cửa 104,12 USD/thùng); Thethao247 16/12/2026 (phiên 15/12: 76,08 USD/thùng, thấp nhất bốn tháng); Thanh Niên 18/12/2026 (phiên 17/12: +4,05%, 81,51 USD). Nến ngày vẽ từ giá chốt phiên WTI tới 17/12/2026\n"
      "• Giá trần kỳ 15h 17/12/2026: Tạp chí Công Thương, LuatVietnam 17/12/2026: E5RON92 17.342 đ/lít (−586), E10RON95-III 18.044 (−689), diesel 22.188 (−1.617); giá RON95 thế giới bình quân 96,180 USD/thùng (−4,48%)\n"
      "• Kỳ 15h 19/11/2026: Bộ Công Thương (moit.gov.vn) 19/11/2026: E10RON95-III 19.100 đ/lít, diesel 26.347; RON95 thế giới bình quân 103,216 USD/thùng, diesel 148,730\n"
      "• Kỳ 15h 29/10/2026: Tạp chí Công Thương 29/10/2026: E10RON95-III 25.734 đ/lít; RON95 thế giới bình quân 139,118 USD/thùng\n"
      "• Thuế: VietnamPlus 31/10/2026 (NQ 45/2026/NQ-CP): thuế TTĐB xăng 0% từ 1/11/2026 đến hết 31/3/2027, 0h 1/11 xăng E10 giảm 1.575 đ/lít. Mekong ASEAN 30/9/2026, An ninh Thủ đô 1/10/2026 (NQ 43/2026/NQ-CP): thuế BVMT xăng 0 đ/lít, xăng dầu không phải kê khai, tính nộp VAT đến hết 31/12/2026. Nếu không có văn bản mới: từ 1/1/2027 thuế BVMT xăng về 4.000 đ/lít theo biểu thuế (NQ 579/2018/UBTVQH14, LuatVietnam 23/10/2018; VnExpress 17/10/2025), VAT 10% (LuatVietnam 8/12/2026); thuế TTĐB xăng E10 về 7% sau 31/3/2027 (An ninh Thủ đô 1/10/2026, Luật 66/2025). Đến 19/12/2026 chưa thấy văn bản gia hạn\n"
      "• Công thức giá cơ sở: LuatVietnam 9/3/2026 (NĐ 83/2014, bổ sung bởi NĐ 95/2021): chi phí kinh doanh định mức, lợi nhuận định mức do Bộ Tài chính công bố hằng năm. Nhân Dân 17/11/2023: NĐ 80/2023 rút kỳ điều hành còn 7 ngày, thứ Năm hằng tuần. Bộ Công Thương 29/5/2026: xăng E10 là hỗn hợp xăng nền và cồn sinh học. LuatVietnam 17/12/2026: Bộ Công Thương dự kiến trình nghị định kinh doanh xăng dầu mới trong tháng 12\n"
      "• Lần trước: VnExpress 21/4/2020 (Vụ trưởng Vụ Dầu khí và Than, Bộ Công Thương): giá xăng VN không theo WTI; xăng thành phẩm Singapore khoảng 25 USD/thùng khi WTI giao tháng 5 xuống dưới 0. Bộ Công Thương, Thanh Niên 28/4/2020: RON95-III 11.631 đ/lít từ 15h 28/4/2020. VnExpress 21/4/2020: thuế BVMT RON95 4.000 đ/lít, thuế phí trên 60% giá bán lẻ. Diễn đàn Doanh nghiệp 28/4/2020: lần giảm thứ 8 liên tiếp năm 2020\n"
      "• Em tự tính: WTI 76,08/104,12 − 1 ≈ −26,9%; E10 25.734 → 18.044: −7.690 đ (−29,9%), trong đó 1.575 đ do thuế TTĐB; RON95 thế giới 139,118 → 96,180: −30,9%; một tháng (kỳ 19/11 → 17/12) RON95 thế giới −6,8%, E10 −5,5%. "
      "Ví dụ giả định nhà anh Phong: khoảng 150 km/ngày, xe tiêu khoảng 2 lít/100 km, 26 ngày ≈ 80 lít/tháng; 80 × 25.734 ≈ 2,06 triệu; 80 × 18.044 ≈ 1,44 triệu; nếu cả tháng giữ giá kỳ 17/12 thì bớt ≈ 615.200 đ/tháng, trong đó 80 × 1.575 = 126.000 đ nhờ thuế TTĐB. 50.000 đ mua được 1,94 lít (kỳ 29/10) và 2,77 lít (kỳ 17/12). Mốc A/B/C (8%, 15%) là mốc tự đặt để soi. Video không dự báo giá dầu.\n\n"
      "Giá xăng, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-20', gio_goi_y='17:00', gio='17:00', nhac='lofi',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá xăng hôm nay', 'giá dầu', 'giá dầu WTI', 'giá xăng E10', 'kỳ điều hành giá xăng 17/12', 'giá xăng giảm', 'thuế xăng 2027', 'thuế tiêu thụ đặc biệt xăng', 'xe ôm công nghệ', 'tiền xăng mỗi tháng', 'chứng khoán Huy Nguyễn'],
    bia_hook=['LÍT E10 25.734', 'GIỜ 18.044?'], badge='E10 KỲ 29/10 VÀ 17/12', bia_anh=HN,
    bia_hook_b=['ĐỔ 50 NGHÌN', 'ĐƯỢC MẤY LÍT?'], badge_b='XE ÔM TỰ SOI SỔ XĂNG',
    bia_hook_c=['XĂNG GIẢM', 'THẬT KHÔNG???'], badge_c='KỲ ĐIỀU HÀNH 17/12',
    reel_hook='XĂNG E10 TỪ 25.734 CÒN 18.044|VÍ NHÀ MÌNH BỚT BAO NHIÊU???',
    fb_post=("Dầu thô WTI: 104,12 USD/thùng (30/10) → 76,08 USD (15/12/2026).\n"
             "👉 Kỳ 15h 17/12: xăng E10RON95-III giảm 689 đồng, còn 18.044 đồng/lít (Bộ Công Thương)\n👉 Dầu sập mà xăng chỉ bớt vài trăm? Có 3 chi tiết – và một tháng tiền xăng nhà chạy xe ôm bớt được bao nhiêu?\n"
             "🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: GIÁ DẦU 104 CÒN 76 USD, XĂNG Ở CÂY GIẢM BAO NHIÊU (NV1 19/12/2026). %d cảnh 3D (4 bối cảnh) + 2 nến ngày WTI.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'WTID': WD[::-1]}, open(LO + '/px_tuan.json', 'w'), ensure_ascii=False)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ndt = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ndt, len(S)))
    bc = {}
    for c in S:
        if c['k'] == '3d': bc[c['set']] = bc.get(c['set'], 0) + len(c['say'].split())
    print('bối cảnh 3D (%% lời 3D):', {k: round(100 * v / t3, 1) for k, v in bc.items()}, '| số bối cảnh', len(bc))
    print('nến', G1[0][0], G1[-1][0], '| N2', G2[0][0], G2[-1][0])
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
