# -*- coding: utf-8 -*-
# NV1 20/12/2026 – VIDEO DÀI kênh chính "Giá vàng nhẫn: mua 155,2 triệu, một năm sau bán được 130,5?" (KEY CH2112VN, lô 20261220_0103, đăng thứ Hai 21/12/2026 12:00)
# Một doanh nghiệp vàng giữ suốt phim: Bảo Tín Minh Châu (BTMC), nhẫn tròn trơn 999.9, triệu đồng/lượng (1 lượng = 10 chỉ). Nguồn (đã mở trang gốc 20/12/2026; WiData không gọi):
#  - Người Quan Sát 19/12/2025 10:28: BTMC nhẫn trơn 152,2 (mua) – 155,2 (bán); DOJI, PNJ 151–154. Báo Lâm Đồng 19/12/2025 04:09: BTMC nhẫn 152,2 – 155,2 (cùng mức).
#  - CafeF 19/12/2026 16:17: BTMC nhẫn 130,5 (mua) – 134,5 (bán), sáng (11h) và chiều (16h) 19/12/2026 giữ nguyên.
#    Kenh14 (theo VTC News) 19/12/2026 11:03: 9h15 ngày 19/12/2026 BTMC nhẫn tròn trơn 999.9 = 13,05 – 13,45 triệu/chỉ (khớp 130,5 – 134,5/lượng).
#  - Thời báo Tài chính VN 29/1/2026 07:38: rạng sáng 29/1/2026 BTMC nâng giá vàng nhẫn lên 180 (mua) – 183 (bán) triệu/lượng. (Người Quan Sát 29/1 ghi 187,2–190,2 cho cả miếng lẫn nhẫn – nghi lẫn với miếng, KHÔNG dùng.)
#  - Báo Nghệ An 17/12/2025 13:17: kỳ hạn 12 tháng tại quầy – Vietcombank, BIDV, VietinBank nâng lên 5,2%/năm (Agribank bài không nêu mức tại quầy => phim nói "ba ngân hàng quốc doanh").
#  - Vàng thế giới: data/wm.bin (giá đóng cửa ngày hợp đồng tương lai vàng): 19/12/2025 = 4.387,3 USD/ounce; 18/12/2026 (thứ Sáu, phiên gần nhất) = 3.677,9; cao nhất 5.318,4 ngày 29/1/2026.
#  - Lần trước: VnEconomy 25/12/2013 "2013, năm đại bại của vàng": tới 25/12/2013 vàng SJC giảm 11,6 triệu/lượng, khoảng 25%, còn khoảng 35,1 triệu; vàng thế giới
#    giảm 470,9 USD (28%), 1.676,2 → 1.205,3 USD/oz; kỷ lục trước đó hơn 1.920 USD/oz tháng 9/2011; từ 28/3/2013 NHNN đấu thầu vàng miếng, 75 phiên, 67,5 tấn.
#  - Địa giới: Báo Đầu tư 30/6/2025 – tỉnh Ninh Bình mới gồm toàn bộ Hà Nam, Nam Định, Ninh Bình (NQ 202/2025/QH15, chính quyền mới từ 1/7/2025);
#    CafeF 14/12/2026: Ninh Bình vẫn là tỉnh, phấn đấu lên thành phố trực thuộc TW trước 2030 => phim nói "Nam Định cũ, nay thuộc tỉnh Ninh Bình".
# Em tự tính (python):
#  - 1 lượng: 155,2 − 130,5 = 24,7 triệu (15,9% ≈ 16%); mỗi chỉ 15,52 → 13,05, mất 2,47 triệu (gần 2,5 triệu).
#  - Chênh mua–bán BTMC: 19/12/2025: 155,2 − 152,2 = 3 triệu; 19/12/2026: 134,5 − 130,5 = 4 triệu.
#  - Gửi 12 tháng cùng 155,2 triệu, lãi 5,2% trả cuối kỳ: 155,2 × 5,2% = 8,07 triệu → 163,27 (≈163,3); 163,27 − 130,5 = 32,77 (≈32,8). Sổ của Đức 100 triệu → 105,2 triệu.
#  - Lãi trên giấy rạng sáng 29/1/2026: 180 − 155,2 = 24,8 triệu; 130,5 / 180 − 1 = −27,5% (giá tiệm mua lại, từ mốc ấy tới nay).
#  - Thế giới: 3.677,9 / 4.387,3 − 1 = −16,2% (một năm); 3.677,9 / 5.318,4 − 1 = −30,8% (từ đỉnh đóng cửa). Nhẫn BTMC bán ra 155,2 → 134,5: −13,3% (cùng thước bán ra để so 2013).
# Cô Lan (52, bán xôi, Nam Định cũ), con trai Đức (27, kỹ sư), cô Hằng (bán bún cạnh hàng xôi) là nhân vật hư cấu; 1 lượng nhẫn mua sáng 19/12/2025 và sổ 100 triệu của Đức mở cùng ngày là giả định.
# Không dự báo giá, không hô mua/bán; tên doanh nghiệp vàng chỉ ở dòng nguồn bảng giá, không ở cảnh 3D/cảnh lỗ; không tên ngân hàng trên màn.
import os, sys, json, datetime
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
sys.path.insert(0, CW); import hncodec
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261220_0103'
KEY = 'CH2112VN'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

