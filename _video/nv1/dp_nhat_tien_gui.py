# -*- coding: utf-8 -*-
# KHO DỰ PHÒNG 21/12/2026 – VIDEO DÀI kênh chính "Bài học tiền bạc": NHẬT BẢN – MỘT NỬA TÀI SẢN NẰM Ở TIỀN GỬI (KEY DP2112NB, lô 20261221_dp10, không hẹn giờ)
# Nguồn (đã mở trang gốc 20/12/2026; KIỂM NĂM, NGÀY từng bài):
#  - Bank of Japan, "Flow of Funds – Overview of Japan, US, and the Euro area" (công bố 31/8/2026, số liệu cuối tháng 3/2026), Chart 2 tài sản tài chính hộ gia đình:
#    tiền mặt và tiền gửi: Nhật 47,2% – Mỹ 10,7% – khu vực đồng euro 31,1%; cổ phiếu và vốn góp: Nhật 16,7% – Mỹ 43,4% – euro 25,5%;
#    quỹ đầu tư: Nhật 6,9% – Mỹ 13,3%; bảo hiểm, hưu trí: Nhật 24,5% – Mỹ 25,7%; tổng tài sản tài chính hộ gia đình Nhật 2.386 nghìn tỷ yên.
#    (Bản trích văn bản của PDF xếp nhãn Euro area – United States – Japan; em ghép cột theo thứ tự đó và theo tổng tiền, khớp mẫu quen thuộc Nhật cao tiền gửi, Mỹ cao cổ phiếu.)
#  - Reuters 19/3/2024 (qua Investing.com): MUFG Bank và SMBC nâng lãi tiền gửi thanh toán thông thường từ 0,001% lên 0,02%, mức thấy lần cuối năm 2016;
#    lần tăng đầu tiên kể từ tháng 2/2007; sau khi BOJ bỏ lãi suất âm.
#  - Nippon.com (Jiji) 24/1/2025: MUFG, Mizuho, Sumitomo Mitsui Trust, SMBC nâng lãi tiền gửi thông thường từ 0,1% lên 0,2% (hiệu lực 3/3/2025; SMBC 17/3/2025),
#    mức cao nhất khoảng 17 năm.
#  - FRBSF (Federal Reserve Bank of San Francisco), "Why Do Japanese Households Hold So Much Cash?" (số liệu đến 30/9/2018): Nhật lạm phát thấp hoặc âm phần lớn
#    25 năm; từ 2001 lạm phát bình quân dưới 0,1%/năm, giảm phát 10 trong 17 năm; môi trường giảm phát khuyến khích giữ tiền mặt.
#  - Jiji Press, theo Adnkronos 23/1/2026: CPI lõi Nhật năm 2025 tăng 3,1% (năm 2024: 2,5%); năm tăng thứ 4 liên tiếp.
#  - Nippon.com 5/1/2023 ("Changes to NISA Aim to Encourage More Investment"): từ tháng 1/2024 NISA mới: khung tích lũy 1,2 triệu yên/năm (cũ 400.000),
#    khung tăng trưởng 2,4 triệu yên/năm (cũ 1,2 triệu); hạn mức miễn thuế trọn đời 18 triệu yên (khung tăng trưởng tối đa 12 triệu); thời hạn miễn thuế: không giới hạn.
#    Bộ Tài chính Nhật, "FY2023 Tax Reform (Proposals)": "Drastically expand NISA and make it permanent" – khớp các mức trên. FSA 16/1/2024: NISA mới khởi động tháng 1/2024.
#  - VnEconomy 6/1/2026 (số Cục Thống kê): CPI bình quân năm 2025 tăng 3,31% so với 2024; lạm phát cơ bản tăng 3,21%.
# Em tự tính: 1.000.000 yên x 0,001% = 10 yên/năm; x 0,02% = 200 yên; x 0,2% = 2.000 yên (trước thuế);
#   giá tăng 3,1% => cần 1.031.000 yên để mua lại giỏ hàng cũ, hụt khoảng 29.000 yên sức mua (minh họa, ghép lãi 0,2% với CPI 2025);
#   180 triệu đồng, lãi giả định gần bằng không, CPI 3,31%: 180 / 1,0331 ≈ 174,2 triệu => mất khoảng 5,8 triệu sức mua sau một năm;
#   chi tiêu giả định 10 triệu/tháng x 6 = 60 triệu dự phòng; 70 triệu ngắn hạn (đám cưới giả định); 180 - 60 - 70 = 50 triệu dài hạn.
# Nhân vật trong truyện: Hạnh (32, 6 năm làm ở Nhật về), em trai Tín (27, nhân viên văn phòng TP.HCM), mẹ, Phong (bạn Tín), bà Sato (bà chủ nhà Nhật, chỉ được kể lại).
#   180 triệu, 10 triệu chi tiêu, đám cưới, chiếc tủ gỗ là chi tiết truyện/giả định. Không gợi ý mã, quỹ hay sản phẩm cụ thể nào.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261221_dp10'
KEY = 'DP2112NB'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
TKY = 'ov:Tokyo residential street||Tokyo skyline'
NHAT = 'ov:Japanese old wooden house||Japan countryside town'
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

