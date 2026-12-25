# -*- coding: utf-8 -*-
# BIÊN KỊCH 25/12/2026 – VIDEO DÀI kênh chính "Giá Vàng Mỹ 1933: Nộp Lấy 20,67 Đô, Năm Sau 35 Đô, Mất Gì?" (KEY CH3012VM, lô 20261225_0105, đăng thứ Tư 30/12/2026 20:00)
# Đề: MỸ 1933 – dân nộp vàng cho nhà nước. Ông Lộc (63 tuổi, Huế, giữ 5 cây vàng) và cháu nội Nhi. Trung tính, không gieo sợ: Việt Nam KHÔNG có chuyện thu vàng.
# Nguồn (đã mở trang gốc 25/12/2026):
#  - The American Presidency Project (UC Santa Barbara) – Sắc lệnh 6102 ngày 5/4/1933: nộp vàng thỏi, tiền vàng, chứng chỉ vàng chậm nhất 1/5/1933; miễn: tiền vàng + chứng chỉ tới 100 đô/người,
#    xu hiếm của người sưu tầm, vàng dùng cho nghề nghiệp, nghệ thuật; ngân hàng trả lượng tiền tương đương; cố ý vi phạm: phạt tới 10.000 đô hoặc tù tới 10 năm. (Lệnh không nhắc nữ trang.)
#  - Cùng trang – Tuyên bố 2072 ngày 31/1/1934, ký lúc 3 giờ 10 chiều giờ miền Đông; Thông cáo Nhà Trắng cùng ngày: từ 1/2/1934 mua 35 đô/ounce, trừ phí; phần lợi do định giá lại thuộc Bộ Tài chính Mỹ;
#    xưởng đúc KHÔNG được mua vàng giữ trái các lệnh trước.
#  - FRASER (Fed St. Louis), Thông tư 1324 của Fed New York: Lệnh Bộ Tài chính Mỹ 28/12/1933 – nộp ngay mọi tiền vàng, vàng thỏi, chứng chỉ; KHÔNG còn mức 100 đô tiền vàng; chừa xu hiếm, vàng đã chế tác,
#    vàng vụn tới 100 đô/người, vàng thỏi có giấy phép.
#  - Federal Reserve History: "Gold Reserve Act of 1934" (ký 30/1/1934; 20,67 -> 35 đô/ounce; giá trị vàng của đồng đô còn 59%) và "Roosevelt's Gold Program" (đô la gắn vàng 20,67 đô/ounce).
#  - Fed San Francisco, bản tin 1975 (Kurt Dew): công dân Mỹ được giữ vàng lại từ 31/12/1974; Federal Reserve History ghi luật cho phép ký năm 1974.
#  - Người Đưa Tin (Phụ nữ Pháp luật) 24/12/2026, ghi nhận 15h: vàng miếng SJC 131,5 (mua vào) – 135,5 (bán ra) triệu/lượng. Thanh Niên 24/12/2026 (sáng): 130,5 – 134,5, chênh mua bán khoảng 4 triệu/lượng.
#  - Báo Văn hóa 2/1/2026: vàng miếng SJC bán ra 152,8 triệu/lượng.
#  - Tạp chí Ngân hàng 6/2/2026: Điều 4 khoản 1 NĐ 24/2012: quyền sở hữu vàng hợp pháp được công nhận và bảo vệ; mua bán vàng miếng chỉ tại nơi được Ngân hàng Nhà nước cấp phép (Điều 10);
#    NĐ 340/2025 Điều 28: không thanh toán mua bán vàng qua tài khoản theo quy định: phạt 10–20 triệu; bán vàng miếng cho nơi không phép: cảnh cáo, tái phạm 10–20 triệu.
#  - Cổng tỉnh Hưng Yên (NĐ 232/2025, hiệu lực 10/10/2025): chuyển từ cơ chế độc quyền sản xuất vàng miếng sang cấp phép.
#  - NĐ 390/2026/NĐ-CP ngày 16/10/2026, hiệu lực cùng ngày (đọc bản quét ở datafiles.chinhphu.vn) + VOV: mua bán vàng từ 5 triệu đồng/ngày phải thanh toán không dùng tiền mặt (mức cũ 20 triệu). NĐ này sửa khoản 4, 6, 7, 10 Điều 4, không sửa khoản 1.
# Em tự tính (python): 35/20,67 = +69,3%. 10 ounce (GIẢ ĐỊNH): 206,7 đô khi nộp; theo giá mới 350 đô; chênh 143,3 đô.
#   100 đô / 20,67 = 4,84 ounce x 31,1035 g / 37,5 g = 4,01 lượng. 1933 -> 1974 = 41 năm.
#   5 lượng x 135,5 = 677,5 triệu; x 131,5 = 657,5 triệu; chênh 20 triệu. Sổ tiết kiệm 200 triệu (GIẢ ĐỊNH): vàng = 657,5 / 857,5 = 76,7%.
#   Bán ra 152,8 (2/1) -> 135,5 (24/12) = giảm 17,3 triệu/lượng. Mốc A/B/C (20%, 50%) là mốc tự đặt.
# Ông Lộc, Nhi, ông Bửu là nhân vật minh hoạ; 5 cây vàng, sổ 200 triệu là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261225_0105'
KEY = 'CH3012VM'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
CAU1 = 'File:2024-07 Cầu Trường Tiền - Truong Tien Bridge - Huế - img 03.jpg'
CAU2 = 'File:2024-07 Cầu Trường Tiền - Truong Tien Bridge - Huế - img 05.jpg'
SONG = 'File:2024-07 Cầu Trường Tiền - Truong Tien Bridge - Huế - img 12.jpg'
CAPI = 'File:United States Capitol Building.jpg'
FED = 'File:Eccles Building (26088200676).jpg'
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

