# -*- coding: utf-8 -*-
# BIÊN KỊCH 27/12/2026 – VIDEO DÀI kênh chính "Giá Vàng 48,8 Triệu Năm 2011, Nay 135,5: Lời Hay Thiệt?" (KEY CH0201VD, lô 20261227_0105, đăng thứ Bảy 2/1/2027 20:00)
# Đề: cơn sốt vàng 8/2011, người mua gần 49 triệu/lượng chờ gần 9 năm. Bà Tâm (62, bán vải ở chợ, Hà Nội) và con gái Ngân (27, có thưởng cuối năm). Trung lập: không dự báo, không hô mua/bán.
# Khác góc: CH2211VANG (người mua đỉnh 2026 lỗ bao nhiêu), CH0101GV (lương mua mấy chỉ). Phim này: 1 lượng vàng và 1 cuốn sổ gửi CÙNG NGÀY CÙNG TIỀN 2011, so ở 2 mốc.
# LỜI GIẢI (không được lộ trước chương 3): (1) hai con số trên biên nhận = giá bán ra và giá tiệm mua lại, chênh là tiền mất ngay; (2) cuốn sổ của cô Sáu = tới 7/2020 được gần 88 triệu, hơn hẳn vàng;
#   (3) phong bì số 3 = tiền không hẹn ngày dùng, không vay, nên chờ được.
# Nguồn (mở trang 27/12/2026):
#  - VnExpress 19/8/2011 14:22 "Mua bán vàng sôi động": sáng thứ Sáu 19/8, Hà Nội nhiều người xếp hàng, mua trội hơn bán, chưa có chen lấn; TP.HCM khá thưa; SJC tại Hà Nội 46,5 – 46,85;
#    một khách ở Đông Anh mua 13 cây giá 46,85 để trả nợ VÀNG đã vay lúc giá trên 37, 11h mới có vàng để lấy.
#  - Giáo dục Việt Nam 23/8/2011 09:08: 8h48 Công ty SJC mua 48,5 – bán 48,8 triệu/lượng; trong nước có nơi trên 49 (SBJ bán 49,1).
#  - VnBusiness 7/7/2020 10:38: SJC Hà Nội mua 49,64 – bán 50,04; "cao nhất trong lịch sử thị trường vàng trong nước", đỉnh trước năm 2011 khoảng 49,5.
#  - webgia.com (theo Công ty SJC, giá cuối ngày; trang đã mở 26/12/2026 cho CH0101GV): 31/12/2015 mua 32,20 – bán 32,70; 24/2/2020 bán 49,00; 24/12/2026 mua 131,5 – bán 135,5 (data/sjc.bin 26/12 vẫn 131,5 – 135,5, chênh thế giới quy đổi 21,23).
#  - VnExpress 17/4/2013 "Khóc cười với sốt giá vàng" (đã mở cho CH0312VB): sáng 16/4/2013 có lúc 39,5 – thấp nhất từ 8/2011; có người xếp hàng một tiếng rưỡi mua ở 41,1.
#  - VnEconomy 3/3/2026 10:51: "mốc đỉnh kỷ lục 190,9 triệu đồng/lượng chốt phiên hôm qua (2/3)". Đề ghi 190,2 tháng 3 là lẫn: 190,2 là 10h ngày 29/1/2026; trong phiên cuối tháng 1 có lúc 191,3 (Znews 28/5/2026) => phim chỉ nói "chốt phiên".
#  - VnExpress 23/11/2011 13:21: SJC cao hơn thế giới quy đổi 0,4 – 0,7 triệu/lượng.
#  - Ngân hàng Thế giới (số IMF), lãi tiền gửi bình quân năm của Việt Nam, FR.INR.DPST (cập nhật 16/12/2026), %: 2011 13,99 | 2012 10,50 | 2013 7,14 | 2014 5,76 | 2015 4,75 | 2016 5,04 | 2017 4,81 | 2018 4,74 | 2019 4,98 |
#    2020 4,12 | 2021 3,38 | 2022 3,82 | 2023 4,78; chưa có 2024 trở đi. Đối chiếu IndexMundi (IMF): trùng tới 2021. VnEconomy 11/6/2012: trần lãi huy động 14%/năm từ 3/3/2011.
#  - VietnamBiz 22/12/2026 (đã mở cho CH2912DT): lãi 12 tháng tại quầy nhóm 4 ngân hàng lớn vốn nhà nước 5,4%/năm.
#  - Fed 9/8/2011: giữ lãi 0–0,25% ít nhất tới giữa 2013. Báo Pháp luật 10/12/2026: Fed nâng lên 4–4,25% (đã mở cho CH2412VG).
#  - Nến: data/wm.bin (đóng cửa ngày HĐ tương lai vàng THẾ GIỚI), tới 24/12/2026.
# Em tự tính (python, có assert bên dưới): sổ 48,8 triệu gửi 23/8/2011, mỗi năm tái tục một lần theo lãi bình quân của năm tái tục, lãi nhập gốc, năm dở tính theo ngày => 7/7/2020 = 87,8 triệu.
#   Tới 24/12/2026: kỳ từ 8/2024 chưa có số nên GIẢ ĐỊNH 5,4%/năm => khoảng 117 triệu (thử 4,5% ra 114,6; 6,5% ra 119,8: vẫn dưới 131,5). Vàng: 49,64 và 131,5 (giá tiệm mua vào).
#   Chênh quầy: 48,8 - 48,5 = 0,3 (0,6%); 135,5 - 131,5 = 4 (3,0%). 23/8/2011 tới 7/7/2020 = 8,87 năm. 32,7/48,8 = -33%. 135,5/190,9 = -29%.
#   Vay 48,8 triệu lãi GIẢ ĐỊNH 14%/năm (bằng trần lãi huy động 2011) = 6,8 triệu/năm.
#   Đổi mốc BẮT ĐẦU: mua 31/12/2015 giá 32,7 tới 7/7/2020 vàng bán lại 49,64, sổ 40,5 (năm 2015 lãi 4,75% cho kỳ đầu); mua 2/3/2026 giá 190,9 tới 24/12/2026 vàng 131,5, sổ 199,3 (giả định 5,4%/năm, 297 ngày).
#   Cách tính khác (áp lãi theo năm dương lịch) sổ 2011 tới 7/7/2020 = 83,1: sổ vẫn hơn vàng khoảng 33 triệu.
# Bà Tâm, Ngân, cô Sáu là nhân vật minh hoạ; 1 lượng vàng, cuốn sổ, 40 triệu tiền thưởng là giả định.
import os, sys, json, datetime
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
sys.path.insert(0, CW); import hncodec
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261227_0105'
KEY = 'CH0201VD'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HN = 'ov:Hanoi skyline night||Hanoi skyline'
PHO = 'File:Old Quarter street scene, Hanoi (9) (38441045676).jpg'
CHO = 'File:Hanoi - Vegetables for sale.jpg'
CHUNGCU = 'File:Hoang Mai apartment complexes in 2016.jpg'
PHOAN = 'File:Pho Restaurant, Hanoi, Vietnam (8120871726).jpg'
HO = 'File:Công viên hồ Đền Lừ vào buổi tối.jpg'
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
_d = datetime.date
LAI = {2011: 13.9935, 2012: 10.503667, 2013: 7.14, 2014: 5.7575, 2015: 4.7475, 2016: 5.035, 2017: 4.809167, 2018: 4.73825, 2019: 4.975,
       2020: 4.120208, 2021: 3.375, 2022: 3.8175, 2023: 4.781}