HANH = 'thuyto'; TIN = 'tai'; ME = 'me'; PHONG = 'toanbop'
S = [
 dict(k='noti', ch='Mở đầu', cap=('180 TRIỆU NẰM YÊN', 'VÀ MỘT LỜI RỦ DỒN HẾT'), cols=CR, noti=dict(gio='21:30', ngay='Một tối thứ Bảy', items=[
        ('Ngân hàng', 'Tài khoản thanh toán', 'Số dư: 180.000.000 đ', V_),
        ('Phong', 'Tin nhắn', '"Dồn hết vào chỗ anh chỉ đi, đang lên mạnh"', R_)]),
      say=("Anh chị có đang để hết tiền nằm yên trong tài khoản thanh toán, vì nghĩ như thế là an toàn nhất? "
           "Một tối thứ Bảy, Tín, hai mươi bảy tuổi, nhân viên văn phòng ở Thành phố Hồ Chí Minh, mở ứng dụng ngân hàng: một trăm tám mươi triệu, để đó ba năm nay. "
           "Cùng lúc, Phong, bạn thân của Tín, nhắn: dồn hết vào chỗ anh chỉ đi, đang lên mạnh.")),
 D3('cf', (PHONG, 'dienthoai', 'smile'), (TIN, 'noi', 'worried'), 'SÁNG CHỦ NHẬT · QUÁN CÀ PHÊ VỈA HÈ', ('"TÍN KHÔNG KỲ HẠN ƠI', 'TIỀN ĐỂ ĐÓ THÌ MỐC À"'),
    ("Sáng Chủ nhật, ở quán cà phê vỉa hè, Phong, cả nhóm gọi là Phong Hai Màn Hình, gõ bàn: Tín Không Kỳ Hạn ơi, tiền để đó thì mốc à? "
     "Tín gãi đầu: để đó thì không mất đồng nào. Nhưng tối qua, chị Hạnh mới đi Nhật về lại kể một chuyện làm Tín mất ngủ.")),
 dict(k='bignum', short=True, anh=TKY, cap=('NHẬT: 47,2% TIỀN MẶT, TIỀN GỬI', 'MỸ: CHỈ 10,7%'), cols=CR,
      value=47.2, fmt='{:.1f}', unit='%', top='TỶ LỆ TIỀN MẶT VÀ TIỀN GỬI TRONG TÀI SẢN TÀI CHÍNH HỘ GIA ĐÌNH NHẬT · CUỐI THÁNG 3/2026',
      sub='Bank of Japan, Flow of Funds – Overview of Japan, US, and the Euro area, công bố 31/8/2026 · Mỹ: 10,7%', col=R_,
      say=("Chuyện ấy bắt đầu từ một con số của Ngân hàng Trung ương Nhật Bản. Cuối tháng Ba năm hai nghìn không trăm hai mươi sáu, hộ gia đình Nhật để bốn mươi bảy phẩy hai phần trăm tài sản tài chính ở tiền mặt và tiền gửi. "
           "Hộ gia đình Mỹ chỉ để mười phẩy bảy phần trăm. Người Nhật dại, hay họ biết điều gì đó?")),
 dict(k='checklist', anh=NHAT, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Chiếc tủ gỗ của bà Sato', V_), ('2. Cuốn sổ lãi 10 yên một năm', V_), ('3. Tờ giấy bà Sato gửi theo', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, chiếc tủ gỗ trong nhà bà Sato, bà chủ nhà của chị Hạnh ở Nhật. "
           "Hai, cuốn sổ ngân hàng của bà, cả năm chỉ được mười yên tiền lãi. Ba, tờ giấy bà gửi theo chị Hạnh về Việt Nam.")),
 # ---- Chương 1
 D3('pk', (HANH, 'noi', 'smile'), (TIN, 'noi', 'worried'), 'TỐI HÔM TRƯỚC · NHÀ MẸ', ('"HẠNH NHẬT VỀ KỂ ĐI', 'BÀ CHỦ NHÀ GIỮ TIỀN Ở ĐÂU?"'),
    ("Tối hôm trước, cả nhà ăn cơm đón Hạnh, ba mươi hai tuổi, vừa về sau sáu năm làm việc ở Nhật. Mẹ giục: Hạnh Nhật Về kể đi con. "
     "Hạnh kể về bà Sato, bảy mươi tám tuổi, bà chủ căn nhà gỗ chị thuê, giữ một xấp tiền mặt trong chiếc tủ ở phòng khách."), ch='Chương 1 – Chiếc tủ gỗ ở Nhật'),
 dict(k='giay', cap=('NHẬT VÀ MỸ: TIỀN CỦA', 'HỘ GIA ĐÌNH NẰM Ở ĐÂU'), cols=CR, moc=True, giay=dict(
        tieu_de='TÀI SẢN TÀI CHÍNH HỘ GIA ĐÌNH, CUỐI THÁNG 3/2026', so='Bank of Japan, Flow of Funds Overview, 31/8/2026', dau='TIN THẬT', dieu=[
        ('Tiền mặt, tiền gửi: Nhật / Mỹ', '47,2% / 10,7%'), ('Cổ phiếu, vốn góp: Nhật / Mỹ', '16,7% / 43,4%'), ('Khu vực đồng euro, tiền gửi', '31,1%')]),
      say=("Nhìn kỹ số của Ngân hàng Trung ương Nhật Bản. Cổ phiếu và vốn góp chiếm khoảng mười bảy phần trăm tài sản tài chính hộ gia đình Nhật, còn ở Mỹ là hơn bốn mươi ba phần trăm. "
           "Khu vực đồng euro đứng giữa, khoảng ba mươi mốt phần trăm là tiền mặt và tiền gửi.")),
 D3('pk', (ME, 'noi', 'worried'), (HANH, 'noi', 'smile'), 'TỐI HÔM TRƯỚC · NHÀ MẸ', ('"ĐỂ TIỀN TRONG TỦ', 'MÀ BÀ ẤY KHÔNG SỢ À?"'),
    ("Mẹ hỏi: để tiền trong tủ mà bà ấy không sợ à? Hạnh cười: bà bảo gửi ngân hàng cũng như không, lãi chẳng đáng bao nhiêu.")),
 dict(k='giay', cap=('LÃI TIỀN GỬI THÔNG THƯỜNG', 'NHIỀU NĂM CHỈ 0,001%'), cols=CR, moc=True, giay=dict(
        tieu_de='LÃI TIỀN GỬI THANH TOÁN Ở NGÂN HÀNG LỚN NHẬT', so='Reuters 19/3/2024 · Nippon.com (Jiji) 24/1/2025', dau='ĐÃ XẢY RA', dieu=[
        ('Trước tháng 3/2024', '0,001% MỖI NĂM'), ('Sau khi bỏ lãi suất âm, 2024', '0,02%'), ('Từ tháng 3/2025', '0,2%, CAO NHẤT KHOẢNG 17 NĂM')]),
      say=("Bà Sato nói đúng. Theo Reuters, mãi đến tháng Ba năm hai nghìn không trăm hai mươi tư, hai ngân hàng lớn của Nhật mới nâng lãi tiền gửi thanh toán. Đó là lần tăng đầu tiên kể từ tháng Hai năm hai nghìn không trăm lẻ bảy. "
           "Tháng Ba năm hai nghìn không trăm hai mươi lăm, các ngân hàng lớn đưa mức lãi ấy lên không phẩy hai phần trăm mỗi năm.")),
 dict(k='bars', anh=NHAT, cap=('GỬI 1 TRIỆU YÊN CẢ NĂM', 'NHẬN ĐƯỢC BAO NHIÊU LÃI'), cols=CR, moc=True,
      top='YÊN TIỀN LÃI MỖI NĂM, TRƯỚC THUẾ · GỬI 1 TRIỆU YÊN · EM TỰ TÍNH THEO MỨC LÃI REUTERS, JIJI',
      bars=[('Lãi 0,001%', 10, R_, '10 yên'), ('Lãi 0,02%', 200, V_, '200 yên'), ('Lãi 0,2%', 2000, G_, '2.000 yên')],
      say=("Em tự tính. Gửi một triệu yên cả năm với lãi cũ, bà Sato nhận được mười yên tiền lãi, gần như chẳng mua được gì. "
           "Lên mức mới thì được hai nghìn yên.")),
 D3('cf', (HANH, 'noi', 'smile'), (TIN, 'noi', 'worried'), 'TRƯA CHỦ NHẬT · QUÁN CÀ PHÊ VỈA HÈ', ('"VẬY BÀ ẤY KHÔN', 'HAY DẠI HẢ CHỊ?"'),
    ("Trưa Chủ nhật, Hạnh ra quán ngồi với Tín. Tín hỏi: vậy bà Sato khôn hay dại hả chị? "
     "Hạnh đáp: hồi chị mới sang, chị cũng nghĩ bà dại. Nhưng nghe bà kể chuyện ba mươi năm, chị lại thấy bà không dại.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Vì sao bà Sato không dại', cap=('TỪ 2001: GIÁ CẢ NHẬT', 'GẦN NHƯ ĐỨNG YÊN'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ CẢ Ở NHẬT, TRƯỚC NĂM 2019', so='FRBSF, Why Do Japanese Households Hold So Much Cash? (số liệu đến 30/9/2018)', dau='ĐÃ XẢY RA', dieu=[
        ('Lạm phát bình quân từ 2001', 'DƯỚI 0,1% MỖI NĂM'), ('Số năm giá giảm, trong 17 năm', '10 NĂM')]),
      say=("Đây là cú lật. Theo một phân tích của Ngân hàng Dự trữ Liên bang San Francisco, từ năm hai nghìn không trăm lẻ một, lạm phát ở Nhật bình quân dưới không phẩy một phần trăm mỗi năm. "
           "Mười trong mười bảy năm, giá còn giảm. Giá đứng yên thì tiền nằm yên trong tủ cũng chẳng mất sức mua.")),
 D3('cf', (HANH, 'noi', 'worried'), (TIN, 'noi', 'worried'), 'CHIỀU CHỦ NHẬT · QUÁN CÀ PHÊ VỈA HÈ', ('"MẤY NĂM NAY BÀ SATO', 'BẮT ĐẦU THAN GIÁ RAU"'),
    ("Hạnh kể tiếp với Tín: nhưng mấy năm cuối chị ở đó, bà Sato bắt đầu than giá rau, giá điện. Xấp tiền trong tủ vẫn thế, mà mua được ít đi.")),
 dict(k='giay', cap=('NHẬT: CPI LÕI 2024 TĂNG 2,5%', 'NĂM 2025 TĂNG 3,1%'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ TIÊU DÙNG Ở NHẬT, KHÔNG TÍNH THỰC PHẨM TƯƠI', so='Jiji Press, theo Adnkronos 23/1/2026', dau='ĐÃ XẢY RA', dieu=[
        ('Năm 2024', 'TĂNG 2,5%'), ('Năm 2025', 'TĂNG 3,1%'), ('Số năm tăng liên tiếp', '4 NĂM')]),
      say=("Theo hãng tin Jiji của Nhật, giá tiêu dùng lõi năm hai nghìn không trăm hai mươi tư tăng hai phẩy năm phần trăm, năm hai nghìn không trăm hai mươi lăm tăng ba phẩy một phần trăm. "
           "Em tự tính. Một triệu yên trong tủ, giá tăng ba phẩy một phần trăm, thì phải có thêm khoảng ba mươi mốt nghìn yên mới mua lại được giỏ hàng cũ. "
           "Lãi hai nghìn yên không bù nổi.")),
 dict(k='giay', cap=('THÁNG 1/2024: NHẬT MỞ RỘNG', 'TÀI KHOẢN ĐẦU TƯ MIỄN THUẾ NISA'), cols=CC, moc=True, giay=dict(
        tieu_de='NISA MỚI CỦA NHẬT, TỪ THÁNG 1/2024', so='Nippon.com 5/1/2023 · Bộ Tài chính Nhật, cải cách thuế 2023', dau='LUẬT', dieu=[
        ('Khung tích lũy mỗi năm', '1,2 TRIỆU YÊN'), ('Khung tăng trưởng mỗi năm', '2,4 TRIỆU YÊN'), ('Hạn mức miễn thuế trọn đời', '18 TRIỆU YÊN'), ('Thời hạn miễn thuế', 'KHÔNG GIỚI HẠN')]),
      say=("Chính phủ Nhật cũng thấy chuyện ấy. Từ tháng Một năm hai nghìn không trăm hai mươi tư, Nhật mở rộng tài khoản đầu tư miễn thuế cho hộ gia đình. "
           "Hạn mức trọn đời mười tám triệu yên, miễn thuế không thời hạn. Mục đích là khuyến khích hộ gia đình để dành dài hạn, thay vì chỉ để tiền nằm yên.")),
 # ---- Chương 3: Tín
 D3('nh', (TIN, 'noi', 'worried'), (HANH, 'noi', 'smile'), 'SÁNG THỨ HAI · QUẦY GIAO DỊCH', ('"EM CHỈ CÓ TÀI KHOẢN', 'THANH TOÁN THÔI À?"'),
    ("Sáng thứ Hai, Hạnh kéo Tín ra ngân hàng. Cô nhân viên hỏi: anh để cả một trăm tám mươi triệu ở tài khoản thanh toán, không có sổ nào à? "
     "Tín gật. Cô nói thêm: tiền ở đây rút lúc nào cũng được, nhưng lãi không kỳ hạn rất thấp."), nv=True, ch='Chương 3 – Tín Không Kỳ Hạn'),
 dict(k='giay', cap=('VIỆT NAM: CPI BÌNH QUÂN', 'NĂM 2025 TĂNG 3,31%'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ TIÊU DÙNG Ở VIỆT NAM, NĂM 2025', so='Cục Thống kê, theo VnEconomy 6/1/2026', dau='TIN THẬT', dieu=[
        ('CPI bình quân năm 2025', 'TĂNG 3,31%'), ('Lạm phát cơ bản', 'TĂNG 3,21%')]),
      say=("Còn ở mình, theo Cục Thống kê, giá tiêu dùng bình quân năm hai nghìn không trăm hai mươi lăm tăng khoảng ba phẩy ba phần trăm. "
           "Việt Nam không có nhiều năm giá đứng yên như Nhật.")),
 dict(k='bars', anh=HCM, cap=('180 TRIỆU NẰM YÊN MỘT NĂM', 'SỨC MUA CÒN BAO NHIÊU'), cols=CR, moc=True,
      top='TRIỆU ĐỒNG · GIÁ TĂNG 3,31% (CPI 2025), LÃI GIẢ ĐỊNH GẦN BẰNG KHÔNG · EM TỰ TÍNH',
      bars=[('Số dư', 180, V_, '180 triệu'), ('Sau 1 năm', 174.2, R_, 'khoảng 174 triệu')],
      say=("Em tự tính, giả định lãi gần bằng không. Một trăm tám mươi triệu nằm yên một năm, với giá tăng như năm ngoái, chỉ còn mua được lượng hàng bằng khoảng một trăm bảy mươi tư triệu. "
           "Gần sáu triệu sức mua biến mất mà số dư không hề giảm.")),
 D3('nh', (TIN, 'dienthoai', 'worried'), (HANH, 'noi', 'worried'), 'SÁNG THỨ HAI · SẢNH NGÂN HÀNG', ('"VẬY EM DỒN HẾT', 'CHỖ THẰNG PHONG BẢO À?"'),
    ("Ngồi ở sảnh, Tín hỏi: vậy em dồn hết vào chỗ thằng Phong bảo cho nhanh? Hạnh lắc đầu: đổi từ nằm yên hết sang chạy hết, cũng là để trứng một giỏ. "
     "Chị rút điện thoại: hai chị em hỏi anh Huy đã.")),
 dict(k='call', cap=('"EM NÊN ĐỂ YÊN', 'HAY DỒN HẾT HẢ ANH?"'), cols=CC, moc=True, call=dict(ten='Hạnh', phu='Đang gọi', mau=G_, loi=[
        'Em trai em để hết 180 triệu ở tài khoản thanh toán', 'Bạn nó rủ dồn hết vào một chỗ', 'Chiều nay hai chị em qua được không anh?']),
      say=("Hạnh gọi cho em: em trai để hết tiền ở tài khoản thanh toán, đứa bạn thân lại rủ nó dồn hết vào một chỗ. "
           "Em hẹn hai chị em chiều thứ Hai qua văn phòng, nhớ mang theo tờ giấy của bà Sato.")),
 # ---- Chương 4
 D3('vp', ('huy', 'chitay', 'smile'), (TIN, 'noi', 'worried'), 'CHIỀU THỨ HAI · VĂN PHÒNG', ('NẰM YÊN HẾT HAY CHẠY HẾT?', 'CÂU HỎI SAI TỪ ĐẦU'),
    ("Chiều thứ Hai, em bảo Tín: câu hỏi nằm yên hết hay dồn hết đã sai từ đầu. Mình ghép ba chi tiết trước đã."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (HANH, 'noi', 'smile'), 'CHI TIẾT 1 · CHIẾC TỦ GỖ', ('CHI TIẾT 1: TIỀN TRONG TỦ', 'AN TOÀN KHI GIÁ ĐỨNG YÊN'),
    ("Chi tiết một, chiếc tủ gỗ. Tiền trong tủ chỉ an toàn khi giá đứng yên, như nước Nhật suốt nhiều năm. "
     "Khi giá bắt đầu tăng, chiếc tủ không còn giữ được sức mua. Bài học thứ nhất: lạm phát lặng lẽ ăn mòn tiền nằm yên, dù số dư không đổi."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), (TIN, 'noi', 'worried'), 'CHI TIẾT 2 · SỔ LÃI MƯỜI YÊN', ('CHI TIẾT 2: TIỀN NÀO', 'CẦN RÚT LÚC NÀO?'),
    ("Chi tiết hai, cuốn sổ mười yên. Bà Sato không sai khi để một khoản ở chỗ rút được ngay. Bà chỉ sai khi để gần hết ở đó. "
     "Bài học thứ hai: chia tiền theo thời điểm cần dùng, chứ không chia theo cảm giác an toàn hay sợ lỡ cơ hội."), nguoc=True),
 dict(k='cards', anh=HCM, cap=('BA NGĂN TIỀN', 'THEO NGÀY CẦN DÙNG'), cols=CC, moc=True,
      cards=[('QUỸ DỰ PHÒNG', 'Rút được ngay', '3 đến 6 tháng chi tiêu'), ('TIỀN NGẮN HẠN', 'Dùng trong 1 đến 3 năm', 'Kỳ hạn khớp ngày cần'), ('TIỀN DÀI HẠN', 'Trên 5 năm chưa đụng', 'Chia nhỏ, tìm hiểu kỹ')],
      say=("Ba ngăn tiền. Ngăn một, quỹ dự phòng, từ ba đến sáu tháng chi tiêu, để ở chỗ rút được ngay. Đây là phần tiền được phép nằm yên. "
           "Ngăn hai, tiền ngắn hạn, dùng trong một đến ba năm, như đám cưới hay mua xe, gửi kỳ hạn khớp với ngày cần. "
           "Ngăn ba, tiền dài hạn, năm, bảy năm nữa chưa cần đụng, mới tính chuyện kênh khác, chia nhỏ, tìm hiểu kỹ, không dồn một chỗ.")),
 dict(k='bars', anh=HCM, cap=('180 TRIỆU CỦA TÍN', 'CHIA BA NGĂN (GIẢ ĐỊNH)'), cols=CC, moc=True,
      top='TRIỆU ĐỒNG · CHI TIÊU GIẢ ĐỊNH 10 TRIỆU MỖI THÁNG · CƯỚI NĂM SAU (GIẢ ĐỊNH) · EM TỰ TÍNH',
      bars=[('Dự phòng 6 tháng', 60, G_, '60 triệu'), ('Ngắn hạn', 70, V_, '70 triệu'), ('Dài hạn', 50, X_, '50 triệu')],
      say=("Em tự tính, giả định Tín tiêu mười triệu mỗi tháng và định cưới vào năm sau. Dự phòng sáu tháng là sáu mươi triệu. "
           "Bảy mươi triệu cho đám cưới. Còn năm mươi triệu mới là tiền dài hạn. Mốc chia là gợi ý để soi, không phải luật.")),
 D3('vp', ('huy', 'chitay', 'smile'), (HANH, 'noi', 'relief'), 'CHI TIẾT 3 · TỜ GIẤY CỦA BÀ SATO', ('CHI TIẾT 3: "ĐỪNG ĐỂ HẾT', 'TRONG TỦ NHƯ BÀ"'),
    ("Chi tiết ba, tờ giấy bà Sato gửi theo Hạnh. Hạnh mở ra đọc: đừng để hết trong tủ như bà, cũng đừng mang hết ra chợ một lúc. "
     "Bài học thứ ba: không dồn hết vào một chỗ, dù chỗ ấy là cái tủ hay một lời rủ đang lên mạnh."), nguoc=True),
 dict(k='checklist', anh=TKY, cap=('BỐN ĐIỀU RÚT RA', 'TỪ CHIẾC TỦ CỦA BÀ SATO'), cols=CC, moc=True,
      items=[('1. Lạm phát ăn mòn tiền nằm yên', V_), ('2. Chia tiền theo ngày cần dùng', V_), ('3. Không dồn hết một chỗ', V_), ('4. Dài hạn thì cần kiên nhẫn', V_)],
      say=("Gói lại bốn điều. Một, lạm phát ăn mòn tiền nằm yên. Hai, chia tiền theo ngày cần dùng. Ba, không dồn hết vào một chỗ. "
           "Bốn, tiền dài hạn cần kiên nhẫn. Ngay cả Nhật, có tài khoản miễn thuế mở rộng, tỷ lệ tiền gửi vẫn gần một nửa. Thói quen tiền bạc đổi rất chậm.")),
 dict(k='chat', cap=('"KHÔNG DỒN ĐÂU PHONG', 'TAO CHIA BA NGĂN RỒI"'), cols=CC, moc=True, chat=dict(ten='Phong', tv='Đang hoạt động', gio='18:10', mau=G_, msgs=[
        ('Phong', 'Sao rồi, dồn chưa?'),
        ('me', 'Không dồn đâu. Tao chia ba ngăn rồi'),
        ('me', 'Từ nay đừng gọi Tín Không Kỳ Hạn nữa nhé')]),
      say=("Tối đó, Phong nhắn: sao rồi, dồn chưa? Tín trả lời: không dồn đâu, tao chia ba ngăn rồi. "
           "Từ nay đừng gọi tao là Tín Không Kỳ Hạn nữa.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN NẰM YÊN NHÀ MÌNH'), cols=CC, moc=True,
      items=[('A. Chưa có quỹ dự phòng', R_), ('B. Có quỹ, còn lại nằm yên hết', V_), ('C. Đã chia đủ ba ngăn', G_)],
      say=("Phép thử cho nhà mình. Mở tài khoản thanh toán ra, so với chi tiêu một tháng. "
           "A, chưa có nổi quỹ dự phòng. B, có quỹ rồi, nhưng phần còn lại vẫn nằm yên hết. C, đã chia đủ ba ngăn theo ngày cần dùng.")),
 D3('cf', (TIN, 'noi', 'relief'), (HANH, 'noi', 'smile'), 'KẾT · MỘT SÁNG CUỐI TUẦN · QUÁN CÀ PHÊ', ('"CHỊ HẠNH NHẬT VỀ ƠI', 'EM VIẾT THƯ CẢM ƠN BÀ SATO"'),
    ("Cuối tuần sau, ở quán cà phê, Tín đưa chị một tấm bưu thiếp: chị Hạnh Nhật Về ơi, gửi giúp em sang cho bà Sato. "
     "Hạnh đọc dòng em trai viết: cháu đã mở chiếc tủ của mình ra, và chia nó làm ba ngăn."), ch='Kết'),
 D3('pk', (ME, 'noi', 'relief'), (TIN, 'noi', 'smile'), 'KẾT · TỐI CUỐI TUẦN · NHÀ MẸ', ('MẸ CŨNG MỞ NGĂN KÉO', 'ĐẾM LẠI TIỀN CỦA MÌNH'),
    ("Tối đó, mẹ lặng lẽ mở ngăn kéo, đếm lại xấp tiền bà để dành, rồi hỏi Tín: con chỉ mẹ chia ngăn với."), nguoc=True),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN NẰM YÊN NHÀ MÌNH'), cols=CC,
      say=("Tiền nằm yên của nhà anh chị đang ở ngăn nào? "
           "A, chưa có quỹ dự phòng. B, có quỹ nhưng phần còn lại nằm yên hết. Hay C, đã chia đủ ba ngăn? Nếu là B, anh chị sẽ chuyển ngăn nào trước?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Nhật 47,2% Tài Sản Ở Tiền Gửi, Mỹ Chỉ 10,7% – Tiền Nhà Mình?'
MT = ("Theo Ngân hàng Trung ương Nhật Bản, cuối tháng 3/2026 hộ gia đình Nhật để 47,2% tài sản tài chính ở tiền mặt và tiền gửi, hộ gia đình Mỹ chỉ 10,7%. "
      "Nhiều năm, lãi tiền gửi thanh toán ở ngân hàng lớn Nhật chỉ 0,001% – gửi 1 triệu yên cả năm được 10 yên. "
      "Hạnh, 32 tuổi, làm việc ở Nhật 6 năm về, kể chuyện bà chủ nhà Nhật giữ tiền mặt trong tủ gỗ; em trai Tín, 27 tuổi, để hết 180 triệu ở tài khoản thanh toán, lại bị bạn rủ dồn hết vào một chỗ. "
      "Một chiếc tủ gỗ, một cuốn sổ lãi 10 yên và một tờ giấy gửi theo: Huy Nguyễn ghép ba chi tiết thành cách chia tiền ba ngăn, cùng một phép thử 5 phút. "
      "Video không gợi ý mua bán mã, quỹ hay sản phẩm nào; 180 triệu, chi tiêu 10 triệu/tháng, đám cưới năm sau là ví dụ giả định trong truyện.\n\n"
      "Nguồn số liệu:\n"
      "• Bank of Japan, Flow of Funds – Overview of Japan, US, and the Euro area (công bố 31/8/2026, số cuối tháng 3/2026): tiền mặt và tiền gửi chiếm 47,2% tài sản tài chính hộ gia đình Nhật, Mỹ 10,7%, khu vực đồng euro 31,1%; cổ phiếu và vốn góp: Nhật 16,7%, Mỹ 43,4%\n"
      "• Reuters 19/3/2024: MUFG Bank và SMBC nâng lãi tiền gửi thanh toán thông thường từ 0,001% lên 0,02%, lần tăng đầu tiên kể từ tháng 2/2007\n"
      "• Nippon.com (Jiji) 24/1/2025: bốn ngân hàng lớn Nhật nâng lãi tiền gửi thông thường từ 0,1% lên 0,2% từ tháng 3/2025, cao nhất khoảng 17 năm\n"
      "• FRBSF – Why Do Japanese Households Hold So Much Cash? (số liệu đến 30/9/2018): từ 2001 lạm phát Nhật bình quân dưới 0,1% mỗi năm, giảm phát 10 trong 17 năm\n"
      "• Jiji Press, theo Adnkronos 23/1/2026: CPI lõi Nhật năm 2025 tăng 3,1%, năm 2024 tăng 2,5%\n"
      "• Nippon.com 5/1/2023 và Bộ Tài chính Nhật (cải cách thuế 2023): NISA mới từ tháng 1/2024 – khung tích lũy 1,2 triệu yên/năm, khung tăng trưởng 2,4 triệu yên/năm, hạn mức trọn đời 18 triệu yên, miễn thuế không thời hạn\n"
      "• Cục Thống kê, theo VnEconomy 6/1/2026: CPI bình quân năm 2025 của Việt Nam tăng 3,31%, lạm phát cơ bản tăng 3,21%\n"
      "• Em tự tính: 1 triệu yên × 0,001% = 10 yên; × 0,2% = 2.000 yên; giá tăng 3,1% → cần thêm khoảng 31.000 yên; 180 triệu ÷ 1,0331 ≈ 174 triệu sức mua (lãi giả định gần bằng không); "
      "6 × 10 triệu = 60 triệu dự phòng, 70 triệu ngắn hạn, 50 triệu dài hạn. Mốc chia và mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Lãi suất, tỷ giá, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Bài học tiền bạc', ngay='', gio_goi_y='', gio='', nhac='lofi', can_duyet='Kho dự phòng – tải riêng tư, chưa hẹn',
    du_phong='KHO DỰ PHÒNG (không hẹn giờ). Trước khi đăng kiểm lại: CPI Việt Nam (nếu đã có CPI năm 2026 thì thay số 3,31% năm 2025 hoặc giữ và ghi rõ năm); BOJ cập nhật bản Overview mỗi năm sau tháng 6 – nếu có bản mới thì thay 47,2% / 10,7% (tiêu đề + bìa + thẻ)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['tiền gửi Nhật Bản', 'người Nhật giữ tiền mặt', 'lạm phát', 'quỹ dự phòng', 'chia tiền ba ngăn', 'tài khoản thanh toán', 'NISA Nhật Bản', 'tiết kiệm', 'bài học tiền bạc', 'chứng khoán Huy Nguyễn'],
    bia_hook=['GIỮ TIỀN MẶT', 'DẠI HAY KHÔN'], badge='NHẬT 47,2% MỸ 10,7%', bia_anh=TKY,
    bia_hook_b=['GỬI CẢ NĂM', 'LÃI 10 YÊN'], badge_b='1 TRIỆU YÊN, LÃI CŨ',
    bia_hook_c=['180 TRIỆU', 'NẰM YÊN???'], badge_c='TÀI KHOẢN THANH TOÁN',
    reel_hook='NGƯỜI NHẬT ĐỂ GẦN MỘT NỬA TÀI SẢN|Ở TIỀN GỬI – DẠI HAY KHÔN???',
    fb_post=("Cuối tháng 3/2026, hộ gia đình Nhật để 47,2% tài sản tài chính ở tiền mặt và tiền gửi; hộ gia đình Mỹ chỉ 10,7% (Bank of Japan).\n"
             "👉 Nhiều năm lãi tiền gửi thanh toán ở Nhật chỉ 0,001% – gửi 1 triệu yên cả năm được 10 yên\n👉 Bà chủ nhà Nhật giữ tiền trong tủ gỗ – dại hay khôn?\n"
             "Ba ngăn tiền và một phép thử 5 phút cho nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Kho dự phòng: NHẬT BẢN GIỮ GẦN MỘT NỬA TÀI SẢN Ở TIỀN GỬI, MỸ CHỈ HƠN MỘT PHẦN MƯỜI (21/12/2026). %d cảnh 3D.\n" % n3 +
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
