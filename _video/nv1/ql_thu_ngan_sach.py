# -*- coding: utf-8 -*-
# NV1 4/12/2026 – VIDEO DÀI kênh chính "Thu vượt 5,7% dự toán, vẫn đi vay: tiền thu từ đâu?" (KEY CH0712NS, đăng 7/12/2026 07:00). Bản sửa theo chấm chéo 4/12.
# Đề: thu NSNN 11 tháng 2026 ước 2.673 nghìn tỷ, 105,7% dự toán, +11,1% (Bộ TC, chiều 2/12/2026). Góc: mỗi người tương đương bao nhiêu (để hình dung), thu từ đâu, chi đi đâu, thu vượt sao vẫn vay.
# Link đề hanoimoi/vietnambiz bị chặn khi mở -> dùng các báo cùng tin. Nguồn (mở trang gốc 4/12/2026):
#  - Bnews 2/12/2026: 2.673 nghìn tỷ; nội địa 2.303,9; 3 khu vực kinh tế 49,6% thu nội địa; tiền SDĐ khoảng 19% thu nội địa (92,8% DT); chi 2.337,9 (74% DT);
#    giải ngân ĐTC 809.386,1 tỷ (83,5% KH); TPCP đã phát hành 392,4 nghìn tỷ. Tiền Phong, Thanh Niên 2/12/2026 cùng số; TN: DT 2027 bội chi 739.597 tỷ = 4,5% GDP.
#  - Mekong ASEAN 3/12/2026 (Cục Thống kê): thu nội địa 86,2%, XNK 299,5 (11,2%), dầu thô 64,3 (2,4%); chi thường xuyên 61%, ĐTPT 34,7%, trả lãi 98,8 nghìn tỷ (4,2%).
#  - CafeF 17/10/2026 (Bộ TC): ước cả năm 2026 thu hơn 3,05 triệu tỷ, vượt 20,8% DT; chi hơn 3,68 triệu tỷ = 116,4% DT; bội chi ước 598,3 nghìn tỷ = 4,1% GDP.
#  - VnEconomy 22/4/2026 (QĐ 352/QĐ-TTg 27/2/2026): kế hoạch vay 2026 khoảng 969.796 tỷ, trong đó bù bội chi 583.700 tỷ, vay trả nợ gốc 376.005 tỷ.
#  - Dân trí 24/10/2026 (Bộ TC công khai dự toán): ước cả năm TNCN 203.200 tỷ (DT 237.000, hụt 14,3%); thuế BVMT 17.700 (DT 43.800) vì xăng, diesel giảm về 0 đ/lít từ cuối tháng 3;
#    tổng thu ước hơn 3,055 triệu tỷ. (Tiền SDĐ ước cả năm 640.300 KHÔNG dùng để so, tránh trộn kỳ.)
#  - Xây dựng chính sách 26/6/2025: VAT 10% -> 8% từ 1/7/2025 đến hết 31/12/2026. Tuổi Trẻ 17/10/2025: giảm trừ bản thân 15,5 triệu/tháng từ kỳ tính thuế 2026.
#  - Nhân Dân 5/3/2026 (Cục Thống kê): dân số TB 2025 khoảng 102,3 triệu.
#  - Lần trước – Báo Chính phủ 3/1/2023 (Bộ TC): thu NSNN 2022 1.803,6 nghìn tỷ = 127,8% DT; dầu thô 176% DT; TNCN vượt 38,5% DT; thuế BVMT 72% DT do giảm thuế xăng dầu;
#    TPCP phát hành 214,7 nghìn tỷ, lãi BQ 3,48% (2026: 4,24%).
# Em tự tính (python): 2.673.000 tỷ / 102,3 triệu = 26,13 triệu/người, nhà 4 người 104,5 triệu; trả lãi 98,8/102,3 = 0,97 triệu/người;
#   doanh nghiệp 11 tháng 49,6% x 2.303,9 = 1.142,7 nghìn tỷ; tiền SDĐ 11 tháng 19% x 2.303,9 = 437,7 nghìn tỷ (khớp 92,8% x DT 474,2 = 440);
#   437,7 / 203,2 (TNCN ước CẢ NĂM) = 2,15 lần -> "chưa hết năm đã hơn gấp đôi" (so 11 tháng với cả năm: chiều an toàn);
#   TNCN / tổng thu, cùng ước tính tháng 10: 203,2 / 3.055 = 6,7%; BVMT 17,7/43,8 = 40% DT; TPCP 392,4/214,7 = 1,83 lần.
# Hóa đơn điện VÍ DỤ: 1.000.000 + 8% = 80.000; sổ Mai 215.000 đồng giả định. Toàn, Mai, ông Lộc, anh Khoa hư cấu. Mốc truyện 2/12–6/12/2026.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261204_0401'
KEY = 'CH0712NS'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('THU VƯỢT 5,7% DỰ TOÁN', 'SAO VẪN ĐI VAY?'), cols=CC, noti=dict(gio='21:05', ngay='Thứ Tư 2/12', items=[
        ('Tin tức', 'Tóm tắt theo Bnews · 2/12/2026', 'Thu ngân sách 11 tháng ước 2.673 nghìn tỷ đồng, vượt 5,7% dự toán năm, tăng 11,1%', V_),
        ('Zalo', 'Nhóm Tổ điện công trình', 'Nhà nước thu dư tiền rồi, sao còn đi vay?', R_)]),
      say=("Nhà nước vừa thu vượt dự toán cả năm, chỉ sau mười một tháng. Dự toán là kế hoạch thu chi Quốc hội duyệt từ đầu năm. "
           "Tối thứ Tư, anh Toàn đọc tin ấy đúng lúc nhóm Zalo tổ điện rộ lên một câu: nhà nước thu dư tiền rồi, sao còn đi vay?")),
 dict(k='bignum', short=True, anh=HCM, cap=('CHIA ĐỀU CHO MỖI NGƯỜI DÂN', 'ĐỂ HÌNH DUNG, KHÔNG PHẢI NỘP'), cols=CR,
      value=26.1, fmt='{:,.1f}', unit=' TRIỆU', top='THU NGÂN SÁCH 11 THÁNG 2026 CHIA DÂN SỐ 102,3 TRIỆU · EM TỰ TÍNH',
      sub='2.673 nghìn tỷ (Bộ Tài chính, theo Bnews 2/12/2026) · dân số: Cục Thống kê', col=R_,
      say=("Em chia thử tổng thu mười một tháng cho dân số cả nước: mỗi người tương đương hơn hai mươi sáu triệu đồng, chỉ để hình dung. "
           "Vậy mà năm nay vẫn bội chi, tức chi nhiều hơn thu, phần thiếu phải đi vay. "
           "Và một cú lật: trong ba khoản em sắp so, khoản người làm công nghĩ mình góp nhiều nhất hóa ra lại nhỏ nhất. Cuối phim có một phép thử năm phút để anh chị tự soi.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'smile'), 'TỐI THỨ TƯ 2/12 · PHÒNG KHÁCH', ('NHÀ 4 NGƯỜI', 'HƠN 100 TRIỆU?'),
    ("Em, Huy Nguyễn, kể chuyện anh Toàn. Nhân vật hư cấu, số liệu thật. Toàn bốn mươi mốt tuổi, thợ điện làm công. "
     "Vợ anh, chị Mai, bán tạp hóa đầu hẻm, một hộ kinh doanh nhỏ. Toàn nhân hai mươi sáu triệu với bốn người trong nhà, ra hơn một trăm triệu, "
     "rồi viết con số ấy lên tờ lịch treo tường.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng 8% trên hóa đơn điện', V_), ('2. Con số trên tờ lịch', V_), ('3. Tờ giấy nộp tiền của ông Lộc', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, dòng tám phần trăm trên hóa đơn tiền điện. "
           "Hai, con số Toàn viết trên tờ lịch. Ba, tờ giấy nộp tiền của ông Lộc hàng xóm.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Hai mươi sáu triệu mỗi người là gì?', cap=('26 TRIỆU MỖI NGƯỜI', 'AI NỘP SỐ NÀY?'), cols=CC, moc=True, giay=dict(
        tieu_de='PHÉP CHIA CỦA TOÀN · EM TỰ TÍNH', so='Thu 11 tháng: Bộ Tài chính · dân số 2025: Cục Thống kê', dau='TỰ TÍNH', dieu=[
        ('Tổng thu 11 tháng 2026', '2.673 NGHÌN TỶ'), ('Dân số bình quân 2025', '102,3 TRIỆU NGƯỜI'), ('Chia đều mỗi người', 'KHOẢNG 26,1 TRIỆU'), ('Nhà bốn người', 'KHOẢNG 104,5 TRIỆU')]),
      say=("Phép chia đúng về số học. Nhưng tổng thu gồm cả thuế doanh nghiệp, tiền dầu thô, thuế hàng nhập khẩu, tiền đất. Vậy ai nộp số này?")),
 D3('pk', ('trang', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'TỐI THỨ TƯ · PHÒNG KHÁCH', ('"LƯƠNG ANH CÒN CHƯA', 'PHẢI ĐÓNG THUẾ MÀ"'),
    ("Mai cười: lương anh mười hai triệu, chưa tới mức phải đóng thuế thu nhập cá nhân. Năm nay, mỗi người được trừ mười lăm triệu rưỡi mỗi tháng cho bản thân trước khi tính thuế, gọi là mức giảm trừ. "
     "Toàn gãi đầu: vậy hơn trăm triệu kia, ai góp?"), nguoc=True),
 dict(k='giay', cap=('TIỀN ĐIỆN 1 TRIỆU', 'THUẾ 8%: 80 NGHÌN'), cols=CC, moc=True, giay=dict(
        tieu_de='HÓA ĐƠN TIỀN ĐIỆN THÁNG 11 (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định số tiền để tính', dau='VÍ DỤ', dieu=[
        ('Tiền điện chưa thuế', '1.000.000 ĐỒNG'), ('Thuế GTGT 8%', '80.000 ĐỒNG'), ('Tổng phải trả', '1.080.000 ĐỒNG'), ('Người trả thuế', 'NHÀ TOÀN')]),
      say=("Sáng thứ Năm, hóa đơn tiền điện về. Em giả định tiền điện một triệu, cộng dòng thuế giá trị gia tăng tám phần trăm, tám mươi nghìn đồng. "
           "Thuế giá trị gia tăng, hay VAT, cộng thẳng vào giá bán: người mua trả, bên bán nộp hộ. Tám mươi nghìn ấy đi đâu?")),
 dict(k='noti', cap=('VAT ĐANG GIẢM 2%', 'THUẾ XĂNG VỀ 0 ĐỒNG'), cols=CC, moc=True, noti=dict(gio='07:40', ngay='Thứ Năm 3/12', items=[
        ('Tin tức', 'Tóm tắt theo Xây dựng chính sách · 26/6/2025', 'Giảm 2% thuế GTGT, từ 10% còn 8%, từ 1/7/2025 đến hết 31/12/2026', G_),
        ('Tin tức', 'Tóm tắt theo Dân trí · 24/10/2026', 'Thuế bảo vệ môi trường với xăng, dầu diesel giảm về 0 đồng/lít từ cuối tháng 3', V_)]),
      say=("Nhiều mặt hàng chịu thuế mười phần trăm đang được giảm còn tám phần trăm, đến hết năm nay. "
           "Thuế bảo vệ môi trường, khoản thuế cộng vào mỗi lít xăng, dầu diesel, đã về không đồng từ cuối tháng ba. "
           "Điều này nghĩa là gì với túi tiền anh chị? Đổ xăng năm nay, khoản thuế ấy không còn nằm trong giá.")),
 D3('cf', ('cuong', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'SÁNG THỨ SÁU 4/12 · QUÁN NƯỚC', ('"THU DƯ THÌ VAY LÀM GÌ?"', 'ÔNG LỘC HỎI'),
    ("Sáng thứ Sáu, Toàn ra quán nước. Ông Lộc hàng xóm vừa ở bộ phận một cửa của phường về, tức nơi nhận và trả giấy tờ cho dân. "
     "Tay ông cầm tờ giấy nộp tiền cho mảnh vườn sau nhà, để con trai làm nhà. Ông lắc đầu, bảo vừa nộp mấy trăm triệu, nhà nước thu dư thế, sao còn vay?")),
 # ---- Chương 2
 dict(k='noti', ch='Chương 2 – Tiền thu từ đâu?', cap=('GẦN 9 TRÊN 10 ĐỒNG', 'THU TRONG NƯỚC'), cols=CC, moc=True, noti=dict(gio='10:15', ngay='Thứ Sáu 4/12', items=[
        ('Tin tức', 'Tóm tắt theo Mekong ASEAN · 3/12/2026', 'Cục Thống kê: thu nội địa 2.303,9 nghìn tỷ, chiếm 86,2% tổng thu 11 tháng', G_),
        ('Tin tức', 'Tóm tắt theo Mekong ASEAN · 3/12/2026', 'Xuất nhập khẩu 299,5 nghìn tỷ (11,2%), dầu thô 64,3 nghìn tỷ (2,4%)', V_)]),
      say=("Theo Cục Thống kê, khoảng tám mươi sáu phần trăm tiền thu là thu trong nước. Dầu thô chỉ hơn hai phần trăm.")),
 dict(k='giay', cap=('THU TRONG NƯỚC', 'GẦN NỬA TỪ DOANH NGHIỆP'), cols=CC, moc=True, giay=dict(
        tieu_de='THU NỘI ĐỊA 11 THÁNG 2026', so='Bộ Tài chính, theo Bnews 2/12/2026', dau='TIN THẬT', dieu=[
        ('Thu nội địa', '2.303,9 NGHÌN TỶ'), ('Từ ba khu vực doanh nghiệp', '49,6%'), ('Từ tiền sử dụng đất', 'KHOẢNG 19%'), ('Còn lại: thuế, phí khác', 'KHOẢNG 31%')]),
      say=("Trong thu nội địa, gần một nửa đến từ doanh nghiệp: nhà nước, vốn nước ngoài và tư nhân. "
           "Khoảng mười chín phần trăm là tiền sử dụng đất, tức tiền nộp khi được giao đất hay chuyển sang đất ở.")),
 dict(k='chat', cap=('"THUẾ LƯƠNG ANH EM MÌNH', 'NUÔI NGÂN SÁCH ĐÓ"'), cols=CR, moc=True, chat=dict(ten='Nhóm Tổ điện công trình', tv='23 thành viên', gio='12:20', mau=V_, msgs=[
        ('Anh Khoa', 'Thuế lương anh em mình nuôi ngân sách đó'),
        ('Thành viên', 'Lương có bị trừ đồng thuế nào đâu'),
        ('me', 'Để hỏi thêm rồi kể anh em')]),
      say=("Nhóm Zalo cãi nhau. Anh Khoa bảo thuế lương anh em làm công nuôi ngân sách. Người khác cãi rằng lương có bị trừ đồng thuế nào đâu.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'smile'), 'TỐI THỨ SÁU · PHÒNG KHÁCH', ('AI GÓP NHIỀU NHẤT?', 'TOÀN CHƯA TRẢ LỜI ĐƯỢC'),
    ("Tối thứ Sáu, Toàn kể lại với vợ. Mai hỏi: vậy rốt cuộc tiền thuế lương có phải khoản lớn nhất không? "
     "Toàn nhìn tờ lịch, nơi con số hơn trăm triệu vẫn nằm đó, và chưa trả lời được.")),
 # ---- Chương 3
 dict(k='bars', ch='Chương 3 – Cú lật: khoản nhỏ nhất trong ba khoản', anh=HCM, cap=('11 THÁNG, TIỀN ĐẤT ĐÃ GẤP ĐÔI', 'THUẾ TNCN ƯỚC CẢ NĂM'), cols=CR, moc=True,
      top='NGHÌN TỶ ĐỒNG · DOANH NGHIỆP, ĐẤT: 11 THÁNG, EM TỰ TÍNH TỪ BNEWS 2/12/2026 · TNCN: ƯỚC CẢ NĂM, DÂN TRÍ 24/10/2026',
      bars=[('Doanh nghiệp', 1142.7, G_, 'khoảng 1.143'), ('Tiền đất', 437.7, V_, 'khoảng 438'), ('TNCN cả năm', 203.2, R_, '203,2 (ước)')],
      say=("Giờ là điều ngược với suy nghĩ của nhiều người. Em tính: mười một tháng, tiền đất đã vào khoảng bốn trăm ba mươi tám nghìn tỷ. "
           "Còn thuế thu nhập cá nhân, gồm thuế trừ vào lương và thuế khi bán nhà, bán cổ phiếu, Bộ Tài chính ước cả năm chỉ hơn hai trăm nghìn tỷ, còn hụt dự toán. Chưa hết năm, tiền đất đã hơn gấp đôi.")),
 dict(k='giay', cap=('THUẾ THU NHẬP CÁ NHÂN', 'CHƯA TỚI 7% TỔNG THU'), cols=CC, moc=True, giay=dict(
        tieu_de='THUẾ TNCN TRONG TỔNG THU · ƯỚC TÍNH THÁNG 10/2026', so='Bộ Tài chính, theo Dân trí 24/10/2026 · tỷ lệ: em tự tính', dau='TIN THẬT', dieu=[
        ('Thuế TNCN ước cả năm', '203,2 NGHÌN TỶ'), ('So với dự toán', 'HỤT 14,3%'), ('Tổng thu ước cả năm', 'HƠN 3.055 NGHÌN TỶ'), ('Tỷ lệ (em tự tính)', 'KHOẢNG 6,7%')]),
      say=("Theo ước tính hồi tháng mười, cứ một trăm đồng ngân sách thu cả năm, chưa tới bảy đồng là thuế thu nhập cá nhân.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'TRƯA THỨ SÁU · QUÁN NƯỚC', ('"CỨ TƯỞNG NGƯỜI LÀM CÔNG', 'GÓP NHIỀU NHẤT"'),
    ("Toàn đọc số ấy cho ông Lộc nghe. Ông bảo ông cứ tưởng người làm công góp nhiều nhất. "
     "Rồi ông hỏi lại câu cũ: nhưng thu nhiều thế, sao vẫn vay?"), nguoc=True),
 # ---- Chương 4
 dict(k='giay', ch='Chương 4 – Chi đi đâu? Thu vượt sao vẫn vay?', cap=('CHI 11 THÁNG', '61% THƯỜNG XUYÊN, 35% ĐẦU TƯ'), cols=CC, moc=True, giay=dict(
        tieu_de='CHI NGÂN SÁCH 11 THÁNG 2026', so='Cục Thống kê, theo Mekong ASEAN 3/12/2026', dau='TIN THẬT', dieu=[
        ('Tổng chi 11 tháng', '2.337,9 NGHÌN TỶ'), ('Chi thường xuyên', '61%'), ('Chi đầu tư phát triển', '34,7%'), ('Trả lãi vay', '4,2%')]),
      say=("Còn chi đi đâu? Mười một tháng, khoảng sáu mươi mốt phần trăm là chi thường xuyên, như lương, trường học, bệnh viện. "
           "Gần ba mươi lăm phần trăm là chi đầu tư, như đường, cầu.")),
 dict(k='bignum', anh=HN, cap=('TRẢ LÃI VAY 11 THÁNG', 'GẦN 1 TRIỆU MỖI NGƯỜI'), cols=CR, moc=True,
      value=98.8, fmt='{:,.1f}', unit=' NGHÌN TỶ', top='CHI TRẢ NỢ LÃI 11 THÁNG 2026 · CỤC THỐNG KÊ, THEO MEKONG ASEAN 3/12/2026',
      sub='Chia 102,3 triệu dân: khoảng 0,97 triệu mỗi người · em tự tính', col=R_,
      say=("Phần còn lại là trả lãi những khoản đã vay, gần chín mươi chín nghìn tỷ đồng, chia đầu người gần một triệu đồng.")),
 dict(k='giay', cap=('THU VƯỢT KHOẢNG 21%', 'CHI CŨNG BẰNG 116,4% DỰ TOÁN'), cols=CR, moc=True, giay=dict(
        tieu_de='ƯỚC CẢ NĂM 2026 (BỘ TÀI CHÍNH, THÁNG 10)', so='Bộ Tài chính, theo CafeF 17/10/2026', dau='TIN THẬT', dieu=[
        ('Ước thu cả năm', 'VƯỢT 20,8% DỰ TOÁN'), ('Ước chi cả năm', '116,4% DỰ TOÁN'), ('Bội chi ước', '598,3 NGHÌN TỶ'), ('So với GDP', 'KHOẢNG 4,1%')]),
      say=("Vì sao thu vượt vẫn vay? Vì chi cũng vượt. Bộ Tài chính hồi tháng mười ước cả năm thu vượt dự toán khoảng hai mươi mốt phần trăm, "
           "nhưng chi cũng bằng khoảng một trăm mười sáu phần trăm dự toán. Nên vẫn bội chi gần sáu trăm nghìn tỷ, bằng bốn phẩy một phần trăm GDP, tức tổng giá trị nền kinh tế làm ra trong năm.")),
 D3('pk', ('trang', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'TỐI THỨ SÁU · PHÒNG KHÁCH', ('"GIỐNG TIỆM EM THÁNG CHẠP', 'BÁN NHIỀU, NHẬP CŨNG NHIỀU"'),
    ("Mai nghe xong thì bảo: giống tiệm em tháng Chạp, bán được nhiều hơn, nhưng nhập hàng Tết còn nhiều hơn. "
     "Còn mười một tháng thu lớn hơn chi, vì chi mới được bảy mươi tư phần trăm dự toán, chứ chưa phải là dư.")),
 dict(k='call', cap=('"NĂM SAU CÓ VAY', 'ÍT ĐI KHÔNG?"'), cols=CC, moc=True, call=dict(ten='Ông Lộc (hàng xóm)', phu='Đang gọi', mau=V_, loi=[
        'Báo nói năm sau vẫn bội chi', 'Bằng 4,5% GDP', 'Thế là vay nhiều hơn à?']),
      say=("Đúng lúc ấy, ông Lộc gọi sang hỏi: năm sau có vay ít đi không? Ông vừa đọc báo, dự toán năm sau bội chi bằng bốn phẩy năm phần trăm GDP, "
           "cao hơn mức của năm nay.")),
 dict(k='noti', cap=('VAY CẢ ĐỂ TRẢ NỢ CŨ', '376 NGHÌN TỶ TRẢ NỢ GỐC'), cols=CR, moc=True, noti=dict(gio='21:10', ngay='Thứ Sáu 4/12', items=[
        ('Tin tức', 'Tóm tắt theo VnEconomy · 22/4/2026', 'Kế hoạch 2026: vay khoảng 969.796 tỷ, trong đó 376.005 tỷ để trả nợ gốc', R_),
        ('Tin tức', 'Tóm tắt theo Bnews · 2/12/2026', 'Kho bạc Nhà nước đã phát hành 392,4 nghìn tỷ đồng trái phiếu Chính phủ', V_)]),
      say=("Tiền vay không chỉ để bù phần chi lớn hơn thu. Theo kế hoạch vay năm nay, tối đa khoảng ba trăm bảy mươi sáu nghìn tỷ là để trả nợ gốc các khoản cũ đến hạn. "
           "Vay chủ yếu bằng trái phiếu Chính phủ, tức giấy nhà nước vay tiền, do Kho bạc Nhà nước, nơi giữ và chi tiền ngân sách, phát hành.")),
 # ---- Chương 5
 dict(k='giay', ch='Chương 5 – Lần trước: năm 2022', short=True, cap=('NĂM 2022: THU VƯỢT 27,8%', 'THUẾ XĂNG CHỈ ĐẠT 72%'), cols=CC, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (NĂM 2022)', so='Bộ Tài chính, theo Báo Chính phủ 3/1/2023', dau='LẦN TRƯỚC', dieu=[
        ('Tổng thu ngân sách', '1.803,6 NGHÌN TỶ'), ('So với dự toán', 'VƯỢT 27,8%'), ('Thu dầu thô', '176% DỰ TOÁN'), ('Thuế bảo vệ môi trường', 'CHỈ 72% DỰ TOÁN')]),
      say=("Ông Lộc còn nhắc năm hai nghìn không trăm hai mươi hai. Theo Bộ Tài chính, năm ấy thu ngân sách vượt dự toán gần hai mươi tám phần trăm, thu dầu thô vượt xa kế hoạch. "
           "Còn thuế bảo vệ môi trường chỉ đạt bảy mươi hai phần trăm dự toán, vì thuế xăng dầu được giảm.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: giá dầu cao, thu dầu vượt', V_), ('Giống: giảm thuế xăng, BVMT hụt', V_), ('Khác: thuế TNCN nay hụt dự toán', R_), ('Khác: trái phiếu gần gấp đôi', R_)],
      say=("So với lần trước, hai điểm giống: giá dầu cao kéo thu dầu thô vượt, và giảm thuế xăng làm thuế bảo vệ môi trường hụt. "
           "Hai điểm khác: năm ấy thuế thu nhập cá nhân vượt dự toán hơn ba mươi tám phần trăm, năm nay ước hụt. "
           "Và trái phiếu phát hành mười một tháng nay đã gần gấp đôi cả năm ấy.")),
 # ---- Chương 6
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'SÁNG THỨ BẢY 5/12 · VĂN PHÒNG', ('"RỐT CUỘC NHÀ ANH', 'GÓP VÀO ĐÂU?"'),
    ("Sáng thứ Bảy, Toàn ghé văn phòng em, mang theo tờ lịch và hóa đơn tiền điện. Anh hỏi: rốt cuộc nhà anh góp vào đâu? "
     "Em bảo anh cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 6 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG 8% TRÊN HÓA ĐƠN', ('CHI TIẾT 1: DÒNG 8%', 'GÓP QUA TỪNG LẦN MUA'),
    ("Chi tiết một, dòng tám phần trăm trên hóa đơn tiền điện. Tám mươi nghìn ấy là thuế giá trị gia tăng, nhà anh trả, bên bán nộp hộ. "
     "Nó được tính vào thu từ doanh nghiệp, nhóm chiếm bốn mươi chín phẩy sáu phần trăm thu nội địa. Nhà anh góp qua từng lần mua, chứ không qua phiếu lương."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 2 · CON SỐ TRÊN TỜ LỊCH', ('CHI TIẾT 2: TỜ LỊCH', 'CHIA ĐỀU KHÔNG PHẢI ĐÃ NỘP'),
    ("Chi tiết hai, con số hơn trăm triệu trên tờ lịch. Đó là phép chia đều, không phải tiền anh nộp. "
     "Thuế thu nhập cá nhân, khoản người làm công hay nghĩ tới đầu tiên, theo ước tính hồi tháng mười chỉ chưa tới bảy phần trăm tổng thu, và lương anh còn dưới mức phải nộp.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · TỜ GIẤY CỦA ÔNG LỘC', ('CHI TIẾT 3: TIỀN ĐẤT', 'KHOẢNG 19% THU NỘI ĐỊA'),
    ("Chi tiết ba, tờ giấy nộp tiền của ông Lộc. Đó là tiền sử dụng đất, nộp khi chuyển mảnh vườn sang đất ở. Mười một tháng, khoản này chiếm khoảng mười chín phần trăm thu nội địa, đã hơn gấp đôi thuế thu nhập cá nhân ước cả năm. "
     "Nhưng tiền đất năm nhiều năm ít, không đều như thuế."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'GÓP QUA HÓA ĐƠN, KHÔNG QUA LƯƠNG'), cols=CC, moc=True,
      items=[('Góp qua VAT mỗi lần mua', V_), ('Chia đều không phải đã nộp', V_), ('Tiền đất lớn nhưng không đều', V_)],
      say=("Ghép lại, người làm công như Toàn góp vào ngân sách chủ yếu qua hóa đơn mua sắm, chứ không qua phiếu lương. "
           "Còn thu vượt vẫn vay, vì chi cũng vượt dự toán, và tiền vay còn để trả những khoản nợ cũ đến hạn.")),
 # ---- Chương 7
 dict(k='cards', ch='Chương 7 – Ba con đường cho nhà Toàn', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ TOÀN'), cols=CC, moc=True,
      cards=[('1. Bỏ qua', 'Coi tin ngân sách là xa', 'Không biết mình góp gì'), ('2. Đọc hóa đơn', 'Cộng dòng thuế mỗi tháng', 'Biết nhà mình góp bao nhiêu'), ('3. Theo dõi chi', 'Đường, trường gần nhà', 'Tiền góp đi về đâu')],
      say=("Nhà Toàn có ba con đường. Một, coi tin ngân sách là chuyện xa. "
           "Hai, cộng dòng thuế trên hóa đơn mỗi tháng. "
           "Ba, theo dõi con đường, ngôi trường đang làm gần nhà, để biết tiền góp đi về đâu.")),
 dict(k='giay', cap=('CỘNG DÒNG THUẾ', 'TRÊN HÓA ĐƠN THÁNG 11'), cols=CC, moc=True, giay=dict(
        tieu_de='SỔ CỦA MAI · THUẾ TRÊN HÓA ĐƠN (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định số tiền · chỉ cộng hóa đơn có ghi thuế', dau='VÍ DỤ', dieu=[
        ('Tiền điện', '80.000 ĐỒNG'), ('Tiền nước', '15.000 ĐỒNG'), ('Siêu thị, điện thoại', '120.000 ĐỒNG'), ('Cộng tháng 11', '215.000 ĐỒNG')]),
      say=("Hai vợ chồng chọn đường thứ hai. Mai cộng dòng thuế trên hóa đơn tháng mười một, em giả định được khoảng hai trăm mười lăm nghìn đồng.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'CHỦ NHẬT 6/12 · PHÒNG KHÁCH', ('GẠCH SỐ TRÊN TỜ LỊCH', 'GHI SỐ TRÊN HÓA ĐƠN'),
    ("Chủ nhật, Toàn gạch con số hơn trăm triệu trên tờ lịch, ghi bên cạnh con số Mai vừa cộng. "
     "Mai bảo, tháng sau nhà mình cộng tiếp.")),
 dict(k='chat', cap=('"KHÔNG PHẢI THUẾ LƯƠNG', 'MÀ TỪ DOANH NGHIỆP VÀ ĐẤT"'), cols=CC, moc=True, chat=dict(ten='Nhóm Tổ điện công trình', tv='23 thành viên', gio='19:40', mau=G_, msgs=[
        ('me', 'Phần lớn tiền thu không phải từ thuế lương anh em mình'),
        ('me', 'Mà từ doanh nghiệp, gồm cả VAT trên hóa đơn mình trả, và từ đất'),
        ('Anh Khoa', 'Vậy tháng này về cộng hóa đơn thử')]),
      say=("Chiều tối, Toàn nhắn vào nhóm Zalo: phần lớn tiền thu không đến từ thuế lương anh em làm công, mà từ doanh nghiệp, gồm cả thuế trên hóa đơn mọi người trả, và từ đất.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'NHÀ MÌNH GÓP QUA ĐÂU?'), cols=CC, moc=True,
      items=[('A. Đã cộng thuế trên hóa đơn', G_), ('B. Biết có dòng thuế, chưa cộng', V_), ('C. Chưa từng để ý dòng thuế', R_)],
      say=("Phép thử cho nhà mình. Anh chị lấy hóa đơn điện, nước, phiếu siêu thị tháng này, tìm dòng thuế giá trị gia tăng. "
           "A, đã cộng được số thuế trong tháng. B, biết có dòng thuế nhưng chưa cộng. C, chưa từng để ý. Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN ĐẦU NĂM SAU'), cols=CC, moc=True,
      items=[('Số thu chi cả năm 2026', V_), ('Mức VAT 8% sau 31/12/2026', V_), ('Giải ngân đầu tư công cuối năm', V_)],
      say=("Ba điều nên theo dõi. Một, số thu chi cả năm khi Bộ Tài chính công bố. "
           "Hai, mức thuế giá trị gia tăng tám phần trăm, hiện áp dụng đến hết năm nay. "
           "Ba, giải ngân đầu tư công, tức tiền làm đường, xây trường thực sự được chi ra, hết tháng mười một mới đạt tám mươi ba phẩy năm phần trăm kế hoạch.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'TỐI CHỦ NHẬT · QUÁN NƯỚC', ('THU VƯỢT, CHI CŨNG VƯỢT', 'NỢ CŨ VẪN PHẢI TRẢ'),
    ("Tối Chủ nhật, ông Lộc lại hỏi câu cũ: thu dư thế sao còn vay? Lần này Toàn rót trà cho ông và đáp: "
     "thu vượt kế hoạch, nhưng chi cũng vượt, lại còn nợ cũ đến hạn, bác ạ. Tiền đất của bác, tiền điện nhà con đều ở trong đó, nên phải xem chi vào đâu."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('THUẾ, NGÂN SÁCH, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Thuế, ngân sách, vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin thuế, ngân sách cập nhật mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Cần tính cùng, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'NHÀ MÌNH GÓP QUA ĐÂU?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: A, đã cộng được số thuế trên hóa đơn tháng này, B, biết có dòng thuế nhưng chưa cộng, hay C, chưa từng để ý? "
           "Nhà nào chọn A, kể em nghe một tháng cộng ra bao nhiêu nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Thu Vượt 5,7% Dự Toán, Vẫn Đi Vay: Tiền Thu Từ Đâu?'
MT = ("Thu ngân sách 11 tháng 2026 ước 2.673 nghìn tỷ đồng, vượt 5,7% dự toán năm, tăng 11,1% (Bộ Tài chính). Vậy mà năm nay vẫn bội chi, vẫn phát hành trái phiếu. Chia đều cho dân số, mỗi người tương đương hơn 26 triệu – chỉ để hình dung, không phải tiền nộp. "
      "Anh Toàn, thợ điện làm công, và chị Mai, hộ kinh doanh tạp hóa, đi tìm xem nhà mình góp vào ngân sách qua đâu: dòng VAT 8% trên hóa đơn, thuế xăng, hay tiền đất? Ba chi tiết, một lần trước (năm 2022) và một phép thử 5 phút. "
      "Toàn, Mai, ông Lộc, anh Khoa là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• Bnews (TTXVN) 2/12/2026 (Bộ Tài chính): thu NSNN 11 tháng 2026 ước 2.673 nghìn tỷ đồng, 105,7% dự toán, +11,1%; thu nội địa 2.303,9 nghìn tỷ; thu từ 3 khu vực kinh tế 49,6% thu nội địa; tiền sử dụng đất khoảng 19% thu nội địa (92,8% dự toán); chi 2.337,9 nghìn tỷ (74% dự toán); giải ngân đầu tư công 809.386,1 tỷ (83,5% kế hoạch Thủ tướng giao); Kho bạc Nhà nước đã phát hành 392,4 nghìn tỷ trái phiếu Chính phủ, lãi bình quân 4,24%/năm\n"
      "• Mekong ASEAN 3/12/2026 (Cục Thống kê): thu nội địa 86,2%, xuất nhập khẩu 299,5 nghìn tỷ (11,2%), dầu thô 64,3 nghìn tỷ (2,4%); chi thường xuyên 61%, đầu tư phát triển 34,7%, trả lãi 98,8 nghìn tỷ (4,2%)\n"
      "• Tiền Phong 2/12/2026, Thanh Niên 2/12/2026: cùng số thu chi 11 tháng; dự toán 2027 bội chi 739.597 tỷ đồng = 4,5% GDP\n"
      "• CafeF 17/10/2026 (Bộ Tài chính): ước cả năm 2026 thu hơn 3,05 triệu tỷ, vượt 20,8% dự toán; chi hơn 3,68 triệu tỷ, bằng 116,4% dự toán; bội chi ước 598,3 nghìn tỷ, khoảng 4,1% GDP\n"
      "• VnEconomy 22/4/2026 (Quyết định 352/QĐ-TTg ngày 27/2/2026): kế hoạch vay 2026 khoảng 969.796 tỷ, trong đó vay bù đắp bội chi khoảng 583.700 tỷ, vay trả nợ gốc khoảng 376.005 tỷ\n"
      "• Dân trí 24/10/2026 (báo cáo công khai dự toán của Bộ Tài chính): ước cả năm 2026 – thuế TNCN 203.200 tỷ (dự toán 237.000 tỷ, hụt 14,3%); thuế bảo vệ môi trường 17.700 tỷ (dự toán 43.800 tỷ) do thuế với xăng, dầu diesel, nhiên liệu bay giảm về 0 đồng/lít từ cuối tháng 3; tổng thu ước hơn 3.055 nghìn tỷ\n"
      "• Xây dựng chính sách (Chính phủ) 26/6/2025: giảm 2% thuế GTGT (10% còn 8%) từ 1/7/2025 đến hết 31/12/2026, trừ một số nhóm (viễn thông, tài chính, ngân hàng, bất động sản, kim loại, hàng chịu thuế tiêu thụ đặc biệt trừ xăng...)\n"
      "• Tuổi Trẻ 17/10/2025: giảm trừ gia cảnh bản thân 15,5 triệu đồng/tháng từ kỳ tính thuế 2026\n"
      "• Nhân Dân 5/3/2026 (Cục Thống kê): dân số trung bình 2025 khoảng 102,3 triệu người\n"
      "• Lần trước – Báo Chính phủ 3/1/2023 (Bộ Tài chính): thu NSNN 2022 đạt 1.803,6 nghìn tỷ, 127,8% dự toán; dầu thô 176% dự toán; thuế TNCN vượt 38,5% dự toán; thuế bảo vệ môi trường 72% dự toán do giảm thuế xăng dầu; trái phiếu Chính phủ phát hành 214,7 nghìn tỷ, lãi bình quân 3,48%\n"
      "• Em tự tính: 2.673.000 tỷ ÷ 102,3 triệu người ≈ 26,1 triệu/người (nhà 4 người ≈ 104,5 triệu); trả lãi 98,8 nghìn tỷ ÷ 102,3 triệu ≈ 0,97 triệu/người; "
      "11 tháng: doanh nghiệp 49,6% × 2.303,9 ≈ 1.143 nghìn tỷ, tiền sử dụng đất 19% × 2.303,9 ≈ 438 nghìn tỷ; 438 ÷ 203,2 (thuế TNCN ước CẢ NĂM) ≈ 2,15 lần (so số 11 tháng với số cả năm nên tỷ lệ thật cùng kỳ còn cao hơn); "
      "TNCN ÷ tổng thu, cùng ước tính tháng 10: 203,2 ÷ 3.055 ≈ 6,7%; thuế BVMT 17,7 ÷ 43,8 ≈ 40% dự toán; trái phiếu 392,4 ÷ 214,7 ≈ 1,8 lần. "
      "Chia đều theo dân số chỉ để hình dung độ lớn, không phải số tiền mỗi người nộp. Ví dụ giả định: lương Toàn 12 triệu/tháng; hóa đơn điện 1.000.000 + thuế GTGT 8% = 80.000 đồng; tổng thuế trên hóa đơn tháng 11 của nhà Toàn 215.000 đồng. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Thuế, ngân sách, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính nhà mình đang góp bao nhiêu qua hóa đơn: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-07', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 7/12 đã đủ thì chuyển 8/12 hoặc kho dự phòng (đề dùng được tới khi có số thu chi cả năm 2026, khoảng đầu 1/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['thu ngân sách 2026', 'thu ngân sách 11 tháng', 'bội chi ngân sách', 'thuế VAT 8%', 'giảm thuế giá trị gia tăng', 'tiền sử dụng đất', 'thuế thu nhập cá nhân', 'trái phiếu Chính phủ', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['THU VƯỢT 21%', 'CHI VƯỢT 16%'], badge='ƯỚC CẢ NĂM, VẪN ĐI VAY', bia_anh=HCM,
    bia_hook_b=['26 TRIỆU', 'MỖI NGƯỜI?'], badge_b='AI GÓP THẬT?',
    bia_hook_c=['TIỀN ĐẤT GẤP 2', 'THUẾ TNCN'], badge_c='CHƯA HẾT NĂM',
    reel_hook='THU VƯỢT 5,7% DỰ TOÁN|VẪN ĐI VAY???',
    fb_post=("Thu ngân sách 11 tháng 2026 ước 2.673 nghìn tỷ, vượt 5,7% dự toán năm (Bộ Tài chính) – vậy sao vẫn đi vay?\n"
             "👉 Bộ Tài chính ước cả năm: thu vượt 20,8% dự toán nhưng chi cũng bằng 116,4% dự toán; tiền vay còn để trả nợ gốc cũ đến hạn\n👉 11 tháng, tiền sử dụng đất đã hơn gấp đôi thuế TNCN ước cả năm (em tự tính từ số Bộ Tài chính)\n"
             "Nhà anh chị đã từng cộng dòng thuế trên hóa đơn chưa?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: THU NGÂN SÁCH VƯỢT 5,7%%, VẪN ĐI VAY (NV1 4/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