def so(p, toi, them=None, tu=_d(2011, 8, 23)):
    y = tu.year
    while True:
        a, b = _d(y, tu.month, tu.day), _d(y + 1, tu.month, tu.day); r = LAI.get(y, them) / 100
        if toi < b: return p * (1 + r * (toi - a).days / (b - a).days)
        p *= 1 + r; y += 1
assert round(so(48.8, _d(2020, 7, 7)), 1) == 87.8
assert [round(so(48.8, _d(2026, 12, 24), t), 1) for t in (4.5, 5.4, 6.5)] == [114.6, 117.0, 119.8]
assert round(so(32.7, _d(2020, 7, 7), tu=_d(2015, 12, 31)), 1) == 40.5 and round(so(190.9, _d(2026, 12, 24), 5.4, _d(2026, 3, 2)), 1) == 199.3
assert round((_d(2020, 7, 7) - _d(2011, 8, 23)).days / 365.25, 2) == 8.87
assert (round(48.8 * .14, 1), round(100 * .3 / 48.8, 1), round(100 * 4 / 135.5, 1)) == (6.8, 0.6, 3.0)
assert (round(100 * (1 - 32.7 / 48.8)), round(100 * (1 - 135.5 / 190.9))) == (33, 29)
assert [_d(*x).weekday() for x in ((2011, 8, 19), (2011, 8, 23), (2020, 7, 7), (2026, 12, 28), (2026, 12, 31), (2027, 1, 1))] == [4, 1, 1, 0, 3, 4]
# ---- nến tuần vàng thế giới (data/wm.bin) ----
_g = [x for x in hncodec.load(CW + '/data/wm.bin')['s'] if x[0] == 'gold'][0]
_D = [_d(1970, 1, 1) + datetime.timedelta(days=x) for x in _g[5]]; _C = _g[6]
def nen(tu, den):
    W = {}; prev = None
    for d, c in zip(_D, _C):
        if d > den: break
        if d >= tu:
            mon = (d - datetime.timedelta(days=d.weekday())).isoformat()
            if mon not in W: W[mon] = [mon, prev if prev else c, c, c, c]; W[mon][2] = max(W[mon][1], c); W[mon][3] = min(W[mon][1], c)
            w = W[mon]; w[2] = max(w[2], c); w[3] = min(w[3], c); w[4] = c
        prev = c
    return [[w[0]] + [round(x, 1) for x in w[1:5]] + [0] for w in sorted(W.values())]
G25 = nen(_d(2024, 12, 30), _d(2025, 12, 31)); GW = nen(_d(2025, 12, 29), _d(2026, 12, 24))
_c = dict(zip([x.isoformat() for x in _D], _C))
assert (_c['2024-12-31'], _c['2025-12-31'], _c['2026-01-29'], _c['2026-12-24']) == (2641.0, 4341.1, 5318.4, 3646.7), (_c['2024-12-31'], _c['2025-12-31'])
assert G25[-1][4] == 4341.1 and GW[-1][4] == 3646.7
I29 = [r[0] for r in GW].index('2026-01-26'); assert max(GW, key=lambda r: r[2])[0] == '2026-01-26'

