# -*- coding: utf-8 -*-
# NV1 6/12/2026 06:05 – VIDEO DÀI kênh chính "Thế giới 119 triệu, SJC 136 triệu: mua vàng Tết lúc này trả thêm gì?"
# Bản dài của Shorts kênh phụ (1.000 view) "Mua vàng miếng trả đắt hơn thế giới 22 triệu mỗi lượng?". Góc: CHÊNH LỆCH trong nước – thế giới + chênh mua–bán ở tiệm.
# Không trùng video 6/12 "Vàng rơi gần 30%, giá cả vẫn tăng 4,4%" (không lấy giảm từ đỉnh làm trọng tâm).
# Nguồn (mở trang gốc 6/12/2026; WiData news_feed không có bài khớp):
#  - Báo Lào Cai 4/12/2026 06:00: thế giới 3.734 USD/ounce; tỷ giá bán Vietcombank 26.490 đ/USD; quy đổi khoảng 119,26 triệu/lượng (chưa thuế, phí);
#    (Vòng 1 chấm chéo: tỷ giá 1 nguồn -> ghi 'theo Báo Lào Cai'; số -1,4 triệu 24/8 mâu thuẫn nguồn khác -> chỉ nói 'co về gần 0'; bỏ cảnh TT 56.)
#    SJC 132 – 136 triệu (chênh mua–bán 4 triệu, thu hẹp từ 4,5); SJC bán ra cao hơn thế giới quy đổi khoảng 16,74 triệu (đã thu hẹp so với ngày trước);
#    nhẫn DOJI Hưng Thịnh Vượng 130 – 135; nhẫn trơn PNJ 127 – 132 (cùng số ở Báo Văn hóa 4/12/2026).
#  - Báo Lào Cai 5/12/2026 05:41: SJC 131,5 – 135,5 (giảm 500 nghìn mỗi chiều); vàng miếng SJC cao hơn thế giới quy đổi khoảng 17 triệu (quy đổi theo tỷ giá tự do 26.193).
#  - BBW 3/12/2026: SJC 131 – 135,5; cao hơn thế giới quy đổi 18,476 triệu (chỉ dùng đối chiếu, không lên màn).
#  - Báo Lào Cai 28/3/2026: SJC 169,8 – 172,8; thế giới 4.493 USD (6h45), quy đổi khoảng 142,7 triệu; chênh khoảng 30 triệu/lượng.
#  - VTC News 25/8/2026: sáng 24/8 SJC 147 – 150, Kitco 4.638 USD; trong nước THẤP hơn thế giới quy đổi khoảng 1,4 triệu (21/8 thấp hơn khoảng 800 nghìn) – SỐ −1,4 ĐÃ BỎ, KHÔNG DÙNG (mâu thuẫn nguồn khác);
#    tháng 3/2026 chênh kỷ lục 30 triệu; 5 năm qua chênh bình quân khoảng 11–12 triệu; hơn 13 năm Nghị định 24/2012 NHNN độc quyền sản xuất vàng miếng,
#    kiểm soát chặt nhập khẩu nguyên liệu, nguồn cung hạn chế; NĐ 232/2025 hiệu lực 10/10/2025 chấm dứt cơ chế này; "từ đầu năm 2026 nhiều DN, TCTD
#    đủ điều kiện đã được cấp phép nhập khẩu nguyên liệu và sản xuất vàng miếng". Nguyên nhân tháng 8 (chuyên gia): người bán tăng, cầu yếu...
#  - VnBusiness 17/12/2025: ngưỡng vốn sản xuất vàng miếng – DN 1.000 tỷ, ngân hàng 50.000 tỷ; chuyên gia: nguồn cung hạn chế, thị trường tập trung ít đơn vị.
#  - VnBusiness 29/12/2025 (họp báo NHNN 29/12): 9 hồ sơ xin cấp phép sản xuất vàng miếng; phải được cấp phép sản xuất trước khi xét nhập khẩu;
#    hằng năm NHNN xem xét cấp phép nhập khẩu vàng nguyên liệu vào thời điểm 15/12.
#  - VnEconomy 13/1/2026: hai ngân hàng niêm yết vàng miếng 9999 thương hiệu riêng (số ít trong 23 đơn vị niêm yết trên web NHNN).
#  - VNBA 28/10/2026 + 24HMoney 29/10/2026: Thông tư 56/2026/TT-NHNN, từ 19/10/2026 thời hạn cấp phép xuất/nhập khẩu vàng nguyên liệu 15 -> 10 ngày làm việc;
#    phạm vi là DN khai thác vàng (tự khai thác/đầu tư khai thác ở nước ngoài) -> tác động nguồn cung gián tiếp (24HMoney).
#  - LẦN TRƯỚC – VnExpress 6/6/2024: so với lúc vàng lập đỉnh 10/5/2024 chênh 18–20 triệu; 3/6 (ngày đầu ngân hàng và SJC bán vàng bình ổn) 10 triệu;
#    6/6 còn hơn 4 triệu; SJC 74,98 – 76,98; so với đỉnh hơn 92 triệu giảm 15 triệu (hơn 16%); nhẫn SJC 73,5 – 75,1.
#    SGGP 23/7/2024: Phó Thống đốc Thường trực NHNN – chênh còn khoảng hơn 5 triệu/lượng.
# Số tự tính (python):
#  - Quy đổi: 3.734 × 37,5/31,1035 × 26.490 = 119,26 triệu/lượng (khớp báo). 136 − 119,26 = 16,74; nhẫn: 135 − 119,26 = 15,74; 132 − 119,26 = 12,74.
#  - Oanh (giả định): 300 triệu -> 2 lượng SJC × 136 = 272 triệu, còn 28 triệu; phần trên giá thế giới quy đổi: 2 × 16,74 = 33,48 triệu (chưa trừ thuế phí).
#  - Bán lại ngay: 2 × (136 − 132) = 8 triệu (gần 3% của 272).
#  - Mẹ chồng (giả định): mua 1 lượng 28/3/2026 giá 172,8; 24/8 tiệm mua 147 -> mất 25,8 triệu/lượng (−14,9%) trong khi thế giới 4.493 -> 4.638 (+3,2%).
#  - 2024: mua đỉnh hơn 92 triệu (10/5) -> 6/6 bán lại 74,98 -> mất khoảng 17 triệu/lượng.
# Oanh, Thịnh, mẹ chồng là nhân vật hư cấu; số tiền nhà Oanh là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261206_0605'
KEY = 'CH1412VS'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
CAM = {'pk': {'from': [[1.0, 1.3, 2.6], [1.0, 0.9, -1.8], 38], 'to': [[1.0, 1.25, 2.0], [1.0, 0.9, -1.8], 33]},
       'vp': {'from': [[0.9, 1.5, 4.4], [0.3, 1.3, -1.0], 44], 'to': [[0.6, 1.45, 3.4], [0.2, 1.35, -1.2], 39]},
       'cf': {'from': [[-27.4, 1.5, 2.3], [-27.7, 0.8, 5.2], 42], 'to': [[-27.6, 1.42, 3.0], [-27.7, 0.8, 5.2], 38]}}
