# -*- coding: utf-8 -*-
# NV1 26/12/2026 – VIDEO DÀI kênh chính "Campuchia siết chuyển tiền 500 đô mỗi lần" (KEY CH0101CP, lô 20261226_0104, đăng thứ Sáu 1/1/2027 17:00)
# Nguồn (đã mở trang 26/12/2026):
#  - Tiền Phong 25/12/2026 11:45 (dẫn The Phnom Penh Post, Khmer Times); Tuổi Trẻ 25/12/2026; The Phnom Penh Post (thông báo NBC 23/12): mỗi giao dịch chuyển tiền KHÁC tổ chức và quét KHQR khác tổ chức tối đa 2 triệu riel (khoảng 500 USD),
#    từ 25/12/2026 đến 8/1/2027; tổ chức có thể tạm dừng hẳn; cần hơn thì ra quầy; thông báo không nêu hạn mức rút ATM; NBC: phòng ngừa, KHÔNG đồng nghĩa các tổ chức đang bị tấn công; khuyên không lan truyền tin chưa kiểm chứng.
#  - The Phnom Penh Post 24/12/2026 (mở 26/12): Thống đốc NBC viết trên mạng xã hội 24/12: kẻ gian chiếm hệ thống của vài ngân hàng, chuyển tiền khỏi tài khoản khách khi chủ không biết; mức trần tạm thời tới khi các ngân hàng nâng cấp xong; không nêu tên, số tiền.
#  - Malaysia: The Nation 19/12/2026, An ninh Thủ đô (dẫn lại): 10.000 ringgit (khoảng 2.400 USD) mỗi giao dịch từ 19/12, tới khi có thông báo mới; 20/12 Bộ trưởng Truyền thông: chưa ghi nhận tiền tiết kiệm của dân bị đánh cắp qua tấn công mạng.
#  - Hiệp hội Ngân hàng Việt Nam (vnba.org.vn) 23/12/2026, họp báo NHNN: 11 tháng 2026 có 30,31 tỷ giao dịch không tiền mặt (+33,78%); QR hai chiều với Campuchia đã cung ứng.
#  - Văn bản hợp nhất 25/VBHN-NHNN 2026 (TT 50/2024 + TT 77/2025), LuatVietnam: Điều 17.2c cam kết thời gian gián đoạn một lần và cả năm; Điều 17.3 không gửi SMS/email có đường dẫn trừ khi khách yêu cầu; Điều 18.3 đường dây nóng; Điều 16.3 diễn tập tối thiểu 1 lần/năm;
#    Phụ lục: chuyển cho người khác > 10 triệu/lần hoặc cộng trong ngày > 20 triệu -> loại C: OTP kết hợp khớp sinh trắc học.
#  - Đầu tư, VietnamPlus, Thị trường Tài chính Tiền tệ: Thông tư 05/2026/TT-NHNN, từ 13/7/2026: tối đa 350 triệu đồng cho TẤT CẢ khoản tiền gửi được bảo hiểm (gốc + lãi) của một người tại một tổ chức, khi tổ chức mất khả năng chi trả/bị chấm dứt hoạt động; 93,68% người gửi được bảo hiểm toàn bộ.
#  - Nhật Bản: Asia News Network (The Yomiuri Shimbun) 13/10/2023: Zengin kẹt 2 ngày 10–11/10/2023, 5,06 triệu giao dịch, xong sáng 12/10, lần đầu từ 1973 ảnh hưởng người dùng thường, hơn 1.000 tổ chức tham gia; The Star/Xinhua 12/10/2023: 11 ngân hàng.
#  - Tuổi Trẻ 16/12/2026: cơ quan khẩn cấp New Zealand (NEMA) khuyên hộ gia đình tự xoay xở ít nhất 3 ngày, giữ một khoản tiền mặt gồm mệnh giá nhỏ; Canada khuyến cáo tương tự.
# Em tự tính (python): 500 x 26.120 đ/USD (22/12/2026) = 13,06 triệu; 30 triệu / 26.120 = 1.149 USD -> 3 lần; 30,31 tỷ / 334 ngày (1/1–30/11) = 90,7 triệu/ngày; 350 - 340 = 10 triệu, 10/340 = 2,9%; 300.000 x 3 = 900.000.
# Chị Diệp, Tú, anh Dara, cuốn sổ, hộp thiếc và cuộc gọi là tình huống minh hoạ.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261226_0104'
KEY = 'CH0101CP'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
SGN = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
CHO = 'File:Can Tho City - Street Market, vegetable.jpg'
XE = 'File:Market tricycle Vietnam.jpg'
CHO2 = 'File:Saigon market vegetables.JPG'
PNH = 'ov:Phnom Penh skyline||Phnom Penh street'
SG = 'File:Saigon at Blue Hour.jpg'
PHOSG = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
TOKYO = 'File:Residential district in Tokyo (Unsplash).jpg'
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

