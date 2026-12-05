# -*- coding: utf-8 -*-
# NV1 5/12/2026 06:01 – VIDEO DÀI kênh chính "Phí đi Nhật 141 triệu, lương quy ra còn 23,6 triệu: còn lời?" (đăng 11/12/2026 07:00)
# Nguồn (mở trang gốc 5/12/2026):
#   Tuổi Trẻ (news.tuoitre.vn) 8/9/2026, khảo sát Cục Thống kê–IOM số năm 2025: chi phí đi Nhật gần 141 triệu; Hàn hơn 139; Đài Loan 130; khoảng 53% phải vay, vay bình quân 122 triệu.
#   VietnamPlus 8/9/2026 + trang Cục Thống kê 8/9/2026: bình quân cả nước 125,7 triệu (2021: 164,9); thu nhập tháng đầu 28,1 triệu; chi phí = 4,5 tháng thu nhập (2021: 7,4).
#   Báo Gia Lai 9/9/2026 (cùng khảo sát): khoản tốn nhất là tiền trả bên tuyển dụng hoặc cá nhân dẫn mối, bình quân gần 53 triệu/người.
#   BBW.vn 31/7/2026: lương phổ biến ở Nhật 150.000–200.000 yên/tháng; quy đổi khoảng 25–30 triệu; yên quanh 150–160 yên/USD; hồ sơ đi Nhật giảm 30–50% nửa đầu 2026;
#     Đài Loan lương cơ bản lao động nước ngoài 29.500 Đài tệ (khoảng 24–25 triệu), nhiều người thu nhập 35–40 triệu, gửi về 20–25 triệu; trong nước: phổ thông 15–17 triệu, kỹ thuật 25–30 triệu.
#   Vietnambiz 30/11/2026: Vietcombank mua chuyển khoản yên 157,53 đồng/yên (mua tiền mặt 155,95; bán 166,70).
#   VnExpress 30/10/2026 (bản tiếng Anh 2/11): 1 yên trước đây 200–220 đồng, nay khoảng 160–170; mỗi man (10.000 yên) hụt 400–600 nghìn đồng;
#     nenkin hoàn lại khi về sau hợp đồng 3 năm 100–150 triệu tùy trường hợp; đi Nhật chuẩn bị khoảng 7 tháng, nước châu Á khác khoảng 4; Đài Loan xuất cảnh 1–2 tháng.
#   Đại biểu Nhân dân 2/7/2026 (Cục QLLĐNN): 6 tháng 2026 Nhật 28.488, Đài Loan 28.205, Hàn 3.373; tổng 66.311.
#   Tiền Phong 4/11/2026 + CafeF 19/11/2026 (Cục QLLĐNN): 10 tháng 2026 Đài Loan 50.473, Nhật 45.658, Hàn 7.609; tổng 114.276; năm 2025 hơn 64.600 người sang Nhật;
#     Tiền Phong: tích lũy ở Nhật khoảng 20 triệu/tháng (sau ăn ở); lao động phổ thông xây dựng trong nước khoảng 20 triệu/tháng; một doanh nghiệp cắt đến 50% giáo viên, nhân viên tuyển dụng (vì chi phí tốn kém, hiệu quả thấp).
#   CafeF 19/11/2026: Luật sửa đổi Luật Người lao động VN đi làm việc ở nước ngoài theo hợp đồng đã thông qua, HIỆU LỰC 1/3/2027 (chưa hiệu lực).
#   VnEconomy 12/4/2023 (Phó Cục trưởng Cục QLLĐNN): tiền dịch vụ tối đa 1 tháng lương cho 1 năm làm việc, không quá 3 tháng lương (luật hiệu lực 1/1/2022).
#   VnExpress 20/12/2024: một lao động chi phí ban đầu 180 triệu, mỗi tháng chỉ gửi về được 9 triệu để trả nợ.
#   Lần trước – Báo Chính phủ 17/2/2013: yên từ dưới 80 lên trên 90 yên/USD; VND/yên giảm từ 265–267 xuống khoảng 235;
#     DTiNews (Dân trí) 8/1/2013: năm 2012 Đài Loan hơn 30.500, Hàn Quốc 9.200, Nhật 8.800 lao động.
# Em tự tính: 150.000 x 157,53 = 23,63 triệu; 200.000 x 157,53 = 31,5 triệu; 150.000 x 266 = 39,9 triệu; 150.000 x 235 = 35,25 triệu;
#   150 / 20 = 7,5; 180 / 9 = 20; 30.500 / 8.800 = 3,47; 50.473 / 45.658 = 1,105; giả định gửi về chắc 15 triệu: 150 / 15 = 10 tháng.
# Quyết, Khoa, mẹ Khoa (cô Lan), Tuấn là nhân vật hư cấu; khoản vay 150 triệu nhà Khoa là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH").
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261205_0601'
KEY = 'CH1112LD'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('PHÍ ĐI NHẬT BÌNH QUÂN', 'GẦN 141 TRIỆU ĐỒNG'), cols=CR, noti=dict(gio='20:10', ngay='Chủ nhật 29/11', items=[
        ('Tin tức', 'Tóm tắt theo Tuổi Trẻ · 8/9/2026', 'Khảo sát năm 2025: chi phí đi làm việc ở Nhật bình quân gần 141 triệu đồng', R_),
        ('Tin nhắn', 'Trung tâm tuyển sinh', 'Đơn hàng Nhật, phí trọn gói 150 triệu, bay sau 7 tháng', V_)]),
      say=("Nếu phải vay một trăm năm mươi triệu cho con đi làm ở Nhật, anh chị tính bao lâu thì trả xong nợ? "
           "Tối Chủ nhật ở Nghệ An, Khoa, hai mươi mốt tuổi, đưa anh họ là Quyết xem tin nhắn báo giá đi Nhật: trọn gói một trăm năm mươi triệu. "
           "Năm ngoái, bình quân đi Nhật tốn gần một trăm bốn mươi mốt triệu.")),
 dict(k='bignum', short=True, anh=HN, cap=('LƯƠNG 150.000 YÊN', 'QUY RA KHOẢNG 23,6 TRIỆU'), cols=CR,
      value=23.6, fmt='{:.1f}', unit=' TRIỆU', top='150.000 YÊN QUY RA TIỀN VIỆT THEO TỶ GIÁ 30/11/2026 · EM TỰ TÍNH',
      sub='150.000 yên x 157,53 đồng (Vietcombank mua chuyển khoản, Vietnambiz 30/11/2026) · chưa trừ ăn ở', col=R_,
      say=("Lương phổ biến ở Nhật từ một trăm năm mươi nghìn đến hai trăm nghìn yên mỗi tháng. "
           "Theo tỷ giá ngày ba mươi tháng Mười Một, tức số tiền Việt đổi được một yên, mức thấp của khoảng lương ấy chỉ còn khoảng hai mươi ba triệu sáu trăm nghìn đồng, chưa trừ ăn ở.")),
 dict(k='noti', cap=('THÁNG 7: NHẬT ĐỨNG ĐẦU', 'HẾT THÁNG 10: ĐÀI LOAN VƯỢT'), cols=CR, noti=dict(gio='20:25', ngay='Chủ nhật 29/11', items=[
        ('Tin tức', 'Tóm tắt theo Đại biểu Nhân dân · 2/7/2026', '6 tháng: Nhật 28.488 lao động, Đài Loan 28.205', G_),
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 4/11/2026', '10 tháng: Đài Loan 50.473 lao động, Nhật 45.658', R_)]),
      say=("Và đây là cú lật. Đầu tháng Bảy, báo còn đưa tin Nhật đứng đầu về nhận lao động Việt. "
           "Đến hết tháng Mười, Đài Loan đã vượt lên, hơn năm mươi nghìn người, Nhật hơn bốn mươi lăm nghìn. "
           "Cuối phim có phép thử năm phút.")),
 D3('pk', ('cuong', 'noi', 'worried'), ('hung', 'dienthoai', 'smile'), 'TỐI CHỦ NHẬT · NHÀ KHOA', ('"ANH ĐI RỒI', 'ANH NÓI THẬT EM NGHE"'),
    ("Em, Huy Nguyễn, kể chuyện anh Quyết. Nhân vật hư cấu, số liệu thật. Quyết ba mươi hai tuổi, quê Nghệ An, ngày trước từng sang Nhật làm thực tập sinh ba năm. "
     "Thực tập sinh là diện vừa làm vừa học nghề, có thời hạn. "
     "Em họ anh là Khoa, vừa học xong nghề hàn, đang định đi. Mẹ Khoa định vay một trăm năm mươi triệu.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Chữ "trọn gói" trong tin nhắn', V_), ('2. Tờ giấy Quyết cất trong tủ', V_), ('3. Tấm bảng ở công trình đầu xã', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần. Một, chữ trọn gói trong tin nhắn báo giá. "
           "Hai, tờ giấy tiếng Nhật Quyết cất trong tủ. Ba, tấm bảng dựng ở công trình đầu xã.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Tờ giấy tính nợ', cap=('VAY 150 TRIỆU', 'LƯƠNG QUY RA KHOẢNG 23,6 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='KẾ HOẠCH ĐI NHẬT CỦA KHOA (VÍ DỤ GIẢ ĐỊNH)', so='Khoản vay là giả định · tỷ giá Vietnambiz 30/11/2026', dau='VÍ DỤ', dieu=[
        ('Mẹ Khoa định vay', '150 TRIỆU'), ('Lương ghi trong đơn', '150.000 YÊN MỖI THÁNG'), ('Quy ra tiền Việt', 'KHOẢNG 23,6 TRIỆU'), ('Tiền ăn ở, thuế', 'CHƯA TRỪ')]),
      say=("Mẹ Khoa lấy giấy ra tính. Đơn hàng, tức một đợt tuyển người của chủ bên Nhật, ghi lương một trăm năm mươi nghìn yên. "
           "Quy ra khoảng hai mươi ba triệu sáu trăm nghìn, chưa trừ ăn ở, thuế.")),
 dict(k='noti', cap=('SAU ĂN Ở, TÍCH LŨY', 'KHOẢNG 20 TRIỆU MỖI THÁNG'), cols=CC, moc=True, noti=dict(gio='21:00', ngay='Chủ nhật 29/11', items=[
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 4/11/2026', 'Lao động ở Nhật hiện có thể tích lũy khoảng 20 triệu đồng mỗi tháng', V_),
        ('Ghi chú', 'Mẹ Khoa tự ghi', '150 triệu chia 20 triệu = 7,5 tháng, chưa tính lãi', R_)]),
      say=("Theo một bài báo đầu tháng Mười Một, sau tiền ăn ở, lao động ở Nhật tích lũy được khoảng hai mươi triệu mỗi tháng. "
           "Gửi về đều như thế, một trăm năm mươi triệu cần bảy tháng rưỡi mới hết gốc, chưa tính lãi, em tự tính.")),
 dict(k='noti', cap=('CHI PHÍ 180 TRIỆU', 'GỬI VỀ 9 TRIỆU MỖI THÁNG'), cols=CR, moc=True, noti=dict(gio='21:05', ngay='Chủ nhật 29/11', items=[
        ('Tin tức', 'Tóm tắt theo VnExpress · 20/12/2024', 'Chi phí ban đầu 180 triệu, mỗi tháng chỉ gửi về được 9 triệu để trả nợ', R_),
        ('Ghi chú', 'Em tự tính', '180 triệu chia 9 triệu = 20 tháng mới hết gốc', V_)]),
      say=("Nhưng có người kể với báo, chi phí ban đầu một trăm tám mươi triệu, mà mỗi tháng chỉ gửi về được chín triệu. Hai mươi tháng mới hết gốc, em tự tính. "
           "Điều này nghĩa là gì với túi tiền anh chị? Số tháng trả nợ có thể chênh nhau gấp mấy lần.")),
 dict(k='bars', anh=HN, cap=('CHI PHÍ ĐI LÀM VIỆC', 'NHẬT CAO NHẤT TRONG 3 NƯỚC'), cols=CC, moc=True,
      top='TRIỆU ĐỒNG · BÌNH QUÂN NĂM 2025 · KHẢO SÁT CỤC THỐNG KÊ – IOM · TUỔI TRẺ 8/9/2026',
      bars=[('Nhật Bản', 141, R_, 'gần 141 triệu'), ('Hàn Quốc', 139, V_, 'hơn 139 triệu'), ('Đài Loan', 130, G_, 'khoảng 130 triệu')],
      say=("Trong ba nước này, đi Nhật tốn nhất. Đài Loan khoảng một trăm ba mươi triệu. "
           "Cũng khảo sát ấy, khoảng năm mươi ba phần trăm người đi phải vay tiền.")),
 D3('pk', ('trang', 'noi', 'worried'), ('cuong', 'noi', 'worried'), 'TỐI CHỦ NHẬT · NHÀ KHOA', ('"NGÀY XƯA CON ĐI', 'CÓ TRẢ KỊP NỢ KHÔNG?"'),
    ("Cô Lan, mẹ Khoa, quay sang hỏi Quyết: ngày xưa con đi, có trả kịp nợ không? "
     "Quyết ngập ngừng, rồi mở tủ lấy ra một tờ giấy toàn chữ Nhật, nhìn một lúc lại gấp vào. Anh chỉ bảo: hồi ấy đổi tiền được hơn bây giờ nhiều, cô ạ."), nguoc=True),
 # ---- Chương 2
 dict(k='noti', ch='Chương 2 – Đồng yên yếu đi', cap=('1 YÊN TỪNG 200 ĐẾN 220 ĐỒNG', 'NAY KHOẢNG 160 ĐẾN 170'), cols=CR, moc=True, noti=dict(gio='07:15', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Tóm tắt theo VnExpress · 30/10/2026', 'Một yên trước đây đổi 200–220 đồng, nay khoảng 160–170 đồng', R_),
        ('Tin tức', 'Tóm tắt theo VnExpress · 30/10/2026', 'Mỗi 10.000 yên quy ra ít hơn 400–600 nghìn đồng', V_)]),
      say=("Sáng thứ Hai, Khoa đọc về đồng yên. Một yên trước đây đổi được hơn hai trăm đồng, nay chưa tới một trăm bảy mươi. "
           "Người đi Nhật gọi mười nghìn yên là một man. Giờ mỗi man quy ra hụt mấy trăm nghìn đồng.")),
 dict(k='noti', cap=('VIETCOMBANK MUA YÊN', 'KHOẢNG 157,5 ĐỒNG'), cols=CC, moc=True, noti=dict(gio='10:20', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Tóm tắt theo Vietnambiz · 30/11/2026', 'Vietcombank mua yên chuyển khoản 157,53 đồng, bán ra 166,70 đồng', V_),
        ('Ghi chú', 'Khoa tự ghi', '200.000 yên quy ra khoảng 31,5 triệu', G_)]),
      say=("Sáng hôm đó, một ngân hàng lớn mua yên chuyển khoản hơn một trăm năm mươi bảy đồng một yên. "
           "Mua chuyển khoản là giá ngân hàng trả khi người nhà ở quê nhận tiền gửi về qua tài khoản, nên thấp hơn mức báo hay đưa ở trên. "
)),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'TRƯA THỨ HAI · QUÁN NƯỚC', ('"LƯƠNG VẪN THẾ', 'MÀ TIỀN VỀ ÍT ĐI?"'),
    ("Trưa đó, hai anh em ra quán nước. Khoa hỏi: lương vẫn thế, sao tiền về lại ít đi hả anh? "
     "Quyết bảo: lương trả bằng yên, nhà ở quê tiêu tiền Việt. Yên yếu thì cùng một tháng làm, gửi về ít tiền Việt hơn. "
     "Đi ngang công trình đầu xã, hai anh em thấy một tấm bảng mới dựng. Khoa không để ý lắm.")),
 # ---- Chương 3
 dict(k='chat', ch='Chương 3 – Vì sao Đài Loan hút người', cap=('"ĐÀI LOAN HAI THÁNG', 'LÀ BAY RỒI"'), cols=CC, moc=True, chat=dict(ten='Tuấn', tv='Đang hoạt động', gio='19:40', mau=G_, msgs=[
        ('Tuấn', 'Tao chuyển sang đơn Đài Loan rồi'),
        ('Tuấn', 'Làm hồ sơ chừng hai tháng là bay'),
        ('me', 'Bên Nhật bảo tao học tiếng 7 tháng')]),
      say=("Tối thứ Hai, Tuấn, bạn học nghề của Khoa, nhắn: nó đã chuyển sang đơn Đài Loan, chừng hai tháng là bay. Còn đơn Nhật bắt Khoa học tiếng bảy tháng.")),
 dict(k='noti', cap=('ĐI NHẬT CHUẨN BỊ 7 THÁNG', 'ĐÀI LOAN 1 ĐẾN 2 THÁNG'), cols=CC, moc=True, noti=dict(gio='19:50', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Tóm tắt theo VnExpress · 30/10/2026', 'Đi Nhật chuẩn bị khoảng 7 tháng, nước châu Á khác khoảng 4 tháng', V_),
        ('Tin tức', 'Tóm tắt theo VnExpress · 30/10/2026', 'Đi Đài Loan: thời gian xuất cảnh khoảng 1–2 tháng', G_)]),
      say=("Đi Nhật thường phải chuẩn bị khoảng bảy tháng, Đài Loan có khi chỉ một đến hai tháng. "
           "Bảy tháng ngồi học là bảy tháng chưa có lương.")),
 dict(k='giay', short=True, cap=('ĐÀI LOAN: LƯƠNG CƠ BẢN', 'KHOẢNG 24 ĐẾN 25 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='LAO ĐỘNG VIỆT Ở ĐÀI LOAN', so='BBW.vn 31/7/2026', dau='TIN THẬT', dieu=[
        ('Lương cơ bản', '29.500 ĐÀI TỆ MỖI THÁNG'), ('Quy ra', 'KHOẢNG 24 ĐẾN 25 TRIỆU'), ('Nhiều người có thu nhập', '35 ĐẾN 40 TRIỆU'), ('Gửi về được', '20 ĐẾN 25 TRIỆU')]),
      say=("Lương cơ bản cho lao động nước ngoài ở Đài Loan quy ra gần hai mươi lăm triệu. "
           "Có tăng ca, nhiều người Việt ở đó thu nhập cao hơn hẳn.")),
 dict(k='noti', cap=('DOANH NGHIỆP ĐƯA ĐI NHẬT', 'CẮT ĐẾN MỘT NỬA NHÂN SỰ'), cols=CR, moc=True, noti=dict(gio='20:30', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 4/11/2026', 'Một doanh nghiệp cắt giảm đến 50% giáo viên và nhân viên tuyển dụng', R_),
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 4/11/2026', 'Năm 2025: hơn 64.600 lao động Việt sang Nhật', V_)]),
      say=("Một doanh nghiệp đưa người đi Nhật kể đã cắt đến một nửa giáo viên và nhân viên tuyển dụng, vì chi phí cao mà tuyển được ít người. "
           "Dù vậy, năm ngoái vẫn có hơn sáu mươi tư nghìn người Việt sang Nhật.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'TỐI THỨ HAI · NHÀ KHOA', ('"HAY CON ĐỔI', 'SANG ĐÀI LOAN HẢ MẸ?"'),
    ("Tối đó Khoa hỏi mẹ: hay con đổi sang Đài Loan? Cô Lan lắc đầu, bảo đi đâu thì cũng phải vay, mà nghe nói Nhật thì ổn định hơn. "
     "Hai mẹ con bàn đến khuya, chưa ai chịu ai.")),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Lần trước: yên mất giá năm 2013', cap=('"NĂM 2013 YÊN CŨNG RƠI', 'MÀ NGƯỜI VẪN ĐI"'), cols=CC, moc=True, call=dict(ten='Anh Quyết', phu='Đang gọi', mau=G_, loi=[
        'Yên rơi không phải lần đầu', 'Đầu năm 2013 cũng giảm mạnh', 'Hồi ấy Nhật còn ít người đi']),
      say=("Tối thứ Ba, Quyết gọi cho Khoa. Anh bảo hồi đầu năm hai nghìn không trăm mười ba, yên cũng giảm mạnh, mà người vẫn đi. "
           "Anh Quyết là hư cấu, số năm ấy là thật.")),
 dict(k='giay', short=True, cap=('ĐẦU 2013: 1 YÊN', 'TỪ 265 XUỐNG KHOẢNG 235 ĐỒNG'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (2012–2013)', so='Báo Chính phủ 17/2/2013 · Dân trí (DTiNews) 8/1/2013', dau='LẦN TRƯỚC', dieu=[
        ('Đồng yên so với đô la', 'TỪ DƯỚI 80 LÊN TRÊN 90 YÊN'), ('Một yên đổi được', 'TỪ 265–267 XUỐNG KHOẢNG 235 ĐỒNG'), ('Năm 2012 đi Nhật', 'KHOẢNG 8.800 NGƯỜI'), ('Năm 2012 đi Đài Loan', 'HƠN 30.500 NGƯỜI')]),
      say=("Tháng Hai năm hai nghìn không trăm mười ba, báo Chính phủ viết: một yên từ khoảng hai trăm sáu mươi lăm đồng xuống khoảng hai trăm ba mươi lăm đồng. "
           "Năm trước đó, cả nước chỉ khoảng tám nghìn tám trăm người đi Nhật, Đài Loan hơn ba mươi nghìn.")),
 dict(k='bars', anh=HCM, cap=('150.000 YÊN QUY RA', 'TỪ KHOẢNG 40 CÒN 23,6 TRIỆU'), cols=CR, moc=True,
      top='TRIỆU ĐỒNG · CÙNG 150.000 YÊN · TIỀN DANH NGHĨA, CHƯA TÍNH TRƯỢT GIÁ · TỶ GIÁ: BÁO CHÍNH PHỦ 17/2/2013, VIETNAMBIZ 30/11/2026 · EM TỰ TÍNH',
      bars=[('Trước đợt giảm', 39.9, G_, 'khoảng 40 triệu'), ('Tháng 2/2013', 35.25, V_, 'khoảng 35 triệu'), ('30/11/2026', 23.63, R_, 'khoảng 23,6 triệu')],
      say=("Khoa hỏi: hồi anh đi, đổi tiền khác nhiều không? Quyết chỉ bảo: khác lắm em ạ. "
           "Em tự tính: cùng mức lương ấy, trước đợt giảm năm đó quy ra khoảng bốn mươi triệu, nay khoảng hai mươi ba triệu sáu trăm nghìn. "
           "Đó là tiền danh nghĩa, chưa tính trượt giá, nên tiền năm ấy còn đáng giá hơn bây giờ nữa.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: yên giảm mạnh so với đô', V_), ('Giống: Đài Loan nhận nhiều nhất', V_), ('Khác: đi Nhật nay gấp 7 lần', R_), ('Khác: Đài Loan gấp 3,5, nay 1,1', G_)],
      say=("Hai điểm giống. Yên đều giảm mạnh so với đô la Mỹ. Và cả hai lần, Đài Loan đều nhận nhiều lao động Việt nhất. "
           "Hai điểm khác. Người đi Nhật năm ngoái gấp khoảng bảy lần năm ấy, em tự tính. "
           "Và năm hai nghìn không trăm mười hai, người đi Đài Loan gấp khoảng ba lần rưỡi người đi Nhật. Mười tháng năm nay, Đài Loan chỉ hơn Nhật khoảng mười phần trăm, em tự tính.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ TƯ · VĂN PHÒNG', ('"EM NÊN ĐI NHẬT', 'HAY THÔI?"'),
    ("Chiều thứ Tư, Khoa ghé văn phòng em. Cậu hỏi: em nên đi Nhật, đổi sang Đài Loan, hay thôi? "
     "Em bảo Khoa khoan chọn nước, cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · CHỮ "TRỌN GÓI"', ('CHI TIẾT 1: TIỀN DỊCH VỤ', 'TỐI ĐA 3 THÁNG LƯƠNG'),
    ("Chi tiết một, chữ trọn gói. Trọn gói nghĩa là gộp mọi khoản vào một con số, người đi không biết tiền nào trả cho việc gì. "
     "Tiền dịch vụ là phần công ty đưa người đi được thu, và luật có trần. Theo luật đang áp dụng, tối đa một tháng lương cho mỗi năm làm việc, và không quá ba tháng lương. "
     "Vậy câu đầu tiên cần hỏi là xin tờ kê từng khoản, khoản nào là tiền dịch vụ."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 2 · TỜ GIẤY TRONG TỦ', ('CHI TIẾT 2: TIỀN HƯU HOÀN LẠI', '100 ĐẾN 150 TRIỆU'),
    ("Chi tiết hai, tờ giấy tiếng Nhật Quyết cất trong tủ. Đó là giấy hoàn tiền lương hưu, người Việt bên ấy hay gọi là nenkin. "
     "Đi làm ở Nhật phải đóng bảo hiểm hưu trí, về nước làm thủ tục thì được nhận lại một khoản. Hết hợp đồng ba năm, khoản này khoảng một trăm đến một trăm năm mươi triệu, tùy trường hợp. "
     "Nhưng tiền ấy chỉ về khi đã về nước, không giúp trả lãi những tháng đầu.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · TẤM BẢNG ĐẦU XÃ', ('CHI TIẾT 3: THỢ XÂY TRONG NƯỚC', 'KHOẢNG 20 TRIỆU MỖI THÁNG'),
    ("Chi tiết ba, tấm bảng tuyển thợ ở công trình đầu xã. Bài báo đầu tháng Mười Một cho biết lao động phổ thông ngành xây dựng trong nước có thể đạt khoảng hai mươi triệu mỗi tháng. "
     "Con số ấy là thu nhập, chưa trừ ăn tiêu. Ở nhà tiền ăn rẻ hơn, nhưng theo một bài báo tháng Bảy, cũng có nơi chỉ trả mười lăm đến mười bảy triệu. "
     "Đổi lại không phải vay, không xa nhà ba năm."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'TÍNH BẰNG TIỀN VIỆT, TÍNH ĐỦ'), cols=CC, moc=True,
      items=[('Trọn gói phải tách từng khoản', V_), ('Tiền hưu hoàn lại về muộn', V_), ('Ở quê: thu nhập chưa trừ ăn tiêu', V_)],
      say=("Ghép lại, câu hỏi đúng là: quy ra tiền Việt theo tỷ giá hôm nay, trừ ăn ở, trả nợ, chuyến đi ấy hơn việc ở quê được bao nhiêu.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho Khoa', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO KHOA'), cols=CC, moc=True,
      cards=[('VẪN ĐI NHẬT', 'Đơn lương rõ, có tăng ca', 'Học tiếng 7 tháng'), ('ĐỔI ĐÀI LOAN', 'Phí khoảng 130 triệu', 'Bay sau 1 đến 2 tháng'), ('Ở LẠI HỌC THÊM', 'Thợ kỹ thuật 25–30 triệu', 'Không vay, không xa nhà')],
      say=("Khoa có ba con đường. Một, vẫn đi Nhật, chọn đơn ghi rõ lương, chịu bảy tháng học tiếng. "
           "Hai, đổi sang Đài Loan, phí thấp hơn, bay nhanh hơn. "
           "Ba, ở lại học thêm nghề, vì thợ kỹ thuật trong nước có nơi trả hai mươi lăm đến ba mươi triệu. Đường nào cũng có đánh đổi.")),
 dict(k='chat', cap=('"EM XIN TỜ KÊ TỪNG KHOẢN', 'RỒI MỚI BẢO MẸ VAY"'), cols=CC, moc=True, chat=dict(ten='Anh Quyết', tv='Đang hoạt động', gio='21:15', mau=G_, msgs=[
        ('me', 'Em xin tờ kê từng khoản rồi anh ạ'),
        ('me', 'Đơn Nhật và Đài Loan em tính cùng một cách'),
        ('Anh Quyết', 'Ừ, tính bằng tiền Việt, trừ ăn ở rồi hãy vay')]),
      say=("Tối thứ Năm, Khoa nhắn anh Quyết: em đã xin tờ kê từng khoản của cả hai đơn. "
           "Quyết trả lời: tính bằng tiền Việt, trừ ăn ở xong rồi hãy bảo mẹ vay.")),
 dict(k='giay', cap=('CHẮC GỬI VỀ 15 TRIỆU', '150 TRIỆU CHIA 15 LÀ 10 THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='KẾ HOẠCH MỚI CỦA KHOA (VÍ DỤ GIẢ ĐỊNH)', so='Mục tiêu: trả hết gốc trong vòng 12 tháng', dau='VÍ DỤ', dieu=[
        ('Tiền dịch vụ', 'ĐỐI CHIẾU MỨC TỐI ĐA'), ('Lương quy đổi', 'THEO TỶ GIÁ HÔM NAY'), ('Tiền hưu hoàn lại', 'KHÔNG TÍNH VÀO TRẢ NỢ'), ('150 triệu chia 15 triệu', '10 THÁNG, MỨC B')]),
      say=("Hai mẹ con viết lại tờ giấy. Tiền dịch vụ đối chiếu mức tối đa. Lương quy theo tỷ giá hôm nay. Tiền hưu hoàn lại không tính vào trả nợ. "
           "Dòng cuối: Khoa chỉ tính chắc gửi về được khoảng mười lăm triệu mỗi tháng, thấp hơn mức báo nêu cho chắc. Một trăm năm mươi chia mười lăm là mười tháng, tức mức B.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'TỐI THỨ SÁU · NHÀ KHOA', ('CHƯA BẤM NÚT ĐI', 'NHƯNG ĐÃ BIẾT GIÁ THẬT'),
    ("Tối thứ Sáu, Khoa cầm hai tờ kê về nhà. Tính cùng một cách, đơn nào cũng phải trả xong gốc trong vòng mười hai tháng thì mẹ mới vay. "
     "Cô Lan thở ra: chưa quyết đi đâu, nhưng ít ra giờ mẹ biết mình vay để làm gì.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'BAO NHIÊU THÁNG TRẢ XONG NỢ?'), cols=CC, moc=True,
      items=[('A. Dưới 6 tháng', G_), ('B. Từ 6 đến 12 tháng', V_), ('C. Hơn 12 tháng', R_)],
      say=("Phép thử cho nhà mình. Anh chị lấy khoản phải vay, chia cho tiền chắc chắn gửi về mỗi tháng, quy theo tỷ giá hôm nay, đã trừ ăn ở. "
           "A, dưới sáu tháng. B, từ sáu đến mười hai tháng. C, hơn mười hai tháng. "
           "Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KHI KÝ'), cols=CC, moc=True,
      items=[('Tỷ giá yên ngày nhận lương', V_), ('Số lao động cả năm 2026', V_), ('Luật mới hiệu lực 1/3/2027', V_)],
      say=("Ba điều nên theo dõi. Một, tỷ giá yên đúng ngày nhận lương. "
           "Hai, số liệu cả năm của Cục Quản lý lao động ngoài nước. "
           "Ba, luật sửa đổi về đưa lao động đi nước ngoài, có hiệu lực từ ngày một tháng Ba năm sau.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('ĐI XA ĐỂ ĐỔI ĐỜI', 'THÌ PHẢI TÍNH ĐỦ'),
    ("Sáng thứ Bảy, Quyết hỏi Khoa đã chọn chưa. Khoa cười, bảo em chưa chọn nước, nhưng đã chọn cách tính. "
     "Quyết gật đầu: hồi anh đi, giá mà có người chỉ anh tính như thế."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('TỶ GIÁ, THU NHẬP, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Tỷ giá, thu nhập, vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tỷ giá, tin vĩ mô mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Cần tính cùng, anh chị nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'BAO NHIÊU THÁNG TRẢ XONG NỢ?'), cols=CC,
      say=("Khoản vay cho con đi làm ở nước ngoài, nhà anh chị trả xong trong bao lâu? A, dưới sáu tháng. B, từ sáu đến mười hai tháng. Hay C, hơn mười hai tháng? "
           "Nhà nào ở C, anh chị sẽ vay ít lại, đổi nước, hay để con học thêm nghề?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Phí Đi Nhật 141 Triệu, Lương Quy Ra Còn 23,6 Triệu: Còn Lời?'
MT = ("Chi phí đi làm việc ở Nhật năm 2025 bình quân gần 141 triệu đồng, trong khi 150.000 yên lương mỗi tháng theo tỷ giá 30/11/2026 chỉ quy ra khoảng 23,6 triệu đồng, chưa trừ ăn ở. "
      "Sáu tháng đầu 2026 Nhật còn đứng đầu về nhận lao động Việt, hết tháng 10 Đài Loan đã vượt. Anh Quyết, từng là thực tập sinh ở Nhật, cùng em họ là Khoa (21 tuổi) tính xem vay 150 triệu thì bao lâu trả xong. "
      "Ba chi tiết, một lần trước (đồng yên mất giá 2012–2013) và một phép thử 5 phút. "
      "Quyết, Khoa, cô Lan, Tuấn là nhân vật hư cấu; khoản vay 150 triệu là giả định; số liệu là thật. Video không nhằm quảng cáo hay đánh giá doanh nghiệp nào.\n\n"
      "Nguồn số liệu:\n"
      "• Tuổi Trẻ 8/9/2026 (khảo sát Cục Thống kê – IOM, số năm 2025): chi phí đi Nhật gần 141 triệu, Hàn Quốc hơn 139 triệu, Đài Loan khoảng 130 triệu đồng; khoảng 53% người đi phải vay, vay bình quân 122 triệu\n"
      "• VietnamPlus 8/9/2026, Cục Thống kê 8/9/2026: chi phí bình quân 125,7 triệu đồng (2021: 164,9 triệu); thu nhập tháng đầu 28,1 triệu\n"
      "• BBW.vn 31/7/2026: lương phổ biến ở Nhật 150.000–200.000 yên/tháng; yên quanh 150–160 yên/USD; hồ sơ đi Nhật nửa đầu 2026 giảm 30–50%; Đài Loan lương cơ bản lao động nước ngoài 29.500 Đài tệ (khoảng 24–25 triệu), nhiều người thu nhập 35–40 triệu, gửi về 20–25 triệu; trong nước có nơi trả lao động phổ thông 15–17 triệu, kỹ thuật 25–30 triệu\n"
      "• Vietnambiz 30/11/2026: Vietcombank mua yên chuyển khoản 157,53 đồng, bán 166,70 đồng\n"
      "• VnExpress 30/10/2026: 1 yên trước đây 200–220 đồng, nay khoảng 160–170 đồng; mỗi 10.000 yên hụt 400–600 nghìn đồng; nenkin hoàn lại sau hợp đồng 3 năm 100–150 triệu tùy trường hợp; đi Nhật chuẩn bị khoảng 7 tháng, các nước châu Á khác khoảng 4 tháng; Đài Loan xuất cảnh 1–2 tháng\n"
      "• Đại biểu Nhân dân 2/7/2026 (Cục Quản lý lao động ngoài nước): 6 tháng đầu 2026 Nhật 28.488, Đài Loan 28.205 lao động\n"
      "• Tiền Phong 4/11/2026, CafeF 19/11/2026 (Cục Quản lý lao động ngoài nước): 10 tháng 2026 Đài Loan 50.473, Nhật 45.658 lao động; năm 2025 hơn 64.600 lao động sang Nhật; lao động ở Nhật tích lũy khoảng 20 triệu/tháng; lao động phổ thông xây dựng trong nước khoảng 20 triệu/tháng; một doanh nghiệp cắt đến 50% giáo viên, nhân viên tuyển dụng vì chi phí tốn kém mà hiệu quả thấp\n"
      "• CafeF 19/11/2026: luật sửa đổi Luật Người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng đã được thông qua, có hiệu lực từ 1/3/2027\n"
      "• VnEconomy 12/4/2023 (Phó Cục trưởng Cục Quản lý lao động ngoài nước): tiền dịch vụ tối đa 1 tháng lương cho 1 năm làm việc, không quá 3 tháng lương\n"
      "• VnExpress 20/12/2024: một lao động chi phí ban đầu 180 triệu, mỗi tháng chỉ gửi về 9 triệu để trả nợ\n"
      "• Lần trước – Báo Chính phủ 17/2/2013: yên từ dưới 80 lên trên 90 yên/USD, 1 yên từ 265–267 đồng xuống khoảng 235 đồng; Dân trí (DTiNews) 8/1/2013: năm 2012 Đài Loan hơn 30.500, Hàn Quốc 9.200, Nhật 8.800 lao động\n"
      "• Em tự tính: 150.000 × 157,53 ≈ 23,6 triệu; 200.000 × 157,53 ≈ 31,5 triệu; 150.000 × 266 ≈ 40 triệu; 150.000 × 235 ≈ 35 triệu; 150 ÷ 20 = 7,5 tháng; 180 ÷ 9 = 20 tháng; 30.500 ÷ 8.800 ≈ 3,5 lần (2012); 64.600 (2025) ÷ 8.800 (2012) ≈ 7,3 lần; 50.473 ÷ 45.658 ≈ 1,1 (10 tháng 2026); nhà Khoa giả định chắc gửi về 15 triệu/tháng: 150 ÷ 15 = 10 tháng. Quy đổi theo tiền danh nghĩa, chưa tính trượt giá. "
      "Các phép quy đổi chưa trừ ăn ở, thuế. Mốc A/B/C (6 và 12 tháng) là mốc tự đặt để soi.\n\n"
      "Tỷ giá, thu nhập, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính khoản vay cho con đi làm việc ở nước ngoài: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-11', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 11/12 đã đủ thì chuyển 12/12 07:00 hoặc kho dự phòng',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['xuất khẩu lao động Nhật Bản', 'đi Nhật 2027', 'chi phí đi Nhật', 'tỷ giá yên hôm nay', 'đồng yên mất giá', 'thực tập sinh Nhật Bản', 'xuất khẩu lao động Đài Loan', 'vay tiền đi xuất khẩu lao động', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['TỐN 141 TRIỆU', 'ĐỂ DÀNH 20 TR'], badge='LƯƠNG YÊN QUY RA VIỆT', bia_anh=HN,
    bia_hook_b=['ĐÀI LOAN', 'VƯỢT NHẬT?'], badge_b='LAO ĐỘNG VIỆT ĐI ĐÂU?',
    bia_hook_c=['VAY 150 TRIỆU', 'BAO LÂU TRẢ???'], badge_c='TÍNH TRƯỚC KHI VAY',
    reel_hook='PHÍ ĐI NHẬT GẦN 141 TRIỆU|LƯƠNG QUY RA CÒN 23,6 TRIỆU???',
    fb_post=("Năm 2025, đi làm việc ở Nhật tốn bình quân gần 141 triệu đồng (khảo sát Cục Thống kê – IOM).\n"
             "👉 150.000 yên lương tháng, theo tỷ giá 30/11/2026, chỉ quy ra khoảng 23,6 triệu đồng, chưa trừ ăn ở\n👉 6 tháng đầu 2026 Nhật đứng đầu, hết tháng 10 Đài Loan đã vượt (Cục Quản lý lao động ngoài nước)\n"
             "Nếu vay cho con đi, nhà anh chị trả xong nợ trong bao nhiêu tháng?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: PHÍ ĐI NHẬT 141 TRIỆU, LƯƠNG QUY RA 23,6 TRIỆU (NV1 5/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
