# -*- coding: utf-8 -*-
# NV1 25/12/2026 – VIDEO DÀI kênh chính "Trợ Cấp Nghỉ Hưu: Dư Gần 3 Năm, Nhận 18 Hay 32 Triệu?" (KEY CH3112HU, lô 20261225_0202, đăng thứ Năm 31/12/2026 10:00)
# Góc: khoản trợ cấp MỘT LẦN khi nghỉ hưu cho người đóng BHXH dư năm. KHÁC CH2812LH (lương hưu tăng 8%) và CH2212BH (rút BHXH một lần).
# Nguồn (mở trang gốc 25/12/2026):
#  - VnEconomy 24/12/2026 (bài gợi đề, dẫn BHXH Việt Nam): Luật 53/2026/QH16 sửa Luật BHXH 2024, hiệu lực 1/3/2027; 0,5 và 2 tháng lương bình quân cho mỗi năm dư; ví dụ 8 tháng lẻ làm tròn 1 năm.
#  - ketoanthienung.net (đăng toàn văn Luật 53/2026/QH16): khoản 15 Điều 1 sửa khoản 2 Điều 68 – tháng lẻ trước tuổi nghỉ hưu chuyển sang giai đoạn đóng sau thời điểm đủ tuổi;
#    Điều 2: hiệu lực 1/3/2027; hồ sơ đã nộp chưa giải quyết trước ngày này theo luật cũ, trừ khi có quy định khác có lợi hơn. Luật này không sửa khoản 6 Điều 5.
#  - LuatVietnam (bản tiếng Anh, mở 25/12/2026): xác nhận khoản 15 Điều 1, hiệu lực 1/3/2027. Thị trường Tài chính Tiền tệ 16/12/2026: Quốc hội thông qua 21/11/2026.
#  - Báo Văn Hoá 9/12/2026: Điều 68 – nam đóng trên 35 năm, nữ trên 30 năm; 0,5 lần (trước tuổi), 2 lần (sau tuổi); khoản này nhận ngoài lương hưu, khác BHXH một lần.
#  - Tiền Phong qua CafeF 21/11/2026: mức lương hưu tối đa 75% ứng nam 35 năm, nữ 30 năm; ví dụ chuyển tháng lẻ.
#  - LuatVietnam 24/6/2026: quy định hiện hành (khoản 6 Điều 5 Luật BHXH 2024) – lẻ 1–6 tháng tính nửa năm, 7–11 tháng tính một năm. (Đề xuất 0,25/0,5/0,75 trong dự thảo tháng 6 KHÔNG có trong luật được đăng.)
#  - Luật sư Việt Nam 22/7/2025: Điều 14 Thông tư 12/2025/TT-BNV. Thông tư 12/2025 Điều 15 (Thư viện Pháp luật, bản tiếng Anh): người làm tiếp sau tuổi hưởng lương hưu từ tháng liền sau tháng chấm dứt hợp đồng.
#  - Thư viện Pháp luật 29/3/2026: tuổi nghỉ hưu năm 2026 nữ 57 tuổi, nam 61 tuổi 6 tháng.
#  - Lần trước: VOV 9/11/2018 – Nghị định 153/2018/NĐ-CP: bù lương hưu cho nữ bắt đầu hưởng 1/1/2018–31/12/2021, đóng 20 năm đến 29 năm 6 tháng, cao nhất 12,31%; hiệu lực 24/12/2018.
# Em tự tính (VÍ DỤ GIẢ ĐỊNH, bình quân tiền lương đóng BHXH 8 triệu, giữ nguyên): cô Hoà sinh 7/1969, tròn 57 tháng 7/2026; đóng tới hết 7/2026 được 32 năm 6 tháng = dư 2 năm 6 tháng (tới 31/12/2026: 2 năm 11 tháng).
#   Nghỉ hết 31/12/2026 (luật hiện hành): trước tuổi 2n6t -> 2,5 x 0,5 = 1,25 tháng = 10 tr; sau tuổi 8–12/2026 = 5 tháng -> 0,5 x 2 = 1 tháng = 8 tr; cộng 18 tr.
#   Nghỉ hết 31/3/2027 (luật mới): trước tuổi 2 năm x 0,5 = 1 tháng = 8 tr; sau tuổi 6 + 8 = 14 tháng -> 1,5 x 2 = 3 tháng = 24 tr; cộng 32 tr.
#   Nghỉ hết 31/3/2027 nếu theo cách cũ: 10 + (8 tháng -> 1 năm x 2 = 16) = 26 tr. Vậy 14 tr chênh = 8 tr do đóng thêm 3 tháng + 6 tr do luật mới. Lương hưu 75% x 8 = 6 tr/tháng.
#   Ba tháng đầu 2027: nghỉ luôn 3 x 6 = 18 tr lương hưu; ký thêm 3 x 9 (giả định) + 14 = 41 tr; chênh 23 tr (chưa trừ bảo hiểm, xăng xe).
# Cô Hoà, chú Thắng, cô Lan là nhân vật minh hoạ. Nam Định từ 1/7/2025 thuộc Ninh Bình.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261225_0202'
KEY = 'CH3112HU'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
CHO = 'File:Hoang Mai apartment complexes in 2016.jpg'
COM = 'File:White_rice_at_a_restaurant.jpg'
XE = 'File:Lascar Ho Chi Minh City - The capital of motorbikes (4607953274).jpg'
PHO = 'File:Old Quarter street scene, Hanoi (9) (38441045676).jpg'
PHO2 = 'File:Pho Restaurant, Hanoi, Vietnam (8120871726).jpg'
RUONG = 'File:Rice paddy in Vietnam (39598961285).jpg'
XUONG = 'File:Haiphong industrial park and docks in 2015 02.jpg'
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

