# -*- coding: utf-8 -*-
# NV1 1/1/2027 – VIDEO DÀI kênh chính "Phí Tin Nhắn Ngân Hàng 18.000 Đồng/Tháng: Một Năm Mất Mấy?" (KEY CH0401SM, lô 20270102_0104, đăng thứ Hai 4/1/2027 07:00)
# LỜI GIẢI (không lộ trước Chương 4): 1) tờ giấy tủ lạnh: phí thu theo TỪNG số điện thoại; 2) tờ lịch 30 vạch: từ 20 tin tính 800 đ/tin, kể cả từ tin đầu; 3) ly trà sữa 45.000: giao dịch dưới 50.000 KHÔNG có tin nhắn, chỉ hiện trên ứng dụng.
# Nguồn mở 1/1/2027 (ngân hàng trong truyện = Vietcombank; KHÔNG nêu tên trên màn/lời đọc):
#  - VietnamFinance, VietnamPlus, Người Quan Sát 1/1/2027: dưới 20 tin 18.000 đ/số điện thoại/tháng (trước 10.000); từ 20 tin 800 đ/tin (trước 700); không gửi tin giao dịch dưới 50.000, vẫn hiện trên ứng dụng.
#    Người Quan Sát, Markettimes, Tạp chí Hàng không 1/1/2027: mức cá nhân CHƯA gồm VAT (VietnamFinance, VietnamPlus không nói rõ phần cá nhân).
#  - Kênh 14 30/12/2026: công bố 23/12/2026; từ 20 tin tính trên TỔNG số tin (50 tin = 40.000, trước 35.000; 100 tin = 80.000); chưa VAT; lý do ngân hàng nêu: theo thay đổi chính sách tính phí của nhà mạng.
#  - CafeF 13/12/2023: từ 1/1/2024 tính trên tổng số tin thực tế, 100 tin = 77.000 gồm VAT (70.000 + 10%); dừng gửi tin dưới 50.000 từ 1/1/2024; trước đó 10.000 cố định.
#  - Trang gốc ngân hàng 23/12/2026 (mở 1/1/2027, KHÔNG dán link vào MT vì lộ tên): từ 20 tin = 800 VND x số tin trong tháng, chưa VAT. CafeF/WeBuy 16/8/2024 (chỉ tính phần vượt) là sai.
#  - Ngân hàng khác (VietinBank, cùng các báo 1/1/2027): báo số dư bằng giọng nói trên ứng dụng 11.000 đ/tài khoản/tháng, đã gồm VAT. SeABank: mức theo nhà mạng là của khách TỔ CHỨC -> không đưa vào phim.
#  - Nhân Dân 28/2/2022: cước nhà mạng thu ngân hàng 785–820 đ/tin, tin thường 99–350; trước đó 11.000/tháng, có mức 77.000/tháng. Người Quan Sát 2/3/2022: thống nhất phương án 11.000/tháng gồm VAT, không giới hạn số tin (Cục Viễn thông).
#  - Tuổi Trẻ 29/8/2023: chuyên gia viễn thông cho rằng 500–880 đ/tin là cao. Báo Lâm Đồng 20/7/2026: tin nhắn không cần internet, ứng dụng cần mạng. CafeF 16/8/2024: thông báo ứng dụng có thể bị bỏ qua.
#  - Luật sư Việt Nam 1/9/2022 (VNCERT/CC): tin giả báo bị trừ phí hằng tháng, bảo bấm link để huỷ. LuatVietnam 24/8/2022: phí thường niên thẻ ghi nợ nội địa, cao nhất khoảng 100.000 đ/năm.
# EM TỰ TÍNH (python): 18.000x12 = 216.000, x1,1 = 237.600; 3 số 648.000; 4 số 864.000, x1,1 = 950.400. 30x800 = 24.000 (trước 21.000); 20x800 = 16.000; 23x800 = 18.400.
#  Nhà cô Hiền: 3x18.000 + 24.000 = 78.000/tháng = 936.000/năm (trước 51.000 = 612.000; +324.000); x1,1 = 1.029.600. Sau thu xếp giữ 1 số: 216.000, bớt 720.000. 936/216 = 4,33. 11.000x12 = 132.000.
# Cô Hiền, Trâm, Tuấn, Bin, số tin là minh hoạ (giả sử cả 4 số nhận tin của cùng ngân hàng ấy). Ngân hàng nghỉ 1/1–3/1.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20270102_0104'
KEY = 'CH0401SM'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HN = 'ov:Hanoi skyline night||Hanoi skyline'
PHO = 'File:Old Quarter street scene, Hanoi (9) (38441045676).jpg'
CHO = 'File:Hanoi - Vegetables for sale.jpg'
NHA = 'File:Hoang Mai apartment complexes in 2016.jpg'
DONG = 'File:Rice paddy in Vietnam (39598961285).jpg'
TOI = 'File:Công viên hồ Đền Lừ vào buổi tối.jpg'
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

