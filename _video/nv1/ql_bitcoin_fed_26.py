# -*- coding: utf-8 -*-
# NV1 21/12/2026 – VIDEO DÀI kênh chính "Bitcoin: 200 triệu mua tháng 1/2026 còn bao nhiêu?" (KEY CH2512BT, lô 20261221_0401, đăng thứ Sáu 25/12/2026 07:00)
# Nguồn (đã mở trang gốc 21/12/2026; KIỂM NĂM từng bài):
#  - Giá Bitcoin: data/hh_ohlc.json 'btc' (giá ngày, USD, 19/12/2025–19/12/2026): đóng cửa 14/1/2026 = 96.929,33 (đóng cửa cao nhất cả chuỗi, tức cả năm 2026);
#    1/12 = 59.621,6; 5/12 = 43.018,3 (đóng cửa thấp nhất chuỗi); 9/12 = 50.420,1; 19/12 = 46.845,40 (thứ Bảy, phiên cuối có dữ liệu). Nến tuần gộp từ giá ngày như lib.weekly.
#    Tỷ giá: data/hh_ohlc.json 'usdvnd' (tỷ giá USD/VND quốc tế, KHÔNG phải giá mua đô số trên sàn): 14/1/2026 = 26.250; 19/12/2026 = 26.045.
#  - VnEconomy 7/10/2026 09:34 "Bitcoin chỉ giảm 32% một năm sau kỷ lục 126.000 USD": Bitcoin lập đỉnh ngày 6/10/2025, "trên 126.000 USD" (giá trong phiên).
#  - VnExpress 10/12/2026 02:06 "Fed tăng lãi suất": Fed (họp 2 ngày, công bố 9/12) tăng thêm 0,25 điểm lên 4–4,25%, lần tăng thứ 2 năm nay, lần trước tháng 9.
#  - Báo Pháp luật (doanhnhan.baophapluat.vn) 10/12/2026 14:06: FOMC cho thấy khả năng tăng "ít nhất 2 lần trong năm 2027".
#  - CafeF 5/12/2026 10:18 "Sốc với giá Bitcoin: Có lúc thủng 43.000 USD": giảm hơn 15% trong 24 giờ; nguyên nhân bài nêu: lo ngại AI/máy tính lượng tử bẻ khóa mật mã
#    (sau thông báo chung của các cơ quan an ninh mạng Mỹ 2/12), chứng khoán công nghệ Mỹ giảm; "chưa có bằng chứng công khai" bảo mật Bitcoin bị phá. Bài KHÔNG nhắc Fed.
#  - Lần trước: VTC News 22/11/2022 22:32: đỉnh 68.789 USD ngày 10/11/2021; ngày 22/11/2022 xuống 15.480 USD, thấp nhất 2 năm, mất 77% so với đỉnh; FTX nộp đơn phá sản 11/11.
#    Nhân Dân 18/12/2022: 8/11 FTX báo không còn xử lý được yêu cầu rút tiền; khoảng 6 tỷ USD rời sàn trong 72 giờ; 7/2021 FTX là sàn lớn thứ ba theo khối lượng.
#    Nhân Dân 3/11/2022: ngày 2/11/2022 Fed tăng lãi lên 3,75–4%, lần tăng thứ sáu kể từ tháng 3.
#  - Pháp lý: Báo Đầu tư 14/6/2025: Quốc hội thông qua Luật Công nghiệp công nghệ số sáng 14/6/2025 (441/445 đại biểu), định nghĩa tài sản số, tài sản mã hóa;
#    LuatVietnam 21/7/2025: Luật 71/2025/QH15 có hiệu lực từ 1/1/2026. Thời báo Tài chính VN (bài NQ 05): Nghị quyết 05/2025/NQ-CP hiệu lực 9/9/2025, thí điểm 5 năm;
#    chào bán, giao dịch, thanh toán bằng đồng Việt Nam; sau 6 tháng kể từ khi tổ chức đầu tiên được cấp phép, giao dịch qua sàn không được cấp phép bị xử lý.
#    VietnamFinance 12/11/2026 09:30: vốn tối thiểu 10.000 tỷ; 5 DN được chấp thuận về nguyên tắc; NĐ 284/2026/NĐ-CP (hiệu lực 1/9/2026) phạt cá nhân 30–50 triệu nếu mua bán
#    không qua tổ chức được cấp phép, "chỉ áp dụng khi đã có sàn được cấp phép" (Phó trưởng Ban Quản lý thị trường giao dịch TSMH, UBCKNN). Báo Pháp luật 18/7/2026: mức 30–50 triệu, 180–200 triệu với tổ chức cung cấp/quảng cáo không phép.
#    Dân Việt 20/12/2026 11:27: tính đến 17/12 "chưa có thông báo công khai về việc cấp giấy phép hoạt động chính thức cho bất kỳ sàn giao dịch tài sản mã hóa nào"; 5 DN chỉ chấp thuận nguyên tắc.
#  - Lừa đảo: Báo Đại biểu Nhân dân 18/9/2026: Phó Cục trưởng Cục CSĐT tội phạm về tham nhũng, kinh tế, buôn lậu (Bộ Công an): phổ biến lợi dụng đầu tư TSMH để lừa đảo;
#    thủ đoạn: dự án/sàn giả hứa lợi nhuận cao, "chuyên gia", tài khoản chim mồi, ảnh giao dịch thành công, đòi OTP/cụm từ khôi phục ví.
# Em tự tính: 200 tr ÷ 26.250 = 7.619 USD; ÷ 96.929,33 = 0,0786 BTC (gần 8% một đồng); × 46.845,40 = 3.682 USD; × 26.045 = 95,9 tr => còn khoảng 96 tr, hụt khoảng 104 tr (52%), chưa tính phí/chênh lệch;
#   giá: 46.845,4/96.929,3 − 1 = −51,7% ("gần 52%"); tuần 30/11: đóng cửa tuần 46.409 so tuần trước 59.959 = −22,6%; hụt 104 tr ÷ lương giả định 30 tr/tháng = 3,5 tháng.
#   Phép thử A/B/C (tỷ trọng tiền tích lũy ở tài sản rủi ro 10% / 30%) là mốc tự đặt; nhà anh Lâm 200/500 tr = 40% (giả định tích lũy 500 tr, khác mốc).
# Anh Lâm (28, lập trình viên TP.HCM), vợ chị Thảo (dược sĩ), anh Khoa (đồng nghiệp) là nhân vật hư cấu; lệnh mua 14/1/2026, lương 30 tr, tích lũy 500 tr là giả định. Mốc truyện 21–24/12/2026.
import os, sys, json, datetime
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261221_0401'
KEY = 'CH2512BT'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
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

