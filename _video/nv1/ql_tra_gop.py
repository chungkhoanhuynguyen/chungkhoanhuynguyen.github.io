# -*- coding: utf-8 -*-
# NV1 4/12/2026 04:04 – VIDEO DÀI kênh chính "Trả góp lãi 0%, lãi thẻ có nơi gần 48%/năm: trễ một kỳ mất gì?" (đăng 7/12/2026 20:00)
# Đề: mùa mua sắm cuối năm/Tết – trả góp 0% qua thẻ, mua trước trả sau; quy định mới về cho vay; dư nợ, nợ xấu công ty tài chính; lần trước 2023.
# Nguồn (mở trang gốc 4/12/2026; trang không mở được thì đọc toàn văn qua kho tin WiData):
#  - CafeF 9/11/2026 (theo Thời báo Ngân hàng, mục hỏi đáp): trả góp 0% qua thẻ có thể có phí chuyển đổi, ví dụ 3% giá trị giao dịch – điện thoại 20 triệu trả 6 tháng thêm 600.000đ;
#    trả chậm có thể chịu lãi và phí theo thỏa thuận; tất toán trước hạn cũng có thể có phí. Không nêu tên ngân hàng.
#  - CafeF 27/11/2025 (theo An ninh tiền tệ): lãi suất thẻ tín dụng khoảng 25–35%/năm; trễ trên 10 ngày có thể bị xếp nhóm cần chú ý.
#  - CafeF 28/9/2026: một ngân hàng tăng lãi suất loạt thẻ, cao nhất 3,99%/tháng, tương đương 47,88%/năm (video KHÔNG nêu tên ngân hàng).
#  - CafeF 12/4/2025 (theo An ninh tiền tệ): trả tối thiểu thì phần còn lại vẫn bị tính lãi; tối thiểu khoảng 5% (chỉ dùng ý, không dùng số trong lời).
#  - Thông tư 31/2024/TT-NHNN, Điều 10: nhóm 1 quá hạn dưới 10 ngày; nhóm 2 (cần chú ý) quá hạn 10–90 ngày; nợ xấu = nhóm 3–5 (từ 91 ngày).
#  - Znews 5/7/2026 + VNBA 1/7/2026: Thông tư 29/2026/TT-NHNN, hiệu lực 15/8/2026: BỎ trần 100 triệu dư nợ vay online, TCTD tự đặt giới hạn dư nợ từng khách (nới, không siết);
#    nợ quá hạn thu gốc trước, lãi sau; khoản vay giá trị nhỏ tối đa 400 triệu (quỹ tín dụng nhân dân 200 triệu). (Sửa sau chấm chéo 4/12.)
#  - CafeF 5/10/2026 (theo An ninh tiền tệ; hội thảo CLB Tài chính tiêu dùng – VNBA 2/10/2026): khối công ty tài chính tiêu dùng – dư nợ cho vay đời sống và thẻ
#    gần 185 nghìn tỷ, +13,37% so cùng kỳ (đoạn số liệu "tính đến tháng 8/2026"), trong đó thẻ hơn 51 nghìn tỷ; FiinGroup: nợ xấu 11,2% năm 2023 xuống 7,2% năm 2025.
#  - MarketTimes 21/11/2026 (VIS Rating): nợ xấu toàn ngành ngân hàng 2,3% 9 tháng 2026 (2,2% cuối quý II); vay mua nhà, vay tiêu dùng, SME là nguồn góp chính vào mức tăng.
#  - Thị trường Tài chính Tiền tệ 6/10/2026 (báo cáo 9 tháng của doanh nghiệp; MarketTimes 14/10/2026 cũng đưa): ở một nhà bán lẻ điện thoại – điện máy lớn (số toàn công ty), bán trả chậm tăng 50%, chiếm 38% doanh thu (video không nêu tên).
#  - Lần trước – VnExpress 31/10/2023 (Tổng thư ký Hiệp hội Ngân hàng, hội thảo "Gỡ khó cho vay tiêu dùng"): dư nợ 16 công ty tài chính
#    giảm hơn 30% (lời đọc chỉ dùng mức giảm, không ghép 2 mốc); FiinGroup: nợ xấu nhóm công ty tài chính 10,7% cuối 2022 lên 12,5% cuối 6/2023; hội nhóm rủ nhau "bùng nợ".
#    CafeF 31/10/2023 (theo Nhịp sống thị trường): GDP 9 tháng 2023 tăng 4,24%; có công ty tài chính nợ xấu tới 20%.
# Em tự tính (python): phí 3% × 20 triệu = 600 nghìn; trả 6 kỳ 3,333 triệu + phí 600 nghìn → lãi suất thực tế quy năm khoảng 10,4–10,5% (IRR, phí trả kỳ đầu hoặc trả ngay);
#   ba kỳ: 3,333 + 1,5 + 1,0 = 5,833 triệu/tháng; 5,833/14 = 41,7% lương; trễ kỳ thẻ 20 ngày, lãi giả định 30%/năm chỉ trên kỳ trễ:
#   3,333 × 30% × 20/365 ≈ 55 nghìn (với 47,88%: ≈ 87 nghìn), chưa kể phí chậm thanh toán (tùy biểu phí, không giả định).
# Mai, Tuấn, chú Ba là nhân vật hư cấu; mọi số nhà Mai là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH"): lương 14 triệu về ngày 10; hạn thẻ ngày 5; ví trả sau hạn ngày 1;
#   điện thoại 20 triệu (thẻ, 0%, 6 kỳ, phí 3%); đồ Tết 4,5 triệu (mua trước trả sau, 3 kỳ 1,5 triệu); máy lọc không khí 9 triệu (công ty tài chính, 0%, 9 kỳ 1 triệu).
#   Mốc A/B/C (tổng kỳ trả góp dưới 20% / 20–35% / trên 35% lương hoặc hạn trả trước ngày lương) là mốc tự đặt. Mốc truyện 27/11–5/12/2026; tháng 2/2027 chỉ là phép tính giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261204_0404'
KEY = 'CH0712TG'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('TRẢ GÓP LÃI 0%', 'LÃI THẺ CÓ NƠI GẦN 48%/NĂM'), cols=CR, noti=dict(gio='21:05', ngay='Thứ Sáu 27/11', items=[
        ('Thẻ tín dụng', 'Giao dịch thành công', 'Điện thoại 20.000.000đ · Trả góp 0% 6 kỳ · Phí chuyển đổi 3%', V_),
        ('Tin tức', 'Tóm tắt theo CafeF · 28/9/2026', 'Một ngân hàng tăng lãi suất thẻ tín dụng, cao nhất 47,88%/năm', R_)]),
      say=("Trả góp không lãi, nhưng lãi thẻ tín dụng có nơi đã gần bốn mươi tám phần trăm mỗi năm. "
           "Tối thứ Sáu cuối tháng mười một, chị Mai quẹt thẻ mua chiếc điện thoại hai mươi triệu, trả góp không lãi. "
           "Chị chỉ đọc dòng chữ to. Dòng chữ nhỏ bên dưới, chị lướt qua.")),
 dict(k='bignum', short=True, anh=HCM, cap=('CỨ 100 ĐỒNG DOANH THU', 'CÓ 38 ĐỒNG MUA TRẢ CHẬM'), cols=CC,
      value=38, fmt='{:,.0f}', unit='%', top='TỶ TRỌNG DOANH THU BÁN TRẢ CHẬM, 9 THÁNG 2026 · MỘT NHÀ BÁN LẺ ĐIỆN THOẠI, ĐIỆN MÁY LỚN',
      sub='Báo cáo doanh nghiệp, theo Thị trường Tài chính Tiền tệ 6/10/2026 · tăng 50%', col=V_,
      say=("Ở một nhà bán lẻ điện thoại, điện máy lớn, cứ một trăm đồng doanh thu chín tháng năm nay có ba mươi tám đồng là khách mua trả chậm. "
           "Cuối phim có một phép thử năm phút.")),
 D3('pk', ('trang', 'dienthoai', 'smile'), ('hung', 'noi', 'worried'), 'TỐI THỨ SÁU · PHÒNG KHÁCH', ('ĐIỆN THOẠI MỚI', 'CHƯA TRẢ ĐỒNG NÀO'),
    ("Em, Huy Nguyễn, kể chuyện chị Mai. Nhân vật hư cấu, số liệu thật. Mai ba mươi mốt tuổi, làm văn phòng ở Thành phố Hồ Chí Minh. "
     "Chồng chị, anh Tuấn, hỏi giá máy. Mai cười: chưa mất đồng nào, mỗi tháng góp một ít, lãi không phần trăm.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng chữ nhỏ trên màn hình', V_), ('2. Hai ngày ghi trên lịch', V_), ('3. Ba khoản góp nho nhỏ', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, dòng chữ nhỏ trên màn hình lúc thanh toán. "
           "Hai, hai ngày Mai khoanh đỏ trên tờ lịch treo tường. Ba, những khoản góp nho nhỏ.")),
 # ---- Chương 1
 dict(k='noti', ch='Chương 1 – Một tuần, ba khoản trả góp', cap=('KHOẢN 2: ĐỒ TẾT', 'MUA TRƯỚC, TRẢ SAU 3 KỲ'), cols=CC, moc=True, noti=dict(gio='22:40', ngay='Chủ nhật 29/11', items=[
        ('Ví trả sau', 'Đặt hàng thành công', 'Giỏ quà Tết, áo dài: 4.500.000đ · Chia 3 kỳ · Hạn mỗi kỳ ngày 1', V_),
        ('Ví trả sau', 'Ưu đãi', 'Hạn mức còn lại đủ cho đơn tiếp theo', G_)]),
      say=("Hai hôm sau, Mai đặt giỏ quà Tết và bộ áo dài, tổng bốn triệu rưỡi. "
           "Chị chọn mua trước trả sau trên ví điện tử, chia ba kỳ. Mua trước trả sau nghĩa là có người trả cửa hàng trước, người mua trả lại dần, tức là một khoản vay nhỏ.")),
 dict(k='chat', cap=('KHOẢN 3: MÁY LỌC KHÔNG KHÍ', '"GÓP 1 TRIỆU, CHẲNG ĐÁNG GÌ"'), cols=CC, moc=True, chat=dict(ten='Nhóm Zalo Phòng kế toán', tv='12 thành viên', gio='12:20', mau=V_, msgs=[
        ('Đồng nghiệp', 'Máy lọc không khí đang trả góp 0%'),
        ('Đồng nghiệp', 'Mỗi tháng có 1 triệu, chẳng đáng gì'),
        ('me', 'Vậy em lấy một cái luôn')]),
      say=("Thứ Ba, nhóm Zalo công ty rủ mua máy lọc không khí chín triệu, trả góp không phần trăm qua công ty tài chính, tức công ty chuyên cho vay mua sắm, tiêu dùng. "
           "Một đồng nghiệp nhắn: mỗi tháng có một triệu, chẳng đáng gì.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'smile'), 'TỐI THỨ BA 1/12 · PHÒNG KHÁCH', ('"KHOẢN NÀO CŨNG NHẸ', 'ĐẾN THƯỞNG TẾT LÀ XONG"'),
    ("Tối đó, Tuấn nhìn ba tờ hóa đơn, hỏi mỗi tháng góp tổng bao nhiêu. Mai bảo chưa cộng, nhưng khoản nào cũng nhẹ, đến lúc có thưởng Tết thì trả gọn. "
     "Tuấn không nói gì. Anh lật tờ lịch sang tháng sau, rồi thêm một tờ nữa."), nguoc=True),
 dict(k='giay', cap=('3 KHOẢN TRẢ GÓP CỦA MAI', 'MỖI KHOẢN ĐỀU NHẸ'), cols=CC, moc=True, giay=dict(
        tieu_de='BA KHOẢN TRẢ GÓP CỦA MAI (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · lương Mai 14 triệu mỗi tháng', dau='VÍ DỤ', dieu=[
        ('Điện thoại 20 triệu, thẻ tín dụng', '6 KỲ · 0%'), ('Đồ Tết 4,5 triệu, ví trả sau', '3 KỲ · 1,5 TRIỆU'), ('Máy lọc 9 triệu, công ty tài chính', '9 KỲ · 1 TRIỆU'), ('Thưởng Tết dự tính', 'CHƯA THÔNG BÁO')]),
      say=("Em giả định ba khoản ấy thế này. Điện thoại góp qua thẻ sáu kỳ, đồ Tết ba kỳ, máy lọc chín kỳ. "
           "Lương Mai mười bốn triệu mỗi tháng. Còn tiền thưởng Tết thì công ty chưa thông báo.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Lãi không phần trăm, nhưng có phí', cap=('LÃI 0%', 'NHƯNG CÓ THỂ CÓ PHÍ'), cols=CR, moc=True, giay=dict(
        tieu_de='TRẢ GÓP 0% QUA THẺ: KHOẢN PHÍ NÊN HỎI', so='Hỏi đáp, CafeF 9/11/2026 (theo Thời báo Ngân hàng)', dau='TIN THẬT', dieu=[
        ('Lãi suất trả góp', '0%'), ('Phí chuyển đổi trả góp', 'CÓ THỂ VÀI PHẦN TRĂM'), ('Mức phí', 'MỖI NƠI MỘT KHÁC'), ('Trả hết trước hạn', 'CÓ THỂ MẤT PHÍ')]),
      say=("Phí chuyển đổi trả góp là khoản thu khi biến một lần quẹt thẻ thành nhiều kỳ trả. "
           "Theo Thời báo Ngân hàng, CafeF đăng lại, phí này có thể tới vài phần trăm giá trị món hàng, mỗi nơi một khác.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('trang', 'noi', 'worried'), 'SÁNG THỨ TƯ · QUÁN NƯỚC', ('"KHÔNG PHẦN TRĂM THÌ AI', 'CHO KHÔNG BAO GIỜ?"'),
    ("Sáng thứ Tư, Mai ra quán nước đầu hẻm. Chú Ba hàng xóm, hai chục năm bán điện máy, nghe chuyện thì cười: không phần trăm thì có ai cho không bao giờ. "
     "Mai cãi: nhưng trả đúng hạn thì đâu mất thêm đồng lãi nào. Chú Ba gật gù, rồi hỏi: tháng nào lương về chậm thì con trả bằng gì?")),
 dict(k='noti', cap=('NĂM NGOÁI: 25 ĐẾN 35%/NĂM', 'NĂM NAY CÓ NƠI GẦN 48%'), cols=CR, moc=True, noti=dict(gio='07:15', ngay='Thứ Tư 2/12', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 27/11/2025', 'Lãi suất thẻ tín dụng khoảng 25–35%/năm khi không trả đủ', V_),
        ('Tin tức', 'Tóm tắt theo CafeF · 28/9/2026', 'Một ngân hàng tăng lãi thẻ, cao nhất 47,88%/năm', R_)]),
      say=("Chú Ba mở điện thoại cho Mai xem. Năm ngoái, lãi thẻ phổ biến khoảng hai mươi lăm đến ba mươi lăm phần trăm mỗi năm, áp vào phần không trả đủ đúng hạn. "
           "Năm nay, có nơi đã lên gần bốn mươi tám phần trăm.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Trễ một kỳ thì sao?', cap=('TRỄ DƯỚI 10 NGÀY: NHÓM 1', 'TỪ 10 NGÀY: NHÓM 2'), cols=CR, moc=True, giay=dict(
        tieu_de='PHÂN LOẠI NỢ THEO SỐ NGÀY QUÁ HẠN', so='Thông tư 31/2024/TT-NHNN, Điều 10', dau='QUY ĐỊNH', dieu=[
        ('Quá hạn dưới 10 ngày', 'NHÓM 1 · ĐỦ TIÊU CHUẨN'), ('Quá hạn 10 đến 90 ngày', 'NHÓM 2 · CẦN CHÚ Ý'), ('Quá hạn từ 91 ngày', 'NHÓM 3 TRỞ LÊN · NỢ XẤU'), ('Ghi vào', 'LỊCH SỬ TÍN DỤNG')]),
      say=("Trễ một kỳ thì sao? Theo quy định của Ngân hàng Nhà nước, quá hạn dưới mười ngày vẫn ở nhóm một. "
           "Từ mười ngày bị xếp nhóm hai, gọi là nợ cần chú ý. Từ chín mươi mốt ngày là nợ xấu. Nhóm nợ nằm trong lịch sử tín dụng, tức sổ ghi vay trả của mỗi người ở Trung tâm Thông tin tín dụng.")),
 dict(k='giay', cap=('TỪ 15/8/2026: BỎ TRẦN 100 TRIỆU', 'VAY ONLINE, NƠI CHO VAY TỰ ĐẶT'), cols=CC, moc=True, giay=dict(
        tieu_de='THÔNG TƯ 29/2026/TT-NHNN · HIỆU LỰC 15/8/2026', so='Znews 5/7/2026 · Hiệp hội Ngân hàng (VNBA) 1/7/2026', dau='TIN THẬT', dieu=[
        ('Trần vay online 100 triệu', 'BỎ'), ('Hạn mức vay online mỗi khách', 'NƠI CHO VAY TỰ ĐẶT'), ('Nợ đã quá hạn', 'THU GỐC TRƯỚC, LÃI SAU'), ('Khoản vay giá trị nhỏ', 'TỐI ĐA 400 TRIỆU')]),
      say=("Quy định mới nhất về cho vay em tìm được là Thông tư hai mươi chín, hiệu lực từ giữa tháng tám. "
           "Trần một trăm triệu với khoản vay qua điện thoại được bỏ, nơi cho vay tự đặt hạn mức cho từng khách. Tức là cửa vay online rộng hơn, không hẹp đi.")),
 dict(k='noti', cap=('"HẠN MỨC TRẢ SAU', 'ĐÃ ĐƯỢC NÂNG LÊN"'), cols=CR, moc=True, noti=dict(gio='21:30', ngay='Thứ Tư 2/12', items=[
        ('Ví trả sau', 'Thông báo', 'Hạn mức trả sau đã được nâng lên. Mua sắm Tết ngay!', V_),
        ('Ví trả sau', 'Nhắc lịch', 'Kỳ 1 đơn giỏ quà Tết: hạn ngày 1 tháng sau', R_)]),
      say=("Tối đó, ví điện tử báo hạn mức trả sau của Mai vừa được nâng. "
           "Mai hỏi chồng: nếu lỡ vào nhóm hai, có xóa được không?")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ TƯ · PHÒNG KHÁCH', ('"MỘT THÁNG TRỄ', 'CHẮC CŨNG CHẲNG SAO"'),
    ("Tuấn không biết trả lời. Anh chỉ hỏi lại: nếu tháng hai thưởng chưa về thì sao? "
     "Mai bảo trễ vài hôm chắc cũng chẳng sao. Rồi chị nhìn lên tờ lịch treo tường, nơi chị đã khoanh đỏ hai ngày, và im lặng."), nguoc=True),
 dict(k='call', cap=('"THƯỞNG TẾT NĂM NAY', 'CÓ THỂ DỜI SANG THÁNG 2"'), cols=CR, moc=True, call=dict(ten='Chị Hạnh (nhân sự)', phu='Đang gọi', mau=R_, loi=[
        'Phương án thưởng chưa chốt', 'Có thể dời sang tháng 2', 'Em đừng tính trước nhé']),
      say=("Chiều thứ Năm, chị Hạnh bên nhân sự gọi riêng cho Mai, cũng là nhân vật hư cấu. Phương án thưởng Tết chưa chốt, có thể dời sang tháng hai. "
           "Chị Hạnh dặn: em đừng tính trước nhé.")),
 dict(k='giay', short=True, cap=('NẾU THẺ TRỄ 20 NGÀY', 'LÃI THÊM KHOẢNG 55 NGHÌN'), cols=CR, moc=True, giay=dict(
        tieu_de='NẾU THÁNG 2 TRỄ KỲ THẺ (VÍ DỤ GIẢ ĐỊNH)', so='Em tự tính · chỉ tính trên kỳ trễ · chưa kể phí chậm trả', dau='VÍ DỤ', dieu=[
        ('Kỳ điện thoại tháng 2', 'HƠN 3,3 TRIỆU'), ('Trễ đến khi có thưởng', '20 NGÀY'), ('Lãi giả định 30% mỗi năm', 'KHOẢNG 55 NGHÌN'), ('Nhóm nợ', 'NHÓM 2 · CẦN CHÚ Ý')]),
      say=("Giả định tháng hai thưởng về muộn, kỳ điện thoại trễ hai mươi ngày. Em tính đơn giản trên kỳ trễ, thêm khoảng năm mươi lăm nghìn đồng tiền lãi. "
           "Ngoài tiền lãi, theo CafeF, trả chậm còn có thể chịu lãi và phí theo thỏa thuận với ngân hàng. Hỏi kỹ biểu phí. "
           "Cái đắt hơn tiền lãi là khoản ấy rơi vào nhóm hai.")),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Lần trước: năm 2023', cap=('"NĂM 2023 CHÚ THẤY', 'NHIỀU NGƯỜI BỎ GÓP"'), cols=CC, moc=True, call=dict(ten='Chú Ba (hàng xóm)', phu='Đang gọi', mau=V_, loi=[
        'Năm 2023 cửa hàng chú vắng hẳn', 'Khách cũ nhiều người bỏ góp', 'Công ty tài chính siết lại']),
      say=("Tối đó chú Ba gọi sang, kể chuyện năm hai nghìn không trăm hai mươi ba. Cửa hàng của chú vắng hẳn, nhiều khách cũ bỏ góp giữa chừng. "
           "Chú Ba là nhân vật hư cấu, nhưng con số năm ấy thì có thật.")),
 dict(k='giay', short=True, cap=('NỢ XẤU CÔNG TY TÀI CHÍNH', '10,7% LÊN 12,5%'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (NĂM 2023)', so='Hiệp hội Ngân hàng, FiinGroup · theo VnExpress 31/10/2023', dau='LẦN TRƯỚC', dieu=[
        ('Nợ xấu công ty tài chính cuối 2022', '10,7%'), ('Cuối tháng 6/2023', '12,5%'), ('Dư nợ 16 công ty tài chính', 'GIẢM HƠN 30%'), ('Theo', 'TỔNG THƯ KÝ HIỆP HỘI NGÂN HÀNG')]),
      say=("Tỷ lệ nợ xấu là cứ một trăm đồng cho vay có bao nhiêu đồng quá hạn từ chín mươi mốt ngày. Theo FiinGroup, một công ty dữ liệu tài chính, tỷ lệ này ở các công ty tài chính từ mười phẩy bảy lên mười hai phẩy năm phần trăm chỉ trong nửa năm.")),
 dict(k='noti', cap=('2023: KINH TẾ CHẬM LẠI', 'CÓ NHÓM RỦ NHAU "BÙNG NỢ"'), cols=CR, moc=True, noti=dict(gio='20:30', ngay='Thứ Năm 3/12', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 31/10/2023', 'GDP 9 tháng 2023 tăng 4,24%; có công ty tài chính nợ xấu tới 20%', V_),
        ('Tin tức', 'Tóm tắt theo VnExpress · 31/10/2023', 'Hội nhóm trên mạng rủ nhau "bùng nợ" vay tiêu dùng', R_)]),
      say=("Năm ấy kinh tế chậm lại, tăng trưởng chín tháng chỉ khoảng bốn phẩy hai phần trăm. Theo Tổng thư ký Hiệp hội Ngân hàng, dư nợ của mười sáu công ty tài chính giảm hơn ba mươi phần trăm. Báo chí còn ghi nhận hội nhóm trên mạng rủ nhau bùng nợ.")),
 D3('cf', ('cuong', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'SÁNG THỨ SÁU · QUÁN NƯỚC', ('"BÙNG TƯỞNG KHÔNG MẤT TIỀN', 'NHƯNG TÊN NẰM LẠI SỔ NỢ"'),
    ("Sáng hôm sau ở quán nước, chú Ba kể thêm. Mấy khách bùng nợ năm ấy, giờ đi vay đều bị hỏi lại chuyện cũ. "
     "Chú bảo: bùng thì tưởng không mất tiền, nhưng tên mình nằm lại trong lịch sử nợ. Mai nghe mà nhớ đến hai chữ nhóm hai.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: nợ xấu NH 2,2% lên 2,3%', V_), ('Giống: trả bằng thu nhập chưa có', V_), ('Khác: nợ xấu CTTC 11,2% về 7,2%', G_), ('Khác: quá hạn thu gốc trước', G_)],
      say=("So với lần trước, hai điểm giống. Theo VIS Rating, một công ty xếp hạng tín nhiệm, nợ xấu ngân hàng đang đi lên, vay tiêu dùng là một trong các nguồn góp chính. Và nhiều khoản góp trông vào thu nhập chưa về. "
           "Hai điểm khác. Theo FiinGroup, nợ xấu công ty tài chính từ mười một phẩy hai phần trăm năm hai nghìn không trăm hai mươi ba đã về bảy phẩy hai phần trăm năm ngoái. "
           "Và nợ quá hạn nay thu gốc trước, tức tiền trả vào trừ tiền vay trước, phần bị tính lãi giảm nhanh hơn.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHIỀU THỨ SÁU 4/12 · VĂN PHÒNG', ('"EM CÓ BA KHOẢN GÓP', 'NÊN TRẢ KHOẢN NÀO TRƯỚC?"'),
    ("Chiều thứ Sáu, Mai ghé văn phòng em. Chị hỏi hai câu: nhóm hai có xóa được không, và nếu thiếu tiền thì trả khoản nào trước? "
     "Câu thứ nhất: trả xong thì hết nợ, nhưng việc từng trễ vẫn nằm lại trong lịch sử tín dụng một thời gian. Còn trả khoản nào trước, cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG CHỮ NHỎ', ('CHI TIẾT 1: PHÍ CHUYỂN ĐỔI 3%', 'LÃI 0% CHƯA PHẢI MIỄN PHÍ'),
    ("Chi tiết một, dòng chữ nhỏ trên màn hình: phí chuyển đổi ba phần trăm. Với chiếc máy hai mươi triệu, đó là sáu trăm nghìn đồng, trùng ví dụ CafeF đăng đầu tháng mười một. "
     "Chị không bị lừa, chị chỉ chưa đọc hết."), nguoc=True),
 dict(k='bignum', short=True, anh=HCM, cap=('LÃI 0% CỘNG PHÍ 3%', 'GẦN NHƯ VAY 10%/NĂM'), cols=CR, moc=True,
      value=10.4, fmt='{:,.1f}', unit='%/NĂM', top='LÃI SUẤT THỰC TẾ QUY NĂM KHI TRẢ GÓP 6 THÁNG, PHÍ 3% · EM TỰ TÍNH',
      sub='Vay 20 triệu, trả 6 kỳ đều, phí 600 nghìn · ví dụ giả định · phí 3%: CafeF 9/11/2026', col=R_,
      say=("Em quy ra lãi một năm, tức là coi khoản phí như tiền lãi rồi tính cho đủ mười hai tháng: gần như vay với lãi khoảng mười phần trăm mỗi năm. "
           "Không phần trăm là lãi suất, chưa chắc là chi phí.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHI TIẾT 2 · HAI NGÀY TRÊN LỊCH', ('CHI TIẾT 2: HẠN TRẢ NGÀY 5', 'LƯƠNG VỀ NGÀY 10'),
    ("Chi tiết hai, hai ngày khoanh đỏ trên lịch. Hạn trả thẻ, tức ngày cuối phải trả số tiền trên bảng sao kê ngân hàng gửi mỗi tháng, là ngày năm. Lương về ngày mười. Ví trả sau còn hạn ngày một, sớm hơn nữa. "
     "Nếu phải chờ thêm tiền thưởng, trễ từ mười ngày là khoản ấy sang nhóm hai.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 3 · BA KHOẢN NHỎ', ('CHI TIẾT 3: BA KHOẢN NHỎ', 'CỘNG LẠI HƠN 5,8 TRIỆU'),
    ("Chi tiết ba, những khoản nho nhỏ. Cộng lại hơn năm triệu tám trăm nghìn đồng mỗi tháng, khoảng bốn mươi hai phần trăm lương của chị."), nguoc=True),
 dict(k='bignum', anh=HCM, cap=('NHỮNG KHOẢN NHỎ CỘNG LẠI', 'GẦN 185 NGHÌN TỶ'), cols=CC, moc=True,
      value=185, fmt='{:,.0f}', unit=' NGHÌN TỶ', top='DƯ NỢ CHO VAY ĐỜI SỐNG VÀ THẺ CỦA KHỐI CÔNG TY TÀI CHÍNH TIÊU DÙNG · THÁNG 8/2026',
      sub='Tăng 13,37% so với cùng kỳ · theo CafeF 5/10/2026 (hội thảo VNBA 2/10/2026)', col=V_,
      say=("Ở các công ty tài chính tiêu dùng, những khoản nhỏ như thế cộng lại gần một trăm tám mươi lăm nghìn tỷ đồng tiền còn nợ. Con số ấy tăng hơn mười ba phần trăm so với cùng kỳ.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'LỜI GIẢI · VĂN PHÒNG', ('LỜI GIẢI: NHÌN TỔNG', 'VÀ NHÌN NGÀY HẠN'),
    ("Ghép lại, câu hỏi đúng không phải khoản này lãi bao nhiêu. Câu hỏi đúng là tất cả các kỳ góp cộng lại chiếm mấy phần lương, và rơi vào ngày nào so với ngày lương về. "
     "Mai lấy bút, cộng ba con số trên mặt sau tờ hóa đơn.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho Mai', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO BA KHOẢN GÓP CỦA MAI'), cols=CC, moc=True,
      cards=[('1. Hỏi ngày hạn', 'Đổi được sau ngày lương?', 'Hỏi nơi phát hành thẻ'), ('2. Trả kỳ thẻ trước', 'Lãi thẻ cao nhất', 'Trả trước khi trễ đủ 10 ngày'), ('3. Dừng khoản thứ tư', 'Chưa mua thêm', 'Đến khi tổng góp giảm')],
      say=("Mai có ba con đường. Một, hỏi nơi phát hành thẻ có đổi được ngày hạn trả sang sau ngày lương không. "
           "Hai, tháng nào thiếu thì ưu tiên kỳ thẻ vì lãi thẻ cao, và trả trước khi trễ đủ mười ngày. Ba, chưa mở khoản góp thứ tư.")),
 D3('pk', ('trang', 'noi', 'relief'), ('hung', 'noi', 'smile'), 'TỐI THỨ SÁU · PHÒNG KHÁCH', ('TỜ GIẤY MỚI TRÊN TỦ LẠNH', '"CỘNG HẾT RỒI MỚI MUA"'),
    ("Tối đó, Mai và Tuấn ngồi cộng lại từng khoản. Hai vợ chồng để riêng một khoản từ lương tháng một cho kỳ thẻ tháng hai, không chờ thưởng. "
     "Mai dán tờ giấy mới lên tủ lạnh: cộng hết các kỳ góp rồi mới mua.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'CÁC KỲ GÓP CHIẾM MẤY PHẦN LƯƠNG?'), cols=CC, moc=True,
      items=[('A. Dưới 20% lương, hạn sau lương', G_), ('B. Từ 20% đến 35% lương', V_), ('C. Trên 35% hoặc hạn trước lương', R_)],
      say=("Phép thử: cộng mọi kỳ trả góp mỗi tháng, chia cho tiền lương. "
           "A, dưới hai mươi phần trăm, hạn trả đều sau ngày lương. B, từ hai mươi đến ba mươi lăm phần trăm. "
           "C, trên ba mươi lăm phần trăm, hoặc có hạn trả rơi trước ngày lương. Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN TẾT'), cols=CC, moc=True,
      items=[('Thông báo đổi lãi suất thẻ', V_), ('Biểu phí trả góp, chậm trả', V_), ('Phương án thưởng ở công ty', V_)],
      say=("Ba điều nên theo dõi. Một, thông báo điều chỉnh lãi suất thẻ gửi về điện thoại. "
           "Hai, biểu phí trả góp, chậm trả nơi mình vay. Ba, phương án thưởng Tết ở công ty.")),
 dict(k='chat', cap=('TIN NHẮN CUỐI', '"BA KHOẢN LÀ ĐỦ RỒI"'), cols=CC, moc=True, chat=dict(ten='Nhóm Zalo Phòng kế toán', tv='12 thành viên', gio='21:10', mau=G_, msgs=[
        ('Đồng nghiệp', 'Tủ lạnh mini trả góp 0%, ai lấy không?'),
        ('me', 'Thôi, ba khoản là đủ rồi'),
        ('me', 'Mọi người nhớ hỏi phí chuyển đổi nhé')]),
      say=("Tối thứ Bảy, nhóm Zalo lại rủ mua tủ lạnh mini trả góp không phần trăm. Mai nhắn: thôi, ba khoản là đủ rồi. Rồi chị gõ thêm một dòng: mọi người nhớ hỏi phí chuyển đổi nhé.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('trang', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('KHÔNG PHẦN TRĂM LÀ LÃI', 'CÒN PHÍ VÀ NGÀY HẠN THÌ CÓ'),
    ("Sáng Chủ nhật, chú Ba lại nói câu cũ: không phần trăm thì có ai cho không bao giờ. Lần này Mai cười, rót trà cho chú: "
     "dạ, lãi thì không, nhưng phí và ngày hạn thì có, con cộng cả rồi chú ạ."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('LÃI SUẤT, VAY TIÊU DÙNG', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Lãi suất, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin vĩ mô mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Muốn cộng thử các khoản góp, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'KỲ GÓP CHIẾM MẤY PHẦN LƯƠNG?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: các kỳ trả góp nhà anh chị ở mức A, B hay C? "
           "A, dưới hai mươi phần trăm lương. B, tới ba mươi lăm phần trăm. C, cao hơn, hoặc hạn trả trước ngày lương. Nhà nào chọn C, kể em nghe nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Trả Góp Lãi 0%, Lãi Thẻ Có Nơi Gần 48%: Trễ Một Kỳ Mất Gì?'
MT = ("Mùa mua sắm cuối năm: chị Mai, nhân viên văn phòng, trong một tuần mở ba khoản trả góp – điện thoại qua thẻ tín dụng lãi 0%, đồ Tết qua ví mua trước trả sau, máy lọc không khí qua công ty tài chính. Khoản nào cũng nhẹ, thưởng Tết chưa thông báo. "
      "Lãi 0% có thật là miễn phí? Trễ một kỳ thì mất bao nhiêu, và nhóm nợ thay đổi thế nào? Ba chi tiết, một lần trước (nợ tiêu dùng năm 2023) và một phép thử 5 phút. "
      "Mai, Tuấn, chú Ba, chị Hạnh là nhân vật hư cấu; số liệu là thật, số nhà Mai là ví dụ giả định.\n\n"
      "Nguồn số liệu:\n"
      "• CafeF 9/11/2026 (theo Thời báo Ngân hàng, hỏi đáp): trả góp 0% qua thẻ có thể có phí chuyển đổi, ví dụ 3% giá trị giao dịch – điện thoại 20 triệu trả 6 tháng thêm 600.000 đồng; trả chậm có thể chịu lãi và phí theo thỏa thuận với ngân hàng\n"
      "• CafeF 27/11/2025 (theo An ninh tiền tệ): lãi suất thẻ tín dụng khoảng 25–35%/năm\n"
      "• CafeF 28/9/2026: một ngân hàng tăng lãi suất loạt thẻ tín dụng, cao nhất 3,99%/tháng, tương đương 47,88%/năm\n"
      "• Thông tư 31/2024/TT-NHNN, Điều 10: quá hạn dưới 10 ngày – nhóm 1; 10–90 ngày – nhóm 2 (cần chú ý); từ 91 ngày – nhóm 3 trở lên (nợ xấu)\n"
      "• Znews 5/7/2026, Hiệp hội Ngân hàng Việt Nam (VNBA) 1/7/2026: Thông tư 29/2026/TT-NHNN sửa Thông tư 39/2016, hiệu lực 15/8/2026 – bỏ trần 100 triệu đồng dư nợ vay trực tuyến, tổ chức tín dụng tự quy định giới hạn dư nợ cho từng khách hàng; nợ quá hạn thu gốc trước, lãi sau; khoản vay giá trị nhỏ tối đa 400 triệu đồng (quỹ tín dụng nhân dân 200 triệu)\n"
      "• CafeF 5/10/2026 (theo An ninh tiền tệ; hội thảo CLB Tài chính tiêu dùng – VNBA ngày 2/10/2026): khối công ty tài chính tiêu dùng có dư nợ cho vay đời sống và tín dụng thẻ gần 185 nghìn tỷ đồng (số liệu tháng 8/2026), tăng 13,37% so với cùng kỳ, trong đó thẻ hơn 51 nghìn tỷ; FiinGroup: tỷ lệ nợ xấu giảm từ 11,2% năm 2023 xuống 7,2% năm 2025\n"
      "• MarketTimes 21/11/2026 (VIS Rating): tỷ lệ nợ xấu toàn ngành ngân hàng từ 2,2% cuối quý II lên 2,3% sau 9 tháng 2026; vay mua nhà, vay tiêu dùng và dư nợ SME là nguồn góp chính vào mức tăng\n"
      "• Thị trường Tài chính Tiền tệ 6/10/2026 (báo cáo 9 tháng 2026 của doanh nghiệp): ở một nhà bán lẻ điện thoại, điện máy lớn, doanh thu bán trả chậm tăng 50%, chiếm 38% doanh thu của công ty\n"
      "• Lần trước – VnExpress 31/10/2023 (Tổng thư ký Hiệp hội Ngân hàng tại hội thảo về cho vay tiêu dùng; số liệu FiinGroup): dư nợ 16 công ty tài chính giảm hơn 30% (theo Tổng thư ký Hiệp hội Ngân hàng); nợ xấu nhóm công ty tài chính 10,7% cuối 2022 lên 12,5% cuối tháng 6/2023; hội nhóm rủ nhau \"bùng nợ\". CafeF 31/10/2023 (theo Nhịp sống thị trường): GDP 9 tháng 2023 tăng 4,24%; có công ty tài chính nợ xấu tới 20%\n"
      "• Em tự tính: phí 3% × 20 triệu = 600 nghìn; vay 20 triệu trả 6 kỳ đều 3,33 triệu, cộng phí 600 nghìn → lãi suất thực tế quy năm khoảng 10,4% (tính theo dòng tiền, phí trả cùng kỳ đầu). "
      "Ví dụ giả định nhà Mai: lương 14 triệu về ngày 10; hạn trả thẻ ngày 5; ba kỳ góp 3,33 + 1,5 + 1,0 = khoảng 5,83 triệu/tháng ≈ 42% lương; nếu tháng 2 kỳ thẻ trễ 20 ngày, lãi giả định 30%/năm tính đơn giản trên kỳ trễ: 3,33 triệu × 30% × 20/365 ≈ 55 nghìn đồng (với 47,88%/năm ≈ 87 nghìn), chưa kể phí chậm thanh toán theo biểu phí từng nơi; trả chậm còn có thể chịu lãi và phí theo thỏa thuận với ngân hàng (CafeF 9/11/2026). "
      "Mốc A/B/C (tổng kỳ góp dưới 20% / 20–35% / trên 35% lương hoặc hạn trả trước ngày lương) là mốc em tự đặt để soi.\n\n"
      "Lãi suất, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn cộng thử các khoản trả góp nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-07', gio_goi_y='20:00', gio='20:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 7/12 đã đủ thì chuyển 8/12 20:00 hoặc kho dự phòng (đề dùng được tới trước Tết Đinh Mùi, 2/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['trả góp 0%', 'mua trước trả sau', 'phí chuyển đổi trả góp', 'lãi suất thẻ tín dụng', 'trễ hạn thẻ tín dụng', 'nợ nhóm 2', 'Thông tư 29/2026', 'nợ xấu công ty tài chính', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['0% HAY 47,88%?', 'TRỄ MỘT KỲ'], badge='LÃI THẺ CÓ NƠI 47,88%', bia_anh=HCM,
    bia_hook_b=['TRỄ 10 NGÀY', 'VÀO NHÓM 2'], badge_b='NỢ CẦN CHÚ Ý',
    bia_hook_c=['PHÍ 3%', 'CÒN LÀ 0%?'], badge_c='DÒNG CHỮ NHỎ',
    reel_hook='TRẢ GÓP LÃI 0%|LÃI THẺ CÓ NƠI GẦN 48%???',
    fb_post=("Mùa mua sắm cuối năm: trả góp lãi 0%, trong khi lãi thẻ tín dụng có nơi đã lên 47,88%/năm (CafeF 28/9/2026).\n"
             "👉 Phí chuyển đổi 3% cho máy 20 triệu trả 6 tháng là thêm 600 nghìn – em tính ra gần như vay khoảng 10%/năm\n👉 Quá hạn từ 10 ngày, khoản vay bị xếp nhóm 2 – nợ cần chú ý (Thông tư 31/2024)\n"
             "Các kỳ trả góp nhà anh chị đang chiếm mấy phần lương?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: TRẢ GÓP LÃI 0%%, LÃI THẺ CÓ NƠI GẦN 48%% (NV1 4/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
