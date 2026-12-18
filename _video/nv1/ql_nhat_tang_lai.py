# -*- coding: utf-8 -*-
# NV1 19/12/2026 01:03 – VIDEO DÀI kênh chính "Tỷ Giá Yên: Năm 2020 Đổi 214 Đồng, Nay Còn 157?" (KEY CH2012NB, lô 20261219_0103, đăng 20/12/2026 12:00)
# Nguồn (đã mở trang gốc 19/12/2026):
#  - VnEconomy 18/12/2026 20:40: BOJ tăng 0,25 điểm lên 1,5%, cao nhất kể từ 1995 (31 năm), phiếu 7–2; năm 2026 đã tăng tháng 6 và tháng 9; trong tuần yên có lúc yếu quá 162 yên/USD lần đầu từ cuối tháng 7;
#    sau quyết định yên tăng nhẹ, giao dịch quanh 161,5 yên/USD. Investing.com (bản Việt) 18/12/2026 11:06: "yên gần như đi ngang ở mức 161,49 yên đổi 1 đô la, giảm nhẹ sau khi tăng mạnh ngay sau khi BOJ nâng lãi suất".
#    StockAnalysis 18/12/2026: từ 1,25% lên 1,50%, hiệu lực 21/12. VnEconomy 16/6/2026: lên khoảng 1%. Báo Đấu thầu 18/9/2026 + 24HMoney 22/9/2026: từ 1% lên 1,25%.
#  - VietnamBiz (bảng tỷ giá Vietcombank, đồng/yên, giá MUA CHUYỂN KHOẢN): 12/10/2020 09:52 = 214,29; 18/12/2024 (bản DNSE dẫn VietnamBiz 10:11) = 161,28; 18/12/2026 khảo sát 9h30 = 157,15 (mua tiền mặt 155,58; bán 166,30).
#  - Aichi Labour Bureau (jsite.mhlw.go.jp, bảng lịch sử lương tối thiểu Aichi): 927 yên/giờ từ 1/10/2020; 1.077 từ 1/10/2024; 1.140 từ 18/10/2025; 1.195 từ 1/10/2026.
#  - CafeF 3/2/2026 (Bộ Y tế, Lao động và Phúc lợi Nhật, số đến tháng 10/2025, theo Nikkei Asia): lao động Việt tại Nhật khoảng 600.000 người, 23,6% lao động nước ngoài, đông nhất.
#  - VnEconomy 8/9/2026 (Cục Thống kê – IOM, số năm 2025): chi phí đi Nhật bình quân 140,8 triệu, cao nhất; RCI 5,3; 53,9% người lao động đã vay.
#  - Lần trước: VnEconomy 19/3/2024: BOJ bỏ lãi âm, từ -0,1% lên khoảng 0–0,1%, lần tăng đầu tiên sau 17 năm. Reuters (qua Kitco) 19/3/2024: yên giảm, vượt 150 yên/USD (150,55).
#    Al Jazeera 29/4/2024: yên xuống 160,17 yên/USD, yếu nhất từ tháng 4/1990, sau đó bật lên 155,01.
# Em tự tính: 100.000 yên x 157,15 = 15,715 triệu; x 214,29 = 21,429 triệu (hụt 5,714 triệu); x 161,28 = 16,128 triệu (nay ít hơn 413 nghìn so 18/12/2024); 157,15/214,29 - 1 = -26,7%;
#   tháng lương tối thiểu giả định 168 giờ (8 giờ x 21 ngày): 2020: 927 x 168 = 155.736 yên x 214,29 = 33,37 triệu; 12/2024: 1.077 x 168 = 180.936 x 161,28 = 29,18 triệu;
#   12/2026: 1.195 x 168 = 200.760 x 157,15 = 31,55 triệu; so 2020 thấp hơn 1,82 triệu; lương yên 1.195/927 = +28,9%; tiền mặt vs chuyển khoản: (157,15 - 155,58) x 100.000 = 157.000 đồng.
#   Ví dụ giả định nhà chị Loan: vay 140 triệu cuối 2024, trả 36 tháng khoảng 4,5 triệu/tháng cả gốc lẫn lãi; chi tiêu nhà 7 triệu; phép thử 15,7 / (4,5 + 7) = 1,37 -> B.
# Tuấn (27 tuổi, thực tập sinh xây dựng ở Aichi), chị Loan (52 tuổi, trồng lúa ở Thái Bình), Nam (em trai), anh Thắng (anh họ) là nhân vật hư cấu;
#   mức gửi 100.000 yên, khoản vay, chi tiêu, số giờ làm là giả định; giả định ngân hàng của chị Loan đổi đúng giá mua chuyển khoản Vietcombank sáng 18/12.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261219_0103'
KEY = 'CH2012NB'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
CAM = {'pk': {'from': [[1.0, 1.3, 2.6], [1.0, 0.9, -1.8], 38], 'to': [[1.0, 1.25, 2.0], [1.0, 0.9, -1.8], 33]},
       'vp': {'from': [[0.9, 1.5, 4.4], [0.3, 1.3, -1.0], 44], 'to': [[0.6, 1.45, 3.4], [0.2, 1.35, -1.2], 39]},
       'cf': {'from': [[-27.4, 1.5, 2.3], [-27.7, 0.8, 5.2], 42], 'to': [[-27.6, 1.42, 3.0], [-27.7, 0.8, 5.2], 38]},
       'nh': {'from': [[0.5, 1.55, 4.0], [0.0, 1.1, -1.5], 42], 'to': [[0.4, 1.5, 3.3], [0.0, 1.1, -1.5], 38]}}
