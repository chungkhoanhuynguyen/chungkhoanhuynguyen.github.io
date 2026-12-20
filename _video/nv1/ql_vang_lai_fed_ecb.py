# -*- coding: utf-8 -*-
# NV1 21/12/2026 – VIDEO DÀI kênh chính "Giá vàng từ 190,2 về 135,5 triệu: Vì sao lãi tăng vàng giảm?" (KEY CH2412VG, lô 20261221_0302, đăng thứ Năm 24/12/2026 12:00)
# Góc mới (khác CH2112VN "nhẫn 155,2 -> 130,5", CH1512 Fed–giá đô, CH1412VS SJC chênh thế giới): CƠ CHẾ lãi suất – vàng + người mua lúc đỉnh 2026. Không dự báo giá, không hô mua/bán.
# Nguồn (đã mở trang gốc 21/12/2026; WiData không gọi):
#  - Báo Pháp luật (Doanh nhân) 10/12/2026 07:06: ngày 9/12 FOMC tăng 25 điểm cơ bản, biên độ 4–4,25%; lần tăng thứ hai trong năm.
#  - VCCI 11/12/2026 10:56: lần tăng thứ hai trong ba tháng, sau ba năm không tăng; 4–4,25% hiệu lực 10/12; PCE tháng 10 tăng 3,8% (tháng trước 3,6%).
#  - Al Jazeera 16/9/2026: Fed tăng lần đầu sau hơn ba năm, lên 3,75–4%.
#  - VTC News 29/1/2026 08:10: Fed giữ nguyên lãi 3,5–3,75% (họp tháng 1/2026).
#  - VnEconomy 18/12/2026 07:29: ECB tăng 0,25 điểm % ngày thứ Năm 17/12/2026, lãi điều hành 2,5% -> 2,75%; lạm phát eurozone tháng 11 là 3,7%.
#    (Đề NV1 ghi "ECB 18/12" – tin gốc là quyết định ngày 17/12, báo VN đăng 18/12 => phim nói 17/12.)
#  - Báo Pháp luật (Doanh nhân) 14/12/2026 15:38: vàng lùi về quanh 3.691 USD/oz sau đợt tăng lãi của Fed; vàng không trả lãi, lãi suất thực và lợi suất trái phiếu Mỹ cao
#    => chi phí cơ hội giữ vàng tăng; USD phục hồi thêm áp lực; tháng 11 quỹ ETF vàng vật chất bị rút ròng khoảng 1,6 tỷ USD.
#  - Thị trường Tài chính Tiền tệ 29/1/2026 11:06: 10h ngày 29/1/2026 vàng miếng SJC BTMC 187,2 – 190,2; DOJI, Phú Quý 187,3 – 190,3 triệu/lượng.
#    CafeF 26/10/2026: ngày 29/1/2026 vàng miếng SJC niêm yết 187,2 (mua) – 190,2 (bán) – đỉnh.
#  - Noti mở đầu 06:30 dẫn Báo Hà Tĩnh (05:00). Báo Gia Lai 20/12/2026 09:00: vàng miếng SJC 131,5 (mua) – 135,5 (bán), không đổi so với 19/12; thế giới 3.657,61 USD/oz (23h 19/12), quy đổi khoảng 115,8 triệu/lượng chưa thuế phí.
#    Báo Hà Tĩnh 20/12/2026 05:00: vàng miếng SJC (SJC, DOJI, PNJ, BTMH) 131,5 – 135,5.
#  - Lần trước: World Gold Council 10/7/2025 "What's a bear case for gold": 9/1980 667 USD/oz -> 6/1982 318 USD/oz, giảm 52%; Volcker nâng lãi tới 20% (3/1980, 5/1981),
#    lãi vượt xa lạm phát, đô la mạnh lên. LBMA Alchemist số 118: vàng chạm 850 USD/oz thoáng qua tháng 1/1980.
#    Federal Reserve History "Volcker's Announcement of Anti-Inflation Measures": lạm phát đỉnh 11,6% tháng 3/1980; lãi quỹ liên bang kỷ lục 20% cuối 1980.
#  - Thế giới (data/wm.bin, giá đóng cửa ngày HĐ tương lai vàng; DXY; lợi suất TP Mỹ 10 năm; USD/VND): 29/1/2026 vàng 5.318,4 (đóng cửa cao nhất 2026), DXY 96,28, US10Y 4,227%, USD/VND 26.020;
#    16/9/2026 vàng 4.399,7, US10Y 5,006%; 9/12/2026 vàng 3.801,8; 18/12/2026 vàng 3.677,9, DXY 106,44, US10Y 4,979%, USD/VND 26.115. Nến tuần dựng từ giá đóng cửa ngày.
#    (Đỉnh TRONG PHIÊN 29/1 cao hơn – nhãn chỉ ghi giá ĐÓNG CỬA.)
# Em tự tính (python): 1 lượng = 37,5 g = 1,2057 oz; đỉnh 5.318,4 x 1,2057 x 26.020 = 166,8 tr/lượng; 18/12: 3.677,9 x 1,2057 x 26.115 = 115,8 tr; chênh 51,0 tr.
#   Vàng TG 3.677,9/5.318,4 - 1 = -30,8%; trước lần tăng đầu (29/1 -> 16/9): 4.399,7/5.318,4 - 1 = -17,3%; từ 16/9 -> 18/12: -16,4%. DXY +10,6%; US10Y +0,75 điểm %.
#   SJC: 190,2 (bán ra 29/1) - 131,5 (mua vào 20/12) = 58,7 tr/lượng (30,9%), mỗi chỉ 5,87 tr; trong đó 190,2 - 135,5 = 54,7 tr do giá bán ra giảm + 4 tr chênh mua–bán hiện tại.
#   1980: 318/667 - 1 = -52,3% (WGC ghi 52%).
# Bà Sáu Hiền (62, tạp hoá Cần Thơ), cháu Tín (29, kế toán), ông Bảy (chủ quán cà phê đầu hẻm) là nhân vật hư cấu; 1 lượng vàng miếng mua 10h 29/1/2026 là giả định.
import os, sys, json, datetime
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
sys.path.insert(0, CW); import hncodec
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261221_0302'
KEY = 'CH2412VG'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