# ---- giá Bitcoin từ data/hh_ohlc.json, nến tuần (thứ Hai) gộp từ giá ngày ----
_H = json.load(open(CW + '/data/hh_ohlc.json'))
_B = _H['btc']; BD = {r['time']: r['close'] for r in _B}
_U = {r['time']: r['close'] for r in _H['usdvnd']}
assert _B[-1]['time'] == '2026-12-19' and round(BD['2026-12-19'], 1) == 46845.4, _B[-1]
assert round(BD['2026-01-14'], 1) == 96929.3 and max(_B, key=lambda r: r['close'])['time'] == '2026-01-14'
assert round(BD['2026-12-05'], 1) == 43018.3 and round(BD['2026-12-09'], 1) == 50420.1 and round(BD['2026-12-01'], 1) == 59621.6
assert _U['2026-01-14'] == 26250 and _U['2026-12-19'] == 26045
_W = {}
for r in _B:
    d = datetime.date.fromisoformat(r['time']); mon = (d - datetime.timedelta(days=d.weekday())).isoformat()
    if mon not in _W: _W[mon] = [mon, r['open'], r['high'], r['low'], r['close'], r['volume']]
    else: w = _W[mon]; w[2] = max(w[2], r['high']); w[3] = min(w[3], r['low']); w[4] = r['close']; w[5] += r['volume']
WK = [[w[0]] + [round(x, 1) for x in w[1:5]] + [w[5]] for w in sorted(_W.values())]   # cũ -> mới
def _i(d, L): return [r[0] for r in L].index(d)
N1 = len(WK)                                # cả chuỗi: tuần 15/12/2025 – tuần 14/12/2026
N2 = 12; W2 = WK[-N2:]                      # 12 tuần gần nhất: 28/9 – 14/12/2026
assert W2[0][0] == '2026-09-28'
TIEN = 200e6; USD0 = TIEN / _U['2026-01-14']; BTC = USD0 / BD['2026-01-14']; CON = BTC * BD['2026-12-19'] * _U['2026-12-19']
assert round(CON / 1e6) == 96 and round((TIEN - CON) / 1e6) == 104
CH1 = dict(sym='BTCW', tf='W', weeks=N2, end_off=0, circles=[
    [_i('2026-11-30', W2), 59621.6, 'Đóng cửa 1/12/26: 59.622', 0.6],
    [_i('2026-12-07', W2), 50420.1, 'Đóng cửa 9/12/26 (Fed): 50.420', 1.6],
    [N2 - 1, 46845.4, 'Đóng cửa 19/12/26: 46.845', 2.6]])
CH2 = dict(sym='BTCW', tf='W', weeks=N1, end_off=0, circles=[[_i('2026-01-12', WK), 96929.3, 'Đóng cửa 14/1/26: 96.929', 0.6]])
CH2B = dict(CH2, circles=[[_i('2026-01-12', WK), 96929.3, 'Đóng cửa 14/1/26: 96.929', 0.3], [N1 - 1, 46845.4, 'Đóng cửa 19/12/26: 46.845', 0.9]])

