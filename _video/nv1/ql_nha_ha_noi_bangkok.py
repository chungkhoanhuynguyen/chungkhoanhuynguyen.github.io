# -*- coding: utf-8 -*-
# NV1 21/12/2026 – VIDEO DÀI kênh chính "Chung Cư Hà Nội 86 Triệu/m2: Mấy Năm Thu Nhập So Bangkok?" (KEY CH2312NB, lô 20261221_0203, đăng thứ Tư 23/12/2026 20:00)
# Nguồn (đã mở trang gốc 21/12/2026; KIỂM NĂM: mọi bài dưới đây đăng năm 2026, trừ phần "lần trước" 1997):
#  - Báo Pháp luật VN (Doanh nhân) 16/10/2026 (theo CBRE): giá chào bán sơ cấp căn hộ trung bình toàn TT Hà Nội quý III/2026 khoảng 86 tr đ/m2 THÔNG THỦY, chưa VAT, phí bảo trì, chiết khấu;
#    giảm 9% so quý trước, 6% so cùng kỳ; mở bán mới khoảng 6.200 căn, giảm 28% so quý trước, 40% so cùng kỳ 2025; nhiều chủ đầu tư lùi lịch mở bán.
#    (Bài có nhắc lãi vay thả nổi – video này KHÔNG dùng, để video lãi vay riêng.)
#  - Thời báo Tài chính VN 16/10/2026 (CBRE, Savills): sơ cấp nội đô Hà Nội trung bình 102 tr đ/m2 quý III/2026.
#  - CBRE Thailand "Bangkok Overall Figures Q2 2026" (PDF, trang công bố 18/8/2026): giá chào bán trung bình căn hộ đang bán trên giấy/đang xây khu Midtown & ngoại vi (Suburban)
#    101.966 baht/m2 (quý trước 105.065). Khu trung tâm (Downtown) không có số baht/m2 => rổ Bangkok KHÔNG tính trung tâm (thấp hơn mặt bằng toàn thành phố).
#  - MoMo (trang tỷ giá, cập nhật 12:15 16/12/2026): 1.000 THB = 747.130 VND (tỷ giá tham khảo).
#  - CafeF 17/12/2026: Vietcombank mua chuyển khoản 25.880 đ/USD chiều 17/12 (dùng cho phía Hà Nội). Kaohoon International 18/12/2026: baht yếu tới 34,17 baht/USD (dùng cho phía Bangkok, tính toàn bằng baht).
#  - CBRE Thailand Q2 2026: lấp đầy văn phòng 79,6%; ThaiPR 3/12/2026 (CBRE Q3/2026): lấp đầy văn phòng 79,8%. PDF CBRE Q3 Bangkok không mở được => dùng giá quý II. CBRE Thái không ghi diện tích gross/net.
#  - The Nation 12/7/2026: Ngân hàng Thế giới xếp hạng 2026 (dựa trên GNI/người năm 2025, VIR 2/7/2026): Thái Lan 7.690 USD; Việt Nam 4.970 USD, lần đầu vào nhóm thu nhập trung bình cao.
#  - The Nation 14/10/2026 (theo Krungthep Turakij; Cushman & Wakefield Thái Lan): Bangkok hơn 65.300 căn hộ chưa bán, khoảng 370 tỷ baht; 55% tồn kho giá dưới 3 triệu baht
#    hoặc không quá 100.000 baht/m2; "kinh tế yếu kéo sức mua", "khả năng vay mua nhà vẫn là trở ngại lớn" với người mua trong nước. (The Star 14/10/2026 đăng lại.)
#  - Báo Văn hóa 25/11/2026: theo Luật Nhà ở 2023, người mua căn hộ đóng kinh phí bảo trì bằng 2% giá trị căn hộ, tính riêng với giá bán, ghi trong hợp đồng.
#  - Lần trước: Ngân hàng Trung ương Thái Lan (trang "Lessons learnt from the Asian Financial Crisis"): baht neo 25 baht/USD; 2/7/1997 thả nổi; bất động sản (đất, nhà, văn phòng,
#    căn hộ cao cấp) mở rộng mạnh, đầu cơ. FRBSF Economic Letter 7/11/1997 ("Lessons from Thailand"): cuối 1996 tỷ lệ văn phòng trống ở Bangkok trên 20%, nhà ở và thương mại cũng thừa;
#    đến 24/10/1997 baht mất giá 60% so với USD; 58 trong 91 công ty tài chính bị đình chỉ hoạt động.
# Em tự tính: 70 m2 x 86 tr = 6,02 tỷ; 70 x 101.966 = 7,14 tr baht x 747,13 = 5,33 tỷ; 101.966 x 747,13 = 76,2 tr đ/m2;
#   GNI VN 4.970 x 25.880 = 128,6 tr đ; 6,02 tỷ / 128,6 tr = 46,8 năm; Bangkok bằng baht: 7,14 tr baht / (7.690 x 34,17 = 262.767 baht) = 27,2 năm; 7.690/4.970 = 1,55 lần;
#   2% x 6,02 tỷ = 120 tr. Đây là so TƯƠNG ĐỐI: khác kỳ (HN quý III, BK quý II), khác rổ (HN cả TP, BK không tính trung tâm), GNI/người cả nước (kể cả trẻ em) không phải lương.
#   Mốc phép thử A/B/C (10 và 20 năm thu nhập cả nhà) tự đặt.
# Chị Kiều (33, giáo viên tiếng Anh Hà Nội), chị Pim (bạn đại học, người Thái, làm ở Bangkok), chị Mai (đồng nghiệp), mẹ chị Kiều là nhân vật hư cấu.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261221_0203'
KEY = 'CH2312NB'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HN = 'ov:Hanoi skyline night||Hanoi skyline'
BK = 'File:Bangkok_-_City_skyline_at_sunset.JPG'
BK2 = 'File:Bangkok_Skyline_from_Movenpick_Hotel,_Asok,_Bangkok_at_night.jpg'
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

