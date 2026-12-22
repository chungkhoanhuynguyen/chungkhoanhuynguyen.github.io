# -*- coding: utf-8 -*-
# NV1 23/12/2026 – VIDEO DÀI kênh chính "100 triệu để dành từ 2/1/2026: vàng, sổ tiết kiệm, VN-Index, đô la – cuối năm còn bao nhiêu?"
#   (KEY CH2812NM, lô 20261223_0101, đăng thứ Hai 28/12/2026 07:00). Mốc truyện: thứ Hai 21/12 – Chủ nhật 27/12/2026.
# KIỂM NĂM: mọi bài dưới đây đã mở trang gốc 23/12/2026 và đọc ngày đăng (WiData không gọi). Bài 22/12/2025 (Thời báo Tài chính) là năm cũ => KHÔNG dùng.
# Nguồn:
#  - Báo Văn hóa 2/1/2026 06:43 "Giá vàng hôm nay 2.1: Đứng giá đầu năm…": vàng miếng SJC 150,8 (mua vào) – 152,8 (bán ra) triệu/lượng.
#  - Báo Lào Cai 21/12/2026 06:13 + Báo Lâm Đồng 21/12/2026 14:11: vàng miếng SJC 131,5 (mua vào) – 135,5 (bán ra), không đổi so với phiên trước.
#    (data/sjc.bin ghi 22/12 chiều 130,5–134,5 nhưng em chưa có BÀI BÁO 22/12 => phim dùng giá 21/12, ghi ngày trên thẻ.)
#  - Thị trường Tài chính Tiền tệ 1/1/2026 07:35: kỳ hạn 12 tháng Vietcombank, BIDV, VietinBank 5,2%/năm; cùng báo 6/1/2026 09:18: Vietcombank 12 tháng vẫn 5,2%/năm.
#  - Thương hiệu & Công luận 2/1/2026 05:25: Vietcombank USD 26.047 – 26.377 đồng/USD (mua – bán); tỷ giá trung tâm 25.121.
#  - CafeF 17/12/2026 21:23: 15h30 17/12/2026 Vietcombank USD 25.850 (mua tiền mặt) – 25.880 (chuyển khoản) – 26.260 (bán ra). (Bài USD mới nhất em mở được; không tìm được bài 21–23/12/2026.)
#  - TC Tiền tệ 30/12/2025 (người chấm dẫn): ngân hàng và HOSE nghỉ Tết Dương lịch, có ngày 2/1/2026 => sổ gửi TRỰC TUYẾN ngày 2/1; VN-Index lấy phiên 5/1.
#  - Thông tư 04/2022/TT-NHNN (người chấm dẫn): rút trước hạn, lãi tối đa bằng lãi không kỳ hạn thấp nhất của tổ chức nhận gửi.
#  - VN-Index: data/c/VNINDEX.bin (lib.daily): đóng cửa 31/12/2024 = 1.266,78; 31/12/2025 = 1.784,49; phiên đầu 2026 là 5/1/2026 = 1.788,40 (dữ liệu không có phiên 2/1/2026);
#    phiên gần nhất 22/12/2026 = 1.619,59. Cao nhất đóng cửa 2026: 1.927,94 ngày 18/5.
#  - Vàng thế giới: data/wm.bin (đóng cửa ngày): 31/12/2024 = 2.641,0; 31/12/2025 = 4.341,1; 2/1/2026 = 4.329,6; 29/1/2026 = 5.318,4 (cao nhất); 22/12/2026 = 3.609,2 USD/ounce.
#  - Lần trước: Báo Pháp luật VN (Doanh nhân) 31/12/2021 22:32: VN-Index đóng cửa 31/12/2021 1.498,28 điểm, cả năm 2021 tăng 35,73%.
#    Vietnam News 12/1/2023: VN-Index cuối 2022 = 1.007,09 điểm, giảm 32,78% so với cuối 2021.
#  - Địa giới: Bình Dương sáp nhập vào TP.HCM từ 1/7/2025 (NQ 202/2025/QH15) => phim nói "Bình Dương cũ, nay thuộc TP.HCM".
# Em tự tính (python, assert bên dưới):
#  - Vàng: 100 tr / 152,8 = 0,6545 lượng (quy theo tỷ lệ). Bán lại theo giá MUA VÀO 21/12: x131,5 = 86,06 tr. Nếu (sai) nhân giá BÁN RA 135,5: 88,68 tr.
#    Bán lại ngay ngày 2/1 (150,8): 98,69 tr. Chênh mua–bán: 2/1 = 2 tr; 21/12 = 4 tr.
#  - Sổ 12 tháng 5,2% trả lãi cuối kỳ: 100 -> 105,2 tr ngày đến hạn 2/1/2027 (thứ Bảy). Rút trước hạn: thường chỉ lãi không kỳ hạn (không nêu số).
#  - Đô la: 100 tr / 26.377 = 3.791,18 USD; bán lại giá mua tiền mặt 17/12: x25.850 = 98,00 tr (chuyển khoản 98,12).
#  - VN-Index (chỉ số giá, chưa tính phí, thuế, cổ tức): 100 x 1.619,59 / 1.788,40 = 90,56 tr. Từ 31/12/2025: −9,2%. 2025: +40,9%.
#  - Vàng TG gộp 2 năm: 3.609,2 / 2.641,0 = +36,7%. Vàng TG: 2025 +64,4%; 2/1 -> 29/1/2026 +22,8%; 2/1 -> 22/12/2026 −16,6%.
#  - 2020–2022: cuối 2020 = 1.498,28 / 1,3573 ≈ 1.103,9; cuối 2022 thấp hơn cuối 2020 khoảng 8,8%. Cuối 2024 -> 22/12/2026: +27,9%.
# Anh Thắng (38, thợ điện lạnh, Bình Dương cũ), vợ chị Hoa, anh Cường (bạn thợ) là nhân vật đặt ra cho truyện; sổ 100 triệu mở 2/1/2026 là giả định;
#   ba kênh còn lại là phép tính "nếu" trên giá báo đăng. Không hô mua/bán, không dự đoán 2027; không tên ngân hàng/doanh nghiệp vàng trên màn.
import os, sys, json, datetime
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
sys.path.insert(0, CW); import hncodec
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261223_0101'
KEY = 'CH2812NM'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
P1 = 'File:Saigon at Blue Hour.jpg'
P2 = 'File:Ho Chi Minh City skyline at night 12-10-2024 1.jpg'
P3 = 'File:Thu Duc skyline at night 07-11-2024.jpg'
P4 = 'File:Ho Chi Minh City Skyline.jpg'
P5 = 'File:Sở GDCK TPHCM (HOSE).JPG'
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