DIEP = 'xoi'; TU = 'lam'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('CAMPUCHIA: MỖI LẦN CHUYỂN', 'TỐI ĐA 500 ĐÔ'), cols=CR, noti=dict(gio='17:05', ngay='Thứ Sáu 25/12', items=[
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 25/12/2026', 'Campuchia giới hạn mỗi lần chuyển khác ngân hàng và quét mã QR ở mức khoảng 500 USD', V_),
        ('Tin nhắn', 'Anh Dara, Phnom Penh', 'Chị Diệp ơi, ngân hàng của khách bên này đang tạm dừng chuyển. Cho tôi khất ít hôm', R_)]),
      say=("Lỡ có hôm điện thoại không chuyển được tiền, nhà anh chị xoay thế nào? "
           "Chiều thứ Sáu, chị Diệp, bán trái cây ở chợ biên giới Tịnh Biên, An Giang, nhận tin của anh Dara, mối mua sỉ bên Campuchia. "
           "Ngân hàng của khách anh đang tạm dừng chuyển, anh xin khất.")),
 dict(k='bignum', short=True, anh=XE, cap=('TIỀN HÀNG 30 TRIỆU', 'MỖI LẦN CHỈ ĐƯỢC CỠ 13 TRIỆU'), cols=CR,
      value=500, fmt='{:,.0f}', unit=' ĐÔ MỖI LẦN', top='CAMPUCHIA · TỪ 25/12/2026 ĐẾN 8/1/2027', sub='Khoảng 13 triệu đồng · Tiền Phong 25/12/2026 · em tự quy đổi', col=R_,
      say=("Anh Dara còn nợ chị ba mươi triệu đồng tiền hàng. Mà từ hôm đó, bên Campuchia, mỗi lần chuyển sang ngân hàng khác chỉ được tối đa năm trăm đô, cỡ mười ba triệu đồng. "
           "Chuyện bên kia biên giới, mà chị Diệp thấy lo lây.")),
 D3('pk', (DIEP, 'dienthoai', 'worried'), (TU, 'noi', 'smile'), 'THỨ SÁU 25/12 · NHÀ CHỊ DIỆP, AN GIANG', ('"TIỀN CỦA CHỊ', 'CÓ SAO KHÔNG TÚ?"'),
    ("Tối đó, chị lấy trong tủ ra cuốn sổ tiết kiệm, hỏi em trai: tiền của chị có sao không Tú? "
     "Tú chưa biết trả lời sao, chỉ thấy chị cứ mở điện thoại lên rồi lại tắt.")),
 dict(k='checklist', anh=CHO, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Con số trên cuốn sổ', V_), ('2. Hộp bánh thiếc dưới gầm sạp', V_), ('3. Màn hình điện thoại chị Diệp', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, con số trên cuốn sổ tiết kiệm. Hai, cái hộp bánh bằng thiếc dưới gầm sạp. "
           "Ba, màn hình điện thoại của chị Diệp. Cuối phim còn một phép thử năm phút cho nhà mình.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Campuchia siết cái gì?', cap=('LỆNH NÀY', 'NÓI ĐÚNG BA ĐIỀU'), cols=CC, moc=True, giay=dict(
        tieu_de='NGÂN HÀNG TRUNG ƯƠNG CAMPUCHIA', so='Thông báo 23/12/2026 · Tiền Phong, Tuổi Trẻ 25/12/2026', dau='CÓ THỜI HẠN', dieu=[
        ('Áp cho', 'CHUYỂN, QUÉT QR KHÁC NGÂN HÀNG'), ('Mỗi lần tối đa', '2 TRIỆU RIEL, CỠ 500 USD'), ('Thời gian', '25/12/2026 ĐẾN 8/1/2027'), ('Cần chuyển hơn', 'RA QUẦY')]),
      say=("Bên đó siết cái gì? Theo thông báo của ngân hàng trung ương Campuchia, tức cơ quan quản lý các ngân hàng, mức trần áp cho mỗi lần chuyển hoặc quét mã sang ngân hàng khác. "
           "Thời hạn hai tuần, tới mùng tám tháng Một. Ai cần chuyển nhiều hơn thì ra quầy.")),
 dict(k='text', anh=PNH, cap=('KHÁCH CỦA ANH DARA', 'PHẢI TRẢ LÀM BA LẦN'), cols=CC,
      say=("Ba mươi triệu đồng là hơn một nghìn một trăm đô. "
           "Khách trả anh qua điện thoại thì phải chia làm ba lần. Đằng này ngân hàng của khách tạm dừng hẳn, thông báo cho phép vậy, nên anh Dara mới phải khất.")),
 dict(k='giay', cap=('CÓ BỊ TẤN CÔNG THẬT KHÔNG?', 'HAI LỜI, PHẢI TÁCH RIÊNG'), cols=CC, moc=True, giay=dict(
        tieu_de='ĐIỀU NÀO DO AI NÓI', so='Tuổi Trẻ 25/12 · Phnom Penh Post 24/12/2026', dau='ĐỌC KỸ', dieu=[
        ('Thông báo 23/12', 'BIỆN PHÁP PHÒNG NGỪA'), ('Cũng thông báo ấy', 'KHÔNG CÓ NGHĨA ĐANG BỊ TẤN CÔNG'), ('Thống đốc viết ngày 24/12', 'VÀI NGÂN HÀNG BỊ XÂM NHẬP'), ('Tên nơi bị, số tiền mất', 'CHƯA CÔNG BỐ')]),
      say=("Có bị tấn công thật không? Chỗ này phải tách ra. Thông báo của Campuchia ngày hai mươi ba nói việc hạn chế là phòng ngừa, không có nghĩa các ngân hàng bên đó đang bị tấn công. "
           "Hôm sau, chính Thống đốc bên đó lại cho biết: kẻ gian đã vào được hệ thống của vài ngân hàng, chuyển tiền khỏi tài khoản khách mà chủ không hay. "
           "Nơi nào, mất bao nhiêu, chưa ai công bố.")),
 D3('cf', (DIEP, 'noi', 'worried'), (TU, 'dienthoai', 'worried'), 'SÁNG THỨ BẢY 26/12 · QUÁN NƯỚC GẦN CHỢ', ('"CẢ CHỢ ĐANG BÀN', 'CHUYỆN RÚT TIỀN"'),
    ("Sáng thứ Bảy, ngoài quán nước gần chợ, mấy chị bán chung chợ bàn nhau rút tiền cho chắc. "
     "Chị Diệp nghe cũng lung lay, tính thứ Hai ra ngân hàng rút cả cuốn sổ. Tú xua tay, bảo chị khoan đã, để em coi tin gốc.")),
 D3('cf', (TU, 'dienthoai', 'smile'), (DIEP, 'noi', 'worried'), 'TÚ ĐỌC BÁO CHO CHỊ NGHE · THE NATION, AN NINH THỦ ĐÔ', ('MALAYSIA CŨNG ĐẶT MỨC TRẦN', '10.000 RINGGIT MỖI LẦN'),
    ("Tú mở báo đọc cho chị nghe. Trước Campuchia sáu ngày, Malaysia đã đặt mức trần cho chuyển tiền tức thời, mười nghìn ringgit, cỡ hai nghìn bốn trăm đô mỗi lần. "
     "Bộ trưởng Truyền thông nước này nói hệ thống vẫn an toàn, chưa ghi nhận tiền tiết kiệm của dân bị đánh cắp qua mạng. "
     "Ông giải thích: đặt trần để kẻ gian khó chuyển đi một khoản lớn."), nguoc=True),
 dict(k='chat', cap=('TIN TRUYỀN TAY', 'KHÔNG CÓ NGUỒN'), cols=CR, moc=True, chat=dict(ten='Nhóm bạn hàng chợ', tv='24 thành viên', gio='09:12', mau=V_, msgs=[
        ('Chị Bảy', 'Nghe nói bên mình cũng sắp bị giới hạn đó'), ('me', 'Chị nghe ở đâu, có thông báo nào không chị?'), ('Chị Bảy', 'Thì thấy người ta chuyển qua chuyển lại')]),
      say=("Trong nhóm chợ có tin: nghe nói bên mình cũng sắp bị giới hạn. Tú hỏi có thông báo nào không, thì chị kia nói chỉ thấy người ta chuyển qua chuyển lại. "
           "Tính tới ngày hai mươi sáu tháng Mười Hai, em cũng tìm mà chưa thấy cơ quan nào ở Việt Nam ra mức trần như vậy.")),
 # ---- Chương 2
 dict(k='bignum', ch='Chương 2 – Mình đang dựa vào điện thoại tới đâu?', short=True, anh=PHOSG, cap=('VIỆT NAM, 11 THÁNG 2026', 'HƠN 30 TỶ LẦN TRẢ QUA MẠNG'), cols=CC,
      value=30.31, fmt='{:,.2f}', unit=' TỶ GIAO DỊCH', top='THANH TOÁN KHÔNG DÙNG TIỀN MẶT', sub='Họp báo NHNN 23/12/2026 · bình quân gần 91 triệu lần mỗi ngày, em tự tính', col=V_,
      say=("Vậy nhà mình đang dựa vào điện thoại tới đâu? Mười một tháng đầu năm hai nghìn không trăm hai mươi sáu, cả nước có hơn ba mươi tỷ lần thanh toán không dùng tiền mặt. "
           "Chia ra, mỗi ngày gần chín mươi mốt triệu lần.")),
 dict(k='noti', cap=('MƯỜI KHÁCH MUA TRÁI CÂY', 'TÁM NGƯỜI QUÉT MÃ'), cols=CC, moc=True, noti=dict(gio='10:24', ngay='Chủ nhật 27/12', items=[
        ('Báo có tiền', 'Khách quét mã tại sạp', 'Nhận 85.000 đồng · 2 ký cam', G_), ('Báo có tiền', 'Khách quét mã tại sạp', 'Nhận 120.000 đồng · 3 ký xoài', G_)]),
      say=("Sạp chị Diệp cũng vậy. Mười khách mua, tám người giơ điện thoại quét mã.")),
 dict(k='giay', cap=('Ở TA, KHOẢN LỚN', 'ĐÃ CÓ SẴN MỘT CÁI CHỐT'), cols=CC, moc=True, giay=dict(
        tieu_de='CHUYỂN CHO NGƯỜI KHÁC QUA MẠNG', so='Văn bản hợp nhất 25/VBHN-NHNN năm 2026, phụ lục', dau='ĐANG HIỆU LỰC', dieu=[
        ('Trên 10 triệu một lần', 'PHẢI KHỚP KHUÔN MẶT'), ('Cộng trong ngày trên 20 triệu', 'PHẢI KHỚP KHUÔN MẶT'), ('Bản chất', 'XÁC NHẬN ĐÚNG NGƯỜI, KHÔNG CẤM')]),
      say=("Ở ta có sẵn một cái chốt khác. Chuyển cho người khác trên mười triệu đồng một lần, hoặc cộng trong ngày trên hai mươi triệu, thì ngoài mã xác nhận còn phải khớp sinh trắc học, thường là quét khuôn mặt. "
           "Đó là bước xác nhận đúng người, chứ không cấm chuyển.")),
 dict(k='giay', cap=('NGÂN HÀNG PHẢI NÓI TRƯỚC', 'CÓ THỂ NGỪNG BAO LÂU'), cols=CC, moc=True, giay=dict(
        tieu_de='QUYỀN ĐƯỢC BIẾT CỦA KHÁCH', so='Văn bản hợp nhất 25/VBHN-NHNN năm 2026, Điều 16, 17, 18', dau='ĐANG HIỆU LỰC', dieu=[
        ('Thời gian ngừng một lần, cả năm', 'PHẢI CAM KẾT VỚI KHÁCH'), ('Sự cố nguy cơ cao', 'DIỄN TẬP ÍT NHẤT 1 LẦN/NĂM'), ('Khi có lỗi', 'PHẢI CÓ ĐƯỜNG DÂY NÓNG')]),
      say=("Ngân hàng cũng có phần việc của mình. Họ phải cho khách biết cam kết: mỗi lần trục trặc thì ngừng tối đa bao lâu, cả năm cộng lại bao lâu. "
           "Họ phải diễn tập xử lý sự cố ít nhất mỗi năm một lần, và có đường dây nóng.")),
 dict(k='call', cap=('CUỘC GỌI CHIỀU CHỦ NHẬT', 'NGHE LÀ BIẾT CÓ CHUYỆN'), cols=CR, moc=True, call=dict(ten='Số lạ', phu='Đang gọi cho chị Diệp', mau=R_, loi=[
        'Ứng dụng của chị sắp bị khóa', 'Em gửi đường dẫn để cập nhật', 'Chị đọc giúp em mã OTP nhé']),
      say=("Chiều Chủ nhật, có số lạ gọi chị Diệp. Người kia nói ứng dụng của chị sắp bị khóa, phải bấm đường dẫn rồi đọc mã OTP, tức mã dùng một lần để duyệt chuyển tiền. "
           "Chị cúp máy. Ngân hàng trung ương Campuchia cũng dặn dân đề phòng đúng kiểu gọi này.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Nhật Bản từng kẹt hai ngày', cap=('NHẬT BẢN, THÁNG 10/2023', 'CHUYỂN TIỀN KẸT 2 NGÀY'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC: HỆ THỐNG ZENGIN', so='The Yomiuri Shimbun, Asia News Network 13/10/2023', dau='LẦN TRƯỚC', dieu=[
        ('Kẹt', '10 VÀ 11/10/2023'), ('Bị ảnh hưởng', '5,06 TRIỆU GIAO DỊCH'), ('Nguyên nhân', 'LỖI SAU KHI NÂNG CẤP MÁY'), ('Chạy lại', 'SÁNG 12/10/2023')]),
      say=("Chuyện này không mới. Tháng Mười năm hai nghìn không trăm hai mươi ba, hệ thống nối các ngân hàng Nhật Bản trục trặc sau khi nâng cấp máy. "
           "Hai ngày liền, hơn năm triệu giao dịch bị ảnh hưởng.")),
 dict(k='text', anh=TOKYO, cap=('LƯƠNG, TRỢ CẤP', 'CÓ THỂ CŨNG BỊ ẢNH HƯỞNG'), cols=CC,
      say=("Báo Nhật ghi lương, trợ cấp có thể cũng bị ảnh hưởng. Đó là lần đầu tiên từ năm một nghìn chín trăm bảy mươi ba, trục trặc của hệ thống này chạm tới người dùng bình thường. "
           "Sáng ngày thứ ba, máy chạy lại, các ngân hàng xử lý nốt phần còn tồn.")),
 dict(k='checklist', anh=SG, cap=('NHẬT 2023, CAMPUCHIA 2026', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: kẹt lúc sang nơi khác', V_), ('Giống: chỉ trong một thời gian', V_), ('Khác: Nhật do máy bị lỗi', G_), ('Khác: Campuchia chủ động siết', G_)],
      say=("Hai điểm giống: đều kẹt ở khúc chuyển sang ngân hàng khác, và đều chỉ trong một thời gian. "
           "Hai điểm khác: Nhật là máy hỏng, không ai muốn. Còn Campuchia là cơ quan quản lý chủ động siết, có báo trước.")),
 D3('nh', (DIEP, 'noi', 'worried'), (TU, 'noi', 'worried'), 'SÁNG THỨ HAI 28/12 · QUẦY GIAO DỊCH', ('"CHỊ MUỐN RÚT', 'HẾT CUỐN SỔ NÀY"'),
    ("Sáng thứ Hai, chị Diệp vẫn ra ngân hàng, đặt cuốn sổ lên quầy, nói muốn rút hết. Sổ ghi ba trăm bốn mươi triệu đồng, còn năm tháng nữa mới tới hạn. "
     "Cô giao dịch nhìn sổ rồi hỏi: chị có việc cần gấp ạ?"), nv=True),
 D3('nh', (DIEP, 'noi', 'worried'), (TU, 'noi', 'smile'), 'SÁNG THỨ HAI 28/12 · QUẦY GIAO DỊCH', ('RÚT TRƯỚC HẠN', 'LÃI TÍNH LẠI THẤP HƠN NHIỀU'),
    ("Chị nói không có việc gì, chỉ là nghe chuyện Campuchia nên sợ. Cô nhắc: rút trước hạn thì lãi tính lại theo mức không kỳ hạn, thấp hơn nhiều. "
     "Chị cầm sổ lên, lại đặt xuống. Rồi chị nói: để chị về tính đã."), nguoc=True, nv=True),
 D3('cf', (DIEP, 'noi', 'worried'), (TU, 'noi', 'smile'), 'TRƯA THỨ HAI 28/12 · QUÁN NƯỚC GẦN CHỢ', ('BA CÂU HỎI', 'TÚ GHI RA GIẤY'),
    ("Trưa đó, hai chị em ngồi quán nước, Tú ghi ba câu ra giấy. Con số trên cuốn sổ thì liên quan gì? "
     "Cái hộp thiếc dưới gầm sạp thì liên quan gì? Còn màn hình điện thoại của chị thì liên quan gì? "
     "Tú gấp giấy lại, bảo mai lên Sài Gòn giao hàng, ghé hỏi cho ra lẽ.")),
 # ---- Chương 4
 D3('vp', HUY, (DIEP, 'noi', 'worried'), 'CHIỀU THỨ BA 29/12 · VĂN PHÒNG, TP.HCM', ('"TIỀN CỦA CHỊ', 'CÓ SAO KHÔNG EM?"'),
    ("Chiều thứ Ba, chị Diệp với Tú ghé văn phòng gặp em. Chị hỏi đúng một câu: tiền của chị có sao không em? "
     "Em xin tờ giấy của Tú, trả lời từng câu, đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (DIEP, 'noi', 'worried'), 'CHI TIẾT 1 · CON SỐ TRÊN CUỐN SỔ', ('CHI TIẾT 1: CHUYỂN CHẬM', 'KHÁC VỚI MẤT TIỀN GỬI'),
    ("Chi tiết một, con số trên cuốn sổ: ba trăm bốn mươi triệu đồng. Siết chuyển tiền là chuyện con đường, còn tiền gửi là chuyện cái kho. "
     "Riêng cái lệnh siết không lấy đi đồng nào trong kho. Còn chuyện kẻ gian lọt vào vài ngân hàng bên đó là chuyện khác, bên đó còn đang xử lý."), nguoc=True),
 dict(k='giay', cap=('BẢO HIỂM TIỀN GỬI', 'TỐI ĐA 350 TRIỆU ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='NẾU NGÂN HÀNG KHÔNG TRẢ NỔI', so='Thông tư 05/2026/TT-NHNN · từ 13/7/2026 · Báo Đầu tư', dau='ĐANG HIỆU LỰC', dieu=[
        ('Tối đa', '350 TRIỆU ĐỒNG'), ('Tính cho', 'MỖI NGƯỜI, MỖI NGÂN HÀNG'), ('Gồm', 'CẢ GỐC VÀ LÃI, CỘNG MỌI KHOẢN'), ('Được bảo hiểm trọn', '93,68% NGƯỜI GỬI')]),
      say=("Cái kho ấy có bảo hiểm tiền gửi. Nếu ngân hàng mất khả năng trả, mỗi người được trả tối đa ba trăm năm mươi triệu đồng ở mỗi ngân hàng. "
           "Mức này đủ bảo vệ trọn vẹn khoảng chín mươi tư trên một trăm người gửi. Nhưng nó không bù cho người bị lừa đọc mã.")),
 D3('vp', HUY, (DIEP, 'noi', 'smile'), 'CHI TIẾT 1 · CON SỐ TRÊN CUỐN SỔ', ('340 TRIỆU TIỀN GỐC', 'CÒN PHẢI CỘNG CẢ LÃI'),
    ("Chỗ chị cần để ý là đây. Mức ba trăm năm mươi triệu gồm cả gốc lẫn lãi, cộng luôn tiền trong tài khoản ở cùng ngân hàng. "
     "Gốc của chị đã ba trăm bốn mươi, thêm hơn mười triệu nữa là vượt. Phần vượt không phải là mất ngay, mà phải chờ xử lý tài sản của ngân hàng đó. Đó là chuyện để tính khi sổ tới hạn, không phải lý do để rút hôm nay."), nguoc=True),
 D3('vp', HUY, (DIEP, 'noi', 'worried'), 'CHI TIẾT 2 · HỘP BÁNH THIẾC', ('CHI TIẾT 2: TIỀN LẺ', 'CHO ÍT NHẤT 3 NGÀY'),
    ("Chi tiết hai, cái hộp thiếc dưới gầm sạp. Chị Diệp để tiền lẻ thối cho khách trong đó, hôm em hỏi có một triệu hai trăm nghìn đồng. "
     "Giữa tháng Mười Hai, cơ quan ứng phó khẩn cấp của New Zealand khuyên mỗi nhà chuẩn bị tự xoay xở ít nhất ba ngày, trong đó có ít tiền mặt mệnh giá nhỏ.")),
 dict(k='bars', anh=CHO, cap=('BA NGÀY CHỢ NHÀ CHỊ DIỆP', 'HỘP THIẾC ĐÃ ĐỦ'), cols=CC, moc=True,
      top='NGHÌN ĐỒNG · VÍ DỤ NHÀ CHỊ DIỆP',
      bars=[('Chi 1 ngày', 300, X_, '300 NGHÌN'), ('Chi 3 ngày', 900, V_, '900 NGHÌN'), ('Trong hộp thiếc', 1200, G_, '1,2 TRIỆU')],
      say=("Nhà chị ăn uống, xăng xe, thuốc men hết khoảng ba trăm nghìn đồng một ngày. Ba ngày là chín trăm nghìn. Hộp thiếc đã đủ. "
           "Nghĩa là thứ nhà mình cần chỉ là vài ngày đi chợ, không phải cả cuốn sổ tiết kiệm. Giữ nhiều tiền mặt ở nhà vừa không có lãi, vừa dễ mất.")),
 D3('vp', HUY, (DIEP, 'dienthoai', 'worried'), 'CHI TIẾT 3 · MÀN HÌNH ĐIỆN THOẠI', ('CHI TIẾT 3: MỘT LỐI DUY NHẤT', 'KẸT LÀ KẸT HẾT'),
    ("Chi tiết ba, màn hình điện thoại của chị Diệp. Trên đó chỉ có đúng một ứng dụng ngân hàng. Tiền khách trả, tiền nhập hàng, tiền nhà, đều đi một lối. "
     "Hồi Nhật Bản bị kẹt, hệ thống ấy nối hơn một nghìn tổ chức, mà chỗ bị lỗi là hơn mười ngân hàng."), nguoc=True),
 D3('vp', HUY, (TU, 'noi', 'smile'), 'CHI TIẾT 3 · MÀN HÌNH ĐIỆN THOẠI', ('NGƯỜI CÓ LỐI THỨ HAI', 'VẪN CÒN CÁCH XOAY'),
    ("Ai chỉ có tiền ở những nơi đó thì phải chờ. Ai còn một ít ở nơi khác thì vẫn có đường xoay. "
     "Một nơi dùng chính, một nơi khác để sẵn vài triệu, là khác hẳn rồi.")),
 D3('vp', HUY, (DIEP, 'noi', 'relief'), 'TRẢ LỜI CHỊ DIỆP', ('LỆNH CỦA CAMPUCHIA', 'KHÔNG CHẠM CUỐN SỔ CỦA CHỊ'),
    ("Em trả lời thẳng chị Diệp. Lệnh của Campuchia không chạm tới cuốn sổ của chị. Cái chị bị ảnh hưởng thật là tiền hàng của anh Dara về chậm vài hôm. "
     "Còn chuyện ngày mai có gì thay đổi thì em không đoán, chị xem thông báo chính thức."), nguoc=True),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường và phép thử', anh=SGN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ CHỊ DIỆP'), cols=CC, moc=True,
      cards=[('ĐỂ NGUYÊN NHƯ CŨ', 'Không tốn công, không tốn phí', 'Kẹt thì phải hỏi vay'), ('THÊM 1 LỐI THỨ HAI', 'Một ngân hàng khác, ít tiền', 'Phải nhớ thêm một mật khẩu'), ('ĐỦ TIỀN LẺ 3 NGÀY', 'Tính theo tiền chợ nhà mình', 'Ít thôi, vì không có lãi')],
      say=("Có ba con đường, em không chọn thay chị. Một, để nguyên như cũ, khỏi mất công, nhưng lỡ kẹt thì phải hỏi vay. "
           "Hai, thêm một lối thứ hai ở ngân hàng khác, đổi lại phải nhớ thêm một mật khẩu. "
           "Ba, giữ tiền lẻ vừa đủ ba ngày chợ.")),
 dict(k='chat', cap=('ANH DARA NHẮN LẠI', 'TIỀN HÀNG ĐÃ CÓ'), cols=CC, moc=True, chat=dict(ten='Anh Dara', tv='Đang hoạt động', gio='18:40', mau=G_, msgs=[
        ('Anh Dara', 'Ngân hàng mở chuyển lại rồi, khách trả đủ, chia 3 lần'), ('Anh Dara', 'Mai tôi sang chợ lấy hàng, thanh toán luôn'), ('me', 'Ừ, tôi để phần xoài ngon cho anh')]),
      say=("Tối thứ Ba, anh Dara nhắn: ngân hàng của khách mở chuyển lại rồi, khách đã trả đủ, chia ba lần. Mai anh sang chợ lấy hàng và thanh toán luôn. ")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=CHO2, cap=('PHÉP THỬ 5 PHÚT', 'GIẢ SỬ APP NGHỈ 3 NGÀY'), cols=CC, moc=True,
      items=[('A. Có tiền lẻ, có lối thứ hai', G_), ('B. Mới có một trong hai', V_), ('C. Chưa có cái nào', R_)],
      say=("Phép thử cho nhà mình. Lấy tờ giấy, giả sử ứng dụng chính nghỉ ba ngày. Cộng tiền chợ, tiền xăng, tiền thuốc của ba ngày, rồi mở ví ra đếm. "
           "A, đủ tiền lẻ và có lối thứ hai: yên tâm. B, mới có một trong hai: tuần này bổ sung. C, chưa có cái nào: bắt đầu từ tiền lẻ, dễ nhất.")),
 dict(k='checklist', anh=SG, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRONG THÁNG 1'), cols=CC, moc=True,
      items=[('8/1: Campuchia gỡ hay kéo dài', V_), ('Thông báo ngân hàng của mình', V_), ('Tin nhắn có đường dẫn: bỏ qua', V_)],
      say=("Ba điều nên theo dõi. Một, tới mùng tám tháng Một, Campuchia gỡ mức trần hay kéo dài. "
           "Hai, thông báo trên trang chính thức của ngân hàng anh chị đang dùng. "
           "Ba, tin nhắn có đường dẫn. Ngân hàng không được gửi đường dẫn qua tin nhắn, trừ khi anh chị yêu cầu, nên thấy là bỏ qua.")),
 D3('pk', (DIEP, 'noi', 'smile'), (TU, 'noi', 'smile'), 'KẾT · THỨ TƯ 30/12 · NHÀ CHỊ DIỆP', ('CUỐN SỔ', 'NẰM LẠI TRONG TỦ'),
    ("Tối thứ Tư, chị Diệp cất cuốn sổ lại vào tủ. Trên nắp hộp thiếc, chị dán mẩu giấy: ba ngày chợ, xài rồi nhớ bù. "
     "Còn Tú ghi số đường dây nóng của ngân hàng lên tờ lịch."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'NHÀ ANH CHỊ Ở NHÓM NÀO'), cols=CC,
      say=("Nếu ứng dụng nghỉ ba ngày, nhà anh chị đang ở nhóm nào? A, đủ tiền lẻ và có lối thứ hai. B, mới có một. Hay C, chưa có gì? "
           "Và nếu là B, anh chị còn thiếu cái nào?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Campuchia Siết 500 Đô Mỗi Lần Chuyển: Tiền Mình Có Sao?'
MT = ("Campuchia giới hạn mỗi lần chuyển tiền khác ngân hàng và quét mã QR ở mức 2 triệu riel, khoảng 500 USD, từ 25/12/2026 đến 8/1/2027. Tiền trong tài khoản của mình có sao không, và nếu một ngày ứng dụng ngân hàng không chuyển được thì nhà mình xoay thế nào? "
      "Chị Diệp bán trái cây ở chợ biên giới Tịnh Biên, An Giang, có bạn hàng ở Phnom Penh đang khất tiền hàng. Ba chi tiết và một phép thử 5 phút cho nhà mình. "
      "Số tiền trong sổ và chi tiêu của chị Diệp là ví dụ giả định.\n\n"
      "Phân biệt nguồn: thông báo ngày 23/12 của Ngân hàng Quốc gia Campuchia nói đây là biện pháp phòng ngừa, không đồng nghĩa các tổ chức đang bị tấn công. Thống đốc viết ngày 24/12 rằng kẻ gian đã vào được hệ thống của vài ngân hàng bên đó; chưa công bố tên ngân hàng và số tiền. "
      "Tính tới 26/12/2026, em chưa tìm thấy thông báo nào của cơ quan Việt Nam về mức trần tương tự.\n\n"
      "Cảnh giác mạo danh: không đọc mã OTP cho bất kỳ ai, không bấm đường dẫn lạ báo khóa ứng dụng.\n\n"
      "Nguồn số liệu:\n"
      "• Tiền Phong 25/12/2026, Tuổi Trẻ 25/12/2026, The Phnom Penh Post: thông báo 23/12 của Ngân hàng Quốc gia Campuchia\n"
      "• The Phnom Penh Post 24/12/2026: Thống đốc Ngân hàng Quốc gia Campuchia viết trên mạng xã hội ngày 24/12\n"
      "• The Nation 19/12/2026, An ninh Thủ đô: Malaysia, mức 10.000 ringgit mỗi giao dịch, phát biểu của Bộ trưởng Truyền thông ngày 20/12\n"
      "• Hiệp hội Ngân hàng Việt Nam 23/12/2026: họp báo Ngân hàng Nhà nước, 30,31 tỷ giao dịch không tiền mặt trong 11 tháng 2026\n"
      "• LuatVietnam: Văn bản hợp nhất 25/VBHN-NHNN năm 2026 (Thông tư 50/2024 và Thông tư 77/2025) về dịch vụ ngân hàng trực tuyến\n"
      "• Nhật Bản: The Yomiuri Shimbun qua Asia News Network 13/10/2023; Xinhua qua The Star 12/10/2023\n"
      "• Em tự tính: 500 USD khoảng 13 triệu đồng (26.120 đồng/USD, ngày 22/12/2026); 30,31 tỷ giao dịch chia 334 ngày, gần 91 triệu mỗi ngày\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286\n\n"
      "Nguồn phần ghép chi tiết (nên xem hết phim rồi đọc):\n"
      "• Báo Đầu tư, VietnamPlus: Thông tư 05/2026/TT-NHNN về bảo hiểm tiền gửi (hiệu lực 13/7/2026)\n"
      "• Tuổi Trẻ 16/12/2026: khuyến cáo của New Zealand và Canada cho hộ gia đình")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-01', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Trước khi đăng 1/1 kiểm lại: Campuchia có gỡ sớm, đổi mức 500 USD hay gia hạn sau 8/1 không; Việt Nam (NHNN, NAPAS) đã có thông báo mức trần/cảnh báo tương tự chưa (cảnh chat nhóm chợ nói "tính tới 26/12 chưa thấy").',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['chuyển tiền tối đa', 'Campuchia giới hạn chuyển tiền', 'hạn mức chuyển khoản', 'chuyển khoản liên ngân hàng', 'lỗi app ngân hàng', 'quét mã QR Campuchia', 'tấn công mạng ngân hàng', 'bảo hiểm tiền gửi', 'chứng khoán Huy Nguyễn'],
    bia_hook=['CHỈ 2 TUẦN', 'HAY LÂU HƠN?'], badge='CAMPUCHIA TỪ 25/12', bia_anh=SGN,
    bia_hook_b=['500 ĐÔ MỖI LẦN', 'TIỀN MÌNH SAO?'], badge_b='CAMPUCHIA ĐẾN 8/1',
    bia_hook_c=['APP NGÂN HÀNG', 'LỠ BỊ KẸT?'], badge_c='CHUYỆN TỪ CAMPUCHIA',
    reel_hook='CAMPUCHIA SIẾT 500 ĐÔ MỖI LẦN|TIỀN MÌNH CÓ SAO???',
    fb_post=("Từ 25/12 tới 8/1, Campuchia giới hạn mỗi lần chuyển tiền khác ngân hàng và quét mã QR ở mức khoảng 500 USD.\n"
             "👉 Tiền trong tài khoản, trong sổ tiết kiệm của mình có sao không?\n👉 Nếu ứng dụng ngân hàng không chuyển được, nhà mình xoay thế nào?\n"
             "Chuyện chị Diệp bán trái cây ở chợ biên giới và một phép thử 5 phút.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: CAMPUCHIA SIẾT CHUYỂN TIỀN 500 ĐÔ (NV1 26/12/2026). %d cảnh 3D.\n" % n3 +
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