KIEU = 'trang'; MAI = 'thuyto'; ME = 'me'
S = [
 dict(k='noti', ch='Mở đầu', cap=('70 M2 Ở HÀ NỘI', 'BAO NHIÊU NĂM THU NHẬP?'), cols=CR, noti=dict(gio='08:40', ngay='Thứ Bảy 19/12', items=[
        ('Tin nhắn', 'Nhà mẫu', 'Mời chị xem căn 70 m2 sáng nay', V_),
        ('Tin nhắn', 'Pim (Bangkok)', 'Tớ vừa xem một căn hộ ở Bangkok, rẻ hơn tớ tưởng', G_)]),
      say=("Một căn hộ bảy mươi mét vuông ở Hà Nội, anh chị phải đi làm bao nhiêu năm mới mua nổi? "
           "Sáng thứ Bảy, chị Kiều, ba mươi ba tuổi, giáo viên tiếng Anh ở Hà Nội, nhận hai tin nhắn. "
           "Một của nhà mẫu: mời chị xem căn bảy mươi mét vuông. Một của Pim, người Thái học cùng lớp đại học, đang làm ở Bangkok: tớ vừa xem một căn hộ, rẻ hơn tớ tưởng.")),
 D3('cf', (MAI, 'noi', 'smile'), (KIEU, 'dienthoai', 'worried'), 'SÁNG THỨ BẢY · QUÁN CÀ PHÊ VỈA HÈ', ('"GIÁ NÀY LÀ GIÁ', 'TRỌN GÓI CHƯA CHỊ?"'),
    ("Xem nhà mẫu xong, chị Kiều ngồi quán vỉa hè với chị Mai, đồng nghiệp cùng trường. Trên bàn là tờ rơi, dòng chữ nhỏ cuối trang chị chưa đọc. "
     "Chị Mai chỉ bãi đất quây tôn bên kia đường, cạnh trường: quây ba năm rồi, chưa thấy mở bán. "
     "Rồi chị hỏi: giá trên tờ rơi là trọn gói chưa? Chị Kiều lắc đầu, không chắc.")),
 dict(k='bignum', short=True, anh=HN, cap=('HÀ NỘI: 86 TRIỆU MỖI M2', 'CAO HƠN BANGKOK NGOÀI TRUNG TÂM'), cols=CR,
      value=86, fmt='{:,.0f}', unit=' TRIỆU/M2', top='GIÁ CHÀO BÁN SƠ CẤP CĂN HỘ HÀ NỘI QUÝ III/2026 · TÍNH THEO THÔNG THỦY',
      sub='CBRE, theo Báo Pháp luật Việt Nam 16/10/2026', col=R_,
      say=("Và đây là cú lật. Theo CBRE, giá chào bán căn hộ mới ở Hà Nội quý Ba năm nay khoảng tám mươi sáu triệu đồng một mét vuông. "
           "Còn căn hộ mới ở Bangkok, khu ngoài trung tâm, quy ra tiền Việt chỉ khoảng bảy mươi sáu triệu, em tự tính. "
           "Người Thái lại có thu nhập bình quân cao hơn người Việt. Cuối phim có phép thử năm phút cho căn nhà anh chị đang nhắm.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng chữ nhỏ cuối tờ rơi', V_), ('2. Ô cửa tối trong ảnh của Pim', V_), ('3. Bãi đất quây tôn cạnh trường', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, dòng chữ nhỏ cuối tờ rơi mà chị Kiều chưa đọc. "
           "Hai, những ô cửa sổ tối trong tấm ảnh Pim sắp gửi. Ba, bãi đất quây tôn cạnh trường chị Kiều.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Bảy mươi mét vuông, hai thành phố', cap=('HÀ NỘI QUÝ III/2026', 'CẢ THÀNH PHỐ 86 TRIỆU/M2'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ CHÀO BÁN SƠ CẤP CĂN HỘ HÀ NỘI · QUÝ III/2026', so='CBRE, theo Báo Pháp luật VN và Thời báo Tài chính VN 16/10/2026', dau='TIN THẬT', dieu=[
        ('Trung bình cả thành phố', '86 TRIỆU Đ/M2'), ('Riêng khu nội đô', '102 TRIỆU Đ/M2'), ('Diện tích tính theo', 'THÔNG THỦY')]),
      say=("Giá sơ cấp là giá chủ đầu tư bán căn mới lần đầu. Theo CBRE, trung bình cả Hà Nội quý Ba là tám mươi sáu triệu đồng một mét vuông, riêng nội đô khoảng một trăm hai triệu. "
           "Diện tích tính theo thông thủy, tức phần lòng căn hộ, không tính tường và cột.")),
 dict(k='giay', anh=BK, cap=('BANGKOK QUÝ II/2026', 'KHU GIỮA, NGOẠI VI: 101.966 BAHT'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ CHÀO BÁN CĂN HỘ MỚI BANGKOK · QUÝ II/2026', so='CBRE Thái Lan, công bố 18/8/2026 · tỷ giá MoMo 16/12/2026', dau='TIN THẬT', dieu=[
        ('Khu giữa và ngoại vi, mỗi m2', '101.966 BAHT'), ('Quý III/2026', 'CHƯA THẤY SỐ, DÙNG QUÝ II'), ('Quy ra tiền Việt (em tính)', 'KHOẢNG 76 TRIỆU/M2')]),
      say=("Bên Bangkok, cũng theo CBRE, căn hộ đang bán trên giấy hoặc đang xây ở khu giữa và ngoại vi, quý Hai, chào giá hơn một trăm nghìn baht một mét vuông. "
           "Rổ này không tính khu trung tâm, nơi giá cao hơn nhiều. Với tỷ giá tham khảo ngày mười sáu tháng Mười Hai, khoảng bảy trăm bốn mươi bảy đồng một baht, em quy ra khoảng bảy mươi sáu triệu đồng một mét vuông.")),
 dict(k='giay', cap=('CĂN 70 M2: HÀ NỘI 6,02 TỶ', 'BANGKOK NGOÀI TRUNG TÂM 5,33 TỶ'), cols=CC, moc=True, giay=dict(
        tieu_de='MỘT CĂN 70 M2 THEO GIÁ TRUNG BÌNH (EM TỰ TÍNH)', so='Giá CBRE · tỷ giá tham khảo 16/12/2026', dau='EM TÍNH', dieu=[
        ('Hà Nội, 70 x 86 triệu', '6,02 TỶ ĐỒNG'), ('Bangkok, 70 x 101.966 baht', '7,14 TRIỆU BAHT'), ('Bangkok quy ra tiền Việt', 'KHOẢNG 5,33 TỶ ĐỒNG')]),
      say=("Một căn bảy mươi mét vuông, em tự tính: Hà Nội hơn sáu tỷ, Bangkok ngoài trung tâm hơn năm tỷ ba trăm triệu đồng.")),
 dict(k='giay', cap=('THU NHẬP BÌNH QUÂN NĂM 2025', 'VIỆT 4.970 USD, THÁI 7.690 USD'), cols=CC, moc=True, giay=dict(
        tieu_de='THU NHẬP QUỐC DÂN BÌNH QUÂN ĐẦU NGƯỜI (GNI) 2025', so='Ngân hàng Thế giới, theo The Nation 12/7/2026', dau='TIN THẬT', dieu=[
        ('Việt Nam', '4.970 USD'), ('Thái Lan', '7.690 USD'), ('Thái so với Việt (em tính)', 'GẤP 1,55 LẦN')]),
      say=("Còn thu nhập, em dùng cùng một nguồn cho cả hai nước: Ngân hàng Thế giới. Thu nhập quốc dân bình quân đầu người là tổng thu nhập cả nước chia đều cho mọi người, kể cả trẻ em và người già. "
           "Năm hai nghìn không trăm hai mươi lăm, Việt Nam bốn nghìn chín trăm bảy mươi đô la, Thái Lan bảy nghìn sáu trăm chín mươi đô la, gấp hơn một phẩy năm lần.")),
 dict(k='bars', anh=HN, cap=('CĂN 70 M2 BẰNG BAO NHIÊU', 'NĂM THU NHẬP BÌNH QUÂN?'), cols=CR, moc=True,
      top='SỐ NĂM GNI/NGƯỜI 2025 ĐỂ MUA 70 M2 · EM TỰ TÍNH · HÀ NỘI QUY USD 25.880 Đ (VCB 17/12) · BANGKOK TÍNH BẰNG BAHT, 34,17 BAHT/USD (18/12)',
      bars=[('Hà Nội', 46.8, R_, 'gần 47 năm'), ('Bangkok ngoài TT', 27.2, G_, 'hơn 27 năm')],
      say=("Em tự tính. Căn bảy mươi mét vuông ở Hà Nội bằng gần bốn mươi bảy năm thu nhập bình quân của người Việt. "
           "Căn cùng cỡ ở Bangkok ngoài trung tâm bằng hơn hai mươi bảy năm thu nhập bình quân của người Thái, em tính hoàn toàn bằng baht.")),
 dict(k='giay', cap=('ĐÂY LÀ SO TƯƠNG ĐỐI', 'KHÁC KỲ, KHÁC RỔ, KHÁC CÁCH ĐO'), cols=CR, moc=True, giay=dict(
        tieu_de='ĐỌC SỐ NÀY THẾ NÀO CHO ĐÚNG', so='Em đối chiếu', dau='LƯU Ý', dieu=[
        ('Kỳ', 'HÀ NỘI QUÝ III, BANGKOK QUÝ II'), ('Rổ', 'BANGKOK KHÔNG TÍNH TRUNG TÂM'), ('Diện tích', 'HÀ NỘI THÔNG THỦY, BANGKOK CHƯA GHI'), ('Thu nhập', 'BÌNH QUÂN, KHÔNG PHẢI LƯƠNG')]),
      say=("Đây là phép so tương đối. Hai bên khác kỳ, khác rổ, khác cách đo, và đó là bình quân cả nước, không phải lương của chị Kiều. "
           "Điều này nghĩa là gì với túi tiền anh chị? Tính theo thu nhập bình quân cả nước, cùng bảy mươi mét vuông, căn Hà Nội nặng hơn căn Bangkok ngoài trung tâm khá xa.")),
 dict(k='call', anh=BK2, cap=('"BÊN TỚ NHÀ MỚI NHIỀU LẮM', 'TỚ GỬI ẢNH CẬU XEM"'), cols=CC, moc=True, call=dict(ten='Pim (Bangkok)', phu='Gọi video', mau=G_, loi=[
        'Căn tớ xem cách ga tàu điện vài bến', 'Tòa bên cạnh đã xây xong rồi', 'Tớ chụp gửi cậu xem buổi tối']),
      say=("Tối thứ Bảy, Pim gọi video. Pim kể căn chị xem cách ga tàu điện vài bến. "
           "Rồi Pim gửi ảnh tòa nhà lúc tám giờ tối: nhiều ô cửa sổ vẫn tối om. Chị Kiều hỏi sao giờ này chưa ai về, Pim chỉ cười.")),
 dict(k='chat', cap=('"BÊN CẬU CÓ CHỜ', 'GIÁ XUỐNG KHÔNG?"'), cols=CC, moc=True, chat=dict(ten='Pim', tv='Đang hoạt động', gio='21:15', mau=G_, msgs=[
        ('me', 'Bên cậu người ta có chờ giá xuống không?'),
        ('Pim', 'Bố tớ bảo năm 1997 Bangkok cũng từng thế này'),
        ('me', 'Năm 1997 là năm gì vậy?')]),
      say=("Chị Kiều nhắn hỏi: bên cậu người ta có chờ giá xuống không? Pim trả lời: bố tớ bảo năm một nghìn chín trăm chín mươi bảy, Bangkok cũng từng thế này. "
           "Chị Kiều hỏi lại: năm ấy là năm gì?")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Lần trước: Bangkok năm 1997', anh=BK, cap=('THÁI LAN 2/7/1997', 'THẢ NỔI ĐỒNG BAHT'), cols=CC, moc=True, giay=dict(
        tieu_de='BANGKOK NĂM 1997 · TIN CŨ', so='Ngân hàng Trung ương Thái Lan · FRBSF 7/11/1997', dau='LẦN TRƯỚC', dieu=[
        ('Trước đó, tỷ giá neo', '25 BAHT ĐỔI 1 USD'), ('Ngày thả nổi đồng baht', '2/7/1997'), ('Đến 24/10/1997, baht', 'MẤT GIÁ 60% SO USD')]),
      say=("Lần trước là Bangkok năm một nghìn chín trăm chín mươi bảy. Theo ngân hàng trung ương Thái Lan, đồng baht khi ấy được neo khoảng hai mươi lăm baht một đô la. "
           "Nhà, văn phòng, căn hộ cao cấp mọc lên rất nhanh, kéo theo đầu cơ. Ngày hai tháng Bảy, Thái Lan thả nổi đồng baht. "
           "Theo chi nhánh San Francisco của Cục Dự trữ Liên bang Mỹ, đến cuối tháng Mười, baht mất giá sáu mươi phần trăm so với đô la.")),
 dict(k='giay', anh=BK, cap=('1996: VĂN PHÒNG TRỐNG TRÊN 20%', '1997: 58 CÔNG TY TÀI CHÍNH DỪNG'), cols=CR, moc=True, giay=dict(
        tieu_de='BANGKOK 1996 – 1997 · TIN CŨ', so='FRBSF Economic Letter 7/11/1997', dau='LẦN TRƯỚC', dieu=[
        ('Văn phòng trống cuối 1996', 'TRÊN 20%'), ('Nhà ở, mặt bằng thương mại', 'CŨNG THỪA'), ('Công ty tài chính bị dừng', '58 TRÊN 91')]),
      say=("Cùng bản phân tích ấy: cuối năm một nghìn chín trăm chín mươi sáu, hơn hai mươi phần trăm văn phòng ở Bangkok bỏ trống, nhà ở và mặt bằng thương mại cũng thừa. "
           "Rồi năm mươi tám trên chín mươi mốt công ty tài chính, tức nơi chuyên cho vay, bị đình chỉ hoạt động.")),
 dict(k='checklist', anh=BK, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: văn phòng trống quanh 20%', V_), ('Giống: kinh tế yếu, sức mua giảm', V_), ('Khác: 1997 neo tỷ giá, nay thả', G_), ('Khác: 1997 nơi cho vay sụp', G_)],
      say=("Hai điểm giống. Một, văn phòng Bangkok trống quanh hai mươi phần trăm. Cuối năm một nghìn chín trăm chín mươi sáu là trên hai mươi phần trăm, còn quý Ba năm nay CBRE ghi lấp đầy gần tám mươi phần trăm. "
           "Hai, kinh tế yếu kéo sức mua nhà giảm. "
           "Hai điểm khác. Một, năm ấy baht bị neo, nay đã thả nổi. Neo là Nhà nước giữ giá baht cố định với đô la; thả nổi là để giá baht lên xuống theo thị trường. "
           "Hai, năm ấy chính nơi cho vay sụp, năm mươi tám trên chín mươi mốt công ty tài chính bị đình chỉ. Còn nay, theo báo The Nation, chỉ là người mua khó được duyệt vay.")),
 D3('pk', (ME, 'noi', 'smile'), (KIEU, 'noi', 'worried'), 'TỐI CHỦ NHẬT · NHÀ CHỊ KIỀU', ('"NĂM ẤY BÊN THÁI', 'NHÀ XÂY DỞ NHIỀU LẮM"'),
    ("Tối Chủ nhật, chị Kiều kể chuyện Pim cho mẹ nghe. "
     "Chị hỏi ba câu: căn bảy mươi mét vuông có đắt hơn Bangkok thật không, vì sao bên ấy lại rẻ hơn, và có nên chờ. "
     "Mẹ bảo mai ra ngân hàng hỏi trước đã.")),
 D3('nh', (KIEU, 'dienthoai', 'worried'), None, 'SÁNG THỨ HAI · QUẦY TÍN DỤNG', ('"CHỊ ĐÃ CỘNG HẾT', 'CÁC KHOẢN NGOÀI GIÁ CHƯA?"'),
    ("Sáng thứ Hai, chị Kiều ra quầy ngân hàng, đưa tờ rơi, hỏi muốn vay mua căn này cần chuẩn bị gì. "
     "Cô nhân viên hỏi lại: chị đã cộng hết các khoản ngoài giá trên tờ rơi chưa? Chị Kiều ngập ngừng."), nv=True),
 D3('nh', (KIEU, 'noi', 'worried'), None, 'SÁNG THỨ HAI · QUẦY TÍN DỤNG', ('"CHỊ VỀ TÍNH TỔNG TIỀN', 'RỒI QUAY LẠI EM NHÉ"'),
    ("Cô giải thích: hồ sơ vay cần tổng số tiền chị thật sự phải trả, phần tự có, phần vay, và thu nhập hằng tháng để trả gốc lẫn lãi. "
     "Chị Kiều gấp tờ rơi, hẹn chiều mai đi hỏi cho ra lẽ."), nguoc=True, nv=True),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (KIEU, 'noi', 'worried'), 'CHIỀU THỨ BA · VĂN PHÒNG', ('"BẢY MƯƠI MÉT VUÔNG', 'ĐẮT HƠN BANGKOK THẬT KHÔNG?"'),
    ("Chiều thứ Ba, chị Kiều ghé văn phòng em. Câu thứ nhất em đã tính ở trên. Hai câu còn lại, em xin ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (KIEU, 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG CHỮ NHỎ CUỐI TỜ RƠI', ('CHI TIẾT 1: CHƯA VAT,', 'CHƯA 2% PHÍ BẢO TRÌ'),
    ("Chi tiết một, dòng chữ nhỏ cuối tờ rơi: giá tính theo thông thủy, chưa thuế giá trị gia tăng, chưa phí bảo trì. Con số tám mươi sáu triệu của CBRE cũng tính đúng như thế. "
     "Theo báo Văn hóa ngày hai mươi lăm tháng Mười Một, Luật Nhà ở năm hai nghìn không trăm hai mươi ba buộc người mua đóng kinh phí bảo trì. "
     "Mức đóng bằng hai phần trăm giá trị căn hộ, tính riêng ngoài giá bán."), nguoc=True),
 dict(k='giay', cap=('CĂN 6,02 TỶ: PHÍ BẢO TRÌ', 'KHOẢNG 120 TRIỆU, CHƯA KỂ THUẾ'), cols=CC, moc=True, giay=dict(
        tieu_de='KHOẢN NGOÀI GIÁ TRÊN TỜ RƠI (EM TỰ TÍNH)', so='Báo Văn hóa 25/11/2026 · Luật Nhà ở 2023', dau='EM TÍNH', dieu=[
        ('Giá căn 70 m2 theo giá TB', '6,02 TỶ ĐỒNG'), ('Kinh phí bảo trì 2%', 'KHOẢNG 120 TRIỆU'), ('Thuế giá trị gia tăng', 'CỘNG THÊM, XEM HỢP ĐỒNG')]),
      say=("Điều này nghĩa là gì với túi tiền anh chị? Với căn hơn sáu tỷ, riêng phí bảo trì đã khoảng một trăm hai mươi triệu đồng, em tự tính, bằng gần một năm thu nhập bình quân của một người Việt. "
           "Thuế giá trị gia tăng còn cộng thêm, anh chị xem số cụ thể trong hợp đồng.")),
 D3('vp', ('huy', 'chitay', 'smile'), (KIEU, 'noi', 'worried'), 'CHI TIẾT 2 · Ô CỬA TỐI TRONG ẢNH CỦA PIM', ('CHI TIẾT 2: BANGKOK CÒN', 'HƠN 65.300 CĂN CHƯA BÁN'),
    ("Chi tiết hai, những ô cửa sổ tối trong ảnh của Pim. Theo báo The Nation của Thái ngày mười bốn tháng Mười, dẫn chuyên gia của Cushman và Wakefield, Bangkok còn hơn sáu mươi lăm nghìn ba trăm căn hộ chưa bán. "
     "Trong đó khoảng năm mươi lăm phần trăm là căn dưới ba triệu baht, hoặc không quá một trăm nghìn baht một mét vuông."), nguoc=True),
 dict(k='noti', anh=BK2, cap=('BANGKOK: HÀNG TỒN NHIỀU', 'NGƯỜI MUA CÓ NHIỀU LỰA CHỌN'), cols=CR, moc=True, noti=dict(gio='15:20', ngay='Thứ Ba 22/12', items=[
        ('Tin tức', 'Tóm tắt theo The Nation · 14/10/2026', 'Bangkok hơn 65.300 căn hộ chưa bán, khoảng 370 tỷ baht', R_),
        ('Tin tức', 'Tóm tắt theo The Nation · 14/10/2026', '55% hàng tồn không quá 100.000 baht/m2', V_)]),
      say=("Hàng tồn nhiều thì người mua ở Bangkok có nhiều căn để chọn. "
           "Còn tấm ảnh chỉ là một tòa nhà, em không suy ra cả thành phố từ vài ô cửa.")),
 D3('vp', ('huy', 'chitay', 'smile'), (KIEU, 'noi', 'worried'), 'CHI TIẾT 3 · BÃI ĐẤT QUÂY TÔN', ('CHI TIẾT 3: HÀ NỘI QUÝ III', 'MỞ BÁN MỚI GIẢM 40%'),
    ("Chi tiết ba, bãi đất quây tôn cạnh trường chị Kiều. Theo CBRE, dẫn trên báo Pháp luật Việt Nam ngày mười sáu tháng Mười, quý Ba Hà Nội chỉ mở bán mới khoảng sáu nghìn hai trăm căn. "
     "Con số này giảm bốn mươi phần trăm so với cùng kỳ năm ngoái, khi nhiều chủ đầu tư lùi lịch mở bán. "
     "Giá trung bình giảm sáu phần trăm so với cùng kỳ, nhưng vẫn ở mức tám mươi sáu triệu đồng mỗi mét vuông."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), (KIEU, 'noi', 'relief'), 'TRẢ LỜI BA CÂU CỦA CHỊ KIỀU', ('70 M2 HÀ NỘI: GẦN 47 NĂM', 'BANGKOK NGOÀI TT: HƠN 27 NĂM'),
    ("Vậy em trả lời thẳng ba câu của chị Kiều. Một, so với thu nhập bình quân, có: căn bảy mươi mét vuông ở Hà Nội bằng gần bốn mươi bảy năm, Bangkok ngoài trung tâm hơn hai mươi bảy năm. "
     "Hai, có nguyên nhân từ cách lấy số: số Bangkok bỏ khu trung tâm, số Hà Nội tính cả nội đô. Phần còn lại, bên ấy tồn hơn sáu mươi lăm nghìn ba trăm căn nên người mua có nhiều lựa chọn, bên này mở bán mới giảm bốn mươi phần trăm. "
     "Ba, có nên chờ không? Em không đoán giá sẽ đi đâu, và chờ cũng tốn tiền thuê nhà mỗi tháng.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho chị Kiều', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO CĂN NHÀ ĐẦU TIÊN'), cols=CC, moc=True,
      cards=[('MUA VỪA SỨC', 'Cộng đủ phí, thuế, nội thất', 'Trả nợ không quá sức'), ('THUÊ TIẾP, TÍCH LŨY', 'Giữ tiền linh hoạt', 'Vẫn tốn tiền thuê'), ('CĂN NHỎ HƠN, XA HƠN', 'Giảm tổng tiền', 'Đổi lại đường đi làm')],
      say=("Chị Kiều có ba con đường, em không chọn thay chị. Một, mua căn vừa sức, cộng đủ phí, thuế, nội thất, và khoản trả nợ hằng tháng không quá sức. "
           "Hai, thuê tiếp và tích lũy, đổi lại vẫn tốn tiền thuê. "
           "Ba, chọn căn nhỏ hơn hoặc xa hơn, đổi lại đường đi làm dài hơn.")),
 dict(k='chat', cap=('"TỚ GẠCH CON SỐ TRÊN TỜ RƠI', 'GHI LẠI TỔNG TIỀN THẬT"'), cols=CC, moc=True, chat=dict(ten='Pim', tv='Đang hoạt động', gio='19:40', mau=G_, msgs=[
        ('me', 'Tớ chưa mua vội, tớ tính lại tổng tiền thật'),
        ('Pim', 'Tớ cũng chưa ký, đi xem thêm vài tòa'),
        ('me', 'Tháng sau so tiếp nhé')]),
      say=("Tối thứ Ba, chị Kiều nhắn Pim: chưa mua vội, đang tính lại tổng tiền thật. Pim cũng chưa ký. Hai người hẹn tháng sau so tiếp.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HN, cap=('PHÉP THỬ 5 PHÚT', 'CĂN NHÀ BẰNG MẤY NĂM THU NHẬP?'), cols=CC, moc=True,
      items=[('A. Dưới 10 năm thu nhập cả nhà', G_), ('B. Từ 10 đến 20 năm', V_), ('C. Trên 20 năm', R_)],
      say=("Phép thử cho nhà mình. Anh chị lấy giá căn nhà đang nhắm, cộng phí bảo trì và thuế, rồi chia cho tổng thu nhập cả năm của cả nhà. "
           "A, dưới mười năm. B, từ mười đến hai mươi năm. C, trên hai mươi năm. Mốc này em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KHI ĐẶT CỌC'), cols=CC, moc=True,
      items=[('Giá sơ cấp Hà Nội quý IV/2026', V_), ('Lượng căn mở bán mới mỗi quý', V_), ('Tổng tiền thật trong hợp đồng', V_)],
      say=("Ba điều nên theo dõi. Một, giá sơ cấp Hà Nội quý Bốn, thường công bố đầu năm sau. "
           "Hai, số căn mở bán mới mỗi quý. Ba, tổng tiền thật ghi trong hợp đồng, không phải con số to trên tờ rơi.")),
 D3('pk', (ME, 'noi', 'smile'), (KIEU, 'noi', 'relief'), 'KẾT · NHÀ CHỊ KIỀU', ('CHƯA ĐẶT CỌC', 'CHỈ GHI THÊM MỘT DÒNG'),
    ("Tối thứ Ba, chị Kiều lấy bút ghi thêm một dòng dưới chữ nhỏ cuối tờ rơi: cộng phí bảo trì, thuế, rồi mới chia cho thu nhập. Chị chưa đặt cọc. "
     "Mẹ hỏi thế cái bãi đất quây tôn kia bao giờ mở bán. Chị cười: khi nào mở, con lại ra hỏi giá."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'CĂN NHÀ BẰNG MẤY NĂM THU NHẬP'), cols=CC,
      say=("Căn nhà anh chị đang nhắm, cộng đủ phí và thuế, bằng mấy năm thu nhập cả nhà? "
           "A, dưới mười năm. B, từ mười đến hai mươi năm. Hay C, trên hai mươi năm? Nhà nào ở C, anh chị sẽ chờ, đổi căn nhỏ hơn, hay vẫn mua?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Chung Cư Hà Nội 86 Triệu/m2: Mấy Năm Thu Nhập So Bangkok?'
MT = ("Giá chào bán căn hộ mới ở Hà Nội quý III/2026 khoảng 86 triệu đồng/m2 thông thủy (CBRE). Căn hộ mới ở Bangkok khu giữa và ngoại vi, quý II/2026, khoảng 101.966 baht/m2, quy ra khoảng 76 triệu đồng/m2. "
      "Một căn 70 m2 bằng bao nhiêu năm thu nhập ở mỗi thành phố, vì sao Bangkok thừa nhà mà Hà Nội vẫn cao, và có giống Bangkok năm 1997? "
      "Chị Kiều, 33 tuổi, giáo viên tiếng Anh ở Hà Nội, cùng chị Pim, người Thái học cùng lớp đại học, đang làm ở Bangkok, so hai căn hộ. Ba chi tiết, một lần trước (Bangkok 1997) và một phép thử 5 phút. "
      "Đây là phép so TƯƠNG ĐỐI: khác kỳ (Hà Nội quý III, Bangkok quý II), khác rổ (Bangkok không tính khu trung tâm), thu nhập là GNI bình quân đầu người cả nước (kể cả trẻ em), không phải lương.\n\n"
      "Nguồn số liệu:\n"
      "• Báo Pháp luật Việt Nam 16/10/2026 (theo CBRE): giá chào bán sơ cấp căn hộ trung bình Hà Nội quý III/2026 khoảng 86 triệu đồng/m2 thông thủy, chưa VAT, phí bảo trì, chiết khấu; giảm 6% so với cùng kỳ; mở bán mới khoảng 6.200 căn, giảm 40% so với cùng kỳ 2025; nhiều chủ đầu tư lùi lịch mở bán\n"
      "• Thời báo Tài chính Việt Nam 16/10/2026: giá sơ cấp nội đô Hà Nội trung bình 102 triệu đồng/m2\n"
      "• CBRE (Vietnam Hanoi Figures Q3/2025): giá sơ cấp Hà Nội quý III/2025 trên 90 triệu đồng/m2 thông thủy\n"
      "• CBRE Thái Lan, Bangkok Overall Figures Q2 2026 (công bố 18/8/2026): giá chào bán trung bình căn hộ đang bán trên giấy/đang xây khu Midtown và ngoại vi 101.966 baht/m2\n"
      "• MoMo, tỷ giá tham khảo cập nhật 16/12/2026: 1.000 baht = 747.130 đồng\n"
      "• CafeF 17/12/2026: Vietcombank mua chuyển khoản 25.880 đồng/USD (quy đổi phía Hà Nội)\n• Kaohoon International 18/12/2026: 34,17 baht/USD (phía Bangkok tính hoàn toàn bằng baht)\n"
      "• The Nation 12/7/2026: Ngân hàng Thế giới, GNI bình quân đầu người (xếp hạng 2026, số liệu 2025) Thái Lan 7.690 USD, Việt Nam 4.970 USD\n"
      "• The Nation 14/10/2026 (Cushman & Wakefield Thái Lan): Bangkok hơn 65.300 căn hộ chưa bán, khoảng 370 tỷ baht; khoảng 55% không quá 100.000 baht/m2; kinh tế yếu kéo sức mua trong nước, khả năng vay mua nhà là trở ngại lớn với một số người mua\n"
      "• Báo Văn hóa 25/11/2026: theo Luật Nhà ở 2023, kinh phí bảo trì bằng 2% giá trị căn hộ, tính riêng với giá bán\n"
      "• CBRE Thái Lan (ThaiPR 3/12/2026): quý III/2026 tỷ lệ lấp đầy văn phòng Bangkok 79,8%. Giá căn hộ quý III chưa tìm thấy số công khai nên dùng quý II; CBRE Thái không ghi diện tích tính gross hay net\n"
      "• Lần trước – Ngân hàng Trung ương Thái Lan: baht neo khoảng 25 baht/USD, thả nổi 2/7/1997; FRBSF Economic Letter 7/11/1997: cuối 1996 văn phòng trống ở Bangkok trên 20%, đến 24/10/1997 baht mất giá 60% so với USD, 58/91 công ty tài chính bị đình chỉ\n"
      "• Em tự tính: 70 × 86 triệu = 6,02 tỷ; 70 × 101.966 = 7,14 triệu baht × 747,13 ≈ 5,33 tỷ; 4.970 × 25.880 ≈ 128,6 triệu; "
      "6,02 tỷ ÷ 128,6 triệu ≈ 46,8 năm; Bangkok bằng baht: 7,14 triệu baht ÷ (7.690 × 34,17 ≈ 262.767 baht) ≈ 27,2 năm; 2% × 6,02 tỷ ≈ 120 triệu. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Giá nhà, tỷ giá, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-23', gio_goi_y='20:00', gio='20:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 23/12 đã đủ thì chuyển 24/12 20:00 (kiểm CBRE đã ra số quý IV Hà Nội chưa; nếu có thì thay 86 triệu)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá chung cư Hà Nội', 'giá căn hộ Hà Nội 2026', 'giá nhà Bangkok', 'giá nhà so với thu nhập', 'chung cư Hà Nội đắt', 'Thái Lan 1997', 'khủng hoảng 1997', 'mua nhà lần đầu', 'phí bảo trì 2%', 'chứng khoán Huy Nguyễn'],
    bia_hook=['VIỆT 4.970$', 'THÁI 7.690$'], badge='GNI/NGƯỜI 2025 · WB', bia_anh=HN,
    bia_hook_b=['70M2 HÀ NỘI', 'BAO NHIÊU NĂM?'], badge_b='SO VỚI BANGKOK',
    bia_hook_c=['BANGKOK 1997', 'LẶP LẠI???'], badge_c='BÀI HỌC NĂM 1997',
    reel_hook='HÀ NỘI 86 TRIỆU/M2|ĐẮT HƠN BANGKOK???',
    fb_post=("Giá căn hộ mới Hà Nội quý III/2026 khoảng 86 triệu đồng/m2 (CBRE). Thu nhập bình quân đầu người 2025: Việt Nam 4.970 USD, Thái Lan 7.690 USD (Ngân hàng Thế giới).\n"
             "👉 Một căn 70 m2 ở Hà Nội bằng bao nhiêu năm thu nhập, so với Bangkok?\n👉 Bangkok năm 1997 đã xảy ra chuyện gì?\n"
             "Ba chi tiết và một phép thử 5 phút.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: GIÁ NHÀ HÀ NỘI VS BANGKOK (NV1 21/12/2026). %d cảnh 3D.\n" % n3 +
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
