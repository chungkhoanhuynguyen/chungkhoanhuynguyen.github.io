# -*- coding: utf-8 -*-
# NV1 27/12/2026 – VIDEO DÀI kênh chính "Nợ thuế và tạm hoãn xuất cảnh" (KEY CH0201XC, lô 20261227_0104, đăng thứ Bảy 2/1/2027 17:00)
# LỜI GIẢI 3 CHI TIẾT (KHÔNG được lộ trước chương ghép):
#  1. Cái tên đầu dòng nợ = nợ đứng tên CÔNG TY đã có thông báo không ở địa chỉ -> so với mốc 500 triệu, không phải 50 triệu của hộ/cá nhân.
#  2. Hai cột tiền = chỉ cột NỢ GỐC (62 triệu) đem so mốc; cột kia là tiền chậm nộp 0,03%/ngày.
#  3. Ngày khoanh đỏ 30/6/2028 = hạn cuối của chính sách: tạm ngưng chứ không xóa nợ; cũng là hạn nộp đủ nợ gốc + hồ sơ để được xóa tiền chậm nộp.
# Nguồn (mở trang gốc 27/12/2026):
#  - TOÀN VĂN NQ 51/2026/NQ-CP (CafeF 26/12/2026, dẫn Báo Chính phủ): ký và hiệu lực 25/12/2026, tới hết 30/6/2028. Điều 6: người đứng tên thuộc diện đã có thông báo "không hoạt động tại địa chỉ đã đăng ký",
#    nợ gốc dưới 50tr (cá nhân, hộ KD) / dưới 500tr (DN, HTX) -> tạm ngưng, hủy thông báo đã ban hành. Điều 1.2b loại trừ trốn thuế, gian lận thuế. Điều 5 bị giả mạo + đã tố giác công an (3 ngày làm việc).
#    Điều 7.8: kiều bào 180 ngày. Điều 3: phạt hồ sơ theo tỷ lệ 30% (tới 30/6/2027), 50% (tới 31/12/2027), 70% (tới 30/6/2028); hộ kê khai 15%.
#  - VnEconomy 26/12/2026 07:36: NQ 51 ký 25/12/2026, nhóm được tạm ngưng.
#  - Thời báo Tài chính VN 26/12/2026 17:27: trên 450.000 thông báo đã ban hành; gần 60.000 đã gỡ trước NQ; khoảng 400.000 còn hiệu lực; tới sáng 26/12 gỡ gần 200.000, gần 100.000 đang rà tiếp. Cùng báo 26/12 14:16: hệ thống tự rà, không phải làm đơn.
#  - Tiền Phong 3/7/2026 + Thư viện Pháp luật 3/7/2026: NĐ 252/2026/NĐ-CP (hiệu lực 1/7/2026, thay NĐ 49/2025, 126/2020...): 50tr (cá nhân, chủ hộ KD) / 500tr (DN, HTX), quá hạn từ 120 ngày.
#  - VOV 9/8/2026 (công văn 5622 Cục Thuế): không ở địa chỉ đăng ký -> 120 ngày không khôi phục/chấm dứt MST thì bị tạm hoãn "bất kể có đang nợ thuế hay không" (TRƯỚC NQ 51).
#  - Thương hiệu & Công luận 5/12/2026: báo trước 30 ngày; tra ở hai mục trên Cổng ngành Thuế hoặc eTax Mobile; hủy khoảng 3–5 phút.
#  - Pháp luật VN (doanhnhan.baophapluat.vn) 9/12/2026: người chỉ biết khi ra sân bay phần lớn liên quan DN không ở địa chỉ, số điện thoại/email cũ. Thị trường Tài chính Tiền tệ 10/12/2026: đường dây nóng 24/7.
#  - NQ 63/2026/QH16: VCCI 23/11/2026; Luật sư VN 6/12/2026; TBTC 24/11/2026 (đại diện Cục Thuế nói nợ gốc gồm cả tiền phạt; Công Lý giải thích NQ 51 nói KHÔNG gồm phạt -> hai nguồn vênh, chưa đọc được khoản 3 Điều 2 NQ 63, nên phim KHÔNG nói nợ gốc có gồm phạt hay không). Xóa môn bài (1.250 + 438 = 1.688 tỷ đã hạch toán); xóa tiền chậm nộp nếu nộp đủ nợ gốc, tiền phạt + hồ sơ, chậm nhất 30/6/2028; loại trừ có hoạt động KD trong thời gian đó.
#  - Thư viện Pháp luật 24/6/2026 (Luật Quản lý thuế 2025, khoản 2 Điều 16): chậm nộp 0,03%/ngày tính trên số tiền thuế chậm nộp. MISA 13/6/2026, MoMo 24/12/2026: cùng mức, cách đếm ngày.
#  - Lần trước: Tuổi Trẻ 1/3/2025, NĐ 49/2025 hiệu lực 28/2/2025. Giả danh: Tạp chí Kinh tế Tài chính (chuyên trang Thuế – Hải quan) 10/12/2026.
#  - Dân trí 26/12/2026 10:52: gần 200.000 đã gỡ tới sáng 26/12; dự kiến trong ngày thêm khoảng 100.000; khoảng 400.000 đang bị áp dụng trước đó.
#  - Tỷ lệ phạt 30/50/70% (Điều 3 NQ 51): không đưa vào phim vì câu chữ 'hành vi vi phạm kể từ ngày...' chưa rõ có áp cho vi phạm cũ; chỉ nói theo Cục Thuế (TBTC 26/12 14:16) làm sớm giảm nhiều hơn.
# Em tự tính (python): VÍ DỤ thuế gốc 62.000.000, hạn nộp 31/1/2023; 0,03% = 18.600 đ/ngày; 1/2/2023 -> 26/12/2026 = 1.425 ngày = 26.505.000; tổng 88.505.000.
#   27/12/2026 -> 30/6/2028 = 552 ngày = 10.267.200. Nợ 10 triệu: 3.000 đ/ngày, 365 ngày = 1.095.000 (10,95%/năm). Giả định 0,03% suốt kỳ, chưa có tiền phạt hồ sơ.
# Anh Toàn, chị Diệp, anh Lâm và mọi số của công ty cũ là ví dụ giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261227_0104'
KEY = 'CH0201XC'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
SG = 'File:Saigon at Blue Hour.jpg'
BKK = 'File:Bangkok_-_City_skyline_at_sunset.JPG'
XE = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
XE2 = 'File:Lascar Ho Chi Minh City - The capital of motorbikes (4607953274).jpg'
TD = 'File:Thu Duc skyline at night 07-11-2024.jpg'
HC = 'File:Ho Chi Minh City skyline at night 12-10-2024 1.jpg'
PHO = 'File:Old Quarter street scene, Hanoi (9) (38441045676).jpg'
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