TAM = 'mehung'; NGAN = 'linh'
CHE = 'SÁNG THỨ TƯ 30/12 · QUÁN CHÈ GẦN CHỢ, HÀ NỘI'
S = [
 dict(k='giay', ch='Mở đầu', cap=('THỨ BA 23/8/2011', '48,8 TRIỆU MỘT LƯỢNG'), cols=CR, giay=dict(
        tieu_de='GIÁ BÁN RA VÀNG MIẾNG SJC', so='Giáo dục Việt Nam 23/8/2011 (8h48) · webgia.com 24/12/2026', dau='TIN THẬT', dieu=[
        ('Ngày 23/8/2011', '48,8 TRIỆU/LƯỢNG'), ('Ngày 24/12/2026', '135,5 TRIỆU/LƯỢNG')]),
      say=("Anh chị đã bao giờ mua vàng đúng lúc người ta xếp hàng chưa? "
           "Sáng thứ Ba, hai mươi ba tháng Tám năm hai nghìn không trăm mười một, muốn mua một lượng vàng miếng, khách phải trả bốn mươi tám triệu tám trăm nghìn đồng. "
           "Bà Tâm, bán vải ở chợ, mua đúng một lượng.")),
 dict(k='bignum', short=True, anh=PHO, cap=('MUA XONG, GIÁ RƠI', 'GẦN 9 NĂM MỚI VƯỢT HẲN'), cols=CR,
      value=9, fmt='{:.0f}', unit=' NĂM', top='BÀ TÂM CHỜ GẦN', sub='Từ 23/8/2011 tới 7/7/2020 · em tự tính', col=R_,
      say=("Cuối tháng Mười Hai vừa rồi, một lượng bán ra hơn một trăm ba mươi lăm triệu, nghe như bà thắng lớn. "
           "Nhưng đây là cú lật: mua xong, giá rơi, tám năm rưỡi sau mới chạm lại, và gần chín năm mới vượt hẳn.")),
 dict(k='chat', cap=('"THƯỞNG 40 TRIỆU', 'CON MUA VÀNG NHÉ?"'), cols=CC, moc=True, chat=dict(ten='Mẹ Tâm', tv='Hà Nội', gio='20:40', mau=G_, msgs=[
        ('me', 'Mẹ ơi, con được thưởng 40 triệu'),
        ('me', 'Mẹ mua hồi 2011 giờ lời to, con mua theo nhé?'),
        ('Mẹ Tâm', 'Mai ra quán chè, mẹ cho xem cái này')]),
      say=("Tối thứ Ba vừa rồi, con gái bà là Ngân, hai mươi bảy tuổi, nhắn: con được thưởng cuối năm bốn mươi triệu, con mua vàng theo mẹ nhé? "
           "Bà chỉ trả lời: mai ra quán chè, mẹ cho xem cái này.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Hai con số trên biên nhận', V_), ('2. Cuốn sổ của cô Sáu hàng cúc', V_), ('3. Phong bì đánh số 3', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, hai con số trên tờ biên nhận mua vàng. "
           "Hai, cuốn sổ của cô Sáu bán cúc áo ở sạp bên. Ba, chiếc phong bì đánh số ba. Cuối phim có phép thử năm phút cho nhà anh chị.")),
 # ---- Chương 1
 D3('cf', (TAM, 'noi', 'smile'), (NGAN, 'noi', 'smile'), CHE, ('"HÔM ẤY CẢ CHỢ', 'CHỈ NÓI CHUYỆN VÀNG"'),
    ("Sáng thứ Tư, hai mẹ con ngồi ở quán chè gần chợ. Bà Tâm sáu mươi hai tuổi, tay vẫn quen vuốt mép vải. "
     "Bà kể, tháng Tám năm ấy, cả chợ chỉ nói chuyện vàng. Sáng một giá, chiều một giá. Bán được tấm vải nào, bà cũng nhẩm xem đủ mấy phân vàng."),
    ch='Chương 1 – Tháng Tám năm 2011'),
 dict(k='giay', cap=('THỨ SÁU 19/8/2011, HÀ NỘI', 'NGƯỜI MUA XẾP HÀNG'), cols=CC, moc=True, giay=dict(
        tieu_de='SÁNG 19/8/2011 Ở CÁC TIỆM VÀNG', so='VnExpress 19/8/2011, 14:22', dau='TIN CŨ', dieu=[
        ('Hà Nội', 'NHIỀU NGƯỜI XẾP HÀNG'), ('Khách mua 13 lượng', '11 GIỜ MỚI CÓ VÀNG'), ('Giá bán ra SJC', '46,85 TRIỆU/LƯỢNG')]),
      say=("Báo VnExpress ngày mười chín tháng Tám năm ấy ghi lại: ở Hà Nội, nhiều người phải xếp hàng, người mua đông hơn người bán. "
           "Có khách chờ tới mười một giờ trưa mới có vàng để lấy.")),
 dict(k='text', anh=PHO, cap=('BÀ TÂM ĐI NGANG HÀNG NGƯỜI', 'RỒI QUAY VỀ SẠP'), cols=CC,
      say=("Hôm ấy bà Tâm đi ngang, thấy hàng người, rồi quay về sạp. Bà tự nhủ: đợi giá xuống đã. "
           "Bốn ngày sau, giá lên thêm gần hai triệu đồng.")),
 D3('cf', (TAM, 'noi', 'worried'), (NGAN, 'noi', 'worried'), CHE, ('"MẸ SỢ MAI', 'CÒN ĐẮT HƠN NỮA"'),
    ("Sáng thứ Ba, bà không đợi nữa. Bà bảo: lúc đó mẹ không nghĩ vàng đắt, mẹ chỉ sợ mai còn đắt hơn. "
     "Bà mở túi, lấy ra tờ biên nhận đã ngả vàng. Trên đó có hai con số. Ngân hỏi con số thứ hai là gì. Bà bảo: hồi đó mẹ cũng chẳng để ý."), nguoc=True),
 dict(k='giay', cap=('TỜ BIÊN NHẬN NĂM ẤY', 'CÓ HAI CON SỐ'), cols=CC, moc=True, giay=dict(
        tieu_de='BIÊN NHẬN · 1 LƯỢNG · 23/8/2011', so='Tờ biên nhận là ví dụ minh hoạ · số lấy theo giá SJC sáng 23/8/2011', dau='TIN CŨ', dieu=[
        ('Dòng viết đậm', '48,8 TRIỆU'), ('Dòng viết nhỏ bên dưới', '48,5 TRIỆU')]),
      say=("Dòng đậm là số tiền bà trả: bốn mươi tám triệu tám trăm nghìn. Dòng nhỏ bên dưới ghi bốn mươi tám triệu rưỡi.")),
 D3('pk', (NGAN, 'noi', 'smile'), (TAM, 'noi', 'smile'), 'TRƯA THỨ TƯ 30/12 · NHÀ BÀ TÂM', ('"CÔ SÁU CŨNG CÓ', 'ĐÚNG TỪNG ẤY TIỀN"'),
    ("Về nhà, bà mở ngăn tủ. Lượng vàng nằm trong một phong bì cũ, ngoài ghi số ba thật to. "
     "Bà kể thêm: cũng hôm ấy, cô Sáu bán cúc áo sạp bên có đúng từng ấy tiền. Cô không vào tiệm vàng, cô cầm về một cuốn sổ gửi tiền.")),
 dict(k='hook', cap=('VÀNG THẾ GIỚI NĂM 2025', 'MỖI CÂY NẾN LÀ MỘT TUẦN'), cols=CC, moc=True,
      label='Vàng THẾ GIỚI, USD/ounce – mỗi cây nến là giá một tuần · khác thước với giá SJC',
      top='VÀNG THẾ GIỚI · ĐÓNG CỬA 31/12/2024 VÀ 31/12/2025',
      chart=dict(sym='VANG25W', weeks=len(G25), mas=[(5, (255, 196, 0))],
                 circles=[[0, 2641.0, '31/12/2024: 2.641 USD', 2.0], [len(G25) - 1, 4341.1, '31/12/2025: 4.341 USD', 5.0]]),
      say=("Ngân còn nhớ vàng từng tăng thế nào. Đây là giá vàng thế giới năm hai nghìn không trăm hai mươi lăm, mỗi cây nến là một tuần. Một năm, giá tăng hơn sáu mươi phần trăm. "
           "Nhìn đường này, ai cũng dễ thấy mình chậm chân. Mẹ cô năm xưa cũng thấy y như vậy.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Gần chín năm chờ', cap=('THÁNG 4/2013', 'GIÁ RƠI, LẠI XẾP HÀNG'), cols=CR, moc=True, giay=dict(
        tieu_de='SÁNG 16/4/2013, VÀNG MIẾNG', so='VnExpress 17/4/2013', dau='TIN CŨ', dieu=[
        ('Có lúc xuống', '39,5 TRIỆU/LƯỢNG'), ('So với trước đó', 'THẤP NHẤT TỪ 8/2011'), ('Có người xếp hàng', 'MỘT TIẾNG RƯỠI')]),
      say=("Chưa đầy hai năm sau, một sáng tháng Tư, vàng có lúc rơi xuống ba mươi chín triệu rưỡi. "
           "Theo VnExpress, người ta lại xếp hàng, có người đứng một tiếng rưỡi, lần này để mua cho rẻ. Mà giá thì chưa dừng ở đó.")),
 D3('cf', (TAM, 'noi', 'worried'), (NGAN, 'noi', 'worried'), 'CHIỀU THỨ TƯ 30/12 · QUÁN CHÈ GẦN CHỢ, HÀ NỘI', ('"BỐ CON HỎI MẸ:', 'BÁN ĐI CÓ ĐƯỢC KHÔNG?"'),
    ("Chiều, hai mẹ con trở lại quán chè. Bà kể, năm nào đến Tết bố Ngân cũng hỏi: lượng vàng giờ còn bao nhiêu? "
     "Bà không dám nói thật, chỉ bảo cứ để đấy. Có hôm đi ngang tiệm, bà nhìn sang bên kia đường cho đỡ xót.")),
 dict(k='giay', cap=('CUỐI NĂM 2015', 'CÒN 32,7 TRIỆU MỘT LƯỢNG'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ BÁN RA VÀNG MIẾNG SJC', so='Giáo dục Việt Nam 23/8/2011 · webgia.com 31/12/2015 (giá cuối ngày)', dau='TIN CŨ', dieu=[
        ('Ngày 23/8/2011', '48,8 TRIỆU/LƯỢNG'), ('Ngày 31/12/2015', '32,7 TRIỆU/LƯỢNG'), ('Em tính', 'GIẢM 33%')]),
      say=("Cuối năm hai nghìn không trăm mười lăm, một lượng chỉ còn ba mươi hai triệu bảy trăm nghìn. Giảm ba mươi ba phần trăm. "
           "Điều này nghĩa là gì với túi tiền? Cứ ba đồng bà bỏ ra, chỉ còn hai.")),
 dict(k='text', anh=CHO, cap=('NGÂN HỌC HẾT CẤP HAI, CẤP BA', 'LƯỢNG VÀNG VẪN TRONG TỦ'), cols=CC,
      say=("Ngân học hết cấp hai, cấp ba, rồi vào đại học. Lượng vàng vẫn nằm im trong tủ.")),
 dict(k='giay', cap=('THỨ BA 7/7/2020', 'VÀNG VƯỢT 50 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='VÀNG MIẾNG SJC TẠI HÀ NỘI, 7/7/2020', so='VnBusiness 7/7/2020, 10:38', dau='TIN CŨ', dieu=[
        ('Giá bán ra', '50,04 TRIỆU/LƯỢNG'), ('Báo viết', '"CAO NHẤT TRONG LỊCH SỬ"')]),
      say=("Phải tới thứ Ba, mùng bảy tháng Bảy năm hai nghìn không trăm hai mươi, vàng miếng ở Hà Nội vượt năm mươi triệu đồng. Báo viết: cao nhất trong lịch sử. "
           "Hồi tháng Hai giá đã có lúc chạm lại bốn mươi chín triệu, nhưng đến hôm ấy bà Tâm mới thật sự thở phào.")),
 dict(k='chat', cap=('"HÔM ẤY MẸ CÓ BÁN KHÔNG?"', '"MẸ ĐI ĂN BÁT PHỞ"'), cols=CC, moc=True, chat=dict(ten='Mẹ Tâm', tv='Hà Nội', gio='21:15', mau=G_, msgs=[
        ('me', 'Hôm giá về lại, mẹ có bán không?'),
        ('Mẹ Tâm', 'Không. Mẹ đi ăn bát phở'),
        ('me', 'Sao mẹ chờ được lâu thế?'),
        ('Mẹ Tâm', 'Chuyện dài lắm, hôm nào mẹ kể')]),
      say=("Tối thứ Tư, về phòng mình, Ngân nhắn hỏi mẹ: hôm giá về lại, mẹ có bán không? Bà đáp: không, mẹ đi ăn bát phở. "
           "Sao mẹ chờ được lâu thế? Bà nhắn: chuyện dài lắm, hôm nào mẹ kể.")),
 dict(k='text', anh=PHOAN, cap=('BÁT PHỞ NGÀY 7/7/2020', 'SAU GẦN 9 NĂM'), cols=CC,
      say=("Gần chín năm, đổi lấy một bát phở nhẹ người.")),
 dict(k='hook', cap=('VÀNG THẾ GIỚI NĂM 2026', 'LÊN CAO RỒI QUAY ĐẦU'), cols=CR, moc=True,
      label='Vàng THẾ GIỚI, USD/ounce – mỗi cây nến là giá một tuần · khác thước với giá SJC',
      top='VÀNG THẾ GIỚI · ĐÓNG CỬA 29/1/2026 VÀ 24/12/2026',
      chart=dict(sym='VANGW', weeks=len(GW), mas=[(5, (255, 196, 0))],
                 circles=[[I29, 5318.4, '29/1/2026: 5.318 USD', 2.0], [len(GW) - 1, 3646.7, '24/12/2026: 3.647 USD', 5.0]]),
      say=("Còn năm hai nghìn không trăm hai mươi sáu? Cuối tháng Một, vàng thế giới lên hơn năm nghìn ba trăm đô la một ounce, tức hơn tám chỉ. "
           "Tới hai mươi bốn tháng Mười Hai, còn hơn ba nghìn sáu trăm.")),
 dict(k='giay', cap=('VÀNG MIẾNG TRONG NƯỚC', 'TỪ 190,9 VỀ 135,5 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ BÁN RA VÀNG MIẾNG SJC NĂM 2026', so='VnEconomy 3/3/2026 · webgia.com 24/12/2026', dau='TIN THẬT', dieu=[
        ('Chốt phiên 2/3/2026', '190,9 TRIỆU/LƯỢNG'), ('Ngày 24/12/2026', '135,5 TRIỆU/LƯỢNG'), ('Em tính', 'GIẢM 29%')]),
      say=("Vàng miếng trong nước, chốt phiên mùng hai tháng Ba là một trăm chín mươi triệu chín trăm nghìn, VnEconomy gọi là đỉnh kỷ lục. "
           "Tới hai mươi bốn tháng Mười Hai còn một trăm ba mươi lăm triệu rưỡi, giảm hai mươi chín phần trăm.")),
 dict(k='checklist', anh=HN, cap=('NĂM 2011 VÀ NĂM 2026', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: lập kỷ lục rồi quay đầu', V_), ('Giống: trước đỉnh là quãng tăng', V_), ('Khác: lãi suất Mỹ nay cao hơn', X_), ('Khác: SJC nay đắt hơn thế giới', X_)],
      say=("Hai điểm giống: giá lập kỷ lục rồi quay đầu, và trước đỉnh đều là một quãng tăng mạnh. "
           "Hai điểm khác. Tháng Tám năm hai nghìn không trăm mười một, Mỹ giữ lãi suất gần bằng không; nay từ bốn phần trăm trở lên. "
           "Và cuối năm ấy, vàng miếng chỉ đắt hơn giá thế giới quy đổi chưa tới một triệu đồng một lượng, nay khoảng hai mươi mốt triệu. Nên lần này kéo dài bao lâu, em không đoán.")),
 dict(k='noti', cap=('BA CÂU HỎI', 'TRONG ĐIỆN THOẠI CỦA NGÂN'), cols=CC, moc=True, noti=dict(gio='22:10', ngay='Thứ Tư 30/12', items=[
        ('Ghi chú', 'Câu 1', 'Con số thứ hai thì liên quan gì?', V_),
        ('Ghi chú', 'Câu 2', 'Cuốn sổ của cô Sáu thì liên quan gì?', V_),
        ('Ghi chú', 'Câu 3', 'Phong bì số 3 thì liên quan gì?', V_)]),
      say=("Khuya, Ngân ghi ba câu hỏi. Con số thứ hai trên biên nhận thì liên quan gì? Cuốn sổ của cô Sáu thì liên quan gì? Và phong bì số ba thì liên quan gì?")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'worried'), 'SÁNG THỨ NĂM 31/12 · VĂN PHÒNG', ('"MẸ EM MUA LÚC ĐÓ', 'LÀ LỜI HAY THIỆT Ạ?"'),
    ("Sáng thứ Năm, Ngân mang tờ biên nhận tới hỏi em: mẹ em mua lúc đó, rốt cuộc là lời hay thiệt? Em ghép ba chi tiết, theo đúng thứ tự."),
    ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'worried'), 'CHI TIẾT 1 · HAI CON SỐ TRÊN BIÊN NHẬN', ('CHI TIẾT 1: SỐ THỨ HAI LÀ', 'GIÁ TIỆM MUA LẠI'),
    ("Chi tiết một, con số thứ hai. Đó là giá tiệm mua lại, tức số tiền bà nhận về nếu quay ra bán ngay lúc ấy. "
     "Tiệm vàng nào cũng có hai giá: bán ra là giá khách trả, mua vào là giá khách nhận. Vừa bước khỏi quầy, bà đã thiệt ba trăm nghìn đồng một lượng."), nguoc=True),
 dict(k='giay', cap=('RỜI QUẦY LÀ THIỆT NGAY', 'NAY 4 TRIỆU MỖI LƯỢNG'), cols=CR, moc=True, giay=dict(
        tieu_de='CHÊNH GIỮA GIÁ BÁN RA VÀ MUA VÀO (EM TÍNH)', so='Giáo dục Việt Nam 23/8/2011 · webgia.com 24/12/2026', dau='EM TÍNH', dieu=[
        ('23/8/2011: 48,8 trừ 48,5', '0,3 TRIỆU, TỨC 0,6%'), ('24/12/2026: 135,5 trừ 131,5', '4 TRIỆU, TỨC 3%')]),
      say=("Hôm hai mươi bốn tháng Mười Hai, khoảng chênh ấy là bốn triệu đồng một lượng, chừng ba phần trăm. "
           "Nghĩa là mua xong, giá phải tăng thêm chừng ấy thì mới hòa vốn. Muốn biết mình lời hay lỗ, phải nhìn cột mua vào.")),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'worried'), 'CHI TIẾT 2 · CUỐN SỔ CỦA CÔ SÁU', ('CHI TIẾT 2: CÙNG NGÀY', 'CÙNG 48,8 TRIỆU, HAI LỐI ĐI'),
    ("Chi tiết hai, cuốn sổ của cô Sáu. Cùng ngày, cùng số tiền, cô gửi ngân hàng. "
     "Năm ấy lãi tiền gửi gần mười bốn phần trăm, rồi giảm dần, mấy năm sau còn quanh năm phần trăm. Em cho cô mỗi năm gửi lại một lần, lãi nhập vào gốc."), nguoc=True),
 dict(k='giay', cap=('LÃI TIỀN GỬI TỪNG NĂM', 'TỪ GẦN 14% XUỐNG QUANH 5%'), cols=CC, moc=True, giay=dict(
        tieu_de='LÃI TIỀN GỬI BÌNH QUÂN NĂM, VIỆT NAM', so='Ngân hàng Thế giới, số của IMF · đủ từng năm ở phần mô tả', dau='TIN CŨ', dieu=[
        ('Năm 2011', '13,99%/NĂM'), ('Năm 2013', '7,14%/NĂM'), ('Năm 2016', '5,04%/NĂM'), ('Năm 2019', '4,98%/NĂM')]),
      say=("Số lãi từng năm em lấy của Ngân hàng Thế giới. Đây là mức bình quân chung, sổ thật của mỗi nhà có thể cao hơn hoặc thấp hơn.")),
 dict(k='bars', anh=HN, cap=('NGÀY 7/7/2020', 'SỔ HƠN VÀNG 38 TRIỆU'), cols=CR, moc=True,
      top='CÙNG 48,8 TRIỆU BỎ RA NGÀY 23/8/2011 · TRIỆU ĐỒNG · EM TÍNH',
      bars=[('Tiền bỏ ra', 48.8, X_, '48,8'), ('Vàng bán lại', 49.64, V_, '49,64'), ('Sổ tiết kiệm', 87.8, G_, '87,8')],
      say=("Ngày bà Tâm ăn bát phở, bán lượng vàng thì được bốn mươi chín triệu sáu trăm nghìn. Gần như chỉ lấy lại vốn. "
           "Còn cuốn sổ của cô Sáu, em tính ra gần tám mươi tám triệu. Sổ hơn vàng khoảng ba mươi tám triệu. Tính cách khác có thể ra hơn ba mươi triệu, nhưng sổ vẫn hơn.")),
 dict(k='bars', anh=HO, cap=('NHƯNG TỚI CUỐI NĂM 2026', 'VÀNG LẠI VƯỢT LÊN'), cols=CC, moc=True,
      top='CÙNG 48,8 TRIỆU ĐÓ, TỚI 24/12/2026 · TRIỆU ĐỒNG · EM TÍNH · SỔ TỪ 8/2024 GIẢ ĐỊNH 5,4%/NĂM',
      bars=[('Tiền bỏ ra', 48.8, X_, '48,8'), ('Sổ tiết kiệm', 117.0, G_, 'KHOẢNG 117'), ('Vàng bán lại', 131.5, V_, '131,5')],
      say=("Nhưng phải nói cho công bằng. Đi tiếp tới hai mươi bốn tháng Mười Hai, lượng vàng bán lại được một trăm ba mươi mốt triệu rưỡi, còn cuốn sổ khoảng một trăm mười bảy triệu. Vàng lại vượt lên. "
           "Hơn hai năm cuối chưa có số chung, em giả định lãi năm phẩy bốn phần trăm.")),
 dict(k='text', anh=CHUNGCU, cap=('MỘT LƯỢNG VÀNG', 'HAI CÂU TRẢ LỜI KHÁC NHAU'), cols=CC,
      say=("Vàng có mặt tốt thật: gọn, cất được lâu, và có những quãng tăng rất mạnh. Chỉ là chẳng ai báo trước quãng ấy đến năm nào.")),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'smile'), 'CHI TIẾT 3 · PHONG BÌ SỐ 3', ('CHI TIẾT 3: TIỀN SỐ 3', 'KHÔNG HẸN NGÀY DÙNG'),
    ("Chi tiết ba, phong bì số ba. Ngân gọi hỏi, bà mới nói: phong bì một là tiền nhập vải, phong bì hai là tiền học của con, phong bì ba là phần còn lại, không hẹn ngày dùng. "
     "Bà mua vàng bằng phong bì ba, không vay ai một đồng. Vì thế giá rơi ba mươi ba phần trăm, bà xót, nhưng không ai bắt bà phải bán."), nguoc=True),
 dict(k='giay', cap=('NẾU LÀ TIỀN VAY', 'MỖI NĂM GẦN 7 TRIỆU TIỀN LÃI'), cols=CR, moc=True, giay=dict(
        tieu_de='CŨNG LƯỢNG VÀNG ẤY, NẾU MUA BẰNG TIỀN VAY', so='Lãi vay 14%/năm là giả định, bằng trần lãi tiền gửi năm 2011 (VnEconomy 11/6/2012)', dau='EM TÍNH', dieu=[
        ('Vay 48,8 triệu, lãi 14%/năm', '6,8 TRIỆU/NĂM'), ('Giá vàng tới cuối 2015', 'GIẢM 33%'), ('Tiền gốc', 'VẪN PHẢI TRẢ ĐỦ')]),
      say=("Thử đổi một điều thôi: bà vay tiền để mua. Lấy tạm lãi mười bốn phần trăm, một năm mất gần bảy triệu tiền lãi, gốc vẫn còn nguyên, trong khi vàng đang xuống giá. "
           "Khó ai chờ nổi chín năm như thế.")),
 dict(k='giay', cap=('CHUYỆN THẬT SÁNG 19/8/2011', 'MUA VÀNG ĐỂ TRẢ NỢ VÀNG'), cols=CR, moc=True, giay=dict(
        tieu_de='MỘT KHÁCH MUA 13 LƯỢNG, HÀ NỘI 19/8/2011', so='VnExpress 19/8/2011', dau='TIN CŨ', dieu=[
        ('Lúc vay vàng, giá', 'TRÊN 37 TRIỆU/LƯỢNG'), ('Lúc mua để trả, giá', '46,85 TRIỆU/LƯỢNG')]),
      say=("Trong số khách mua hôm mười chín tháng Tám, có một người đang mang nợ vàng. Anh vay lúc giá hơn ba mươi bảy triệu, nay mua lại với giá gần bốn mươi bảy triệu để trả. "
           "Người mang nợ thì khó mà chọn ngày đẹp.")),
 dict(k='giay', cap=('ĐỔI NGÀY MUA', 'KẾT QUẢ CŨNG ĐỔI'), cols=CC, moc=True, giay=dict(
        tieu_de='VÀNG BÁN LẠI SO VỚI GỬI SỔ CÙNG TIỀN (EM TÍNH)', so='Triệu đồng/lượng · lãi: Ngân hàng Thế giới; riêng năm 2026 giả định 5,4%/năm', dau='EM TÍNH', dieu=[
        ('Mua 31/12/2015, xem 7/7/2020', 'VÀNG 49,6 · SỔ 40,5'), ('Mua 2/3/2026, xem 24/12/2026', 'VÀNG 131,5 · SỔ 199,3')]),
      say=("Giờ thử đổi ngày mua. Mua cuối năm hai nghìn không trăm mười lăm, lúc giá thấp, thì tới tháng Bảy năm hai nghìn không trăm hai mươi, vàng hơn sổ. "
           "Mua lúc kỷ lục đầu tháng Ba năm hai nghìn không trăm hai mươi sáu, thì tới cuối tháng Mười Hai, vàng thua sổ rất xa.")),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA NGÂN', ('LỜI HAY THIỆT?', 'TÙY NGÀY MUA, NGÀY BÁN'),
    ("Vậy em trả lời thẳng. Nếu cần tiền vào tháng Bảy năm hai nghìn không trăm hai mươi, mẹ Ngân hòa vốn, nhưng thiệt so với gửi sổ. Để được tới cuối tháng Mười Hai này thì lời. "
     "Cùng một lượng vàng, đổi ngày mua hoặc ngày bán là ra câu trả lời khác. Chờ lâu cũng chưa chắc hơn sổ. Còn mười lăm năm tới có giống mười lăm năm qua hay không, chưa ai biết.")),
 dict(k='call', cap=('"MẸ ƠI, CON HIỂU', 'PHONG BÌ SỐ 3 RỒI"'), cols=CC, moc=True, call=dict(ten='Mẹ Tâm', phu='Đang gọi', mau=G_, loi=[
        'Con hiểu phong bì số 3 rồi', 'Tiền thưởng của con là số mấy?', 'Trưa con về mình tính nhé']),
      say=("Ngân gọi về cho mẹ. Bà hỏi lại đúng một câu: thế bốn mươi triệu của con là phong bì số mấy?")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho tiền thưởng', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO 40 TRIỆU TIỀN THƯỞNG'), cols=CC, moc=True,
      cards=[('MUA VÀNG', 'Gọn, có quãng tăng mạnh', 'Chênh 3%, có thể chờ lâu'), ('GỬI TIẾT KIỆM', 'Biết trước lãi từng kỳ', 'Có quãng thua vàng'), ('CHIA THEO NGÀY CẦN DÙNG', 'Việc gần để riêng', 'Phần còn lại tính sau')],
      say=("Em không chọn thay Ngân. Một, mua vàng: gọn, có quãng tăng mạnh, nhưng thiệt ngay khoảng chênh và có thể phải chờ rất lâu. "
           "Hai, gửi tiết kiệm: biết trước lãi từng kỳ, nhưng có quãng thua vàng. "
           "Ba, chia theo ngày cần dùng: việc gần thì để riêng, phần còn lại mới tính tiếp.")),
 D3('nh', (NGAN, 'noi', 'smile'), None, 'TRƯA THỨ NĂM 31/12 · QUẦY GIAO DỊCH', ('"GỬI MỘT NĂM', 'THÌ LÃI BAO NHIÊU Ạ?"'),
    ("Trưa thứ Năm, Ngân ghé một quầy giao dịch, hỏi gửi một năm thì lãi bao nhiêu. Theo VietnamBiz ngày hai mươi hai tháng Mười Hai, nhóm bốn ngân hàng lớn có vốn nhà nước trả năm phẩy bốn phần trăm tại quầy. "
     "Cô ghi lại, chưa gửi, để về chia phong bì trước đã."), nv=True),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HN, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN NÀY CHỜ ĐƯỢC BAO LÂU?'), cols=CC, moc=True,
      items=[('A. Trên 10 năm chưa cần tới', X_), ('B. Từ 3 đến 10 năm', X_), ('C. Dưới 3 năm, hoặc tiền vay', X_)],
      say=("Phép thử năm phút. Lấy khoản tiền đang định mua vàng, hỏi: khoản này chờ được bao lâu mà nhà mình vẫn sống bình thường? "
           "A, trên mười năm. B, từ ba đến mười năm. C, dưới ba năm, hoặc là tiền vay. "
           "A thì chờ nổi một quãng như bà Tâm. B thì chưa chắc. C thì khó. Đây là mốc tự soi cho riêng mỗi nhà.")),
 dict(k='noti', cap=('3 ĐIỀU NÊN THEO DÕI', 'TRONG NĂM 2027'), cols=CC, moc=True, noti=dict(gio='17:30', ngay='Thứ Năm 31/12', items=[
        ('Ghi chú', 'Điều 1', 'Cột giá mua vào, không chỉ bán ra', V_),
        ('Ghi chú', 'Điều 2', 'Lãi tiết kiệm đúng kỳ hạn cần', V_),
        ('Ghi chú', 'Điều 3', 'Ngày nhà mình cần tiền', V_)]),
      say=("Ba điều nên theo dõi. Một, cột giá mua vào ở tiệm. Hai, lãi tiết kiệm đúng kỳ hạn mình cần. Ba, ngày nhà mình thật sự cần tiền.")),
 D3('pk', (TAM, 'noi', 'smile'), (NGAN, 'noi', 'relief'), 'KẾT · TỐI THỨ NĂM 31/12 · NHÀ BÀ TÂM', ('BA PHONG BÌ MỚI', 'CHO NĂM MỚI'),
    ("Tối cuối năm, bà Tâm lấy ra ba phong bì mới, đưa cho con gái cây bút. Ngân viết số một, số hai, rồi dừng lại khá lâu trước phong bì số ba."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN NHÀ MÌNH CHỜ ĐƯỢC BAO LÂU'), cols=CC,
      say=("Khoản tiền anh chị đang định mua vàng chờ được bao lâu? A, trên mười năm. B, từ ba đến mười năm. Hay C, dưới ba năm, hoặc là tiền vay? "
           "Và nếu giá đứng yên chín năm, nhà mình có phải bán giữa chừng không?")),
]
for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Giá Vàng 48,8 Triệu Năm 2011, Nay 135,5: Lời Hay Thiệt?'
MT = ("Giá vàng miếng SJC bán ra sáng 23/8/2011 là 48,8 triệu đồng/lượng, ngày 24/12/2026 là 135,5 triệu. Phải gần 9 năm sau giá mới vượt hẳn mức ấy. Vậy là lời hay thiệt? "
      "Bà Tâm, bán vải ở chợ, mua một lượng năm đó. Con gái bà là Ngân vừa có tiền thưởng cuối năm và đang phân vân. "
      "Ba chi tiết, một lần nhìn lại và một phép thử 5 phút. Lượng vàng, cuốn sổ và tiền thưởng trong phim là ví dụ giả định để minh hoạ cách tính.\n\n"
      "Nguồn số liệu (nên xem hết phim rồi đọc):\n"
      "• VnExpress 19/8/2011, 23/11/2011 và 17/4/2013 – cảnh mua bán vàng, giá vàng miếng SJC\n"
      "• Giáo dục Việt Nam 23/8/2011 – giá Công ty SJC lúc 8h48\n"
      "• VnBusiness 7/7/2020 – vàng SJC tại Hà Nội vượt 50 triệu đồng/lượng\n"
      "• VnEconomy 3/3/2026 – mốc 190,9 triệu đồng/lượng chốt phiên 2/3/2026; VnEconomy 11/6/2012 – trần lãi suất huy động 14%/năm từ 3/3/2011\n"
      "• webgia.com (theo Công ty SJC): 31/12/2015, 24/2/2020, 24/12/2026\n"
      "• Ngân hàng Thế giới (số của IMF) – lãi tiền gửi bình quân năm của Việt Nam, %/năm: 2011 13,99; 2012 10,50; 2013 7,14; 2014 5,76; 2015 4,75; 2016 5,04; 2017 4,81; 2018 4,74; 2019 4,98; 2020 4,12; 2021 3,38; 2022 3,82; 2023 4,78\n"
      "• VietnamBiz 22/12/2026 – lãi suất 12 tháng tại quầy; Cục Dự trữ Liên bang Mỹ 9/8/2011; Báo Pháp luật 10/12/2026 – lãi suất Mỹ 4–4,25%\n"
      "• Vàng thế giới trên biểu đồ nến: giá đóng cửa hợp đồng tương lai vàng, tới 24/12/2026\n"
      "• Em tự tính: tiền gửi từ 23/8/2011, mỗi năm gửi lại một lần theo mức bình quân của năm đó, lãi nhập gốc, năm dở tính theo ngày; từ 8/2024 chưa có số nên giả định 5,4%/năm. Phép đổi ngày mua (31/12/2015, 2/3/2026) tính cùng cách. "
      "Tiền vàng tính theo giá tiệm mua vào. Mốc A, B, C trong phép thử là mốc tự đặt.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-02', gio_goi_y='20:00', gio='20:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Trước khi đăng 2/1/2027 kiểm lại giá SJC: tiêu đề ghi "Nay 135,5" (24–26/12/2026, thẻ có ngày). Nếu giá bán ra lệch quá 1 triệu thì sửa tiêu đề và các thẻ 24/12.',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá vàng 2011', 'giá vàng SJC', 'giá vàng hôm nay', 'cơn sốt vàng 2011', 'xếp hàng mua vàng', 'giá vàng qua các năm', 'mua vàng cuối năm', 'giá vàng 2020',
          'gia vang 2011', 'thưởng cuối năm mua vàng', 'vàng miếng SJC', 'chứng khoán Huy Nguyễn'],
    bia_hook=['2011: 48,8TR', '2015: 32,7TR'], badge='GIÁ VÀNG MỘT LƯỢNG', bia_anh=HN,
    bia_hook_b=['MUA LÚC SỐT', 'CHỜ BAO LÂU???'], badge_b='CƠN SỐT VÀNG 8/2011',
    bia_hook_c=['XẾP HÀNG MUA', 'RỒI SAO NỮA?'], badge_c='CHUYỆN BÀ BÁN VẢI',
    reel_hook='VÀNG 2011: 48,8 TRIỆU|CHỜ GẦN 9 NĂM, LỜI HAY THIỆT???',
    fb_post=("Tháng 8/2011, người Hà Nội xếp hàng mua vàng. Sáng 23/8, vàng miếng SJC bán ra 48,8 triệu đồng một lượng. Ngày 24/12/2026: 135,5 triệu.\n"
             "👉 Bà Tâm bán vải mua đúng một lượng hôm ấy, rồi gần 9 năm sau giá mới vượt hẳn mức ấy.\n"
             "👉 Con gái bà vừa có 40 triệu tiền thưởng, hỏi: mẹ mua lúc đó là lời hay thiệt?\n"
             "Ba chi tiết và một phép thử 5 phút cho nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: CƠN SỐT VÀNG 2011, CHỜ GẦN 9 NĂM (biên kịch 27/12/2026). %d cảnh 3D.\n" % n3 +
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
