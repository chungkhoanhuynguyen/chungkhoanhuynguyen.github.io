# -*- coding: utf-8 -*-
# BIÊN KỊCH 26/12/2026 – VIDEO DÀI kênh chính "Giá Vàng 10 Năm: 36 Triệu Lên 135 Triệu, Lương Đuổi Kịp?" (KEY CH0101GV, lô 20261226_0103, đăng thứ Sáu 1/1/2027 12:00)
# Đề: một tháng lương bình quân mua được mấy chỉ vàng SJC, cuối 2016 và nay. Ông Lợi (61, thợ điện, Thủ Đức) và con gái Ngân (33). Trung lập, không dự báo, không hô mua/bán.
# GIÁ VÀNG: MỘT thước = giá BÁN RA vàng miếng SJC, lần niêm yết cuối trong ngày, triệu đồng/lượng, webgia.com (số của Công ty SJC), mở trang từng ngày 26/12/2026:
#   2/1/2013 46,74 | 31/12/2015 32,70 (mua vào 32,20) | 31/12/2016 36,10 (mua vào 35,00) | 30/12/2017 36,44 | 31/12/2018 36,57 | 31/12/2019 42,75 | 24/2/2020 49,00 (22/2/2020 còn 46,05) |
#   31/12/2020 56,10 | 31/12/2021 61,65 | 31/12/2022 67,00 | 30/12/2023 74,00 | 31/12/2024 84,20 | 24/12/2026 135,50 (mua vào 131,50).
#   Đối chiếu: VnEconomy 30/12/2016: SJC TP.HCM 10h 35,75 – 36,55 (hôm sau 31/12 còn 36,10). 25/12/2026: data/sjc.bin + gia-vang-sjc-hom-nay.html: mua 131,5 – bán 135,5; thế giới quy đổi 114,27; chênh 21,23 (18,6%).
#   29/1/2026: giá cuối ngày 189,60 (mua vào 186,60), cùng thước cuối ngày với các ngày khác; trong ngày có lúc 191,3 => phim KHÔNG nói "cao nhất" ngoài phạm vi cuốn sổ.
# LƯƠNG: MỘT nhóm = lao động làm công ăn lương/hưởng lương, Điều tra lao động việc làm, Cục (Tổng cục) Thống kê, đã mở file PDF gốc:
#   quý 4/2012 3,805 triệu (Báo cáo LĐVL quý 2/2013, biểu 11) | quý 4/2016 5,080 triệu (Báo cáo LĐVL quý 4/2016, bảng trang 6; Q1 5,082, Q2 4,845, Q3 4,933) | 9 tháng 2026 10,1 triệu, +7,9% (Thông cáo báo chí 3/10/2026).
#   Kỳ khác nhau (quý 4 và 9 tháng) vì Cục chưa công bố quý 4/2026. Tên gọi: trước ghi "tiền lương bình quân", nay "thu nhập bình quân" (gồm làm thêm, thưởng, phụ cấp); cùng cuộc điều tra, cùng nhóm người; phim nói rõ.
#   Thử lại với bình quân 3 quý đầu 2016 (4,953): 4,953/3,61 = 1,37 chỉ, vẫn tròn 1,4. KHÔNG dùng 9,2 triệu (quý 3/2026, mọi lao động) vì khác nhóm.
# LẦN TRƯỚC: Hội đồng Vàng Thế giới 10/7/2025: 11/1987–8/1999 vàng giảm 48%, 493 xuống 255 USD/ounce, đợt dài nhất trong 5 đợt họ xét; 1989–1999 các NHTW bán ròng 3.554 tấn.
#   Hội đồng Vàng Thế giới, Gold Demand Trends quý 3/2026 (số liệu tới 3/11/2026): NHTW mua ròng 675 tấn trong 9 tháng 2026.
# NẾN: data/wm.bin (đóng cửa ngày HĐ tương lai vàng): 29/12/2023 2.071,8; 31/12/2025 4.341,1; 29/1/2026 5.318,4; 24/12/2026 3.646,7 USD/ounce.
# Em tự tính: chỉ = lượng/10. 3,805/4,674 = 0,81; 5,08/3,61 = 1,41; 10,1/13,55 = 0,75; 10,1/18,96 = 0,53 chỉ. Từ cuối 2016: lương ×1,99, vàng ×3,75. Từ đầu 2013: lương ×2,65, vàng ×2,90.
#   10 chỉ (31/12/2016 ... 31/12/2024 và 29/1/2026) = 68,4 triệu; bán theo giá mua vào 131,5/lượng = 131,5 triệu. Chỉ mua 29/1/2026: 18,96 - 13,15 = 5,81 triệu.
# Ông Lợi, Ngân là nhân vật minh hoạ; số chỉ, ngày mua là giả định. Chỉ lẻ thật bán đắt hơn chia đều lượng một chút, trên thẻ có ghi.
import os, sys, json, datetime
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
sys.path.insert(0, CW); import hncodec
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261226_0103'
KEY = 'CH0101GV'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
TD = 'File:Thu Duc skyline at night 07-11-2024.jpg'
SG = 'File:Saigon at Blue Hour.jpg'
XM = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
XM2 = 'File:Lascar Ho Chi Minh City - The capital of motorbikes (4607953274).jpg'
CHO = 'File:Saigon market vegetables.JPG'
DEM = 'File:Ho Chi Minh City skyline at night 12-10-2024 1.jpg'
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

