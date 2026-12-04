# -*- coding: utf-8 -*-
# NV1 5/12/2026 04:00 – VIDEO DÀI kênh chính "Vé Tết về Vinh hơn 10 triệu, thu nhập 9,2 triệu: về thế nào?"
# Đề: vé về quê ăn Tết Đinh Mùi 2027 (mùng 1 Tết = thứ Bảy 6/2/2027; 28 Tết = 4/2, mùng 5 = 10/2 – khớp cách báo ghi) chạm túi tiền lao động xa quê.
# Nguồn (mở trang gốc 5/12/2026):
#   CafeF 28/11/2026 (bài VTC News, khảo sát chiều 28/11): khứ hồi TP.HCM–Vinh lịch 4/2–10/2/2027: khoảng 10,464 triệu (mức thấp nhất trong các vé khứ hồi đủ 2 chiều bài nêu)
#     đến khoảng 13,26 triệu đồng; các hãng phải giữ giá vé phổ thông cơ bản trong mức trần.
#   VnBusiness 27/10/2026: gần 6,8 triệu vé và chỗ (gồm quốc tế, trước và sau Tết); giá TP.HCM đi miền Bắc, miền Trung tăng 10–20% sau hai tháng;
#     cuối tháng 8 giá từ 890.000 đồng (chưa gồm thuế, phí) đi Hà Nội, Vinh, Thanh Hóa, Hải Phòng; một nhóm hãng gần 3,7 triệu chỗ (+11% so Tết 2026);
#     chuyến sáng sớm, tối muộn khoảng 17% tổng số chuyến của nhóm này; các chặng TP.HCM đi Hải Phòng, Thanh Hóa, Vinh, Huế: SỐ CHỖ tăng 6–13%.
#     (Báo Văn hóa 28/10/2026 xác nhận 3,7 triệu chỗ +11%.) 10–20% là so với giá lúc mở bán.
#   VietnamPlus 3/10/2026 (Cục Thống kê): thu nhập bình quân lao động quý III/2026 là 9,2 triệu đồng/tháng.
#   Tiền Phong 5/9/2026: vé tàu Tết 2027 tăng 4–8%; Sài Gòn–Hà Nội phổ biến 2,5–4 triệu/vé; khoảng 300.000 vé.
#   Báo Văn hóa 6/9/2026: mở bán 5/9; thêm 2 đôi tàu Sài Gòn–Vinh; giảm 5–20% (tùy chiều tàu, thời điểm) khi mua trước 10 ngày, chặng trên 900 km;
#     các chuyến chạy thêm 5–8/2/2027 (Sài Gòn–Đà Nẵng, Sài Gòn–Nha Trang, Hà Nội–Vinh...) KHÔNG có chặng Sài Gòn–Vinh -> không dùng trong video.
#   VnExpress 10/2/2026 (Tết Bính Ngọ 2026): giá xe khách tuyến "hot" cao hơn Tết trước 10–50%.
#   Tuổi Trẻ 26/1/2026: nhà xe tăng giá Tết để bù chi phí khi xe quay đầu không có khách chiều về.
#   Thông tư 23/2026/TT-BXD (Bộ Xây dựng, ban hành 15/5/2026, hiệu lực 1/7/2026; Điều 25 bãi bỏ TT 44/2024/TT-BGTVT; mở bản PDF moc.gov.vn 5/12/2026):
#     giá vé nội địa hạng phổ thông cơ bản thuộc nhóm "định giá tối đa", chia 5 nhóm cự ly (Điều 21); mức tối đa KHÔNG gồm thuế GTGT, phí an ninh,
#     giá dịch vụ phục vụ hành khách tại cảng hàng không, dịch vụ tăng thêm. Bản em mở không ghi mức đồng cụ thể -> KHÔNG đọc số trần.
#   CafeF 28/11/2026 (cùng bài): "So với thời điểm khảo sát trước đó hai tuần, giá vé cũng tăng khoảng 3 triệu đồng/vé" (đoạn chặng TP.HCM–Vinh).
#   Lần trước – Tuổi Trẻ 24/11/2023: Tết Giáp Thìn 2024, khứ hồi TP.HCM–Vinh ba hãng: 5,6 triệu; 7,1 triệu; 8,2–9 triệu đồng;
#     cùng bài: các hãng cắt giảm hàng chục nghìn chuyến bay, đội tàu bay thu hẹp đến mức tối thiểu;
#     Báo Lào Cai 8/1/2024 (TCTK): thu nhập bình quân quý IV/2023 là 7,3 triệu đồng/tháng; Tuổi Trẻ 21/2/2024: Cục Hàng không yêu cầu các hãng báo cáo việc bán vé.
# Em tự tính: 10,464 x 2 = 20,93 triệu (khoảng 21 triệu); 10,464 / 9,2 = 1,14 tháng; 5,6 / 7,3 = 0,77 tháng; 9 > 7,3 và 13,26 > 9,2.
# Khải, Hoa, bé Na, anh Tâm, mẹ Khải là nhân vật hư cấu; thu nhập nhà Khải (10 + 8 = 18 triệu/tháng) là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH").
# Không nêu tên hãng bay, nhà xe. Giá vé tàu riêng chặng Sài Gòn–Vinh: chưa thấy báo nêu -> không đọc số.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261205_0301'
KEY = 'CH0612VE'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