TOAN = 'hung'; DIEP = 'linh'; LAM = 'cuong'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('SẮP ĐI DU LỊCH TẾT', 'MỞ RA THẤY DÒNG NỢ THUẾ'), cols=CR, noti=dict(gio='19:30', ngay='Thứ Bảy 26/12', items=[
        ('Tin nhắn', 'Chị Diệp', 'Em giữ hai chỗ đi Thái sau Tết rồi nhé', G_),
        ('Ứng dụng thuế', 'Hồ sơ thuế anh Toàn tra (ví dụ)', 'Còn nợ 88.505.000 đồng. Không ở địa chỉ đăng ký. Tạm hoãn xuất cảnh, tháng 11', R_)]),
      say=("Nhà anh chị có ai từng đứng tên một công ty đã nghỉ, mà Tết này tính đi nước ngoài không? "
           "Tối thứ Bảy, anh Toàn, chủ tiệm đồ gỗ ở Đồng Nai, mở ứng dụng thuế. Trên màn hình là khoản nợ hơn tám mươi tám triệu đồng, kèm một thông báo tạm hoãn xuất cảnh.")),
 dict(k='bignum', short=True, anh=BKK, cap=('HAI CHỖ ĐI THÁI SAU TẾT', 'CÓ ĐI ĐƯỢC KHÔNG?'), cols=CR,
      value=88505000, fmt='{:,.0f}', unit=' ĐỒNG', top='SỐ NỢ TRÊN MÀN HÌNH CỦA ANH TOÀN', sub='Ví dụ giả định, tính tới 26/12/2026', col=R_,
      say=("Anh nghĩ ngay: phải gom đủ tám mươi tám triệu, nếu không thì mất chuyến đi. "
           "Nhưng đọc kỹ từng dòng, câu trả lời đổi hẳn. Cuối phim có phép thử năm phút, để anh chị tự tra cho nhà mình.")),
 D3('pk', (DIEP, 'noi', 'smile'), (TOAN, 'dienthoai', 'worried'), 'TỐI THỨ BẢY 26/12 · NHÀ ANH TOÀN, ĐỒNG NAI', ('"CÔNG TY NGHỈ LÂU RỒI', 'SAO GIỜ CÒN NỢ?"'),
    ("Chị Diệp, vợ anh, vừa giữ hai chỗ đi Thái Lan. Chị hỏi: công ty ấy nghỉ lâu rồi, sao giờ còn nợ? "
     "Anh Toàn kể, năm hai nghìn không trăm hai mươi ba hết đơn hàng, anh trả mặt bằng, về mở tiệm nhỏ. Giấy tờ đóng công ty thì anh chưa làm. Cơ quan thuế đã ra thông báo công ty không còn ở địa chỉ đăng ký.")),
 dict(k='checklist', anh=TD, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Cái tên ở đầu dòng nợ', V_), ('2. Hai cột tiền trên màn hình', V_), ('3. Một ngày chị Diệp khoanh đỏ', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, cái tên ở đầu dòng nợ. "
           "Hai, hai cột tiền trên màn hình. Ba, một ngày mà chị Diệp khoanh đỏ trên tờ giấy in.")),
 dict(k='giay', ch='Chương 1 – Nợ thuế bao nhiêu thì bị tạm hoãn xuất cảnh?', cap=('ĐANG ÁP DỤNG TỪ 1/7/2026', 'NGHỊ ĐỊNH 252/2026/NĐ-CP'), cols=CC, moc=True, giay=dict(
        tieu_de='NGƯỜI ĐANG KINH DOANH: MỐC TIỀN', so='NĐ 252/2026, thay NĐ 49/2025 · Tiền Phong, Thư viện Pháp luật 3/7/2026', dau='TIN THẬT', dieu=[
        ('Cá nhân, chủ hộ kinh doanh', 'NỢ TỪ 50 TRIỆU'), ('Người đại diện công ty', 'CÔNG TY NỢ TỪ 500 TRIỆU')]),
      say=("Tạm hoãn xuất cảnh là chưa được ra nước ngoài, cho tới khi xử lý xong việc thuế. "
           "Với người đang kinh doanh, có hai mốc tiền: chủ hộ nợ từ năm mươi triệu, hoặc công ty nợ từ năm trăm triệu đồng.")),
 dict(k='giay', cap=('CHẠM MỐC TIỀN CHƯA ĐỦ', 'CÒN HAI ĐIỀU KIỆN NỮA'), cols=CC, moc=True, giay=dict(
        tieu_de='NGƯỜI ĐANG KINH DOANH: ĐIỀU KIỆN KÈM THEO', so='NĐ 252/2026 · Thư viện Pháp luật 3/7/2026', dau='TIN THẬT', dieu=[
        ('Nợ đã quá hạn', 'TỪ 120 NGÀY'), ('Tình trạng', 'ĐANG BỊ CƯỠNG CHẾ THUẾ')]),
      say=("Chạm mốc tiền thôi thì chưa đủ. Khoản nợ còn phải quá hạn từ một trăm hai mươi ngày, và đang bị cưỡng chế thuế, tức là bị buộc phải nộp. "
           "Đủ cả, người đứng tên mới thuộc diện này.")),
 dict(k='giay', cap=('KHÔNG CÒN Ở ĐỊA CHỈ ĐĂNG KÝ', 'QUY ĐỊNH TRƯỚC 25/12/2026'), cols=CR, moc=True, giay=dict(
        tieu_de='NHÓM KHÔNG Ở ĐỊA CHỈ ĐÃ ĐĂNG KÝ', so='Hướng dẫn của Cục Thuế · VOV 9/8/2026', dau='TRƯỚC 25/12', dieu=[
        ('Cơ quan thuế ra thông báo', 'KHÔNG Ở ĐỊA CHỈ'), ('Sau 120 ngày không làm thủ tục', 'BỊ TẠM HOÃN'), ('Có nợ thuế hay không', 'ĐỀU BỊ XÉT')]),
      say=("Nhưng có một nhóm khác: công ty, hộ kinh doanh không còn ở địa chỉ đăng ký. "
           "Trước ngày hai mươi lăm tháng Mười Hai, nhóm này có một trăm hai mươi ngày để xin mở lại, hoặc xin đóng mã số thuế. Quá hạn mà không làm, người đứng tên bị tạm hoãn, bất kể có nợ hay không.")),
 dict(k='text', anh=XE, cap=('NHIỀU NGƯỜI CHỈ BIẾT', 'KHI ĐÃ RA SÂN BAY'), cols=CR,
      say=("Vì thế có người ra tới sân bay mới biết. "
           "Theo cơ quan thuế, phần lớn là người đứng tên công ty đã rời địa chỉ, số điện thoại và thư điện tử đều đã cũ, nên không nhận được thông báo.")),
 dict(k='noti', cap=('NGHỊ QUYẾT 51/2026/NQ-CP', 'HIỆU LỰC TỪ 25/12/2026'), cols=CC, moc=True, noti=dict(gio='20:10', ngay='Thứ Bảy 26/12', items=[
        ('Tin tức', 'Tóm tắt theo VnEconomy · 26/12/2026', 'Chính phủ ký Nghị quyết 51 ngày 25/12, gỡ khó về tạm hoãn xuất cảnh cho một số nhóm', G_),
        ('Tin tức', 'Tóm tắt theo Dân trí · 26/12/2026', 'Tới sáng 26/12 đã gỡ gần 200.000 trường hợp, dự kiến gỡ tiếp khoảng 100.000', V_)]),
      say=("Ngày hai mươi lăm tháng Mười Hai, Chính phủ ký Nghị quyết năm mươi mốt, có hiệu lực ngay. "
           "Tính tới sáng hai mươi sáu tháng Mười Hai, máy của ngành thuế đã gỡ cho gần hai trăm nghìn trường hợp, và dự kiến gỡ tiếp khoảng một trăm nghìn.")),
 dict(k='bars', anh=HC, cap=('KHOẢNG 400 NGHÌN THÔNG BÁO', 'CÒN HIỆU LỰC TRƯỚC NGHỊ QUYẾT'), cols=CC, moc=True,
      top='NGHÌN TRƯỜNG HỢP · CỤC THUẾ, SỐ TỚI SÁNG 26/12/2026 (DÂN TRÍ)',
      bars=[('Còn hiệu lực', 400, R_, 'KHOẢNG 400 NGHÌN'), ('Đã gỡ', 200, G_, 'GẦN 200 NGHÌN, SÁNG 26/12'), ('Dự kiến gỡ tiếp', 100, V_, 'KHOẢNG 100 NGHÌN')],
      say=("Trước đó còn khoảng bốn trăm nghìn thông báo có hiệu lực. Nghĩa là gì với nhà anh chị? "
           "Phần còn lại chưa có trong hai con số vừa rồi, nên nhà mình phải tự tra. Ai được, ai chưa, em để ở chương ghép chi tiết.")),
 dict(k='giay', ch='Chương 2 – Màn hình của anh Toàn', cap=('DÒNG NỢ ANH TOÀN CHỤP LẠI', '20 GIỜ 30, THỨ BẢY 26/12'), cols=CR, moc=True, giay=dict(
        tieu_de='TRA CỨU NGHĨA VỤ THUẾ (VÍ DỤ GIẢ ĐỊNH)', so='Ảnh chụp màn hình · 26/12/2026', dau='VÍ DỤ', dieu=[
        ('Tên trên dòng nợ', 'CÔNG TY GỖ CŨ'), ('Cột thứ nhất', '62.000.000 Đ'), ('Cột thứ hai', '26.505.000 Đ'), ('Cộng', '88.505.000 Đ')]),
      say=("Đây là màn hình của anh Toàn, em giả định. Trên cùng là tên công ty gỗ cũ. "
           "Bên dưới có hai cột: một cột sáu mươi hai triệu, một cột hơn hai mươi sáu triệu. Anh chỉ nhìn con số cộng ở cuối.")),
 D3('cf', (TOAN, 'noi', 'worried'), (LAM, 'noi', 'smile'), 'SÁNG CHỦ NHẬT 27/12 · QUÁN CÀ PHÊ GẦN TIỆM', ('"TÁM MƯƠI TÁM TRIỆU', 'LÀ TIỀN GỖ CẢ MÙA TẾT"'),
    ("Sáng Chủ nhật, anh Toàn ngồi cà phê với anh Lâm, thợ mộc làm chung từ hồi còn công ty. "
     "Anh Toàn thở dài: tám mươi tám triệu là tiền gỗ của cả mùa Tết. ")),
 D3('cf', (TOAN, 'dienthoai', 'worried'), (LAM, 'noi', 'smile'), 'SÁNG CHỦ NHẬT 27/12 · QUÁN CÀ PHÊ GẦN TIỆM', ('"ĐỂ TRA CHO KỸ ĐÃ', 'ĐỪNG VỘI GOM TIỀN"'),
    ("Anh Lâm cầm điện thoại, xem một lúc rồi chỉ nói: để tra cho kỹ đã, đừng vội gom tiền. "
     "Vừa lúc đó, một số lạ nhắn tin tới, xưng là cán bộ thuế."), nguoc=True),
 dict(k='chat', cap=('TIN NHẮN TỪ SỐ LẠ', '9 GIỜ 15, CHỦ NHẬT 27/12'), cols=CR, moc=True, chat=dict(ten='Số lạ', tv='Vừa truy cập', gio='9:15', mau=R_, msgs=[
        ('Số lạ', 'Tôi là cán bộ thuế, anh đang bị tạm hoãn xuất cảnh'),
        ('Số lạ', 'Cài ứng dụng theo link này, chuyển phí để gỡ ngay'),
        ('me', 'Tôi sẽ gọi thẳng cơ quan thuế')]),
      say=("Người này gửi một đường link, bảo cài ứng dụng rồi chuyển phí để gỡ lệnh ngay trong ngày. "
           "Ngành thuế đã cảnh báo kiểu giả danh này: đừng bấm link lạ, đừng đọc mã xác thực cho ai, cần thì gọi số công khai của cơ quan thuế. Anh Toàn chặn số đó.")),
 D3('nh', (TOAN, 'noi', 'worried'), (DIEP, 'noi', 'worried'), 'SÁNG THỨ HAI 28/12 · QUẦY GIAO DỊCH', ('"RÚT SỔ TIẾT KIỆM', 'CHƯA TỚI HẠN À ANH?"'),
    ("Sáng thứ Hai, anh Toàn ra quầy, định rút cuốn sổ tiết kiệm chín mươi triệu chưa tới hạn. "
     "Nhân viên nhắc: rút trước hạn thì gần như mất hết phần lãi. Chị Diệp chạy tới, tay cầm mấy tờ giấy vừa in."), nv=True),
 D3('nh', (TOAN, 'dienthoai', 'worried'), (DIEP, 'chitay', 'smile'), 'SÁNG THỨ HAI 28/12 · QUẦY GIAO DỊCH', ('"KHOAN RÚT ĐÃ', 'EM KHOANH NGÀY NÀY RỒI"'),
    ("Chị in cả bản Nghị quyết, khoanh đỏ một ngày ở trang cuối. Chị bảo: khoan rút đã, đi hỏi cho rõ. "
     "Anh Toàn gấp cuốn sổ lại."), nguoc=True, nv=True),
 dict(k='giay', cap=('TỜ GIẤY CHỊ DIỆP IN', 'KHOANH ĐỎ Ở TRANG CUỐI'), cols=CC, moc=True, giay=dict(
        tieu_de='BẢN IN CỦA CHỊ DIỆP', so='Nghị quyết 51/2026/NQ-CP · in sáng 28/12', dau='KHOANH ĐỎ', dieu=[
        ('Ngày được khoanh', '30/6/2028'), ('Chị ghi bên lề', 'HỎI ANH HUY')]),
      say=("Ngày được khoanh là ba mươi tháng Sáu năm hai nghìn không trăm hai mươi tám. "
           "Bên lề, chị ghi vỏn vẹn ba chữ: hỏi anh Huy.")),
 dict(k='giay', ch='Chương 3 – Lần trước: tháng Hai năm 2025', cap=('LẦN TRƯỚC: 28/2/2025', 'NGHỊ ĐỊNH 49/2025/NĐ-CP'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · MỐC TIỀN TẠM HOÃN XUẤT CẢNH', so='NĐ 49/2025, nay đã bị thay · Tuổi Trẻ 1/3/2025', dau='LẦN TRƯỚC', dieu=[
        ('Cá nhân, chủ hộ kinh doanh', 'TỪ 50 TRIỆU'), ('Người đại diện công ty', 'TỪ 500 TRIỆU'), ('Quá hạn', 'TRÊN 120 NGÀY'), ('Không còn ở địa chỉ', 'CÓ NỢ QUÁ HẠN LÀ XÉT')]),
      say=("Chuyện này từng có một lần đổi luật. Cuối tháng Hai năm hai nghìn không trăm hai mươi lăm, Nghị định bốn mươi chín đưa ra mốc năm mươi triệu và năm trăm triệu đồng. "
           "Riêng người đứng tên nơi đã rời địa chỉ, có nợ quá hạn là đã bị xét, dù nợ ít.")),
 dict(k='text', anh=PHO, cap=('NĐ 49 ĐÃ BỊ THAY', 'BỞI NĐ 252 TỪ 1/7/2026'), cols=CC,
      say=("Nghị định ấy nay đã bị thay bằng Nghị định hai trăm năm mươi hai. "
           "Nên bài viết cũ trên mạng, anh chị nhớ xem ngày đăng trước khi tin.")),
 dict(k='checklist', anh=SG, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: báo trước 30 ngày', V_), ('Giống: báo qua tài khoản thuế', V_), ('Khác: máy tự rà để gỡ', G_), ('Khác: kiều bào có 180 ngày', G_)],
      say=("Hai điểm giống: cơ quan thuế đều báo trước ba mươi ngày, và báo qua tài khoản thuế điện tử. "
           "Hai điểm khác: lần này máy tự rà để gỡ, người dân không phải làm đơn. Và người Việt định cư ở nước ngoài có một trăm tám mươi ngày để rà lại việc thuế.")),
 D3('pk', (DIEP, 'noi', 'worried'), (TOAN, 'noi', 'worried'), 'TRƯA THỨ HAI 28/12 · NHÀ ANH TOÀN', ('BA CÂU HỎI', 'TRÊN TỜ GIẤY IN'),
    ("Trưa đó, chị Diệp viết ba câu hỏi. Cái tên trên dòng nợ thì liên quan gì? "
     "Hai cột tiền thì liên quan gì? Và cái ngày khoanh đỏ thì liên quan gì tới chuyến đi?")),
 D3('vp', HUY, (TOAN, 'noi', 'worried'), 'CHIỀU THỨ HAI 28/12 · VĂN PHÒNG', ('"EM CÓ PHẢI TRẢ ĐỦ', '88 TRIỆU MỚI ĐƯỢC ĐI?"'),
    ("Chiều thứ Hai, hai vợ chồng ghé văn phòng em. Anh Toàn hỏi thẳng: có phải trả đủ tám mươi tám triệu mới được đi không? "
     "Em mở bản Nghị quyết, đặt cạnh ba chi tiết."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (TOAN, 'noi', 'worried'), 'CHI TIẾT 1 · CÁI TÊN Ở ĐẦU DÒNG NỢ', ('CHI TIẾT 1: NỢ CỦA CÔNG TY', 'SO VỚI MỐC 500 TRIỆU'),
    ("Chi tiết một, cái tên. Khoản nợ đứng tên công ty, chứ đâu phải tiệm gỗ của anh. "
     "Nghị quyết mới thêm mốc tiền cho nhóm đã rời địa chỉ: hộ kinh doanh dưới năm mươi triệu, công ty dưới năm trăm triệu đồng. Dưới mốc thì người đứng tên, và cả chủ thật sự, tạm thời không bị chặn xuất cảnh nữa. "
     "Vậy anh phải so với mốc năm trăm triệu."), nguoc=True),
 D3('vp', HUY, (DIEP, 'noi', 'worried'), 'CHI TIẾT 2 · HAI CỘT TIỀN', ('CHI TIẾT 2: CHỈ SO NỢ GỐC', '62 TRIỆU, KHÔNG PHẢI 88'),
    ("Chi tiết hai, hai cột tiền. Cột sáu mươi hai triệu là nợ gốc, tức tiền thuế còn thiếu. "
     "Cột hơn hai mươi sáu triệu là tiền chậm nộp, giống như tiền lãi trả muộn. "
     "Nghị quyết chỉ đem nợ gốc ra so. Sáu mươi hai triệu thì thấp hơn nhiều so với mốc năm trăm triệu.")),
 dict(k='giay', cap=('TIỀN CHẬM NỘP 0,03% MỖI NGÀY', 'NỢ 62 TRIỆU: 18.600 Đ/NGÀY'), cols=CR, moc=True, giay=dict(
        tieu_de='ĐỒNG HỒ TIỀN CHẬM NỘP (EM TỰ TÍNH)', so='Mức 0,03%/ngày: Luật Quản lý thuế 2025 · ví dụ hạn nộp 31/1/2023', dau='EM TÍNH', dieu=[
        ('62.000.000 x 0,03%', '18.600 Đ/NGÀY'), ('1/2/2023 tới 26/12/2026', '1.425 NGÀY'), ('Cộng dồn', '26.505.000 Đ'), ('Nợ 10 triệu, 365 ngày', '1.095.000 Đ')]),
      say=("Tiền chậm nộp tính thế nào? Mỗi ngày không phẩy không ba phần trăm, trên số thuế còn thiếu. "
           "Nợ sáu mươi hai triệu thì mỗi ngày thêm mười tám nghìn sáu trăm đồng, cỡ một ly cà phê. "
           "Nợ mười triệu, để đúng một năm là thêm gần một triệu một trăm nghìn đồng.")),
 D3('vp', HUY, (DIEP, 'noi', 'worried'), 'CHI TIẾT 3 · NGÀY KHOANH ĐỎ 30/6/2028', ('CHI TIẾT 3: TẠM NGƯNG', 'CHỨ CHƯA PHẢI XÓA NỢ'),
    ("Chi tiết ba, ngày khoanh đỏ. Chính sách này chỉ chạy tới hết ngày ba mươi tháng Sáu năm hai nghìn không trăm hai mươi tám. "
     "Nó tạm ngưng việc chặn xuất cảnh, còn món nợ vẫn nguyên, và tiền chậm nộp vẫn đếm từng ngày. "
     "Từ nay tới ngày đó, nếu cứ để yên, cột thứ hai của anh Toàn dày thêm hơn mười triệu đồng."), nguoc=True),
 dict(k='giay', cap=('ĐỦ GỐC, PHẠT, HỒ SƠ', 'CHẬM NHẤT 30/6/2028'), cols=CC, moc=True, giay=dict(
        tieu_de='NGHỊ QUYẾT 63/2026/QH16 CỦA QUỐC HỘI', so='VCCI 23/11/2026 · Luật sư Việt Nam 6/12/2026', dau='TIN THẬT', dieu=[
        ('Đã ngừng, rời địa chỉ', 'TÍNH TỚI 23/10/2026'), ('Nợ lệ phí môn bài', 'ĐƯỢC XÓA'), ('Tiền chậm nộp', 'XÉT XÓA KHI ĐỦ ĐIỀU KIỆN'), ('Trốn thuế, vẫn kinh doanh', 'KHÔNG ĐƯỢC XÓA')]),
      say=("Cùng ngày đó còn là hạn xét xóa tiền chậm nộp, theo Nghị quyết sáu mươi ba của Quốc hội. "
           "Nhóm được xét là công ty, hộ kinh doanh đã ngừng hoặc rời địa chỉ tính tới hai mươi ba tháng Mười năm hai nghìn không trăm hai mươi sáu. Họ phải nộp đủ nợ gốc, tiền phạt, và hồ sơ khôi phục hoặc đóng mã số thuế. "
           "Lệ phí môn bài, tức khoản phí kinh doanh đóng hằng năm trước đây, cũng được xóa. "
           "Còn người trốn thuế, hay nơi đã báo nghỉ mà vẫn kinh doanh, thì không được xóa tiền chậm nộp.")),
 D3('vp', HUY, (TOAN, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA ANH TOÀN', ('TẠM THỜI KHÔNG BỊ CHẶN', 'TRA LẠI TRƯỚC NGÀY BAY'),
    ("Vậy em trả lời thẳng: công ty đã có thông báo rời địa chỉ, nợ gốc dưới mốc, và không dính trốn thuế, thì anh Toàn tạm thời không bị chặn. Anh chưa cần gom đủ tám mươi tám triệu mới được đi. "
     "Thông báo cũ sẽ được máy rà và hủy. Nhưng anh phải tự tra lại, thấy thông báo hủy rồi hãy yên tâm ra sân bay. "
     "Còn khoản gốc sáu mươi hai triệu đã quá hạn, anh vẫn phải nộp, càng sớm càng đỡ tiền chậm nộp.")),
 dict(k='text', anh=XE2, cap=('AI VẪN CÓ THỂ BỊ TẠM HOÃN?', 'TỪ MỐC 50 VÀ 500 TRIỆU'), cols=CR,
      say=("Ai vẫn có thể bị chặn? Người đang kinh doanh mà nợ chạm mốc, quá hạn từ một trăm hai mươi ngày và đang bị cưỡng chế. "
           "Nơi đã rời địa chỉ mà nợ gốc chạm mốc trở lên. Và người bị xác định trốn thuế.")),
 dict(k='text', anh=SG, cap=('KHÔNG CHỈ NGƯỜI ĐỨNG TÊN', 'CHỦ THẬT SỰ CŨNG BỊ XÉT'), cols=CR,
      say=("Không chỉ người đứng tên, mà chủ thật sự của công ty, luật gọi là chủ sở hữu hưởng lợi, cũng có thể bị.")),
 dict(k='cards', ch='Chương 5 – Ba con đường cho người từng đứng tên', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO CÔNG TY CŨ CÒN NỢ'), cols=CC, moc=True,
      cards=[('XỬ LÝ DỨT ĐIỂM SỚM', 'Nộp gốc, đóng mã số thuế', 'Làm sớm, phạt hồ sơ nhẹ hơn'), ('CHƯA ĐỦ TIỀN: HỎI THUẾ', 'Nợ đã quá hạn, vẫn tính tiền', 'Không phải được khất nợ'), ('BỊ MƯỢN TÊN', 'Trình báo công an', 'Công an báo thuế 3 ngày')],
      say=("Có ba con đường, em không chọn thay. Một, xử lý dứt điểm: nộp nợ gốc, nộp hồ sơ còn thiếu, rồi đóng mã số thuế. Theo Cục Thuế, làm càng sớm thì tiền phạt trễ hồ sơ được giảm càng nhiều. "
           "Hai, nếu chưa đủ tiền, hỏi ngay cơ quan thuế cách nộp. Nợ đã quá hạn, tiền chậm nộp vẫn chạy. Ngày khoanh đỏ là hạn xét xóa tiền chậm nộp, chứ không phải được khất nợ. "
           "Ba, nếu bị người khác mượn tên lập công ty, thì trình báo công an. Công an báo cho cơ quan thuế trong ba ngày làm việc.")),
 dict(k='call', cap=('GỌI THUẾ CƠ SỞ', 'SÁNG THỨ BA 29/12'), cols=CC, moc=True, call=dict(ten='Thuế cơ sở', phu='Số công khai trên cổng thuế', mau=G_, loi=[
        'Công ty tôi còn nợ gốc bao nhiêu?', 'Còn thiếu hồ sơ của kỳ nào?', 'Đóng mã số thuế cần giấy gì?']),
      say=("Sáng thứ Ba, anh Toàn gọi cơ quan thuế quản lý công ty cũ, số lấy trên cổng thông tin ngành thuế. "
           "Anh hỏi đúng ba câu: còn nợ gốc bao nhiêu, thiếu hồ sơ kỳ nào, và đóng mã số thuế cần giấy gì.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=TD, cap=('PHÉP THỬ 5 PHÚT: TRA TRÊN', 'ETAX MOBILE, CỔNG NGÀNH THUẾ'), cols=CC, moc=True,
      items=[('A. Không còn dòng nợ nào', G_), ('B. Còn nợ, chưa có thông báo', V_), ('C. Đã có thông báo tạm hoãn', R_)],
      say=("Phép thử năm phút: mở ứng dụng eTax Mobile, hoặc cổng thông tin ngành thuế, tìm mục tra cứu tạm hoãn xuất cảnh. Tra cả tên mình lẫn công ty, hộ kinh doanh mình từng đứng tên. "
           "A, không còn dòng nợ nào: tra lại lần nữa trước ngày bay. B, còn nợ mà chưa có thông báo: xem tên, xem cột nợ gốc, xem hạn. "
           "C, đã có thông báo: gọi ngay cơ quan thuế quản lý, đừng đợi tới sân bay.")),
 dict(k='checklist', anh=HC, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY TỚI TẾT'), cols=CC, moc=True,
      items=[('Thông báo hủy tạm hoãn', V_), ('Số điện thoại đăng ký thuế', V_), ('Danh sách mã số thuế cũ', V_)],
      say=("Ba điều nên theo dõi. Một, thông báo hủy trong tài khoản thuế. Hai, số điện thoại đăng ký với cơ quan thuế có còn dùng. "
           "Ba, danh sách mã số thuế ngưng từ đủ mười năm liên tục trở lên và không còn nợ thuế. Đợt đầu công khai trước ngày ba mươi mốt tháng Một, để cơ quan thuế xét đóng.")),
 D3('pk', (DIEP, 'noi', 'relief'), (TOAN, 'dienthoai', 'smile'), 'KẾT · TỐI THỨ BA 29/12 · NHÀ ANH TOÀN', ('THÔNG BÁO HỦY ĐÃ VỀ', 'SỔ TIẾT KIỆM CÒN NGUYÊN'),
    ("Tối thứ Ba, tài khoản thuế của anh Toàn có thông báo hủy bỏ. Cuốn sổ tiết kiệm vẫn nằm trong ngăn kéo, bên cạnh là tờ giấy chị Diệp ghi: nộp nợ gốc sớm."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TRA TRƯỚC KHI ĐẶT VÉ'), cols=CC,
      say=("Tra xong, nhà anh chị đang ở đâu? A, không còn dòng nợ nào. B, còn nợ nhưng chưa có thông báo. "
           "Hay C, đã có thông báo tạm hoãn? Và trong nhà, còn ai từng đứng tên một công ty đã nghỉ mà quên chưa đóng không?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Nợ Thuế 50 Triệu Hay 500 Triệu Thì Bị Tạm Hoãn Xuất Cảnh?'
MT = ("Nợ thuế bao nhiêu thì bị tạm hoãn xuất cảnh, và Nghị quyết 51/2026/NQ-CP (hiệu lực 25/12/2026) vừa gỡ cho ai? "
      "Tới sáng 26/12/2026, ngành Thuế đã gỡ gần 200.000 trường hợp. "
      "Anh Toàn, chủ tiệm đồ gỗ ở Đồng Nai, từng đứng tên một công ty đã ngưng, cùng vợ là chị Diệp tính đi Thái Lan sau Tết thì thấy dòng nợ 88,5 triệu đồng. Ba chi tiết, một lần trước (2025) và một phép thử 5 phút để tự tra cho nhà mình. "
      "Số nợ của công ty anh Toàn là ví dụ giả định để minh hoạ cách tính.\n\n"
      "Tra cứu: ứng dụng eTax Mobile hoặc Cổng thông tin điện tử ngành Thuế. Không bấm link lạ, không đưa mã OTP, không chuyển tiền cho người tự xưng cán bộ thuế.\n\n"
      "Nguồn số liệu:\n"
      "• CafeF 26/12/2026 (dẫn Báo Chính phủ): toàn văn Nghị quyết 51/2026/NQ-CP; VnEconomy 26/12/2026\n"
      "• Dân trí 26/12/2026; Thời báo Tài chính Việt Nam 26/12/2026: số thông báo tạm hoãn xuất cảnh đã ban hành, đã gỡ; giải đáp của Cục Thuế\n"
      "• Tiền Phong 3/7/2026; Thư viện Pháp luật 3/7/2026: Nghị định 252/2026/NĐ-CP (từ 1/7/2026, thay Nghị định 49/2025/NĐ-CP)\n"
      "• VOV 9/8/2026: hướng dẫn của Cục Thuế với người nộp thuế không ở địa chỉ đăng ký (trước Nghị quyết 51)\n"
      "• Thương hiệu và Công luận 5/12/2026: cách tra cứu, báo trước 30 ngày; Pháp luật Việt Nam 9/12/2026: vì sao có người ra sân bay mới biết\n"
      "• VCCI 23/11/2026; Luật sư Việt Nam 6/12/2026; Thời báo Tài chính Việt Nam 24/11/2026: Nghị quyết 63/2026/QH16\n"
      "• Thư viện Pháp luật 24/6/2026: mức 0,03%/ngày theo Luật Quản lý thuế 2025\n"
      "• Lần trước – Tuổi Trẻ 1/3/2025: Nghị định 49/2025/NĐ-CP\n"
      "• Tạp chí Kinh tế Tài chính 10/12/2026: cảnh báo giả danh cơ quan thuế\n"
      "• Em tự tính: số thuế x 0,03% x số ngày, đếm từ ngày sau hạn nộp, giả định mức này suốt kỳ và chưa có tiền phạt hồ sơ. Trường hợp cụ thể cần cơ quan thuế quản lý xác nhận.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-02', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 2/1 17:00 đã đủ thì chuyển 3/1 17:00 (kiểm lại trước khi đăng: Cục Thuế có hướng dẫn mới về Nghị quyết 51 không; số đã gỡ có cập nhật không – cảnh đang ghi rõ "tới sáng 26/12")',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['nợ thuế tạm hoãn xuất cảnh', 'tạm hoãn xuất cảnh', 'nợ thuế bao nhiêu bị cấm xuất cảnh', 'Nghị quyết 51/2026/NQ-CP', 'Nghị định 252/2026', 'tra cứu tạm hoãn xuất cảnh', 'tiền chậm nộp thuế', 'eTax Mobile', 'đóng mã số thuế', 'chứng khoán Huy Nguyễn'],
    bia_hook=['CÔNG TY NGƯNG', 'TẾT BAY ĐƯỢC?'], badge='TẠM HOÃN XUẤT CẢNH', bia_anh=HCM,
    bia_hook_b=['50 HAY 500 TR', 'AI BỊ CHẶN???'], badge_b='NGHỊ QUYẾT 51/2026',
    bia_hook_c=['CÔNG TY CŨ', 'CÒN NỢ THUẾ?'], badge_c='TỰ TRA TRONG 5 PHÚT',
    reel_hook='CÔNG TY CŨ CÒN NỢ THUẾ|TẾT NÀY ĐI NƯỚC NGOÀI ĐƯỢC KHÔNG???',
    fb_post=("Nợ thuế 50 triệu hay 500 triệu thì bị tạm hoãn xuất cảnh? Nghị quyết 51/2026/NQ-CP có hiệu lực từ 25/12/2026, tới sáng 26/12 đã gỡ gần 200.000 trường hợp.\n"
             "👉 Anh Toàn từng đứng tên một công ty đã ngưng, sắp đi du lịch Tết thì thấy dòng nợ 88,5 triệu (ví dụ).\n👉 Có phải trả đủ mới được đi? Tra ở đâu cho đúng?\n"
             "Ba chi tiết và một phép thử 5 phút cho nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: NỢ THUẾ – TẠM HOÃN XUẤT CẢNH (NV1 27/12/2026). %d cảnh 3D.\n" % n3 +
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