# ---- nến tuần từ giá đóng cửa ngày (data/wm.bin) ----
_w = hncodec.load(CW + '/data/wm.bin'); _E = datetime.date(1970, 1, 1)
def _ser(n):
    s = [x for x in _w['s'] if x[0] == n][0]
    return [_E + datetime.timedelta(days=x) for x in s[5]], s[6]
def _tuan(D, C, nd):
    W = {}; prev = None
    for d, c in zip(D, C):
        mon = (d - datetime.timedelta(days=d.weekday())).isoformat()
        if mon not in W: W[mon] = [mon, prev if prev else c, c, c, c, 0]
        w = W[mon]; w[2] = max(w[2], c); w[3] = min(w[3], c); w[4] = c; prev = c
    return [[w[0]] + [round(x, nd) for x in w[1:5]] + [0] for w in sorted(W.values())]
_gD, _gC = _ser('gold'); _dD, _dC = _ser('dxy'); _uD, _uC = _ser('us10'); _vD, _vC = _ser('usdvnd')
GW = _tuan(_gD, _gC, 1); DW = _tuan(_dD, _dC, 2)
_g = dict(zip([x.isoformat() for x in _gD], _gC)); _d = dict(zip([x.isoformat() for x in _dD], _dC))
_u = dict(zip([x.isoformat() for x in _uD], _uC)); _v = dict(zip([x.isoformat() for x in _vD], _vC))
assert _gD[-1].isoformat() == '2026-12-18' and _gC[-1] == 3677.9
assert _g['2026-01-29'] == 5318.4 and max(c for d, c in _g.items() if d >= '2026-01-01') == 5318.4
assert _g['2026-09-16'] == 4399.7 and _g['2026-12-09'] == 3801.8
assert (_d['2026-01-29'], _d['2026-12-18']) == (96.28, 106.44) and (_u['2026-01-29'], _u['2026-12-18']) == (4.227, 4.979)
assert (_v['2026-01-29'], _v['2026-12-18']) == (26020.0, 26115.0) and (_u['2026-09-16'], _u['2026-12-18']) == (5.006, 4.979)
OZ = 37.5 / 31.1034768
QD1 = round(5318.4 * OZ * 26020 / 1e6, 1); QD2 = round(3677.9 * OZ * 26115 / 1e6, 1); assert (QD1, QD2) == (166.8, 115.8)
assert round((3677.9 / 5318.4 - 1) * 100, 1) == -30.8 and round((4399.7 / 5318.4 - 1) * 100, 1) == -17.3 and round((3677.9 / 4399.7 - 1) * 100, 1) == -16.4
assert round((106.44 / 96.28 - 1) * 100, 1) == 10.6 and round(4.979 - 4.227, 2) == 0.75
assert round(190.2 - 131.5, 1) == 58.7 and round((131.5 / 190.2 - 1) * 100, 1) == -30.9 and round(190.2 - 135.5, 1) == 54.7 and round(135.5 - 131.5, 1) == 4.0
assert round((318 / 667 - 1) * 100) == -52
for _x, _t in [('2026-01-29', 3), ('2026-09-16', 2), ('2026-12-09', 2), ('2026-12-17', 3), ('2026-12-20', 6), ('2026-12-21', 0), ('2026-12-22', 1), ('2026-12-23', 2), ('2026-12-24', 3)]:
    assert datetime.date.fromisoformat(_x).weekday() == _t, _x
N1 = 48; G1 = GW[-N1:]; i1 = lambda d: [r[0] for r in G1].index(d)
N2 = 20; G2 = GW[-N2:]; i2 = lambda d: [r[0] for r in G2].index(d)
N3 = 48; D1 = DW[-N3:]; i3 = lambda d: [r[0] for r in D1].index(d)
assert G1[i1('2026-01-26')][2] == 5318.4 and G1[-1][4] == 3677.9 and G2[i2('2026-09-14')][3] <= 4399.7 <= G2[i2('2026-09-14')][2]
assert G2[i2('2026-12-07')][3] <= 3801.8 <= G2[i2('2026-12-07')][2] and D1[i3('2026-01-26')][3] <= 96.28 and D1[-1][4] == 106.44