# ---- kiểm số tự tính ----
MUA = [36.10, 36.44, 36.57, 42.75, 56.10, 61.65, 67.00, 74.00, 84.20, 189.60]
assert len(MUA) == 10 and round(sum(MUA) / 10, 1) == 68.4
assert [round(x, 2) for x in (3.805 / 4.674, 5.08 / 3.61, 10.1 / 13.55, 10.1 / 18.96)] == [0.81, 1.41, 0.75, 0.53]
assert [round(x, 2) for x in (10.1 / 5.08, 135.5 / 36.1, 10.1 / 3.805, 135.5 / 46.74)] == [1.99, 3.75, 2.65, 2.90]
assert round(18.96 - 13.15, 2) == 5.81
# ---- nến tuần vàng thế giới (data/wm.bin) ----
_g = [x for x in hncodec.load(CW + '/data/wm.bin')['s'] if x[0] == 'gold'][0]
_D = [datetime.date(1970, 1, 1) + datetime.timedelta(days=x) for x in _g[5]]; _C = _g[6]
_W = {}; _prev = None
for d, c in zip(_D, _C):
    if d > datetime.date(2026, 12, 24): break
    mon = (d - datetime.timedelta(days=d.weekday())).isoformat()
    if mon not in _W: _W[mon] = [mon, _prev if _prev else c, c, c, c]
    w = _W[mon]; w[2] = max(w[2], c); w[3] = min(w[3], c); w[4] = c; _prev = c
GW = [[w[0]] + [round(x, 1) for x in w[1:5]] + [0] for w in sorted(_W.values())]
_c = dict(zip([x.isoformat() for x in _D], _C))
assert (_c['2023-12-29'], _c['2026-01-29'], _c['2026-12-24']) == (2071.8, 5318.4, 3646.7) and GW[-1][4] == 3646.7
def tuan(ds, n): return [r[0] for r in GW[-n:]].index(ds)
N2 = 54
G25 = [r for r in GW if r[0] <= '2025-12-29']; G25[-1] = G25[-1][:]   # nến chương 1 dừng 31/12/2025
_t = [c for d, c in zip(_D, _C) if datetime.date(2025, 12, 29) <= d <= datetime.date(2025, 12, 31)]
G25[-1][2:5] = [max(G25[-1][1], *_t), min(G25[-1][1], *_t), _t[-1]]
assert G25[0][0] == '2023-12-25' and G25[0][4] == 2071.8 and G25[-1][4] == 4341.1 and round(4341.1 / 2071.8, 2) == 2.10
assert max(GW[-N2:], key=lambda r: r[2])[:3:2] == ['2026-01-26', 5318.4]