# ---- VN-Index: nến tuần từ data/c/VNINDEX.bin (lib.weekly, mới nhất trước) ----
_d = {r[0]: r for r in lib.daily('VNINDEX')}
assert _d['2026-12-22'][4] == 161959 and _d['2026-01-05'][4] == 178840 and _d['2025-12-31'][4] == 178449 and _d['2024-12-31'][4] == 126678
assert '2026-01-02' not in _d and max(_d) == '2026-12-22'
VW = lib.weekly('VNINDEX', 160)[::-1]                     # cũ -> mới
assert VW[-1][0] == '2026-12-21' and VW[-1][4] == 1619.59
iv = lambda L, d: [r[0] for r in L].index(d)
VA = VW[iv(VW, '2025-12-29'):]; NA = len(VA)               # 2026: tuần 29/12/2025 – tuần 21/12/2026
VB = VW[iv(VW, '2024-12-30'):]; NB = len(VB)               # 2025–2026
VNI = round(100 * 161959 / 178840, 2); assert VNI == 90.56
# ---- Vàng thế giới: nến tuần từ data/wm.bin (như ql_vang_nhan_1nam.py) ----
_w = hncodec.load(CW + '/data/wm.bin'); _g = [x for x in _w['s'] if x[0] == 'gold'][0]
_E = datetime.date(1970, 1, 1); _D = [_E + datetime.timedelta(days=x) for x in _g[5]]; _C = _g[6]
_c = dict(zip([x.isoformat() for x in _D], _C))
assert _D[-1].isoformat() == '2026-12-22' and _c['2026-12-22'] == 3609.2 and _c['2026-01-02'] == 4329.6 and _c['2026-01-29'] == 5318.4
assert round((3609.2 / 2641.0 - 1) * 100, 1) == 36.7 and _c['2024-12-31'] == 2641.0 and _c['2025-12-31'] == 4341.1
_W = {}; _prev = None
for d, c in zip(_D, _C):
    mon = (d - datetime.timedelta(days=d.weekday())).isoformat()
    if mon not in _W: _W[mon] = [mon, _prev if _prev else c, c, c, c, 0]
    w = _W[mon]; w[2] = max(w[2], c); w[3] = min(w[3], c); w[4] = c; _prev = c
GW = [[w[0]] + [round(x, 1) for x in w[1:5]] + [0] for w in sorted(_W.values())]   # cũ -> mới
GA = GW[iv(GW, '2025-12-29'):]; NG = len(GA)
assert max(GA, key=lambda r: r[2])[0] == '2026-01-26'
# ---- phép tính ----
LG = 100 / 152.8
assert round(LG * 131.5, 2) == 86.06 and round(LG * 135.5, 2) == 88.68 and round(LG * 150.8, 2) == 98.69
U = 100e6 / 26377; assert round(U) == 3791 and round(U * 25850 / 1e6, 2) == 98.0
assert round((5318.4 / 4329.6 - 1) * 100, 1) == 22.8 and round((3609.2 / 4329.6 - 1) * 100, 1) == -16.6
assert round((4341.1 / 2641.0 - 1) * 100, 1) == 64.4 and round((178449 / 126678 - 1) * 100, 1) == 40.9
assert round((1007.09 / (1498.28 / 1.3573) - 1) * 100, 1) == -8.8 and round((161959 / 126678 - 1) * 100, 1) == 27.9
for x, w in (('2026-01-02', 4), ('2026-01-05', 0), ('2026-01-29', 3), ('2026-12-21', 0), ('2026-12-22', 1), ('2026-12-27', 6), ('2027-01-02', 5), ('2026-12-17', 3)):
    assert datetime.date.fromisoformat(x).weekday() == w, x

CH_VA = dict(sym='VNINDEXW', weeks=NA, circles=[[iv(VA, '2026-01-05'), 1788.40, 'Đóng cửa 5/1/26: 1.788,40', 0.8],
                                                [NA - 1, 1619.59, 'Đóng cửa 22/12/26: 1.619,59', 2.4]])
CH_VB = dict(sym='VNINDEXW', weeks=NB, circles=[[iv(VB, '2025-12-29'), 1784.49, 'Cuối 2025: 1.784,49', 1.0],
                                                [0, 1266.78, 'Cuối 2024: 1.266,78', 0.4], [NB - 1, 1619.59, '22/12/26: 1.619,59', 2.2]])
CH_GA = dict(sym='VANGW', weeks=NG, circles=[[iv(GA, '2025-12-29'), 4329.6, '2/1/2026: 4.329,6 USD', 0.8], [NG - 1, 3609.2, '22/12/2026: 3.609,2 USD', 2.4]])
CH_GB = dict(sym='VANGW', weeks=NG, circles=[[iv(GA, '2025-12-29'), 4329.6, '2/1/2026: 4.329,6 USD', 0.4], [iv(GA, '2026-01-26'), 5318.4, '29/1/2026: 5.318,4 USD', 1.2],
                                             [NG - 1, 3609.2, '22/12/2026: 3.609,2 USD', 2.6]])