S = [
 dict(k='noti', ch='Mở đầu', cap=('KHỨ HỒI TẾT VỀ VINH', 'HƠN 10,4 TRIỆU ĐỒNG'), cols=CR, noti=dict(gio='21:05', ngay='Thứ Bảy 28/11', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 28/11/2026', 'Khứ hồi TP.HCM – Vinh, đi 4/2 về 10/2/2027: từ khoảng 10,46 triệu đồng', R_),
        ('Đặt vé', 'Chuyến đã lưu', 'Đi 28 Tết, về mùng 5 · 2 người lớn, 1 em bé', V_)]),
      say=("Vé về quê ăn Tết năm nay, anh chị đã mua chưa, và nếu mua rồi thì hết bao nhiêu tiền? "
           "Tối thứ Bảy, anh Khải đọc một bài khảo sát giá vé khứ hồi Thành phố Hồ Chí Minh về Vinh, đi hai mươi tám Tết, quay lại mùng năm. "
           "Vé rẻ nhất cũng hơn mười triệu bốn trăm nghìn đồng một người.")),
 dict(k='bignum', short=True, anh=HCM, cap=('MỘT VÉ KHỨ HỒI', 'HƠN 1 THÁNG THU NHẬP'), cols=CR,
      value=1.1, fmt='{:.1f}', unit=' THÁNG', top='VÉ KHỨ HỒI TẾT VỀ VINH SO VỚI THU NHẬP BÌNH QUÂN THÁNG · EM TỰ TÍNH',
      sub='10,46 triệu (CafeF 28/11/2026) chia 9,2 triệu (Cục Thống kê, quý III/2026)', col=R_,
      say=("Trong khi đó, thu nhập bình quân của người lao động quý ba năm nay là chín triệu hai trăm nghìn đồng mỗi tháng. "
           "Bình quân là mức trung bình, nhiều người nhận ít hơn con số này. "
           "Vậy mà một vé khứ hồi về Vinh đã hơn một tháng thu nhập ấy. Cuối phim có phép thử năm phút.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'worried'), 'TỐI THỨ BẢY · PHÒNG TRỌ', ('BA NĂM CHƯA VỀ', 'QUÊ ĂN TẾT'),
    ("Em, Huy Nguyễn, kể chuyện anh Khải. Nhân vật hư cấu, số liệu thật. Khải ba mươi hai tuổi, quê Nghệ An, làm công nhân ở một khu công nghiệp thuộc Bình Dương cũ, nay là Thành phố Hồ Chí Minh. "
     "Vợ anh, chị Hoa, cũng làm cùng khu, con gái là bé Na mới hơn một tuổi. Hai vợ chồng đã ba năm chưa về quê ăn Tết.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Ngày trên màn hình đặt vé', V_), ('2. Tin nhắn hồi tháng Tám', V_), ('3. Tờ giấy Hoa cầm về từ ga', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần. Một, ngày đi và ngày về Khải chọn trên màn hình đặt vé. "
           "Hai, tin nhắn quảng cáo vé Tết hồi tháng Tám Khải đã xóa. Ba, tờ giấy Hoa cầm về từ ga tàu Dĩ An.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Tờ giấy tính đường về', cap=('2 VÉ KHỨ HỒI KHOẢNG 21 TRIỆU', 'THU NHẬP CẢ NHÀ 18 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='ĐƯỜNG VỀ NGHỆ AN CỦA NHÀ KHẢI (VÍ DỤ GIẢ ĐỊNH)', so='Giá vé theo CafeF 28/11/2026 · thu nhập là giả định', dau='VÍ DỤ', dieu=[
        ('Thu nhập Khải + Hoa', '18 TRIỆU MỖI THÁNG'), ('Máy bay: 2 vé khứ hồi', 'KHOẢNG 21 TRIỆU'), ('Vé cho bé Na', 'CHƯA TÍNH'), ('Quà Tết, biếu bố mẹ', 'CHƯA TÍNH')]),
      say=("Em giả định cả hai vợ chồng làm được mười tám triệu mỗi tháng. "
           "Hai vé khứ hồi ở mức rẻ nhất trong bài khảo sát là khoảng hai mươi mốt triệu đồng, chưa tính vé cho bé Na, chưa tính quà Tết. "
           "Chỉ riêng tiền vé đã hơn một tháng thu nhập của cả nhà.")),
 dict(k='bars', anh=HN, cap=('TIỀN VÉ VƯỢT', 'THU NHẬP MỘT THÁNG'), cols=CR, moc=True,
      top='TRIỆU ĐỒNG · THU NHẬP: CỤC THỐNG KÊ QUÝ III/2026 · VÉ: CAFEF 28/11/2026 · EM TỰ TÍNH',
      bars=[('Thu nhập 1 tháng', 9.2, G_, '9,2 triệu'), ('1 vé khứ hồi', 10.46, V_, '10,46 triệu'), ('2 vé khứ hồi', 20.93, R_, 'khoảng 21 triệu')],
      say=("Một vé khứ hồi đã cao hơn thu nhập bình quân một tháng, hai vé cao hơn gấp đôi. "
           "Điều này nghĩa là gì với túi tiền anh chị? Bay đúng ngày cao điểm có thể ngốn hơn một tháng làm việc.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ BẢY · PHÒNG TRỌ', ('"HAY NĂM NAY', 'LẠI THÔI KHÔNG VỀ?"'),
    ("Hoa nhìn tờ giấy rồi hỏi khẽ: hay năm nay lại thôi không về? "
     "Khải im lặng. Mẹ anh ở quê đã mấy lần hỏi Tết này cháu Na có về không."), nguoc=True),
 dict(k='giay', cap=('GIÁ TRẦN CHƯA GỒM', 'THUẾ VÀ PHÍ SÂN BAY'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ TRẦN VÉ MÁY BAY NỘI ĐỊA · THÔNG TƯ 23/2026/TT-BXD', so='Bộ Xây dựng · hiệu lực 1/7/2026', dau='TIN THẬT', dieu=[
        ('Áp cho', 'HẠNG PHỔ THÔNG CƠ BẢN'), ('Chia theo', 'NHÓM CỰ LY ĐƯỜNG BAY'), ('Không gồm', 'THUẾ GIÁ TRỊ GIA TĂNG'), ('Cũng không gồm', 'PHÍ AN NINH, PHÍ SÂN BAY')]),
      say=("Chẳng phải vé máy bay có giá trần sao? Có. Giá trần là mức cao nhất hãng được bán vé hạng phổ thông cơ bản, tức ghế thường. "
           "Nhưng trần ấy chưa gồm thuế giá trị gia tăng, tức khoản thuế cộng thêm vào giá vé, cũng chưa gồm phí an ninh và phí phục vụ ở sân bay. "
           "Còn mức hơn mười triệu là giá hãng niêm yết lúc khảo sát, có thể gồm cả hạng vé cao hơn phổ thông cơ bản.")),
 # ---- Chương 2
 dict(k='noti', ch='Chương 2 – Tàu hay xe?', cap=('VÉ TÀU TẾT NĂM NAY', 'TĂNG 4 ĐẾN 8%'), cols=CC, moc=True, noti=dict(gio='06:40', ngay='Chủ nhật 29/11', items=[
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 5/9/2026', 'Giá vé tàu Tết Đinh Mùi tăng khoảng 4–8% so với cùng kỳ', V_),
        ('Tin tức', 'Tóm tắt theo Báo Văn hóa · 6/9/2026', 'Thêm 2 đôi tàu Sài Gòn – Vinh dịp Tết', G_)]),
      say=("Sáng Chủ nhật, Khải tìm sang tàu hỏa. Vé tàu Tết năm nay tăng khoảng bốn đến tám phần trăm. "
           "Riêng chặng Sài Gòn về Vinh có thêm hai đôi tàu tăng cường. Một đôi tàu là một chuyến đi và một chuyến về.")),
 dict(k='noti', cap=('ĐI SUỐT SÀI GÒN – HÀ NỘI', 'PHỔ BIẾN 2,5 ĐẾN 4 TRIỆU'), cols=CC, moc=True, noti=dict(gio='06:45', ngay='Chủ nhật 29/11', items=[
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 5/9/2026', 'Sài Gòn – Hà Nội: giá vé tàu Tết phổ biến 2,5–4 triệu đồng/vé', V_),
        ('Ghi chú', 'Khải tự ghi', 'Giá riêng chặng Vinh: báo chưa nêu', R_)]),
      say=("Chặng Sài Gòn đi Hà Nội phổ biến từ hai triệu năm trăm nghìn đến bốn triệu đồng một vé. "
           "Về Vinh gần hơn, nhưng giá riêng chặng này em chưa thấy báo nêu.")),
 dict(k='noti', cap=('XE KHÁCH TẾT VỪA RỒI', 'CAO HƠN 10 ĐẾN 50%'), cols=CR, moc=True, noti=dict(gio='07:10', ngay='Chủ nhật 29/11', items=[
        ('Tin tức', 'Tóm tắt theo VnExpress · 10/2/2026', 'Tết Bính Ngọ: giá xe khách tuyến "hot" cao hơn Tết trước 10–50%', R_),
        ('Tin tức', 'Tóm tắt theo Tuổi Trẻ · 26/1/2026', 'Nhà xe tăng giá Tết để bù chi phí khi quay đầu không có khách', V_)]),
      say=("Còn xe khách? Tết vừa rồi, giá vé những tuyến đông khách cao hơn Tết trước từ mười đến năm mươi phần trăm. "
           "Lý do bến xe đưa ra: chiều quay lại xe gần như chạy rỗng.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'SÁNG CHỦ NHẬT · QUÁN NƯỚC', ('"TÀU THÌ RẺ HƠN', 'NHƯNG BÉ CHỊU NỔI KHÔNG?"'),
    ("Khải ra quán nước đầu hẻm, gặp anh Tâm, tổ trưởng, năm nào cũng về Tết. "
     "Anh Tâm bảo tàu rẻ hơn, nhưng lâu lắm. Bé nhà em mới hơn một tuổi, ngồi tàu cả ngày lẫn đêm có chịu nổi không?")),
 # ---- Chương 3
 dict(k='noti', ch='Chương 3 – Cú lật: nhiều ghế hơn, vé vẫn tăng', cap=('GẦN 6,8 TRIỆU VÉ VÀ CHỖ', 'NGUỒN CUNG KỶ LỤC'), cols=CC, moc=True, noti=dict(gio='20:15', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Tóm tắt theo VnBusiness · 27/10/2026', 'Các hãng mở bán gần 6,8 triệu vé và chỗ bay dịp Tết Đinh Mùi 2027', V_),
        ('Tin tức', 'Tóm tắt theo VnBusiness · 27/10/2026', 'Nguồn cung kỷ lục, tính cả đường bay quốc tế', G_)]),
      say=("Giờ là điều ngược với suy nghĩ của nhiều người. Ai cũng nghĩ nhiều ghế thì vé rẻ. "
           "Năm nay các hãng mở bán gần sáu triệu tám trăm nghìn vé và chỗ, tính cả đường bay quốc tế. "
           "Vé và chỗ ở đây là số ghế hãng đưa lên bán, chưa phải số vé đã bán.")),
 dict(k='noti', cap=('SO VỚI HAI TUẦN TRƯỚC', 'VÉ VỀ VINH TĂNG KHOẢNG 3 TRIỆU'), cols=CR, moc=True, noti=dict(gio='20:30', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 28/11/2026', 'TP.HCM – Vinh: so với khảo sát hai tuần trước, giá vé tăng khoảng 3 triệu đồng/vé', R_),
        ('Đặt vé', 'Chuyến đã lưu', 'Đi 28 Tết, về mùng 5 · giá đã thay đổi', V_)]),
      say=("Khải đọc lại bài khảo sát và sững người. "
           "So với lần khảo sát hai tuần trước đó, vé khứ hồi về Vinh đã tăng khoảng ba triệu đồng mỗi vé. "
           "Ghế nhiều chưa từng có, mà trong hai tuần, mỗi vé đắt thêm chừng mười ngày thu nhập bình quân, em tự tính.")),
 dict(k='giay', short=True, cap=('MỘT NHÓM HÃNG GẦN 3,7 TRIỆU CHỖ', 'NHIỀU HƠN TẾT TRƯỚC 11%'), cols=CC, moc=True, giay=dict(
        tieu_de='NGUỒN CUNG TẾT ĐINH MÙI 2027', so='VnBusiness 27/10/2026 · Báo Văn hóa 28/10/2026', dau='TIN THẬT', dieu=[
        ('Một nhóm hãng lớn', 'GẦN 3,7 TRIỆU CHỖ'), ('So với Tết 2026', 'TĂNG 11%'), ('Giai đoạn', '22/1 ĐẾN 20/2/2027')]),
      say=("Một nhóm hãng lớn đưa ra gần ba triệu bảy trăm nghìn chỗ, nhiều hơn Tết trước mười một phần trăm.")),
 dict(k='giay', short=True, cap=('CHỖ ĐI VINH TĂNG 6 ĐẾN 13%', 'GIÁ NGÀY CAO ĐIỂM KHÔNG HẠ'), cols=CC, moc=True, giay=dict(
        tieu_de='SỐ CHỖ CÁC CHẶNG TỪ TP.HCM RA BẮC TRUNG BỘ', so='VnBusiness 27/10/2026', dau='TIN THẬT', dieu=[
        ('Đi Vinh, Thanh Hóa, Huế, Hải Phòng', 'SỐ CHỖ TĂNG 6 ĐẾN 13%'), ('Ngày cao điểm', 'GIÁ VẪN TĂNG')]),
      say=("Số chỗ trên các chặng từ Thành phố Hồ Chí Minh đi Vinh, Thanh Hóa, Huế, Hải Phòng cũng tăng từ sáu đến mười ba phần trăm. "
           "Ghế nhiều hơn, nhưng người muốn về cùng mấy ngày cuối năm cũng đông, nên giá ngày cao điểm không hạ.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'worried'), 'TỐI THỨ HAI · PHÒNG TRỌ', ('CÀNG CHỜ', 'GIÁ CÀNG LÊN'),
    ("Khải lẩm bẩm: vậy càng chờ thì càng đắt à. Anh mở lại chuyến đã lưu, nhìn con số rất lâu mà không bấm. "
     "Hoa bảo anh khoan đã, để chị gọi điện về hỏi ý mẹ."), nguoc=True),
 D3('pk', ('trang', 'dienthoai', 'smile'), ('hung', 'noi', 'worried'), 'TỐI THỨ HAI · CUỘC GỌI VỀ QUÊ', ('"VỀ ĐƯỢC THÌ VỀ', 'ĐỪNG VAY MÀ VỀ CON NHÉ"'),
    ("Hoa bật loa ngoài. Mẹ Khải nghe xong chỉ dặn: về được thì về, đừng vay tiền mà về, con nhé. "
     "Khải quyết: năm nay phải về, mà về cho đúng cách.")),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Lần trước: Tết Giáp Thìn 2024', cap=('"TẾT 2024 ANH CŨNG', 'CHẦN CHỪ RỒI HẾT CHỖ"'), cols=CC, moc=True, call=dict(ten='Anh Tâm tổ trưởng', phu='Đang gọi', mau=G_, loi=[
        'Tết 2024 anh cũng chờ giá giảm', 'Sát ngày thì nhiều chuyến hết chỗ', 'Cuối cùng về muộn 2 ngày']),
      say=("Tối đó anh Tâm gọi lại, kể chuyện Tết Giáp Thìn, năm hai nghìn không trăm hai mươi tư. Năm ấy anh chờ giá giảm, rồi sát ngày thì hết chỗ. "
           "Anh Tâm là hư cấu, số năm ấy là thật.")),
 dict(k='giay', short=True, cap=('TẾT 2024: KHỨ HỒI VỀ VINH', '5,6 ĐẾN 9 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (TẾT GIÁP THÌN 2024)', so='Tuổi Trẻ 24/11/2023, 21/2/2024 · Báo Lào Cai 8/1/2024', dau='LẦN TRƯỚC', dieu=[
        ('Khứ hồi TP.HCM – Vinh, 3 hãng', '5,6 ĐẾN 9 TRIỆU'), ('Thu nhập bình quân quý IV/2023', '7,3 TRIỆU MỖI THÁNG'), ('Các hãng', 'CẮT HÀNG CHỤC NGHÌN CHUYẾN'), ('Cục Hàng không', 'YÊU CẦU HÃNG BÁO CÁO')]),
      say=("Cuối năm hai nghìn không trăm hai mươi ba, báo khảo sát vé khứ hồi Thành phố Hồ Chí Minh về Vinh dịp Tết ở ba hãng. Giá thấp nhất năm triệu sáu trăm nghìn, cao nhất chín triệu đồng. "
           "Thu nhập bình quân quý cuối năm ấy khoảng bảy triệu ba trăm nghìn mỗi tháng. "
           "Sau Tết, vé khan đến mức Cục Hàng không yêu cầu các hãng báo cáo việc bán vé.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: vé đắt nhất hơn 1 tháng', V_), ('Giống: hơn 2 tháng trước đã cao', V_), ('Khác: 2024 hãng cắt chuyến', G_), ('Khác: vé rẻ nhất hơn 1 tháng', R_)],
      say=("So với lần trước, hai điểm giống. Vé đắt nhất trong khảo sát đều cao hơn một tháng thu nhập bình quân. Và từ hơn hai tháng trước Tết, giá đã cao. "
           "Hai điểm khác. Năm ấy các hãng cắt hàng chục nghìn chuyến bay, thu hẹp đội máy bay, còn năm nay nguồn cung kỷ lục mà vé vẫn cao. "
           "Và năm ấy vé rẻ nhất chưa tới một tháng thu nhập, năm nay vé rẻ nhất đã hơn một tháng. "
           "Hai lần khảo sát khác hãng, khác ngày bay, chỉ để hình dung.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ NĂM · VĂN PHÒNG', ('"VÉ CỨ LÊN MÃI', 'EM NÊN BẤM HAY CHỜ?"'),
    ("Chiều thứ Năm, Khải ghé văn phòng em. Anh hỏi: vé cứ lên mãi, giờ nên bấm mua luôn hay chờ thêm? "
     "Em bảo anh khoan bấm, cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · NGÀY TRÊN VÉ', ('CHI TIẾT 1: 28 TẾT, MÙNG 5', 'ĐÚNG NGÀY AI CŨNG CHỌN'),
    ("Chi tiết một, ngày trên màn hình: đi hai mươi tám Tết, về mùng năm. Đó đúng là lịch bài khảo sát dùng, những ngày ai cũng muốn đi. "
     "Mức hơn mười triệu là giá của ngày ấy, giờ ấy. Trong khi chuyến sáng sớm, tối muộn của một nhóm hãng chiếm khoảng mười bảy phần trăm số chuyến, ít người tranh hơn."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 2 · TIN NHẮN THÁNG TÁM', ('CHI TIẾT 2: GIÁ "TỪ" 890 NGHÌN', 'CHƯA GỒM THUẾ, PHÍ'),
    ("Chi tiết hai, tin nhắn tháng Tám Khải đã xóa. Cuối tháng Tám, vé đi Vinh được rao từ tám trăm chín mươi nghìn đồng, chưa gồm thuế, phí. "
     "Chữ từ nghĩa là mức thấp nhất, không phải ghế nào cũng có giá ấy. So với lúc mở bán, hai tháng sau giá đi miền Bắc, miền Trung đã tăng mười đến hai mươi phần trăm. "
     "Chờ đã không làm vé rẻ đi.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · TỜ GIẤY TỪ GA', ('CHI TIẾT 3: MUA TRƯỚC 10 NGÀY', 'CHẶNG TRÊN 900 KM'),
    ("Chi tiết ba, tờ giấy Hoa cầm về từ ga Dĩ An. Đường sắt có ưu đãi cho vé tàu Tết mua trước ít nhất mười ngày, chặng trên chín trăm ki lô mét. "
     "Đường về Vinh của nhà Khải đủ dài để thuộc nhóm ấy."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · MỨC GIẢM', ('GIẢM 5 ĐẾN 20%', 'TÙY CHIỀU TÀU VÀ THỜI ĐIỂM'),
    ("Mức giảm từ năm đến hai mươi phần trăm, tùy chiều tàu và thời điểm khởi hành. "
     "Từ đây đến Tết còn hơn hai tháng, nghĩa là nếu ngày ấy còn chỗ và còn ưu đãi, nhà Khải vẫn kịp.")),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'ĐỔI NGÀY, ĐỔI ĐƯỜNG, MUA SỚM'), cols=CC, moc=True,
      items=[('Ngày cao điểm thì giá cao điểm', V_), ('Giá "từ" chưa gồm thuế, phí', V_), ('Mua sớm có thể được giảm', V_)],
      say=("Ghép lại, câu hỏi đúng không phải vé Tết đắt hay rẻ, mà là nhà mình có nhất thiết đi đúng ngày, đúng giờ, đúng phương tiện ai cũng chọn không.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà Khải', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ KHẢI'), cols=CC, moc=True,
      cards=[('ĐỔI NGÀY', 'Đi sớm hoặc ra muộn', 'Chuyến sáng sớm, tối muộn'), ('ĐỔI ĐƯỜNG', 'Một chiều tàu hoặc xe', 'Mua sớm, hỏi ưu đãi'), ('CHIA ĐÔI', 'Một người về trước', 'Hoặc về sau rằm tháng Giêng')],
      say=("Nhà Khải có ba con đường. Một, đổi ngày: về sớm, ra muộn, chọn chuyến sáng sớm hay tối muộn. "
           "Hai, đổi đường: ít nhất một chiều đi tàu hoặc xe, mua sớm và hỏi ưu đãi. "
           "Ba, chia đôi: mẹ con về trước, hoặc cả nhà về sau rằm tháng Giêng. Đường nào cũng đánh đổi thời gian, sức khỏe hoặc ngày phép.")),
 dict(k='chat', cap=('"ANH XIN NGHỈ SỚM ĐƯỢC', 'CHIỀU VỀ ĐI TÀU NHÉ"'), cols=CC, moc=True, chat=dict(ten='Hoa', tv='Đang hoạt động', gio='18:20', mau=G_, msgs=[
        ('me', 'Tổ cho anh nghỉ sớm 3 ngày rồi em ơi'),
        ('Hoa', 'Vậy chiều về mình đi tàu, mua luôn tối nay nhé'),
        ('Hoa', 'Chiều ra để sau mùng 5, em canh giá')]),
      say=("Chiều đó Khải nhắn vợ: tổ đã đồng ý cho anh nghỉ sớm ba ngày. Hoa trả lời: vậy chiều về đi tàu, mua luôn tối nay, nếu ngày ấy còn ưu đãi thì được giảm. "
           "Chiều ra để sau mùng năm.")),
 dict(k='giay', cap=('TỜ GIẤY MỚI', 'TIỀN ĐI LẠI DƯỚI 1 THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='KẾ HOẠCH VỀ QUÊ MỚI CỦA NHÀ KHẢI (VÍ DỤ GIẢ ĐỊNH)', so='Mục tiêu: dưới 1 tháng thu nhập cả nhà', dau='VÍ DỤ', dieu=[
        ('Chiều về', 'TÀU, MUA TRƯỚC 10 NGÀY'), ('Chiều ra', 'SAU MÙNG 5, CANH GIÁ'), ('Vé cho bé Na', 'HỎI GIÁ VÉ TRẺ EM'), ('Tiền đi lại tối đa', 'DƯỚI 18 TRIỆU')]),
      say=("Hai vợ chồng viết lại tờ giấy. Chiều về đi tàu, mua trước mười ngày. Chiều ra lùi sau mùng năm. Vé của bé Na hỏi kỹ trước khi đặt. "
           "Dòng quan trọng nhất: tổng tiền đi lại dưới một tháng thu nhập của cả nhà.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'TỐI THỨ SÁU · PHÒNG TRỌ', ('VỀ MUỘN HƠN MỘT CHÚT', 'NHƯNG KHÔNG PHẢI VAY'),
    ("Tối thứ Sáu, mã đặt vé tàu chiều về đã nằm trong điện thoại. Giá tàu chặng Vinh báo chưa nêu, nên Khải lấy hóa đơn thật để cộng lại. Cộng hóa đơn thật, tiền đi lại nằm ở mức B, dưới một tháng thu nhập. Khải gọi báo mẹ: Tết này cả nhà về. "
     "Hoa cười: đi lâu hơn, bù lại không vay đồng nào.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN VỀ QUÊ BẰNG MẤY THÁNG?'), cols=CC, moc=True,
      items=[('A. Dưới nửa tháng thu nhập', G_), ('B. Từ nửa tháng đến 1 tháng', V_), ('C. Hơn 1 tháng thu nhập', R_)],
      say=("Phép thử cho nhà mình. Anh chị cộng tiền vé đi và về của cả nhà, rồi so với thu nhập một tháng của cả nhà. "
           "A, dưới nửa tháng thu nhập. B, từ nửa tháng đến một tháng. C, hơn một tháng thu nhập. "
           "Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC TẾT ĐINH MÙI'), cols=CC, moc=True,
      items=[('Giá vé khảo sát sát Tết', V_), ('Giá tàu chặng Sài Gòn – Vinh', V_), ('Thu nhập quý IV/2026', V_)],
      say=("Ba điều nên theo dõi. Một, giá vé càng gần Tết, nhất là chiều quay lại. "
           "Hai, giá tàu riêng chặng Sài Gòn về Vinh khi ga công bố, và mức giảm cho đúng chiều tàu nhà mình chọn. "
           "Ba, số thu nhập bình quân quý bốn của Cục Thống kê.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('VỀ QUÊ LÀ CHUYỆN LỚN', 'NHƯNG ĐỪNG VAY MÀ VỀ'),
    ("Sáng thứ Bảy, anh Tâm hỏi Khải đã chốt vé chưa. Khải cười, kể lại câu mẹ dặn: về được thì về, đừng vay mà về. "
     "Năm nay anh về được, theo cách nhà mình gánh nổi."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('GIÁ CẢ, THU NHẬP, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Giá cả, thu nhập, vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin vĩ mô mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Cần tính chi tiêu Tết, anh chị nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN VỀ QUÊ BẰNG MẤY THÁNG?'), cols=CC,
      say=("Tiền vé về quê Tết này của nhà anh chị đang ở mức nào? A, dưới nửa tháng thu nhập. B, từ nửa tháng đến một tháng. Hay C, hơn một tháng thu nhập? "
           "Nhà nào đang ở C, anh chị định đổi ngày, đổi đường, hay chia đôi chuyến về?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Vé Khứ Hồi Về Vinh 10,46 Triệu, Thu Nhập 9,2 Triệu: Về Sao?'
MT = ("Tết Đinh Mùi 2027: khảo sát chiều 28/11/2026, vé khứ hồi TP.HCM – Vinh đi 28 Tết, về mùng 5 rẻ nhất khoảng 10,46 triệu đồng/người, trong khi thu nhập bình quân lao động quý III/2026 là 9,2 triệu đồng/tháng. "
      "Anh Khải, công nhân khu công nghiệp, và chị Hoa tính đường về Nghệ An: máy bay, tàu hay xe? Vì sao nhiều ghế hơn mà vé vẫn tăng? Ba chi tiết, một lần trước (Tết Giáp Thìn 2024) và một phép thử 5 phút. "
      "Khải, Hoa, bé Na, anh Tâm, mẹ Khải là nhân vật hư cấu; số liệu là thật. Video không nhằm quảng cáo hay đánh giá hãng bay, nhà xe nào.\n\n"
      "Nguồn số liệu:\n"
      "• CafeF 28/11/2026 (bài VTC News, khảo sát chiều 28/11): khứ hồi TP.HCM – Vinh lịch 4/2–10/2/2027 khoảng 10,46 triệu đến khoảng 13,26 triệu đồng; so với khảo sát hai tuần trước, giá vé chặng này tăng khoảng 3 triệu đồng/vé; các hãng phải giữ giá vé phổ thông cơ bản trong mức trần\n"
      "• Cục Thống kê, theo VietnamPlus 3/10/2026: thu nhập bình quân lao động quý III/2026 là 9,2 triệu đồng/tháng\n"
      "• VnBusiness 27/10/2026: gần 6,8 triệu vé và chỗ bay dịp Tết Đinh Mùi (gồm quốc tế, trước và sau Tết); giá từ TP.HCM đi miền Bắc, miền Trung tăng 10–20% sau hai tháng; cuối tháng 8 vé từ 890.000 đồng đi Vinh, Thanh Hóa, Hà Nội, Hải Phòng (chưa gồm thuế, phí); giá tăng 10–20% là so với lúc mở bán; một nhóm hãng gần 3,7 triệu chỗ (22/1–20/2/2027), tăng 11% so với Tết 2026, số chỗ chặng TP.HCM đi Hải Phòng, Thanh Hóa, Vinh, Huế tăng 6–13%; chuyến sáng sớm, tối muộn khoảng 17% số chuyến\n"
      "• Báo Văn hóa 28/10/2026: gần 3,7 triệu chỗ, tăng 11% so với Tết 2026\n"
      "• Tiền Phong 5/9/2026: vé tàu Tết 2027 tăng khoảng 4–8%; Sài Gòn – Hà Nội phổ biến 2,5–4 triệu đồng/vé\n"
      "• Báo Văn hóa 6/9/2026: mở bán từ 5/9, khoảng 300.000 vé (23/1–25/2/2027); thêm 2 đôi tàu Sài Gòn – Vinh (một đôi tàu = một chuyến đi và một chuyến về); giảm 5–20% tùy chiều tàu và thời điểm, khi mua trước 10 ngày, chặng trên 900 km\n"
      "• VnExpress 10/2/2026: Tết Bính Ngọ 2026, giá xe khách tuyến đông khách cao hơn Tết trước 10–50%\n"
      "• Tuổi Trẻ 26/1/2026: nhà xe tăng giá Tết để bù chi phí khi quay đầu không có khách chiều về\n"
      "• Thông tư 23/2026/TT-BXD (Bộ Xây dựng, ban hành 15/5/2026, hiệu lực 1/7/2026, thay Thông tư 44/2024/TT-BGTVT): giá vé nội địa hạng phổ thông cơ bản có mức tối đa theo nhóm cự ly, không gồm thuế GTGT, phí an ninh, giá dịch vụ phục vụ hành khách tại cảng hàng không\n"
      "• Lần trước – Tuổi Trẻ 24/11/2023: Tết Giáp Thìn 2024, khứ hồi TP.HCM – Vinh ở ba hãng khác nhau: 5,6 triệu, 7,1 triệu và 8,2–9 triệu đồng; các hãng cắt giảm hàng chục nghìn chuyến bay, thu hẹp đội tàu bay; Báo Lào Cai 8/1/2024 (Tổng cục Thống kê): thu nhập bình quân quý IV/2023 là 7,3 triệu đồng/tháng; Tuổi Trẻ 21/2/2024: Cục Hàng không yêu cầu các hãng báo cáo việc bán vé dịp Tết\n"
      "• Em tự tính: 10,46 ÷ 9,2 ≈ 1,1 tháng thu nhập; 3 triệu ÷ 9,2 triệu × 30 ≈ 10 ngày; 2 vé × 10,46 ≈ 21 triệu; Tết 2024: 5,6 ÷ 7,3 ≈ 0,8 tháng. Hai lần khảo sát khác ngày bay, khác hãng, chỉ để hình dung. "
      "Ví dụ giả định nhà Khải: thu nhập 18 triệu/tháng (10 + 8). Mốc A/B/C (nửa tháng, 1 tháng thu nhập) là mốc tự đặt để soi.\n\n"
      "Giá cả, thu nhập, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính chi tiêu dịp Tết cho nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-06', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 6/12 đã đủ thì chuyển 7/12 10:00 hoặc kho dự phòng (đề dùng được tới giữa tháng 1/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['vé Tết 2027', 'vé máy bay Tết Đinh Mùi', 'vé máy bay Tết về Vinh', 'vé tàu Tết 2027', 'vé xe Tết', 'về quê ăn Tết', 'công nhân về quê Tết', 'thu nhập bình quân 2026', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['VÉ: 10,46 TR', 'THÁNG LÀM: 9,2'], badge='VÉ TẾT VỀ NGHỆ AN', bia_anh=HCM,
    bia_hook_b=['VỀ QUÊ ĂN TẾT', 'HẾT MẤY THÁNG?'], badge_b='TÀU, XE HAY MÁY BAY?',
    bia_hook_c=['GIÁ VÉ "TỪ"', 'THẬT KHÔNG???'], badge_c='MUA NGAY HAY CHỜ?',
    reel_hook='VÉ TẾT VỀ VINH HƠN 10 TRIỆU|THU NHẬP THÁNG 9,2 TRIỆU???',
    fb_post=("Tết Đinh Mùi 2027: khảo sát chiều 28/11, vé khứ hồi TP.HCM – Vinh đi 28 Tết, về mùng 5 rẻ nhất khoảng 10,46 triệu đồng/người (CafeF).\n"
             "👉 Thu nhập bình quân lao động quý III/2026: 9,2 triệu đồng/tháng (Cục Thống kê)\n👉 Gần 6,8 triệu vé và chỗ bay được mở bán, nhưng giá đi miền Bắc, miền Trung vẫn tăng 10–20% sau hai tháng\n"
             "Tiền vé về quê Tết này nhà anh chị bằng mấy tháng thu nhập?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: VÉ TẾT VỀ VINH HƠN 10 TRIỆU, THU NHẬP 9,2 TRIỆU (NV1 5/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