LAM = 'lam'; THAO = 'trang'; KHOA = 'hung'
S = [
 dict(k='noti', ch='Mở đầu', cap=('TIN NHẮN TRONG MÁY CHỒNG', '"NẠP THÊM, CAM KẾT HOÀN VỐN"'), cols=CR, noti=dict(gio='21:40', ngay='Thứ Hai 21/12', items=[
        ('Tin nhắn', 'Nhóm kín "Gỡ lỗ cùng chuyên gia"', 'Sàn mới đã có giấy phép Việt Nam. Nạp thêm, cam kết hoàn vốn', R_),
        ('Ghi chú', 'Lâm', 'Đừng để vợ biết', V_)]),
      say=("Nhà anh chị có ai đang để tiền trên một sàn tiền số nước ngoài không? "
           "Tối thứ Hai ở Thành phố Hồ Chí Minh, chị Thảo, dược sĩ, cầm nhầm điện thoại của chồng. "
           "Màn hình hiện tin nhóm kín: sàn mới đã có giấy phép Việt Nam, nạp thêm, cam kết hoàn vốn.")),
 D3('pk', (LAM, 'noi', 'worried'), (THAO, 'dienthoai', 'worried'), 'TỐI THỨ HAI · NHÀ ANH LÂM', ('"ANH MUA SAU ĐỈNH MÀ,', 'LỖ BAO NHIÊU ĐÂU EM"'),
    ("Anh Lâm, hai mươi tám tuổi, lập trình viên, kể. Hồi tháng Một, anh lấy hai trăm triệu tiền để dành đặt cọc nhà, mua Bitcoin trên một sàn nước ngoài. Bitcoin là một loại tiền số, chỉ có trên mạng, không ngân hàng trung ương nào phát hành hay bảo đảm. "
     "Anh vẫn lưu ảnh chụp lệnh mua làm kỷ niệm. Anh bảo: anh mua sau đỉnh mà, lỗ bao nhiêu đâu em. "
     "Thảo hỏi ba câu: còn bao nhiêu tiền thật, có phạm luật không, và có nên nạp thêm như nhóm kia bảo?")),
 dict(k='bignum', short=True, anh=HCM, cap=('ĐỈNH 6/10/2025: TRÊN 126.000', 'ĐÓNG CỬA 19/12/2026: 46.845'), cols=CR,
      value=46845, fmt='{:,.0f}', unit=' USD', top='BITCOIN · GIÁ ĐÓNG CỬA NGÀY 19/12/2026',
      sub='Đỉnh trong phiên 6/10/2025 trên 126.000 USD (VnEconomy 7/10/2026) · Giá đóng cửa: dữ liệu giá thế giới', col=R_,
      say=("Và đây là cú lật. Đầu tháng Mười năm ngoái, giá trong phiên của Bitcoin có lúc vượt một trăm hai mươi sáu nghìn đô. "
           "Thứ Bảy vừa rồi, giá đóng cửa, tức giá chốt cuối ngày, chỉ còn hơn bốn mươi sáu nghìn tám trăm đô. "
           "Nhưng điều đáng lo nhất trong máy anh Lâm chưa phải giá. Cuối phim có phép thử năm phút cho tiền tích lũy nhà anh chị.")),
 dict(k='checklist', anh=HCM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Ảnh chụp lệnh mua cũ', V_), ('2. Tin nhóm kín hứa hoàn vốn', V_), ('3. Tin nhóm đồng nghiệp của Thảo', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, ảnh chụp lệnh mua anh Lâm còn lưu. "
           "Hai, tin nhắn nhóm kín hứa hoàn vốn. "
           "Ba, một tin Thảo đọc trong nhóm đồng nghiệp: giờ ai chơi tiền số là bị phạt tới năm mươi triệu.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Fed tăng lãi, tiền rẻ cạn', cap=('NGÀY 9/12: FED TĂNG LÃI', 'LÊN 4% ĐẾN 4,25%'), cols=CR, moc=True, giay=dict(
        tieu_de='FED TĂNG LÃI LẦN THỨ HAI NĂM 2026', so='VnExpress 10/12/2026 · Báo Pháp luật 10/12/2026', dau='TIN THẬT', dieu=[
        ('Ngày công bố, giờ Mỹ', '9/12/2026'), ('Lãi điều hành mới', '4% ĐẾN 4,25%'), ('Lần tăng trước', 'THÁNG 9/2026'), ('Dự kiến năm 2027', 'ÍT NHẤT 2 LẦN TĂNG')]),
      say=("Fed là ngân hàng trung ương Mỹ. Ngày chín tháng Mười Hai, Fed tăng lãi lần thứ hai trong năm, đưa lãi điều hành, tức mức lãi Fed dùng để kéo lãi vay cả nước Mỹ, lên quanh bốn phần trăm. "
           "Theo báo Pháp luật, Fed còn tính tăng ít nhất hai lần nữa trong năm hai nghìn không trăm hai mươi bảy.")),
 dict(k='giay', cap=('"TIỀN RẺ CẠN"', 'NGHĨA LÀ GÌ?'), cols=CC, moc=True, giay=dict(
        tieu_de='KHI LÃI ĐÔ LA CAO LÊN', so='Giải nghĩa chung, không phải dự báo', dau='GIẢI NGHĨA', dieu=[
        ('Gửi đô la', 'ĐƯỢC TRẢ LÃI CAO HƠN'), ('Vay đô la để đầu cơ', 'ĐẮT HƠN TRƯỚC'), ('Tài sản rủi ro', 'GIÁ DỄ CHAO MẠNH')]),
      say=("Tiền rẻ cạn nghĩa là lãi đô la cao lên: gửi tiền an toàn được trả nhiều hơn, vay để mua tài sản rủi ro thì đắt hơn. "
           "Bitcoin là tài sản như thế, không trả lãi.")),
 dict(k='hook', label='Bitcoin USD – nến tuần, 12 tuần gần nhất', cap=('ĐÓNG CỬA 1/12: 59.622', 'ĐÓNG CỬA 19/12: 46.845'), cols=CR, moc=True, chart=CH1,
      say=("Biểu đồ Bitcoin, mỗi cây nến là một tuần. Ngày một tháng Mười Hai, giá đóng cửa còn gần sáu mươi nghìn đô; ngày mười chín, hơn bốn mươi sáu nghìn tám trăm.")),
 dict(k='noti', cap=('CÚ RƠI ĐẦU THÁNG 12', 'BÁO NÊU LÝ DO KHÁC FED'), cols=CC, moc=True, noti=dict(gio='10:18', ngay='Thứ Bảy 5/12', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 5/12/2026', 'Bitcoin có lúc thủng 43.000 USD, giảm hơn 15% trong 24 giờ', R_),
        ('Tin tức', 'Tóm tắt theo CafeF · 5/12/2026', 'Lo ngại máy tính lượng tử, AI bẻ khóa mật mã; chưa có bằng chứng', V_)]),
      say=("Riêng tuần đầu tháng Mười Hai, giá đóng cửa tuần mất gần hai mươi ba phần trăm, em tự tính. Nhưng cú rơi ấy xảy ra trước khi Fed họp. CafeF viết lý do là nỗi lo máy tính lượng tử có thể bẻ khóa mật mã bảo vệ Bitcoin, dù chưa có bằng chứng. "
           "Em không đổ hết cho Fed.")),
 D3('cf', (KHOA, 'noi', 'smile'), (LAM, 'dienthoai', 'worried'), 'TRƯA THỨ BA · QUÁN CÀ PHÊ VỈA HÈ', ('"NẠP THÊM ĐI ÔNG,', 'SÀN MỚI CÓ PHÉP RỒI"'),
    ("Trưa thứ Ba, ở quán vỉa hè gần công ty, anh Khoa, đồng nghiệp cùng nhóm kín, rủ anh Lâm nạp thêm. "
     "Khoa bảo sàn mới có giấy phép Việt Nam rồi, lỗ bao nhiêu hoàn bấy nhiêu, rồi chìa ảnh tài khoản lãi to của một người trong nhóm. "
     "Anh Lâm hỏi ai cấp. Khoa gãi đầu.")),
 dict(k='chat', cap=('"GIẤY PHÉP Ở ĐÂU,', 'ANH CHỤP EM XEM"'), cols=CC, moc=True, chat=dict(ten='Thảo', tv='Đang hoạt động', gio='12:15', mau=G_, msgs=[
        ('Thảo', 'Anh chưa nạp gì thêm nhé, tối nay tính'),
        ('me', 'Khoa bảo sàn có giấy phép rồi'),
        ('Thảo', 'Giấy phép ở đâu, anh chụp em xem')]),
      say=("Đúng lúc ấy, Thảo nhắn: anh chưa nạp gì thêm nhé. Anh Lâm đáp: Khoa bảo sàn có giấy phép rồi. Thảo hỏi: giấy phép ở đâu, anh chụp em xem.")),
 D3('nh', (THAO, 'noi', 'worried'), (LAM, 'noi', 'worried'), 'SÁNG THỨ TƯ · QUẦY GIAO DỊCH', ('"NGÂN HÀNG KHÔNG BAO GIỜ', 'HỎI MÃ OTP CỦA ANH CHỊ"'),
    ("Sáng thứ Tư, sổ tiết kiệm của Thảo đến hạn. Anh Lâm hỏi cô nhân viên: chuyển tiền cho người lạ để mua đô số có sao không? Đô số là đồng đô trên mạng, neo theo đô la Mỹ. "
     "Cô bảo ngân hàng không tư vấn tiền số, chỉ dặn: ai xin mã OTP hay cụm từ khôi phục ví, dù xưng là ai, cũng đừng đưa."), nv=True),
 D3('nh', (THAO, 'noi', 'worried'), (LAM, 'noi', 'worried'), 'SÁNG THỨ TƯ · QUẦY GIAO DỊCH', ('"SỔ NÀY EM TÁI TỤC,', 'CHƯA ĐỘNG VÀO"'),
    ("Mã OTP là mã một lần để xác nhận giao dịch. Cụm từ khôi phục ví là dãy chữ mở được ví, ai có là lấy được tiền. Thảo tái tục sổ. "
     "Ra cửa, chị bảo chồng: mai hai vợ chồng đi hỏi người hiểu chuyện."), nguoc=True, nv=True),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Lần trước: năm 2022', cap=('11/2021: 68.789 USD', '22/11/2022: 15.480 USD'), cols=CR, moc=True, giay=dict(
        tieu_de='BITCOIN TỪ ĐỈNH 2021 VỀ ĐÁY 2022', so='VTC News 22/11/2022', dau='LẦN TRƯỚC', dieu=[
        ('Đỉnh ngày 10/11/2021', '68.789 USD'), ('Ngày 22/11/2022, thấp nhất 2 năm', '15.480 USD'), ('Mất so với đỉnh', '77%')]),
      say=("Lần trước là năm hai nghìn không trăm hai mươi hai. Theo VTC News, Bitcoin lập đỉnh gần sáu mươi chín nghìn đô vào tháng Mười Một năm hai nghìn không trăm hai mươi mốt. "
           "Đúng một năm sau, có lúc chỉ còn khoảng mười lăm nghìn rưỡi, mất bảy mươi bảy phần trăm so với đỉnh.")),
 dict(k='giay', cap=('SÀN FTX NGỪNG CHO RÚT TIỀN', 'BA NGÀY SAU PHÁ SẢN'), cols=CR, moc=True, giay=dict(
        tieu_de='THÁNG 11/2022', so='Nhân Dân 18/12/2022 · Nhân Dân 3/11/2022 · VTC News 22/11/2022', dau='LẦN TRƯỚC', dieu=[
        ('Fed, ngày 2/11/2022', 'LÃI LÊN 3,75% ĐẾN 4%'), ('Sàn FTX, ngày 8/11/2022', 'NGỪNG XỬ LÝ LỆNH RÚT'), ('Sàn FTX, ngày 11/11/2022', 'NỘP ĐƠN PHÁ SẢN')]),
      say=("Tháng ấy, Fed vừa nâng lãi lên quanh bốn phần trăm. Rồi sàn FTX, từng lớn thứ ba thế giới theo khối lượng giao dịch, báo không xử lý được lệnh rút tiền. Ba ngày sau, sàn phá sản. "
           "Theo báo Nhân Dân, khoảng sáu tỷ đô rời sàn trong bảy mươi hai giờ. Tiền để trên sàn là sàn giữ hộ.")),
 dict(k='checklist', anh=HCM, cap=('SO VỚI NĂM 2022', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: Fed đang tăng lãi', V_), ('Giống: giá rơi quá nửa từ đỉnh', V_), ('Khác: VN có luật từ 1/1/2026', G_), ('Khác: 2022 sàn sụp, nay sợ bẻ mã', R_)],
      say=("Hai điểm giống. Cả hai lần Fed đều đang tăng lãi, và giá đều rơi quá nửa từ đỉnh. "
           "Hai điểm khác. Năm ấy Việt Nam chưa có luật nào gọi tên tài sản mã hóa; nay Luật Công nghiệp công nghệ số đã có hiệu lực từ đầu năm hai nghìn không trăm hai mươi sáu. "
           "Và năm ấy cú rơi gắn với một sàn sụp đổ, còn cú rơi mạnh nhất tháng này, theo CafeF, gắn với nỗi lo bẻ khóa mật mã.")),
 D3('pk', (LAM, 'noi', 'worried'), (THAO, 'noi', 'worried'), 'TỐI THỨ TƯ · NHÀ ANH LÂM', ('"MAI MÌNH MANG', 'CẢ BA THỨ ĐI HỎI"'),
    ("Tối thứ Tư, Thảo bày ra bàn ba thứ ấy. "
     "Anh Lâm vẫn tin anh mua sau đỉnh nên chẳng mất mấy. Thảo hẹn sáng mai qua văn phòng em.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (THAO, 'noi', 'worried'), 'SÁNG THỨ NĂM · VĂN PHÒNG', ('"CÒN BAO NHIÊU, CÓ PHẠM LUẬT', 'VÀ CÓ NÊN NẠP THÊM?"'),
    ("Sáng thứ Năm, hai vợ chồng đến văn phòng em với ba câu hỏi của Thảo. "
     "Em không khuyên mua hay bán, nên em bảo anh chị ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (LAM, 'noi', 'worried'), 'CHI TIẾT 1 · ẢNH CHỤP LỆNH MUA', ('CHI TIẾT 1: NGÀY MUA 14/1/2026', 'ĐÓNG CỬA CAO NHẤT NĂM 2026'),
    ("Chi tiết một, ảnh chụp lệnh mua: thứ Tư, mười bốn tháng Một năm nay. Anh Lâm đúng là mua sau đỉnh năm ngoái. "
     "Nhưng ngày ấy, Bitcoin đóng cửa gần chín mươi bảy nghìn đô, mức đóng cửa cao nhất của cả năm hai nghìn không trăm hai mươi sáu."), nguoc=True),
 dict(k='hook', label='Bitcoin USD – nến tuần, 12/2025 đến 12/2026', cap=('ĐÓNG CỬA 14/1/2026: 96.929', 'CAO NHẤT CẢ NĂM 2026'), cols=CR, moc=True, chart=CH2,
      say=("Đây là cả năm, mỗi cây nến một tuần. Vòng tròn là ngày anh Lâm bấm mua, đúng đỉnh của năm nay.")),
 dict(k='hook', label='Bitcoin USD – nến tuần, 12/2025 đến 12/2026', cap=('ĐÓNG CỬA 19/12/2026: 46.845', 'MẤT GẦN 52% TỪ NGÀY MUA'), cols=CR, moc=True, chart=CH2B,
      say=("Vòng thứ hai là thứ Bảy vừa rồi. Em tự tính, giá mất gần năm mươi hai phần trăm so với ngày anh mua.")),
 dict(k='giay', cap=('200 TRIỆU NGÀY 14/1', 'CÒN KHOẢNG 96 TRIỆU NGÀY 19/12'), cols=CR, moc=True, giay=dict(
        tieu_de='HAI TRĂM TRIỆU CỦA ANH LÂM (EM TỰ TÍNH)', so='Giá đóng cửa 14/1 và 19/12/2026 · tỷ giá 26.250 và 26.045 · chưa tính phí, chênh lệch', dau='EM TÍNH', dieu=[
        ('Đổi ra đô ngày 14/1', 'KHOẢNG 7.619 USD'), ('Số Bitcoin mua được', 'GẦN 8% MỘT ĐỒNG'), ('Quy ra đồng ngày 19/12', 'KHOẢNG 96 TRIỆU')]),
      say=("Em tự tính. Theo giá đóng cửa thứ Bảy, hai trăm triệu ấy quy lại ra tiền đồng còn khoảng chín mươi sáu triệu, chưa tính phí. "
           "Điều này nghĩa là gì với túi tiền anh chị? Hụt hơn một trăm triệu, bằng khoảng ba tháng rưỡi lương của anh Lâm, nếu lương ba mươi triệu mỗi tháng.")),
 D3('vp', ('huy', 'chitay', 'smile'), (THAO, 'noi', 'worried'), 'CHI TIẾT 2 · TIN NHẮN NHÓM KÍN', ('ĐẾN 17/12 CHƯA THẤY CÔNG BỐ', 'CẤP PHÉP SÀN NÀO'),
    ("Chi tiết hai, tin nhắn nhóm kín: sàn mới đã có giấy phép Việt Nam. "
     "Theo báo Dân Việt ngày hai mươi tháng Mười Hai, tính đến ngày mười bảy, chưa có thông báo công khai nào về giấy phép hoạt động chính thức cho bất kỳ sàn tài sản mã hóa nào. "
     "Mới có năm doanh nghiệp được chấp thuận về nguyên tắc, tức được chuẩn bị, chưa được mở."), nguoc=True),
 dict(k='giay', cap=('5 DOANH NGHIỆP: MỚI CHẤP THUẬN', 'VỀ NGUYÊN TẮC'), cols=CC, moc=True, giay=dict(
        tieu_de='SÀN TÀI SẢN MÃ HÓA TRONG NƯỚC', so='Dân Việt 20/12/2026 · VietnamFinance 12/11/2026 · Nghị quyết 05/2025/NQ-CP', dau='TIN THẬT', dieu=[
        ('Giấy phép chính thức, đến 17/12', 'CHƯA THẤY CÔNG BỐ'), ('Chấp thuận về nguyên tắc', '5 DOANH NGHIỆP'), ('Vốn tối thiểu để mở sàn', '10.000 TỶ ĐỒNG'), ('Mua bán, thanh toán', 'BẰNG ĐỒNG VIỆT NAM')]),
      say=("Theo Nghị quyết thí điểm, sàn trong nước phải có vốn tối thiểu mười nghìn tỷ đồng, mua bán bằng đồng Việt Nam.")),
 dict(k='noti', cap=('BỘ CÔNG AN MÔ TẢ', 'THỦ ĐOẠN QUEN THUỘC'), cols=CR, moc=True, noti=dict(gio='10:05', ngay='Thứ Năm 24/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Đại biểu Nhân dân · 18/9/2026', 'Dự án, sàn giả hứa lợi nhuận cao, "chuyên gia" dẫn dắt', R_),
        ('Tin tức', 'Tóm tắt theo Báo Đại biểu Nhân dân · 18/9/2026', 'Tài khoản chim mồi, ảnh giao dịch thành công, đòi OTP', R_)]),
      say=("Một Phó Cục trưởng cảnh sát điều tra của Bộ Công an từng mô tả thủ đoạn. Sàn giả hứa lợi nhuận cao, có chuyên gia dẫn dắt. Tài khoản chim mồi khoe ảnh thắng, rồi xin mã bảo mật. "
           "Chim mồi là người được cài vào nhóm để khoe lãi. Nhóm kín của anh Lâm khớp gần đủ các dấu hiệu ấy.")),
 D3('vp', ('huy', 'chitay', 'smile'), (THAO, 'noi', 'relief'), 'CHI TIẾT 3 · TIN NHÓM ĐỒNG NGHIỆP', ('CHI TIẾT 3: PHẠT 30 ĐẾN 50 TRIỆU', 'CHỈ KHI ĐÃ CÓ SÀN ĐƯỢC CẤP PHÉP'),
    ("Chi tiết ba, tin trong nhóm đồng nghiệp của Thảo: chơi tiền số là bị phạt năm mươi triệu. Thảo hỏi ngay: thế anh Lâm bị phạt chưa? Câu ấy đúng một nửa. "
     "Nghị định xử phạt có hiệu lực từ đầu tháng Chín phạt cá nhân ba mươi đến năm mươi triệu nếu mua bán tài sản mã hóa không qua tổ chức được cấp phép. "
     "Nhưng theo lãnh đạo Ban quản lý thị trường này ở Ủy ban Chứng khoán, mức phạt chỉ áp dụng khi đã có sàn được cấp phép."), nguoc=True),
 dict(k='giay', cap=('HÔM NAY CHƯA BỊ PHẠT', '(*) HAI MỐC CHƯA KHỚP NHAU'), cols=CC, moc=True, giay=dict(
        tieu_de='KHUNG PHÁP LÝ TÀI SẢN MÃ HÓA', so='Báo Đầu tư 14/6/2025 · LuatVietnam 21/7/2025 · Thời báo Tài chính VN · VietnamFinance 12/11/2026', dau='TIN THẬT', dieu=[
        ('Luật Công nghiệp công nghệ số', 'HIỆU LỰC 1/1/2026'), ('Nghị quyết 05/2025, thí điểm', '5 NĂM, TỪ 9/9/2025'), ('Nghị định 284/2026, cá nhân', 'PHẠT 30 ĐẾN 50 TRIỆU'), ('Mức phạt áp dụng khi', 'CÓ SÀN ĐƯỢC CẤP PHÉP (*)')]),
      say=("Luật Công nghiệp công nghệ số có hiệu lực từ đầu năm nay. "
           "Theo Thời báo Tài chính, sáu tháng sau khi có sàn đầu tiên được cấp phép, ai giao dịch qua sàn không phép sẽ bị xử lý. "
           "Hai mốc này em chưa thấy văn bản nào khớp lại; anh chị theo dõi ngày cấp phép đầu tiên rồi cộng sáu tháng là chắc nhất. Điều này nghĩa là gì với túi tiền anh chị? Hôm nay anh Lâm chưa bị phạt, nhưng đồng hồ sẽ chạy.")),
 D3('vp', ('huy', 'chitay', 'smile'), (LAM, 'noi', 'relief'), 'TRẢ LỜI BA CÂU CỦA THẢO', ('CÒN KHOẢNG 96 TRIỆU', 'CHƯA BỊ PHẠT, NHÓM KÍN NÓI SAI'),
    ("Em trả lời thẳng Thảo. Một, hai trăm triệu theo giá thứ Bảy còn khoảng chín mươi sáu triệu. Hai, hôm nay chưa bị phạt, nhưng phải theo dõi ngày có sàn được cấp phép. "
     "Ba, nạp thêm hay không là quyết định của hai vợ chồng, em không chọn thay. Em chỉ nói: lời nhóm kín rằng sàn mới đã có giấy phép Việt Nam không khớp với thông tin công khai đến ngày mười bảy.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho khoản tiền còn lại', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO 96 TRIỆU CÒN LẠI'), cols=CC, moc=True,
      cards=[('ĐỂ NGUYÊN, KHÔNG NẠP THÊM', 'Không dồn thêm tiền nhà', 'Giá vẫn lên xuống mạnh'), ('RÚT DẦN VỀ TÀI KHOẢN', 'Bớt rủi ro sàn ngoài', 'Chịu phí, chịu lỗ thật'), ('CHỜ SÀN TRONG NƯỚC', 'Theo dõi ngày cấp phép', 'Chưa biết khi nào có')],
      say=("Anh Lâm có ba con đường, em không chọn thay. Một, để nguyên, không nạp thêm; giá vẫn lên xuống mạnh. "
           "Hai, rút dần về tài khoản để bớt rủi ro sàn ngoài; phải chịu phí và chốt lỗ thật. Ba, chờ sàn trong nước được cấp phép, chưa biết khi nào.")),
 dict(k='chat', cap=('"ANH THOÁT NHÓM RỒI', 'TỐI NAY MÌNH TÍNH TIẾP"'), cols=CC, moc=True, chat=dict(ten='Thảo', tv='Đang hoạt động', gio='11:20', mau=G_, msgs=[
        ('me', 'Anh thoát nhóm kín rồi, chặn luôn số chuyên gia'),
        ('Thảo', 'Tiền đặt cọc nhà mình tính lại từ đầu nhé'),
        ('me', 'Ừ, tối nay mình ngồi tính')]),
      say=("Trưa thứ Năm, anh Lâm nhắn vợ: anh thoát nhóm kín rồi, chặn luôn số chuyên gia. "
           "Thảo nhắn lại: tiền đặt cọc nhà, tối nay tính lại từ đầu.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN TÍCH LŨY Ở CHỖ RỦI RO?'), cols=CC, moc=True,
      items=[('A. Dưới 10% tiền tích lũy', G_), ('B. Từ 10% đến 30%', V_), ('C. Trên 30%', R_)],
      say=("Phép thử cho nhà mình. Anh chị cộng hết tiền tích lũy, xem bao nhiêu phần trăm nằm ở chỗ có thể mất một nửa trong một năm, như tiền số. "
           "A, dưới mười phần trăm. B, từ mười đến ba mươi phần trăm. C, trên ba mươi phần trăm. Mốc này em tự đặt để soi.")),
 dict(k='checklist', anh=HCM, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN GIỮA 2027'), cols=CC, moc=True,
      items=[('Ngày Bộ Tài chính cấp phép sàn', V_), ('Cuộc họp đầu năm 2027 của Fed', V_), ('Tin nhắn hứa hoàn vốn, đòi OTP', V_)],
      say=("Ba điều nên theo dõi. Một, ngày Bộ Tài chính công bố giấy phép sàn đầu tiên, vì đó là mốc tính sáu tháng. "
           "Hai, cuộc họp đầu năm sau của Fed. Ba, mọi tin nhắn hứa hoàn vốn hay xin mã bảo mật: không làm theo, báo công an.")),
 D3('cf', (LAM, 'noi', 'relief'), (THAO, 'noi', 'smile'), 'KẾT · TỐI THỨ NĂM · QUÁN VỈA HÈ', ('XÓA ẢNH KỶ NIỆM', 'GIỮ LẠI MỘT CON SỐ'),
    ("Tối thứ Năm, hai vợ chồng ngồi quán vỉa hè đầu hẻm. Anh Lâm xóa ảnh lệnh mua, chỉ ghi một dòng: chín mươi sáu triệu, ngày mười chín tháng Mười Hai. "
     "Thảo bảo: lần sau, trước khi bấm mua, anh hỏi em một câu."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN TÍCH LŨY Ở CHỖ RỦI RO'), cols=CC,
      say=("Bao nhiêu phần trăm tiền tích lũy nhà anh chị đang nằm ở chỗ có thể mất một nửa trong một năm? "
           "A, dưới mười phần trăm. B, từ mười đến ba mươi. Hay C, trên ba mươi phần trăm? Nhà nào ở C, anh chị sẽ giữ nguyên, hay rút bớt về chỗ an toàn hơn?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Bitcoin Sau Fed Tăng Lãi: 59.622 Đô Ngày 1/12, Giờ 46.845?'
MT = ("Bitcoin lập đỉnh trong phiên trên 126.000 USD ngày 6/10/2025; giá đóng cửa ngày 1/12/2026 là 59.622 USD, ngày 19/12/2026 còn 46.845 USD. Fed vừa tăng lãi lên 4–4,25% ngày 9/12/2026. "
      "Một người trẻ bỏ 200 triệu mua Bitcoin trên sàn nước ngoài hồi tháng 1/2026 – giờ còn bao nhiêu, có bị phạt không, và có nên nạp thêm theo lời một nhóm kín hứa hoàn vốn? "
      "Anh Lâm, 28 tuổi, lập trình viên ở TP.HCM, và vợ là chị Thảo, dược sĩ, cùng tính lại. Ba chi tiết, lần trước năm 2022 (Bitcoin mất 77%, sàn FTX sụp), giống 2 khác 2 và một phép thử 5 phút. "
      "Video không dự đoán giá, không gợi ý mua bán; khoản 200 triệu, ngày mua, lương 30 triệu là ví dụ giả định.\n\n"
      "Nguồn số liệu:\n"
      "• Giá Bitcoin: giá đóng cửa ngày (USD) từ dữ liệu giá thế giới 19/12/2025–19/12/2026; nến tuần gộp từ giá ngày. Tỷ giá USD/VND quốc tế cùng nguồn: 26.250 (14/1/2026), 26.045 (19/12/2026)\n"
      "• VnEconomy 7/10/2026: Bitcoin lập đỉnh trên 126.000 USD ngày 6/10/2025\n"
      "• VnExpress 10/12/2026: Fed tăng lãi thêm 0,25 điểm lên 4–4,25% (công bố 9/12), lần tăng thứ hai trong năm, lần trước tháng 9. Báo Pháp luật 10/12/2026: FOMC cho thấy khả năng tăng ít nhất 2 lần trong năm 2027\n"
      "• CafeF 5/12/2026: Bitcoin có lúc thủng 43.000 USD, giảm hơn 15% trong 24 giờ; bài nêu lo ngại AI/máy tính lượng tử bẻ khóa mật mã, chưa có bằng chứng bảo mật Bitcoin bị phá\n"
      "• VTC News 22/11/2022: Bitcoin đỉnh 68.789 USD ngày 10/11/2021; ngày 22/11/2022 còn 15.480 USD, mất 77%; FTX nộp đơn phá sản 11/11/2022. "
      "Nhân Dân 18/12/2022: 8/11 FTX không còn xử lý được yêu cầu rút tiền; khoảng 6 tỷ USD rời sàn trong 72 giờ. Nhân Dân 3/11/2022: Fed tăng lãi lên 3,75–4% ngày 2/11/2022\n"
      "• Báo Đầu tư 14/6/2025: Quốc hội thông qua Luật Công nghiệp công nghệ số, định nghĩa tài sản số, tài sản mã hóa. LuatVietnam 21/7/2025: Luật 71/2025/QH15 hiệu lực từ 1/1/2026\n"
      "• Thời báo Tài chính Việt Nam: Nghị quyết 05/2025/NQ-CP hiệu lực 9/9/2025, thí điểm 5 năm; giao dịch, thanh toán bằng đồng Việt Nam; sau 6 tháng kể từ khi tổ chức đầu tiên được cấp phép, giao dịch qua sàn không được cấp phép bị xử lý\n"
      "• VietnamFinance 12/11/2026: vốn tối thiểu 10.000 tỷ đồng; 5 doanh nghiệp được chấp thuận về nguyên tắc; Nghị định 284/2026/NĐ-CP (hiệu lực 1/9/2026) phạt cá nhân 30–50 triệu đồng khi mua bán không qua tổ chức được cấp phép, chỉ áp dụng khi đã có sàn được cấp phép (Phó trưởng Ban Quản lý thị trường giao dịch tài sản mã hóa, UBCKNN)\n"
      "• Dân Việt 20/12/2026: tính đến 17/12/2026 chưa có thông báo công khai về giấy phép hoạt động chính thức cho bất kỳ sàn giao dịch tài sản mã hóa nào\n"
      "• Báo Đại biểu Nhân dân 18/9/2026: Phó Cục trưởng Cục Cảnh sát điều tra tội phạm về tham nhũng, kinh tế, buôn lậu (Bộ Công an) mô tả thủ đoạn lừa đảo qua đầu tư tài sản mã hóa\n"
      "• Em tự tính: 200 triệu ÷ 26.250 ≈ 7.619 USD; ÷ 96.929 ≈ 0,0786 Bitcoin; × 46.845 ≈ 3.682 USD; × 26.045 ≈ 95,9 triệu → còn khoảng 96 triệu, hụt khoảng 104 triệu (chưa tính phí, chênh lệch mua bán đô số); "
      "giá 19/12 so 14/1 giảm khoảng 51,7%; tuần 30/11–6/12 giá đóng cửa tuần giảm khoảng 22,6%; 104 triệu ÷ 30 triệu ≈ 3,5 tháng lương. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Giá thế giới, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-25', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Trước khi đăng 25/12: kiểm lại có sàn tài sản mã hóa nào được cấp phép chính thức sau 17/12 chưa (nếu có thì sửa chi tiết 2, cảnh luật); giá Bitcoin trên bìa ghi ngày 1/12 và 19/12 nên vẫn đúng',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Bitcoin', 'giá Bitcoin', 'Bitcoin giảm', 'Fed tăng lãi suất', 'Fed tăng lãi tháng 12 2026', 'tài sản mã hóa', 'sàn tài sản mã hóa', 'Nghị quyết 05/2025', 'lừa đảo tiền số', 'chứng khoán Huy Nguyễn'],
    bia_hook=['1/12 59.622', '19/12 46.845'], badge='BITCOIN ĐÓNG CỬA, USD', bia_anh=HCM,
    bia_hook_b=['VÍ SÀN NGOÀI', 'BAO NHIÊU???'], badge_b='CÒN LẠI TỚI 19/12',
    bia_hook_c=['NHÓM KÍN HỨA', 'HOÀN VỐN???'], badge_c='TIN NHẮN NẠP THÊM TIỀN',
    reel_hook='BITCOIN 59.622 NGÀY 1/12|19/12 CÒN 46.845???',
    fb_post=("Bitcoin lập đỉnh trên 126.000 USD (6/10/2025), ngày 19/12/2026 đóng cửa 46.845 USD. Fed vừa tăng lãi lên 4–4,25%.\n"
             "👉 Ngày 1/12 đóng cửa 59.622 USD, ngày 19/12 còn 46.845 USD – ví tiền số trên sàn ngoài giờ còn bao nhiêu?\n👉 Nhóm kín bảo 'sàn mới đã có giấy phép Việt Nam, nạp thêm cam kết hoàn vốn' – thật không?\n"
             "Lần trước năm 2022: Bitcoin mất 77%, sàn FTX sụp. Ba chi tiết và một phép thử 5 phút.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: BITCOIN KHI FED TĂNG LÃI, 200 TRIỆU MUA THÁNG 1 (NV1 21/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'BTCW': WK[::-1]}, open(LO + '/px_tuan.json', 'w'), ensure_ascii=False)   # engine: mới nhất trước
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
    print('nến:', [(c['chart']['weeks'], c['chart']['circles']) for c in S if c.get('chart')])
    print('tiền: %.1f tr, hụt %.1f tr, giá %.1f%%' % (CON / 1e6, (TIEN - CON) / 1e6, 100 * (BD['2026-12-19'] / BD['2026-01-14'] - 1)))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