SET = {'pk': 'phongkhach', 'vp': 'vanphong', 'cf': 'cafevh'}
POS = {'pk': ([0.35, 0, -1.85], [1.65, 0, -1.85]), 'vp': ([-0.7, 0, 0.5], [0.9, 0, 0.7]), 'cf': ([-28.25, 0.15, 5.2], [-27.15, 0.15, 5.2])}
def D3(t, a, b, label, cap, say, nguoc=False, **kw):
    cam = CAM[t] if not nguoc else {'from': CAM[t]['to'], 'to': CAM[t]['from']}
    cast = []
    for p, x in zip(POS[t], (a, b)):
        if not x: continue
        c = {'a': x[0], 'p': p, 'act': x[1], 'expr': x[2]}
        if t in ('pk', 'cf'): c['ngoi'] = True
        else: c['side'] = -1
        cast.append(c)
    return dict(k='3d', set=SET[t], light='day', cam=cam, label=label, cast=cast, cap=cap, cols=CC, say=say, **kw)

OANH = ('trang', 'noi', 'worried'); OANH_S = ('trang', 'noi', 'smile'); OANH_R = ('trang', 'noi', 'relief'); OANH_DT = ('trang', 'dienthoai', 'worried')
THINH = ('hung', 'noi', 'smile'); THINH_W = ('hung', 'noi', 'worried'); THINH_R = ('hung', 'noi', 'relief')
HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('SÁNG 4/12: THẾ GIỚI 119,26 TR', 'SJC BÁN RA 136 TRIỆU'), cols=CR, noti=dict(gio='06:10', ngay='Thứ Sáu 4/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Lào Cai · 4/12/2026', 'Vàng thế giới quy đổi khoảng 119,26 triệu đồng/lượng, chưa gồm thuế, phí', V_),
        ('Tin tức', 'Tóm tắt theo Báo Lào Cai · 4/12/2026', 'Vàng miếng SJC bán ra 136 triệu đồng/lượng', R_)]),
      say=("Nếu anh chị mua một lượng vàng miếng hôm nay, anh chị đang trả cho vàng, hay trả cho thứ gì khác nữa? "
           "Sáng thứ Sáu, mùng bốn tháng mười hai, giá vàng thế giới quy đổi ra tiền Việt khoảng một trăm mười chín triệu đồng một lượng. "
           "Cùng buổi sáng ấy, vàng miếng SJC bán ra một trăm ba mươi sáu triệu.")),
 dict(k='bignum', short=True, anh=HCM, cap=('CÙNG MỘT LƯỢNG VÀNG', 'ĐẮT HƠN GẦN 17 TRIỆU'), cols=CR,
      value=16.74, fmt='{:.2f}', unit=' TRIỆU', top='VÀNG MIẾNG SJC CAO HƠN GIÁ THẾ GIỚI QUY ĐỔI · MỖI LƯỢNG · SÁNG 4/12/2026',
      sub='Báo Lào Cai 4/12/2026 · giá thế giới quy đổi chưa gồm thuế, phí', col=R_,
      say=("Cùng một lượng vàng, mua trong nước đắt hơn gần mười bảy triệu đồng. Gần mười bảy triệu ấy là gì, và ai từng trả nó rồi mất luôn phần đó? "
           "Cuối phim có phép thử năm phút để anh chị tự soi.")),
 D3('pk', OANH_DT, THINH, 'SÁNG THỨ SÁU · NHÀ CHỊ OANH, BIÊN HÒA', ('CHỊ OANH, 39 TUỔI', 'ĐỊNH ĐỔI 300 TRIỆU RA VÀNG'),
    ("Em, Huy Nguyễn, kể chuyện chị Oanh. Nhân vật hư cấu, số liệu thật. Oanh ba mươi chín tuổi, bán quần áo online ở Biên Hòa. "
     "Chị dành dụm được ba trăm triệu đồng. Chị định đổi hết ra vàng trước Tết, vì nghe người ta bảo Tết mua vàng lấy hên. "
     "Chồng chị, anh Thịnh, gật đầu ngay.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Bảng giá có hai cột số', V_), ('2. Tờ hóa đơn tháng Ba của mẹ', V_), ('3. Dòng chữ nhỏ cuối mẩu tin', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, tấm bảng giá vàng có hai cột số, mà Oanh chỉ nhìn một cột. "
           "Hai, tờ hóa đơn mua vàng hồi tháng Ba của mẹ chồng chị. Ba, một dòng chữ nhỏ ở cuối mẩu tin sáng nay.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Ba trăm triệu và hai lượng vàng', cap=('300 TRIỆU ĐỔI 2 LƯỢNG SJC', 'CÒN 28 TRIỆU SẮM TẾT'), cols=CC, moc=True, giay=dict(
        tieu_de='KẾ HOẠCH CỦA CHỊ OANH (VÍ DỤ GIẢ ĐỊNH)', so='Giá bán ra SJC 4/12/2026 · Báo Lào Cai', dau='VÍ DỤ', dieu=[
        ('Tiền tiết kiệm', '300 TRIỆU'), ('Mua 2 lượng SJC, giá 136', '272 TRIỆU'), ('Còn lại để sắm Tết', '28 TRIỆU')]),
      say=("Giá bán ra là giá tiệm bán cho mình. Oanh ghi vào sổ bán hàng. Hai lượng vàng miếng, mỗi lượng một trăm ba mươi sáu triệu, hết hai trăm bảy mươi hai triệu đồng. "
           "Còn hai mươi tám triệu để sắm Tết. Chiều mai chị đi mua.")),
 D3('pk', THINH, OANH, 'SÁNG THỨ SÁU · PHÒNG KHÁCH', ('"VÀNG Ở ĐÂU', 'CHẲNG LÀ VÀNG"'),
    ("Thịnh đọc lại mẩu tin trên điện thoại của vợ, rồi nhíu mày: sao thế giới có một trăm mười chín triệu, mình lại mua một trăm ba mươi sáu? "
     "Oanh xua tay: vàng ở đâu chẳng là vàng, chắc báo tính khác thôi anh."), nguoc=True),
 dict(k='giay', cap=('GIÁ THẾ GIỚI QUY ĐỔI', 'TÍNH THẾ NÀO?'), cols=CC, moc=True, giay=dict(
        tieu_de='QUY ĐỔI GIÁ VÀNG THẾ GIỚI RA MỘT LƯỢNG', so='Số liệu Báo Lào Cai 4/12/2026 · em tính lại', dau='CÁCH TÍNH', dieu=[
        ('Vàng thế giới', '3.734 USD/OUNCE'), ('Một lượng so với một ounce', '37,5 GAM CHIA 31,1035 GAM'), ('Tỷ giá bán VCB (theo Báo Lào Cai)', '26.490 ĐỒNG/USD'), ('Ra một lượng', 'KHOẢNG 119,26 TRIỆU')]),
      say=("Em tính lại. Giá thế giới niêm yết bằng đô la cho một ounce, nhẹ hơn một lượng vàng của mình. Báo đổi giá một ounce ra giá một lượng, "
           "rồi nhân với tỷ giá bán, tức giá ngân hàng bán ra một đô la. Em tính theo tỷ giá báo dùng thì khớp với số báo đưa. Các con số cụ thể anh chị xem trên thẻ.")),
 dict(k='bars', anh=HCM, cap=('NHẪN CŨNG CAO HƠN THẾ GIỚI', 'NHƯNG THẤP HƠN VÀNG MIẾNG'), cols=CR, moc=True,
      top='GIÁ BÁN RA MỘT LƯỢNG, TRIỆU ĐỒNG · SÁNG 4/12/2026 · BÁO LÀO CAI',
      bars=[('Thế giới quy đổi', 119.26, G_, '119,26'), ('Nhẫn 9999', 133.5, V_, '132 đến 135'), ('Vàng miếng SJC', 136, R_, '136')],
      say=("Đặt cạnh nhau: vàng nhẫn ở hai thương hiệu lớn bán từ một trăm ba mươi hai đến một trăm ba mươi lăm triệu. Vàng miếng cao nhất.")),
 dict(k='bignum', short=True, anh=HN, cap=('2 LƯỢNG CỦA OANH', 'TRẢ HƠN GIÁ THẾ GIỚI 33 TRIỆU'), cols=CR, moc=True,
      value=33.48, fmt='{:.2f}', unit=' TRIỆU', top='PHẦN TRẢ CAO HƠN GIÁ THẾ GIỚI QUY ĐỔI · 2 LƯỢNG SJC · EM TỰ TÍNH',
      sub='2 × (136 − 119,26) · chưa trừ thuế, phí · Báo Lào Cai 4/12/2026', col=R_,
      say=("Điều này nghĩa là gì với túi tiền anh chị? Với hai lượng của Oanh, phần trả cao hơn giá thế giới quy đổi là hơn ba mươi ba triệu đồng. "
           "Nhiều hơn cả khoản chị để dành sắm Tết.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Vì sao vàng trong nước đắt hơn?', cap=('HƠN 13 NĂM: VÀNG MIẾNG', 'DO NHÀ NƯỚC ĐỘC QUYỀN'), cols=CC, moc=True, giay=dict(
        tieu_de='VÌ SAO VÀNG MIẾNG CHÊNH VỚI THẾ GIỚI?', so='VTC News 25/8/2026 · VnBusiness 29/12/2025', dau='TIN THẬT', dieu=[
        ('Nghị định 24/2012', 'NHÀ NƯỚC ĐỘC QUYỀN VÀNG MIẾNG'), ('Nhập khẩu vàng nguyên liệu', 'KIỂM SOÁT CHẶT'), ('Nghị định 232/2025', 'BỎ ĐỘC QUYỀN TỪ 10/10/2025')]),
      say=("Vì sao vàng trong nước đắt hơn? Theo báo VTC, hơn mười ba năm, Ngân hàng Nhà nước độc quyền sản xuất vàng miếng SJC và kiểm soát chặt việc nhập vàng nguyên liệu, tức vàng thô để đúc thành miếng. "
           "Nguồn cung hạn chế, nên khoảng chênh từng rất lớn. Từ ngày mười tháng mười năm ngoái, Nghị định hai trăm ba mươi hai chấm dứt cơ chế ấy.")),
 dict(k='call', cap=('"THÁNG BA MẸ MUA', 'MỘT LƯỢNG ĐÓ CON"'), cols=CC, moc=True, call=dict(ten='Mẹ chồng', phu='Gọi video', mau=V_, loi=[
        'Tháng Ba mẹ mua một lượng', 'Hóa đơn mẹ còn cất kỹ', 'Đợt đó ai cũng đi mua']),
      say=("Trưa thứ Sáu, mẹ chồng gọi video. Nghe Oanh định mua vàng, bà lục tủ, giơ lên tờ hóa đơn: hồi tháng Ba bà cũng mua một lượng, đợt đó ai cũng đi mua. "
           "Rồi bà kể chuyện tháng Tám mang vàng ra tiệm hỏi giá. Oanh nghe, mặt chùng xuống.")),
 dict(k='noti', cap=('BỎ ĐỘC QUYỀN RỒI', 'SAO VẪN CHÊNH?'), cols=CC, moc=True, noti=dict(gio='21:20', ngay='Thứ Sáu 4/12', items=[
        ('Tin tức', 'Tóm tắt theo VnBusiness · 29/12/2025', 'NHNN nhận 9 hồ sơ xin sản xuất vàng miếng; phải có phép sản xuất trước khi xét nhập khẩu', V_),
        ('Tin tức', 'Tóm tắt theo VnEconomy · 13/1/2026', 'Hai ngân hàng niêm yết vàng miếng 9999 thương hiệu riêng', G_)]),
      say=("Tối đó Thịnh đọc tiếp. Cuối năm ngoái, Ngân hàng Nhà nước nhận chín hồ sơ xin sản xuất vàng miếng. Phải được phép sản xuất trước, rồi mới được xét nhập vàng nguyên liệu, "
           "việc này thường xem xét vào giữa tháng mười hai hằng năm. Tháng một năm nay, đã có hai ngân hàng niêm yết vàng miếng thương hiệu riêng.")),
 D3('pk', THINH_W, OANH, 'TỐI THỨ SÁU · PHÒNG KHÁCH', ('"CỬA ĐÃ MỞ', 'MÀ VÀNG CHƯA VỀ NHIỀU"'),
    ("Thịnh đặt điện thoại xuống, nói với vợ: cửa đã mở, nhưng không mở cho tất cả. Muốn sản xuất vàng miếng, doanh nghiệp cần vốn ít nhất một nghìn tỷ đồng, ngân hàng cần năm mươi nghìn tỷ. "
     "Cuối năm ngoái, các chuyên gia được báo hỏi vẫn nói nguồn cung còn hạn chế. Còn vì sao lúc này khoảng chênh cao như vậy, các bài anh đọc chưa nói rõ. "
     "Oanh vẫn nghĩ khác: chênh thì chênh, giá vàng Tết năm nào chẳng lên.")),
 # ---- Chương 3
 dict(k='noti', ch='Chương 3 – Giá giảm, khoảng chênh còn lớn', cap=('GIÁ BÁN RA GIẢM NỬA TRIỆU', 'TỶ GIÁ TỰ DO: CHÊNH 17 TRIỆU'), cols=CR, moc=True, noti=dict(gio='06:00', ngay='Thứ Bảy 5/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Lào Cai · 5/12/2026', 'Vàng miếng SJC bán ra 135,5 triệu, giảm 500 nghìn đồng/lượng', V_),
        ('Tin tức', 'Tóm tắt theo Báo Lào Cai · 5/12/2026', 'Vàng miếng SJC cao hơn thế giới quy đổi khoảng 17 triệu đồng/lượng (quy đổi theo tỷ giá tự do)', R_)]),
      say=("Sáng thứ Bảy, giá bán ra giảm năm trăm nghìn, còn một trăm ba mươi lăm triệu năm trăm nghìn đồng. "
           "Cùng mẩu tin, báo tính theo tỷ giá thị trường tự do, khác cách tính hôm trước, ra vàng miếng cao hơn thế giới khoảng mười bảy triệu đồng. Giá bán ra giảm, nhưng khoảng chênh còn lớn.")),
 dict(k='giay', ch='Chương 4 – Lần trước: mùa hè 2024', cap=('THÁNG 5/2024: CAO HƠN', 'THẾ GIỚI 18 ĐẾN 20 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC: KHOẢNG CHÊNH NĂM 2024', so='VnExpress 6/6/2024', dau='LẦN TRƯỚC', dieu=[
        ('10/5/2024, vàng lập đỉnh', 'CHÊNH 18 ĐẾN 20 TRIỆU'), ('3/6, bắt đầu bán bình ổn', 'CHÊNH 10 TRIỆU'), ('6/6, ngày thứ tư bán', 'CÒN HƠN 4 TRIỆU')]),
      say=("Chuyện này từng xảy ra. Ngày mười tháng năm, năm hai nghìn không trăm hai mươi tư, vàng miếng lập đỉnh, cao hơn thế giới từ mười tám đến hai mươi triệu đồng một lượng. "
           "Từ ngày ba tháng sáu, các ngân hàng thương mại nhà nước và SJC bán vàng bình ổn, tức Nhà nước đưa vàng ra bán để kéo giá xuống. Sau bốn ngày bán bình ổn, khoảng chênh còn hơn bốn triệu.")),
 dict(k='bignum', short=True, anh=HN, cap=('MUA ĐỈNH 10/5/2024', 'CHƯA ĐẦY THÁNG, MẤT 17 TRIỆU'), cols=CR, moc=True,
      value=17, fmt='{:.0f}', unit=' TRIỆU', top='MUA LÚC ĐỈNH HƠN 92 TRIỆU, BÁN LẠI 6/6/2024 GIÁ 74,98 TRIỆU · MỖI LƯỢNG · EM TỰ TÍNH',
      sub='VnExpress 6/6/2024 · khoảng 17 triệu', col=R_,
      say=("Người mua lúc đỉnh, hơn chín mươi hai triệu đồng mỗi lượng, đến ngày sáu tháng sáu mang ra bán thì tiệm mua lại chưa tới bảy mươi lăm triệu. "
           "Mất khoảng mười bảy triệu mỗi lượng, chưa tới một tháng.")),
 dict(k='checklist', anh=HCM, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: chênh trên 15 triệu', V_), ('Giống: nhẫn rẻ hơn vàng miếng', V_), ('Khác: 2024 Nhà nước bán ra', G_), ('Khác: nay có vàng miếng mới', G_)],
      say=("So với lần trước, hai điểm giống: vàng miếng cao hơn thế giới trên mười lăm triệu đồng mỗi lượng, và nhẫn rẻ hơn vàng miếng. "
           "Hai điểm khác: năm hai nghìn không trăm hai mươi tư, Nhà nước trực tiếp đưa vàng ra bán. Còn nay đã có vàng miếng thương hiệu khác ngoài SJC.")),
 D3('cf', OANH, THINH_W, 'CHIỀU THỨ BẢY · QUÁN CÀ PHÊ', ('"GIỜ MUA HAY ĐỢI?', 'ĐI HỎI CHO RÕ ĐÃ"'),
    ("Chiều thứ Bảy, hai vợ chồng ngồi quán cà phê gần nhà, chưa đi tiệm vàng. Oanh hỏi: giờ mua hay đợi? "
     "Thịnh nói không biết, nhưng hai trăm bảy mươi hai triệu thì phải hỏi cho rõ đã. Anh nhắn hẹn em ngay chiều hôm đó.")),
 # ---- Chương 5
 D3('vp', HUY, OANH, 'CHIỀU THỨ BẢY · VĂN PHÒNG', ('"EM CHỈ HỎI', 'MUA LÚC NÀY CÓ THIỆT?"'),
    ("Oanh ghé văn phòng em. Chị hỏi: em không hỏi giá sẽ lên hay xuống, em chỉ hỏi mua lúc này có thiệt gì không. "
     "Em nói em không đoán giá, nhưng ba chi tiết chị kể đã có câu trả lời, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, OANH, 'CHI TIẾT 1 · HAI CỘT SỐ', ('CHI TIẾT 1: CỘT MUA VÀO', 'BÁN LẠI NGAY MẤT 8 TRIỆU'),
    ("Chi tiết một, tấm bảng giá có hai cột. Oanh chỉ nhìn cột bán ra, một trăm ba mươi sáu triệu. Cột bên cạnh là giá tiệm mua lại, một trăm ba mươi hai triệu. "
     "Với hai lượng, nếu mua xong mà cần tiền bán lại ngay, chị mất tám triệu đồng. Vàng nhẫn ở hai thương hiệu lớn còn chênh năm triệu mỗi lượng."), nguoc=True),
 dict(k='giay', short=True, cap=('CHÊNH MUA VÀO – BÁN RA', 'SÁNG 4/12/2026'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ TIỆM MUA VÀO, BÁN RA MỘT LƯỢNG', so='Báo Lào Cai 4/12/2026', dau='TIN THẬT', dieu=[
        ('Vàng miếng SJC', '132 – 136 TRIỆU'), ('Nhẫn tròn 9999 (một thương hiệu)', '130 – 135 TRIỆU'), ('Nhẫn trơn 999.9 (một thương hiệu)', '127 – 132 TRIỆU'), ('2 lượng SJC bán lại ngay', 'MẤT 8 TRIỆU')]),
      say=("Đây là cái giá phải trả ngay khi bước ra khỏi tiệm, chưa cần giá vàng thay đổi.")),
 D3('vp', HUY, OANH, 'CHI TIẾT 2 · TỜ HÓA ĐƠN THÁNG BA', ('CHI TIẾT 2: THÁNG BA', 'CHÊNH VỚI THẾ GIỚI 30 TRIỆU'),
    ("Chi tiết hai, tờ hóa đơn tháng Ba của mẹ chồng. Em giả định bà mua ngày hai mươi tám tháng ba, giá một trăm bảy mươi hai triệu tám trăm nghìn. "
     "Sáng hôm ấy, theo báo, vàng miếng cao hơn thế giới khoảng ba mươi triệu đồng một lượng.")),
 dict(k='bars', anh=HCM, cap=('TÍNH BẰNG ĐÔ LA, THẾ GIỚI +3,2%', 'TIỆM MUA LẠI THẤP HƠN 25,8 TR'), cols=CR, moc=True,
      top='LƯỢNG VÀNG CỦA MẸ CHỒNG (GIẢ ĐỊNH), TRIỆU ĐỒNG · MUA 28/3 (BÁO LÀO CAI 28/3/2026) · MUA LẠI TRONG NGÀY 24/8 (VTC NEWS 25/8/2026)',
      bars=[('Mua 28/3', 172.8, V_, '172,8'), ('Mua lại 24/8', 147, R_, '147')],
      say=("Đến ngày hai mươi tư tháng tám, giá vàng thế giới tính bằng đô la còn cao hơn hôm bà mua khoảng ba phẩy hai phần trăm. Vậy mà trong ngày ấy, tiệm mua lại một trăm bốn mươi bảy triệu. "
           "Bà mất hai mươi lăm triệu tám trăm nghìn đồng một lượng, dù vàng thế giới tăng.")),
 D3('vp', HUY, OANH, 'CHI TIẾT 3 · DÒNG CHỮ NHỎ', ('CHI TIẾT 3: "CHƯA GỒM THUẾ, PHÍ"', 'THÁNG 8: CHÊNH CO VỀ GẦN 0'),
    ("Chi tiết ba, dòng chữ nhỏ cuối mẩu tin: giá quy đổi chưa gồm thuế, phí. Nhiều người nghĩ cả mười bảy triệu là thuế phí, không tránh được. "
     "Nhưng đến cuối tháng tám, có báo tính vàng trong nước gần bằng, thậm chí có lúc thấp hơn thế giới quy đổi. "
     "Nếu cả mười bảy triệu là thuế phí, tháng tám đã không thể về gần không."), nguoc=True),
 D3('vp', HUY, OANH, 'CHI TIẾT 3 · KHOẢNG CHÊNH LÊN XUỐNG', ('THÁNG 8 CO VỀ GẦN 0', 'THÁNG 12 LÊN LẠI KHOẢNG 17 TRIỆU'),
    ("Theo cố vấn cấp cao Hội đồng Vàng thế giới tại Việt Nam, được báo VTC dẫn, tháng tám chênh co lại vì người bán tăng trong khi sức mua yếu. "
     "Đến tháng mười hai, chênh lại lên khoảng mười bảy triệu, báo chưa nói rõ vì sao. "
     "Nghĩa là khoảng chênh lên xuống, không ai hứa nó đứng yên. Người trả nó lúc cao có thể mất phần đó.")),
 dict(k='checklist', anh=HN, cap=('LỜI GIẢI', 'TRẢ CHO VÀNG VÀ KHOẢNG CHÊNH'), cols=CC, moc=True,
      items=[('Cột mua vào: mất ngay khi bán', V_), ('Chênh lúc mua có thể biến mất', V_), ('Thuế phí không giải thích hết', V_)],
      say=("Ghép lại, mua vàng miếng là trả cho ba thứ: giá vàng thế giới, chênh mua bán ở tiệm, và chênh với thế giới. Hai thứ sau có thể mất, kể cả khi vàng thế giới tăng.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà Oanh', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO 300 TRIỆU CỦA OANH'), cols=CC, moc=True,
      cards=[('ĐƯỜNG 1', 'Mua để đeo, để biếu', 'Vài chỉ nhẫn, đủ dùng Tết'), ('ĐƯỜNG 2', 'Muốn giữ vàng lâu', 'Soi chênh trước mỗi lần mua'), ('ĐƯỜNG 3', 'Tiền cần trong năm', 'Để ở kênh rút được ngay')],
      say=("Ba con đường, em không khuyên mua hay bán. Một, mua để đeo hay biếu thì vài chỉ nhẫn là đủ, nhẫn hôm ấy chênh ít hơn vàng miếng. "
           "Hai, muốn giữ vàng lâu thì so chênh trước mỗi lần mua. "
           "Ba, vốn nhập hàng thì để ở chỗ rút được ngay.")),
 dict(k='chat', cap=('NHẪN BIẾU MẸ', 'CÒN LẠI LÀM VỐN NHẬP HÀNG'), cols=CC, moc=True, chat=dict(ten='Anh Thịnh', tv='Đang hoạt động', gio='19:40', mau=G_, msgs=[
        ('me', 'Anh ơi, em không mua 2 lượng nữa'),
        ('me', 'Mua vài chỉ nhẫn biếu mẹ, còn lại để vốn'),
        ('Anh Thịnh', 'Ừ, mỗi lần mua thì so chênh trước')]),
      say=("Tối thứ Bảy, Oanh nhắn chồng: em không mua hai lượng nữa. Chị định mua vài chỉ nhẫn để biếu mẹ dịp Tết, phần lớn còn lại giữ làm vốn nhập hàng. "
           "Thịnh trả lời: ừ, lần nào mua thì so chênh trước.")),
 D3('pk', OANH_R, THINH_R, 'TỐI CHỦ NHẬT · PHÒNG KHÁCH', ('KHÔNG ĐOÁN GIÁ VÀNG', 'CHỈ ĐO PHẦN TRẢ THÊM'),
    ("Tối Chủ Nhật, Oanh gạch dòng hai lượng vàng miếng trong sổ bán hàng. Chị viết thêm một dòng nhỏ: trước khi mua, xem hai cột số và giá thế giới quy đổi. "
     "Thịnh cười, bảo vợ: dòng chữ nhỏ lần này là của em đó.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'MÌNH TRẢ THÊM BAO NHIÊU?'), cols=CC, moc=True,
      items=[('A. Cao hơn thế giới dưới 5 triệu', G_), ('B. Cao hơn 5 đến 15 triệu', V_), ('C. Cao hơn trên 15 triệu', R_)],
      say=("Phép thử cho nhà mình. Lúc anh chị xem video, khoảng chênh có thể đã khác sáng mùng bốn, nhưng cách soi thì vẫn vậy. Hôm định mua, lấy giá bán ra của loại vàng định chọn, trừ giá thế giới quy đổi báo đưa cùng ngày. "
           "A, cao hơn dưới năm triệu đồng mỗi lượng. B, từ năm triệu đến mười lăm triệu. C, trên mười lăm triệu. "
           "Đây là mốc em tự đặt để soi, không phải lời khuyên mua bán. Ở mức C, phần trả thêm có thể mất.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KHI MUA VÀNG TẾT'), cols=CC, moc=True,
      items=[('Chênh trong nước với thế giới', V_), ('Chênh mua vào, bán ra ở tiệm', V_), ('Mốc xét nhập khẩu vàng 15/12', V_)],
      say=("Ba điều nên theo dõi. Một, khoảng chênh trong nước với thế giới quy đổi, báo đưa gần như mỗi sáng. "
           "Hai, chênh mua vào bán ra ở tiệm, nới ra hay thu hẹp. "
           "Ba, mốc giữa tháng mười hai, khi Ngân hàng Nhà nước thường xem xét cấp phép nhập khẩu vàng nguyên liệu.")),
 D3('pk', OANH_S, THINH, 'KẾT · PHÒNG KHÁCH', ('VÀNG Ở ĐÂU CŨNG LÀ VÀNG', 'NHƯNG GIÁ THÌ KHÔNG'),
    ("Oanh nhắc lại câu chị nói hôm thứ Sáu: vàng ở đâu chẳng là vàng. Chị cười: đúng là vàng thì như nhau, nhưng giá thì khác nhau. "
     "Phần khác nhau ấy, giờ chị biết đo trước khi trả."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('GIÁ VÀNG, TỶ GIÁ, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Giá vàng, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin giá vàng và vĩ mô em cập nhật mỗi ngày trên web chứng khoán Huy Nguyễn chấm com. Cần tính khoảng chênh, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'MÌNH TRẢ THÊM BAO NHIÊU?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: lần gần nhất anh chị mua vàng, giá cao hơn thế giới quy đổi ở mức nào? A, dưới năm triệu đồng mỗi lượng. B, từ năm triệu đến mười lăm triệu. Hay C, trên mười lăm triệu? "
           "Nhà nào chưa rõ thì kể em nghe ngày mua và giá mua, em tính cùng.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Thế Giới 119 Triệu, SJC 136 Triệu: Mua Vàng Tết Trả Thêm Gì?'
MT = ("Sáng 4/12/2026: vàng thế giới quy đổi khoảng 119,26 triệu đồng/lượng (chưa gồm thuế, phí), vàng miếng SJC bán ra 136 triệu. Chị Oanh, bán quần áo online ở Biên Hòa, định đổi 300 triệu tiết kiệm ra 2 lượng vàng miếng mua Tết. "
      "Phần trả thêm so với thế giới là gì, vì sao có, và ai từng trả nó rồi mất? Ba chi tiết, một lần trước (mùa hè 2024) và một phép thử 5 phút. "
      "Oanh, anh Thịnh, mẹ chồng là nhân vật hư cấu; số liệu là thật. Video không khuyên mua hay bán vàng.\n\n"
      "Nguồn số liệu:\n"
      "• Báo Lào Cai 4/12/2026: vàng thế giới 3.734 USD/ounce; tỷ giá bán Vietcombank 26.490 đồng/USD (theo Báo Lào Cai, chưa kiểm chéo nguồn thứ hai); quy đổi khoảng 119,26 triệu đồng/lượng, chưa gồm thuế, phí; SJC 132 – 136 triệu; SJC bán ra cao hơn thế giới quy đổi khoảng 16,74 triệu; nhẫn DOJI 130 – 135; nhẫn trơn PNJ 127 – 132\n"
      "• Báo Lào Cai 5/12/2026: SJC 131,5 – 135,5 triệu (giảm 500 nghìn); vàng miếng SJC cao hơn thế giới quy đổi khoảng 17 triệu đồng/lượng (quy đổi theo tỷ giá tự do 26.193)\n"
      "• Báo Lào Cai 28/3/2026: SJC 169,8 – 172,8 triệu; thế giới 4.493 USD/ounce; chênh với thế giới khoảng 30 triệu đồng/lượng\n"
      "• VTC News 25/8/2026: trong ngày 24/8 SJC 147 – 150 triệu (giá mua lại 147), thế giới 4.638 USD/ounce; báo tính trong nước thấp hơn thế giới quy đổi (các báo tính khác nhau vài triệu, nên video chỉ nói chênh co về gần 0); chuyên gia (cố vấn cấp cao Hội đồng Vàng thế giới tại VN): người bán tăng, cầu yếu; hơn 13 năm theo Nghị định 24/2012 Ngân hàng Nhà nước độc quyền sản xuất vàng miếng SJC, kiểm soát chặt nhập khẩu vàng nguyên liệu; Nghị định 232/2025 (hiệu lực 10/10/2025) chấm dứt cơ chế này\n"
      "• VnBusiness 17/12/2025: vốn tối thiểu sản xuất vàng miếng – doanh nghiệp 1.000 tỷ, ngân hàng 50.000 tỷ đồng; chuyên gia: nguồn cung hạn chế, thị trường tập trung\n"
      "• VnBusiness 29/12/2025 (họp báo NHNN): 9 hồ sơ xin cấp phép sản xuất vàng miếng; phải được phép sản xuất trước khi xét nhập khẩu; NHNN xem xét cấp phép nhập khẩu vàng nguyên liệu hằng năm vào thời điểm 15/12\n"
      "• VnEconomy 13/1/2026: hai ngân hàng niêm yết vàng miếng 9999 thương hiệu riêng\n"
      ""
      "• Lần trước – VnExpress 6/6/2024: ngày 10/5/2024 vàng lập đỉnh (hơn 92 triệu), chênh với thế giới 18–20 triệu; 3/6 các ngân hàng và SJC bắt đầu bán vàng bình ổn, chênh 10 triệu; 6/6 còn hơn 4 triệu, SJC 74,98 – 76,98, nhẫn 73,5 – 75,1; \n"
      "• Em tự tính: 3.734 × 37,5/31,1035 × 26.490 ≈ 119,26 triệu/lượng; 136 − 119,26 = 16,74; 2 lượng: 2 × 16,74 ≈ 33,48 triệu; bán lại ngay 2 × (136 − 132) = 8 triệu; "
      "2024: hơn 92 − 74,98 ≈ 17 triệu/lượng; mẹ chồng (giả định mua 28/3/2026): 172,8 − 147 = 25,8 triệu/lượng, trong khi thế giới 4.493 → 4.638 USD (+3,2%). "
      "Ví dụ giả định nhà Oanh: 300 triệu, 2 lượng × 136 = 272 triệu, còn 28 triệu. Mốc A/B/C (5 và 15 triệu/lượng) là mốc tự đặt để soi.\n\n"
      "Giá vàng, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính khoảng chênh cho món tiền nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-14', gio_goi_y='20:00', gio='20:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Số giá vàng ngày 4/12/2026; nếu đăng muộn quá 2 tuần cần cập nhật số chênh mới (tiêu đề/bìa)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá vàng hôm nay', 'chênh lệch giá vàng', 'vàng SJC', 'giá vàng thế giới quy đổi', 'vàng nhẫn', 'mua vàng Tết', 'chênh lệch mua bán vàng', 'Nghị định 232', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['119 HAY 136?', 'CÙNG 1 LƯỢNG'], badge='MỖI LƯỢNG, SÁNG 4/12', bia_anh=HCM,
    bia_hook_b=['NHẪN 132', 'MIẾNG 136?'], badge_b='GIÁ BÁN RA, SÁNG 4/12',
    bia_hook_c=['TRẢ ĐẮT HƠN', 'THẾ GIỚI?'], badge_c='PHẦN CHÊNH ĐI ĐÂU?',
    reel_hook='THẾ GIỚI 119 TRIỆU|SJC 136 TRIỆU???',
    fb_post=("Sáng 4/12/2026: vàng thế giới quy đổi khoảng 119,26 triệu/lượng (chưa thuế, phí), vàng miếng SJC bán ra 136 triệu (Báo Lào Cai).\n"
             "👉 Cùng một lượng vàng, trong nước cao hơn gần 17 triệu\n👉 Năm 2024 khoảng chênh từng co từ 18–20 triệu xuống hơn 4 triệu chỉ sau vài tuần\n"
             "Lần gần nhất mua vàng, anh chị trả thêm bao nhiêu so với thế giới?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: THẾ GIỚI 119 TRIỆU, SJC 136 TRIỆU (NV1 6/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