SET = {'pk': 'phongkhach', 'vp': 'vanphong', 'cf': 'cafevh', 'nh': 'nganhang'}
POS = {'pk': ([0.35, 0, -1.85], [1.65, 0, -1.85]), 'vp': ([-0.7, 0, 0.5], [0.9, 0, 0.7]), 'cf': ([-28.25, 0.15, 5.2], [-27.15, 0.15, 5.2]),
       'nh': ([0, 0, 0.6], [0.8, 0, 0.6])}
def D3(t, a, b, label, cap, say, nguoc=False, nv=False, **kw):
    cam = CAM[t] if not nguoc else {'from': CAM[t]['to'], 'to': CAM[t]['from']}
    cast = []
    for p, x in zip(POS[t], (a, b)):
        if not x: continue
        c = {'a': x[0], 'p': p, 'act': x[1], 'expr': x[2]}
        if t in ('pk', 'cf'): c['ngoi'] = True
        else: c['side'] = -1
        cast.append(c)
    if nv: cast.append({'a': 'nv', 'p': [0, 0, -2.3], 'act': 'noi', 'expr': 'smile'})
    return dict(k='3d', set=SET[t], light='day', cam=cam, label=label, cast=cast, cap=cap, cols=CC, say=say, **kw)

LOAN = 'me'; NAM = 'lam'; THANG = 'hung'
S = [
 dict(k='noti', ch='Mở đầu', cap=('100.000 YÊN CON GỬI VỀ', 'QUY RA KHOẢNG 15,7 TRIỆU'), cols=CR, noti=dict(gio='09:40', ngay='Thứ Sáu 18/12', items=[
        ('Tin nhắn', 'Ngân hàng', 'Tài khoản +15.715.000 VND. Kiều hối từ Nhật Bản: 100.000 JPY', G_),
        ('Tin tức', 'Tóm tắt theo VietnamBiz · 18/12/2026', 'Sáng 18/12, Vietcombank mua yên chuyển khoản 157,15 đồng', V_)]),
      say=("Con anh chị đi làm ở Nhật gửi về một trăm nghìn yên, anh chị có biết tháng này cầm được bao nhiêu tiền Việt? "
           "Sáng thứ Sáu ở Thái Bình, chị Loan, năm mươi hai tuổi, trồng lúa, nhận tin con trai là Tuấn vừa gửi về một trăm nghìn yên. "
           "Quy ra khoảng mười lăm triệu bảy trăm nghìn đồng.")),
 dict(k='bignum', short=True, anh=HN, cap=('CŨNG 100.000 YÊN ẤY', 'NGÀY 12/10/2020 ĐỔI ĐƯỢC'), cols=CR,
      value=21.4, fmt='{:.1f}', unit=' TRIỆU', top='100.000 YÊN x GIÁ MUA CHUYỂN KHOẢN VIETCOMBANK 12/10/2020 · EM TỰ TÍNH',
      sub='Tỷ giá 214,29 đồng một yên · VietnamBiz 12/10/2020', col=R_,
      say=("Và đây là cú lật. Cũng một trăm nghìn yên ấy, ngày mười hai tháng Mười năm hai nghìn không trăm hai mươi, thời anh họ Thắng còn bên Nhật, đổi được khoảng hai mươi mốt triệu bốn trăm nghìn. "
           "Còn so với ngày này năm hai nghìn không trăm hai mươi tư, lúc Tuấn mới sang, nay ít hơn khoảng bốn trăm mười nghìn, em tự tính.")),
 dict(k='noti', cap=('NHẬT TĂNG LÃI SUẤT', 'CAO NHẤT 31 NĂM'), cols=CR, moc=True, noti=dict(gio='12:20', ngay='Thứ Sáu 18/12', items=[
        ('Tin tức', 'Tóm tắt theo Investing.com · 11:06 18/12/2026', 'Ngân hàng Trung ương Nhật nâng lãi suất lên 1,5%, cao nhất kể từ năm 1995', R_),
        ('Tin nhắn', 'Nam', 'Mẹ ơi, Nhật tăng lãi rồi, yên sắp lên giá đấy!', V_)]),
      say=("Đến trưa, em trai Tuấn là Nam gửi mẹ một tin. Nhật Bản vừa tăng lãi suất lên một phẩy năm phần trăm, cao nhất kể từ năm một nghìn chín trăm chín mươi lăm, tức ba mươi mốt năm. "
           "Nam nhắn thêm: mẹ ơi, yên sắp lên giá đấy. Vậy tăng lãi có làm yên mạnh lên không? "
           "Em trả lời bằng chuyện đã xảy ra, không đoán. Cuối phim có phép thử năm phút.")),
 D3('nh', (LOAN, 'noi', 'worried'), None, 'SÁNG THỨ SÁU · NGÂN HÀNG HUYỆN', ('"SAO GIỜ ÍT HƠN', 'HỒI CON MỚI SANG HẢ CÔ?"'),
    ("Em, Huy Nguyễn, kể chuyện nhà chị Loan. Cuối năm hai nghìn không trăm hai mươi tư, chị vay một trăm bốn mươi triệu cho Tuấn, hai mươi bảy tuổi, đi thực tập sinh xây dựng ở tỉnh Aichi, Nhật Bản. "
     "Thực tập sinh là người sang Nhật vừa làm vừa học nghề theo hợp đồng vài năm. "
     "Mỗi tháng chị ra ngân hàng huyện nhận tiền, rồi trả nợ khoảng bốn triệu năm trăm nghìn. "
     "Sáng nay chị hỏi cô nhân viên: con gửi vẫn từng ấy yên, sao giờ ít hơn hồi con mới sang hả cô?"), nv=True),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Giờ trên tin nhắn tiền về', V_), ('2. Gói tiền mặt mang hộ', V_), ('3. Chữ "đồng" trong sổ nợ của mẹ', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, giờ ghi trên tin nhắn tiền về. "
           "Hai, gói tiền mặt người quen hứa mang hộ từ Nhật. Ba, chữ đồng trong cuốn sổ nợ của chị Loan.")),
 # ---- Chương 1
 dict(k='bars', ch='Chương 1 – Một yên đổi được bao nhiêu đồng', anh=HN, cap=('MỘT YÊN ĐỔI ĐƯỢC', 'BAO NHIÊU ĐỒNG?'), cols=CR, moc=True,
      top='ĐỒNG ĐỔI 1 YÊN · GIÁ MUA CHUYỂN KHOẢN VIETCOMBANK · VIETNAMBIZ 12/10/2020 VÀ 18/12/2026 (9H30)',
      bars=[('12/10/2020', 214.29, G_, '214,29 đồng'), ('Sáng 18/12/2026', 157.15, R_, '157,15 đồng')],
      say=("Em lấy đúng một thước đo: giá Vietcombank mua yên chuyển khoản, theo VietnamBiz, tức giá ngân hàng trả cho mỗi yên con gửi về. "
           "Ngày mười hai tháng Mười năm hai nghìn không trăm hai mươi, khoảng hai trăm mười bốn đồng một yên. Sáng thứ Sáu vừa rồi, khoảng một trăm năm mươi bảy đồng.")),
 dict(k='giay', short=True, cap=('MỘT YÊN ĐỔI ĐƯỢC ÍT HƠN', 'KHOẢNG 27% SO VỚI 12/10/2020'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ MUA YÊN CHUYỂN KHOẢN VIETCOMBANK', so='VietnamBiz 12/10/2020, 18/12/2024, 18/12/2026 · em tự tính', dau='EM TÍNH', dieu=[
        ('Ngày 12/10/2020', '214,29 ĐỒNG'), ('Ngày 18/12/2024', '161,28 ĐỒNG'), ('Sáng 18/12/2026', '157,15 ĐỒNG · ÍT HƠN 27% SO VỚI 2020')]),
      say=("Nghĩa là một yên nay đổi được ít đồng hơn khoảng hai mươi bảy phần trăm, em tự tính. "
           "Điều này nghĩa là gì với túi tiền anh chị? Cùng số yên, tiền Việt về tay ít đi chừng ấy.")),
 dict(k='giay', cap=('NGƯỜI VIỆT LÀM Ở NHẬT', 'KHOẢNG 600.000 (10/2025)'), cols=CC, moc=True, giay=dict(
        tieu_de='LAO ĐỘNG VIỆT TẠI NHẬT (TIN CŨ)', so='Bộ Y tế, Lao động và Phúc lợi Nhật, theo CafeF 3/2/2026', dau='TIN CŨ', dieu=[
        ('Số đến tháng 10/2025', 'KHOẢNG 600.000 NGƯỜI'), ('Trong lao động nước ngoài', '23,6%, ĐÔNG NHẤT')]),
      say=("Theo số Bộ Lao động Nhật đến tháng Mười năm ngoái, khoảng sáu trăm nghìn người Việt đang làm việc ở Nhật, đông nhất trong các nước.")),
 D3('cf', (NAM, 'dienthoai', 'worried'), (THANG, 'noi', 'smile'), 'TRƯA THỨ SÁU · QUÁN NƯỚC ĐẦU LÀNG', ('"HỒI ANH Ở BÊN ẤY', 'GỬI VỀ HƠN HAI MƯƠI MỐT TRIỆU"'),
    ("Trưa thứ Sáu, ở quán nước đầu làng, Nam gọi video cho anh trai. Ngồi cạnh là anh họ Thắng, từng làm ở Nhật. "
     "Thắng bảo: hồi anh ở bên ấy, một trăm nghìn yên gửi về hơn hai mươi mốt triệu. "
     "Tuấn thở dài: em vẫn gửi đều, mà mẹ cứ nhận ít đi. "
     "Thắng bày cách: tháng sau có người quen về, gửi gói tiền mặt theo cho đỡ phí.")),
 dict(k='chat', cap=('"CON GỬI ĐỦ', 'MÀ MẸ NHẬN ÍT HƠN"'), cols=CR, moc=True, chat=dict(ten='Tuấn', tv='Đang hoạt động', gio='13:05', mau=G_, msgs=[
        ('Tuấn', 'Mẹ nhận được tiền chưa ạ?'),
        ('me', 'Mẹ nhận hơn 15 triệu 7. Tháng này trả nợ xong vẫn đủ'),
        ('Tuấn', 'Nam bảo Nhật tăng lãi, yên sắp lên hả mẹ?')]),
      say=("Đầu giờ chiều, chị Loan nhắn con: mẹ nhận hơn mười lăm triệu bảy trăm nghìn, trả nợ xong vẫn đủ. "
           "Tuấn hỏi: Nhật tăng lãi thì yên sắp lên hả mẹ? Chị Loan không biết trả lời sao.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Một tháng lương quy ra còn bao nhiêu', cap=('LƯƠNG TỐI THIỂU AICHI', '1.195 YÊN MỖI GIỜ'), cols=CC, moc=True, giay=dict(
        tieu_de='LƯƠNG TỐI THIỂU TỈNH AICHI (YÊN MỖI GIỜ)', so='Cục Lao động tỉnh Aichi, Bộ Lao động Nhật', dau='TIN THẬT', dieu=[
        ('Từ 1/10/2020', '927 YÊN'), ('Từ 1/10/2024', '1.077 YÊN'), ('Từ 1/10/2026', '1.195 YÊN')]),
      say=("Lương thực tập sinh không được thấp hơn lương tối thiểu nơi làm việc. "
           "Theo Cục Lao động tỉnh Aichi, từ ngày một tháng Mười năm nay, mức này là một nghìn một trăm chín mươi lăm yên một giờ. "
           "Năm hai nghìn không trăm hai mươi, chỉ chín trăm hai mươi bảy yên.")),
 dict(k='giay', cap=('MỘT THÁNG 168 GIỜ', 'KHOẢNG 200.760 YÊN'), cols=CC, moc=True, giay=dict(
        tieu_de='MỘT THÁNG LƯƠNG TỐI THIỂU Ở AICHI (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định 8 giờ x 21 ngày · em tự tính', dau='VÍ DỤ', dieu=[
        ('Số giờ một tháng', '168 GIỜ'), ('Lương tối thiểu từ 1/10/2026', '1.195 YÊN MỖI GIỜ'), ('Một tháng, trước thuế, bảo hiểm', 'KHOẢNG 200.760 YÊN')]),
      say=("Em giả định một tháng làm tám giờ một ngày, hai mươi mốt ngày, tức một trăm sáu mươi tám giờ, chưa tính tăng ca. "
           "Một tháng lương tối thiểu ra khoảng hai trăm nghìn yên, trước thuế, bảo hiểm và tiền nhà.")),
 dict(k='bars', anh=HCM, cap=('MỘT THÁNG LƯƠNG TỐI THIỂU', 'QUY RA TIỀN VIỆT'), cols=CR, moc=True,
      top='TRIỆU ĐỒNG · 168 GIỜ x LƯƠNG TỐI THIỂU AICHI x GIÁ MUA CHUYỂN KHOẢN VIETCOMBANK CÙNG KỲ · EM TỰ TÍNH',
      bars=[('Tháng 10/2020', 33.37, G_, 'khoảng 33,4 triệu'), ('Tháng 12/2024', 29.18, R_, 'khoảng 29,2 triệu'), ('Tháng 12/2026', 31.55, V_, 'khoảng 31,5 triệu')],
      say=("Quy ra tiền Việt theo cùng bảng giá, em tự tính. Năm hai nghìn không trăm hai mươi, một tháng như vậy được khoảng ba mươi ba triệu bốn trăm nghìn. "
           "Tháng Mười Hai năm hai nghìn không trăm hai mươi tư, lúc Tuấn mới sang, khoảng hai mươi chín triệu hai trăm nghìn. Nay khoảng ba mươi mốt triệu năm trăm nghìn.")),
 dict(k='giay', short=True, cap=('SO VỚI 10/2020', 'VẪN HỤT 1,8 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='MỘT THÁNG LƯƠNG TỐI THIỂU QUY RA ĐỒNG', so='168 giờ x lương tối thiểu Aichi x giá mua chuyển khoản Vietcombank · em tự tính', dau='EM TÍNH', dieu=[
        ('So với 10/2020 (33,4 triệu)', 'THẤP HƠN KHOẢNG 1,8 TRIỆU'), ('So với 12/2024 (29,2 triệu)', 'CAO HƠN KHOẢNG 2,4 TRIỆU'), ('Lương yên 927 lên 1.195', 'TĂNG KHOẢNG 29%')]),
      say=("Điều này nghĩa là gì với túi tiền anh chị? So với năm hai nghìn không trăm hai mươi, yên yếu đã ăn hết phần lương tăng. "
           "So với lúc Tuấn sang năm hai nghìn không trăm hai mươi tư, lương tối thiểu tăng nên một tháng quy ra vẫn nhiều hơn khoảng hai triệu bốn trăm nghìn, em tự tính.")),
 D3('pk', (LOAN, 'noi', 'worried'), (NAM, 'dienthoai', 'worried'), 'TỐI THỨ SÁU · NHÀ CHỊ LOAN', ('"LƯƠNG NÓ TĂNG', 'MÀ TIỀN VỀ VẪN THẾ À?"'),
    ("Tối thứ Sáu, Nam đọc cho mẹ nghe mấy con số. Chị Loan hỏi: lương nó tăng mà tiền về vẫn thế à? "
     "Nam bảo: anh Tuấn giữ mức gửi một trăm nghìn yên, phần tăng thì anh tiêu bên ấy. "
     "Chị Loan lật cuốn sổ nợ, khoanh tròn số còn phải trả.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Nhật tăng lãi suất là gì', cap=('BA LẦN TĂNG LÃI', 'TRONG NĂM 2026'), cols=CC, moc=True, giay=dict(
        tieu_de='LÃI SUẤT CHÍNH SÁCH CỦA NHẬT NĂM 2026', so='VnEconomy 16/6 và 18/12/2026 · Báo Đấu thầu 18/9/2026', dau='TIN THẬT', dieu=[
        ('Tháng 6/2026', 'LÊN KHOẢNG 1%'), ('Tháng 9/2026', 'LÊN 1,25%'), ('Ngày 18/12/2026', 'LÊN 1,5% · CAO NHẤT TỪ 1995')]),
      say=("Lãi suất chính sách là mức lãi gốc Ngân hàng Trung ương Nhật đặt cho tiền các ngân hàng vay nhau ngắn hạn. Nó lên thì lãi vay, lãi gửi ở Nhật dần lên theo. "
           "Năm nay Nhật đã tăng ba lần, lần thứ ba là thứ Sáu vừa rồi.")),
 dict(k='noti', cap=('TRƯỚC GIỜ CÔNG BỐ', 'YÊN CÓ LÚC YẾU QUÁ 162/USD'), cols=CR, moc=True, noti=dict(gio='20:45', ngay='Thứ Sáu 18/12', items=[
        ('Tin tức', 'Tóm tắt theo VnEconomy · 18/12/2026', 'Trong tuần, yên có lúc yếu quá 162 yên đổi 1 USD, lần đầu kể từ cuối tháng 7', R_),
        ('Ghi chú', 'Nam tự ghi', 'Số yên đổi 1 đô càng lớn thì yên càng yếu', V_)]),
      say=("Tối thứ Sáu, Nam đọc thêm: trong tuần trước cuộc họp, yên có lúc yếu tới mức hơn một trăm sáu mươi hai yên mới đổi được một đô la Mỹ, lần đầu kể từ cuối tháng Bảy. "
           "Số yên đổi một đô càng lớn, yên càng yếu.")),
 D3('cf', (NAM, 'noi', 'worried'), (THANG, 'noi', 'smile'), 'SÁNG THỨ BẢY · QUÁN NƯỚC ĐẦU LÀNG', ('"LÃI CAO THÌ AI CŨNG', 'MUỐN GIỮ YÊN CHỨ?"'),
    ("Sáng thứ Bảy, Nam ra quán hỏi anh Thắng: lãi bên ấy cao lên thì ai cũng muốn giữ yên để hưởng lãi, nên yên phải lên chứ? "
     "Thắng bảo: nghe thì đúng, nhưng có một lần trước đáng xem lại. "
     "Nam ghi lại chuyện gói tiền mặt.")),
 # ---- Chương 4
 dict(k='giay', ch='Chương 4 – Lần trước: năm 2024', cap=('THÁNG 3/2024', 'NHẬT BỎ LÃI SUẤT ÂM'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC – THÁNG 3/2024 (TIN CŨ)', so='VnEconomy 19/3/2024 · Reuters 19/3/2024', dau='LẦN TRƯỚC', dieu=[
        ('Ngày 19/3/2024', 'TỪ ÂM 0,1% LÊN KHOẢNG 0 ĐẾN 0,1%'), ('Lần tăng đầu tiên sau', '17 NĂM'), ('Ngày tăng lãi, yên', 'QUÁ 150 YÊN/USD')]),
      say=("Lần trước là tháng Ba năm hai nghìn không trăm hai mươi tư. Trước đó Nhật để lãi âm, tức ngân hàng gửi thêm tiền ở ngân hàng trung ương còn bị thu phí. "
           "Ngày mười chín tháng Ba, Nhật bỏ lãi âm, lần tăng lãi đầu tiên sau mười bảy năm.")),
 dict(k='giay', short=True, cap=('29/4/2024: YÊN CHẠM ĐÁY', 'YẾU NHẤT TỪ THÁNG 4/1990'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC – THÁNG 4/2024 (TIN CŨ)', so='Al Jazeera 29/4/2024', dau='LẦN TRƯỚC', dieu=[
        ('Ngày 29/4/2024', '160,17 YÊN ĐỔI 1 USD'), ('Yếu nhất kể từ', 'THÁNG 4/1990'), ('Cùng ngày bật lên', '155,01 YÊN ĐỔI 1 USD')]),
      say=("Ngày hai mươi chín tháng Tư, yên xuống tới khoảng một trăm sáu mươi yên một đô. Theo Al Jazeera, đó là mức yếu nhất kể từ tháng Tư năm một nghìn chín trăm chín mươi.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: yên đều yếu quá 150/USD', V_), ('Giống: Nhật tăng từng bước nhỏ', V_), ('Khác: lãi khoảng 0%, nay 1,5%', G_), ('Khác: 2024 lần đầu; 2026 lần 3', G_)],
      say=("Hai điểm giống. Cả hai lần, ngày tăng lãi, yên đều yếu hơn mốc một trăm năm mươi yên một đô. Và Nhật đều tăng từng bước nhỏ. "
           "Hai điểm khác. Năm ấy lãi chỉ nhích lên quanh không phần trăm, nay đã một phẩy năm phần trăm. "
           "Và năm ấy là lần đầu sau mười bảy năm, năm nay là lần thứ ba trong năm.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), (LOAN, 'noi', 'worried'), 'TRƯA THỨ BẢY · VĂN PHÒNG', ('"TIỀN CON GỬI VỀ', 'CÒN HỤT NỮA KHÔNG CHÁU?"'),
    ("Trưa thứ Bảy, Nam đưa mẹ lên văn phòng em. Chị Loan hỏi: tiền con gửi về còn hụt nữa không cháu? "
     "Em bảo: mình ghép ba chi tiết trước, theo thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (LOAN, 'noi', 'worried'), 'CHI TIẾT 1 · 161,5 LÀ YÊN ĐỔI 1 ĐÔ, KHÁC BẢNG GIÁ NGÂN HÀNG', ('CHI TIẾT 1: ĐỔI THEO GIÁ 9H30', 'SAU ĐÓ 161,5 YÊN ĐỔI 1 ĐÔ'),
    ("Chi tiết một, giờ trên tin nhắn: chín giờ bốn mươi. Tiền đổi theo bảng giá chín giờ rưỡi sáng, VietnamBiz ghi. Tin tăng lãi đến trước giờ trưa, Investing đưa lúc mười một giờ sáu phút. "
     "Tin ra rồi, yên có mạnh lên không? Theo VnEconomy, yên chỉ nhích lên chút ít rồi đi ngang quanh một trăm sáu mươi mốt phẩy năm yên một đô la. "
     "Lần trước, theo Reuters, ngày tăng lãi yên còn yếu đi. Vậy trong ngày thứ Sáu, tăng lãi chưa làm yên mạnh lên rõ. Còn sau này, em không đoán."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), (LOAN, 'noi', 'relief'), 'CHI TIẾT 2 · GÓI TIỀN MẶT', ('CHI TIẾT 2: YÊN TIỀN MẶT', 'NGÂN HÀNG MUA THẤP HƠN'),
    ("Chi tiết hai, gói tiền mặt mang hộ. Sáng thứ Sáu, Vietcombank mua yên chuyển khoản khoảng một trăm năm mươi bảy đồng, yên tiền mặt chỉ khoảng một trăm năm mươi lăm phẩy sáu đồng. "
     "Với một trăm nghìn yên, tiền mặt kém khoảng một trăm năm mươi bảy nghìn đồng, em tự tính, chưa kể rủi ro mang hộ. "
     "Phí chuyển bên Nhật mỗi công ty một khác, em không có số chung. Đổi ở chỗ không được phép là vi phạm.")),
 D3('vp', ('huy', 'chitay', 'smile'), (LOAN, 'noi', 'relief'), 'CHI TIẾT 3 · CHỮ "ĐỒNG" TRONG SỔ NỢ', ('CHI TIẾT 3: NỢ TÍNH BẰNG ĐỒNG', 'CHI PHÍ ĐI NHẬT 140,8 TRIỆU'),
    ("Chi tiết ba, chữ đồng trong sổ nợ. Lương Tuấn tính bằng yên, nợ của chị tính bằng đồng, yên yếu thì nợ không co lại. "
     "Theo khảo sát của Cục Thống kê với Tổ chức Di cư Quốc tế, năm ngoái đi Nhật tốn bình quân một trăm bốn mươi triệu tám trăm nghìn, cao nhất trong các nơi. Hơn nửa số người đi làm ở nước ngoài phải vay. "
     "Nên khoản nợ mới là chỗ cần tính trước."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'TÍNH PHẦN CÒN LẠI SAU NỢ'), cols=CC, moc=True,
      items=[('Tăng lãi chưa làm yên mạnh rõ', V_), ('Chuyển khoản được giá hơn', V_), ('Nợ bằng đồng không co theo yên', V_)],
      say=("Câu trả lời cho chị Loan: tiền về hụt vì yên yếu, và tin tăng lãi chưa đổi được điều ấy trong ngày. "
           "Thứ nhà chị tự quyết được là cách nhận tiền và cách trả nợ.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà chị Loan', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ CHỊ LOAN'), cols=CC, moc=True,
      cards=[('GỬI ĐỀU MỖI THÁNG', 'Biết trước, dễ trả nợ', 'Tỷ giá ngày nào hay ngày ấy'), ('HỎI TRẢ NỢ TRƯỚC HẠN', 'Bớt tiền lãi', 'Có thể mất phí trả trước'), ('GIỮ QUỸ DỰ PHÒNG Ở NHÀ', 'Đỡ khi tiền về hụt', 'Nợ trả chậm hơn chút')],
      say=("Nhà chị Loan có ba con đường. Một, gửi đều mỗi tháng, dễ trả nợ, tỷ giá ngày nào hay ngày ấy. "
           "Hai, hỏi trả nợ trước hạn để bớt lãi, có thể mất phí. Ba, để riêng một khoản dự phòng cho tháng tiền về hụt.")),
 dict(k='giay', cap=('NHÀ CHỊ LOAN THÁNG NÀY', 'TIỀN VỀ GẤP 1,4 LẦN KHOẢN CHI'), cols=CC, moc=True, giay=dict(
        tieu_de='TỜ TÍNH CỦA NAM (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định · em tự tính', dau='VÍ DỤ', dieu=[
        ('Tiền về tháng này', 'KHOẢNG 15,7 TRIỆU'), ('Trả nợ', 'KHOẢNG 4,5 TRIỆU'), ('Chi tiêu cần thiết của nhà', 'KHOẢNG 7 TRIỆU'), ('Tiền về chia khoản chi', 'KHOẢNG 1,4 LẦN')]),
      say=("Tối thứ Bảy, Nam viết ra giấy. Trả nợ bốn triệu năm trăm nghìn, chi tiêu cần thiết của nhà, em giả định, bảy triệu. "
           "Tiền về gấp khoảng một phẩy bốn lần khoản phải chi, em tự tính.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN VỀ GẤP MẤY LẦN KHOẢN CHI?'), cols=CC, moc=True,
      items=[('A. Gấp 2 lần trở lên', G_), ('B. Từ 1,2 đến dưới 2 lần', V_), ('C. Dưới 1,2 lần', R_)],
      say=("Phép thử cho nhà mình. Lấy tiền con gửi về tháng này, quy ra đồng. "
           "Chia cho tổng khoản trả nợ và chi tiêu cần thiết trong tháng. A, gấp hai lần trở lên. B, từ một phẩy hai đến dưới hai lần. "
           "C, dưới một phẩy hai lần, tức tiền về hụt thêm chút ít là thiếu. Nhà chị Loan ở B. Mốc này em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'KHI CON LÀM Ở NHẬT'), cols=CC, moc=True,
      items=[('Giá mua yên chuyển khoản', V_), ('Kỳ họp tới của Ngân hàng Nhật', V_), ('Lương tối thiểu Aichi mùa thu', V_)],
      say=("Ba điều nên theo dõi. Một, giá ngân hàng mua yên chuyển khoản ngày tiền về. "
           "Hai, kỳ họp tới của Ngân hàng Trung ương Nhật. Ba, lương tối thiểu mới ở tỉnh con làm, thường đổi vào mùa thu.")),
 dict(k='chat', cap=('"KHỎI GỬI TIỀN MẶT', 'CON CỨ CHUYỂN KHOẢN"'), cols=CC, moc=True, chat=dict(ten='Tuấn', tv='Đang hoạt động', gio='21:30', mau=G_, msgs=[
        ('me', 'Khỏi gửi tiền mặt theo người quen con ạ'),
        ('me', 'Mẹ để riêng 1 triệu mỗi tháng phòng tháng hụt'),
        ('Tuấn', 'Vâng, con cứ chuyển khoản đều mẹ nhé')]),
      say=("Tối thứ Bảy, chị Loan nhắn con: khỏi gửi tiền mặt theo người quen, cứ chuyển khoản. Mẹ để riêng một triệu mỗi tháng phòng tháng hụt. Tuấn đáp: vâng.")),
 D3('pk', (LOAN, 'noi', 'relief'), (NAM, 'noi', 'smile'), 'KẾT · NHÀ CHỊ LOAN', ('KHÔNG ĐOÁN ĐƯỢC TỶ GIÁ', 'NHƯNG BIẾT NHÀ MÌNH Ở MỨC NÀO'),
    ("Chị Loan cất cuốn sổ nợ, bảo Nam: mẹ không đoán được yên lên hay xuống, nhưng giờ mẹ biết nhà mình đang ở mức nào. "), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN VỀ GẤP MẤY LẦN KHOẢN CHI?'), cols=CC,
      say=("Tiền con gửi về tháng này gấp mấy lần khoản trả nợ và chi tiêu cần thiết của nhà anh chị? "
           "A, gấp hai lần trở lên. B, từ một phẩy hai đến dưới hai lần. Hay C, dưới một phẩy hai lần? Nhà nào ở C, anh chị sẽ để quỹ dự phòng, hay bàn với con mức gửi?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Tỷ Giá Yên: 12/10/2020 Đổi 214 Đồng, Nay Còn 157?'
MT = ("Tỷ giá yên: ngày 12/10/2020, Vietcombank mua yên chuyển khoản 214,29 đồng; sáng 18/12/2026 còn 157,15 đồng (VietnamBiz). Cùng 100.000 yên con gửi về, nay ít hơn khoảng 5,7 triệu đồng so với 12/10/2020, và ít hơn khoảng 410 nghìn đồng so với 18/12/2024 (161,28 đồng), lúc nhân vật mới sang Nhật. "
      "Đúng hôm ấy, Nhật Bản tăng lãi suất lên 1,5%, cao nhất kể từ năm 1995. Vậy tăng lãi có làm yên mạnh lên không? Chị Loan, 52 tuổi, trồng lúa ở Thái Bình, đang trả nợ khoản vay cho con trai là Tuấn, 27 tuổi, "
      "đi thực tập sinh xây dựng ở tỉnh Aichi. Ba chi tiết, một lần trước (Nhật bỏ lãi âm năm 2024) và một phép thử 5 phút. Video nói chuyện đã xảy ra, không dự báo tỷ giá; khoản vay, mức gửi, chi tiêu là ví dụ giả định.\n\n"
      "Nguồn số liệu:\n"
      "• VnEconomy 18/12/2026: Ngân hàng Trung ương Nhật (BOJ) tăng 0,25 điểm phần trăm, lãi suất chính sách lên 1,5%, cao nhất kể từ năm 1995, tỷ lệ phiếu 7–2; năm 2026 đã tăng vào tháng 6 và tháng 9; trong tuần yên có lúc yếu quá 162 yên/USD, lần đầu kể từ cuối tháng 7; sau quyết định yên tăng nhẹ, giao dịch quanh 161,5 yên/USD. Investing.com (bản tiếng Việt) 11:06 18/12/2026: BOJ nâng lãi suất lên 1,5%, cao nhất kể từ 1995; yên gần như đi ngang ở 161,49 yên/USD sau khi tăng ngay sau quyết định\n"
      "• VnEconomy 16/6/2026: BOJ nâng lãi suất lên khoảng 1%. Báo Đấu thầu 18/9/2026: từ 1% lên 1,25%\n"
      "• Bảng tỷ giá Vietcombank, giá mua chuyển khoản (đồng/yên): VietnamBiz 12/10/2020: 214,29 (https://vietnambiz.vn/ty-gia-ngoai-te-ngay-12-10-vietcombank-tang-gia-yen-nhat-nhan-dan-te-bang-anh-20201012095236189.htm); VietnamBiz 18/12/2024, bản đăng lại trên DNSE: 161,28 (https://www.dnse.com.vn/senses/tin-tuc/ty-gia-ngoai-te-ngay-1812-bang-anh-yen-nhat-phuc-hoi-34044341); VietnamBiz 18/12/2026, khảo sát 9h30: 157,15, giá mua tiền mặt 155,58 (https://vietnambiz.vn/ty-gia-vietcombank-hom-nay-1812-usd-giam-nhe-euro-vot-tang-hon-100-dong-2026121893542368.htm)\n"
      "• Cục Lao động tỉnh Aichi (Bộ Y tế, Lao động và Phúc lợi Nhật): lương tối thiểu Aichi 927 yên/giờ từ 1/10/2020; 1.077 yên từ 1/10/2024; 1.195 yên từ 1/10/2026\n"
      "• CafeF 3/2/2026 (Bộ Y tế, Lao động và Phúc lợi Nhật, số đến tháng 10/2025): lao động Việt Nam tại Nhật khoảng 600.000 người, đông nhất, chiếm 23,6% lao động nước ngoài\n"
      "• VnEconomy 8/9/2026 (Cục Thống kê – IOM, số năm 2025): chi phí đi làm việc ở Nhật bình quân 140,8 triệu đồng, cao nhất các thị trường, RCI 5,3; 53,9% người lao động đã vay tiền\n"
      "• Lần trước – VnEconomy 19/3/2024: BOJ chấm dứt lãi suất âm, từ -0,1% lên khoảng 0–0,1%, lần tăng đầu tiên sau 17 năm. Reuters 19/3/2024: yên giảm, quá 150 yên/USD. Al Jazeera 29/4/2024: yên xuống 160,17 yên/USD, yếu nhất kể từ tháng 4/1990, rồi bật lên 155,01\n"
      "• Em tự tính: 100.000 yên × 157,15 ≈ 15,7 triệu; × 214,29 ≈ 21,4 triệu; × 161,28 ≈ 16,1 triệu (nay ít hơn ≈ 413 nghìn); 157,15 ÷ 214,29 ≈ giảm 27%. Một tháng lương tối thiểu giả định 168 giờ (8 giờ × 21 ngày, chưa tăng ca, trước thuế, bảo hiểm): 2020: 927 × 168 = 155.736 yên × 214,29 ≈ 33,4 triệu; 12/2024: 1.077 × 168 = 180.936 yên × 161,28 ≈ 29,2 triệu; 12/2026: 1.195 × 168 = 200.760 yên × 157,15 ≈ 31,5 triệu, thấp hơn 2020 khoảng 1,8 triệu nhưng cao hơn 12/2024 khoảng 2,4 triệu; lương yên tăng khoảng 29% so với 2020. Tiền mặt so với chuyển khoản: (157,15 − 155,58) × 100.000 ≈ 157.000 đồng. Ví dụ giả định nhà chị Loan: ngân hàng đổi đúng giá mua chuyển khoản Vietcombank sáng 18/12; trả nợ 4,5 triệu, chi tiêu 7 triệu mỗi tháng; 15,7 ÷ 11,5 ≈ 1,37 lần. Mốc A/B/C (1,2 và 2 lần) là mốc tự đặt để soi.\n\n"
      "Tỷ giá, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính khoản vay, dòng tiền gia đình có người làm ở nước ngoài: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-20', gio_goi_y='12:00', gio='12:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 20/12 đã đủ thì chuyển 21/12 12:00 (tin BOJ 18/12 còn nóng trong tuần)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['tỷ giá yên', 'tỷ giá yên hôm nay', 'Nhật tăng lãi suất', 'BOJ tăng lãi suất', 'lương thực tập sinh Nhật', 'lương tối thiểu Aichi', 'xuất khẩu lao động Nhật Bản', 'kiều hối Nhật Bản', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['927 YÊN/GIỜ', 'LÊN 1.195???'], badge='LƯƠNG TỐI THIỂU AICHI', bia_anh=HN,
    bia_hook_b=['NHẬT TĂNG LÃI', 'YÊN CÓ LÊN???'], badge_b='LÃI NHẬT 1,5% 18/12',
    bia_hook_c=['TIỀN CON GỬI', 'HỤT VÌ ĐÂU???'], badge_c='MẸ TRẢ NỢ ĐI NHẬT',
    reel_hook='TỶ GIÁ YÊN 214 ĐỒNG|NAY CÒN 157???',
    fb_post=("Ngày 12/10/2020, Vietcombank mua 1 yên chuyển khoản 214,29 đồng; sáng 18/12/2026 còn 157,15 đồng (VietnamBiz).\n"
             "👉 Cùng 100.000 yên con gửi về, nay ít hơn khoảng 5,7 triệu so với 12/10/2020, ít hơn khoảng 410 nghìn so với 18/12/2024 (em tự tính)\n👉 18/12/2026, Nhật tăng lãi suất lên 1,5%, cao nhất kể từ 1995 (VnEconomy)\n"
             "Tiền con gửi về tháng này gấp mấy lần khoản trả nợ và chi tiêu của nhà anh chị?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: TỶ GIÁ YÊN 214 CÒN 157, NHẬT TĂNG LÃI 1,5%% (NV1 19/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    print('cảnh điện thoại/giấy: %d/%d' % (sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay')), len(S)))
    bc = {}
    for c in S:
        if c['k'] == '3d': bc[c['set']] = bc.get(c['set'], 0) + len(c['say'].split())
    print('BỐI CẢNH 3D:', {k: '%.1f%%' % (100 * v / t3) for k, v in bc.items()}, '| số bối cảnh', len(bc), '| pk', 'OK' if bc.get('phongkhach', 0) <= 0.25 * t3 else 'QUÁ 25%')
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
