# -*- coding: utf-8 -*-
# NV1 25/12/2026 – VIDEO DÀI kênh chính "Kiểm Định Khí Thải Xe Máy: Đo 0 Đồng, Sửa Tới 3 Triệu?" (KEY CH3012KT, lô 20261225_0103, đăng thứ Tư 30/12/2026 12:00)
# Nguồn (đã mở trang/văn bản gốc 25/12/2026):
#  - Thông tư 90/2026/TT-BXD (bản PDF ký số, Cổng văn bản Chính phủ, ký 18/12/2026, hiệu lực 5/2/2027), Điều 3: giá do cơ sở đăng kiểm quyết định, không vượt giá tối đa do Bộ trưởng Bộ Xây dựng ban hành; ĐÃ gồm VAT,
#    chưa gồm lệ phí cấp giấy (nếu có); ngoài giờ/ngày nghỉ trả thêm nhân công; đã đo bằng thiết bị thì trả 100% giá; lỗi do trạm thì không phải trả. THÔNG TƯ KHÔNG GHI MỨC TIỀN NÀO.
#  - VOV 3/9/2026: bản dự thảo – giá CHƯA gồm VAT (khác bản ban hành). Báo Hải Phòng 4/9/2026, VietnamPlus 3/9/2026: dự thảo, chưa có mức tiền.
#  - Quyết định 13/2026/QĐ-TTg (bản PDF, 2/4/2026, hiệu lực 16/5/2026): HN, TP.HCM từ 1/7/2027; TP trực thuộc TW khác 1/7/2028; tỉnh 1/7/2030; xe mô tô trước 2008 Mức 1, 2008–2016 Mức 2, 2017–30/6/2026 Mức 3;
#    từ 1/1/2028 HN, TP.HCM phải từ Mức 2; Điều 5.8d: địa phương có giải pháp để miễn phí lần đầu; Điều 6.2: trong 18 tháng phải đi kiểm định, sau đó mới tổ chức xử lý vi phạm.
#  - Tiền Phong 1/12/2026; Đại biểu Nhân dân 1/12/2026: TP.HCM Quyết định 7949/QĐ-UBND ngày 30/11/2026 – xử phạt từ 1/1/2029; khoảng 100 điểm trước 30/6/2027, 300 cuối 2027.
#  - Tuổi Trẻ 2/12/2026 (Sở Xây dựng TP.HCM): xe không đạt thì sửa rồi đo lại lần hai; giá dịch vụ đang chờ ban hành. Tuổi Trẻ 2/12/2026 (hỏi chuyên gia): máy đo CO và HC, hai khí không màu; nên đo thử trước.
#  - Tuổi Trẻ 22/12/2026: DỰ THẢO nghị quyết TP.HCM – hỗ trợ 100% phí lần đầu cho xe máy cá nhân ngoài Côn Đảo đến trước 1/7/2028. VnExpress 22/12/2026: dự thảo – xe ôm, giao hàng qua ứng dụng đổi sang xe điện trước 2030 được 5 triệu.
#  - Đại Đoàn Kết 11/12/2026: làm lại hơi, thay piston, xéc-măng với một số xe phổ thông khoảng 1,5–3 triệu; vệ sinh, thay bugi, lọc gió thường thấp hơn đáng kể (bài không ghi số); dùng năm SẢN XUẤT, không dùng năm đăng ký.
#  - SGGP 7/4/2026 (QCVN theo TT 92/2025/TT-BNNMT): Mức 2 CO 4,5%, HC xe 4 kỳ 1.200 ppm.
#  - Báo Đầu tư 11/2024 (Cục Đăng kiểm, TT 47/2024) và 24HMoney 16/4/2026 (dự thảo thông tư mới): đến 5 năm không phải mang xe tới; trên 5–12 năm 24 tháng/lần; trên 12 năm 12 tháng/lần. Phụ lục V TT 30/2026/TT-BXD (hiệu lực 1/7/2026) – NV1 giao theo người chấm; biên kịch chỉ mở được trang tóm tắt hethongphapluat (mốc 5 năm, trừ xe đã cải tạo động cơ/khí thải). 74,3 triệu xe máy.
#  - Đài Loan: TVBS 18/3/2025 (phí đo 80 Đài tệ do cơ quan môi trường trả, trễ hạn 500, quá 6 tháng tới 3.000); UDN 30/6/2026 (Bộ Môi trường: xe đủ 5 năm, đo hằng năm; 500 và 3.000).
#  - Thái Lan: Autospinn 18/12/2025 (xe từ 5 năm, khoảng 60 baht ở cơ quan vận tải, 100–150 baht ở trạm tư; kiểm tra xe nói chung).
# Em tự tính (python): 3.000.000/300.000 = 10 ngày chạy; 1.500.000/300.000 = 5 ngày; 30.000.000/300.000 = 100 ngày; 1/7/2027 + 18 tháng = 1/1/2029; 2026-2008 = 18, 2026-2010 = 16 (đều trên 12 tuổi); 1.200 ppm = 0,12%.
#   74,3 triệu xe / hơn 100 triệu dân (Vụ Thanh toán NHNN, Vietnambiz 24/12/2026) = khoảng 3 xe trên 4 người; 3.000/80 = 37,5 lần.
# Giả định: chú Bảy để ra 300 nghìn mỗi ngày chạy; xe mới 30 triệu; các nhân vật là minh hoạ.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261225_0103'
KEY = 'CH3012KT'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
XE = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
XE2 = 'File:Lascar Ho Chi Minh City - The capital of motorbikes (4607953274).jpg'
SG = 'File:Saigon at Blue Hour.jpg'
SG2 = 'File:Ho Chi Minh City skyline at night 12-10-2024 1.jpg'
TD = 'File:Thu Duc skyline at night 07-11-2024.jpg'
BK = 'File:Bangkok_-_City_skyline_at_sunset.JPG'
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