# ---- nến tuần vàng thế giới từ giá đóng cửa ngày (data/wm.bin, như ql_nixon_1971.py) ----
_w = hncodec.load(CW + '/data/wm.bin'); _g = [x for x in _w['s'] if x[0] == 'gold'][0]
_E = datetime.date(1970, 1, 1); _D = [_E + datetime.timedelta(days=x) for x in _g[5]]; _C = _g[6]
_W = {}; _prev = None
for d, c in zip(_D, _C):
    mon = (d - datetime.timedelta(days=d.weekday())).isoformat()
    if mon not in _W: _W[mon] = [mon, _prev if _prev else c, c, c, c, 0]
    w = _W[mon]; w[2] = max(w[2], c); w[3] = min(w[3], c); w[4] = c; _prev = c
GW = [[w[0]] + [round(x, 1) for x in w[1:5]] + [0] for w in sorted(_W.values())]   # cũ -> mới
assert _D[-1].isoformat() == '2026-12-18' and _C[-1] == 3677.9, (_D[-1], _C[-1])
_c = dict(zip([x.isoformat() for x in _D], _C)); assert _c['2025-12-19'] == 4387.3 and _c['2026-01-29'] == 5318.4
N1 = 54; G1 = GW[-N1:]; i1 = lambda d: [r[0] for r in G1].index(d)
assert G1[i1('2025-12-15')][4] == 4387.3
PK = max(G1, key=lambda r: r[2]); assert PK[0] == '2026-01-26' and PK[2] == 5318.4, PK
TG1 = round((3677.9 / 4387.3 - 1) * 100, 1); TG2 = round((3677.9 / 5318.4 - 1) * 100, 1); assert (TG1, TG2) == (-16.2, -30.8)
assert abs(155.2 * 1.052 - 163.27) < 0.01 and round(155.2 - 130.5, 1) == 24.7 and round(155.2 * 1.052 - 130.5, 1) == 32.8