HOA = 'me'; THANG = 'bohung'; LAN = 'trang'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('ĐÓNG BẢO HIỂM DƯ NĂM', 'CÓ KHOẢN NHẬN RIÊNG'), cols=CC, noti=dict(gio='19:30', ngay='Thứ Năm 24/12', items=[
        ('Tin tức', 'Tóm tắt theo VnEconomy · 24/12/2026', 'Sửa đổi cách tính trợ cấp một lần khi nghỉ hưu', V_),
        ('Tin nhắn', 'Phòng nhân sự xí nghiệp', 'Chị Hoà chọn giúp em: nghỉ hết tháng 12, hay ký thêm 3 tháng?', G_)]),
      say=("Nhà anh chị có ai sắp nghỉ hưu mà đóng bảo hiểm xã hội dư năm không? "
           "Tối thứ Năm, cô Hoà, năm mươi bảy tuổi, kế toán xí nghiệp ở Nam Định, nay thuộc Ninh Bình, nhận hai tin cùng lúc. "
           "Một tin báo: khoản trợ cấp một lần khi nghỉ hưu sắp đổi cách tính. Một tin của phòng nhân sự: cô nghỉ hết tháng Mười Hai, hay ký thêm ba tháng?")),
 dict(k='giay', cap=('CÙNG MỘT NGƯỜI, HAI NGÀY NGHỈ', '18 TRIỆU HAY 32 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='KHOẢN NHẬN MỘT LẦN CỦA CÔ HOÀ (VÍ DỤ GIẢ ĐỊNH)', so='Bình quân tiền lương đóng bảo hiểm 8 triệu/tháng · em tự tính theo luật', dau='EM TÍNH', dieu=[
        ('Nghỉ hết tháng 12/2026', '18 TRIỆU Đ'), ('Nghỉ hết tháng 3/2027', '32 TRIỆU Đ')]),
      say=("Vẫn một người, vẫn cuốn sổ ấy. Nghỉ cách nhau ba tháng, khoản nhận một lần là mười tám triệu, hoặc ba mươi hai triệu. "
           "Nhưng khoan vội chọn số to. Cuối phim có phép thử năm phút cho người sắp nghỉ hưu nhà mình.")),
 D3('pk', (HOA, 'dienthoai', 'worried'), (THANG, 'noi', 'smile'), 'TỐI THỨ NĂM 24/12 · NHÀ CÔ HOÀ, NAM ĐỊNH', ('"BÀ LÀM KẾ TOÁN', 'MÀ KHÔNG TÍNH ĐƯỢC À?"'),
    ("Chú Thắng, chồng cô, trêu: bà làm kế toán cả đời mà không tính được à? "
     "Cô Hoà cười, lấy ra tập giấy: căn cước, bản ghi quá trình đóng bảo hiểm, và tờ đơn xin nghỉ viết sẵn.")),
 dict(k='checklist', anh=PHO, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tháng sinh trên căn cước', V_), ('2. Con số đứng sau chữ "năm"', V_), ('3. Ngày ghi trên tờ đơn', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, tháng sinh trên căn cước của cô Hoà. "
           "Hai, con số đứng sau chữ năm, trên bản ghi quá trình đóng. Ba, ngày ghi trên tờ đơn xin nghỉ.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Khoản tiền này là gì?', cap=('AI ĐƯỢC TÍNH LÀ ĐÓNG DƯ?', 'NỮ TRÊN 30, NAM TRÊN 35 NĂM'), cols=CC, moc=True, giay=dict(
        tieu_de='TRỢ CẤP MỘT LẦN KHI NGHỈ HƯU', so='Điều 68 Luật Bảo hiểm xã hội 2024 · Báo Văn Hoá 9/12/2026', dau='TIN THẬT', dieu=[
        ('Lao động nữ', 'ĐÓNG TRÊN 30 NĂM'), ('Lao động nam', 'ĐÓNG TRÊN 35 NĂM'), ('Nhận thế nào', 'MỘT LẦN, NGOÀI LƯƠNG HƯU')]),
      say=("Lương hưu cao nhất bằng bảy mươi lăm phần trăm mức lương bình quân đóng bảo hiểm. Phụ nữ đóng đủ ba mươi năm là chạm mức ấy, đàn ông thì ba mươi lăm năm. "
           "Đóng thêm nữa, tỷ lệ lương hưu không tăng. Số năm đóng dư được trả bằng tiền, một lần, lúc nghỉ hưu.")),
 dict(k='text', anh=CHO, cap=('ĐỪNG NHẦM VỚI', 'RÚT BẢO HIỂM MỘT LẦN'), cols=CR,
      say=("Anh chị đừng nhầm với rút bảo hiểm xã hội một lần. Rút một lần là lấy hết ra, về sau không còn lương hưu từ phần đã rút. "
           "Còn khoản này, cô Hoà nhận thêm, lương hưu hằng tháng vẫn nguyên.")),
 dict(k='noti', cap=('BẢN GHI QUÁ TRÌNH ĐÓNG', 'CỦA CÔ HOÀ (VÍ DỤ)'), cols=CC, moc=True, noti=dict(gio='20:15', ngay='Thứ Năm 24/12', items=[
        ('Ứng dụng bảo hiểm', 'Quá trình đóng của cô Hoà', 'Tính đến hết tháng 7/2026: 32 năm 6 tháng', V_),
        ('Tin nhắn', 'Chú Thắng', 'Tôi đóng 33 năm, còn hơn bà!', G_)]),
      say=("Bản ghi trên điện thoại của cô: đến hết tháng Bảy vừa rồi, cô đóng được ba mươi hai năm, sáu tháng. "
           "Chú Thắng nhắn sang khoe: sổ của chú những ba mươi ba năm, còn hơn vợ.")),
 D3('pk', (THANG, 'noi', 'worried'), (HOA, 'noi', 'smile'), 'TỐI THỨ NĂM 24/12 · NHÀ CÔ HOÀ', ('"ÔNG PHẢI QUÁ 35 NĂM', 'CƠ, ÔNG ƠI"'),
    ("Cô Hoà cười: ông phải quá ba mươi lăm năm cơ. Chú Thắng còn thiếu hai năm mới tới mốc, nên chưa có đồng nào của khoản này. "
     "Cùng một nhà, hai cái mốc khác nhau."), nguoc=True),
 dict(k='giay', cap=('LƯƠNG BÌNH QUÂN LÀ GÌ?', 'CÔ HOÀ: 8 TRIỆU (VÍ DỤ)'), cols=CC, moc=True, giay=dict(
        tieu_de='HAI CON SỐ CẦN CÓ TRƯỚC KHI TÍNH', so='Hồ sơ cô Hoà · ví dụ giả định', dau='SỔ TAY', dieu=[
        ('Bình quân lương đóng bảo hiểm', '8.000.000 Đ'), ('Lương hưu mức cao nhất 75%', '6.000.000 Đ')]),
      say=("Mọi phép tính dựa vào mức bình quân tiền lương đóng bảo hiểm, tức trung bình các mức lương đã dùng để đóng, không phải lương tháng cuối. "
           "Em giả định của cô Hoà là tám triệu. Khi ấy lương hưu của cô khoảng sáu triệu mỗi tháng. "
           "Điều này nghĩa là gì với túi tiền? Mười tám triệu bằng ba tháng lương hưu, ba mươi hai triệu bằng hơn năm tháng.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Hai tờ giấy trên bàn', cap=('XÍ NGHIỆP CHO CÔ CHỌN', 'TRẢ LỜI TRƯỚC 31/12'), cols=CC, moc=True, giay=dict(
        tieu_de='HAI TỜ GIẤY PHÒNG NHÂN SỰ ĐƯA (TRUYỆN MINH HOẠ)', so='Sáng thứ Sáu 25/12/2026', dau='CHỜ KÝ', dieu=[
        ('Tờ thứ nhất: đơn xin nghỉ', 'HẾT 31/12/2026'), ('Tờ thứ hai: ký thêm hợp đồng', 'ĐẾN HẾT 31/3/2027')]),
      say=("Sáng thứ Sáu, phòng nhân sự đưa cô hai tờ giấy. Một tờ là đơn xin nghỉ, nghỉ hết ngày ba mươi mốt tháng Mười Hai. "
           "Một tờ là hợp đồng ký thêm ba tháng. Cô chưa nhận lương hưu, nên đi làm tiếp thì vẫn đóng bảo hiểm tiếp. Xí nghiệp cần câu trả lời trước ngày cuối năm.")),
 D3('cf', (HOA, 'noi', 'worried'), (LAN, 'noi', 'smile'), 'TRƯA THỨ SÁU 25/12 · QUÁN CÀ PHÊ VỈA HÈ', ('"CỨ KÝ THÊM ĐI', 'AI CHẢ BẢO THẾ"'),
    ("Trưa thứ Sáu, cô Hoà ngồi cà phê với cô Lan, đồng nghiệp cũ. Cô Lan bảo: cứ ký thêm đi, ai chả bảo thế. "
     "Cô Hoà hỏi lại: thế thêm được bao nhiêu? Cô Lan lắc đầu, chịu.")),
 D3('cf', (HOA, 'dienthoai', 'worried'), (LAN, 'noi', 'worried'), 'TRƯA THỨ SÁU 25/12 · QUÁN CÀ PHÊ VỈA HÈ', ('CÔ LAN NHÌN TỜ CĂN CƯỚC', '"CHỊ SINH THÁNG BẢY À?"'),
    ("Cô Lan cầm tập giấy lên xem, dừng ở tờ căn cước: chị sinh tháng Bảy à? "
     "Cô Hoà gật: tháng Bảy năm sáu chín. Cô Lan ừ một tiếng, rồi đặt tờ căn cước xuống."), nguoc=True),
 dict(k='text', anh=XE, cap=('CÙNG CƠ QUAN, CÙNG TUỔI', 'MỖI NGƯỜI MỘT CON SỐ'), cols=CC,
      say=("Hai người làm cùng phòng, cùng tuổi, khoản này vẫn có thể lệch nhau cả chục triệu. Vì sao, xin để tới chương ghép chi tiết.")),
 D3('nh', (HOA, 'noi', 'smile'), (THANG, 'noi', 'smile'), 'CHIỀU THỨ SÁU 25/12 · QUẦY GIAO DỊCH', ('"TÔI ĐỊNH GỬI SỔ', 'KHOẢN SẮP NHẬN"'),
    ("Chiều thứ Sáu, hai vợ chồng ra quầy giao dịch, hỏi mở sổ tiết kiệm cho khoản sắp nhận. "
     "Chú Thắng nói luôn: gửi hết khoản ấy nhé. Nhân viên hỏi: cô đã cầm quyết định chưa ạ?"), nv=True),
 D3('nh', (HOA, 'noi', 'worried'), (THANG, 'noi', 'worried'), 'CHIỀU THỨ SÁU 25/12 · QUẦY GIAO DỊCH', ('CHƯA CÓ QUYẾT ĐỊNH', 'THÌ CHƯA CÓ TIỀN'),
    ("Hai vợ chồng nhìn nhau. Tờ đơn còn chưa ký, lấy đâu ra quyết định. "
     "Cô Hoà kéo chú về, bảo phải hỏi cho ra lẽ đã, kẻo tính cua trong lỗ."), nguoc=True, nv=True),
 dict(k='noti', cap=('CON GÁI NHẮN VỀ', '"BỐ MẸ KHOAN KÝ NHÉ"'), cols=CC, moc=True, noti=dict(gio='18:40', ngay='Thứ Sáu 25/12', items=[
        ('Tin nhắn', 'Con gái', 'Bố mẹ khoan ký tờ nào nhé', G_), ('Tin nhắn', 'Con gái', 'Chủ Nhật con đưa bố mẹ đi hỏi', G_)]),
      say=("Con gái nhắn về: bố mẹ khoan ký tờ nào nhé. Rồi hẹn Chủ nhật đưa cả nhà đi hỏi cho rõ.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: những người mẹ nghỉ hưu năm 2018', cap=('NĂM 2018: ĐỔI CÁCH TÍNH', 'NHIỀU LAO ĐỘNG NỮ BỊ THIỆT'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · ĐỔI CÁCH TÍNH LƯƠNG HƯU', so='Nghị định 153/2018/NĐ-CP · VOV 9/11/2018', dau='LẦN TRƯỚC', dieu=[
        ('Ai được bù', 'NỮ, NGHỈ HƯU 2018 ĐẾN 2021'), ('Đã đóng', '20 NĂM ĐẾN 29 NĂM 6 THÁNG'), ('Mức bù cao nhất', '12,31% LƯƠNG HƯU')]),
      say=("Luật đổi, người sắp nghỉ hưu hồi hộp, chuyện này từng có. Năm hai nghìn không trăm mười tám, cách tính lương hưu thay đổi, lao động nữ chịu thiệt hơn nam. "
           "Cuối năm ấy, Chính phủ ra nghị định bù thêm cho họ, người cao nhất được bù hơn mười hai phần trăm lương hưu.")),
 dict(k='text', anh=XUONG, cap=('BÀI HỌC NĂM 2018', 'HỎI TRƯỚC, KÝ SAU'), cols=CC,
      say=("Với người về hưu sống bằng một khoản tiền cố định, vài phần trăm cũng là mấy bữa chợ. "
           "Bài học của năm ấy rất đơn giản: hỏi cho rõ trước, rồi hẵng ký.")),
 dict(k='checklist', anh=RUONG, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: sửa luật bảo hiểm xã hội', V_), ('Giống: chạm người sắp nghỉ hưu', V_), ('Khác: nay là khoản một lần', G_), ('Khác: nay áp cho cả nam và nữ', G_)],
      say=("Hai điểm giống: đều do sửa luật bảo hiểm xã hội, và đều chạm tới người sắp nghỉ hưu. "
           "Hai điểm khác: lần trước là lương hưu hằng tháng, lần này là khoản nhận một lần. Lần trước chỉ lao động nữ được bù, lần này áp cho cả nam lẫn nữ.")),
 D3('pk', (HOA, 'noi', 'worried'), (THANG, 'noi', 'worried'), 'TỐI THỨ SÁU 25/12 · NHÀ CÔ HOÀ', ('THÁNG BẢY? SỐ SÁU?', 'SAO AI CŨNG BẢO KHOAN KÝ?'),
    ("Tối đó, cô Hoà viết ba câu sau tờ đơn. Sinh tháng Bảy thì liên quan gì? Con số sáu lẻ loi kia để làm gì? "
     "Và ngày trên tờ đơn, sao ai cũng bảo khoan ký?")),
 # ---- Chương 4
 D3('vp', HUY, (HOA, 'noi', 'worried'), 'CHIỀU CHỦ NHẬT 27/12 · VĂN PHÒNG', ('"TÔI KÝ TỜ NÀO', 'THÌ ĐÚNG HẢ CHÁU?"'),
    ("Chiều Chủ nhật, cả nhà ghé văn phòng em. Cô Hoà đặt hai tờ giấy lên bàn: cô ký tờ nào thì đúng? "
     "Em xin ghép ba chi tiết trước, theo đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (HOA, 'noi', 'worried'), 'CHI TIẾT 1 · THÁNG SINH TRÊN CĂN CƯỚC', ('CHI TIẾT 1: TRƯỚC TUỔI 0,5', 'SAU TUỔI 2 THÁNG LƯƠNG'),
    ("Chi tiết một, tháng sinh. Năm nay tuổi nghỉ hưu của nữ là năm mươi bảy, cô tròn tuổi vào tháng Bảy. Tháng ấy cắt cuốn sổ làm hai khúc. "
     "Năm dư đóng trước tuổi nghỉ hưu, mỗi năm được nửa tháng lương bình quân. Năm dư đóng sau tuổi, mỗi năm được hai tháng lương, gấp bốn lần."), nguoc=True),
 D3('vp', HUY, (HOA, 'noi', 'worried'), 'CHI TIẾT 2 · CON SỐ ĐỨNG SAU CHỮ "NĂM"', ('CHI TIẾT 2: 6 THÁNG LẺ', 'ĐƯỢC CHUYỂN SANG KHÚC SAU'),
    ("Chi tiết hai, sáu tháng lẻ đứng sau ba mươi hai năm. Theo cách đang áp dụng, sáu tháng này nằm ở khúc trước, tính là nửa năm, hưởng mức thấp. "
     "Luật mới chuyển những tháng lẻ ấy sang khúc sau tuổi nghỉ hưu, cộng chung với các tháng đóng thêm, để tính theo mức hai tháng lương.")),
 dict(k='giay', cap=('THÁNG LẺ LÀM TRÒN THẾ NÀO?', '1-6: NỬA NĂM, 7-11: MỘT NĂM'), cols=CC, moc=True, giay=dict(
        tieu_de='CÁCH LÀM TRÒN THÁNG LẺ', so='Khoản 6 Điều 5 Luật BHXH 2024 · LuatVietnam 24/6/2026', dau='TIN THẬT', dieu=[
        ('Lẻ 1 đến 6 tháng', 'TÍNH NỬA NĂM'), ('Lẻ 7 đến 11 tháng', 'TÍNH MỘT NĂM')]),
      say=("Quy tắc làm tròn thì đơn giản: lẻ từ một đến sáu tháng tính nửa năm, từ bảy đến mười một tháng tính một năm. "
           "Vì thế chỉ thêm vài tháng, con số có thể nhảy hẳn một nấc.")),
 D3('vp', HUY, (HOA, 'noi', 'worried'), 'CHI TIẾT 3 · NGÀY GHI TRÊN TỜ ĐƠN', ('CHI TIẾT 3: MỐC 1/3/2027', 'LUẬT MỚI BẮT ĐẦU ÁP DỤNG'),
    ("Chi tiết ba, ngày trên tờ đơn. Luật sửa đổi có hiệu lực từ mùng một tháng Ba năm hai nghìn không trăm hai mươi bảy. "
     "Nghỉ hết tháng Mười Hai, cô hưởng lương hưu từ tháng Một, hồ sơ tính theo cách cũ. "
     "Hồ sơ nộp trước mốc ấy mà chưa giải quyết xong cũng theo luật cũ, trừ khi có quy định khác lợi hơn cho người hưởng."), nguoc=True),
 dict(k='giay', cap=('NGHỈ HẾT 31/12/2026', 'CỘNG LẠI 18 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='TỜ THỨ NHẤT: CÁCH TÍNH ĐANG ÁP DỤNG (EM TÍNH)', so='Ví dụ giả định 8 triệu · em hiểu theo khoản 6 Điều 5, cần cơ quan bảo hiểm xác nhận', dau='EM TÍNH', dieu=[
        ('Trước tuổi: 2,5 năm x 0,5 x 8 tr', '10 TRIỆU Đ'), ('Sau tuổi: 5 tháng = 0,5 năm x 2 x 8 tr', '8 TRIỆU Đ'), ('Cộng', '18 TRIỆU Đ')]),
      say=("Tờ thứ nhất. Khúc trước dư hai năm rưỡi, được mười triệu. "
           "Khúc sau, từ tháng Tám đến tháng Mười Hai, làm tròn thành nửa năm, được tám triệu. Cộng lại mười tám triệu.")),
 dict(k='giay', cap=('NGHỈ HẾT 31/3/2027', 'CỘNG LẠI 32 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='TỜ THỨ HAI: CÁCH TÍNH TỪ 1/3/2027 (EM TÍNH)', so='Ví dụ giả định 8 triệu · em hiểu theo khoản 6 Điều 5, cần cơ quan bảo hiểm xác nhận', dau='EM TÍNH', dieu=[
        ('Trước tuổi: 2 năm x 0,5 x 8 tr', '8 TRIỆU Đ'), ('Sau tuổi: 6 + 8 = 14 tháng', 'TÍNH 1,5 NĂM'), ('1,5 năm x 2 x 8 tr', '24 TRIỆU Đ'), ('Cộng', '32 TRIỆU Đ')]),
      say=("Tờ thứ hai. Khúc trước chỉ còn hai năm tròn, được tám triệu. "
           "Khúc sau gồm sáu tháng lẻ chuyển sang và tám tháng đóng thêm, là mười bốn tháng, làm tròn thành một năm rưỡi, được hai mươi bốn triệu. Cộng lại ba mươi hai triệu. Đây là cách em hiểu quy tắc làm tròn.")),
 dict(k='bars', anh=HN, cap=('CHÊNH 14 TRIỆU', 'LUẬT MỚI CHỈ GÓP 6 TRIỆU'), cols=CR, moc=True,
      top='VÍ DỤ GIẢ ĐỊNH, TRIỆU ĐỒNG · EM HIỂU THEO KHOẢN 6 ĐIỀU 5, CẦN CƠ QUAN BẢO HIỂM XÁC NHẬN',
      bars=[('Nghỉ tháng 12', 18, X_, '18 TRIỆU'), ('T3, cách cũ', 26, V_, '26 TRIỆU'), ('T3, luật mới', 32, G_, '32 TRIỆU')],
      say=("Chênh mười bốn triệu, nhưng luật mới chỉ góp sáu triệu. Tám triệu còn lại là do cô đi làm và đóng thêm ba tháng. "
           "Nghĩa là dù luật không đổi, nghỉ tháng Ba cô cũng đã được hai mươi sáu triệu.")),
 D3('vp', HUY, (HOA, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA CÔ HOÀ', ('KÝ THÊM: NHẬN MỘT LẦN NHIỀU HƠN', 'NHƯNG LƯƠNG HƯU LÙI 3 THÁNG'),
    ("Vậy em trả lời thẳng. Riêng khoản một lần, tờ thứ hai nhiều hơn mười bốn triệu: tám triệu là do cô đóng thêm ba tháng, chỉ sáu triệu là do luật mới. "
     "Nhưng ba tháng ấy cô chưa nhận lương hưu, khoảng sáu triệu mỗi tháng, đổi lại cô có lương đi làm. "
     "Nên đừng chỉ nhìn khoản một lần, phải đặt cả ba tháng ấy lên bàn cân.")),
 dict(k='giay', cap=('BA THÁNG ĐẦU NĂM 2027', 'ĐẶT HAI TỜ CẠNH NHAU'), cols=CC, moc=True, giay=dict(
        tieu_de='THÁNG 1 ĐẾN THÁNG 3/2027 CỦA CÔ HOÀ (EM TÍNH)', so='Giả định lương đi làm 9 triệu/tháng · chưa trừ bảo hiểm, xăng xe', dau='EM TÍNH', dieu=[
        ('Nghỉ luôn: 3 tháng lương hưu', '18 TRIỆU Đ'), ('Ký thêm: 3 tháng lương', '27 TRIỆU Đ'), ('Ký thêm: khoản một lần nhiều hơn', '14 TRIỆU Đ')]),
      say=("Giả định lương đi làm chín triệu một tháng. Ký thêm, cô có lương ba tháng, cộng mười bốn triệu, tổng bốn mươi mốt triệu. Nghỉ luôn, cô có ba tháng lương hưu, mười tám triệu. "
           "Chênh khoảng hai mươi ba triệu, đổi bằng ba tháng dậy sớm đi làm. Đáng hay không, chỉ cô mới biết.")),
 dict(k='text', anh=XE, cap=('MỖI NGƯỜI MỘT KẾT QUẢ', 'NHỜ BẢO HIỂM TÍNH'), cols=CC,
      say=("Đó là con số của cô Hoà. Số tháng lẻ của mỗi người mỗi khác, nên đừng lấy con số của người khác, hãy nhờ cơ quan bảo hiểm tính cho mình.")),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường của cô Hoà', anh=PHO2, cap=('3 CON ĐƯỜNG', 'TRƯỚC NGÀY 31/12'), cols=CC, moc=True,
      cards=[('NGHỈ HẾT THÁNG 12', 'Nhận lương hưu từ tháng 1', 'Khoản một lần 18 triệu'), ('KÝ THÊM 3 THÁNG', 'Có lương, lùi lương hưu', 'Khoản một lần 32 triệu'), ('HỎI RỒI MỚI KÝ', 'Nhờ bảo hiểm tính 2 ngày', 'Lấy câu trả lời bằng giấy')],
      say=("Em không chọn thay cô. Một, nghỉ luôn, nhận lương hưu từ tháng Một, giữ sức khỏe. "
           "Hai, ký thêm ba tháng nếu còn khỏe và thích việc. "
           "Ba, trước khi ký, nhờ cơ quan bảo hiểm xã hội tính cả hai ngày nghỉ, lấy câu trả lời bằng giấy.")),
 dict(k='call', cap=('"CHÁU TÍNH GIÚP CÔ', 'CẢ HAI NGÀY NGHỈ NHÉ?"'), cols=CC, moc=True, call=dict(ten='Bảo hiểm xã hội', phu='Đang gọi', mau=G_, loi=[
        'Cháu tính giúp cô hai ngày nghỉ', 'Cô mang sổ và căn cước ra nhé']),
      say=("Sáng thứ Hai, cô Hoà gọi cơ quan bảo hiểm xã hội, xin tính giúp cả hai ngày nghỉ. Người bên kia hẹn cô mang sổ và căn cước ra.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=COM, cap=('PHÉP THỬ 5 PHÚT', 'MỞ BẢN GHI QUÁ TRÌNH ĐÓNG'), cols=CC, moc=True,
      items=[('A. Chưa quá 30 (nữ), 35 (nam)', R_), ('B. Đã quá, chưa tới tuổi nghỉ', V_), ('C. Đã quá, đã qua tuổi nghỉ', G_)],
      say=("Phép thử cho nhà mình: mở bản ghi quá trình đóng của người sắp nghỉ hưu, xem số năm. "
           "A, chưa quá ba mươi năm với nữ, ba mươi lăm năm với nam: chưa có khoản này. "
           "B, đã quá mốc nhưng chưa tới tuổi nghỉ hưu: mỗi năm dư được nửa tháng lương. "
           "C, đã quá mốc và vẫn đóng sau tuổi nghỉ hưu: ngày nghỉ rất đáng tính kỹ.")),
 dict(k='checklist', anh=PHO, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN THÁNG BA'), cols=CC, moc=True,
      items=[('Số năm và tháng lẻ trên sổ', V_), ('Hướng dẫn thi hành luật mới', V_), ('Tháng bắt đầu nhận lương hưu', V_)],
      say=("Ba điều nên theo dõi. Một, số năm và số tháng lẻ trên sổ, sai thì sửa sớm. "
           "Hai, văn bản hướng dẫn thi hành luật mới, nhất là cho người nghỉ sát mùng một tháng Ba. Ba, tháng bắt đầu nhận lương hưu ghi trên quyết định.")),
 D3('cf', (HOA, 'noi', 'relief'), (THANG, 'noi', 'smile'), 'KẾT · CHIỀU THỨ TƯ 30/12 · QUÁN CÀ PHÊ VỈA HÈ', ('HAI TỜ GIẤY', 'MỘT CÂY BÚT'),
    ("Chiều thứ Tư, hai vợ chồng ngồi quán quen. Cô Hoà đặt hai tờ giấy cạnh nhau, dưới mỗi tờ ghi một con số do chính cô kiểm lại. "
     "Chú Thắng đưa bút, cười: bà chọn tờ nào cũng được, sáng mai đã có người chở đi."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'NGƯỜI SẮP NGHỈ HƯU NHÀ ANH CHỊ'), cols=CC,
      say=("Người sắp nghỉ hưu nhà anh chị đang ở đâu? A, chưa quá mốc. B, đã quá mốc nhưng chưa tới tuổi. Hay C, đã quá mốc và đã qua tuổi nghỉ hưu? "
           "Nếu là cô Hoà, anh chị sẽ ký tờ nào?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Trợ Cấp Nghỉ Hưu: Dư Gần 3 Năm, Nhận 18 Hay 32 Triệu?'
MT = ("Đóng bảo hiểm xã hội dư năm (nữ trên 30 năm, nam trên 35 năm), khi nghỉ hưu được nhận thêm trợ cấp một lần, ngoài lương hưu hằng tháng. Cách tính khoản này vừa được sửa bằng Luật 53/2026/QH16. "
      "Người sắp nghỉ hưu nhận bao nhiêu, nghỉ cuối tháng 12/2026 hay cuối tháng 3/2027 khác gì? "
      "Chuyện cô Hoà, 57 tuổi, kế toán xí nghiệp ở Nam Định (nay thuộc Ninh Bình), và chồng là chú Thắng. Ba chi tiết, một lần trước (năm 2018) và một phép thử 5 phút. "
      "18 triệu và 32 triệu là ví dụ giả định với bình quân tiền lương đóng bảo hiểm 8 triệu đồng/tháng, hồ sơ đóng dư là ví dụ giả định; mỗi người một kết quả, nên nhờ cơ quan bảo hiểm xã hội tính cho hồ sơ của mình.\n\n"
      "Nguồn số liệu:\n"
      "• Luật 53/2026/QH16 sửa đổi Luật Bảo hiểm xã hội 2024 (khoản 15 Điều 1, Điều 2), Quốc hội thông qua 21/11/2026 – theo VnEconomy 24/12/2026, LuatVietnam, Thị trường Tài chính Tiền tệ 16/12/2026\n"
      "• Báo Văn Hoá 9/12/2026; Tiền Phong/CafeF 21/11/2026: Điều 68 Luật Bảo hiểm xã hội 2024, số năm đóng của nam và nữ, mức lương hưu tối đa 75%\n"
      "• LuatVietnam 24/6/2026: khoản 6 Điều 5 Luật Bảo hiểm xã hội 2024; Luật sư Việt Nam 22/7/2025: Thông tư 12/2025/TT-BNV\n"
      "• Thư viện Pháp luật 29/3/2026: tuổi nghỉ hưu năm 2026\n"
      "• Lần trước – VOV 9/11/2018: Nghị định 153/2018/NĐ-CP điều chỉnh lương hưu lao động nữ nghỉ hưu 2018–2021\n"
      "• Em tự tính: các số tiền của cô Hoà, theo Điều 68 và quy tắc trên, giả định mức bình quân giữ nguyên 8 triệu. Mốc A/B/C là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-31', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nên giữ đúng 31/12 (truyện chọn trước 31/12). Nếu phải dời: sửa mốc truyện; kiểm lại có nghị định/thông tư hướng dẫn Luật 53/2026/QH16 chưa',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['trợ cấp nghỉ hưu', 'trợ cấp một lần khi nghỉ hưu', 'nghỉ hưu 2027', 'đóng BHXH trên 30 năm', 'Luật BHXH sửa đổi 2026', 'Luật 53/2026/QH16', 'lương hưu 75%', 'đóng bảo hiểm xã hội dư năm', 'tuổi nghỉ hưu', 'chứng khoán Huy Nguyễn'],
    bia_hook=['NỮ QUÁ 30 NĂM', 'NAM QUÁ 35 NĂM'], badge='NGHỈ HƯU NHẬN THÊM', bia_anh=HN,
    bia_hook_b=['ĐÓNG DƯ NĂM', 'NHẬN THÊM GÌ?'], badge_b='SẮP NGHỈ HƯU 2027',
    bia_hook_c=['2 TỜ GIẤY', 'KÝ TỜ NÀO???'], badge_c='TRỢ CẤP NGHỈ HƯU',
    reel_hook='ĐÓNG BẢO HIỂM DƯ NĂM|NGHỈ HƯU NHẬN THÊM BAO NHIÊU???',
    fb_post=("Đóng bảo hiểm xã hội trên 30 năm (nữ) hoặc trên 35 năm (nam), khi nghỉ hưu có thêm một khoản nhận một lần, ngoài lương hưu. Cách tính vừa được sửa.\n"
             "👉 Cô Hoà, 57 tuổi, đóng dư gần 3 năm: nghỉ cuối tháng 12 hay ký thêm 3 tháng? Ví dụ bình quân lương đóng 8 triệu: 18 hay 32 triệu?\n👉 Nhưng số to hơn có chắc là lợi hơn?\n"
             "Ba chi tiết và một phép thử 5 phút cho người sắp nghỉ hưu nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: TRỢ CẤP MỘT LẦN KHI NGHỈ HƯU (NV1 25/12/2026). %d cảnh 3D.\n" % n3 +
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