HIEN = 'me'; TRAM = 'linh'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('PHÍ TIN NHẮN BÁO SỐ DƯ', '18.000 ĐỒNG MỘT THÁNG'), cols=CC, noti=dict(gio='20:10', ngay='Thứ Tư 30/12', items=[
        ('Tin tức', 'Tóm tắt theo Kênh 14 · 30/12/2026', 'Một ngân hàng lớn tăng phí tin nhắn báo số dư từ 1/1/2027', V_),
        ('Tin nhắn', 'Con dâu Trâm', 'Mẹ ơi, nhà mình một năm mất bao nhiêu nhỉ?', G_)]),
      say=("Mỗi tháng, tài khoản anh chị bị trừ bao nhiêu tiền tin nhắn báo số dư? "
           "Cô Hiền, năm mươi bảy tuổi, nghỉ hưu ở Nam Định cũ, chưa để ý bao giờ. Tối thứ Tư, cô vừa đọc tin: từ mùng một tháng Một, một ngân hàng lớn nâng phí cho người nhận ít tin lên mười tám nghìn đồng một tháng.")),
 dict(k='bignum', short=True, anh=TOI, cap=('CÔ HIỀN NHẨM MỘT NĂM', '216 NGHÌN ĐỒNG?'), cols=CR,
      value=216000, fmt='{:,.0f}', unit=' ĐỒNG?', top='PHÉP NHẨM CỦA CÔ HIỀN', sub='18.000 đồng x 12 tháng, chưa gồm thuế', col=V_,
      say=("Cô nhẩm: nhân mười hai tháng, một năm mất hai trăm mười sáu nghìn. "
           "Em ngồi tính lại với cô, nhà cô mất gấp hơn bốn lần số đó. Mà còn một chuyện làm cô lo hơn cả tiền phí.")),
 D3('pk', (HIEN, 'dienthoai', 'worried'), (TRAM, 'noi', 'smile'), 'TỐI THỨ TƯ 30/12 · NHÀ CÔ HIỀN', ('"HAY MẸ BỎ TIN NHẮN', 'CHO ĐỠ TỐN?"'),
    ("Cô ngồi với con dâu là Trâm. Trâm bán bánh online, điện thoại kêu cả ngày. Cô hỏi: hay mẹ bỏ tin nhắn đi cho đỡ tốn? "
     "Trâm ngập ngừng, chưa dám gật.")),
 dict(k='checklist', anh=PHO, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tờ giấy dán trên tủ lạnh', V_), ('2. Tờ lịch Bin vạch bút chì', V_), ('3. Ly trà sữa 45.000 đồng', V_)],
      say=("Trong nhà cô Hiền, anh chị nhớ giúp em ba chi tiết. Một, tờ giấy dán trên tủ lạnh. Hai, tờ lịch mà cháu Bin lấy bút chì vạch kín. "
           "Ba, ly trà sữa bốn mươi lăm nghìn đồng của Bin. Cuối phim có phép thử năm phút cho nhà mình.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Phí tin nhắn tăng bao nhiêu?', cap=('NGƯỜI NHẬN ÍT TIN', '10.000 LÊN 18.000 ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='PHÍ TIN NHẮN BÁO SỐ DƯ, KHÁCH CÁ NHÂN NHẬN ÍT TIN', so='Một ngân hàng lớn · VietnamPlus, Người Quan Sát 1/1/2027', dau='TIN THẬT', dieu=[
        ('Đến hết 31/12/2026', '10.000 Đ/THÁNG'), ('Từ 1/1/2027', '18.000 Đ/THÁNG'), ('Thuế', 'CHƯA GỒM')]),
      say=("Tin nhắn báo số dư là dòng tin hiện lên mỗi khi tiền vào, tiền ra. "
           "Với người nhận ít tin, ngân hàng này thu mười nghìn đồng một tháng, nay lên mười tám nghìn. Thế nào là ít, em để cuối phim.")),
 dict(k='giay', cap=('CỘNG THUẾ, MỘT NĂM', '237.600 ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='TÍNH CẢ NĂM, MỨC 18.000 ĐỒNG MỘT THÁNG', so='Em tính · thuế giá trị gia tăng 10%', dau='EM TÍNH', dieu=[
        ('18.000 x 12 tháng', '216.000 Đ'), ('Cộng thuế 10%', '237.600 Đ'), ('Thêm so với mức cũ', '96.000 Đ, TRƯỚC THUẾ')]),
      say=("Mức này chưa gồm thuế. Cộng thuế mười phần trăm, một năm gần hai trăm ba mươi tám nghìn. "
           "So với mức cũ, mỗi năm thêm chín mươi sáu nghìn trước thuế. Tiền tự trừ, nên ít ai nhớ là mình đang trả.")),
 dict(k='text', anh=NHA, cap=('MỖI NGÂN HÀNG MỘT KIỂU', 'XEM ĐÚNG BIỂU PHÍ NHÀ MÌNH'), cols=CC,
      say=("Ngân hàng khác thu kiểu khác. Có nơi thu mười một nghìn một tháng, đã gồm thuế, cho tiếng loa đọc số dư trên ứng dụng. "
           "Nên anh chị xem đúng biểu phí của nơi anh chị gửi tiền.")),
 dict(k='giay', cap=('VÌ SAO NGÂN HÀNG THU?', 'HỌ NÓI THEO CƯỚC NHÀ MẠNG'), cols=CC, moc=True, giay=dict(
        tieu_de='CƯỚC NHÀ MẠNG THU, SỐ NĂM 2022', so='Nhân Dân 28/2/2022 · lý do tăng: Kênh 14 30/12/2026', dau='SỐ CŨ 2022', dieu=[
        ('Tin nhắn ngân hàng', '785 ĐẾN 820 Đ/TIN'), ('Tin nhắn thường', '99 ĐẾN 350 Đ/TIN'), ('Cước năm 2027', 'CHƯA THẤY CÔNG BỐ')]),
      say=("Nói cho công bằng, ngân hàng cũng phải trả tiền cho nhà mạng. Họ giải thích lần tăng này là theo cách tính cước mới của nhà mạng. "
           "Hồi năm hai nghìn không trăm hai mươi hai, nhà mạng thu của ngân hàng khoảng tám trăm đồng mỗi tin. Cước năm nay em chưa thấy ai công bố. Cũng có chuyên gia viễn thông cho rằng thu của khách như vậy là cao.")),
 # ---- Chương 2
 D3('nh', (HIEN, 'noi', 'worried'), (TRAM, 'noi', 'smile'), 'SÁNG THỨ NĂM 31/12 · QUẦY GIAO DỊCH', ('"CÔ MUỐN BỎ TIN NHẮN', 'CÓ ĐƯỢC KHÔNG CHÁU?"'),
    ("Sáng thứ Năm, hai mẹ con ra quầy. Cô Hiền hỏi: cô muốn bỏ tin nhắn, có được không cháu? "
     "Người ở quầy bảo được, rồi in cho cô tờ đăng ký dịch vụ. Cô đọc lướt từ trên xuống, dừng lại một lúc, rồi gấp tờ giấy làm tư. Cô bảo: để cô về xem lại đã."), nv=True, ch='Chương 2 – Một ngày cuối năm của cô Hiền'),
 D3('cf', (HIEN, 'dienthoai', 'worried'), (TRAM, 'noi', 'smile'), 'CHIỀU THỨ NĂM 31/12 · QUÁN ĐẦU NGÕ', ('LY TRÀ SỮA CỦA BIN', '45.000 ĐỒNG'),
    ("Chiều ấy đón Bin tan học, ba bà cháu ghé quán đầu ngõ. Bin xin một ly trà sữa bốn mươi lăm nghìn. "
     "Cô Hiền mới tập quét mã trả tiền. Trả xong, cô cất máy vào túi, lát sau lại lấy ra nhìn, rồi cất đi.")),
 dict(k='text', anh=CHO, cap=('CÒN HAI THỨ Ở NHÀ', 'TỦ LẠNH VÀ TỜ LỊCH'), cols=CC,
      say=("Ba bà cháu ghé chợ mua mớ rau. Hai chi tiết còn lại nằm trong bếp nhà cô.")),
 dict(k='giay', cap=('TỜ GIẤY TRÊN TỦ LẠNH', 'SỐ ĐIỆN THOẠI CẢ NHÀ'), cols=CC, moc=True, giay=dict(
        tieu_de='SỐ ĐIỆN THOẠI NHÀ MÌNH (TRUYỆN MINH HOẠ)', so='Cô Hiền viết tay', dau='TỦ LẠNH', dieu=[
        ('Bà Hiền', 'MÁY ĐANG DÙNG'), ('Bố Tuấn', 'ĐI LÀM XA'), ('Mẹ Trâm', 'BÁN BÁNH'), ('Sim cũ của bà', 'Ở NGĂN KÉO')]),
      say=("Trên tủ lạnh là tờ giấy cô viết từ ngày Bin vào lớp Một: số của cô, số của con trai tên Tuấn, số của Trâm. "
           "Dòng cuối là cái sim cũ của cô, nằm trong ngăn kéo.")),
 dict(k='giay', cap=('TỜ LỊCH THÁNG MƯỜI HAI', 'BIN VẠCH BÚT CHÌ'), cols=CC, moc=True, giay=dict(
        tieu_de='TỜ LỊCH TREO BẾP (TRUYỆN MINH HOẠ)', so='Mỗi tin nhắn báo tiền, Bin vạch một nét', dau='BIN VẠCH', dieu=[
        ('Máy của mẹ', '30 VẠCH'), ('Máy của bà', '6 VẠCH')]),
      say=("Còn tờ lịch là trò chơi của Bin. Máy ai có một tin nhắn báo tiền, cậu bé vạch một nét. "
           "Hết tháng, máy bà sáu vạch, máy mẹ ba mươi vạch. Trâm nhìn tờ lịch, đang cười thì thôi cười.")),
 dict(k='chat', cap=('21 GIỜ, MỘT TIN NHẮN LẠ', 'ĐÒI BẤM LINK ĐỂ HUỶ PHÍ'), cols=CR, moc=True, chat=dict(ten='Số lạ', tv='Tin nhắn dựng lại', gio='21:00', mau=R_, msgs=[
        ('Số lạ', 'Quý khách đang bị trừ phí tin nhắn hằng tháng'), ('Số lạ', 'Bấm đường dẫn để huỷ, hạn cuối trong đêm nay')]),
      say=("Chín giờ tối, máy cô Hiền hiện một tin từ số lạ: quý khách đang bị trừ phí, bấm đường dẫn để hủy trong đêm nay. "
           "Cô đọc xong thì mừng quá.")),
 D3('pk', (HIEN, 'dienthoai', 'worried'), (TRAM, 'noi', 'worried'), 'TỐI THỨ NĂM 31/12 · NHÀ CÔ HIỀN', ('"MẸ KHOAN BẤM', 'ĐỂ CON XEM ĐÃ"'),
    ("Cô đưa tay định bấm. Trâm giữ tay mẹ lại: mẹ khoan, để con xem đã. Hai mẹ con đọc lại từng chữ. "
     "Tin không ghi tên cô, không ghi số tài khoản, chỉ giục bấm cho nhanh. Trâm xóa luôn."), nguoc=True),
 dict(k='giay', cap=('TIN GIẢ: TRỪ PHÍ, BẤM LINK', 'KHÔNG BẤM, TỰ GỌI NGÂN HÀNG'), cols=CR, moc=True, giay=dict(
        tieu_de='CẢNH BÁO TIN NHẮN GIẢ NGÂN HÀNG', so='VNCERT/CC, theo Luật sư Việt Nam 1/9/2022', dau='CẢNH BÁO', dieu=[
        ('Tin giả nói', 'BỊ TRỪ PHÍ HẰNG THÁNG'), ('Tin giả bảo', 'BẤM LINK ĐỂ HUỶ'), ('Mình nên', 'KHÔNG BẤM')]),
      say=("Trung tâm ứng cứu không gian mạng đã cảnh báo chiêu này từ năm hai nghìn không trăm hai mươi hai. Tin giả báo bị trừ phí hằng tháng, kèm đường dẫn để hủy. "
           "Bấm vào là trang giả, gõ mật khẩu vào đó là có thể mất tiền. Muốn hủy, anh chị tự mở ứng dụng, hoặc gọi số in sau thẻ.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: cơn sốt phí tin nhắn 2022', cap=('LẦN TRƯỚC: ĐẦU NĂM 2022', 'CÓ NGƯỜI TRẢ 77.000 ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · PHÍ TIN NHẮN NGÂN HÀNG 2022', so='Nhân Dân 28/2/2022 · Người Quan Sát 2/3/2022', dau='LẦN TRƯỚC', dieu=[
        ('Mức quen thuộc', '11.000 Đ/THÁNG'), ('Từ 100 tin', '77.000 Đ/THÁNG'), ('Thống nhất lại', '11.000 Đ, TRỌN GÓI')]),
      say=("Chuyện này từng làm dân mạng dậy sóng. Đầu năm hai nghìn không trăm hai mươi hai, có khách nhận từ một trăm tin một tháng, đang quen mười một nghìn, bỗng bị trừ bảy mươi bảy nghìn. "
           "Đầu tháng Ba năm đó, ngân hàng và nhà mạng ngồi lại, thống nhất mười một nghìn trọn gói, đã gồm thuế.")),
 dict(k='text', anh=DONG, cap=('GIÁ TRỌN GÓI RỒI CŨNG ĐỔI', 'MỖI NĂM NÊN XEM LẠI MỘT LẦN'), cols=CC,
      say=("Nhưng giá ấy rồi cũng đổi. Đầu năm hai nghìn không trăm hai mươi bốn, ngân hàng trong truyện đổi cách thu, và nay tăng tiếp. "
           "Bài học cho túi tiền: phí nhỏ cũng biết đổi, nên xem lại mỗi năm một lần.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: đều nhắc cước nhà mạng', V_), ('Giống: phí tự trừ tài khoản', V_), ('Khác: nay người ít tin cũng tăng', G_), ('Khác: nay chưa có giá chung', G_)],
      say=("Hai điểm giống: đều nhắc tới cước nhà mạng, và phí đều tự trừ vào tài khoản. "
           "Hai điểm khác: lần trước ở ngân hàng này, người ít tin vẫn giữ giá cũ, lần này họ cũng bị tăng. Và lần trước có một mức chung sau khi thỏa thuận, lần này em chưa thấy.")),
 D3('cf', (TRAM, 'noi', 'worried'), (HIEN, 'noi', 'worried'), 'SÁNG MÙNG 1/1/2027 · QUÁN ĐẦU NGÕ', ('BA CÂU HỎI', 'BÊN LY TRÀ NÓNG'),
    ("Sáng mùng một, hai mẹ con ngồi lại quán cũ, ghi ba câu hỏi ra giấy. Tờ giấy tủ lạnh thì liên quan gì? "
     "Tờ lịch của Bin thì liên quan gì? Ly trà sữa thì liên quan gì?"), nguoc=True),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Huy Nguyễn ghép ba chi tiết', cap=('CHIỀU MÙNG 1/1', 'CÔ HIỀN GỌI VIDEO'), cols=CC, moc=True, call=dict(ten='Cô Hiền', phu='Gọi video', mau=G_, loi=[
        'Cháu xem giúp cô hai tờ này', 'Một năm nhà cô mất bao nhiêu?', 'Bỏ tin nhắn đi có sao không?']),
      say=("Chiều mùng một, nghỉ lễ, hai mẹ con gọi video cho em, giơ tờ giấy với tờ lịch lên cho em xem.")),
 D3('vp', (HUY[0], 'noi', 'smile'), None, 'CHIỀU MÙNG 1/1 · GỌI VIDEO', ('"MỘT NĂM NHÀ CÔ', 'MẤT BAO NHIÊU HẢ CHÁU?"'),
    ("Cô Hiền hỏi thẳng qua điện thoại: một năm nhà cô mất bao nhiêu, và bỏ đi thì có sao không? "
     "Em ngồi ở bàn làm việc, ghép ba chi tiết theo đúng thứ tự.")),
 D3('vp', HUY, None, 'GỌI VIDEO · CHI TIẾT 1 · TỜ GIẤY TỦ LẠNH', ('CHI TIẾT 1: PHÍ TÍNH THEO', 'TỪNG SỐ ĐIỆN THOẠI'),
    ("Chi tiết một, tờ giấy tủ lạnh. Phí tính theo từng số điện thoại, không tính theo nhà. "
     "Tờ đăng ký cô gấp làm tư ghi hai số: số đang dùng, và cái sim cũ trong ngăn kéo, cùng nhận tin của tài khoản cô. Sim cũ chẳng ai đọc, mà phí vẫn trừ. "
     "Thêm số của Tuấn, số của Trâm, cũng dùng ngân hàng này, là bốn số."), nguoc=True),
 dict(k='giay', cap=('NHÀ CÓ 4 SỐ NHẬN TIN', 'MẤT 864.000 ĐỒNG MỘT NĂM'), cols=CC, moc=True, giay=dict(
        tieu_de='MỘT NĂM, MỖI SỐ 18.000 ĐỒNG/THÁNG', so='Em tính · chưa gồm thuế, trừ dòng cuối', dau='EM TÍNH', dieu=[
        ('1 số điện thoại', '216.000 Đ'), ('4 số điện thoại', '864.000 Đ'), ('4 số, cộng thuế 10%', '950.400 Đ')]),
      say=("Nhà có bốn số, số nào cũng ít tin, một năm tám trăm sáu mươi tư nghìn, chưa gồm thuế.")),
 D3('vp', HUY, None, 'GỌI VIDEO · CHI TIẾT 2 · TỜ LỊCH CỦA BIN', ('CHI TIẾT 2: TỪ 20 TIN', 'TRẢ 800 ĐỒNG MỖI TIN'),
    ("Chi tiết hai, ba mươi vạch bút chì. Ít là dưới hai mươi tin một tháng. Từ hai mươi tin trở lên, ngân hàng này tính tám trăm đồng mỗi tin, trước là bảy trăm. "
     "Và tính từ tin đầu tiên, chứ không riêng phần vượt. Trâm ba mươi tin, trả hai mươi tư nghìn một tháng.")),
 dict(k='giay', cap=('30 TIN MỘT THÁNG', 'TRẢ 24.000 ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='SỐ TIN TRONG THÁNG VÀ TIỀN PHÍ, CHƯA THUẾ', so='Thông báo của ngân hàng 23/12/2026 · em tính', dau='EM TÍNH', dieu=[
        ('19 tin', '18.000 Đ'), ('20 tin', '16.000 Đ'), ('30 tin', '24.000 Đ'), ('50 tin', '40.000 Đ')]),
      say=("Chỗ này em xem thông báo của chính ngân hàng: tám trăm đồng nhân với số tin trong tháng. "
           "Nên có chuyện hơi lạ: hai mươi tin lại rẻ hơn mười chín tin.")),
 dict(k='bars', anh=TOI, cap=('CẢ NHÀ CÔ HIỀN MỘT NĂM', '612 LÊN 936 NGHÌN ĐỒNG'), cols=CR, moc=True,
      top='4 SỐ NHẬN TIN, TRONG ĐÓ 1 SỐ NHẬN 30 TIN/THÁNG · CHƯA THUẾ, NGHÌN ĐỒNG/NĂM · EM TÍNH',
      bars=[('Mức cũ', 612, V_, '612.000 Đ'), ('Mức mới', 936, R_, '936.000 Đ')],
      say=("Cộng lại, nhà cô bảy mươi tám nghìn một tháng, chín trăm ba mươi sáu nghìn một năm, chưa gồm thuế. "
           "Trước đây là sáu trăm mười hai nghìn. Vậy là cô nhẩm cho một người, còn nhà cô trả cho bốn số.")),
 D3('vp', HUY, None, 'GỌI VIDEO · CHI TIẾT 3 · LY TRÀ SỮA', ('CHI TIẾT 3: DƯỚI 50.000 ĐỒNG', 'KHÔNG CÓ TIN NHẮN'),
    ("Chi tiết ba, ly trà sữa. Cô trả bốn mươi lăm nghìn, rồi lấy máy ra đợi, mà không thấy tin nào. "
     "Máy không hỏng. Ngân hàng này không gửi tin nhắn cho khoản dưới năm mươi nghìn đồng, từ đầu năm hai nghìn không trăm hai mươi bốn rồi."), nguoc=True),
 dict(k='giay', cap=('TRẢ PHÍ TIN NHẮN', 'VẪN KHÔNG THẤY HẾT'), cols=CR, moc=True, giay=dict(
        tieu_de='KHOẢN NÀO ĐƯỢC BÁO Ở ĐÂU?', so='Một ngân hàng lớn · VietnamPlus, Người Quan Sát 1/1/2027', dau='TIN THẬT', dieu=[
        ('Dưới 50.000 đồng', 'CHỈ TRÊN ỨNG DỤNG'), ('Từ 50.000 đồng', 'TIN NHẮN VÀ ỨNG DỤNG'), ('Ly trà sữa 45.000', 'KHÔNG CÓ TIN NHẮN')]),
      say=("Khoản nhỏ ấy vẫn nằm trên ứng dụng, tức là chương trình của ngân hàng cài trong điện thoại. "
           "Nghĩa là trả phí tin nhắn rồi, cô vẫn không thấy hết tiền ra. Ai trừ dần từng khoản nhỏ, tin nhắn sẽ không báo.")),
 D3('vp', (HUY[0], 'noi', 'smile'), None, 'GỌI VIDEO · TRẢ LỜI CÔ HIỀN', ('BỎ HẾT THÌ RỦI RO', 'GIỮ HẾT THÌ TỐN'),
    ("Vậy bỏ tin nhắn có sao không? Bỏ hết thì đỡ tiền, nhưng như nhà vắng người gác cửa. Ứng dụng báo đủ hơn, nhưng phải có mạng. Máy cô đã cũ, ra đường cô chỉ bật mạng lúc trả tiền rồi tắt ngay, tiền bị trừ lúc khác cô không hay. "
     "Tin nhắn thì có sóng là tới. Nên em gợi ý: cô giữ tin nhắn ở một số, và tập mở thêm ứng dụng mỗi tối.")),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Bớt phí mà vẫn an toàn', anh=NHA, cap=('3 CON ĐƯỜNG', 'CHO NHÀ CÔ HIỀN'), cols=CC, moc=True,
      cards=[('GIỮ TIN NHẮN', 'Người lớn tuổi, máy cũ', 'Giữ một số đang dùng'), ('CHUYỂN SANG ỨNG DỤNG', 'Người nhận nhiều tin', 'Máy luôn có mạng'), ('BỎ SỐ THỪA', 'Sim cũ, máy không ai đọc', 'Chưa vội vứt sim')],
      say=("Một, người lớn tuổi, máy cũ, thì giữ tin nhắn ở một số đang dùng. Hai, người nhận nhiều tin, máy luôn có mạng, thì chuyển sang ứng dụng. "
           "Ba, bỏ nhận tin ở số thừa. Nhưng khoan vứt sim, xem nó còn nhận mã xác nhận chuyển tiền hay không.")),
 dict(k='checklist', anh=PHO, cap=('ĐỔI SANG ỨNG DỤNG', 'LÀM ĐÚNG THỨ TỰ NÀY'), cols=CC, moc=True,
      items=[('1. Bật thông báo trong ứng dụng', G_), ('2. Chuyển thử một khoản nhỏ', G_), ('3. Thấy báo rồi mới huỷ tin nhắn', V_), ('4. Nơi khác: hỏi có phí không', V_)],
      say=("Đổi thì làm đúng thứ tự. Bật thông báo trong ứng dụng trước, chuyển thử một khoản nhỏ, thấy máy báo rồi mới hủy tin nhắn. "
           "Ở ngân hàng này, thông báo trên ứng dụng không mất phí. Nơi khác thì nhớ hỏi, vì tiếng loa đọc số dư có nơi thu tiền.")),
 dict(k='bars', anh=DONG, cap=('SAU KHI THU XẾP', 'BỚT 720 NGHÌN MỘT NĂM'), cols=CC, moc=True,
      top='PHÍ TIN NHẮN CẢ NHÀ CÔ HIỀN, CHƯA THUẾ, NGHÌN ĐỒNG/NĂM · EM TÍNH',
      bars=[('Giữ cả 4 số', 936, R_, '936.000 Đ'), ('Giữ 1 số của cô', 216, G_, '216.000 Đ')],
      say=("Nhà cô Hiền giữ một số của cô. Tuấn với Trâm dùng ứng dụng, sim cũ thôi nhận tin. "
           "Một năm còn hai trăm mười sáu nghìn, bớt được bảy trăm hai mươi nghìn đồng.")),
 dict(k='call', cap=('TRÂM GỌI CHO CHỒNG', 'TRƯỚC KHI BỎ TIN NHẮN'), cols=CC, moc=True, call=dict(ten='Anh Tuấn', phu='Đang gọi', mau=G_, loi=[
        'Anh bật thông báo ứng dụng chưa?', 'Em chuyển thử 20.000 nhé', 'Thấy báo rồi anh hãy huỷ tin nhắn']),
      say=("Trâm gọi cho chồng đang làm xa, dặn đúng ba việc: bật thông báo, em chuyển thử hai mươi nghìn, thấy báo rồi anh hãy hủy tin nhắn.")),
 dict(k='giay', cap=('NHỮNG KHOẢN NHỎ TỰ TRỪ', 'CỘNG CẢ NĂM MỚI THẤY'), cols=CC, moc=True, giay=dict(
        tieu_de='VÀI KHOẢN PHÍ NHỎ, TÍNH THEO NĂM', so='Các báo 1/1/2027 · LuatVietnam 24/8/2022 · nhiều ngân hàng khác nhau', dau='MỖI NĂM', dieu=[
        ('Tin nhắn, 1 số', '216.000 Đ, CHƯA THUẾ'), ('Loa báo số dư', '132.000 Đ, GỒM THUẾ'), ('Thẻ nội địa (2022)', 'CAO NHẤT 100.000 Đ')]),
      say=("Nhìn rộng ra, tin nhắn chỉ là khoản dễ thấy. Tiếng loa báo số dư, nơi có thu, một năm một trăm ba mươi hai nghìn. "
           "Thẻ rút tiền trong nước có phí hằng năm, hồi năm hai nghìn không trăm hai mươi hai cao nhất khoảng một trăm nghìn. Cộng lại cũng thành tiền.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HN, cap=('PHÉP THỬ 5 PHÚT', 'PHÍ TIN NHẮN CẢ NHÀ/THÁNG'), cols=CC, moc=True,
      items=[('A. Dưới 20.000 đồng', G_), ('B. Từ 20.000 đến 60.000 đồng', V_), ('C. Trên 60.000 đồng', R_)],
      say=("Phép thử cho nhà mình: đếm mấy số điện thoại đang nhận tin. Số nào dưới hai mươi tin, lấy mức phí tháng. Số nào nhiều hơn, lấy số tin nhân giá mỗi tin. Rồi cộng cả nhà. "
           "A, dưới hai mươi nghìn, chắc chỉ một số nhận tin, tạm yên tâm. B, từ hai mươi đến sáu mươi nghìn, xem có số nào thừa. "
           "C, trên sáu mươi nghìn, nên ngồi lại với nhau một buổi tối.")),
 dict(k='checklist', anh=CHO, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRONG THÁNG MỘT'), cols=CC, moc=True,
      items=[('Dòng phí trừ trong tháng Một', V_), ('Biểu phí ngân hàng mình dùng', V_), ('Tin lạ rủ bấm link huỷ phí', R_)],
      say=("Ba điều nên theo dõi. Một, dòng phí bị trừ trong tháng Một. Hai, biểu phí của ngân hàng mình, vì nơi khác có thể đổi theo. "
           "Ba, tin lạ rủ bấm đường dẫn để hủy phí, thấy là xóa.")),
 D3('pk', (HIEN, 'dienthoai', 'relief'), (TRAM, 'noi', 'smile'), 'KẾT · TỐI MÙNG 1/1 · NHÀ CÔ HIỀN', ('TỜ GIẤY TỦ LẠNH', 'GẠCH ĐI MỘT DÒNG'),
    ("Tối mùng một, Bin gạch dòng sim cũ trên tờ giấy tủ lạnh. Cô Hiền mở ứng dụng, tìm thấy ly trà sữa bốn mươi lăm nghìn nằm ngay đó. "
     "Cô cười: hóa ra nó vẫn ở đây, chỉ là mẹ chưa biết chỗ tìm."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'PHÍ TIN NHẮN NHÀ ANH CHỊ'), cols=CC,
      say=("Tính theo mức mới, một tháng cả nhà anh chị mất bao nhiêu tiền tin nhắn? A, dưới hai mươi nghìn. B, từ hai mươi đến sáu mươi nghìn. Hay C, trên sáu mươi nghìn? "
           "Và trong nhà, ai là người cần giữ tin nhắn nhất?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Phí Tin Nhắn Ngân Hàng 18.000 Đồng/Tháng: Một Năm Mất Mấy?'
MT = ("Từ 1/1/2027, một ngân hàng lớn tăng phí tin nhắn báo số dư cho khách cá nhân nhận ít tin từ 10.000 lên 18.000 đồng/tháng (chưa gồm thuế). Một năm nhà mình mất bao nhiêu, bớt cách nào mà vẫn an toàn? "
      "Cô Hiền, 57 tuổi, nghỉ hưu ở Nam Định cũ, cùng con dâu Trâm và cháu Bin tính lại từ ba chi tiết đời thường. Có lần trước (năm 2022), cách tránh tin nhắn giả và một phép thử 5 phút. "
      "Số điện thoại, số tin nhắn của nhà cô Hiền là ví dụ để minh hoạ cách tính. Mỗi ngân hàng có biểu phí riêng, anh chị xem đúng biểu phí nơi mình dùng.\n\n"
      "Nguồn số liệu:\n"
      "• VietnamFinance 1/1/2027 (Loạt ngân hàng tăng một loại phí từ hôm nay); VietnamPlus 1/1/2027: mức phí mới, mức tăng\n"
      "• Người Quan Sát, Markettimes, Tạp chí Hàng không 1/1/2027: mức cá nhân chưa gồm thuế giá trị gia tăng; phí loa báo số dư 11.000 đồng/tháng ở một ngân hàng khác, đã gồm thuế\n"
      "• Kênh 14 30/12/2026; CafeF 13/12/2023: cách tính phí kèm ví dụ bằng tiền, lý do ngân hàng nêu. Đã đối chiếu thông báo ngày 23/12/2026 của chính ngân hàng\n"
      "• Nhân Dân 28/2/2022: cước nhà mạng thu ngân hàng 785–820 đồng/tin, mức phí đầu năm 2022; Tuổi Trẻ 29/8/2023: ý kiến chuyên gia viễn thông\n"
      "• Lần trước – Người Quan Sát 2/3/2022: thống nhất phương án 11.000 đồng/tháng, đã gồm thuế\n"
      "• Luật sư Việt Nam 1/9/2022: VNCERT/CC cảnh báo tin nhắn giả mạo ngân hàng\n"
      "• Báo Lâm Đồng 20/7/2026: tin nhắn không cần internet, ứng dụng cần kết nối mạng\n"
      "• LuatVietnam 24/8/2022: phí thường niên thẻ ghi nợ nội địa\n"
      "• Em tự tính: phí một tháng nhân 12 tháng, cộng thuế 10% khi có ghi; phí cả nhà là tổng phí từng người. Mốc A/B/C là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-04', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 4/1 07:00 đã có video khác thì chuyển 4/1 12:00 (kiểm lại trước khi đăng: ngân hàng có đổi/hoãn biểu phí không)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['phí tin nhắn ngân hàng', 'phí sms banking', 'phí sms banking 2027', 'phí báo số dư', 'biến động số dư', 'hủy sms banking', 'ngân hàng tăng phí', 'phí ngân hàng 2027', 'tin nhắn giả ngân hàng', 'chứng khoán Huy Nguyễn'],
    bia_hook=['CŨ 10.000Đ', 'NAY 18.000Đ'], badge='PHÍ TIN NHẮN / THÁNG', bia_anh=HN,
    bia_hook_b=['TIN BÁO SỐ DƯ', 'BỎ HAY GIỮ?'], badge_b='TĂNG PHÍ TỪ 1/1/2027',
    bia_hook_c=['18.000Đ/THÁNG', '1 NĂM MẤT MẤY?'], badge_c='NHÀ MÌNH ĐANG TRẢ?',
    reel_hook='PHÍ TIN NHẮN NGÂN HÀNG 18.000 ĐỒNG/THÁNG|MỘT NĂM MẤT BAO NHIÊU???',
    fb_post=("Từ 1/1/2027, một ngân hàng lớn tăng phí tin nhắn báo số dư từ 10.000 lên 18.000 đồng một tháng với khách nhận ít tin.\n"
             "👉 Cô Hiền nhẩm một năm mất 216 nghìn – nhưng nhà cô mất nhiều hơn thế. Vì sao?\n👉 Bỏ tin nhắn cho đỡ tốn thì có an toàn không?\n"
             "Ba chi tiết ở nhà cô và một phép thử 5 phút cho nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: PHÍ TIN NHẮN NGÂN HÀNG 18.000 ĐỒNG/THÁNG – NHÀ CÔ HIỀN (NV1 1/1/2027). %d cảnh 3D.\n" % n3 +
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
