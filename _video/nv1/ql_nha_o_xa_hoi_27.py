# -*- coding: utf-8 -*-
# NV1 23/12/2026 – VIDEO DÀI kênh chính "Nhà Ở Xã Hội 16,4 Triệu/m2, Trần Thu Nhập 50 Triệu: Mua Nổi?" (KEY CH2812XH, lô 20261223_0102, đăng thứ Hai 28/12/2026 10:00)
# KIỂM NĂM: mọi bài dưới đây đã mở trang gốc 23/12/2026 và đọc ngày đăng.
# Nguồn:
#  - CafeF 29/10/2026 13:44 "Công bố bán hàng nghìn căn nhà ở xã hội, giá từ hơn 12 triệu đồng/m²" (theo Sở Xây dựng TP Bắc Ninh): dự án Thống Nhất Smart City
#    (xã Yên Trung và xã Tam Đa) 658 căn bán; giá căn thường 16,44 triệu/m2 (góc 16,77; cạnh cầu thang 16,11), ĐÃ gồm VAT 5% và bảo trì 2%; nhận hồ sơ 15/11 đến 15/12.
#  - Thư viện pháp luật (bản tiếng Anh NĐ 136/2026/NĐ-CP, ký và hiệu lực 7/4/2026) + Thương hiệu & Công luận 9/4/2026: trần thu nhập thực nhận bình quân tháng
#    trong 12 tháng liền kề (bảng tiền công, tiền lương có xác nhận): độc thân 25 tr; độc thân nuôi con chưa thành niên 35 tr; vợ chồng (tổng) 50 tr;
#    UBND cấp tỉnh được đặt hệ số điều chỉnh (không vượt tỷ lệ thu nhập bình quân địa phương/cả nước). Mức cũ theo NĐ 261/2025 (LuatVietnam 11/10/2025): 20 / 30 / 40 tr.
#    Em CHƯA thấy văn bản Bắc Ninh công bố hệ số riêng -> dùng mức chung 50 tr và dặn hỏi Sở Xây dựng.
#  - Thư viện pháp luật 26/1/2026 (dẫn khoản 3,4,5 Điều 48 NĐ 100/2024 sửa bởi NĐ 261/2025): vay NHCSXH mua/thuê mua NOXH lãi 5,4%/năm; tối đa 80% giá trị
#    hợp đồng; tối đa 25 năm. DNSE 8/4/2026 (sau NĐ 136) vẫn ghi 5,4%, 25 năm, tối đa 80%.
#  - LuatVietnam 26/6/2026: Công văn 5341/NHNN-CSTT – NH thương mại cho người mua NOXH vay 6,5%/năm, áp dụng 1/7/2026 đến hết 31/12/2026.
#  - Vietnam+ (TTXVN) 7/11/2026 (báo cáo Bộ Xây dựng): lũy kế đến 10/2026 có 954 dự án, 926.329 căn (92,6% chỉ tiêu 1 triệu căn) – gồm 366 dự án/226.019 căn
#    ĐÃ HOÀN THÀNH, 298 dự án/369.735 căn đang khởi công/xây dựng, 290 dự án/330.575 căn được chấp thuận chủ trương đầu tư.
#  - Lần trước: VietNamNet 23/6/2026: NOXH Kim Chung (tòa CT3, xã Thiên Lộc, Hà Nội) 929 căn NOXH (bán, cho thuê, thuê mua) / 1.104 căn; 3.654 hồ sơ hợp lệ;
#    giá tạm tính 18,4 tr/m2 đã gồm VAT và bảo trì; căn khoảng 60 m2 khoảng 1,1 tỷ; bốc thăm trực tuyến 8h30 ngày 4/7.
# Em tự tính (python): căn 60 m2 (giả định) x 16,44 = 986,4 tr.
#   Nếu vay cả căn 986,4 tr, 300 tháng, 5,4%, trả gốc đều: gốc 3,29 + lãi 4,44 = 7,73 tr tháng đầu; /32 tr = 24%.
#   Vay 80% = 789,1 tr; trả trước 20% = 197,3 tr. Gốc đều: 2,63 + lãi 3,55 = 6,18 tr tháng đầu; /32 = 19%. Trả đều (niên kim) 4,80 tr/tháng (15%).
#   Cặp thu nhập 51 tr: 6,18/51 = 12%. Hồ sơ/căn Kim Chung: 3.654/929 = 3,9. Hoàn thành/1 triệu = 22,6%.
#   Hộp tiền 90 tr (giả định) -> thiếu 197,3 - 90 = 107,3 tr; để dành 5 tr/tháng (giả định) -> khoảng 21-22 tháng.
# Anh Khải (32, công nhân kỹ thuật KCN ở Yên Phong, Bắc Ninh), vợ chị Mai, anh Đạt (tổ trưởng): thu nhập 32 tr (19 + 13), 51 tr của nhà anh Đạt, hộp tiền 90 tr là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261223_0102'
KEY = 'CH2812XH'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HN = 'ov:Hanoi skyline night||Hanoi skyline'
KCN = 'File:Song Cong 1 Industrial Park 1.jpg'
KCN2 = 'File:Haiphong industrial park and docks in 2015 02.jpg'
CHUNGCU = 'File:Hoang Mai apartment complexes in 2016.jpg'
K35 = 'File:Khu chung cư K35 Tân Mai.jpg'
PHO = 'File:Old Quarter street scene, Hanoi (9) (38441045676).jpg'
XEMAY = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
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
def ANH(f, cap, say, cols=CC, **kw): return dict(k='text', anh=f, anh2=f, cap=cap, cols=cols, say=say, **kw)