LOC = 'bohung'; NHI = 'linh'; BUU = 'tu'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='giay', ch='Mở đầu', cap=('NƯỚC MỸ, THỨ HAI 1/5/1933', 'HẠN CUỐI NỘP VÀNG'), cols=CR, giay=dict(
        tieu_de='LỆNH NỘP VÀNG · NƯỚC MỸ 1933', so='Sắc lệnh 6102 ngày 5/4/1933 · The American Presidency Project', dau='TIN CŨ', dieu=[
        ('Hạn cuối', 'THỨ HAI 1/5/1933'), ('Giá nhà nước trả', '20,67 ĐÔ MỖI OUNCE')]),
      say=("Nếu sống ở Mỹ năm một nghìn chín trăm ba mươi ba, bị bảo mang vàng ra đổi lấy tiền giấy, anh chị có đổi không? "
           "Năm ấy, thứ Hai, mồng một tháng Năm, là hạn cuối để người dân nộp vàng cho nhà nước. "
           "Giá trả là hai mươi đô sáu mươi bảy xu một ounce, tức hơn tám chỉ vàng.")),
 dict(k='bignum', short=True, anh=CAPI, cap=('3 GIỜ 10 CHIỀU 31/1/1934', 'MỘT CHỮ KÝ, GIÁ VÀNG ĐỔI HẲN'), cols=CR,
      value=35, fmt='{:.0f}', unit=' ĐÔ', top='GIÁ NHÀ NƯỚC MỸ MUA MỖI OUNCE VÀNG TỪ 1/2/1934',
      sub='Trước đó: 20,67 đô · Thông cáo Nhà Trắng 31/1/1934', col=V_,
      say=("Và đây là cú lật. Chín tháng sau, ba giờ mười phút chiều ngày ba mươi mốt tháng Một, tổng thống Mỹ ký một tờ giấy. "
           "Từ hôm sau, cũng một ounce vàng ấy, nhà nước mua với giá ba mươi lăm đô.")),
 dict(k='text', anh=CAU1, cap=('HUẾ, THÁNG 12/2026', 'VIỆT NAM KHÔNG THU VÀNG'), cols=CC,
      say=("Nói ngay để anh chị yên tâm: Việt Nam hôm nay không có chuyện thu vàng của dân. "
           "Đây là chuyện nước Mỹ hơn chín mươi năm trước. Nhưng nó vừa làm một ông cụ ở Huế mất ngủ.")),
 dict(k='checklist', anh=SONG, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng gạch đỏ trên tờ giấy in', V_), ('2. Con số trên máy tính của Nhi', V_), ('3. Chiếc túi vải của ông Lộc', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, dòng chữ gạch bút đỏ trên một tờ giấy in. "
           "Hai, con số cô cháu nội tên Nhi bấm trên máy tính. Ba, chiếc túi vải của ông Lộc.")),
 # ---- Chương 1
 D3('cf', (LOC, 'noi', 'worried'), (BUU, 'noi', 'smile'), 'SÁNG THỨ BẢY 26/12 · QUÁN CÀ PHÊ VỈA HÈ, HUẾ', ('"BÊN MỸ NGÀY XƯA', 'THU VÀNG CỦA DÂN ĐÓ ÔNG"'),
    ("Sáng thứ Bảy, ông Lộc, sáu mươi ba tuổi, ngồi cà phê vỉa hè với người bạn già tên Bửu. "
     "Ông Bửu kể: bên Mỹ ngày xưa, nhà nước bắt dân nộp vàng. Ông Lộc đặt ly cà phê xuống. Nhà ông đang cất năm cây vàng."),
    ch='Chương 1 – Năm cây vàng của ông Lộc'),
 D3('cf', (LOC, 'noi', 'worried'), (BUU, 'noi', 'smile'), 'SÁNG THỨ BẢY 26/12 · QUÁN CÀ PHÊ VỈA HÈ, HUẾ', ('ÔNG BỬU ĐƯA MỘT TỜ GIẤY IN', 'CÓ DÒNG GẠCH BÚT ĐỎ'),
    ("Ông Bửu rút trong túi áo ra tờ giấy in, bản lệnh cũ bằng tiếng Anh. Có một dòng ai đó gạch bút đỏ. "
     "Ông Lộc không đọc được tiếng Anh. Ông hỏi, dòng này viết gì? Ông Bửu lắc đầu, bảo người ta đưa sao thì đưa lại vậy. Ông Lộc gấp tờ giấy, bỏ vào túi áo, về nhà."), nguoc=True),
 dict(k='chat', cap=('"NHI ƠI, NHÀ MÌNH', 'CÒN NĂM CÂY VÀNG"'), cols=CC, moc=True, chat=dict(ten='Ông nội', tv='Huế', gio='20:10', mau=G_, msgs=[
        ('Ông nội', 'Nhi ơi, bên Mỹ hồi xưa thu vàng của dân'),
        ('Ông nội', 'Nhà mình còn năm cây, có sao không con?'),
        ('me', 'Sáng mai con chạy về với ông nghe'),
        ('Ông nội', 'Ừ, ông cất kỹ trong tủ rồi')]),
      say=("Tối đó, ông nhắn cho Nhi, cháu nội, hai mươi tư tuổi, làm kế toán ở Đà Nẵng. "
           "Ông hỏi: nhà mình còn năm cây vàng, có sao không con? Nhi hẹn sáng mai chạy về.")),
 D3('pk', (LOC, 'noi', 'worried'), (NHI, 'noi', 'smile'), 'SÁNG CHỦ NHẬT 27/12 · NHÀ ÔNG LỘC, HUẾ', ('"NĂM CÂY VÀNG', 'ÔNG ĐỂ DÀNH CẢ ĐỜI"'),
    ("Sáng Chủ nhật, ông Lộc mở tủ gỗ, lấy ra một chiếc túi vải đã sờn. Ông bảo, túi này theo ông mấy chục năm. "
     "Mua vàng ông đeo nó. Hôm nào bán, ông cũng sẽ đeo nó đi. Nhi nhìn chiếc túi, rồi nhìn năm cây vàng gói trong giấy báo: để con về hỏi thử đã, ông nghe.")),
 dict(k='noti', cap=('GIÁ VÀNG MIẾNG 24/12/2026', 'BÁN RA 135,5 TRIỆU/LƯỢNG'), cols=CC, moc=True, noti=dict(gio='09:40', ngay='Chủ nhật 27/12', items=[
        ('Báo Người Đưa Tin', 'Giá vàng miếng, 15h ngày 24/12', 'Bán ra 135,5 triệu đồng mỗi lượng', V_),
        ('Máy tính của Nhi', '5 x 135,5', '677,5 triệu đồng', X_)]),
      say=("Nhi mở báo xem giá chiều ngày hai mươi bốn. Vàng miếng bán ra một trăm ba mươi lăm triệu năm trăm nghìn đồng một lượng. "
           "Cô bấm máy tính: năm cây là sáu trăm bảy mươi bảy triệu năm trăm nghìn đồng. Ông gật gù, ghi con số ấy lên tờ lịch.")),
 dict(k='text', anh=CAU2, cap=('TỜ GIẤY IN, MÁY TÍNH, TÚI VẢI', 'NHI CHỤP LẠI CẢ BA'), cols=CC,
      say=("Trước khi đi, Nhi chụp lại cả ba thứ: tờ giấy in, con số trên máy tính, chiếc túi vải.")),
 # ---- Chương 2
 dict(k='text', ch='Chương 2 – Lần trước: nước Mỹ năm 1933', anh=CAPI, cap=('NƯỚC MỸ ĐẦU NĂM 1933', 'ĐỒNG ĐÔ GẮN CHẶT VỚI VÀNG'), cols=CC, moc=True,
      say=("Vì sao nước Mỹ lại làm thế? Khi ấy, đồng đô la gắn chặt với vàng: cứ hai mươi đô sáu mươi bảy xu thì đổi được một ounce. "
           "Nghĩa là muốn in thêm tiền, nhà nước phải có thêm vàng.")),
 dict(k='text', anh=FED, cap=('VÀNG CHẢY KHỎI NGÂN HÀNG', 'NHÀ NƯỚC BÍ ĐƯỜNG BƠM TIỀN'), cols=CC,
      say=("Kinh tế đang khủng hoảng, người dân lo lắng đi rút vàng về cất. Vàng cứ chảy khỏi ngân hàng, nhà nước càng khó bơm thêm tiền.")),
 dict(k='giay', cap=('NỘP GÌ, NHẬN GÌ?', 'VÀNG ĐỔI LẤY TIỀN GIẤY'), cols=CR, moc=True, giay=dict(
        tieu_de='SẮC LỆNH 6102 · NGÀY 5/4/1933', so='The American Presidency Project (UC Santa Barbara)', dau='TIN CŨ', dieu=[
        ('Phải nộp', 'TIỀN VÀNG, VÀNG THỎI, CHỨNG CHỈ VÀNG'), ('Nhận lại', 'TIỀN GIẤY TƯƠNG ĐƯƠNG'), ('Cố ý vi phạm', 'PHẠT TỚI 10.000 ĐÔ, TÙ TỚI 10 NĂM')]),
      say=("Lệnh yêu cầu nộp tiền vàng, vàng thỏi và chứng chỉ vàng, tức tờ giấy đổi ra được vàng. "
           "Ngân hàng trả lại đúng bằng ấy tiền giấy. Ai cố ý vi phạm có thể bị phạt tới mười nghìn đô, hoặc tù tới mười năm.")),
 dict(k='bars', anh=FED, cap=('10 OUNCE VÀNG', 'TRƯỚC VÀ SAU CHỮ KÝ'), cols=CC, moc=True,
      top='EM TÍNH VÍ DỤ 10 OUNCE · GIÁ 20,67 VÀ 35 ĐÔ · FEDERAL RESERVE HISTORY',
      bars=[('Lúc nộp 1933', 206.7, R_, '206,7 ĐÔ'), ('Giá mới 2/1934', 350, G_, '350 ĐÔ')],
      say=("Người nộp vàng mất gì? Em lấy ví dụ một người nộp mười ounce. Người đó nhận về gần hai trăm linh bảy đô tiền giấy. "
           "Chín tháng sau, từng ấy vàng được định giá ba trăm năm mươi đô.")),
 dict(k='giay', cap=('KHÔNG MẤT TỜ TIỀN NÀO', 'MẤT PHẦN VÀNG TĂNG GIÁ'), cols=CR, moc=True, giay=dict(
        tieu_de='PHẦN CHÊNH 143 ĐÔ VỀ TAY AI?', so='Thông cáo Nhà Trắng 31/1/1934 · ví dụ 10 ounce, em tính', dau='TIN CŨ', dieu=[
        ('Giá vàng tính bằng đô', 'TĂNG KHOẢNG 69%'), ('Phần lợi do định giá lại', 'THUỘC BỘ TÀI CHÍNH MỸ')]),
      say=("Tính theo tiền giấy, họ không thiếu một xu. Cái họ mất là phần vàng tăng giá, khoảng sáu mươi chín phần trăm. "
           "Theo thông cáo của Nhà Trắng, phần lợi ấy thuộc về Bộ Tài chính Mỹ.")),
 dict(k='text', anh=CAPI, cap=('LÉN GIỮ VÀNG THÌ SAO?', 'XƯỞNG ĐÚC KHÔNG ĐƯỢC MUA'), cols=CC, moc=True,
      say=("Thế ai lén giữ thì lãi to? Không hẳn. Quy định năm ấy cấm xưởng đúc tiền của nhà nước mua lại số vàng đã giữ trái lệnh. "
           "Có vàng trong tay, mà không bán được một cách đàng hoàng.")),
 dict(k='bignum', anh=FED, cap=('TỪ 1933 ĐẾN 31/12/1974', 'DÂN MỸ MỚI ĐƯỢC GIỮ VÀNG LẠI'), cols=CC, moc=True,
      value=41, fmt='{:.0f}', unit=' NĂM', top='THỜI GIAN CHỜ ĐỂ ĐƯỢC TỰ DO GIỮ VÀNG LẠI', sub='Fed San Francisco 1975 · Federal Reserve History', col=V_,
      say=("Phải đến ngày ba mươi mốt tháng Mười Hai năm một nghìn chín trăm bảy mươi tư, người Mỹ mới lại được tự do giữ vàng thỏi, vàng miếng. Bốn mươi mốt năm, gần hết một đời đi làm. Ai còn trẻ lúc nộp vàng thì khi được giữ lại, tóc đã bạc.")),
 dict(k='giay', cap=('CÒN VIỆT NAM HÔM NAY?', 'QUYỀN SỞ HỮU ĐƯỢC BẢO VỆ'), cols=CC, moc=True, giay=dict(
        tieu_de='VÀNG CỦA DÂN VIỆT NAM HÔM NAY', so='NĐ 24/2012, Điều 4 khoản 1 (Tạp chí Ngân hàng 6/2/2026) · NĐ 232/2025', dau='TIN THẬT', dieu=[
        ('Quyền sở hữu vàng hợp pháp', 'ĐƯỢC CÔNG NHẬN, BẢO VỆ'), ('Sản xuất vàng miếng từ 10/10/2025', 'BỎ ĐỘC QUYỀN, CHUYỂN SANG CẤP PHÉP')]),
      say=("Còn ở Việt Nam? Nghị định về quản lý vàng ghi rõ: quyền sở hữu vàng hợp pháp của người dân được công nhận và bảo vệ. "
           "Từ tháng Mười năm ngoái, nhà nước còn bỏ độc quyền làm vàng miếng, chuyển sang cấp phép cho nơi đủ điều kiện.")),
 dict(k='checklist', anh=SONG, cap=('MỸ 1933 VÀ HUẾ 2026', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: cất vàng vì lo khó khăn', V_), ('Giống: vàng để ở trong nhà', V_), ('Khác: đô la Mỹ khi ấy gắn vàng', G_), ('Khác: nay sở hữu được bảo vệ', G_)],
      say=("Hai điểm giống: người ta cất vàng vì lo lúc khó khăn, và cất ngay trong nhà. "
           "Hai điểm khác: đồng đô la khi ấy gắn cứng với vàng, tiền Việt Nam bây giờ thì không, nên nhà nước không cần gom vàng để in tiền. "
           "Và luật Việt Nam bảo vệ quyền sở hữu vàng hợp pháp.")),
 D3('nh', (NHI, 'noi', 'smile'), None, 'TRƯA THỨ HAI 28/12 · QUẦY MUA BÁN VÀNG', ('"NHÀ CHÁU CÓ NĂM CÂY', 'MUỐN BÁN THÌ LÀM SAO Ạ?"'),
    ("Trưa thứ Hai, Nhi ghé một quầy mua bán vàng để hỏi thủ tục. Cô đứng trước bảng giá một lúc lâu, chụp lại, rồi hỏi nhân viên vài câu. "
     "Ra tới cửa, cô mở điện thoại, xem lại tấm ảnh chiếc túi vải, chưa vội gọi cho ông."), nv=True),
 dict(k='noti', cap=('BA CÂU HỎI', 'TRONG ĐIỆN THOẠI CỦA NHI'), cols=CC, moc=True, noti=dict(gio='13:15', ngay='Thứ Hai 28/12', items=[
        ('Ghi chú', 'Câu 1', 'Dòng gạch đỏ viết gì?', V_),
        ('Ghi chú', 'Câu 2', 'Con số 677,5 triệu nghĩa là gì?', V_),
        ('Ghi chú', 'Câu 3', 'Bán vàng thì cần mang theo gì?', R_)]),
      say=("Nhi ghi ba câu hỏi. Dòng gạch đỏ viết gì? Con số sáu trăm bảy mươi bảy triệu rưỡi nghĩa là gì? Và bán vàng thì cần mang theo gì?")),
 # ---- Chương 3
 D3('vp', HUY, (NHI, 'noi', 'worried'), 'CHIỀU THỨ HAI 28/12 · VĂN PHÒNG', ('"ÔNG EM MẤT NGỦ', 'VÌ TỜ GIẤY NÀY"'),
    ("Chiều thứ Hai, Nhi mang ba câu hỏi tới gặp em. Em ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (NHI, 'noi', 'smile'), 'CHI TIẾT 1 · DÒNG GẠCH ĐỎ', ('CHI TIẾT 1: LỆNH ĐẦU CHO GIỮ', 'TỚI 100 ĐÔ TIỀN VÀNG'),
    ("Chi tiết một, dòng gạch đỏ. Đó là đoạn ngoại lệ của tờ lệnh đầu tiên, tháng Tư. Mỗi người được giữ lại tới một trăm đô tiền vàng. "
     "Người sưu tầm được giữ xu hiếm, thợ kim hoàn được giữ vàng để làm nghề. Lệnh nói về tiền vàng, vàng thỏi, chứng chỉ vàng, không nhắc tới nữ trang."), nguoc=True),
 dict(k='giay', cap=('THÁNG 4 CHO GIỮ 100 ĐÔ', 'CUỐI THÁNG 12 BỎ MỨC NÀY'), cols=CC, moc=True, giay=dict(
        tieu_de='HAI LỆNH, HAI MỨC NGOẠI LỆ', so='Sắc lệnh 6102 ngày 5/4/1933 · Lệnh Bộ Tài chính Mỹ 28/12/1933 (FRASER) · quy đổi em tính', dau='TIN CŨ', dieu=[
        ('Lệnh 5/4/1933', 'GIỮ TỚI 100 ĐÔ TIỀN VÀNG'), ('100 đô : 20,67 đô', '4,84 OUNCE, KHOẢNG 4 CÂY'), ('Lệnh 28/12/1933', 'BỎ MỨC 100 ĐÔ TIỀN VÀNG')]),
      say=("Một trăm đô khi ấy là gần năm ounce, quy ra khoảng bốn cây vàng bây giờ. "
           "Lệnh đầu tiên chưa bắt nộp sạch. Nhưng tới cuối tháng Mười Hai năm ấy, một lệnh mới bỏ luôn mức một trăm đô này, chủ yếu chừa xu hiếm và vàng đã chế tác. Câu chuyện ngoài quán cà phê đã rơi mất cả đoạn này.")),
 D3('vp', HUY, (NHI, 'noi', 'worried'), 'CHI TIẾT 2 · CON SỐ TRÊN MÁY TÍNH', ('CHI TIẾT 2: BÁN THÌ TÍNH', 'THEO GIÁ MUA VÀO'),
    ("Chi tiết hai, con số trên máy tính. Nhi nhân với giá bán ra, là giá tiệm bán cho mình. "
     "Khi ông bán, tiệm trả theo giá mua vào, luôn thấp hơn. Chiều hai mươi bốn, giá mua vào là một trăm ba mươi mốt triệu năm trăm nghìn đồng."), nguoc=True),
 dict(k='bars', anh=CAU1, cap=('5 CÂY VÀNG, HAI CÁCH TÍNH', 'LỆCH NHAU 20 TRIỆU'), cols=CR, moc=True,
      top='GIÁ VÀNG MIẾNG 15H NGÀY 24/12/2026 · NGƯỜI ĐƯA TIN · EM NHÂN 5 LƯỢNG',
      bars=[('Theo giá bán ra', 677.5, X_, '677,5 TRIỆU'), ('Theo giá mua vào', 657.5, V_, '657,5 TRIỆU')],
      say=("Năm cây, tính đúng, là sáu trăm năm mươi bảy triệu năm trăm nghìn đồng. Ít hơn con số trên tờ lịch hai mươi triệu. "
           "Nên khi đếm tài sản nhà mình, anh chị nhớ lấy cột mua vào.")),
 D3('vp', HUY, (NHI, 'noi', 'worried'), 'CHI TIẾT 3 · CHIẾC TÚI VẢI', ('CHI TIẾT 3: TỪ 5 TRIỆU/NGÀY', 'KHÔNG DÙNG TIỀN MẶT'),
    ("Chi tiết ba, chiếc túi vải. Ông định đeo túi đi bán vàng rồi mang tiền mặt về. "
     "Nhưng từ ngày mười sáu tháng Mười năm nay, theo nghị định mới, mua bán vàng từ năm triệu đồng một ngày trở lên phải thanh toán không dùng tiền mặt. Mức cũ là hai mươi triệu.")),
 dict(k='giay', cap=('BÁN MỘT CHỈ VÀNG', 'CŨNG ĐÃ VƯỢT MỨC 5 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='QUY ĐỊNH ĐANG CÓ HIỆU LỰC', so='NĐ 390/2026 (từ 16/10/2026) · NĐ 340/2025 · Tạp chí Ngân hàng 6/2/2026', dau='TIN THẬT', dieu=[
        ('Từ 5 triệu đồng mỗi ngày', 'KHÔNG DÙNG TIỀN MẶT'), ('Vàng miếng', 'CHỈ BÁN Ở NƠI ĐƯỢC CẤP PHÉP'), ('Không thanh toán đúng quy định', 'PHẠT 10–20 TRIỆU')]),
      say=("Theo giá ngày hai mươi bốn, một chỉ vàng đã hơn mười ba triệu, nên bán một chỉ cũng không nhận tiền mặt được nữa. Riêng vàng miếng, chỉ bán ở nơi được Ngân hàng Nhà nước cấp phép. "
           "Vậy ông Lộc cần một tài khoản đứng tên mình trước, chứ không cần cái túi.")),
 D3('vp', HUY, (NHI, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA ÔNG LỘC', ('KHÔNG CÓ QUY ĐỊNH NÀO', 'THU VÀNG CỦA DÂN'),
    ("Vậy em trả lời thẳng câu ông hỏi: năm cây vàng có sao không? Không sao. Hiện không có quy định nào thu vàng của dân, vàng hợp pháp của ông vẫn là của ông. "
     "Ông không cần bán vội vì một câu chuyện cũ. Thứ cần để ý là giá lên xuống và lúc cần tiền thì bán ở đâu, nhận tiền cách nào."), nguoc=True),
 dict(k='call', cap=('"ÔNG ƠI, VÀNG NHÀ MÌNH', 'KHÔNG SAO HẾT"'), cols=CC, moc=True, call=dict(ten='Ông nội', phu='Đang gọi', mau=G_, loi=[
        'Ông ơi, không ai thu vàng nhà mình', 'Mai con chở ông đi mở tài khoản', 'Tối nay ông ngủ ngon nghe']),
      say=("Nhi gọi về cho ông. Đầu dây bên kia im một lúc, rồi ông cười: rứa là tối ni ông ngủ được rồi.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho năm cây vàng', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO 5 CÂY VÀNG CỦA ÔNG LỘC'), cols=CC, moc=True,
      cards=[('GIỮ NGUYÊN 5 CÂY', 'Quen tay, dễ cất', 'Giá có thể xuống, lo mất trộm'), ('BÁN BỚT', 'Có tiền khi cần gấp', 'Chịu chênh giá mua và bán'), ('ĐỂ DÀNH MỚI VÀO SỔ', 'Vàng giữ nguyên, tỷ trọng giảm', 'Cần thời gian, phải đều tay')],
      say=("Em không chọn thay ông. Một, giữ nguyên: quen tay, nhưng giá có thể xuống, và phải lo cất giữ. "
           "Hai, bán bớt: có tiền khi cần gấp, nhưng chịu chênh lệch giữa giá mua và giá bán. "
           "Ba, vàng để yên, tiền để dành mới thì gửi tiết kiệm, cho bớt dồn vào một chỗ.")),
 dict(k='bars', anh=CAU2, cap=('VÀNG CŨNG CÓ NĂM GIẢM', '2/1 VÀ 24/12/2026'), cols=CC, moc=True,
      top='GIÁ VÀNG MIẾNG BÁN RA, TRIỆU ĐỒNG/LƯỢNG · BÁO VĂN HÓA 2/1/2026 · NGƯỜI ĐƯA TIN 24/12/2026',
      bars=[('Ngày 2/1/2026', 152.8, X_, '152,8'), ('Ngày 24/12/2026', 135.5, R_, '135,5')],
      say=("Nói thêm cho công bằng: vàng không phải năm nào cũng lên. Đầu năm nay, một lượng bán ra gần một trăm năm mươi ba triệu, tới hai mươi bốn tháng Mười Hai thấp hơn khoảng mười bảy triệu. "
           "Năm tới lên hay xuống, em không đoán.")),
 D3('nh', (LOC, 'noi', 'smile'), (NHI, 'noi', 'smile'), 'SÁNG THỨ BA 29/12 · QUẦY MỞ TÀI KHOẢN', ('"MỞ TÀI KHOẢN TRƯỚC', 'BÁN HAY KHÔNG TÍNH SAU"'),
    ("Sáng thứ Ba, Nhi chở ông Lộc đi mở tài khoản. Ông chưa bán chỉ vàng nào. Ông chỉ muốn khi cần thì đường đã sẵn. "
     "Cô nhân viên hỏi ông mang túi làm gì. Ông cười: quen tay."), nv=True),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'VÀNG CHIẾM MẤY PHẦN ĐỂ DÀNH?'), cols=CC, moc=True,
      items=[('A. Dưới 20% tiền để dành', G_), ('B. Từ 20% đến 50%', V_), ('C. Trên 50%', R_)],
      say=("Phép thử năm phút: lấy số vàng trong nhà nhân với giá mua vào, rồi chia cho tổng tiền để dành, gồm cả vàng, sổ tiết kiệm và tiền mặt. "
           "A, dưới hai mươi phần trăm. B, từ hai mươi đến năm mươi. C, trên năm mươi phần trăm. Đây là mốc em tự đặt để mỗi nhà tự soi, không phải quy định nào.")),
 dict(k='giay', cap=('NHÀ ÔNG LỘC: Ô C', 'VÀNG CHIẾM KHOẢNG 77%'), cols=CC, moc=True, giay=dict(
        tieu_de='PHÉP THỬ NHÀ ÔNG LỘC (EM TÍNH)', so='Sổ tiết kiệm 200 triệu là giả định · giá mua vào 24/12/2026', dau='EM TÍNH', dieu=[
        ('5 cây vàng, giá mua vào', '657,5 TRIỆU'), ('Sổ tiết kiệm', '200 TRIỆU'), ('Phần vàng', 'KHOẢNG 77%')]),
      say=("Nhà ông Lộc, giả sử có thêm sổ tiết kiệm hai trăm triệu, thì vàng chiếm khoảng bảy mươi bảy phần trăm, rơi vào ô C. "
           "Ô C không phải là sai. Nó chỉ nhắc: khi giá vàng xuống, cả nhà cùng xuống theo.")),
 dict(k='checklist', anh=SONG, cap=('3 ĐIỀU NÊN THEO DÕI', 'NẾU NHÀ MÌNH CÓ VÀNG'), cols=CC, moc=True,
      items=[('Giá mua vào, không chỉ bán ra', V_), ('Nơi bán có giấy phép hay không', V_), ('Khi nào nhà mình cần tiền', V_)],
      say=("Ba điều nên theo dõi. Một, giá mua vào, chứ không chỉ giá bán ra. Hai, nơi mình định bán vàng miếng có được cấp phép không. "
           "Ba, khi nào nhà mình thật sự cần đến tiền.")),
 D3('pk', (LOC, 'noi', 'relief'), (NHI, 'noi', 'smile'), 'KẾT · TỐI THỨ BA 29/12 · NHÀ ÔNG LỘC', ('CHIẾC TÚI VẢI', 'GIỜ ĐỰNG CUỐN SỔ TAY'),
    ("Tối thứ Ba, ông Lộc cất tờ giấy in vào ngăn kéo. Ông sửa con số trên tờ lịch, rồi treo chiếc túi vải lên móc. "
     "Trong túi giờ chỉ còn cuốn sổ tay."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'PHẦN VÀNG NHÀ ANH CHỊ'), cols=CC,
      say=("Trong số tiền để dành của nhà anh chị, vàng chiếm bao nhiêu? "
           "A, dưới hai mươi phần trăm. B, từ hai mươi đến năm mươi. Hay C, trên năm mươi phần trăm? Nếu là C, anh chị có thấy yên tâm không?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Giá Vàng Mỹ 1933: Nộp Lấy 20,67 Đô, Năm Sau 35 Đô, Mất Gì?'
MT = ("Giá vàng Mỹ năm 1933 là 20,67 đô mỗi ounce khi người dân phải nộp vàng cho nhà nước. Đầu năm 1934, nhà nước nâng lên 35 đô. Người nộp vàng mất gì, và nhà mình đang cất vàng thì sao? "
      "Nói ngay để yên tâm: Việt Nam hôm nay không có chuyện thu vàng, quyền sở hữu vàng hợp pháp được công nhận và bảo vệ. "
      "Ông Lộc, 63 tuổi ở Huế, cất 5 cây vàng và mất ngủ vì một câu chuyện ngoài quán cà phê. Ba chi tiết, một lần trước và một phép thử 5 phút. Số vàng và sổ tiết kiệm của ông Lộc là ví dụ giả định để minh hoạ cách tính.\n\n"
      "Nguồn số liệu (nên xem hết phim rồi đọc):\n"
      "• The American Presidency Project (UC Santa Barbara) – Sắc lệnh 6102 ngày 5/4/1933; Tuyên bố 2072 và Thông cáo Nhà Trắng ngày 31/1/1934\n"
      "• Lệnh của Bộ Tài chính Mỹ ngày 28/12/1933 (Thông tư 1324 của Fed New York, thư viện FRASER)\n"
      "• Federal Reserve History – Gold Reserve Act of 1934; Roosevelt's Gold Program\n"
      "• Ngân hàng Dự trữ Liên bang San Francisco, bản tin năm 1975\n"
      "• Người Đưa Tin 24/12/2026 và Thanh Niên 24/12/2026 – giá vàng miếng; Báo Văn hóa 2/1/2026 – giá vàng đầu năm\n"
      "• Tạp chí Ngân hàng 6/2/2026 – Nghị định 24/2012, Nghị định 340/2025; Cổng thông tin tỉnh Hưng Yên – Nghị định 232/2025\n"
      "• Nghị định 390/2026/NĐ-CP ngày 16/10/2026 (Cổng Chính phủ, VOV)\n"
      "• Em tự tính: ví dụ 10 ounce theo giá 20,67 và 35 đô; 5 lượng nhân giá ngày 24/12/2026. Mốc 20% và 50% trong phép thử là mốc tự đặt.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-30', gio_goi_y='20:00', gio='20:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Giá vàng trong phim ghi rõ ngày 24/12/2026, không cần cập nhật theo ngày đăng. Trước khi đăng kiểm lại: có văn bản nào thay Nghị định 390/2026 về mức 5 triệu đồng không.',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá vàng', 'giữ vàng', 'nước Mỹ 1933', 'sắc lệnh 6102', 'lịch sử giá vàng', 'gia vang', 'vàng miếng', 'giá vàng hôm nay', 'Nghị định 232', 'Nghị định 390',
          'có nên giữ vàng', 'tiết kiệm bằng vàng', 'lịch sử tiền tệ', 'chứng khoán Huy Nguyễn'],
    bia_hook=['TRẢ: 20,67 ĐÔ', 'RỒI LÊN: 35 ĐÔ'], badge='VÀNG MỸ, MỖI OUNCE', bia_anh=HCM,
    bia_hook_b=['MỸ NỘP VÀNG', 'VIỆT NAM KHÔNG'], badge_b='ÔNG LỘC Ở HUẾ HỎI CHÁU',
    bia_hook_c=['MỸ SIẾT 41 NĂM', 'VIỆT NAM KHÁC'], badge_c='CHUYỆN VÀNG 1933–1974',
    reel_hook='MỸ 1933: NỘP VÀNG LẤY 20,67 ĐÔ|NĂM SAU LÊN 35 ĐÔ???',
    fb_post=("Năm 1933, người Mỹ phải nộp vàng cho nhà nước, nhận 20,67 đô mỗi ounce. Chín tháng sau, giá nhà nước mua lên 35 đô.\n"
             "👉 Việt Nam hôm nay không có chuyện thu vàng, quyền sở hữu vàng hợp pháp được bảo vệ.\n"
             "👉 Nhưng ông Lộc ở Huế, đang cất 5 cây vàng, nghe chuyện xong mất ngủ.\n"
             "Ba chi tiết và một phép thử 5 phút cho nhà đang giữ vàng.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: MỸ 1933 NỘP VÀNG – VÀNG TRONG TỦ HÔM NAY (biên kịch 25/12/2026). %d cảnh 3D.\n" % n3 +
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