THANG = 'hung'; HOA = 'trang'; CUONG = 'cuong'
S = [
 # ---------------- MỞ ĐẦU ----------------
 dict(k='noti', ch='Mở đầu', cap=('100 TRIỆU TỪ 2/1/2026', 'CUỐI NĂM CÒN BAO NHIÊU?'), cols=CR, noti=dict(gio='06:30', ngay='Thứ Hai 21/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Lào Cai · 21/12/2026', 'Vàng miếng SJC: 131,5 mua vào · 135,5 bán ra (triệu/lượng)', V_),
        ('Tin nhắn', 'Anh Cường – thợ cùng tổ', '"Trưa nay cà phê, tính xem năm nay ai thắng"', X_)]),
      say=("Một trăm triệu anh chị để dành từ đầu năm hai nghìn không trăm hai mươi sáu, nếu để ở vàng, sổ tiết kiệm, đô la hay theo VN-Index, hôm nay còn bao nhiêu? "
           "Sáu rưỡi sáng thứ Hai, anh Thắng, ba mươi tám tuổi, thợ điện lạnh ở Bình Dương cũ, nay thuộc Thành phố Hồ Chí Minh, đọc tin giá vàng trên điện thoại. Báo ghi hai cột: mua vào là giá tiệm mua lại của khách, bán ra là giá tiệm bán cho khách.")),
 D3('cf', (CUONG, 'noi', 'smile'), (THANG, 'dienthoai', 'worried'), 'TRƯA THỨ HAI · QUÁN CÀ PHÊ VỈA HÈ', ('"ĐẦU NĂM MÀ ÔM VÀNG', 'GIỜ SƯỚNG RỒI"'),
    ("Trưa thứ Hai, ở quán cà phê, anh Cường bảo đầu năm ôm vàng thì giờ sướng rồi. "
     "Ngày hai tháng Một, ngân hàng nghỉ Tết Dương lịch, vợ anh, chị Hoa, gửi một trăm triệu tiết kiệm trực tuyến mười hai tháng. Anh muốn mua vàng, chị không chịu.")),
 D3('cf', (CUONG, 'noi', 'smile'), (THANG, 'chitay', 'worried'), 'TRƯA THỨ HAI · QUÁN CÀ PHÊ VỈA HÈ', ('XẾP HẠNG CỦA ANH THẮNG:', 'VÀNG, ĐÔ, CỔ PHIẾU, SỔ'),
    ("Anh Thắng xếp hạng bốn chỗ để tiền theo cảm giác. Nhất là vàng. Nhì là đô la. Ba là cổ phiếu, theo VN-Index. "
     "Bét là sổ tiết kiệm, vì lãi chỉ khoảng năm phẩy hai phần trăm."), nguoc=True),
 dict(k='giay', anh=P1, cap=('CẢM GIÁC: VÀNG NHẤT, SỔ BÉT', 'SỐ THẬT: SỔ NHẤT, VÀNG BÉT'), cols=CR, giay=dict(
        tieu_de='XẾP HẠNG LẠI 100 TRIỆU (EM TỰ TÍNH)', so='Giá báo đăng 2/1/2026 và 17–22/12/2026', dau='EM TÍNH', dieu=[
        ('Anh Thắng đoán hạng nhất', 'VÀNG'), ('Theo số thật, hạng nhất', 'SỔ TIẾT KIỆM'), ('Theo số thật, hạng bét', 'VÀNG')]),
      say=("Và đây là cú lật. Em tính lại bằng giá báo đăng: sổ bét lên nhất, vàng nhất xuống bét.")),
 dict(k='checklist', anh=P1, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Cột số anh Thắng đọc trên báo', V_), ('2. Dòng ngày in ở góc cuốn sổ', V_), ('3. Tờ lịch tháng Một khoanh đỏ', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, cột số anh Thắng đọc trên báo. "
           "Hai, dòng ngày in ở góc cuốn sổ tiết kiệm. Ba, tờ lịch tháng Một còn treo ở nhà anh, có một ngày khoanh đỏ.")),
 # ---------------- CHƯƠNG 1 ----------------
 dict(k='giay', ch='Chương 1 – Bốn ngả của một trăm triệu', anh=P2, cap=('MỐC NGÀY 2/1/2026', 'CÙNG 100 TRIỆU, 4 NGẢ'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ NGÀY 2/1/2026 (BÁO ĐĂNG)', so='Báo Văn hóa 2/1/2026 · Thương hiệu và Công luận 2/1/2026 · TC Tiền tệ 1/1/2026', dau='TIN THẬT', dieu=[
        ('Vàng miếng SJC, bán ra', '152,8 TRIỆU/LƯỢNG'), ('Sổ 12 tháng (mức tại quầy NH lớn)', 'KHOẢNG 5,2%/NĂM'), ('Đô la, một NH lớn, giá báo 2/1', '26.377 Đ/USD'), ('VN-Index, phiên đầu năm 5/1', '1.788,40 ĐIỂM')]),
      say=("Mốc ngày hai tháng Một. Báo Văn hóa ghi vàng miếng SJC bán ra một trăm năm mươi hai phẩy tám triệu đồng mỗi lượng. "
           "Sổ của chị Hoa gửi trực tuyến; em lấy khoảng năm phẩy hai phần trăm, như mức tại quầy các ngân hàng lớn. Giá bán đô la báo đăng sáng ấy là hai mươi sáu nghìn ba trăm bảy mươi bảy đồng.")),
 dict(k='text', anh=P5, cap=('2/1: SÀN, NGÂN HÀNG NGHỈ TẾT', 'PHIÊN ĐẦU NĂM LÀ 5/1'), cols=CC,
      say=("Ngày hai tháng Một năm ấy, sàn và ngân hàng nghỉ Tết Dương lịch, nên em lấy phiên đầu năm, ngày năm tháng Một. VN-Index là thước đo giá chung của cổ phiếu trên sàn.")),
 dict(k='hook', cap=('VN-INDEX NĂM 2026', 'TỪ 1.788 XUỐNG 1.619 ĐIỂM'), cols=CR, moc=True,
      label='VN-Index – mỗi cây nến là một tuần, năm 2026',
      chart=CH_VA,
      say=("VN-Index cả năm. Mỗi cây nến là giá của một tuần, từ đầu tuần tới cuối tuần. Vòng một: phiên năm tháng Một, một nghìn bảy trăm tám mươi tám điểm. "
           "Vòng hai: phiên gần nhất, ngày hai mươi hai tháng Mười Hai, một nghìn sáu trăm mười chín điểm.")),
 dict(k='giay', cap=('100 TRIỆU THEO VN-INDEX', 'CÒN KHOẢNG 90,6 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='NGẢ 1 · THEO VN-INDEX (EM TỰ TÍNH)', so='Dữ liệu đóng cửa 5/1/2026 và 22/12/2026', dau='EM TÍNH', dieu=[
        ('Đóng cửa 5/1/2026', '1.788,40 ĐIỂM'), ('Đóng cửa 22/12/2026', '1.619,59 ĐIỂM'), ('100 triệu đi đúng theo chỉ số', 'KHOẢNG 90,6 TRIỆU')]),
      say=("Nếu một trăm triệu đi đúng theo VN-Index, hôm nay còn khoảng chín mươi phẩy sáu triệu, em tự tính. "
           "Chưa tính phí, thuế và cổ tức, tức tiền công ty chia cho người giữ cổ phiếu, vì chỉ số chỉ đo giá. Người cầm từng mã có thể hơn hoặc kém xa.")),
 dict(k='hook', cap=('VÀNG THẾ GIỚI NĂM 2026', 'NẾN TUẦN, USD/OUNCE'), cols=CR, moc=True,
      label='Vàng thế giới, USD/ounce – mỗi cây nến là một tuần',
      chart=CH_GA,
      say=("Vàng thế giới, cũng nến tuần. Vòng một: ngày hai tháng Một, khoảng bốn nghìn ba trăm ba mươi đô la một ounce. "
           "Vòng hai: ngày hai mươi hai tháng Mười Hai, khoảng ba nghìn sáu trăm mười đô la. Ounce là đơn vị cân vàng thế giới, khoảng tám phẩy ba chỉ.")),
 dict(k='noti', cap=('ANH THẮNG TỰ TÍNH', '152,8 XUỐNG 135,5'), cols=CC, moc=True, noti=dict(gio='12:40', ngay='Thứ Hai 21/12', items=[
        ('Ghi chú', 'Anh Thắng tự tính', 'Đầu năm 152,8 · nay 135,5 · 100 triệu còn khoảng 88,7', V_),
        ('Tin nhắn', 'Anh Cường', '"Chắc vẫn đáng giữ nhất"', X_)]),
      say=("Anh Thắng bấm máy tính. Đầu năm một trăm năm mươi hai phẩy tám, sáng nay một trăm ba mươi lăm phẩy năm. "
           "Theo cách anh tính, một trăm triệu vào vàng còn khoảng tám mươi tám phẩy bảy triệu.")),
 dict(k='chat', cap=('"VẪN TIẾC', 'EM Ạ"'), cols=CC, moc=True, chat=dict(ten='Hoa', tv='Đang hoạt động', gio='13:05', mau=G_, msgs=[
        ('me', 'Vàng còn 88,7 thôi em'),
        ('Hoa', 'Thế sổ của em vẫn hơn mà'),
        ('me', 'Ừ, nhưng anh vẫn tiếc')]),
      say=("Anh nhắn vợ. Chị Hoa đáp: chỉ cần so với sổ, vàng đã không còn nhất. Anh vẫn thấy tiếc. Cảm giác ấy từ đâu ra, em để tới chương ba.")),
 D3('nh', (HOA, 'noi', 'worried'), (THANG, 'noi', 'worried'), 'SÁNG THỨ BA · QUẦY GIAO DỊCH', ('"EM RÚT SỔ RA', 'MUA VÀNG TRƯỚC TẾT"'),
    ("Sáng thứ Ba, chị Hoa kéo anh Thắng ra quầy, mang theo bản in sổ trực tuyến. Chị định rút cả sổ để mua vàng trước Tết, cho chồng khỏi tiếc. "
     "Cô nhân viên hỏi lại chị muốn rút hôm nay thật à."), nv=True),
 D3('nh', (HOA, 'noi', 'worried'), (THANG, 'dienthoai', 'worried'), 'SÁNG THỨ BA · QUẦY GIAO DỊCH', ('"CHỊ ĐỌC KỸ GÓC SỔ', 'RỒI HẴNG QUYẾT"'),
    ("Cô đưa sổ lại, chỉ vào dòng ngày in ở góc, dặn chị về đọc kỹ rồi hẵng quyết."), nguoc=True, nv=True),
 dict(k='giay', cap=('SỔ 12 THÁNG', 'LÃI 5,2% CHO 12 THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='NGẢ 2 · SỔ TIẾT KIỆM (EM TỰ TÍNH)', so='Khoảng 5,2% như mức tại quầy NH lớn · TC Tiền tệ 1/1 và 6/1/2026', dau='EM TÍNH', dieu=[
        ('Tiền gửi ngày 2/1/2026', '100 TRIỆU'), ('Lãi đủ 12 tháng', '5,2 TRIỆU'), ('Trả lãi', 'MỘT LẦN, CUỐI KỲ')]),
      say=("Tính thử: một trăm triệu, lãi năm phẩy hai phần trăm cho kỳ hạn mười hai tháng, đủ kỳ là năm triệu hai trăm nghìn tiền lãi, trả một lần cuối kỳ. "
           "Điều này nghĩa là gì với túi tiền anh chị? Chia đều ra, mỗi tháng như có thêm hơn bốn trăm ba mươi nghìn đồng.")),
 dict(k='noti', cap=('ĐÔ LA: BÁN RA ĐẦU NĂM 26.377', 'MUA VÀO 17/12: 25.850'), cols=CC, moc=True, noti=dict(gio='10:05', ngay='Thứ Ba 22/12', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 17/12/2026', 'Một NH lớn: mua tiền mặt 25.850 · bán ra 26.260 đ/USD', X_),
        ('Ghi chú', 'Chị Hoa', 'Báo 2/1: NH bán 26.377 đ/USD', V_)]),
      say=("Theo CafeF chiều mười bảy tháng Mười Hai, một ngân hàng lớn mua đô la tiền mặt hai mươi lăm nghìn tám trăm năm mươi đồng.")),
 dict(k='giay', cap=('100 TRIỆU ĐỔI ĐÔ', 'CÒN KHOẢNG 98 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='NGẢ 3 · ĐÔ LA (EM TỰ TÍNH)', so='Giá cùng một ngân hàng · 2/1/2026 và 17/12/2026', dau='EM TÍNH', dieu=[
        ('100 triệu mua ở giá 26.377', 'KHOẢNG 3.791 USD'), ('Bán lại ở giá 25.850', 'KHOẢNG 98 TRIỆU'), ('Mua bán đô la', 'CHỈ Ở NƠI ĐƯỢC PHÉP')]),
      say=("Một trăm triệu đổi được khoảng ba nghìn bảy trăm chín mươi mốt đô la. Bán lại hôm nay, còn khoảng chín mươi tám triệu, em tự tính. "
           "Lưu ý, mua bán đô la chỉ làm ở ngân hàng hoặc nơi được phép.")),
 dict(k='text', anh=P3, cap=('ĐÔ LA, CỔ PHIẾU', 'ĐỀU HỤT VỐN'), cols=CR,
      say=("Đô la, cổ phiếu đều hụt vốn. Sổ có lãi. Còn vàng, anh Thắng vẫn tin con số của mình.")),
 D3('pk', (HOA, 'noi', 'worried'), (THANG, 'noi', 'worried'), 'TỐI THỨ BA · NHÀ ANH THẮNG', ('"SAO ANH CỨ NGHĨ', 'VÀNG THẮNG?"'),
    ("Tối thứ Ba, chị Hoa hỏi chồng ba câu. Một, vàng thật ra còn bao nhiêu? Hai, nếu rút sổ hôm nay, có đủ năm triệu hai trăm nghìn tiền lãi không? "
     "Ba, sao anh cứ nghĩ vàng thắng? Anh Thắng nhìn lên tờ lịch tháng Một chưa gỡ, rồi hẹn sáng thứ Tư đi hỏi cho rõ.")),
 # ---------------- CHƯƠNG 2 ----------------
 dict(k='giay', ch='Chương 2 – Lần trước: năm dẫn đầu, năm sau đổi chiều', anh=P5, cap=('2021: VN-INDEX TĂNG 35,73%', '2022: GIẢM 32,78%'), cols=CC, moc=True, giay=dict(
        tieu_de='VN-INDEX 2021 VÀ 2022', so='Báo Pháp luật VN 31/12/2021 · Vietnam News 12/1/2023', dau='LẦN TRƯỚC', dieu=[
        ('Cả năm 2021', 'TĂNG 35,73%'), ('Đóng cửa 31/12/2021', '1.498,28 ĐIỂM'), ('Cả năm 2022', 'GIẢM 32,78%'), ('Đóng cửa cuối 2022', '1.007,09 ĐIỂM')]),
      say=("Lần trước là chứng khoán. Năm hai nghìn không trăm hai mươi mốt, VN-Index tăng ba mươi lăm phẩy bảy ba phần trăm, theo Báo Pháp luật Việt Nam. "
           "Ai cũng nghĩ cổ phiếu là kênh thắng. Năm sau, chỉ số giảm ba mươi hai phẩy bảy tám phần trăm.")),
 dict(k='call', cap=('"VÀNG CŨNG SẼ NHƯ', 'CHỨNG KHOÁN NĂM ẤY À?"'), cols=CC, moc=True, call=dict(ten='Hoa', phu='Đang gọi', mau=G_, loi=[
        'Năm ngoái vàng tăng mạnh thế', 'Sao năm nay lại khác hả anh?', 'Năm sau có lặp lại không?']),
      say=("Chị Hoa gọi cho chồng, hỏi một câu khó: năm ngoái vàng tăng mạnh thế, sao năm nay lại khác? Và năm sau có lặp lại không?")),
 dict(k='hook', cap=('2025 TĂNG MẠNH', '2026 ĐỔI CHIỀU'), cols=CR, moc=True,
      label='VN-Index – nến tuần, đầu 2025 đến 22/12/2026',
      chart=CH_VB,
      say=("Riêng chứng khoán, năm vừa qua cũng thế. VN-Index cuối năm hai nghìn không trăm hai mươi bốn khoảng một nghìn hai trăm sáu mươi bảy điểm, cuối năm hai nghìn không trăm hai mươi lăm khoảng một nghìn bảy trăm tám mươi tư.")),
 dict(k='text', anh=P2, cap=('RIÊNG CHỨNG KHOÁN 2025: +40,9%', '2026: ĐỔI CHIỀU'), cols=CR,
      say=("Em tính ra năm ấy chỉ số tăng khoảng bốn mươi phẩy chín phần trăm. Năm nay thì đổi chiều.")),
 dict(k='giay', cap=('NĂM 2025: VÀNG THẾ GIỚI', 'TĂNG KHOẢNG 64,4%'), cols=CC, moc=True, giay=dict(
        tieu_de='NĂM 2025 · ĐÓNG CỬA CUỐI NĂM (EM TỰ TÍNH)', so='Dữ liệu đóng cửa 31/12/2024 và 31/12/2025', dau='LẦN TRƯỚC', dieu=[
        ('Vàng thế giới, USD/ounce', '2.641 LÊN 4.341'), ('Tính ra cả năm 2025', 'KHOẢNG +64,4%'), ('VN-Index cả năm 2025', 'KHOẢNG +40,9%')]),
      say=("Vàng thế giới năm ấy còn mạnh hơn: tăng khoảng sáu mươi tư phần trăm, em tự tính.  Anh Thắng bước vào năm nay với trí nhớ ấy.")),
 dict(k='checklist', anh=P2, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: năm trước tăng trên 35%', V_), ('Giống: năm sau đổi chiều giảm', V_), ('Khác: 2021 cổ phiếu, 2025 vàng', G_), ('Khác: vàng 2 năm vẫn +37%', G_)],
      say=("Hai điểm giống. Cả hai lần, kênh dẫn đầu tăng trên ba mươi lăm phần trăm trong một năm, rồi năm sau đổi chiều. "
           "Hai điểm khác. Lần trước là cổ phiếu, lần này là vàng. Và gộp hai năm, cổ phiếu lần trước còn thấp hơn hai năm trước khoảng tám phẩy tám phần trăm. "
           "Còn vàng thế giới hôm nay vẫn cao hơn cuối năm hai nghìn không trăm hai mươi bốn khoảng ba mươi bảy phần trăm, em tự tính.")),
 # ---------------- CHƯƠNG 3 ----------------
 D3('vp', ('huy', 'chitay', 'smile'), (THANG, 'noi', 'worried'), 'SÁNG THỨ TƯ · VĂN PHÒNG', ('"VÀNG THẬT RA', 'CÒN BAO NHIÊU HẢ ANH?"'),
    ("Sáng thứ Tư, hai vợ chồng ghé em. "
     "Ba câu của chị Hoa, em ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (THANG, 'noi', 'worried'), 'CHI TIẾT 1 · CỘT SỐ TRÊN BÁO', ('CHI TIẾT 1: TIỆM MUA LẠI', 'THEO GIÁ MUA VÀO 131,5'),
    ("Chi tiết một, cột số anh Thắng đọc trên báo. Anh đọc cột bán ra, tức giá tiệm bán cho khách. "
     "Nhưng khi anh mang vàng đi bán, tiệm trả theo cột mua vào. Sáng hai mươi mốt tháng Mười Hai, cột ấy là một trăm ba mươi mốt phẩy năm triệu đồng mỗi lượng."), nguoc=True),
 dict(k='giay', cap=('VÀNG: CÒN KHOẢNG 86,1 TRIỆU', 'KHÔNG PHẢI 88,7'), cols=CR, moc=True, giay=dict(
        tieu_de='NGẢ 4 · VÀNG MIẾNG SJC (EM TỰ TÍNH)', so='Báo Văn hóa 2/1/2026 · Báo Lào Cai 21/12/2026', dau='EM TÍNH', dieu=[
        ('Chênh mua và bán ngày 2/1', '2 TRIỆU/LƯỢNG'), ('Chênh mua và bán ngày 21/12', '4 TRIỆU/LƯỢNG'), ('100 triệu, bán lại ngày 21/12', 'KHOẢNG 86,1 TRIỆU')]),
      say=("Một trăm triệu mua vàng đầu năm, bán lại hôm hai mươi mốt tháng Mười Hai, còn khoảng tám mươi sáu phẩy một triệu, em tự tính. "
           "Điều này nghĩa là gì với túi tiền anh chị? Khoảng chênh giữa hai cột đã gấp đôi, từ hai triệu lên bốn triệu đồng mỗi lượng.")),
 D3('vp', ('huy', 'chitay', 'smile'), (HOA, 'noi', 'worried'), 'CHI TIẾT 2 · DÒNG NGÀY Ở GÓC SỔ', ('CHI TIẾT 2: ĐẾN HẠN 2/1/2027', 'RÚT TRƯỚC: LÃI KHÔNG KỲ HẠN'),
    ("Chi tiết hai, dòng ngày in ở góc sổ: đến hạn ngày hai tháng Một năm sau, rơi vào thứ Bảy, nên ra ngân hàng ngày làm việc gần nhất. "
     "Theo Thông tư số 04 năm hai nghìn không trăm hai mươi hai của Ngân hàng Nhà nước, rút trước hạn thì lãi tối đa bằng lãi không kỳ hạn thấp nhất. Đó là lãi của tiền gửi rút lúc nào cũng được, rất thấp."), nguoc=True),
 dict(k='text', anh=P4, cap=('TT 04/2022/TT-NHNN', 'RÚT TRƯỚC HẠN MẤT GẦN HẾT LÃI'), cols=CC,
      say=("Rút hôm thứ Ba, chỉ ít ngày trước hạn, là bỏ gần hết phần lãi.")),
 D3('vp', ('huy', 'chitay', 'smile'), (THANG, 'noi', 'worried'), 'CHI TIẾT 3 · TỜ LỊCH THÁNG MỘT', ('CHI TIẾT 3: 29/1/2026', 'VÀNG THẾ GIỚI LÊN ĐỈNH'),
    ("Chi tiết ba, tờ lịch tháng Một có ngày hai mươi chín khoanh đỏ. Hôm ấy anh Thắng nói khắp tổ thợ: thấy chưa, phải mua vàng mới lời. "
     "Đó là ngày giá vàng thế giới, không phải giá trong nước, đóng cửa cao nhất năm, cao hơn ngày hai tháng Một khoảng hai mươi hai phẩy tám phần trăm, em tự tính."), nguoc=True),
 dict(k='hook', cap=('CẢM GIÁC Ở LẠI ĐỈNH 29/1', 'GIÁ THÌ ĐI TIẾP'), cols=CR, moc=True,
      label='Vàng thế giới, USD/ounce – đỉnh 29/1 và hôm nay',
      chart=CH_GB,
      say=("Cảm giác của anh Thắng dừng ở vòng hai, đỉnh giá thế giới. Giá thì đi tiếp. "
           "Đến ngày hai mươi hai tháng Mười Hai, vàng thế giới thấp hơn ngày hai tháng Một khoảng mười sáu phẩy sáu phần trăm.")),
 dict(k='bars', anh=P1, cap=('100 TRIỆU SAU MỘT NĂM', 'BA KÊNH HỤT VỐN'), cols=CR, moc=True,
      top='TRIỆU ĐỒNG · ĐÔ LA 17/12 · VN-INDEX 22/12 · VÀNG SJC 21/12 · EM TỰ TÍNH',
      bars=[('Đô la', 98.0, V_, '98,0'), ('Theo VN-Index', 90.6, R_, '90,6'), ('Vàng miếng SJC', 86.1, R_, '86,1')],
      say=("Ba kênh hụt vốn. Đô la hụt ít nhất, còn khoảng chín mươi tám triệu. Vàng miếng hụt nhiều nhất. "
           "Sổ tiết kiệm, nếu đợi đến hạn, là kênh duy nhất có lãi.")),
 D3('vp', ('huy', 'chitay', 'smile'), (HOA, 'noi', 'relief'), 'TRẢ LỜI BA CÂU CỦA CHỊ HOA', ('SỔ VỀ NHẤT NẾU ĐỦ KỲ', 'NĂM SAU CÓ THỂ KHÁC'),
    ("Vậy em trả lời thẳng ba câu. Vàng, tính theo giá tiệm mua lại, còn khoảng tám mươi sáu triệu. "
     "Rút sổ hôm nay thì mất gần hết lãi; đợi đến hạn mới đủ. Anh Thắng nghĩ vàng thắng vì nhớ ngày đỉnh, không nhớ giá hôm nay. "
     "Nhưng năm sau có thể khác hoàn toàn, như năm hai nghìn không trăm hai mươi mốt rồi năm hai nghìn không trăm hai mươi hai. Em không đoán năm tới.")),
 dict(k='text', anh=P1, cap=('NĂM SAU', 'CÓ THỂ KHÁC HOÀN TOÀN'), cols=CC,
      say=("Một năm chỉ là một năm. Kênh về nhất năm nay chưa chắc giữ ngôi năm sau.")),
 # ---------------- CHƯƠNG 4 ----------------
 dict(k='cards', ch='Chương 4 – Ba con đường cho một trăm triệu', anh=P3, cap=('3 CON ĐƯỜNG', 'CHO 100 TRIỆU NĂM SAU'), cols=CC, moc=True,
      cards=[('GỬI TIẾP SỔ', 'Biết trước tiền lãi', 'Phải để đủ kỳ hạn'), ('CHIA NHIỀU NGẢ', 'Không dồn một kênh', 'Mỗi ngả tính giá bán lại'), ('GIỮ TIỀN DÙNG SỚM', 'Khoản cần trong năm', 'Không để kênh lên xuống')],
      say=("Ba con đường, em không chọn thay. Một, gửi tiếp sổ: biết trước tiền lãi, phải để đủ kỳ hạn. "
           "Hai, chia nhiều ngả, với điều kiện ngả nào cũng tính bằng giá bán lại được. Ba, khoản nào cần dùng trong năm thì không để ở kênh lên xuống mạnh.")),
 dict(k='chat', anh=P4, cap=('"ĐỂ SỔ TỚI NGÀY ĐẾN HẠN', 'RỒI TÍNH TIẾP"'), cols=CC, moc=True, chat=dict(ten='Hoa', tv='Đang hoạt động', gio='11:20', mau=G_, msgs=[
        ('Hoa', 'Em để sổ tới ngày đến hạn nhé'),
        ('me', 'Ừ, anh gỡ tờ lịch tháng Một rồi'),
        ('Hoa', 'Sau đó ngồi tính tiếp, tính bằng giá mua vào')]),
      say=("Trưa thứ Tư, chị Hoa nhắn sẽ để sổ tới ngày đến hạn. Anh Thắng báo đã gỡ tờ lịch tháng Một.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=P2, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN NHÀ MÌNH CÒN BAO NHIÊU?'), cols=CC, moc=True,
      items=[('A. Còn từ 100% trở lên', G_), ('B. Còn từ 95% đến dưới 100%', V_), ('C. Còn dưới 95% số đã bỏ ra', R_)],
      say=("Phép thử cho nhà mình. Anh chị lấy giá bán lại được hôm nay của khoản để dành, chia cho số tiền đã bỏ ra. "
           "A, còn từ một trăm phần trăm trở lên. B, từ chín mươi lăm phần trăm đến dưới một trăm. C, dưới chín mươi lăm phần trăm. Mốc em tự đặt.")),
 dict(k='giay', anh=P3, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KHI QUYẾT 100 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='3 ĐIỀU NÊN THEO DÕI', so='Em gợi ý ghi ra một tờ giấy', dau='GHI NHỚ', dieu=[
        ('Một', 'NGÀY ĐẾN HẠN TRÊN SỔ'), ('Hai', 'CHÊNH GIÁ MUA, BÁN HÔM ẤY'), ('Ba', 'LÃI 12 THÁNG KHI TÁI TỤC')]),
      say=("Ba điều nên theo dõi. Một, ngày đến hạn trên sổ. Hai, khoảng chênh giá mua và giá bán đúng ngày định mua. "
           "Ba, lãi kỳ hạn mười hai tháng khi tái tục, tức là gửi tiếp kỳ mới.")),
 D3('pk', (THANG, 'noi', 'relief'), (HOA, 'noi', 'smile'), 'KẾT · TỐI CHỦ NHẬT · NHÀ ANH THẮNG', ('SỔ CHỜ ĐẾN HẠN', 'TỜ LỊCH ĐÃ GỠ'),
    ("Tối Chủ nhật, chỗ tờ lịch cũ là tờ giấy chị Hoa viết: sổ đến hạn, ra ngân hàng. "
     "Anh Thắng không còn tiếc. Anh chỉ ghi thêm một dòng: năm sau tính lại, bằng giá bán lại được."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN ĐỂ DÀNH NĂM 2026'), cols=CC,
      say=("Tiền để dành nhà anh chị, tính bằng giá bán lại được hôm nay, đang ở A, từ một trăm phần trăm trở lên? "
           "B, từ chín mươi lăm phần trăm đến dưới một trăm? Hay C, dưới chín mươi lăm phần trăm?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = '100 Triệu Đầu 2026: Vàng 152,8 Hay Sổ 5,2% – Ai Thắng?'
MT = ("100 triệu để dành từ ngày 2/1/2026, để ở vàng miếng, sổ tiết kiệm 12 tháng, đô la hay đi theo VN-Index thì cuối năm còn bao nhiêu? "
      "Anh Thắng, 38 tuổi, thợ điện lạnh ở Bình Dương cũ (nay thuộc TP.HCM), cùng vợ là chị Hoa, xếp hạng bốn kênh theo cảm giác – rồi tính lại bằng giá báo đăng. "
      "Ba chi tiết, một lần trước (VN-Index 2021–2022) và một phép thử 5 phút. Sổ 100 triệu của chị Hoa (gửi trực tuyến 2/1/2026, ngày ngân hàng và sàn chứng khoán nghỉ Tết Dương lịch; lãi lấy khoảng 5,2% như mức tại quầy các ngân hàng lớn) là ví dụ giả định; ba kênh còn lại là phép tính \"nếu\" trên giá báo đăng. "
      "Lưu ý: vàng tính cùng một thương hiệu (SJC); VN-Index là chỉ số giá, chưa tính phí, thuế, cổ tức; đô la tính cùng một ngân hàng. "
      "Năm sau có thể khác hoàn toàn – video không dự đoán giá năm 2027.\n\n"
      "Nguồn số liệu:\n"
      "• Báo Văn hóa 2/1/2026: vàng miếng SJC 150,8 (mua vào) – 152,8 (bán ra) triệu đồng/lượng\n"
      "• Báo Lào Cai 21/12/2026, Báo Lâm Đồng 21/12/2026: vàng miếng SJC 131,5 (mua vào) – 135,5 (bán ra) triệu đồng/lượng\n"
      "• Thị trường Tài chính Tiền tệ 1/1/2026 và 6/1/2026: lãi tiết kiệm kỳ hạn 12 tháng của Vietcombank, BIDV, VietinBank 5,2%/năm\n"
      "• Thương hiệu và Công luận 2/1/2026: Vietcombank niêm yết USD 26.047 – 26.377 đồng/USD (mua – bán)\n"
      "• CafeF 17/12/2026: 15h30 ngày 17/12/2026 Vietcombank mua USD tiền mặt 25.850, chuyển khoản 25.880, bán ra 26.260 đồng/USD\n"
      "• Thị trường Tài chính Tiền tệ 30/12/2025: ngân hàng, sàn chứng khoán nghỉ Tết Dương lịch, gồm ngày 2/1/2026 (VN-Index lấy phiên đầu năm 5/1)\n"
      "• Thông tư 04/2022/TT-NHNN: rút tiền gửi trước hạn, lãi suất tối đa bằng lãi suất không kỳ hạn thấp nhất của tổ chức nhận gửi\n"
      "• VN-Index (dữ liệu giá đóng cửa): 31/12/2024 = 1.266,78; 31/12/2025 = 1.784,49; phiên đầu năm 5/1/2026 = 1.788,40; 22/12/2026 = 1.619,59 điểm\n"
      "• Vàng thế giới (dữ liệu giá đóng cửa, USD/ounce): 31/12/2024 = 2.641,0; 31/12/2025 = 4.341,1; 2/1/2026 = 4.329,6; 29/1/2026 = 5.318,4; 22/12/2026 = 3.609,2\n"
      "• Lần trước – Báo Pháp luật Việt Nam 31/12/2021: VN-Index đóng cửa 2021 ở 1.498,28 điểm, cả năm tăng 35,73%. Vietnam News 12/1/2023: cuối 2022 VN-Index 1.007,09 điểm, giảm 32,78% so với cuối 2021\n"
      "• Em tự tính: vàng 100 triệu ÷ 152,8 = 0,6545 lượng; × 131,5 = 86,06 triệu; × 135,5 = 88,68 triệu; × 150,8 = 98,69 triệu. "
      "Sổ 12 tháng: 100 × 5,2% = 5,2 triệu lãi, đủ kỳ nhận 105,2 triệu (đến hạn 2/1/2027 là thứ Bảy – ra ngân hàng ngày làm việc gần nhất). Vàng thế giới gộp 2 năm: 3.609,2 ÷ 2.641,0 = +36,7%. "
      "Đô la: 100 triệu ÷ 26.377 = 3.791 USD × 25.850 = 98,0 triệu. VN-Index: 100 × 1.619,59 ÷ 1.788,40 = 90,56 triệu. "
      "VN-Index 2025: +40,9%; vàng thế giới 2025: +64,4%; vàng thế giới 2/1 → 29/1/2026: +22,8%; 2/1 → 22/12/2026: −16,6%. "
      "Cuối 2020 ≈ 1.498,28 ÷ 1,3573 ≈ 1.103,9 điểm, nên cuối 2022 thấp hơn cuối 2020 khoảng 8,8%; 22/12/2026 cao hơn cuối 2024 khoảng 27,9%. Mốc 95%/100% trong phép thử là mốc tự đặt để soi.\n\n"
      "Giá vàng, lãi suất, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-28', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt',
    du_phong='Nếu 28/12 đã đủ thì chuyển 29/12 07:00 (kiểm lại giá SJC mua vào; nếu lệch quá 2 triệu/lượng so với 131,5 thì sửa tiêu đề/bìa "86")',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['100 triệu đầu tư gì', 'tổng kết năm 2026', 'giá vàng SJC', 'lãi suất tiết kiệm 12 tháng', 'VN-Index 2026', 'tỷ giá USD', 'gửi tiết kiệm hay mua vàng', 'chênh lệch giá mua bán vàng', 'để dành tiền', 'chứng khoán Huy Nguyễn'],
    bia_hook=['ANH ĐOÁN VÀNG', 'SỐ THẬT???'], badge='100 TRIỆU TỪ 2/1/2026', bia_anh=HCM,
    bia_hook_b=['AI CŨNG TIẾC', 'VÀNG. ĐÚNG???'], badge_b='TỔNG KẾT NĂM 2026',
    bia_hook_c=['2021 TĂNG 36%', '2022 GIẢM 33%'], badge_c='LẦN TRƯỚC VN-INDEX',
    reel_hook='100 TRIỆU TỪ ĐẦU NĂM 2026|VÀNG, SỔ, ĐÔ, CỔ PHIẾU CÒN BAO NHIÊU???',
    fb_post=("100 triệu để dành từ 2/1/2026: vàng miếng, sổ tiết kiệm 12 tháng, đô la hay đi theo VN-Index – cuối năm còn bao nhiêu? (giá báo đăng 17–22/12/2026)\n"
             "👉 Ai cũng tiếc vì không mua vàng – nhưng tính lại bằng số thật thì sao?\n👉 Năm 2021 VN-Index tăng 35,73%, năm 2022 giảm 32,78% – năm dẫn đầu có giữ ngôi?\n"
             "Ba chi tiết và một phép thử 5 phút cho tiền để dành nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: 100 TRIỆU TỪ 2/1/2026 – VÀNG, SỔ, ĐÔ, VN-INDEX (NV1 23/12/2026). %d cảnh 3D + 4 cảnh nến tuần.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'VNINDEXW': VW[::-1], 'VANGW': GW[::-1]}, open(LO + '/px_tuan.json', 'w'), ensure_ascii=False)   # engine: mới nhất trước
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
    print('nến VNI', NA, VA[0][0], NB, VB[0][0], '| vàng', NG, GA[0][0], GA[-1], '| ảnh thật', sum(1 for c in S if str(c.get('anh', '')).startswith('File:') and c['k'] == 'text'))
    print('tiêu đề 40 ký tự đầu:', TIEU[:40])
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