KHAI = 'thang'; MAI = 'linh'; DAT = 'cuong'
S = [
 dict(k='noti', ch='Mở đầu', cap=('HAI VỢ CHỒNG 51 TRIỆU', 'TRẦN 50 TRIỆU'), cols=CR, noti=dict(gio='06:40', ngay='Thứ Hai 21/12', items=[
        ('Tin nhắn', 'Anh Đạt (tổ trưởng)', 'Bình quân 12 tháng nhà anh 51 triệu. Vượt trần rồi', R_),
        ('Ghi chú', 'Anh Khải', 'Nhà mình: anh 19 + Mai 13 = 32 triệu', V_)]),
      say=("Nếu thu nhập nhà anh chị chỉ cao hơn mức trần một triệu đồng, anh chị có còn được mua nhà ở xã hội không? "
           "Sáng thứ Hai, anh Khải, ba mươi hai tuổi, công nhân kỹ thuật một khu công nghiệp ở Yên Phong, Bắc Ninh, đọc tin nhắn của anh Đạt, tổ trưởng. "
           "Anh Đạt vừa cộng bảng lương mười hai tháng của hai vợ chồng: bình quân năm mươi mốt triệu đồng.")),
 D3('cf', (DAT, 'noi', 'worried'), (KHAI, 'dienthoai', 'smile'), 'TRƯA THỨ HAI · QUÁN CÀ PHÊ GẦN KHU CÔNG NGHIỆP', ('"VƯỢT ĐÚNG MỘT TRIỆU', 'LÀ ĐỨNG NGOÀI"'),
    ("Trưa thứ Hai, ở quán cà phê gần cổng khu công nghiệp, anh Đạt cười buồn: vượt đúng một triệu là đứng ngoài. "
     "Anh Khải thì yên tâm. Anh nhận khoảng mười chín triệu, chị Mai làm cùng khu, khoảng mười ba triệu, em giả định. "
     "Hai vợ chồng ba mươi hai triệu, còn cách trần xa. Anh tin chắc sẽ mua được.")),
 dict(k='bignum', short=True, anh=HN, cap=('TRẦN THU NHẬP VỢ CHỒNG', 'NGHỊ ĐỊNH 136/2026'), cols=CR,
      value=50, fmt='{:,.0f}', unit=' TRIỆU', top='TRẦN THU NHẬP THỰC NHẬN BÌNH QUÂN THÁNG CỦA HAI VỢ CHỒNG · NĐ 136/2026/NĐ-CP, HIỆU LỰC 7/4/2026',
      sub='Mức chung cả nước · tỉnh, thành có thể đặt hệ số riêng', col=V_,
      say=("Và đây là cú lật. Người vượt trần một triệu đứng ngoài, đúng luật. "
           "Nhưng người đủ điều kiện như anh Khải, chưa chắc đã mua được. "
           "Cuối phim có phép thử năm phút cho nhà anh chị.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng chữ trên bản tin', V_), ('2. Tờ thông báo ở khu trọ', V_), ('3. Hộp tiền của chị Mai', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, dòng chữ to trên bản tin dán ở căng tin nhà máy. "
           "Hai, tờ thông báo mở bán dán ở bảng tin khu trọ. Ba, chiếc hộp tiền chị Mai cất dưới gầm giường.")),
 # ---- Chương 1
 ANH(KCN, ('CÔNG NHÂN KỸ THUẬT', 'BA NĂM Ở TRỌ'),
     ("Hai vợ chồng anh Khải ở trọ gần khu công nghiệp đã ba năm. "
      "Năm nay, lần đầu tiên anh tính chuyện có một căn hộ đứng tên mình."), ch='Chương 1 – Đủ điều kiện, giá bao nhiêu?'),
 dict(k='giay', cap=('VỢ CHỒNG: TỐI ĐA 50 TRIỆU', 'BÌNH QUÂN 12 THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='TRẦN THU NHẬP MUA NHÀ Ở XÃ HỘI', so='NĐ 136/2026/NĐ-CP · hiệu lực 7/4/2026', dau='VĂN BẢN', dieu=[
        ('Độc thân', '25 TRIỆU/THÁNG'), ('Độc thân nuôi con nhỏ', '35 TRIỆU/THÁNG'), ('Hai vợ chồng cộng lại', '50 TRIỆU/THÁNG')]),
      say=("Trần thu nhập hiện hành theo Nghị định một trăm ba mươi sáu, hiệu lực từ ngày bảy tháng Tư. "
           "Người độc thân không quá hai mươi lăm triệu. Hai vợ chồng cộng lại không quá năm mươi triệu. "
           "Đây là tiền thực nhận theo bảng lương công ty xác nhận, bình quân mười hai tháng liền kề.")),
 dict(k='giay', cap=('THỐNG NHẤT SMART CITY', 'CĂN THƯỜNG 16,44 TRIỆU/M2'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ BÁN NHÀ Ở XÃ HỘI · BẮC NINH', so='Tóm tắt theo CafeF 29/10/2026 · Sở Xây dựng TP Bắc Ninh', dau='TIN THẬT', dieu=[
        ('Dự án Thống Nhất Smart City', '658 CĂN ĐỂ BÁN'), ('Giá căn thường', '16,44 TRIỆU/M2'), ('Đã gồm', 'VAT 5% VÀ BẢO TRÌ 2%')]),
      say=("Cuối tháng Mười, CafeF đưa tin Sở Xây dựng thành phố Bắc Ninh công bố dự án Thống Nhất Smart City, ở xã Yên Trung và xã Tam Đa, có sáu trăm năm mươi tám căn để bán. "
           "Căn thường khoảng mười sáu phẩy bốn triệu đồng một mét vuông, đã gồm thuế và phí bảo trì.")),
 dict(k='giay', cap=('CĂN 60 M2', 'KHOẢNG 986 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='CĂN HỘ NHÀ ANH KHẢI NHẮM (VÍ DỤ GIẢ ĐỊNH)', so='60 m2 x 16,44 triệu/m2', dau='EM TÍNH', dieu=[
        ('Diện tích giả định', '60 M2'), ('Giá căn thường', '16,44 TRIỆU/M2'), ('Giá cả căn', 'KHOẢNG 986 TRIỆU')]),
      say=("Em giả định căn rộng sáu mươi mét vuông. Nhân lên, cả căn khoảng chín trăm tám mươi sáu triệu đồng, em tự tính. "
           "Điều này nghĩa là gì với túi tiền anh chị? Gần một tỷ, bằng khoảng ba mươi mốt tháng thu nhập của cả hai vợ chồng anh Khải.")),
 D3('nh', (KHAI, 'noi', 'smile'), None, 'CHIỀU THỨ HAI · QUẦY TƯ VẤN VAY', ('"LÃI ƯU ĐÃI BAO NHIÊU', 'HẢ CHỊ?"'),
    ("Chiều thứ Hai tan ca, anh Khải ghé phòng giao dịch Ngân hàng Chính sách xã hội. Đây là ngân hàng Nhà nước cho người thu nhập thấp vay ưu đãi. "
     "Chị nhân viên nói lãi vay mua nhà ở xã hội là năm phẩy bốn phần trăm, tính theo năm, thời hạn tối đa hai mươi lăm năm."), nv=True),
 D3('nh', (KHAI, 'dienthoai', 'smile'), None, 'CHIỀU THỨ HAI · QUẦY TƯ VẤN VAY', ('"KHI NÀO CÓ HỢP ĐỒNG', 'ANH QUAY LẠI NHÉ"'),
    ("Chị dặn khi nào có hợp đồng mua bán thì quay lại, ngân hàng mới tính được mức cho vay cụ thể. "
     "Anh Khải ra về, trong đầu đã có một phép tính."), nguoc=True, nv=True),
 dict(k='giay', cap=('NẾU VAY CẢ CĂN', 'THÁNG ĐẦU HƠN 7,7 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='ANH KHẢI TÍNH NHẨM (VÍ DỤ GIẢ ĐỊNH)', so='Vay 986 triệu · 25 năm · lãi 5,4%/năm · trả gốc đều', dau='EM TÍNH', dieu=[
        ('Gốc mỗi tháng', '3,29 TRIỆU'), ('Lãi tháng đầu', '4,44 TRIỆU'), ('Tháng đầu, chia 32 triệu', '7,73 TRIỆU · 24%')]),
      say=("Anh tính như thể vay đủ cả căn, trả hai mươi lăm năm, gốc chia đều, lãi tính trên số còn nợ. "
           "Tháng đầu, hơn bảy triệu bảy trăm nghìn đồng, em tự tính. "
           "Khoảng hai mươi tư phần trăm thu nhập hai vợ chồng. Anh Khải thấy gánh được.")),
 dict(k='noti', cap=('BẢN TIN CĂNG TIN:', '"ĐẠT GẦN 93%"'), cols=CC, moc=True, noti=dict(gio='18:20', ngay='Thứ Hai 21/12', items=[
        ('Tin tức', 'Tóm tắt theo Vietnam+ · 7/11/2026', 'Đề án 1 triệu căn nhà ở xã hội: đã đạt gần 93% chỉ tiêu', V_)]),
      say=("Tối đó, anh xem lại ảnh tờ bản tin ở căng tin. Dòng chữ to nhất: đề án một triệu căn nhà ở xã hội đã đạt gần chín mươi ba phần trăm chỉ tiêu. "
           "Anh nghĩ, nhà sắp đủ cho mọi người rồi.")),
 dict(k='call', cap=('"TỜ THÔNG BÁO Ở KHU TRỌ', 'EM CHƯA ĐỌC KỸ"'), cols=CC, moc=True, call=dict(ten='Mai', phu='Đang gọi', mau=G_, loi=[
        'Bảng tin khu trọ có tờ thông báo mở bán', 'Em chụp rồi mà chưa đọc kỹ', 'Tối mai mình ngồi tính nhé']),
      say=("Chị Mai kể bảng tin khu trọ có tờ thông báo mở bán nhà ở xã hội từ tháng Mười Một. "
           "Chị chụp lại rồi nhưng chưa đọc kỹ. Hai vợ chồng hẹn tối thứ Ba ngồi tính.")),
 ANH(CHUNGCU, ('CĂN HỘ ĐẦU TIÊN', 'ĐỨNG TÊN MÌNH?'),
     ("Đêm ấy, lần đầu tiên, căn hộ không còn là chuyện xa xôi với anh Khải."), cols=CC),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Lần trước: Hà Nội, tháng Bảy năm nay', cap=('929 CĂN', '3.654 HỒ SƠ HỢP LỆ'), cols=CC, moc=True, giay=dict(
        tieu_de='NHÀ Ở XÃ HỘI KIM CHUNG · HÀ NỘI', so='Tóm tắt theo VietNamNet 23/6/2026', dau='LẦN TRƯỚC', dieu=[
        ('Căn nhà ở xã hội', '929 CĂN, 589 CĂN BÁN'), ('Hồ sơ hợp lệ', '3.654 HỒ SƠ'), ('Giá tạm tính, gồm VAT, bảo trì', '18,4 TRIỆU/M2')]),
      say=("Lần trước gần nhất là ở Hà Nội. Cuối tháng Sáu năm nay, VietNamNet đưa tin dự án nhà ở xã hội Kim Chung có chín trăm hai mươi chín căn, trong đó năm trăm tám mươi chín căn bán. Dự án "
           "nhận tới ba nghìn sáu trăm năm mươi tư hồ sơ hợp lệ. Giá tạm tính mười tám phẩy bốn triệu đồng một mét vuông.")),
 ANH(K35, ('GẦN 4 HỒ SƠ', 'TRANH 1 CĂN'),
     ("Chia ra, gần bốn hồ sơ đủ điều kiện tranh một căn, em tự tính. "
      "Nghĩa là cứ bốn nhà đủ chuẩn, khoảng ba nhà ra về tay không."), cols=CR),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: giá gồm VAT, bảo trì', V_), ('Giống: dưới 20 triệu/m2', V_), ('Khác: Hà Nội có thuê mua', G_), ('Khác: HN đã công bố số hồ sơ', R_)],
      say=("Hai điểm giống. Cả hai dự án công bố giá đã gồm thuế và phí bảo trì. Và cả hai đều dưới hai mươi triệu đồng một mét vuông. "
           "Hai điểm khác. Kim Chung có cả căn bán, cho thuê và thuê mua. Thuê mua là ở trước, trả tiền dần, hết hạn thì nhà thành của mình. Còn sáu trăm năm mươi tám căn ở Thống Nhất là để bán. "
           "Và Hà Nội đã công bố số hồ sơ; với đợt Bắc Ninh này, em chưa thấy con số công bố, nên không biết tỷ lệ trúng.")),
 D3('pk', (KHAI, 'noi', 'worried'), (MAI, 'noi', 'worried'), 'TỐI THỨ BA · PHÒNG TRỌ NHÀ ANH KHẢI', ('"NHÀ MÌNH', 'MUA NỔI KHÔNG ANH?"'),
    ("Tối thứ Ba, chị Mai đặt chiếc hộp tiền lên bàn. Chị hỏi ba câu. Nhà mình có thật sự đủ điều kiện không? "
     "Còn kịp nộp hồ sơ không? Và nói thẳng, nhà mình mua nổi không? Anh Khải hẹn sáng thứ Năm đi hỏi cho rõ.")),
 dict(k='chat', cap=('"ANH HỎI GIÚP', 'TRƯỚC KHI NỘP NHÉ"'), cols=CC, moc=True, chat=dict(ten='Mai', tv='Đang hoạt động', gio='22:10', mau=G_, msgs=[
        ('Mai', 'Em gửi anh ảnh tờ thông báo đây'),
        ('me', 'Sáng thứ Năm anh đi hỏi'),
        ('Mai', 'Anh mang theo cả bảng lương nhé')]),
      say=("Chị Mai gửi ảnh tờ thông báo. Anh Khải chưa mở ra xem.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (KHAI, 'noi', 'worried'), 'SÁNG THỨ NĂM · VĂN PHÒNG HUY NGUYỄN', ('"NHÀ EM', 'MUA NỔI KHÔNG ANH?"'),
    ("Sáng thứ Năm, anh Khải ghé em. Câu đủ điều kiện thu nhập, em trả lời ngay: ba mươi hai triệu, dưới mức chung năm mươi triệu. "
     "Ba câu của chị Mai, em ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (KHAI, 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG CHỮ TRÊN BẢN TIN', ('CHI TIẾT 1: ĐÃ HOÀN THÀNH', 'KHOẢNG 226 NGHÌN CĂN'),
    ("Chi tiết một, dòng chữ gần chín mươi ba phần trăm trên bản tin. Theo Vietnam Plus ngày bảy tháng Mười Một, con số ấy gộp cả căn đã xong, căn đang xây và căn mới được chấp thuận đầu tư. "
     "Căn đã hoàn thành, đến tháng Mười, là khoảng hai trăm hai mươi sáu nghìn căn, tức chưa tới hai mươi ba phần trăm mục tiêu một triệu căn, em tự tính."), nguoc=True),
 dict(k='bars', anh=HN, cap=('ĐÃ XONG KHOẢNG 23%', 'MỤC TIÊU 1 TRIỆU CĂN'), cols=CR, moc=True,
      top='NHÀ Ở XÃ HỘI LŨY KẾ ĐẾN THÁNG 10/2026 (NGHÌN CĂN) · VIETNAM+ 7/11/2026, BÁO CÁO BỘ XÂY DỰNG',
      bars=[('Đã hoàn thành', 226, G_, '226'), ('Đang xây dựng', 370, V_, '370'), ('Mới chấp thuận', 331, R_, '331')],
      say=("Đang xây khoảng ba trăm bảy mươi nghìn căn. "
           "Điều này nghĩa là gì với túi tiền anh chị? Ở Hà Nội, Kim Chung gần bốn hồ sơ một căn. Ở Bắc Ninh chưa có số công bố. Dự án Thống Nhất đã mở nhiều đợt trong năm, nên chuẩn bị hồ sơ cho đợt sau là có cơ sở.")),
 D3('vp', ('huy', 'chitay', 'smile'), (KHAI, 'noi', 'worried'), 'CHI TIẾT 2 · TỜ THÔNG BÁO Ở KHU TRỌ', ('CHI TIẾT 2: HẠN NỘP', 'ĐÃ QUA NGÀY 15/12'),
    ("Chi tiết hai, tờ thông báo ở khu trọ. Em mở ảnh chị Mai chụp. Theo CafeF, đợt Thống Nhất Smart City nhận hồ sơ từ ngày mười lăm tháng Mười Một đến ngày mười lăm tháng Mười Hai. "
     "Đợt này đã đóng từ tuần trước."), nguoc=True),
 ANH(KCN2, ('ĐỢT SAU: CHUẨN BỊ', 'XÁC NHẬN 12 THÁNG LƯƠNG'),
     ("Bài học là hồ sơ phải sẵn trước khi đợt mới mở. Với người có hợp đồng lao động, công ty xác nhận bảng lương mười hai tháng liền kề. "
      "Nếu có tháng tăng ca nhiều, bình quân có thể đội lên, như nhà anh Đạt."), cols=CC),
 D3('vp', ('huy', 'chitay', 'smile'), (KHAI, 'noi', 'worried'), 'CHI TIẾT 3 · HỘP TIỀN CỦA CHỊ MAI', ('CHI TIẾT 3: CHỈ VAY TỐI ĐA', '80% GIÁ TRỊ HỢP ĐỒNG'),
    ("Chi tiết ba, chiếc hộp tiền. Theo Nghị định một trăm, sửa đổi năm hai nghìn không trăm hai mươi lăm, Ngân hàng Chính sách xã hội cho vay tối đa tám mươi phần trăm giá trị hợp đồng mua nhà. "
     "Hai mươi phần trăm còn lại phải là tiền nhà anh: khoảng một trăm chín mươi bảy triệu đồng, em tự tính. "
     "Hộp tiền chị Mai để dành bốn năm nay có khoảng chín mươi triệu, số giả định. Còn thiếu hơn một trăm triệu."), nguoc=True),
 dict(k='giay', cap=('VAY 789 TRIỆU', 'THÁNG ĐẦU GẦN 6,2 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='KHI VAY 80% (VÍ DỤ GIẢ ĐỊNH)', so='Vay 789 triệu · 25 năm · 5,4%/năm · trả gốc đều', dau='EM TÍNH', dieu=[
        ('Tiền phải tự có (20%)', 'KHOẢNG 197 TRIỆU'), ('Trả tháng đầu', '6,18 TRIỆU'), ('Chia thu nhập 32 triệu', 'KHOẢNG 19%')]),
      say=("Bù lại, phần vay chỉ còn khoảng bảy trăm tám mươi chín triệu. Tháng đầu trả gần sáu triệu hai trăm nghìn đồng, khoảng mười chín phần trăm thu nhập, em tự tính. "
           "Nhà anh Đạt, khoản ấy chỉ khoảng mười hai phần trăm thu nhập, nhưng không được mua.")),
 D3('vp', ('huy', 'chitay', 'smile'), (KHAI, 'noi', 'relief'), 'TRẢ LỜI BA CÂU CỦA CHỊ MAI', ('TRẢ GÓP: NỔI', 'TIỀN TRẢ TRƯỚC: CHƯA'),
    ("Vậy em trả lời thẳng ba câu của chị Mai. Đủ điều kiện thu nhập: có, theo mức chung. Em chưa thấy Bắc Ninh công bố hệ số riêng, trước khi nộp, anh hỏi Sở Xây dựng. "
     "Kịp đợt này không: không, hạn đã qua. Mua nổi không: tiền trả góp thì nổi. Cái chưa nổi là hơn một trăm triệu tiền trả trước còn thiếu, và một suất trúng khi nhiều nhà cùng nộp.")),
 dict(k='noti', cap=('GÓI NGÂN HÀNG THƯƠNG MẠI 6,5%', 'ÁP DỤNG TỚI HẾT 31/12/2026'), cols=CC, moc=True, noti=dict(gio='10:05', ngay='Thứ Năm 24/12', items=[
        ('Tin tức', 'Tóm tắt theo LuatVietnam · 26/6/2026', 'Người mua nhà ở xã hội vay ngân hàng thương mại 6,5%/năm, từ 1/7 đến hết 31/12/2026', V_)]),
      say=("Còn một lối nữa. Theo LuatVietnam, người mua nhà ở xã hội vay ở một số ngân hàng thương mại được lãi sáu phẩy năm phần trăm. "
           "Nhưng mức đó áp dụng tới hết ngày ba mươi mốt tháng Mười Hai năm nay. Cách tính đã có: người dưới ba mươi lăm tuổi được vay thấp hơn lãi bình quân bốn ngân hàng nhà nước. Còn con số cụ thể cho nửa đầu năm hai nghìn không trăm hai mươi bảy thì chưa công bố, em không đoán.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho nhà anh Khải', anh=HN, cap=('3 CON ĐƯỜNG', 'KHI CÒN THIẾU TIỀN TRẢ TRƯỚC'), cols=CC, moc=True,
      cards=[('ĐỂ DÀNH, CHỜ ĐỢT SAU', '5 triệu mỗi tháng', 'khoảng 22 tháng đủ'), ('MƯỢN NGƯỜI THÂN', 'Nộp ngay đợt gần nhất', 'Thêm một khoản nợ'), ('THUÊ, THUÊ MUA', 'Ở trước, trả dần', 'Hỏi kỹ điều kiện')],
      say=("Nhà anh Khải có ba con đường, em không chọn thay. Một, để dành rồi nộp đợt sau. Nếu dồn được khoảng năm triệu đồng mỗi tháng, gần gấp ba mức để dành trước giờ, thì chừng hai mươi hai tháng là đủ, em tự tính. "
           "Hai, mượn người thân cho kịp đợt gần nhất, nhưng thêm một khoản nợ. Ba, hỏi các dự án có nhà thuê mua.")),
 ANH(XEMAY, ('MỖI SÁNG', 'VẪN LÀ CHUYẾN XE ĐI LÀM'),
     ("Sáng thứ Sáu, anh Khải vẫn chạy xe máy tới nhà máy, trong túi áo có tờ giấy ghi ba con đường."), cols=CC),
 dict(k='chat', cap=('"EM CHIA HỘP TIỀN', 'LÀM HAI NGĂN"'), cols=CC, moc=True, chat=dict(ten='Mai', tv='Đang hoạt động', gio='12:15', mau=G_, msgs=[
        ('Mai', 'Em chia hộp tiền làm hai ngăn rồi'),
        ('me', 'Ngăn nhà riêng, ngăn chi tiêu riêng'),
        ('Mai', 'Tháng sau mình gửi thêm vào ngăn nhà')]),
      say=("Trưa thứ Sáu, chị Mai nhắn đã chia hộp tiền làm hai ngăn: một ngăn cho căn nhà, một ngăn chi tiêu.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HN, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN CÓ SẴN SO VỚI 20% GIÁ CĂN'), cols=CC, moc=True,
      items=[('A. Đủ 20% giá căn trở lên', G_), ('B. Từ một nửa đến gần đủ', V_), ('C. Chưa tới một nửa', R_)],
      say=("Phép thử cho nhà mình. Trước hết, xem thu nhập hai vợ chồng có dưới mức trần không. "
           "Rồi lấy tiền mặt đang có chia cho hai mươi phần trăm giá căn. "
           "A, đủ hoặc hơn. B, từ một nửa đến gần đủ. C, chưa tới một nửa. Ba mốc em tự đặt.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC ĐỢT MỞ BÁN SAU'), cols=CC, moc=True,
      items=[('Thông báo mở bán của Sở Xây dựng', V_), ('Hệ số thu nhập nơi mình nộp', V_), ('Lãi vay ưu đãi sau 31/12', V_)],
      say=("Ba điều nên theo dõi. Một, hạn nộp hồ sơ Sở Xây dựng nơi anh chị làm việc thông báo. "
           "Hai, hệ số điều chỉnh trần thu nhập nơi anh chị nộp, nếu có. Ví dụ, thành phố đặt hệ số lớn hơn một thì trần ở đó cao hơn năm mươi triệu. Ba, lãi vay ưu đãi ở ngân hàng thương mại sau ngày ba mươi mốt tháng Mười Hai.")),
 D3('cf', (KHAI, 'noi', 'relief'), (MAI, 'noi', 'smile'), 'KẾT · SÁNG CHỦ NHẬT · QUÁN CÀ PHÊ', ('CHƯA CÓ NHÀ', 'ĐÃ CÓ KẾ HOẠCH'),
    ("Sáng Chủ nhật, ở quán cà phê quen, anh Khải ghi vào sổ: lần sau đọc hạn nộp trước. "
     "Chị Mai đếm lại ngăn tiền cho căn nhà. Họ chưa có nhà, nhưng đã biết mình đang thiếu cái gì."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN TRẢ TRƯỚC NHÀ Ở XÃ HỘI'), cols=CC,
      say=("Tiền mặt nhà anh chị đang có bằng bao nhiêu phần hai mươi phần trăm giá căn? "
           "A, đủ hoặc hơn. B, từ một nửa đến gần đủ. Hay C, chưa tới một nửa? Nhà ở C sẽ để dành chờ đợt sau, mượn người thân, hay tìm nhà thuê mua?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Nhà Ở Xã Hội Bắc Ninh 16,4 Triệu/m2, Trần 50 Triệu: Mua Nổi?'
MT = ("Nhà ở xã hội ở Bắc Ninh: căn thường dự án Thống Nhất Smart City giá 16,44 triệu đồng/m2 (đã gồm VAT và bảo trì), trần thu nhập hai vợ chồng 50 triệu đồng/tháng. "
      "Công nhân khu công nghiệp có mua nổi không? Anh Khải, 32 tuổi, công nhân kỹ thuật ở Yên Phong, Bắc Ninh, và vợ là chị Mai, thu nhập hai vợ chồng 32 triệu (ví dụ giả định), "
      "cùng anh Đạt, tổ trưởng, thu nhập hai vợ chồng 51 triệu (ví dụ giả định). Ba chi tiết, một lần trước (Kim Chung, Hà Nội, 2026) và một phép thử 5 phút. "
      "Lưu ý: 50 triệu là mức chung cả nước theo NĐ 136/2026; UBND cấp tỉnh/thành có thể đặt hệ số điều chỉnh riêng – hỏi Sở Xây dựng nơi nộp hồ sơ. Diện tích 60 m2, số tiền để dành là giả định.\n\n"
      "Nguồn số liệu:\n"
      "• CafeF 29/10/2026 (theo Sở Xây dựng TP Bắc Ninh): Thống Nhất Smart City (xã Yên Trung, xã Tam Đa) 658 căn bán, căn thường 16,44 triệu/m2, đã gồm VAT 5% và bảo trì 2%\n"
      "• Nghị định 136/2026/NĐ-CP (ký và hiệu lực 7/4/2026; Thư viện pháp luật; Thương hiệu & Công luận 9/4/2026): thu nhập thực nhận bình quân tháng trong 12 tháng liền kề – độc thân ≤25 triệu, độc thân nuôi con chưa thành niên ≤35 triệu, vợ chồng ≤50 triệu; UBND cấp tỉnh được quy định hệ số điều chỉnh. Mức trước đó theo NĐ 261/2025 (LuatVietnam 11/10/2025): 20/30/40 triệu\n"
      "• Thư viện pháp luật 26/1/2026 (khoản 3, 4, 5 Điều 48 NĐ 100/2024, sửa bởi NĐ 261/2025): vay Ngân hàng Chính sách xã hội mua, thuê mua nhà ở xã hội lãi 5,4%/năm, thời hạn tối đa 25 năm, cùng mức vốn cho vay tối đa\n"
      "• LuatVietnam 26/6/2026: Công văn 5341/NHNN-CSTT – người mua nhà ở xã hội vay ngân hàng thương mại 6,5%/năm, áp dụng 1/7/2026 đến hết 31/12/2026\n"
      "• Vietnam+ (TTXVN) 7/11/2026, theo Bộ Xây dựng: tiến độ Đề án 1 triệu căn nhà ở xã hội, lũy kế đến tháng 10/2026 (đạt gần 93% chỉ tiêu, chia theo nhóm đã hoàn thành / đang xây / được chấp thuận)\n"
      "• Vietnam+ 26/6/2026: từ 1/7/2026, người mua nhà ở xã hội dưới 35 tuổi vay lãi thấp hơn lãi bình quân 4 ngân hàng thương mại nhà nước – 5 năm đầu thấp hơn 2 điểm, 10 năm tiếp theo thấp hơn 1 điểm; mức cụ thể cho nửa đầu 2027 chưa công bố\n• Lần trước – VietNamNet 23/6/2026: Kim Chung (tòa CT3, xã Thiên Lộc, Hà Nội) 929 căn nhà ở xã hội (bán, cho thuê, thuê mua; trong đó 589 căn bán), 3.654 hồ sơ hợp lệ, giá tạm tính 18,4 triệu/m2 đã gồm VAT và bảo trì, bốc thăm trực tuyến 4/7/2026\n"
      "• Em tự tính: căn 60 m2 × 16,44 = 986,4 triệu. Nếu vay cả căn, 25 năm, 5,4%, trả gốc đều: tháng đầu 3,29 + 4,44 = 7,73 triệu (24% của 32 triệu). "
      "Cách tính khoản vay thực tế, tiền tự có và số căn đã hoàn thành trên mục tiêu được trình bày trong video (chương 3). "
      "3.654 ÷ 929 ≈ 3,9 hồ sơ/căn. Ba mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Tin vĩ mô, chính sách nhà ở cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-28', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 28/12 đã đủ thì chuyển 29/12 10:00 (kiểm lại: NĐ 136/2026 còn hiệu lực, lãi NHCSXH 5,4%, Bắc Ninh có công bố hệ số thu nhập riêng chưa)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['nhà ở xã hội', 'nhà ở xã hội Bắc Ninh', 'điều kiện mua nhà ở xã hội', 'trần thu nhập nhà ở xã hội', 'nghị định 136/2026', 'vay mua nhà ở xã hội', 'ngân hàng chính sách xã hội', 'giá nhà ở xã hội 2026', 'công nhân mua nhà', 'chứng khoán Huy Nguyễn'],
    bia_hook=['16,44 TR/M2', 'AI MUA ĐƯỢC???'], badge='BẮC NINH · NĐ 136/2026', bia_anh=HN,
    bia_hook_b=['ĐỦ ĐIỀU KIỆN', 'MUA NỔI???'], badge_b='CÔNG NHÂN KCN BẮC NINH',
    bia_hook_c=['KIM CHUNG HN', '3.654 HỒ SƠ???'], badge_c='KIM CHUNG HÀ NỘI 2026',
    reel_hook='NHÀ Ở XÃ HỘI 16,4 TRIỆU/M2|CÔNG NHÂN MUA NỔI KHÔNG???',
    fb_post=("Nhà ở xã hội Bắc Ninh: căn thường 16,44 triệu/m2 đã gồm VAT và bảo trì (CafeF 29/10/2026); trần thu nhập hai vợ chồng 50 triệu/tháng (NĐ 136/2026).\n"
             "👉 Vượt trần 1 triệu là đứng ngoài – còn người đủ điều kiện thì mua nổi không?\n👉 Hà Nội năm nay: 3.654 hồ sơ cho 929 căn.\n"
             "Ba chi tiết và một phép thử 5 phút cho nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: NHÀ Ở XÃ HỘI MUA NỔI KHÔNG (NV1 23/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ntp = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    nanh = sum(1 for c in S if str(c.get('anh', '')).startswith('File:'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh | ảnh thật %d' % (100 * t3 / tong, n3, 100 * tp / tong, ntp, len(S), nanh))
    from collections import defaultdict
    bc = defaultdict(int)
    for c in S:
        if c['k'] == '3d': bc[c['set']] += len(c['say'].split())
    print('bối cảnh 3D:', {k: '%.1f%%' % (100 * v / t3) for k, v in bc.items()}, '| số bối cảnh', len(bc))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