LAN = 'xoi'; DUC = 'quang'; HANG = 'me'
S = [
 # ---------------- MỞ ĐẦU ----------------
 dict(k='noti', ch='Mở đầu', cap=('MUA 1 LƯỢNG NHẪN 19/12/2025', 'MỘT NĂM SAU BÁN ĐƯỢC MẤY?'), cols=CR, noti=dict(gio='07:10', ngay='Thứ Bảy 19/12', items=[
        ('Tin nhắn', 'Cô Hằng – hàng bún', '"Vàng mất 30% từ đỉnh rồi, nhẫn của bà lỗ chưa?"', R_),
        ('Lịch', 'Nhắc việc', 'Thứ Bảy 19/12: tròn 1 năm mua nhẫn', V_)]),
      say=("Một lượng vàng nhẫn anh chị mua đúng ngày này năm ngoái, hôm nay mang ra tiệm bán lại được bao nhiêu? "
           "Sáng thứ Bảy ở Nam Định cũ, nay thuộc tỉnh Ninh Bình, cô Lan, năm mươi hai tuổi, bán xôi đầu ngõ, vừa dọn hàng. Cô nhận tin nhắn của cô Hằng bán bún bên cạnh: "
           "vàng mất ba mươi phần trăm từ đỉnh rồi, nhẫn của bà lỗ chưa?")),
 dict(k='noti', cap=('SÁNG 19/12/2025 TRẢ 155,2 TRIỆU', '19/12/2026 BÁN LẠI ĐƯỢC 130,5'), cols=CR, moc=True, noti=dict(gio='07:15', ngay='Thứ Bảy 19/12', items=[
        ('Ghi chú', 'Lưu 19/12/2025', 'Mua 1 lượng nhẫn tròn trơn 999.9: 155.200.000đ', V_),
        ('Tin tức', 'Tóm tắt theo CafeF · 19/12/2026', 'Nhẫn tròn trơn cùng thương hiệu: khách bán lại được 130,5 triệu/lượng', R_)]),
      say=("Đúng sáng mười chín tháng Mười Hai năm ngoái, cô Lan trả một trăm năm mươi lăm phẩy hai triệu đồng cho một lượng nhẫn tròn trơn, tức mười chỉ. "
           "Cũng thương hiệu ấy, ngày mười chín tháng Mười Hai năm nay, chỉ mua lại một trăm ba mươi phẩy năm triệu.")),
 dict(k='bignum', short=True, anh=HN, cap=('KHÔNG MUA ĐỈNH', 'VẪN MẤT 24,7 TRIỆU MỖI LƯỢNG'), cols=CR,
      value=24.7, fmt='{:.1f}', unit=' TRIỆU', top='MỘT LƯỢNG NHẪN MUA 19/12/2025, BÁN LẠI 19/12/2026 · EM TỰ TÍNH',
      sub='Cùng một thương hiệu: Người Quan Sát 19/12/2025 · CafeF 19/12/2026', col=R_,
      say=("Và đây là cú lật. Cô không mua ở đỉnh, nên không mất ba mươi phần trăm như tin nhắn. Nhưng cô vẫn mất hai mươi bốn phẩy bảy triệu, khoảng mười sáu phần trăm, em tự tính. "
           "Cuối phim có phép thử năm phút cho vàng nhà anh chị.")),
 D3('cf', (LAN, 'noi', 'worried'), (HANG, 'noi', 'smile'), 'SÁNG THỨ BẢY · QUÁN CÀ PHÊ VỈA HÈ', ('"NĂM NGOÁI AI CŨNG BẢO', 'VÀNG CHỈ CÓ LÊN"'),
    ("Hai bà ngồi quán cà phê vỉa hè đầu chợ. Cô Lan mở cái hộp nhung đỏ, trong hộp có chiếc nhẫn và một tờ hóa đơn gấp tư. "
     "Cô Hằng cười, nhắc rằng hồi tháng Một cô đã nhắn rồi, hỏi tin nhắn ấy cô Lan còn giữ không. "
     "Cô Lan thở dài: năm ngoái ai cũng bảo vàng chỉ có lên. Chỉ có thằng Đức nhà cô là không mua, nó mang tiền đi gửi ngân hàng, cuốn sổ còn để ở nhà.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tờ hóa đơn trong hộp nhẫn', V_), ('2. Tin nhắn cô Hằng tháng 1', V_), ('3. Cuốn sổ tiết kiệm của Đức', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, tờ hóa đơn gấp tư trong hộp nhẫn. "
           "Hai, tin nhắn cô Hằng gửi hồi tháng Một. Ba, cuốn sổ tiết kiệm của Đức.")),
 # ---------------- CHƯƠNG 1 ----------------
 dict(k='chat', ch='Chương 1 – Một năm của chiếc nhẫn', cap=('"NHẪN CỦA MẸ', 'GIỜ CÒN BAO NHIÊU CON?"'), cols=CC, moc=True, chat=dict(ten='Đức', tv='Đang hoạt động', gio='08:40', mau=G_, msgs=[
        ('me', 'Nhẫn của mẹ giờ còn bao nhiêu con?'),
        ('Đức', 'Con đang ở ngân hàng, sổ con đến hạn hôm nay'),
        ('Đức', 'Xong con tra giá, mẹ đừng bán vội nhé')]),
      say=("Cô Lan nhắn cho con trai là Đức, hai mươi bảy tuổi, kỹ sư ở Hà Nội, tối qua mới về quê: nhẫn của mẹ giờ còn bao nhiêu? "
           "Đức nhắn lại, anh đang ở ngân hàng, xong việc sẽ tra giá, mẹ chưa bán vội.")),
 D3('nh', (DUC, 'noi', 'smile'), None, 'SÁNG THỨ BẢY · QUẦY GIAO DỊCH', ('"SỔ CỦA ANH', 'ĐẾN HẠN ĐÚNG HÔM NAY"'),
    ("Ở quầy giao dịch, cô nhân viên đưa giấy cho Đức ký: sổ của anh đến hạn đúng hôm nay. Đến hạn là ngày sổ hết kỳ, được rút cả gốc lẫn lãi hoặc gửi tiếp. "
     "Đức mở cuốn sổ mười hai tháng, ngày mở in ở góc trên, đúng tuần mẹ mua nhẫn. "
     "Anh gấp tờ giấy tính lãi nhét vào sổ, chưa kịp đọc."), nv=True),
 dict(k='noti', cap=('SÁNG 19/12/2026', 'BÁN LẠI ĐƯỢC 13,05 TRIỆU/CHỈ'), cols=CC, moc=True, noti=dict(gio='09:30', ngay='Thứ Bảy 19/12', items=[
        ('Tin tức', 'Tóm tắt theo VTC News, Kenh14 · 19/12/2026', '9h15: nhẫn tròn trơn 999.9, khách bán lại được 13,05 triệu đồng/chỉ', V_),
        ('Tin tức', 'Tóm tắt theo CafeF · 19/12/2026', 'Giá nhẫn giữ nguyên cả sáng và chiều', X_)]),
      say=("Đức mở báo. Sáng nay, nơi mẹ anh mua nhẫn trả cho khách mười ba phẩy không năm triệu đồng mỗi chỉ nhẫn tròn trơn. "
           "Còn năm ngoái, mẹ anh trả mười lăm phẩy năm triệu mỗi chỉ, em làm tròn.")),
 dict(k='hook', cap=('VÀNG THẾ GIỚI MỘT NĂM', 'GIẢM 16,2%'), cols=CR, moc=True,
      label='Vàng thế giới, USD/ounce – mỗi cây nến là giá một tuần · EM TÍNH',
      top='VÀNG THẾ GIỚI · ĐÓNG CỬA 19/12/2025 VÀ 18/12/2026 · EM TÍNH',
      chart=dict(sym='VANGW', weeks=N1, mas=[(10, (255, 196, 0))],
                 circles=[[i1('2025-12-15'), 4387.3, '19/12/2025: 4.387,3 USD', 2.0], [N1 - 1, G1[-1][4], '18/12/2026: 3.677,9 USD', 5.0]]),
      say=("Vàng thế giới một năm qua, mỗi nến một tuần. Vòng một: ngày cô Lan mua nhẫn, gần bốn nghìn bốn trăm đô la một ounce, mà một ounce khoảng tám phẩy ba chỉ. "
           "Vòng hai: thứ Sáu vừa rồi. Em tính ra giảm khoảng mười sáu phần trăm.")),
 dict(k='giay', cap=('MỘT LƯỢNG NHẪN SAU MỘT NĂM', 'MẤT 24,7 TRIỆU, KHOẢNG 16%'), cols=CR, moc=True, giay=dict(
        tieu_de='MỘT LƯỢNG NHẪN CỦA CÔ LAN (EM TỰ TÍNH)', so='Giá cùng một thương hiệu: Người Quan Sát 19/12/2025 · CafeF 19/12/2026', dau='EM TÍNH', dieu=[
        ('Đã trả sáng 19/12/2025', '155,2 TRIỆU'), ('Bán lại được ngày 19/12/2026', '130,5 TRIỆU'), ('Mất nếu bán hôm nay', '24,7 TRIỆU, KHOẢNG 16%'), ('Tính ra mỗi chỉ', 'MẤT GẦN 2,5 TRIỆU')]),
      say=("Em tự tính cho chiếc nhẫn của cô Lan. Nếu bán hôm nay, một lượng mất hai mươi bốn phẩy bảy triệu, mỗi chỉ mất gần hai phẩy năm triệu. "
           "Điều này nghĩa là gì với túi tiền anh chị? Nhà nào mua một chỉ đúng ngày ấy, nay bán lại thì hụt gần hai triệu rưỡi. "
           "Nếu chỉ so giá tiệm bán ra hai năm, nhẫn giảm khoảng mười ba phần trăm, vàng thế giới khoảng mười sáu. Phần còn lại cô Lan mất, em sẽ nói ở cuối.")),
 D3('cf', (HANG, 'noi', 'smile'), (LAN, 'dienthoai', 'worried'), 'SÁNG THỨ BẢY · QUÁN CÀ PHÊ VỈA HÈ', ('"THẾ BÀ CÓ TIẾC', 'KHÔNG?"'),
    ("Cô Lan đọc tin nhắn của con cho cô Hằng nghe. Cô Hằng hỏi: thế bà có tiếc không? "
     "Cô Lan bảo cô không biết nên tiếc cái gì: tiếc vì đã mua, hay tiếc vì hồi tháng Một không nghe bà. "
     "Cô Hằng bảo, vàng rơi thế này cô từng thấy rồi.")),
 # ---------------- CHƯƠNG 2 ----------------
 dict(k='giay', ch='Chương 2 – Lần trước: năm 2013', cap=('NĂM 2013: VÀNG SJC', 'GIẢM 11,6 TRIỆU, KHOẢNG 25%'), cols=CR, moc=True, giay=dict(
        tieu_de='TIN CŨ 2013 · NĂM ĐẠI BẠI CỦA VÀNG', so='VnEconomy 25/12/2013 (số tính tới 25/12/2013)', dau='LẦN TRƯỚC', dieu=[
        ('Vàng miếng SJC, cả năm 2013', 'GIẢM 11,6 TRIỆU/LƯỢNG'), ('Tức là', 'KHOẢNG 25%'), ('Vàng thế giới, cả năm 2013', 'GIẢM 28%'), ('Kỷ lục thế giới trước đó', 'HƠN 1.920 USD, 9/2011')]),
      say=("Lần trước là năm hai nghìn không trăm mười ba. Theo VnEconomy ngày hai mươi lăm tháng Mười Hai năm ấy, vàng miếng trong nước cả năm giảm mười một phẩy sáu triệu đồng một lượng, khoảng hai mươi lăm phần trăm. "
           "Vàng thế giới giảm hai mươi tám phần trăm.")),
 dict(k='call', cap=('"NĂM ẤY TÔI HOẢNG', 'BÁN MẤT MỘT CHỈ"'), cols=CC, moc=True, call=dict(ten='Cô Hằng', phu='Đang gọi', mau=G_, loi=[
        'Năm ấy tôi hoảng, bán mất một chỉ', 'Bán xong thì cứ nhìn bảng giá mãi', 'Bà đừng quyết lúc đang sốt ruột']),
      say=("Tối hôm ấy, cô Hằng gọi lại. Cô kể năm ấy cô hoảng, bán mất một chỉ, bán xong thì cứ đứng nhìn bảng giá mãi. "
           "Cô dặn cô Lan đừng quyết lúc đang sốt ruột. Đó là kinh nghiệm riêng của cô Hằng, không phải quy luật.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: VN và thế giới cùng giảm', V_), ('Giống: trong nước giảm ít hơn', V_), ('Khác: 2013 đo vàng miếng SJC', G_), ('Khác: 2013 cách đỉnh hơn 1 năm', R_)],
      say=("Hai điểm giống. Cả hai lần, vàng trong nước và vàng thế giới cùng đi xuống. Và cả hai lần, giá bán ra trong nước giảm ít hơn thế giới một chút. "
           "Hai điểm khác. Năm ấy báo đo bằng vàng miếng, còn chuyện cô Lan là vàng nhẫn tròn trơn. "
           "Và năm ấy kỷ lục thế giới đã ở lại phía sau hơn một năm, từ tháng Chín năm hai nghìn không trăm mười một.")),
 dict(k='chat', cap=('"MẸ TÌM THẤY', 'TIN NHẮN THÁNG MỘT RỒI"'), cols=CC, moc=True, chat=dict(ten='Đức', tv='Đang hoạt động', gio='16:30', mau=G_, msgs=[
        ('me', 'Mẹ tìm thấy tin nhắn cô Hằng tháng Một rồi'),
        ('Đức', 'Mẹ để nguyên đấy, tối con xem'),
        ('Đức', 'Con mang cả sổ của con về')]),
      say=("Chiều thứ Bảy, cô Lan lục lại điện thoại, tìm được tin nhắn cô Hằng gửi hồi tháng Một. Cô nhắn Đức. "
           "Đức dặn mẹ để nguyên đấy, tối anh xem, anh mang cả cuốn sổ của anh về.")),
 D3('pk', (LAN, 'noi', 'worried'), (DUC, 'noi', 'smile'), 'TỐI THỨ BẢY · NHÀ CÔ LAN', ('"MẸ MUA ĐÚNG HÔM NÀO?', 'GIẤY CÒN ĐÂY KHÔNG?"'),
    ("Tối thứ Bảy, Đức bày ba thứ lên bàn: tờ hóa đơn gấp tư, điện thoại của mẹ mở tin nhắn cô Hằng tháng Một, và cuốn sổ của anh. "
     "Cô Lan hỏi đúng một câu: nếu năm ngoái mẹ cũng gửi tiết kiệm như con thì giờ hơn hay kém, hơn kém bao nhiêu? "
     "Đức chụp lại cả ba, hẹn sáng mai đưa mẹ lên Hà Nội hỏi cho rõ.")),
 # ---------------- CHƯƠNG 3 ----------------
 D3('vp', ('huy', 'chitay', 'smile'), (LAN, 'noi', 'worried'), 'SÁNG CHỦ NHẬT · VĂN PHÒNG', ('"CÔ LỖ THẬT BAO NHIÊU', 'GỬI NGÂN HÀNG THÌ SAO?"'),
    ("Sáng Chủ nhật, hai mẹ con ghé văn phòng em. Cô Lan hỏi hai câu: cô lỗ thật bao nhiêu, và nếu gửi tiết kiệm thì hơn hay kém. "
     "Em bảo cô cứ ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (LAN, 'noi', 'worried'), 'CHI TIẾT 1 · TỜ HÓA ĐƠN', ('CHI TIẾT 1: NGAY HÔM MUA', 'TIỆM CHỈ MUA LẠI 152,2'),
    ("Chi tiết một, tờ hóa đơn. Con số một trăm năm mươi lăm phẩy hai triệu là giá tiệm bán ra. "
     "Theo báo Người Quan Sát, cùng sáng hôm ấy, tiệm mua vào nhẫn của khách giá một trăm năm mươi hai phẩy hai triệu. "
     "Nghĩa là vừa bước ra khỏi cửa, chiếc nhẫn của cô đã hụt ba triệu, dù giá chưa giảm đồng nào."), nguoc=True),
 dict(k='giay', cap=('CHÊNH GIÁ BÁN RA VÀ MUA VÀO', '3 TRIỆU THÀNH 4 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='CHÊNH MUA VÀO – BÁN RA, NHẪN TRÒN TRƠN 999.9', so='Cùng một thương hiệu · Người Quan Sát 19/12/2025 · CafeF 19/12/2026', dau='TIN THẬT', dieu=[
        ('Sáng 19/12/2025, mua vào / bán ra', '152,2 / 155,2 TRIỆU'), ('Ngày 19/12/2026, mua vào / bán ra', '130,5 / 134,5 TRIỆU'), ('Chênh lệch', 'TỪ 3 TRIỆU THÀNH 4 TRIỆU')]),
      say=("Giá mua vào là giá tiệm trả khi anh chị bán, giá bán ra là giá anh chị trả khi mua. Khoảng chênh ấy năm ngoái là ba triệu mỗi lượng, năm nay là bốn triệu. "
           "Ai mua để giữ ngắn hạn thì phải tính khoản này trước tiên.")),
 D3('vp', ('huy', 'chitay', 'smile'), (LAN, 'noi', 'worried'), 'CHI TIẾT 2 · TIN NHẮN THÁNG MỘT', ('CHI TIẾT 2: RẠNG SÁNG 29/1/2026', 'TIỆM MUA LẠI 180 TRIỆU'),
    ("Chi tiết hai, tin nhắn của cô Hằng sáng hai mươi chín tháng Một: nhẫn lên một trăm tám mươi ba rồi, bán đi. "
     "Theo Thời báo Tài chính Việt Nam, rạng sáng hôm ấy cùng thương hiệu nâng giá nhẫn: tiệm mua vào một trăm tám mươi triệu, bán ra một trăm tám mươi ba triệu. "
     "Nếu bán lúc ấy, cô có thể lời khoảng hai mươi bốn phẩy tám triệu, em tự tính. Nhưng đó là lời trên giấy: chưa bán thì chưa thành tiền.")),
 dict(k='hook', cap=('TỪ ĐỈNH ĐÓNG CỬA 29/1/2026', 'VÀNG THẾ GIỚI MẤT 30,8%'), cols=CR, moc=True,
      label='Vàng thế giới, USD/ounce – mỗi cây nến là giá một tuần · EM TÍNH',
      top='VÀNG THẾ GIỚI · ĐỈNH ĐÓNG CỬA 29/1/2026 VÀ 18/12/2026 · EM TÍNH',
      chart=dict(sym='VANGW', weeks=N1, mas=[(10, (255, 196, 0))],
                 circles=[[i1(PK[0]), PK[2], '29/1/2026: đóng cửa 5.318,4 USD', 2.0], [N1 - 1, G1[-1][4], '18/12/2026: 3.677,9 USD', 5.0]]),
      say=("Lần này khoanh đỉnh, ngày hai mươi chín tháng Một. Tới thứ Sáu vừa rồi, vàng thế giới mất khoảng ba mươi mốt phần trăm. "
           "Câu mất ba mươi phần trăm từ đỉnh chỉ đúng với người mua ở đỉnh.")),
 D3('vp', ('huy', 'chitay', 'smile'), (DUC, 'noi', 'smile'), 'CHI TIẾT 3 · CUỐN SỔ CỦA ĐỨC', ('CHI TIẾT 3: SỔ MỞ 19/12/2025', 'LÃI TẠI QUẦY 5,2% MỘT NĂM'),
    ("Chi tiết ba, cuốn sổ của Đức, mở cùng ngày mẹ mua nhẫn. Theo Báo Nghệ An ngày mười bảy tháng Mười Hai năm ngoái, ba ngân hàng quốc doanh vừa nâng lãi kỳ hạn mười hai tháng tại quầy lên năm phẩy hai phần trăm. "
     "Sổ một trăm triệu của Đức, hôm qua tất toán, riêng tiền lãi được năm phẩy hai triệu. Tất toán là rút hết cả gốc lẫn lãi."), nguoc=True),
 dict(k='giay', cap=('CÙNG 155,2 TRIỆU, MỘT NĂM', 'SỔ 163,3 TRIỆU, NHẪN 130,5'), cols=CC, moc=True, giay=dict(
        tieu_de='CÙNG 155,2 TRIỆU, TỪ 19/12/2025 TỚI 19/12/2026 (EM TỰ TÍNH)', so='Lãi tại quầy nhóm NH quốc doanh 17/12/2025 (Báo Nghệ An) · nhẫn: CafeF 19/12/2026', dau='EM TÍNH', dieu=[
        ('Gửi tiết kiệm 12 tháng, 5,2%', 'KHOẢNG 163,3 TRIỆU'), ('Một lượng nhẫn, tiệm mua lại', '130,5 TRIỆU'), ('Chênh lệch (lãi trả cuối kỳ)', 'KHOẢNG 32,8 TRIỆU')]),
      say=("Em tự tính. Nếu cùng một trăm năm mươi lăm phẩy hai triệu ấy, cô gửi mười hai tháng với lãi năm phẩy hai phần trăm, hôm qua cô nhận khoảng một trăm sáu mươi ba phẩy ba triệu. "
           "Chiếc nhẫn thì tiệm mua lại một trăm ba mươi phẩy năm triệu. Hai lựa chọn chênh nhau khoảng ba mươi hai phẩy tám triệu.")),
 D3('vp', ('huy', 'chitay', 'smile'), (LAN, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA CÔ LAN', ('BÁN HÔM NAY: MẤT 24,7 TRIỆU', 'KÉM SỔ TIẾT KIỆM 32,8 TRIỆU'),
    ("Vậy em trả lời thẳng hai câu của cô Lan. Một, nếu bán hôm nay, cô mất hai mươi bốn phẩy bảy triệu, trong đó ba triệu mất ngay từ hôm mua. "
     "Hai, so với gửi tiết kiệm cùng ngày, cô kém khoảng ba mươi hai phẩy tám triệu. "
     "Còn tháng Một, cô từng có gần hai mươi lăm triệu tiền lời, nhưng chỉ trên giấy. Em không biết giá vàng sắp tới đi đâu, và cũng không ai biết chắc.")),
 # ---------------- CHƯƠNG 4 ----------------
 dict(k='cards', ch='Chương 4 – Ba con đường cho chiếc nhẫn', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO MỘT LƯỢNG NHẪN'), cols=CC, moc=True,
      cards=[('GIỮ NGUYÊN', 'Chưa bán thì chưa chốt lỗ', 'Giá có thể lên, có thể xuống'), ('BÁN, GỬI TIẾT KIỆM', 'Chốt mất 24,7 triệu', 'Lãi đều theo kỳ hạn'), ('CHIA ĐÔI', 'Giữ một nửa, bán một nửa', 'Được, mất cũng chia đôi')],
      say=("Cô Lan có ba con đường, em không chọn thay cô. Một, giữ nguyên chiếc nhẫn: chưa bán thì chưa chốt lỗ, nhưng giá sau này có thể lên, cũng có thể xuống. "
           "Hai, bán, rồi gửi tiết kiệm: chốt mất hai mươi bốn phẩy bảy triệu, đổi lại tiền lãi đều theo kỳ hạn. "
           "Ba, chia đôi: giữ một nửa, bán một nửa, cái được và cái mất cũng chia đôi theo.")),
 dict(k='chat', cap=('"CHỊ GHI BA DÒNG', 'TRƯỚC KHI QUYẾT"'), cols=CC, moc=True, chat=dict(ten='Cô Hằng – hàng bún', tv='Đang hoạt động', gio='15:20', mau=G_, msgs=[
        ('me', 'Tôi ghi ba dòng: hóa đơn, tin tháng Một, sổ thằng Đức'),
        ('Cô Hằng – hàng bún', 'Thế bà bán hay giữ?'),
        ('me', 'Chưa quyết, ngủ một đêm đã')]),
      say=("Chiều Chủ nhật, Đức đưa mẹ về quê. Trên xe, cô Lan nhắn cô Hằng rằng cô đã ghi ba dòng: hóa đơn, tin tháng Một, sổ thằng Đức. "
           "Cô Hằng hỏi bán hay giữ. Cô Lan nhắn lại: chưa quyết, ngủ một đêm đã.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'VÀNG NHÀ MÌNH ĐANG Ở ĐÂU?'), cols=CC, moc=True,
      items=[('A. Hơn cả số đã trả lẫn tiền gửi', G_), ('B. Cao hơn đã trả, thua lãi sổ', V_), ('C. Thấp hơn số tiền đã trả', R_)],
      say=("Phép thử cho nhà mình. Anh chị lấy hóa đơn mua vàng, gọi hỏi giá tiệm mua lại hôm nay, rồi so với số tiền đã trả cộng phần lãi nếu hồi ấy gửi tiết kiệm. "
           "A, giá mua lại cao hơn cả hai. B, cao hơn số đã trả, nhưng thua tiền gửi. C, thấp hơn số đã trả. "
           "Mốc này em tự đặt để soi, không phải lời khuyên mua hay bán.")),
 dict(k='giay', cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KHI QUYẾT'), cols=CC, moc=True, giay=dict(
        tieu_de='3 ĐIỀU NÊN THEO DÕI', so='Ghi chú của Đức · 20/12/2026', dau='GHI NHỚ', dieu=[
        ('Chênh mua vào, bán ra của tiệm', 'HÔM NAY 4 TRIỆU/LƯỢNG'), ('Giá vàng thế giới', 'ĐÓNG CỬA CUỐI TUẦN'), ('Lãi 12 tháng tại quầy', 'ĐÚNG NGÀY ĐỊNH GỬI')]),
      say=("Ba điều nên theo dõi. Một, khoảng chênh giữa giá mua vào và bán ra của tiệm, hôm nay là bốn triệu mỗi lượng. "
           "Hai, giá vàng thế giới đóng cửa cuối tuần. Ba, lãi mười hai tháng tại quầy đúng ngày anh chị định gửi.")),
 D3('pk', (LAN, 'noi', 'relief'), (DUC, 'noi', 'smile'), 'KẾT · NHÀ CÔ LAN', ('CHIẾC NHẪN CÒN ĐÓ', 'GIỜ CÔ BIẾT NÓ ĐÁNG BAO NHIÊU'),
    ("Tối Chủ nhật, cô Lan cất chiếc nhẫn vào hộp, kẹp tờ hóa đơn và tờ giấy ghi ba dòng vào cùng. "
     "Cô bảo Đức: vàng thì mẹ chưa biết, nhưng giờ mẹ biết nó đáng bao nhiêu. Đức cười, chụp lại tờ giấy."), ch='Kết'),
 dict(k='noti', cap=('TIN NHẮN CUỐI', 'TRONG NHÓM GIA ĐÌNH'), cols=CC, moc=True, noti=dict(gio='21:05', ngay='Chủ nhật 20/12', items=[
        ('Tin nhắn', 'Nhóm gia đình · Đức', 'Ai định mua vàng: hỏi giá tiệm mua lại trước, giữ hóa đơn', G_),
        ('Tin nhắn', 'Nhóm gia đình · Mẹ', 'Mẹ chưa quyết, nhưng mẹ biết nhẫn đáng bao nhiêu rồi', V_)]),
      say=("Tin nhắn cuối ngày Chủ nhật trong nhóm gia đình. Đức viết: ai định mua vàng thì hỏi giá tiệm mua lại trước, và giữ hóa đơn. "
           "Cô Lan viết: mẹ chưa quyết, nhưng biết nhẫn đáng bao nhiêu rồi.")),
 dict(k='end', cap=('A, B HAY C?', 'VÀNG NHÀ MÌNH ĐANG Ở ĐÂU'), cols=CC,
      say=("Vàng nhà anh chị, nếu tiệm mua lại hôm nay, đang ở đâu? "
           "A, hơn cả tiền gửi. B, hơn số đã trả nhưng thua tiền gửi. Hay C, thấp hơn số đã trả? Nhà nào ở C, anh chị sẽ giữ, bán, hay chia đôi?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Giá Vàng Nhẫn: Mua 155,2 Triệu, Một Năm Sau Bán Được 130,5?'
MT = ("Giá vàng nhẫn 9999: ai mua một lượng đúng sáng 19/12/2025 giá 155,2 triệu đồng, thì ngày 19/12/2026 tiệm cùng thương hiệu chỉ mua lại 130,5 triệu. Vàng thế giới \"mất 30% từ đỉnh\" – nhưng người mua cách đây một năm mất bao nhiêu, "
      "và nếu cùng số tiền ấy gửi tiết kiệm 12 tháng thì hơn kém bao nhiêu? Cô Lan, 52 tuổi, bán xôi ở Nam Định cũ (nay thuộc tỉnh Ninh Bình), cùng con trai Đức, kỹ sư ở Hà Nội, ghép ba chi tiết: tờ hóa đơn, tin nhắn tháng 1 và cuốn sổ tiết kiệm. "
      "Một lần trước (năm 2013) và một phép thử 5 phút. Video không dự báo giá vàng, không gợi ý mua hay bán; một lượng nhẫn mua sáng 19/12/2025 và sổ 100 triệu mở cùng ngày là ví dụ giả định. "
      "Giá trong nước dùng một thương hiệu suốt phim: nhẫn tròn trơn 999.9 Bảo Tín Minh Châu (BTMC).\n\n"
      "Nguồn số liệu:\n"
      "• Người Quan Sát 19/12/2025 (10:28): BTMC nhẫn trơn mua vào 152,2 – bán ra 155,2 triệu đồng/lượng. Báo Lâm Đồng 19/12/2025 (04:09): BTMC nhẫn 152,2 – 155,2\n"
      "• CafeF 19/12/2026 (16:17): BTMC vàng nhẫn mua vào 130,5 – bán ra 134,5 triệu đồng/lượng, giữ nguyên sáng (11h) và chiều (16h) 19/12/2026\n"
      "• Kenh14 (theo VTC News) 19/12/2026: 9h15 ngày 19/12/2026 BTMC nhẫn tròn trơn 999.9 mua vào 13,05 – bán ra 13,45 triệu đồng/chỉ\n"
      "• Thời báo Tài chính Việt Nam 29/1/2026 (07:38): rạng sáng 29/1/2026 BTMC nâng giá vàng nhẫn lên 180 (mua vào) – 183 (bán ra) triệu đồng/lượng\n"
      "• Báo Nghệ An 17/12/2025: kỳ hạn 12 tháng tại quầy của ba ngân hàng quốc doanh nâng lên 5,2%/năm\n"
      "• Lần trước – VnEconomy 25/12/2013: tới 25/12/2013 vàng SJC giảm 11,6 triệu đồng/lượng (khoảng 25%) trong năm; vàng thế giới giảm 28% (1.676,2 → 1.205,3 USD/oz); kỷ lục trước đó hơn 1.920 USD/oz tháng 9/2011\n"
      "• Địa giới: Báo Đầu tư 30/6/2025 – tỉnh Ninh Bình mới gồm Hà Nam, Nam Định, Ninh Bình; CafeF 14/12/2026 – Ninh Bình vẫn là tỉnh\n"
      "• Giá vàng thế giới và biểu đồ: giá đóng cửa ngày hợp đồng tương lai vàng, dữ liệu chungkhoanhuynguyen.com: 19/12/2025 = 4.387,3 USD/ounce; 18/12/2026 = 3.677,9; đóng cửa cao nhất 5.318,4 ngày 29/1/2026. Nến tuần dựng từ giá đóng cửa ngày\n"
      "• Em tự tính: 155,2 − 130,5 = 24,7 triệu/lượng (≈16%), mỗi chỉ ≈ 2,47 triệu; chênh mua–bán 155,2 − 152,2 = 3 triệu (2025), 134,5 − 130,5 = 4 triệu (2026); "
      "gửi 12 tháng: 155,2 × (1 + 5,2%) ≈ 163,3 triệu, hơn nhẫn 163,3 − 130,5 ≈ 32,8 triệu; sổ 100 triệu → 105,2 triệu; lời trên giấy rạng sáng 29/1/2026: 180 − 155,2 = 24,8 triệu; "
      "vàng thế giới 3.677,9 ÷ 4.387,3 − 1 ≈ −16,2% (một năm), 3.677,9 ÷ 5.318,4 − 1 ≈ −30,8% (từ đỉnh đóng cửa); nhẫn bán ra 155,2 → 134,5 ≈ −13,3%. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Giá vàng trong nước, thế giới cập nhật hằng ngày: https://chungkhoanhuynguyen.com/gia-vang-sjc-hom-nay.html\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-21', gio_goi_y='12:00', gio='12:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Số trên tiêu đề là giá 19/12/2025 và 19/12/2026; nếu lùi ngày đăng quá 22/12 thì kiểm lại giá nhẫn BTMC hiện hành',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá vàng nhẫn', 'giá vàng nhẫn 9999', 'giá vàng hôm nay', 'vàng nhẫn tròn trơn', 'giá vàng nhẫn 1 năm', 'mua vàng hay gửi tiết kiệm', 'chênh lệch mua bán vàng', 'giá vàng thế giới', 'lãi suất tiết kiệm 12 tháng', 'chứng khoán Huy Nguyễn'],
    bia_hook=['GIỮ NHẪN 1 NĂM', 'HƠN TIẾT KIỆM?'], badge='MUA SÁNG 19/12/2025', bia_anh=HN,
    bia_hook_b=['MUA 155,2', 'BÁN LẠI 130,5?'], badge_b='BÁN LẠI 19/12/2026',
    bia_hook_c=['ĐỈNH THÁNG 1', 'LỜI THẬT???'], badge_c='TIN NHẮN THÁNG 1/2026',
    reel_hook='MUA NHẪN 155,2 TRIỆU|MỘT NĂM SAU BÁN ĐƯỢC MẤY???',
    fb_post=("Giá vàng nhẫn: ai mua một lượng nhẫn tròn trơn sáng 19/12/2025 giá 155,2 triệu, ngày 19/12/2026 tiệm cùng thương hiệu mua lại 130,5 triệu (Người Quan Sát, CafeF).\n"
             "👉 Vàng thế giới \"mất 30% từ đỉnh\" – nhưng người mua cách đây đúng một năm mất bao nhiêu?\n👉 Cùng số tiền, gửi tiết kiệm 12 tháng thì hơn kém thế nào?\n"
             "Vàng nhà anh chị đang ở A, B hay C?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: GIÁ VÀNG NHẪN MUA 155,2 BÁN 130,5 (NV1 20/12/2026). %d cảnh 3D + 2 nến tuần vàng có chú thích.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'VANGW': GW[::-1]}, open(LO + '/px_tuan.json', 'w'), ensure_ascii=False)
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
    print('nến', N1, G1[0][0], G1[-1], '| đỉnh', PK, '| TG', TG1, TG2)
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