SAU = 'me'; TIN = 'cuong'; BAY = 'tu'
S = [
 # ---------------- MỞ ĐẦU ----------------
 dict(k='noti', ch='Mở đầu', cap=('VÀNG MIẾNG SÁNG 20/12', 'GIÁ BÁN RA 135,5 TRIỆU'), cols=CR, noti=dict(gio='06:30', ngay='Chủ nhật 20/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Hà Tĩnh · 20/12/2026', 'Vàng miếng SJC bán ra: 135,5 triệu/lượng', R_),
        ('Ghi chú', 'Lưu 29/1/2026', 'Mua 1 lượng vàng miếng, 10 giờ sáng', V_)]),
      say=("Nếu anh chị mua một lượng vàng đúng ngày giá cao nhất năm nay, sáng nay mang ra bán thì tiệm trả lại bao nhiêu? "
           "Sáng Chủ nhật ở Cần Thơ, bà Sáu Hiền, sáu mươi hai tuổi, bán tạp hoá, vừa kéo cửa tiệm. Bà đọc tin: vàng miếng, giá bán ra còn một trăm ba mươi lăm phẩy năm triệu đồng một lượng.")),
 D3('cf', (BAY, 'noi', 'smile'), (SAU, 'dienthoai', 'worried'), 'SÁNG CHỦ NHẬT · QUÁN CÀ PHÊ ĐẦU HẺM', ('"BÊN MỸ TĂNG LÃI', 'THÌ DÍNH GÌ TỚI VÀNG CỦA BÀ?"'),
    ("Bà ghé quán cà phê ông Bảy đầu hẻm. Ông Bảy nói: bên Mỹ vừa tăng lãi, vàng rớt là phải. "
     "Bà mở ví trả tiền, trong ví kẹp tờ một đô la cũ ai lì xì năm nào và tờ biên nhận mua vàng gấp tư. "
     "Bà kể cháu Tín vừa khoe cuốn sổ tiết kiệm mới mở. Rồi bà hỏi: bên Mỹ tăng lãi thì dính gì tới lượng vàng của bà ở Cần Thơ?")),
 dict(k='bignum', short=True, anh=HCM, cap=('MUA 29/1 GIÁ 190,2 TRIỆU', 'BÁN RA 20/12 CÒN 135,5 TRIỆU'), cols=CR,
      value=54.7, fmt='{:,.1f}', unit=' TRIỆU/LƯỢNG', top='VÀNG MIẾNG SJC · GIÁ BÁN RA 29/1/2026 VÀ 20/12/2026 · EM TỰ TÍNH',
      sub='Thị trường Tài chính Tiền tệ 29/1/2026 · Báo Hà Tĩnh 20/12/2026', col=R_,
      say=("Và đây là cú lật. Mười giờ sáng hai mươi chín tháng Một, đúng ngày vàng thế giới đóng cửa cao nhất năm, bà trả một trăm chín mươi phẩy hai triệu đồng cho một lượng vàng miếng. "
           "Sáng nay, giá bán ra còn một trăm ba mươi lăm phẩy năm triệu. Tính theo bảng giá, mỗi lượng đã thấp hơn năm mươi tư phẩy bảy triệu, em tự tính. "
           "Cuối phim có phép thử năm phút cho số vàng nhà anh chị.")),
 dict(k='checklist', anh=HCM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Cuốn sổ tiết kiệm của Tín', V_), ('2. Tờ một đô la cũ trong ví', V_), ('3. Tờ biên nhận gấp tư', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, cuốn sổ tiết kiệm cháu Tín mới mở. "
           "Hai, tờ một đô la cũ kẹp trong ví bà Sáu. Ba, tờ biên nhận mua vàng gấp tư.")),
 # ---------------- CHƯƠNG 1 ----------------
 dict(k='hook', ch='Chương 1 – Vàng thế giới từ đỉnh 2026 về đâu?', cap=('ĐÓNG CỬA CAO NHẤT 29/1/2026', 'TỚI THỨ SÁU 18/12/2026'), cols=CR, moc=True,
      label='Vàng thế giới, USD/ounce – mỗi cây nến là giá một tuần · giá đóng cửa',
      top='VÀNG THẾ GIỚI · GIÁ ĐÓNG CỬA 29/1/2026 VÀ 18/12/2026',
      chart=dict(sym='VANGW', weeks=N1, mas=[(10, (255, 196, 0))],
                 circles=[[i1('2026-01-26'), 5318.4, '29/1/2026: đóng cửa 5.318,4 USD', 2.0], [N1 - 1, G1[-1][4], '18/12/2026: đóng cửa 3.677,9 USD', 5.0]]),
      say=("Đây là vàng thế giới, mỗi cây nến là giá một tuần, tính bằng đô la Mỹ cho một ounce. Ounce là đơn vị cân vàng quốc tế, khoảng tám phẩy ba chỉ. "
           "Vòng thứ nhất: phiên hai mươi chín tháng Một, đóng cửa hơn năm nghìn ba trăm đô. Vòng thứ hai: thứ Sáu vừa rồi, gần ba nghìn bảy trăm đô.")),
 dict(k='giay', cap=('1 LƯỢNG THEO GIÁ THẾ GIỚI', 'TỪ 166,8 VỀ 115,8 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='VÀNG THẾ GIỚI QUY RA TIỀN VIỆT (EM TỰ TÍNH)', so='1 lượng ≈ 1,2 ounce · tỷ giá USD/VND thị trường (dữ liệu chungkhoanhuynguyen.com) · chưa thuế, phí', dau='EM TÍNH', dieu=[
        ('Ngày 29/1/2026', '166,8 TRIỆU/LƯỢNG'), ('Ngày 18/12/2026', '115,8 TRIỆU/LƯỢNG'), ('Chênh lệch', 'KHOẢNG 51 TRIỆU')]),
      say=("Một lượng vàng nặng khoảng một phẩy hai ounce. Em tự tính theo tỷ giá từng ngày. "
           "Ở đỉnh, một lượng theo giá thế giới đáng gần một trăm sáu mươi bảy triệu đồng. Thứ Sáu vừa rồi còn gần một trăm mười sáu triệu, chưa tính thuế phí. "
           "Mất khoảng năm mươi mốt triệu mỗi lượng.")),
 dict(k='noti', cap=('FED TĂNG LÃI NGÀY 9/12', 'ECB TĂNG LÃI NGÀY 17/12'), cols=CC, moc=True, noti=dict(gio='07:10', ngay='Chủ nhật 20/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Pháp luật · 10/12/2026', 'Fed tăng 0,25 điểm %, lên 4–4,25%', R_),
        ('Tin tức', 'Tóm tắt theo VnEconomy · 18/12/2026', 'ECB tăng lãi điều hành ngày 17/12, 2,5% lên 2,75%', V_)]),
      say=("Trong tháng này, hai ngân hàng trung ương lớn cùng tăng lãi. Ngày chín tháng Mười Hai, giờ Mỹ, Cục Dự trữ Liên bang Mỹ, gọi tắt là Fed, tăng thêm hai mươi lăm điểm cơ bản. "
           "Nói đời thường: cứ vay một trăm đô la một năm, tiền lãi nhiều thêm hai mươi lăm xu. "
           "Ngày mười bảy, Ngân hàng Trung ương châu Âu cũng tăng, lên gần hai phẩy tám phần trăm.")),
 dict(k='giay', cap=('LÃI ĐIỀU HÀNH LÀ GÌ?', 'MỨC LÃI GỐC CỦA CẢ ĐỒNG TIỀN'), cols=CC, moc=True, giay=dict(
        tieu_de='HAI QUYẾT ĐỊNH TRONG THÁNG 12/2026', so='Báo Pháp luật 10/12/2026 · VnEconomy 18/12/2026', dau='TIN THẬT', dieu=[
        ('Fed, ngày 9/12 giờ Mỹ', '4% ĐẾN 4,25%'), ('ECB, lãi điều hành 17/12', '2,75%'), ('Fed: lần tăng thứ hai', 'TRONG NĂM 2026')]),
      say=("Lãi điều hành là mức lãi gốc của cả một đồng tiền: tiền gửi, tiền vay bằng đô la đều dựa theo nó.")),
 D3('nh', (SAU, 'noi', 'worried'), None, 'SÁNG THỨ HAI · QUẦY GIAO DỊCH', ('"CÒN LƯỢNG VÀNG', 'TRONG TỦ CỦA BÀ THÌ SAO?"'),
    ("Sáng thứ Hai, bà Sáu ra ngân hàng rút tiền nhập hàng Tết. "
     "Bà hỏi: lượng vàng trong tủ của bà thì sao? Cô nhân viên cười: dạ, vàng thì bà hỏi tiệm vàng."), nv=True),
 dict(k='call', cap=('"BÀ CHƯA QUYẾT GÌ NHA', 'TỐI MAI CON GHÉ"'), cols=CC, moc=True, call=dict(ten='Tín', phu='Đang gọi', mau=G_, loi=[
        'Bà tính bán lượng vàng trước Tết', 'Bà chưa quyết gì nha bà', 'Tối mai con ghé']),
      say=("Bà gọi cho cháu Tín, hai mươi chín tuổi, kế toán. Bà bảo đang tính bán lượng vàng trước Tết. Tín nói bà chưa quyết vội, tối mai con ghé.")),
 dict(k='chat', cap=('"BÀ CHỤP GIÙM CON', 'HAI THỨ TRONG VÍ"'), cols=CC, moc=True, chat=dict(ten='Tín', tv='Đang hoạt động', gio='10:20', mau=G_, msgs=[
        ('Tín', 'Bà chụp giùm con tờ biên nhận với tờ một đô'),
        ('me', 'Tờ một đô thì liên quan gì con?'),
        ('Tín', 'Cuốn sổ của con, con mang theo luôn')]),
      say=("Lát sau, Tín nhắn bà chụp giùm tờ biên nhận và tờ một đô la cũ. Bà hỏi tờ một đô thì liên quan gì. Tín chỉ bảo cuốn sổ tiết kiệm, con mang theo luôn.")),
 D3('cf', (BAY, 'noi', 'smile'), (SAU, 'noi', 'worried'), 'CHIỀU THỨ HAI · QUÁN ÔNG BẢY', ('"HỒI ĐÓ BÊN MỸ LÃI', 'LÊN TỚI HAI CHỤC PHẦN TRĂM"'),
    ("Chiều thứ Hai, ông Bảy kể hồi trẻ thấy bên Mỹ đẩy lãi lên tới hai mươi phần trăm, vàng rớt hơn một nửa. "
     "Bà Sáu hỏi thật hay ông nhớ lộn. Ông Bảy gãi đầu.")),
 # ---------------- CHƯƠNG 2 ----------------
 dict(k='giay', ch='Chương 2 – Lần trước: Mỹ năm 1980 đến 1982', cap=('9/1980: 667 USD/OUNCE', '6/1982: 318 USD, GIẢM 52%'), cols=CC, moc=True, giay=dict(
        tieu_de='VÀNG THẾ GIỚI 1980 – 1982', so='Hội đồng Vàng Thế giới 10/7/2025 · LBMA', dau='LẦN TRƯỚC', dieu=[
        ('Tháng 1/1980, chạm thoáng qua', '850 USD/OUNCE'), ('Tháng 9/1980', '667 USD/OUNCE'), ('Tháng 6/1982', '318 USD, GIẢM 52%')]),
      say=("Lần trước là nước Mỹ đầu những năm tám mươi. Tháng Một năm một nghìn chín trăm tám mươi, vàng chạm tám trăm năm mươi đô một ounce trong chốc lát. "
           "Theo Hội đồng Vàng Thế giới, vàng từ sáu trăm sáu mươi bảy đô tháng Chín năm ấy rơi còn ba trăm mười tám đô tháng Sáu năm một nghìn chín trăm tám mươi hai. Giảm năm mươi hai phần trăm.")),
 dict(k='giay', cap=('LẠM PHÁT MỸ ĐỈNH 11,6%', 'FED ĐẨY LÃI LÊN 20%'), cols=CR, moc=True, giay=dict(
        tieu_de='VÌ SAO NĂM ẤY FED NÂNG LÃI', so='Federal Reserve History · Hội đồng Vàng Thế giới 10/7/2025', dau='LẦN TRƯỚC', dieu=[
        ('Lạm phát Mỹ 3/1980 (Fed History)', 'ĐỈNH 11,6%'), ('Lãi Fed, 3/1980 và 5/1981', 'LÊN TỚI 20%'), ('Lãi cao hơn hẳn lạm phát', 'VÀNG GIẢM 52%')]),
      say=("Vì sao? Lạm phát, tức tốc độ hàng hoá lên giá, ở Mỹ lên đỉnh mười một phẩy sáu phần trăm. Chủ tịch Fed khi đó nâng lãi tới hai mươi phần trăm, cao hơn hẳn lạm phát. "
           "Lãi cao vượt lạm phát, tức gửi tiền vẫn có lãi thật sau khi trừ phần hàng hoá lên giá. Hội đồng Vàng Thế giới xếp điều này vào các lý do khiến vàng rơi suốt hai năm.")),
 dict(k='checklist', anh=HCM, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: vàng lập đỉnh tháng 1', V_), ('Giống: Fed tăng lãi vì lạm phát', V_), ('Khác: nay vàng giảm trước Fed', G_), ('Khác: nay lạm phát Mỹ còn nhích', R_)],
      say=("Hai điểm giống. Cả hai lần, vàng lập đỉnh vào tháng Một. Và cả hai lần, Fed tăng lãi vì giá cả tăng nhanh. "
           "Hai điểm khác. Lần này vàng đã đi xuống nhiều tháng trước khi Fed tăng lần đầu. "
           "Và năm ấy lạm phát Mỹ đã qua đỉnh, còn nay thước đo giá Fed hay dùng vẫn nhích từ ba phẩy sáu lên ba phẩy tám phần trăm, theo VCCI.")),
 D3('pk', (SAU, 'noi', 'worried'), (TIN, 'noi', 'smile'), 'TỐI THỨ BA · NHÀ BÀ SÁU', ('"MẤT THẬT BAO NHIÊU?', 'BÁN TRƯỚC TẾT ĐƯỢC KHÔNG?"'),
    ("Tối thứ Ba, Tín đặt cuốn sổ tiết kiệm cạnh tờ biên nhận và tờ một đô. "
     "Bà Sáu hỏi ba câu: vàng của bà mất thật bao nhiêu, vì sao Mỹ tăng lãi mà vàng ở Cần Thơ rớt, và có nên bán trước Tết.")),
 # ---------------- CHƯƠNG 3 ----------------
 D3('vp', ('huy', 'chitay', 'smile'), (TIN, 'noi', 'worried'), 'SÁNG THỨ TƯ · VĂN PHÒNG', ('"VÌ SAO LÃI TĂNG', 'THÌ VÀNG HAY GIẢM ANH?"'),
    ("Sáng thứ Tư, hai bà cháu ghé văn phòng em. Tín hỏi: vì sao lãi tăng thì vàng hay giảm? "
     "Em bảo ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (SAU, 'noi', 'worried'), 'CHI TIẾT 1 · CUỐN SỔ TIẾT KIỆM', ('CHI TIẾT 1: TIỀN GỬI CÓ LÃI', 'VÀNG NẰM TỦ KHÔNG CÓ LÃI'),
    ("Chi tiết một, cuốn sổ tiết kiệm của Tín. Tiền trong sổ đẻ ra lãi. Lượng vàng trong tủ của bà thì không. "
     "Báo Pháp luật ngày mười bốn tháng Mười Hai viết: vàng không trả lãi, nên khi lãi suất Mỹ cao, cái giá của việc ôm vàng tăng lên. "
     "Cái giá ấy là phần lãi người giữ vàng bỏ lỡ."), nguoc=True),
 dict(k='giay', cap=('LÃI FED 3,5% LÊN 4%', 'TRÁI PHIẾU MỸ 4,23% LÊN 4,98%'), cols=CC, moc=True, giay=dict(
        tieu_de='GIỮ ĐÔ LA ĐƯỢC TRẢ LÃI NHIỀU HƠN', so='VTC News 29/1/2026 · VCCI 11/12/2026 · lợi suất: dữ liệu thị trường', dau='TIN THẬT', dieu=[
        ('Lãi Fed tháng 1/2026', '3,5% ĐẾN 3,75%'), ('Lãi Fed từ 10/12/2026', '4% ĐẾN 4,25%'), ('Trái phiếu Mỹ 10 năm, 29/1', '4,23%'), ('Trái phiếu Mỹ 10 năm, 18/12', '4,98%')]),
      say=("Ngày vàng lên đỉnh, Fed giữ lãi quanh ba phẩy năm phần trăm. Sau hai lần tăng, giữa tháng Chín và tháng Mười Hai, mức dưới đã lên bốn phần trăm. "
           "Lãi trái phiếu Chính phủ Mỹ mười năm, tức giấy vay nợ của nước Mỹ, lên từ khoảng bốn phẩy hai tới gần năm phần trăm. "
           "Điều này nghĩa là gì với túi tiền anh chị? Ai cầm đô la chỉ cần gửi hay mua trái phiếu là có lãi cao hơn, nên ôm vàng kém hấp dẫn hơn.")),
 D3('vp', ('huy', 'chitay', 'smile'), (SAU, 'noi', 'worried'), 'CHI TIẾT 2 · TỜ MỘT ĐÔ LA CŨ', ('CHI TIẾT 2: VÀNG TÍNH BẰNG ĐÔ', 'ĐỒNG ĐÔ MẠNH LÊN 10,6%'),
    ("Chi tiết hai, tờ một đô la trong ví bà. Vàng thế giới được niêm yết bằng đô la. Khi lãi Mỹ cao hơn, tiền khắp nơi đổ về đồng đô, đồng đô mạnh lên. "
     "Người cầm đồng tiền khác phải bỏ ra nhiều tiền hơn cho cùng một ounce vàng, nên sức mua vàng yếu đi. Báo Pháp luật cũng nêu đồng đô phục hồi gây thêm áp lực lên vàng."), nguoc=True),
 dict(k='hook', cap=('CHỈ SỐ ĐỒNG ĐÔ 29/1: 96,28', 'NGÀY 18/12/2026: 106,44'), cols=CC, moc=True,
      label='Chỉ số đô la DXY, điểm – mỗi cây nến là giá một tuần · giá đóng cửa',
      top='CHỈ SỐ ĐÔ LA DXY · ĐÓNG CỬA 29/1/2026 VÀ 18/12/2026 · EM TÍNH',
      chart=dict(sym='DXYW', weeks=N3, mas=[(10, (255, 196, 0))],
                 circles=[[i3('2026-01-26'), 96.28, '29/1/2026: 96,28 điểm', 2.0], [N3 - 1, D1[-1][4], '18/12/2026: 106,44 điểm', 5.0]]),
      say=("Đây là chỉ số đô la, đo sức mạnh đồng đô so với sáu đồng tiền lớn, mỗi nến một tuần. "
           "Vòng thứ nhất là ngày vàng lên đỉnh. Vòng thứ hai là thứ Sáu vừa rồi. Em tính ra đồng đô mạnh lên khoảng mười phẩy sáu phần trăm, đúng lúc vàng đi xuống.")),
 dict(k='hook', cap=('FED TĂNG LẦN 1 NGÀY 16/9', 'LẦN 2 NGÀY 9/12/2026'), cols=CR, moc=True,
      label='Vàng thế giới, USD/ounce – 20 tuần gần nhất, mỗi cây nến một tuần · giá đóng cửa',
      top='VÀNG THẾ GIỚI · ĐÓNG CỬA NGÀY FED TĂNG LÃI 16/9 VÀ 9/12/2026',
      chart=dict(sym='VANGW', weeks=N2, mas=[(5, (255, 196, 0))],
                 circles=[[i2('2026-09-14'), 4399.7, '16/9: Fed tăng lần 1 · 4.399,7 USD', 2.0], [i2('2026-12-07'), 3801.8, '9/12: Fed tăng lần 2 · 3.801,8 USD', 5.0]]),
      say=("Giờ phóng gần hai mươi tuần. Vòng thứ nhất là ngày Fed tăng lần đầu: vàng đã ở khoảng bốn nghìn bốn trăm đô, tức đã rơi hơn mười bảy phần trăm từ đỉnh, em tự tính. Vòng thứ hai là lần tăng tháng này. "
           "Từ lần tăng đầu tới nay, lãi trái phiếu Mỹ gần như đứng yên mà vàng vẫn giảm thêm khoảng mười sáu phần trăm, nên còn lý do khác. Riêng tháng Mười Một, các quỹ nắm vàng thật bị rút ròng khoảng một phẩy sáu tỷ đô, tức số tiền rút ra nhiều hơn số tiền bỏ vào, theo báo Pháp luật.")),
 D3('vp', ('huy', 'chitay', 'smile'), (SAU, 'noi', 'worried'), 'CHI TIẾT 3 · TỜ BIÊN NHẬN GẤP TƯ', ('CHI TIẾT 3: MUA GIÁ BÁN RA', 'BÁN LẠI THEO GIÁ MUA VÀO'),
    ("Chi tiết ba, tờ biên nhận gấp tư. Con số một trăm chín mươi phẩy hai triệu trên đó là giá tiệm bán ra. "
     "Nhưng khi bà bán lại, tiệm trả theo giá mua vào, luôn thấp hơn. Sáng hai mươi tháng Mười Hai, theo báo Gia Lai, hai giá ấy cách nhau bốn triệu đồng một lượng."), nguoc=True),
 dict(k='giay', cap=('MẤT 58,7 TRIỆU MỖI LƯỢNG', '54,7 DO GIÁ, 4 TRIỆU CHÊNH'), cols=CR, moc=True, giay=dict(
        tieu_de='LƯỢNG VÀNG MIẾNG CỦA BÀ SÁU (EM TỰ TÍNH)', so='Thị trường Tài chính Tiền tệ 29/1/2026 · Báo Gia Lai 20/12/2026', dau='EM TÍNH', dieu=[
        ('Giá bán ra giảm, 190,2 về 135,5', '54,7 TRIỆU'), ('Chênh mua – bán ngày 20/12', '4 TRIỆU'), ('Tổng nếu bán ngày 20/12', '58,7 TRIỆU'), ('Tính ra mỗi chỉ', 'GẦN 5,9 TRIỆU')]),
      say=("Em tự tính. Giá bán ra từ một trăm chín mươi phẩy hai về một trăm ba mươi lăm phẩy năm, giảm năm mươi tư phẩy bảy triệu. Cộng bốn triệu chênh mua bán, thành năm mươi tám phẩy bảy triệu. "
           "Điều này nghĩa là gì với túi tiền anh chị? Ai mua một chỉ ở đỉnh, nay bán lại hụt gần năm phẩy chín triệu, gần ba mươi mốt phần trăm số tiền đã trả.")),
 dict(k='bars', anh=HCM, cap=('BA CON SỐ', 'TRÊN CÙNG MỘT LƯỢNG VÀNG'), cols=CC, moc=True,
      top='VÀNG MIẾNG SJC, TRIỆU ĐỒNG/LƯỢNG · THỊ TRƯỜNG TÀI CHÍNH TIỀN TỆ 29/1/2026 · BÁO GIA LAI 20/12/2026',
      bars=[('Bán ra 29/1', 190.2, R_, '190,2 triệu'), ('Bán ra 20/12', 135.5, V_, '135,5 triệu'), ('Mua vào 20/12', 131.5, G_, '131,5 triệu')],
      say=("Cột đầu là giá bà đã trả. Cột giữa là giá tiệm bán ra hôm ấy. Cột cuối là tiền bà thật sự cầm về nếu bán. "
           "Em không đoán giá vàng sẽ đi đâu.")),
 D3('vp', ('huy', 'chitay', 'smile'), (SAU, 'noi', 'relief'), 'TRẢ LỜI BA CÂU CỦA BÀ SÁU', ('MẤT 58,7 TRIỆU NẾU BÁN 20/12', 'CHƯA BÁN, CHƯA LỖ THẬT'),
    ("Vậy em trả lời thẳng ba câu của bà Sáu. Một, nếu bán theo giá sáng hai mươi tháng Mười Hai, bà mất năm mươi tám phẩy bảy triệu, nhưng chưa bán thì chưa phải lỗ thật. "
     "Hai, Mỹ tăng lãi thì giữ đô la được trả lãi cao hơn và đồng đô mạnh lên, cả hai đè lên vàng; nhưng vàng đã rơi từ trước, nên lãi suất không giải thích hết. "
     "Ba, bán trước Tết hay không, em không chọn thay bà, vì không ai biết giá sau Tết.")),
 # ---------------- CHƯƠNG 4 ----------------
 dict(k='cards', ch='Chương 4 – Ba con đường cho lượng vàng mua lúc đỉnh', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO LƯỢNG VÀNG MUA LÚC ĐỈNH'), cols=CC, moc=True,
      cards=[('GIỮ NGUYÊN', 'Không cần tiền thì chưa bán', 'Chấp nhận giá lên xuống'), ('BÁN PHẦN CẦN TIÊU', 'Chỉ phần cần cho Tết', 'Tính theo giá mua vào'), ('KHÔNG MUA THÊM THEO TIN', 'Đợi đủ tiền nhàn rỗi', 'Nhớ khoản chênh 4 triệu')],
      say=("Bà Sáu có ba con đường. Một, giữ nguyên nếu chưa cần tiền, chấp nhận giá còn lên xuống. "
           "Hai, chỉ bán phần thật sự cần cho Tết, tính theo giá mua vào. "
           "Ba, không mua thêm chỉ vì đọc tin vàng rớt; nếu mua, dùng tiền nhàn rỗi và nhớ khoản chênh mua bán.")),
 dict(k='chat', cap=('"BÀ GHI THÊM MỘT DÒNG', 'GIÁ MUA VÀO MỖI TUẦN"'), cols=CC, moc=True, chat=dict(ten='Ông Bảy', tv='Đang hoạt động', gio='11:30', mau=G_, msgs=[
        ('me', 'Tôi chưa bán, Tết thiếu thì bán một chỉ thôi'),
        ('Ông Bảy', 'Vậy thằng Tín nói sao?'),
        ('me', 'Nó dặn ghi giá mua vào mỗi tuần, không ghi giá bán ra')]),
      say=("Gần trưa, bà nhắn ông Bảy: bà chưa bán, Tết thiếu thì bán một chỉ thôi. Tín dặn bà mỗi tuần ghi giá tiệm mua vào, không ghi giá bán ra nữa.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'BÁN THEO GIÁ MUA VÀO HÔM NAY?'), cols=CC, moc=True,
      items=[('A. Vẫn còn lời', G_), ('B. Lỗ dưới 20% tiền đã trả', V_), ('C. Lỗ từ 20% trở lên', R_)],
      say=("Phép thử cho nhà mình. Anh chị lấy giá tiệm mua vào hôm nay, nhân với số vàng đang giữ, rồi so với số tiền đã trả lúc mua. "
           "A, vẫn còn lời. B, lỗ dưới hai mươi phần trăm. C, lỗ từ hai mươi phần trăm trở lên. "
           "Mốc này em tự đặt để soi.")),
 dict(k='checklist', anh=HCM, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KHI MUA HAY BÁN VÀNG'), cols=CC, moc=True,
      items=[('Kỳ họp lãi suất tới của Fed', V_), ('Lãi trái phiếu Mỹ và đồng đô', V_), ('Chênh mua – bán ở tiệm', V_)],
      say=("Ba điều nên theo dõi. Một, kỳ họp lãi suất tới của Fed. "
           "Hai, lãi trái phiếu Mỹ và sức mạnh đồng đô. Ba, khoảng chênh mua bán ở tiệm.")),
 D3('pk', (SAU, 'noi', 'relief'), (TIN, 'noi', 'smile'), 'KẾT · NHÀ BÀ SÁU', ('CHƯA BÁN CHỈ NÀO', 'CHỈ GHI THÊM MỘT CỘT SỐ'),
    ("Tối thứ Tư, bà Sáu kẹp tờ một đô la vào sổ chi tiêu, cạnh tờ biên nhận, kẻ thêm một cột: giá tiệm mua vào, thứ Bảy nào cũng ghi. "
     "Bà chưa bán chỉ nào. Tín cất cuốn sổ tiết kiệm, cười: giờ bà biết vàng của bà cũng nghe tin bên Mỹ."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'VÀNG NHÀ MÌNH BÁN HÔM NAY'), cols=CC,
      say=("Nếu bán số vàng nhà anh chị theo giá tiệm mua vào hôm nay, so với số tiền đã trả, anh chị đang ở đâu? "
           "A, vẫn còn lời. B, lỗ dưới hai mươi phần trăm. Hay C, lỗ từ hai mươi phần trăm trở lên?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Giá vàng từ 190,2 về 135,5 triệu: Vì sao lãi tăng vàng giảm?'
MT = ("Giá vàng miếng SJC bán ra 190,2 triệu đồng/lượng lúc 10h ngày 29/1/2026 – ngày vàng thế giới đóng cửa cao nhất năm 2026; sáng 20/12/2026 còn 135,5 triệu (bán ra). "
      "Tháng 12/2026 Fed tăng lãi lần thứ hai trong năm (9/12, lên 4–4,25%) và ECB tăng lãi (17/12, lên 2,75%). Vì sao lãi tăng thì vàng hay giảm – và có phải lúc nào cũng vậy? Người mua lúc đỉnh hiện mất thật bao nhiêu? "
      "Bà Sáu Hiền, 62 tuổi, bán tạp hoá ở Cần Thơ, cùng cháu Tín, 29 tuổi, kế toán, ghép ba chi tiết; một lần trước (Mỹ 1980–1982) và một phép thử 5 phút. "
      "Video không dự báo giá vàng, không gợi ý mua hay bán; một lượng vàng miếng mua lúc 10h ngày 29/1/2026 là ví dụ giả định.\n\n"
      "Nguồn số liệu:\n"
      "• Báo Pháp luật (Doanh nhân) 10/12/2026: ngày 9/12 Fed tăng lãi 25 điểm cơ bản, biên độ 4–4,25%, lần tăng thứ hai trong năm\n"
      "• VCCI 11/12/2026: lần tăng thứ hai trong ba tháng, sau ba năm không tăng; lạm phát PCE tháng 10 tăng 3,8% (tháng trước 3,6%)\n"
      "• Al Jazeera 16/9/2026: Fed tăng lãi lần đầu sau hơn ba năm, lên 3,75–4%\n"
      "• VTC News 29/1/2026: Fed giữ nguyên lãi suất 3,5–3,75%\n"
      "• VnEconomy 18/12/2026: ECB tăng lãi ngày 17/12/2026, từ 2,5% lên 2,75%; lạm phát eurozone tháng 11 là 3,7%\n"
      "• Báo Pháp luật (Doanh nhân) 14/12/2026: vàng không trả lãi, khi lãi suất và lợi suất trái phiếu Mỹ cao thì chi phí cơ hội giữ vàng tăng; USD phục hồi thêm áp lực; tháng 11 quỹ ETF vàng vật chất bị rút ròng khoảng 1,6 tỷ USD\n"
      "• Thị trường Tài chính Tiền tệ 29/1/2026 (11:06): 10h ngày 29/1/2026 vàng miếng SJC 187,2 – 190,2 triệu đồng/lượng; CafeF 26/10/2026: đỉnh 29/1/2026 vàng miếng SJC 187,2 – 190,2\n"
      "• Báo Gia Lai 20/12/2026 (09:00) và Báo Hà Tĩnh 20/12/2026 (05:00): vàng miếng SJC mua vào 131,5 – bán ra 135,5 triệu đồng/lượng; Báo Gia Lai: vàng thế giới 3.657,61 USD/ounce (23h 19/12) quy đổi khoảng 115,8 triệu đồng/lượng chưa thuế phí\n"
      "• Lần trước – Hội đồng Vàng Thế giới 10/7/2025 (\"What's a bear case for gold\"): vàng từ 667 USD/ounce (9/1980) về 318 USD/ounce (6/1982), giảm 52%; Fed nâng lãi tới 20% (3/1980, 5/1981), lãi vượt xa lạm phát, USD mạnh lên. "
      "LBMA (Alchemist số 118): vàng chạm 850 USD/ounce thoáng qua tháng 1/1980. Federal Reserve History: lạm phát Mỹ đỉnh 11,6% tháng 3/1980\n"
      "• Vàng thế giới, chỉ số DXY, lợi suất trái phiếu Mỹ 10 năm, tỷ giá USD/VND: giá đóng cửa ngày, dữ liệu chungkhoanhuynguyen.com – vàng 5.318,4 USD/ounce (29/1/2026, đóng cửa cao nhất năm), 4.399,7 (16/9), 3.801,8 (9/12), 3.677,9 (18/12); "
      "DXY 96,28 (29/1) và 106,44 (18/12); lợi suất 10 năm 4,23% (29/1), 5,01% (16/9), 4,98% (18/12). Nến tuần dựng từ giá đóng cửa ngày\n"
      "• Em tự tính: 1 lượng = 37,5 g ≈ 1,2057 ounce; vàng thế giới quy đổi 5.318,4 × 1,2057 × 26.020 ≈ 166,8 triệu/lượng (29/1), 3.677,9 × 1,2057 × 26.115 ≈ 115,8 triệu (18/12), chênh ≈ 51 triệu; "
      "vàng thế giới 29/1 → 16/9: −17,3%, 16/9 → 18/12: −16,4%; DXY +10,6%; vàng miếng: 190,2 − 135,5 = 54,7 triệu (giá bán ra giảm) + 4 triệu chênh mua – bán = 58,7 triệu/lượng (≈30,9% số tiền đã trả), mỗi chỉ ≈ 5,87 triệu; "
      "1980–1982: 318 ÷ 667 − 1 ≈ −52%. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Giá vàng trong nước, thế giới cập nhật hằng ngày: https://chungkhoanhuynguyen.com/gia-vang-sjc-hom-nay.html\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-24', gio_goi_y='12:00', gio='12:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Số tiêu đề/bìa: SJC bán ra 29/1/2026 (190,2) và 20/12/2026 (135,5). Trước khi đăng 24/12 kiểm lại giá SJC bán ra ngày 23–24/12; lệch khỏi 135,5 thì sửa tiêu đề/bìa A và câu cảnh 1',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá vàng', 'giá vàng hôm nay', 'giá vàng SJC', 'Fed tăng lãi suất', 'ECB tăng lãi suất', 'vì sao lãi suất tăng vàng giảm', 'giá vàng thế giới', 'mua vàng lúc đỉnh', 'chênh lệch mua bán vàng', 'chứng khoán Huy Nguyễn'],
    bia_hook=['29/1: 190,2', '20/12: 135,5'], badge='VÀNG MIẾNG SJC BÁN RA', bia_anh=HCM,
    bia_hook_b=['FED TĂNG LÃI', 'VÀNG GIẢM???'], badge_b='LÃI SUẤT VÀ GIÁ VÀNG',
    bia_hook_c=['MUA LÚC ĐỈNH', 'LỖ THẬT???'], badge_c='NGƯỜI MUA THÁNG 1/2026',
    reel_hook='VÀNG 190,2 VỀ 135,5 TRIỆU|VÌ SAO LÃI TĂNG VÀNG GIẢM???',
    fb_post=("Giá vàng miếng SJC bán ra 190,2 triệu đồng/lượng ngày 29/1/2026, sáng 20/12/2026 còn 135,5 triệu (Thị trường Tài chính Tiền tệ, Báo Gia Lai).\n"
             "👉 Fed tăng lãi 9/12, ECB tăng lãi 17/12 – vì sao lãi tăng thì vàng hay giảm, và có phải lúc nào cũng vậy?\n👉 Người mua lúc đỉnh mất thật bao nhiêu?\n"
             "Vàng nhà anh chị đang ở A, B hay C?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: GIÁ VÀNG KHI FED, ECB TĂNG LÃI (NV1 21/12/2026). %d cảnh 3D + 3 nến tuần có chú thích (2 vàng, 1 DXY).\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'VANGW': GW[::-1], 'DXYW': DW[::-1]}, open(LO + '/px_tuan.json', 'w'), ensure_ascii=False)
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
    print('nến hook:', sum(1 for c in S if c['k'] == 'hook'), '| QĐ', QD1, QD2)
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