LOI = 'bohung'; NGAN = 'linh'
S = [
 dict(k='giay', ch='Mở đầu', cap=('CUỐI 2016: 36,1 TRIỆU/LƯỢNG', '24/12/2026: 135,5 TRIỆU/LƯỢNG'), cols=CR, giay=dict(
        tieu_de='GIÁ BÁN RA VÀNG MIẾNG SJC', so='webgia.com theo Công ty SJC · 31/12/2016 và 24/12/2026', dau='TIN THẬT', dieu=[
        ('Ngày 31/12/2016', '36,1 TRIỆU/LƯỢNG'), ('Ngày 24/12/2026', '135,5 TRIỆU/LƯỢNG')]),
      say=("Một tháng lương của anh chị mua được mấy chỉ vàng? "
           "Cuối năm hai nghìn không trăm mười sáu, một lượng vàng miếng bán ra ba mươi sáu triệu một trăm nghìn đồng. "
           "Hôm hai mươi bốn tháng Mười Hai vừa rồi, một trăm ba mươi lăm triệu năm trăm nghìn. Một lượng, hay một cây, là mười chỉ.")),
 dict(k='chat', cap=('"BỐ MUA MỖI NĂM MỘT CHỈ', 'MƯỜI NĂM RỒI ĐÓ CON"'), cols=CC, moc=True, chat=dict(ten='Bố Lợi', tv='Thủ Đức', gio='20:40', mau=G_, msgs=[
        ('Bố Lợi', 'Sắp Tết Dương, bố lại tính mua 1 chỉ'),
        ('me', 'Lương con cũng tăng mà sao thấy vàng xa quá'),
        ('Bố Lợi', 'Mai cà phê, bố mang cuốn sổ cho coi')]),
      say=("Ông Lợi, thợ điện ở Thủ Đức, mỗi dịp Tết Dương lại mua một chỉ. "
           "Con gái ông, tên Ngân, nhắn: lương con cũng tăng, mà sao thấy vàng xa quá. Ông hẹn: mai cà phê, bố mang cuốn sổ cho coi.")),
 dict(k='bignum', short=True, anh=SG, cap=('CÙNG MỘT CÂU HỎI', '3 MỐC, 3 CÂU TRẢ LỜI'), cols=CR,
      value=10, fmt='{:.0f}', unit=' NĂM', top='LƯƠNG CÓ ĐUỔI KỊP VÀNG KHÔNG?',
      sub='Từ cuối 2016 tới cuối 2026', col=V_,
      say=("Và đây là cú lật. Lương có đuổi kịp vàng không? Đồ ông Lợi cất giữ có ba mốc thời gian, và ba mốc ấy cho ba câu trả lời khác hẳn nhau. "
           "Cuối phim có phép thử năm phút, anh chị tự tính với lương nhà mình.")),
 dict(k='checklist', anh=TD, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Phiếu lương cũ kẹp trong sổ', V_), ('2. Chỉ vàng trong hộp diêm', V_), ('3. Dòng ghi lệch ngày', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, tờ phiếu lương cũ kẹp trong cuốn sổ. "
           "Hai, một chỉ vàng để riêng trong hộp diêm. Ba, một dòng ghi lệch ngày so với các dòng khác.")),
 # ---- Chương 1
 D3('cf', (LOI, 'noi', 'smile'), (NGAN, 'noi', 'worried'), 'SÁNG THỨ BẢY 26/12 · QUÁN CÀ PHÊ VỈA HÈ, THỦ ĐỨC', ('"MỖI NĂM MỘT DÒNG', 'BỐ GHI ĐỦ HẾT"'),
    ("Sáng thứ Bảy, hai cha con ngồi quán cà phê vỉa hè. Ông Lợi sáu mươi mốt tuổi, tay còn dính băng keo điện, mở một cuốn sổ nhỏ. "
     "Mỗi năm một dòng: ngày mua, giá mua. Mười dòng, mười chỉ vàng. Ông bảo, năm nào ít việc thì nhịn vài bữa nhậu, miễn cuối năm có đủ một chỉ."), ch='Chương 1 – Cuốn sổ mua vàng của ông thợ điện'),
 dict(k='giay', cap=('MƯỜI DÒNG TRONG SỔ', 'MỖI NĂM MỘT CHỈ'), cols=CC, moc=True, giay=dict(
        tieu_de='SỔ MUA VÀNG CỦA ÔNG LỢI', so='Ngày mua là giả định · giá bán ra SJC chia đều cho 10 chỉ, webgia.com', dau='EM TÍNH', dieu=[
        ('31/12/2016', '3,61 TRIỆU/CHỈ'), ('31/12/2020', '5,61 TRIỆU/CHỈ'), ('31/12/2024', '8,42 TRIỆU/CHỈ')]),
      say=("Dòng đầu, cuối năm hai nghìn không trăm mười sáu: ba triệu sáu trăm mười nghìn một chỉ. "
           "Tám năm sau, giá đã lên hơn tám triệu bốn trăm nghìn.")),
 D3('cf', (LOI, 'noi', 'smile'), (NGAN, 'noi', 'smile'), 'SÁNG THỨ BẢY 26/12 · QUÁN CÀ PHÊ VỈA HÈ, THỦ ĐỨC', ('MỘT TỜ GIẤY RƠI RA', 'PHIẾU LƯƠNG THÁNG 12/2016'),
    ("Ngân lật trang đầu, một tờ giấy rơi ra. Là phiếu lương tháng Mười Hai năm hai nghìn không trăm mười sáu của chính cô, hồi mới đi làm. "
     "Con số đã mờ hết. Ngân hỏi: sao bố giữ cái này? Ông chỉ cười, gấp lại, kẹp vào chỗ cũ."), nguoc=True),
 dict(k='giay', cap=('LƯƠNG BÌNH QUÂN 9 THÁNG 2026', '10,1 TRIỆU ĐỒNG/THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='NGƯỜI LÀM CÔNG HƯỞNG LƯƠNG, MỖI THÁNG', so='Điều tra lao động việc làm · Cục Thống kê, thông cáo 3/10/2026', dau='TIN THẬT', dieu=[
        ('9 tháng năm 2026', '10,1 TRIỆU/THÁNG'), ('Đã gồm', 'LÀM THÊM, THƯỞNG, PHỤ CẤP')]),
      say=("Phiếu cũ mờ rồi, nhưng lương bây giờ thì Cục Thống kê có số chung. Người làm công hưởng lương, "
           "chín tháng năm nay, nhận bình quân mười triệu một trăm nghìn đồng mỗi tháng, gồm cả làm thêm, thưởng, phụ cấp.")),
 dict(k='text', anh=XM, cap=('BÌNH QUÂN LÀ CON SỐ CHUNG', 'NHÀ MÌNH CÓ THỂ KHÁC'), cols=CC,
      say=("Bình quân nghĩa là cộng hết lại rồi chia đều. "
           "Quý Bốn chưa công bố, nên em dùng số chín tháng.")),
 dict(k='noti', cap=('BẢNG GIÁ VÀNG MIẾNG SJC', 'MUA VÀO 131,5 · BÁN RA 135,5'), cols=CC, moc=True, noti=dict(gio='12:15', ngay='Thứ Bảy 26/12', items=[
        ('Bảng giá SJC', 'webgia.com · 24/12/2026', 'Tiệm bán ra 135,5 triệu đồng/lượng', V_),
        ('Bảng giá SJC', 'webgia.com · 24/12/2026', 'Tiệm mua vào 131,5 triệu đồng/lượng', X_)]),
      say=("Trưa đó, Ngân mở bảng giá trên điện thoại. Có hai cột. Bán ra là giá khách phải trả. Mua vào là giá khách nhận khi bán lại. "
           "Hai cột chênh nhau bốn triệu đồng một lượng. Tính chuyện mua, em luôn dùng cột bán ra.")),
 dict(k='hook', cap=('VÀNG THẾ GIỚI 2024 VÀ 2025', 'MỖI CÂY NẾN LÀ MỘT TUẦN'), cols=CC, moc=True,
      label='Vàng thế giới, USD/ounce – mỗi cây nến là giá một tuần · khác thước với giá SJC',
      top='VÀNG THẾ GIỚI · ĐÓNG CỬA 29/12/2023 VÀ 31/12/2025',
      chart=dict(sym='VANG25W', weeks=len(G25), mas=[(10, (255, 196, 0))],
                 circles=[[0, 2071.8, '29/12/2023: 2.071,8 USD', 2.0], [len(G25) - 1, 4341.1, '31/12/2025: 4.341,1 USD', 5.0]]),
      say=("Còn đây là vàng thế giới, mỗi cây nến là một tuần. Vòng một, cuối năm hai nghìn không trăm hai mươi ba. Vòng hai, cuối năm ngoái, giá đã gấp hơn hai lần. "
           "Nhưng đây mới là một đoạn hai năm, chưa phải cả câu chuyện.")),
 D3('pk', (LOI, 'noi', 'worried'), (NGAN, 'noi', 'smile'), 'THỨ BẢY 26/12 · NHÀ ÔNG LỢI', ('"CHỈ NÀY BỐ ĐỂ RIÊNG', 'KHÔNG GHI TRONG SỔ"'),
    ("Tối, ông Lợi lấy hộp vàng ra đếm. Mười chỉ nằm chung một túi. Còn một chỉ nữa, nằm riêng trong cái hộp diêm cũ, bên ngoài ghi: mồng hai tháng Một năm hai nghìn không trăm mười ba. "
     "Ngân hỏi vì sao để riêng. Ông xua tay: chuyện cũ rồi con.")),
 dict(k='chat', cap=('"BỐ ƠI, DÒNG CUỐI', 'SAO LỆCH NGÀY?"'), cols=CC, moc=True, chat=dict(ten='Bố Lợi', tv='Thủ Đức', gio='22:10', mau=G_, msgs=[
        ('me', 'Bố ơi, 9 dòng đều ghi cuối tháng 12'),
        ('me', 'Sao dòng cuối lại ghi 29/1/2026?'),
        ('Bố Lợi', 'Tết Dương vừa rồi bố kẹt công trình')]),
      say=("Khuya, Ngân coi lại cuốn sổ. Chín dòng đều ghi cuối tháng Mười Hai. Riêng dòng thứ mười ghi ngày hai mươi chín tháng Một năm nay. "
           "Cô nhắn hỏi. Ông đáp: Tết Dương vừa rồi bố kẹt công trình, xong việc mới đi mua.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Lần trước: vàng đi xuống gần 12 năm', cap=('LẦN TRƯỚC: 1987 TỚI 1999', 'VÀNG THẾ GIỚI GIẢM 48%'), cols=CR, moc=True, giay=dict(
        tieu_de='ĐỢT GIẢM DÀI NHẤT HỌ TỪNG XÉT', so='Hội đồng Vàng Thế giới 10/7/2025 · giá thế giới, USD/ounce', dau='LẦN TRƯỚC', dieu=[
        ('Tháng 11/1987', '493 ĐÔ/OUNCE'), ('Tháng 8/1999', '255 ĐÔ/OUNCE')]),
      say=("Nhiều người nghĩ vàng cứ để lâu là lên. Nhưng có một lần rất lâu. "
           "Theo Hội đồng Vàng Thế giới, cuối năm một nghìn chín trăm tám mươi bảy, vàng gần năm trăm đô la một ounce, tức hơn tám chỉ. "
           "Gần mười hai năm sau, chỉ còn hai trăm năm mươi lăm đô.")),
 dict(k='bignum', anh=DEM, cap=('MUA RỒI CHỜ GẦN 12 NĂM', 'GIÁ CÒN HƠN MỘT NỬA'), cols=CR, moc=True,
      value=48, fmt='{:.0f}', unit='%', top='VÀNG THẾ GIỚI GIẢM TỪ 11/1987 TỚI 8/1999', sub='Hội đồng Vàng Thế giới 10/7/2025 · tính bằng đô la Mỹ', col=R_,
      say=("Giảm bốn mươi tám phần trăm. Điều này nghĩa là gì với túi tiền? Ai mua lúc đó, để dành cho con mới sinh, "
           "thì tới khi con học hết lớp sáu, chỗ vàng ấy tính bằng đô la chỉ còn hơn một nửa.")),
 D3('cf', (NGAN, 'noi', 'worried'), (LOI, 'noi', 'smile'), 'SÁNG CHỦ NHẬT 27/12 · QUÁN CÀ PHÊ VỈA HÈ, THỦ ĐỨC', ('"MƯỜI HAI NĂM LẬN HẢ BỐ?"', 'ÔNG LỢI KHUẤY LY CÀ PHÊ'),
    ("Sáng Chủ nhật, Ngân đọc đoạn đó cho bố nghe. Mười hai năm lận hả bố? Ông Lợi khuấy ly cà phê, một lúc sau mới nói: "
     "bố đi sửa điện cả đời, nhà nào cũng có lúc cúp điện con ạ. Ngân hỏi tiếp: vậy sao năm nào bố cũng mua? Ông đáp: để dành cho con, chứ bố có biết giá lên hay xuống đâu."), nguoc=True),
 dict(k='giay', cap=('AI BÁN VÀNG KHI ẤY?', 'AI MUA VÀNG BÂY GIỜ?'), cols=CC, moc=True, giay=dict(
        tieu_de='CÁC NGÂN HÀNG TRUNG ƯƠNG TRÊN THẾ GIỚI', so='Hội đồng Vàng Thế giới 10/7/2025 và báo cáo quý 3/2026', dau='TIN THẬT', dieu=[
        ('Từ 1989 tới 1999', 'BÁN RA 3.554 TẤN'), ('9 tháng năm 2026', 'MUA RÒNG 675 TẤN')]),
      say=("Ngân hàng trung ương là nơi giữ kho dự trữ của mỗi nước. Hồi đó họ bán vàng ra, hơn ba nghìn năm trăm tấn trong mười năm. "
           "Còn chín tháng năm nay, họ mua vào nhiều hơn bán ra sáu trăm bảy mươi lăm tấn.")),
 dict(k='checklist', anh=SG, cap=('LẦN TRƯỚC VÀ BÂY GIỜ', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: giữ vàng không có lãi', V_), ('Giống: giá gốc tính bằng đô la', V_), ('Khác: ngân hàng TW nay mua vàng', G_), ('Khác: SJC đắt hơn giá thế giới', G_)],
      say=("Hai điểm giống: giữ vàng thì không có tiền lãi như sổ tiết kiệm, và giá gốc vẫn tính bằng đô la. "
           "Hai điểm khác: ngân hàng trung ương nay mua nhiều hơn bán. Và vàng miếng ông Lợi mua đang đắt hơn giá thế giới quy đổi khoảng hai mươi mốt triệu đồng một lượng, còn hồi ấy thì em không có số để so. "
           "Chuyện sắp tới ra sao thì em không đoán.")),
 dict(k='noti', cap=('BA CÂU HỎI', 'TRONG ĐIỆN THOẠI CỦA NGÂN'), cols=CC, moc=True, noti=dict(gio='21:20', ngay='Chủ nhật 27/12', items=[
        ('Ghi chú', 'Câu 1', 'Phiếu lương cũ thì liên quan gì tới vàng?', V_),
        ('Ghi chú', 'Câu 2', 'Hộp diêm thì liên quan gì?', V_),
        ('Ghi chú', 'Câu 3', 'Dòng ghi 29/1 thì liên quan gì?', V_)]),
      say=("Tối Chủ nhật, Ngân ghi ba câu hỏi. Phiếu lương cũ thì liên quan gì tới vàng? Hộp diêm thì liên quan gì? Và dòng ghi lệch ngày thì liên quan gì?")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'worried'), 'SÁNG THỨ HAI 28/12 · VĂN PHÒNG', ('"LƯƠNG CÓ ĐUỔI KỊP VÀNG', 'KHÔNG ANH?"'),
    ("Sáng thứ Hai, Ngân mang cuốn sổ tới hỏi em: lương có đuổi kịp vàng không? "
     "Em ghép ba chi tiết theo đúng thứ tự, và chỉ dùng một cái thước: một tháng lương bình quân mua được mấy chỉ."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'worried'), 'CHI TIẾT 1 · PHIẾU LƯƠNG THÁNG 12/2016', ('CHI TIẾT 1: CUỐI 2016', '1 THÁNG LƯƠNG = 1,4 CHỈ'),
    ("Chi tiết một, tờ phiếu lương. Cuối năm hai nghìn không trăm mười sáu, lương bình quân hơn năm triệu đồng mỗi tháng, mua được một chỉ bốn phân vàng. "
     "Mười phân là một chỉ. Bây giờ, một tháng lương chỉ mua được khoảng bảy phân rưỡi."), nguoc=True),
 dict(k='giay', cap=('TỪ 1,4 CHỈ', 'CÒN KHOẢNG 0,75 CHỈ'), cols=CR, moc=True, giay=dict(
        tieu_de='MỘT THÁNG LƯƠNG MUA MẤY CHỈ? (EM TÍNH)', so='Lương: Cục Thống kê, quý 4/2016 và 9 tháng 2026 · Vàng: giá bán ra SJC 31/12/2016 và 24/12/2026', dau='EM TÍNH', dieu=[
        ('Cuối 2016: 5,08 chia 3,61', '1,4 CHỈ'), ('Nay: 10,1 chia 13,55', '0,75 CHỈ'), ('Lương 10 năm', 'GẤP 2 LẦN'), ('Vàng 10 năm', 'GẤP 3,75 LẦN')]),
      say=("Vì sao? Mười năm qua, theo số Cục Thống kê, lương bình quân tăng khoảng gấp đôi, dù số mới tính cả làm thêm và thưởng. Vàng thì gần gấp bốn. "
           "Cho nên tính từ mốc này, lương chưa đuổi kịp vàng. Ngân thấy vàng ngày càng xa là có thật.")),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'smile'), 'CHI TIẾT 2 · CHỈ VÀNG TRONG HỘP DIÊM', ('CHI TIẾT 2: MUA 2/1/2013', 'GIÁ 46,7 TRIỆU/LƯỢNG'),
    ("Chi tiết hai, chỉ vàng trong hộp diêm, mua đầu năm hai nghìn không trăm mười ba. Lúc đó vàng gần bốn mươi bảy triệu đồng một lượng, đắt hơn cả cuối năm hai nghìn không trăm mười sáu. "
     "Mua xong, giá đi xuống. Ông Lợi buồn, cất riêng, nghỉ mua mấy năm."), nguoc=True),
 dict(k='giay', cap=('CHỜ HƠN 7 NĂM', 'GIÁ MỚI VỀ LẠI MỨC CŨ'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ BÁN RA SJC, TRIỆU ĐỒNG/LƯỢNG', so='webgia.com theo Công ty SJC · giá cuối ngày', dau='TIN CŨ', dieu=[
        ('Ngày 2/1/2013', '46,74'), ('Ngày 31/12/2015', '32,7'), ('Ngày 24/2/2020', '49')]),
      say=("Cuối năm hai nghìn không trăm mười lăm, giá chỉ còn ba mươi hai triệu bảy trăm nghìn. "
           "Phải tới tháng Hai năm hai nghìn không trăm hai mươi, giá mới vượt lại mức ông đã mua. Hơn bảy năm chờ.")),
 dict(k='bars', anh=HCM, cap=('1 THÁNG LƯƠNG MUA MẤY CHỈ?', 'ĐẦU 2013 GẦN BẰNG BÂY GIỜ'), cols=CC, moc=True,
      top='EM TÍNH · LƯƠNG BÌNH QUÂN (CỤC THỐNG KÊ: Q4/2012, Q4/2016, 9T/2026) CHIA GIÁ BÁN RA SJC MỖI CHỈ',
      bars=[('Đầu 2013', 0.81, V_, '0,81 CHỈ'), ('Cuối 2016', 1.41, G_, '1,41 CHỈ'), ('Nay', 0.75, R_, '0,75 CHỈ')],
      say=("Và đây là chỗ bất ngờ. Đầu năm hai nghìn không trăm mười ba, một tháng lương bình quân cũng chỉ mua được khoảng tám phân. Gần bằng bây giờ. "
           "Trong ba mốc này, cuối năm hai nghìn không trăm mười sáu là lúc vàng rẻ nhất so với lương. Lấy mốc đó để so thì vàng trông rất xa.")),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'worried'), 'CHI TIẾT 3 · DÒNG GHI NGÀY 29/1/2026', ('CHI TIẾT 3: NGÀY 29/1/2026', 'BÁN RA 189,6 TRIỆU/LƯỢNG'),
    ("Chi tiết ba, dòng ghi lệch ngày. Hôm hai mươi chín tháng Một năm nay, vàng miếng bán ra cuối ngày một trăm tám mươi chín triệu sáu trăm nghìn đồng một lượng. "
     "Trễ đúng một tháng, ông Lợi mua trúng vùng giá cao nhất của cả cuốn sổ."), nguoc=True),
 dict(k='hook', cap=('VÀNG THẾ GIỚI TỪ 29/1/2026', 'GIẢM HƠN 31%'), cols=CR, moc=True,
      label='Vàng thế giới, USD/ounce – mỗi cây nến là giá một tuần · EM TÍNH',
      top='VÀNG THẾ GIỚI · ĐÓNG CỬA 29/1/2026 VÀ 24/12/2026 · EM TÍNH',
      chart=dict(sym='VANGW', weeks=N2, mas=[(10, (255, 196, 0))],
                 circles=[[tuan('2026-01-26', N2), 5318.4, '29/1/2026: 5.318,4 USD', 2.0], [N2 - 1, 3646.7, '24/12/2026: 3.646,7 USD', 5.0]]),
      say=("Vòng một là đúng ngày ông mua. Vòng hai là hôm hai mươi bốn tháng Mười Hai. Vàng thế giới giảm khoảng ba mươi mốt phần trăm. "
           "Vàng miếng trong nước cũng từ gần một trăm chín mươi triệu xuống hơn một trăm ba mươi lăm triệu.")),
 dict(k='giay', cap=('CHỈ VÀNG THỨ MƯỜI', 'BÁN BÂY GIỜ LỖ 5,81 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='CHỈ VÀNG MUA NGÀY 29/1/2026 (EM TÍNH)', so='webgia.com 29/1/2026 và 24/12/2026, giá cuối ngày · lấy giá lượng chia 10', dau='EM TÍNH', dieu=[
        ('Đã trả', '18,96 TRIỆU'), ('Bán lại bây giờ', '13,15 TRIỆU'), ('Lương 10,1 triệu, giá hôm 29/1', 'MUA ĐƯỢC 0,53 CHỈ')]),
      say=("Riêng chỉ đó, nếu bán bây giờ, ông lỗ gần sáu triệu đồng. "
           "Còn với người đi làm thì ngược lại: hôm ấy một tháng lương mua hơn năm phân, nay hơn bảy phân. Từ mốc này, lương lại đang gỡ được một đoạn.")),
 dict(k='giay', cap=('CẢ 10 CHỈ TRONG SỔ', 'MUA 68,4 · NAY BÁN 131,5 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='MƯỜI CHỈ CỦA ÔNG LỢI (EM TÍNH)', so='Giá SJC từng ngày mua, giá cuối ngày, webgia.com · bán theo giá mua vào 24/12/2026', dau='EM TÍNH', dieu=[
        ('Tổng tiền đã bỏ ra', '68,4 TRIỆU'), ('Bán hết bây giờ', '131,5 TRIỆU'), ('Chưa tính', 'LÃI NẾU GỬI TIẾT KIỆM')]),
      say=("Cả mười chỉ thì sao? Ông bỏ ra tổng cộng hơn sáu mươi tám triệu. Bán hết bây giờ được một trăm ba mươi mốt triệu rưỡi. "
           "Nhưng phải nói đủ: em chưa tính tiền lãi nếu số tiền ấy nằm trong sổ tiết kiệm. Còn riêng chỉ vàng trong hộp diêm, ông phải chờ hơn bảy năm giá mới về lại mức đã mua.")),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA NGÂN', ('LƯƠNG ĐUỔI KỊP VÀNG KHÔNG?', 'TÙY MỐC BẮT ĐẦU'),
    ("Vậy em trả lời thẳng câu Ngân hỏi. Tính từ cuối năm hai nghìn không trăm mười sáu: chưa kịp. Tính từ đầu năm hai nghìn không trăm mười ba: gần kịp. Tính từ cuối tháng Một năm nay: đang gỡ lại. "
     "Ai nói với anh chị vàng luôn thắng, hay vàng chắc chắn thua, hãy hỏi lại một câu: tính từ ngày nào?")),
 dict(k='call', cap=('"BỐ ƠI, CON HIỂU', 'CÁI HỘP DIÊM RỒI"'), cols=CC, moc=True, call=dict(ten='Bố Lợi', phu='Đang gọi', mau=G_, loi=[
        'Con hiểu cái hộp diêm rồi', 'Bố chờ hơn 7 năm hả?', 'Tối con ghé nha bố']),
      say=("Trưa đó, Ngân gọi cho bố, kể chuyện cái hộp diêm. Ông Lợi cười: bố giữ nó để nhớ, vàng cũng có lúc xuống.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho Tết Dương này', anh=TD, cap=('3 CON ĐƯỜNG', 'CHO TẾT DƯƠNG NÀY'), cols=CC, moc=True,
      cards=[('VẪN MUA MỖI NĂM MỘT CHỈ', 'Giá mua trải ra nhiều năm', 'Năm giá cao vẫn phải trả'), ('DỪNG, GIỮ 11 CHỈ ĐANG CÓ', 'Không phải bỏ thêm tiền', 'Giá xuống thì vẫn chịu'), ('ĐỂ TIỀN VÀO SỔ TIẾT KIỆM', 'Có lãi, biết trước ngày nhận', 'Vàng lên thì không hưởng')],
      say=("Em không chọn thay hai cha con. Một, vẫn mua mỗi năm một chỉ: giá mua trải ra nhiều năm, nhưng năm giá cao vẫn phải trả. "
           "Hai, dừng, giữ mười một chỉ đang có: không bỏ thêm tiền, nhưng giá xuống thì vẫn chịu. "
           "Ba, để tiền vào sổ tiết kiệm: có lãi, nhưng vàng lên thì không hưởng.")),
 D3('nh', (NGAN, 'noi', 'smile'), None, 'TRƯA THỨ BA 29/12 · QUẦY GIAO DỊCH', ('"GỬI TIẾT KIỆM MỘT NĂM', 'THÌ TÍNH LÃI SAO CHỊ?"'),
    ("Trưa thứ Ba, Ngân ghé quầy giao dịch, hỏi gửi tiết kiệm một năm thì tính lãi sao. Chị nhân viên giải thích, gửi đủ ngày mới được trọn lãi. "
     "Cô cầm tờ giấy về để cả nhà cùng tính."), nv=True),
 dict(k='text', anh=CHO, cap=('TIỀN CHỢ, TIỀN HỌC, TIỀN NHÀ', 'ĐI TRƯỚC MỘT CHỈ VÀNG'), cols=CC,
      say=("Và trước cả ba con đường ấy là tiền chợ, tiền học, tiền nhà. Một chỉ vàng bây giờ bằng khoảng một tháng mười ngày lương bình quân.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', '1 THÁNG LƯƠNG = MẤY CHỈ?'), cols=CC, moc=True,
      items=[('Lấy lương tháng chia 13,55 triệu', X_), ('A. Từ 2 chỉ trở lên', G_), ('B. Từ 1 đến dưới 2 chỉ', V_), ('C. Dưới 1 chỉ', R_)],
      say=("Phép thử năm phút. Lấy lương một tháng của mình, chia cho giá một chỉ, hiện khoảng mười ba triệu rưỡi. "
           "A, từ hai chỉ trở lên. B, từ một đến dưới hai chỉ. C, dưới một chỉ, nghĩa là mỗi chỉ vàng tốn hơn một tháng làm. "
           "Mốc này em tự đặt để tự soi.")),
 dict(k='checklist', anh=DEM, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRONG NĂM 2027'), cols=CC, moc=True,
      items=[('Cả hai cột: mua vào và bán ra', V_), ('Lương bình quân mỗi quý', V_), ('Ngày nhà mình cần dùng tiền', V_)],
      say=("Ba điều nên theo dõi. Một, cả hai cột giá, mua vào và bán ra. "
           "Hai, lương bình quân Cục Thống kê công bố mỗi quý. Ba, ngày nhà mình thật sự cần dùng tiền, vì có lần phải chờ hơn bảy năm.")),
 dict(k='text', anh=XM2, cap=('THỨ NĂM 31/12/2026', 'NGÀY CUỐI CỦA NĂM CŨ'), cols=CC,
      say=("Chiều thứ Năm, ngày cuối năm, ông Lợi làm xong ca điện cuối, chạy xe về nhà, trong túi vẫn là cuốn sổ nhỏ.")),
 D3('pk', (LOI, 'noi', 'relief'), (NGAN, 'noi', 'smile'), 'KẾT · THỨ NĂM 31/12 · NHÀ ÔNG LỢI', ('CUỐN SỔ CÓ THÊM MỘT CỘT', '"MẤY THÁNG LƯƠNG"'),
    ("Tối đó, Ngân kẻ thêm một cột vào cuốn sổ của bố: mấy tháng lương một chỉ. Ông Lợi đeo kính, nhìn hồi lâu. "
     "Dòng năm nay ông để trống, mai tính. Còn cái hộp diêm, ông đặt vào chung túi với mười chỉ kia."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', '1 THÁNG LƯƠNG MUA MẤY CHỈ'), cols=CC,
      say=("Một tháng lương của anh chị mua được mấy chỉ vàng? A, từ hai chỉ trở lên. B, từ một đến dưới hai chỉ. Hay C, dưới một chỉ? "
           "Và tháng lương đầu tiên trong đời thì mua được mấy chỉ?")),
]
for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Giá Vàng 10 Năm: 36 Triệu Lên 135 Triệu, Lương Đuổi Kịp?'
MT = ("Giá vàng miếng SJC bán ra cuối năm 2016 là 36,1 triệu đồng/lượng, ngày 24/12/2026 là 135,5 triệu. Cùng 10 năm ấy, lương của người đi làm có đuổi kịp không? "
      "Ông Lợi, thợ điện ở Thủ Đức, mỗi dịp Tết Dương mua một chỉ vàng và ghi vào cuốn sổ nhỏ. Con gái ông, Ngân, mang cuốn sổ đi hỏi. "
      "Ba chi tiết, một lần trước và một phép thử 5 phút cho lương nhà mình. Số chỉ vàng và ngày mua của gia đình ông Lợi là ví dụ giả định để minh hoạ cách tính.\n\n"
      "Nguồn số liệu (nên xem hết phim rồi đọc):\n"
      "• Giá bán ra vàng miếng SJC từng ngày: webgia.com (theo Công ty SJC), các trang ngày trong phim, mới nhất 24/12/2026; đối chiếu VnEconomy 30/12/2016\n"
      "• Lương bình quân tháng của lao động làm công hưởng lương – Điều tra lao động việc làm, Cục Thống kê: báo cáo quý 2/2013 (số quý 4/2012), báo cáo quý 4/2016, thông cáo báo chí 3/10/2026 (9 tháng năm 2026). "
      "Báo cáo cũ ghi \"tiền lương bình quân\", thông cáo mới ghi \"thu nhập bình quân\", gồm cả làm thêm, thưởng, phụ cấp\n"
      "• Hội đồng Vàng Thế giới 10/7/2025 – các đợt giảm giá dài của vàng; báo cáo nhu cầu vàng quý 3/2026\n"
      "• Vàng thế giới: giá đóng cửa hợp đồng tương lai vàng, tới 24/12/2026\n"
      "• Em tự tính: giá một chỉ = giá một lượng chia 10 (chỉ lẻ ngoài tiệm có thể đắt hơn một chút); số chỉ mua được = lương tháng chia giá bán ra một chỉ. "
      "Mốc A, B, C trong phép thử là mốc tự đặt.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-01', gio_goi_y='12:00', gio='12:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Trước khi đăng 1/1/2027 kiểm lại: giá SJC bán ra còn quanh 135 triệu/lượng không (tiêu đề "135 Triệu", thẻ ghi 24/12/2026); Cục Thống kê đã công bố lương quý 4/2026 chưa (nếu có trước giờ đăng thì cập nhật số 10,1 triệu).',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá vàng 10 năm', 'giá vàng SJC', 'giá vàng 2016', 'giá vàng hôm nay', 'lương mua được mấy chỉ vàng', 'thu nhập bình quân người lao động 2026', 'mua vàng tích lũy mỗi năm', 'giá vàng qua các năm',
          'gia vang 10 nam', 'lương và giá vàng', 'chứng khoán Huy Nguyễn'],
    bia_hook=['1 THÁNG LƯƠNG', 'MUA MẤY CHỈ?'], badge='GIÁ VÀNG 2016 VÀ 2026', bia_anh=HCM,
    bia_hook_b=['LƯƠNG HAY VÀNG', 'AI CHẠY NHANH?'], badge_b='TỪ 2016 TỚI 2026',
    bia_hook_c=['MỖI NĂM 1 CHỈ', '10 NĂM SAU?'], badge_c='SỔ CỦA ÔNG THỢ ĐIỆN',
    reel_hook='VÀNG 10 NĂM: 36 LÊN 135 TRIỆU|LƯƠNG CÓ ĐUỔI KỊP???',
    fb_post=("Cuối năm 2016, một lượng vàng miếng SJC bán ra 36,1 triệu đồng. Ngày 24/12/2026: 135,5 triệu.\n"
             "👉 Ông Lợi, thợ điện ở Thủ Đức, mỗi năm mua một chỉ, ghi hết vào cuốn sổ nhỏ. Con gái ông hỏi: lương có đuổi kịp vàng không?\n"
             "Ba chi tiết và một phép thử 5 phút cho lương nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: LƯƠNG VÀ GIÁ VÀNG 10 NĂM (biên kịch 26/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'VANGW': GW[::-1], 'VANG25W': G25[::-1]}, open(LO + '/px_tuan.json', 'w'), ensure_ascii=False)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ntp = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ntp, len(S)))
    print('ảnh thật File:', sum(1 for c in S if str(c.get('anh', '')).startswith('File:')), '| nến', sum(1 for c in S if c.get('chart')))
    from collections import defaultdict
    bc = defaultdict(int)
    for c in S:
        if c['k'] == '3d': bc[c['set']] += len(c['say'].split())
    print('bối cảnh 3D:', {k: '%.1f%%' % (100 * v / t3) for k, v in bc.items()}, '| số bối cảnh', len(bc))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