BAY = 'bohung'; THAM = 'linh'; TU = 'cuong'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('XE ĐỜI 2008 CỦA CHÚ BẢY', 'SẮP PHẢI ĐI ĐO KHÍ THẢI'), cols=CC, noti=dict(gio='20:40', ngay='Thứ Sáu 25/12', items=[
        ('Tin nhắn', 'Nhóm xe ôm đầu hẻm', 'Có thông tư mới về giá kiểm định khí thải xe máy rồi nghe!', V_),
        ('Tin nhắn', 'Nhóm xe ôm đầu hẻm', 'Xe đời cũ chắc bỏ hết. Ai còn tiền thì mua xe mới đi', R_)]),
      say=("Xe máy nhà anh chị đời nào, và lần đi đo khí thải sắp tới sẽ tốn bao nhiêu tiền? "
           "Tối thứ Sáu, chú Bảy, sáu mươi mốt tuổi, chạy xe ôm ở Thành phố Hồ Chí Minh, đọc tin trong nhóm xe ôm mà lạnh người. "
           "Chiếc xe nuôi cả nhà của chú, ai cũng gọi là xe đời năm hai nghìn không trăm lẻ tám.")),
 dict(k='bignum', short=True, anh=XE, cap=('CHÚ BẢY ĐỊNH RÚT SỔ', 'MUA XE MỚI 30 TRIỆU'), cols=CR,
      value=30000000, fmt='{:,.0f}', unit=' ĐỒNG?', top='KHOẢN CHÚ BẢY ĐỊNH RÚT TIẾT KIỆM (VÍ DỤ)', sub='Trong khi tiền sửa máy có thể chỉ bằng một phần nhỏ', col=V_,
      say=("Chú tính sáng mai rút sổ tiết kiệm ba mươi triệu đồng, mua xe mới cho chắc. "
           "Nhưng lần đo đầu tiên có thể là không đồng, nếu đề xuất của thành phố được thông qua. Và đo trượt, tiền sửa máy có thể tới ba triệu. "
           "Cuối phim có phép thử năm phút cho xe nhà mình.")),
 D3('pk', (BAY, 'dienthoai', 'worried'), (THAM, 'noi', 'smile'), 'TỐI THỨ SÁU 25/12 · NHÀ CHÚ BẢY', ('"BA ƠI, XE BA CHẠY ÊM RU', 'CÓ THẤY KHÓI ĐÂU MÀ LO"'),
    ("Con gái chú, tên Thắm, cười: xe ba chạy êm ru, có thấy khói đâu mà lo. "
     "Chú không cười. Chú lật tờ lịch mới, khoanh đỏ một ngày: mùng một tháng Bảy.")),
 dict(k='checklist', anh=SG, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Hai con số năm trên giấy xe', V_), ('2. Câu Thắm nói về ống xả', V_), ('3. Vòng đỏ trên tờ lịch mới', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, hai con số năm khác nhau trên giấy tờ xe của chú Bảy. "
           "Hai, câu Thắm nói về ống xả. Ba, vòng đỏ trên tờ lịch mới.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Ai phải đi đo trước?', cap=('BẮT ĐẦU TỪ 1/7/2027', 'HÀ NỘI VÀ TP.HCM ĐI TRƯỚC'), cols=CC, moc=True, giay=dict(
        tieu_de='LỘ TRÌNH KIỂM ĐỊNH KHÍ THẢI XE MÁY', so='Quyết định 13/2026/QĐ-TTg ngày 2/4/2026', dau='ĐANG HIỆU LỰC', dieu=[
        ('Hà Nội, TP.HCM', 'TỪ 1/7/2027'), ('Thành phố trực thuộc trung ương khác', 'TỪ 1/7/2028'), ('Các tỉnh còn lại', 'TỪ 1/7/2030')]),
      say=("Kiểm định khí thải là đưa xe tới trạm, máy cắm vào ống xả, đo xem khí thải có vượt mức cho phép hay chưa. "
           "Theo quyết định của Thủ tướng, Hà Nội và Thành phố Hồ Chí Minh đi trước, từ mùng một tháng Bảy năm hai nghìn không trăm hai mươi bảy. "
           "Các thành phố trực thuộc trung ương khác sau đó một năm. Các tỉnh còn lại từ giữa năm hai nghìn không trăm ba mươi.")),
 dict(k='text', anh=XE2, cap=('CẢ NƯỚC KHOẢNG', '74,3 TRIỆU XE MÁY'), cols=CC,
      say=("Cả nước đang có khoảng bảy mươi tư triệu xe máy, tính ra bốn người dân thì gần ba chiếc xe.")),
 dict(k='giay', cap=('XE TRÊN 12 NĂM', 'MỖI NĂM ĐO MỘT LẦN'), cols=CC, moc=True, giay=dict(
        tieu_de='BAO LÂU ĐO MỘT LẦN?', so='Phụ lục V Thông tư 30/2026/TT-BXD · hiệu lực 1/7/2026', dau='ĐANG HIỆU LỰC', dieu=[
        ('Xe đến 5 năm tuổi (trừ xe đã độ)', 'CHƯA PHẢI MANG XE TỚI'), ('Trên 5 đến 12 năm', '24 THÁNG MỘT LẦN'), ('Trên 12 năm', '12 THÁNG MỘT LẦN')]),
      say=("Xe đến năm tuổi chưa phải mang tới trạm, trừ xe đã độ máy, độ ống xả. Trên năm tuổi tới mười hai tuổi, hai năm đo một lần. "
           "Trên mười hai tuổi thì năm nào cũng phải đo. Xe chú Bảy tính kiểu nào cũng trên mười hai tuổi, nằm ở nhóm cuối cùng này. "
           "Điều này nghĩa là gì với túi tiền? Xe càng già, tiền đo càng lặp lại nhiều lần.")),
 D3('cf', (TU, 'noi', 'worried'), (BAY, 'noi', 'worried'), 'SÁNG THỨ BẢY 26/12 · CÀ PHÊ ĐẦU HẺM', ('"GIẤY XE ANH GHI NĂM NÀO?"', '"HAI TỜ, HAI NĂM"'),
    ("Sáng thứ Bảy, chú Bảy trải giấy tờ xe lên bàn cà phê vỉa hè cho anh Tư, thợ sửa xe đầu hẻm, coi giúp. "
     "Lạ một chỗ: phiếu xuất xưởng ghi năm hai nghìn không trăm lẻ tám, còn giấy đăng ký lần đầu ghi năm hai nghìn không trăm mười. "
     "Anh Tư gãi đầu: để hỏi lại đã.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Phí mỗi lần đo là bao nhiêu?', cap=('THÔNG TƯ 90/2026/TT-BXD', 'KHÔNG GHI MỨC TIỀN NÀO'), cols=CR, moc=True, giay=dict(
        tieu_de='THÔNG TƯ VỀ GIÁ KIỂM ĐỊNH KHÍ THẢI XE MÁY', so='Bộ Xây dựng ký 18/12/2026 · Cổng văn bản Chính phủ', dau='HIỆU LỰC 5/2/2027', dieu=[
        ('Ai đặt giá', 'TRẠM ĐĂNG KIỂM'), ('Giới hạn', 'KHÔNG VƯỢT GIÁ TỐI ĐA'), ('Giá tối đa là bao nhiêu', 'CHƯA CÓ TRONG THÔNG TƯ')]),
      say=("Giờ tới câu ai cũng hỏi: phí bao nhiêu? Bộ Xây dựng vừa ký thông tư ngày mười tám tháng Mười Hai, và em đã đọc hết ba trang. "
           "Trong đó chưa có con số tiền nào. Thông tư chỉ đặt luật chơi: trạm tự đặt giá, nhưng cấm vượt giá trần, tức mức cao nhất Bộ cho phép. "
           "Giá trần sẽ nằm ở một văn bản khác, tới nay em chưa thấy ban hành.")),
 dict(k='text', anh=SG2, cap=('AI BÁO GIÁ CHẮC NỊCH LÚC NÀY', 'LÀ BÁO SỚM HƠN BỘ'), cols=CR,
      say=("Nên nếu ai gửi anh chị bảng giá đo khí thải xe máy ngay lúc này, xin hỏi lại: lấy từ văn bản nào?")),
 dict(k='giay', cap=('BẢN DỰ THẢO THÁNG 9', 'KHÁC BẢN ĐÃ KÝ THÁNG 12'), cols=CC, moc=True, giay=dict(
        tieu_de='ĐỀ XUẤT CŨ VÀ BẢN ĐÃ BAN HÀNH', so='VOV 3/9/2026 · Thông tư 90/2026/TT-BXD', dau='ĐỐI CHIẾU', dieu=[
        ('Dự thảo tháng 9/2026', 'GIÁ CHƯA GỒM THUẾ VAT'), ('Bản ký 18/12/2026', 'GIÁ ĐÃ GỒM THUẾ VAT'), ('Lệ phí cấp giấy (nếu có)', 'VẪN TÍNH RIÊNG')]),
      say=("Còn một chỗ dễ nhầm giữa tin cũ và tin mới. Bản lấy ý kiến hồi tháng Chín nói giá chưa gồm thuế giá trị gia tăng. "
           "Bản đã ký thì giá trạm báo phải gồm luôn thuế ấy. Riêng lệ phí cấp giấy chứng nhận, nếu có, vẫn tính riêng.")),
 dict(k='giay', cap=('MÁY ĐÃ ĐO LÀ TRẢ ĐỦ TIỀN', 'DÙ XE KHÔNG ĐẠT'), cols=CR, moc=True, giay=dict(
        tieu_de='BA TÌNH HUỐNG TRẢ TIỀN', so='Điều 3 Thông tư 90/2026/TT-BXD · hiệu lực 5/2/2027', dau='ĐÃ KÝ', dieu=[
        ('Đã đo bằng máy', 'TRẢ 100% GIÁ'), ('Hỏng do lỗi của trạm', 'KHÔNG PHẢI TRẢ LẦN ĐÓ'), ('Đo ngoài giờ, ngày nghỉ', 'THÊM TIỀN CÔNG')]),
      say=("Đây mới là dòng đụng tới túi tiền: máy đã đo thì chủ xe trả đủ một trăm phần trăm giá, đạt hay trượt cũng vậy. "
           "Trượt, sửa, quay lại đo, là thêm một lần tiền. Chỉ khi lỗi do trạm, anh chị mới khỏi trả lần đó. "
           "Muốn đo ngoài giờ hay ngày nghỉ thì trả thêm tiền công, và trạm phải báo trước.")),
 dict(k='noti', cap=('LẦN ĐẦU CÓ THỂ 0 ĐỒNG', 'NHƯNG CÒN LÀ DỰ THẢO'), cols=CC, moc=True, noti=dict(gio='14:24', ngay='Thứ Ba 22/12', items=[
        ('Tin tức', 'Tóm tắt theo Tuổi Trẻ · 22/12/2026', 'TP.HCM đề xuất hỗ trợ 100% phí kiểm định khí thải lần đầu cho xe máy cá nhân, đến trước 1/7/2028', G_),
        ('Ghi chú', 'Em đối chiếu', 'Đây là dự thảo nghị quyết, chưa được thông qua', V_)]),
      say=("Tin vui: quyết định của Thủ tướng giao các địa phương tìm nguồn tiền để miễn phí lần đầu. "
           "Thành phố Hồ Chí Minh đang đề xuất trả thay toàn bộ phí lần đầu cho xe máy cá nhân, trừ Côn Đảo có chính sách riêng. "
           "Nhưng đó còn là dự thảo, chưa phải tiền chắc trong túi.")),
 D3('nh', (BAY, 'noi', 'worried'), (THAM, 'noi', 'worried'), 'SÁNG THỨ BẢY 26/12 · QUẦY GIAO DỊCH', ('"RÚT BA CHỤC TRIỆU', 'MUA XE CHO CHẮC"'),
    ("Mười giờ, chú Bảy đã đứng ở quầy giao dịch, tay cầm sổ tiết kiệm ba mươi triệu đồng. "
     "Rút trước hạn, chú mất gần hết phần lãi, vì tiền chỉ còn được tính theo lãi không kỳ hạn, tức mức lãi rất thấp cho tiền rút lúc nào cũng được."), nv=True),
 D3('nh', (THAM, 'dienthoai', 'worried'), (BAY, 'noi', 'worried'), 'SÁNG THỨ BẢY 26/12 · QUẦY GIAO DỊCH', ('"KHOAN BA', 'ĐỂ CON HỎI LẠI ĐÃ"'),
    ("Thắm giữ tay ba lại: khoan ba, để con hỏi lại đã. Sổ còn đó, chiều thứ Hai quay lại cũng kịp."), nguoc=True, nv=True),
 dict(k='giay', cap=('LÀM LẠI MÁY XE PHỔ THÔNG', 'KHOẢNG 1,5 ĐẾN 3 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='KHÔNG ĐẠT THÌ SỬA HẾT BAO NHIÊU?', so='Báo Đại Đoàn Kết 11/12/2026 · mức tham khảo', dau='ƯỚC TÍNH', dieu=[
        ('Máy mòn, phải thay piston, xéc-măng', '1,5 ĐẾN 3 TRIỆU'), ('Vệ sinh, thay bugi, lọc gió', 'THẤP HƠN ĐÁNG KỂ'), ('Sửa xong', 'ĐO LẠI LẦN HAI')]),
      say=("Vậy đo trượt thì sửa hết bao nhiêu? Báo Đại Đoàn Kết đưa mức tham khảo: máy đã mòn, phải thay pít tông và vòng xéc măng, khoảng một triệu rưỡi tới ba triệu đồng. "
           "Pít tông là cục chạy lên xuống trong máy, xéc măng là vòng giữ cho nó kín hơi. Còn vệ sinh, thay bu gi, lọc gió thì thấp hơn đáng kể.")),
 dict(k='bars', anh=TD, cap=('SỬA MÁY: 5 ĐẾN 10 NGÀY CHẠY', 'XE MỚI: 100 NGÀY CHẠY'), cols=CC, moc=True,
      top='TRIỆU ĐỒNG · QUY RA NGÀY CHẠY LÀ EM TÍNH, GIẢ ĐỊNH ĐỂ RA 300 NGHÌN/NGÀY',
      bars=[('Sửa máy, thấp', 1.5, G_, '1,5 TRIỆU'), ('Sửa máy, cao', 3, V_, '3 TRIỆU'), ('Xe mới (ví dụ)', 30, R_, '30 TRIỆU')],
      say=("Giả sử mỗi ngày chạy chú Bảy để ra ba trăm nghìn đồng. Sửa máy nặng nhất là mười ngày chạy. "
           "Mua xe mới ba mươi triệu là một trăm ngày chạy.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Nước người ta đo từ lâu', cap=('ĐÀI LOAN: PHÍ 80 ĐÀI TỆ', 'NHÀ NƯỚC TRẢ THAY CHỦ XE'), cols=CC, moc=True, giay=dict(
        tieu_de='ĐÀI LOAN ĐO KHÍ THẢI XE MÁY THẾ NÀO?', so='TVBS 18/3/2025 · UDN 30/6/2026', dau='NƯỚC KHÁC', dieu=[
        ('Xe đủ 5 năm tuổi', 'ĐO MỖI NĂM MỘT LẦN'), ('Phí 80 Đài tệ mỗi lần', 'CƠ QUAN MÔI TRƯỜNG TRẢ'), ('Quá hạn hơn 6 tháng', 'PHẠT 3.000 ĐÀI TỆ')]),
      say=("Ở Đài Loan, xe máy đủ năm tuổi là phải đo hằng năm. "
           "Phí tám mươi Đài tệ một lần, nhưng cơ quan môi trường trả, chủ xe khỏi trả. "
           "Đổi lại, quên đo quá sáu tháng là phạt ba nghìn Đài tệ, gấp gần bốn mươi lần tiền phí.")),
 dict(k='text', anh=BK, cap=('THÁI LAN: XE TỪ 5 NĂM TUỔI', '60 BAHT, TRẠM TƯ 100–150 BAHT'), cols=CC,
      say=("Còn Thái Lan, xe máy từ năm tuổi trở lên phải kiểm tra khi đóng thuế xe hằng năm. "
           "Làm ở cơ quan vận tải khoảng sáu mươi baht, làm ở trạm tư thì từ một trăm tới một trăm năm mươi baht. "
           "Khoản ấy là kiểm tra chung cả chiếc xe.")),
 dict(k='checklist', anh=SG, cap=('TA SO VỚI ĐÀI LOAN', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: xe trên 5 năm phải đo', V_), ('Giống: đo ở trạm được cấp phép', V_), ('Khác: họ đo hằng năm từ năm 5', G_), ('Khác: ta chưa có giá trần', G_)],
      say=("Hai điểm giống: xe qua mốc năm tuổi mới phải đo, và chỉ đo ở trạm được cấp phép. "
           "Hai điểm khác: bên đó xe nào qua mốc cũng đo hằng năm, còn ta, xe tới mười hai tuổi thì hai năm một lần. "
           "Và họ đã có giá rõ ràng, còn ta đang chờ giá trần.")),
 D3('cf', (BAY, 'noi', 'worried'), (THAM, 'dienthoai', 'worried'), 'CHIỀU CHỦ NHẬT 27/12 · CÀ PHÊ ĐẦU HẺM', ('BA CÂU HỎI', 'TRÊN MỘT TỜ GIẤY NHỎ'),
    ("Chiều Chủ nhật, hai cha con ngồi quán đầu hẻm, Thắm ghi ba câu hỏi lên tờ giấy. "
     "Giấy tờ ghi hai năm, lấy năm nào? Xe chạy êm vậy, đi đo có đạt chưa? Và quá ngày khoanh đỏ mà chưa đo, có bị phạt liền?"), nguoc=True),
 # ---- Chương 4
 D3('vp', HUY, (BAY, 'noi', 'worried'), 'CHIỀU THỨ HAI 28/12 · VĂN PHÒNG', ('"XE TÔI ĐỜI 2008', 'CÓ PHẢI BỎ KHÔNG CHÚ EM?"'),
    ("Chiều thứ Hai, hai cha con ghé văn phòng em. Chú Bảy hỏi thẳng: xe đời cũ vầy, có phải bỏ đi mua xe mới? "
     "Em mời chú đặt ba câu hỏi cạnh ba chi tiết, theo đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (BAY, 'noi', 'worried'), 'CHI TIẾT 1 · HAI CON SỐ NĂM', ('CHI TIẾT 1: LẤY NĂM SẢN XUẤT', '2008 ĐẾN 2016 LÀ MỨC 2'),
    ("Chi tiết một, hai con số năm. Quy định tính theo năm sản xuất hoặc nhập khẩu, còn năm đăng ký không dùng để xếp mức. "
     "Khí thải chia bốn mức, số càng lớn càng khắt khe. Xe mô tô làm trước năm hai nghìn không trăm lẻ tám ở mức một. "
     "Từ năm đó tới hết năm hai nghìn không trăm mười sáu là mức hai. Xe chú vừa đúng năm đầu của mức hai."), nguoc=True),
 dict(k='giay', cap=('TỪ 1/1/2028, HÀ NỘI, TP.HCM', 'XE NÀO CŨNG TỪ MỨC 2'), cols=CC, moc=True, giay=dict(
        tieu_de='XE MÔ TÔ CỦA MÌNH Ở MỨC NÀO?', so='Điều 4 Quyết định 13/2026/QĐ-TTg', dau='ĐANG HIỆU LỰC', dieu=[
        ('Sản xuất trước 2008', 'MỨC 1'), ('Từ 2008 đến hết 2016', 'MỨC 2'), ('Từ 2017 đến 30/6/2026', 'MỨC 3'), ('Hà Nội, TP.HCM từ 1/1/2028', 'TỪ MỨC 2 TRỞ LÊN')]),
      say=("Vì sao một năm chênh lại đáng tiền? Vì từ đầu năm hai nghìn không trăm hai mươi tám, xe chạy ở Hà Nội và Thành phố Hồ Chí Minh phải đạt từ mức hai. "
           "Xe chú vốn đã theo mức hai, nên lúc đó không bị nâng chuẩn.")),
 D3('vp', HUY, (THAM, 'noi', 'worried'), 'CHI TIẾT 2 · CÂU NÓI VỀ ỐNG XẢ', ('CHI TIẾT 2: MÁY ĐO 2 KHÍ', 'KHÔNG MÀU, MẮT KHÔNG THẤY'),
    ("Chi tiết hai, câu Thắm nói: có thấy khói đâu. Máy không nhìn khói. Máy đo hai thứ khí, khí CO, và xăng cháy chưa hết, gọi là HC. "
     "Cả hai đều không màu. Theo Chủ tịch Hội Ô tô và Thiết bị động lực Thành phố, xe chạy êm vẫn có thể trượt, chỉ vì lọc gió bẩn. "
     "Ông khuyên tới tiệm có máy đo thử trước, hư đâu sửa đó."), nguoc=True),
 dict(k='text', anh=XE, cap=('XE 4 KỲ MỨC 2: HC TỐI ĐA', '1.200 PPM, BẰNG 0,12%'), cols=CC, moc=True,
      say=("Với loại máy phổ biến trên xe số, xe ga bây giờ, mức hai chỉ cho xăng cháy sót chưa tới không phẩy hai phần trăm lượng khí xả, mắt thường chịu thua. "
           "Đo thử trước khi vào trạm, chú tránh được cảnh trả đủ tiền cho một lần trượt.")),
 D3('vp', HUY, (BAY, 'noi', 'worried'), 'CHI TIẾT 3 · VÒNG ĐỎ TRÊN TỜ LỊCH', ('CHI TIẾT 3: CÓ 18 THÁNG', 'PHẠT TỪ 1/1/2029'),
    ("Chi tiết ba, vòng đỏ ngày mùng một tháng Bảy. Đó là ngày bắt đầu đo, chưa phải ngày bắt đầu phạt. "
     "Quyết định cho mười tám tháng để chủ xe đi kiểm định, sau đó mới tổ chức xử lý vi phạm. "
     "Phương án của Thành phố Hồ Chí Minh ghi rõ: xử phạt từ mùng một tháng Một năm hai nghìn không trăm hai mươi chín. "
     "Mức phạt cụ thể bao nhiêu, em chưa thấy văn bản nêu rõ, nên em không đoán."), nguoc=True),
 D3('vp', HUY, (BAY, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA CHÚ BẢY', ('KHÔNG PHẢI BỎ XE', 'ĐO ĐẠT LÀ CHẠY TIẾP'),
    ("Vậy em trả lời thẳng chú. Quyết định này không có dòng nào bắt bỏ xe vì xe cũ. Đo đạt là chạy tiếp, trượt thì sửa rồi đo lại. "
     "Nhưng đừng đợi tới hạn cuối. Từ đầu năm hai nghìn không trăm hai mươi tám, xe đã phải đạt mức hai, "
     "và lần đo đầu có thể được trả thay nếu thành phố thông qua.")),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường cho chú Bảy', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO CHIẾC XE ĐỜI CŨ'), cols=CC, moc=True,
      cards=[('GIỮ XE, BẢO DƯỠNG', 'Lọc gió, bugi, bình xăng con', 'Rồi đo thử trước'), ('SỬA MÁY NẾU ĐÃ MÒN', 'Khoảng 1,5 đến 3 triệu', 'Hỏi giá 2 tiệm'), ('ĐỔI SANG XE ĐIỆN', 'Dự thảo hỗ trợ 5 triệu', 'Đợi nghị quyết chính thức')],
      say=("Em không chọn thay chú. Một, giữ xe, vệ sinh lọc gió, bu gi, bình xăng con, rồi đo thử. "
           "Hai, máy đã mòn thì sửa, nhớ hỏi giá hai tiệm. "
           "Ba, đổi sang xe điện. Dự thảo của thành phố nói hỗ trợ năm triệu đồng cho người chạy xe ôm, giao hàng qua ứng dụng nếu đổi trước năm hai nghìn không trăm ba mươi. "
           "Chú chạy xe ôm đầu hẻm, phải chờ nghị quyết xem có tên mình.")),
 dict(k='call', cap=('"SỔ TIẾT KIỆM', 'BA ĐỂ YÊN ĐÓ"'), cols=CC, moc=True, call=dict(ten='Ba', phu='Đang gọi', mau=G_, loi=[
        'Sổ tiết kiệm ba để yên đó', 'Mai ba ghé tiệm anh Tư', 'Làm lọc gió, bugi trước']),
      say=("Tối thứ Hai, chú gọi cho Thắm: sổ tiết kiệm để yên đó. Mai chú ghé tiệm anh Tư làm lọc gió, bu gi trước, còn đo thử thì đợi có chỗ đo.")),
 dict(k='checklist', ch='Phép thử cho xe nhà mình', anh=PHO, cap=('PHÉP THỬ 5 PHÚT', 'XE NHÀ MÌNH SẢN XUẤT NĂM NÀO?'), cols=CC, moc=True,
      items=[('A. Chưa quá 5 năm tuổi', G_), ('B. Trên 5 đến 12 năm tuổi', V_), ('C. Trên 12 năm tuổi', R_)],
      say=("Phép thử cho nhà mình: lấy giấy tờ xe, tìm đúng năm sản xuất, đếm tuổi xe. "
           "A, chưa quá năm tuổi: chưa phải mang xe đi đo, trừ xe đã độ máy, độ ống xả. B, trên năm tuổi tới mười hai tuổi: hai năm một lần. "
           "C, trên mười hai tuổi: năm nào cũng đo, nên bảo dưỡng từ bây giờ. "
           "Nhà ở Hà Nội, Thành phố Hồ Chí Minh thì tính từ giữa năm tới.")),
 dict(k='checklist', anh=SG2, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC NGÀY 1/7/2027'), cols=CC, moc=True,
      items=[('Giá tối đa của Bộ Xây dựng', V_), ('Nghị quyết hỗ trợ của TP.HCM', V_), ('Danh sách trạm gần nhà', V_)],
      say=("Ba điều nên theo dõi. Một, văn bản giá trần của Bộ Xây dựng. Hai, nghị quyết hỗ trợ phí lần đầu của thành phố. "
           "Ba, danh sách trạm gần nhà; Thành phố Hồ Chí Minh đặt mục tiêu khoảng một trăm điểm đo trước tháng Bảy.")),
 D3('pk', (BAY, 'noi', 'relief'), (THAM, 'noi', 'smile'), 'KẾT · TỐI THỨ BA 29/12 · NHÀ CHÚ BẢY', ('TỜ LỊCH MỚI', 'CÓ THÊM MỘT DÒNG CHỮ'),
    ("Tối thứ Ba, chú Bảy viết thêm một dòng cạnh vòng đỏ: làm lọc gió xong, chờ giá."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'XE NHÀ ANH CHỊ BAO NHIÊU TUỔI'), cols=CC,
      say=("Xe máy nhà anh chị đang ở nhóm nào? A, chưa quá năm tuổi. B, trên năm tuổi tới mười hai tuổi. Hay C, trên mười hai tuổi? "
           "Nếu là C, anh chị sẽ sửa xe cũ hay đổi xe mới?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Kiểm Định Khí Thải Xe Máy: Đo 0 Đồng, Sửa Tới 3 Triệu?'
MT = ("Kiểm định khí thải xe máy bắt đầu từ 1/7/2027 ở Hà Nội và TP.HCM. Phí mỗi lần bao nhiêu, ai phải đi trước, không đạt thì sửa hết bao nhiêu tiền? "
      "Bộ Xây dựng vừa ban hành Thông tư 90/2026/TT-BXD về giá dịch vụ kiểm định khí thải (ký 18/12/2026, hiệu lực 5/2/2027): thông tư quy định cách quản lý giá, chưa ghi mức tiền. "
      "Chú Bảy, 61 tuổi, chạy xe ôm ở TP.HCM bằng chiếc xe đời 2008, định rút sổ tiết kiệm mua xe mới. Ba chi tiết và một phép thử 5 phút cho xe nhà mình. "
      "Thu nhập, sổ tiết kiệm, giá xe mới của chú Bảy là ví dụ giả định để minh hoạ cách tính.\n\n"
      "Nguồn số liệu:\n"
      "• Cổng văn bản Chính phủ: Thông tư 90/2026/TT-BXD (18/12/2026); Quyết định 13/2026/QĐ-TTg (2/4/2026) – lộ trình áp dụng quy chuẩn khí thải xe mô tô, xe gắn máy\n"
      "• VOV 3/9/2026: nội dung dự thảo thông tư về giá\n"
      "• Đại biểu Nhân dân 1/12/2026; Tiền Phong 1/12/2026: Quyết định 7949/QĐ-UBND của TP.HCM về hệ thống cơ sở kiểm định khí thải\n"
      "• Tuổi Trẻ 2/12/2026 (ý kiến Sở Xây dựng TP.HCM và chuyên gia); Tuổi Trẻ 22/12/2026, VnExpress 22/12/2026: dự thảo nghị quyết của TP.HCM về hỗ trợ phí và chuyển đổi xe\n"
      "• Đại Đoàn Kết 11/12/2026: chi phí sửa chữa tham khảo\n"
      "• SGGP 7/4/2026: giới hạn khí thải theo Thông tư 92/2025/TT-BNNMT\n"
      "• Phụ lục V Thông tư 30/2026/TT-BXD (hiệu lực 1/7/2026): chu kỳ kiểm định theo tuổi xe; 24HMoney 16/4/2026: số xe máy cả nước\n"
      "• Đài Loan: TVBS 18/3/2025, UDN 30/6/2026. Thái Lan: Autospinn 18/12/2025\n"
      "• Em tự tính: tiền sửa, tiền mua xe chia cho 300.000 đồng để ra mỗi ngày chạy (giả định)\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-30', gio_goi_y='12:00', gio='12:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='TRƯỚC 30/12 kiểm lại: Bộ Xây dựng đã ban hành GIÁ TỐI ĐA kiểm định khí thải xe máy chưa; HĐND TP.HCM đã thông qua nghị quyết hỗ trợ phí lần đầu chưa – nếu có thì phải sửa cảnh giá.',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['kiểm định khí thải xe máy', 'phí kiểm định khí thải xe máy', 'kiểm định khí thải xe máy 2027', 'Thông tư 90/2026/TT-BXD', 'Quyết định 13/2026/QĐ-TTg', 'xe máy cũ', 'khí thải xe máy TP.HCM', 'khí thải xe máy Hà Nội', 'xe máy không đạt khí thải', 'chứng khoán Huy Nguyễn'],
    bia_hook=['LẦN ĐẦU 0Đ?', 'TRƯỢT: 3TR?'], badge='KHÍ THẢI XE MÁY 2027', bia_anh=HCM,
    bia_hook_b=['XE MÁY CŨ', 'PHẢI BỎ???'], badge_b='TỪ 1/7/2027',
    bia_hook_c=['74 TRIỆU XE', 'AI ĐO TRƯỚC?'], badge_c='THÔNG TƯ 90/2026',
    reel_hook='XE MÁY CŨ SẮP PHẢI ĐO KHÍ THẢI|TỐN BAO NHIÊU TIỀN???',
    fb_post=("Từ 1/7/2027, Hà Nội và TP.HCM bắt đầu kiểm định khí thải xe máy. Bộ Xây dựng vừa ký thông tư về giá dịch vụ này.\n"
             "👉 Mỗi lần đo tốn bao nhiêu, xe nào phải đi trước?\n👉 Đo không đạt thì sửa hết bao nhiêu, có phải bỏ xe cũ?\n"
             "Chuyện chú Bảy xe ôm và một phép thử 5 phút cho xe nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: KIỂM ĐỊNH KHÍ THẢI XE MÁY (NV1 25/12/2026). %d cảnh 3D.\n" % n3 +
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
