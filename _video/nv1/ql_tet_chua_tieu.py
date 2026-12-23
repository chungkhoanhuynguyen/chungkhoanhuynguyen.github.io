# -*- coding: utf-8 -*-
# NV1 24/12/2026 – VIDEO DÀI kênh chính "Tết 2027: Sẵn Sàng Chi Chỉ 41/100, Có Tiền Sao Chưa Tiêu?" (KEY CH2912TE, lô 20261224_0102, đăng thứ Ba 29/12/2026 10:00)
# Đề: TẾT 2027 – NGƯỜI VIỆT CÓ TIỀN MÀ CHƯA DÁM TIÊU? Góc túi tiền: khảo sát tâm lý + tiền gửi dân cư + CPI + bán lẻ. Không lặp số CH1812TT (thưởng Tết), CH2212TH (thịt heo), CH2312VT (vé Tết).
# KIỂM NGÀY: mùng 1 Tết Đinh Mùi = thứ Bảy 6/2/2027 (VTC News 26/11/2026, đã dùng ở CH2312VT; python datetime: Saturday). 18/12/2026 thứ Sáu -> 6/2/2027 còn 50 ngày (hơn bảy tuần).
# Nguồn (đã mở trang gốc 24/12/2026):
#  - VietnamFinance 19/12/2026 09:15 "Mùa Tết 2027: Người tiêu dùng có tiền nhưng chưa sẵn sàng chi tiêu" (phân tích của Giám đốc Khối Kinh doanh Numerator Việt Nam):
#    "mức độ sẵn sàng chi tiêu của người Việt chỉ đạt 41/100 điểm"; "mức độ tự tin về khả năng tìm được việc làm chỉ đạt 37/100 điểm";
#    gần 30 triệu hộ gia đình; thu nhập bình quân hộ hơn 20 triệu đồng/tháng; "Dữ liệu từ Numerator Việt Nam: khi thu nhập tăng, 56% người được hỏi ưu tiên gửi tiết kiệm";
#    người tiêu dùng thận trọng khi đánh giá tình hình tài chính hiện tại của gia đình. Bài KHÔNG nêu thời gian khảo sát, cỡ mẫu.
#  - VnBusiness 14/12/2026 "Sức mua Tết 2027 phân hóa...": cùng 41/100, 37/100 (khảo sát bà Nga dẫn lại); 71% có thói quen so sánh giá; khá lạc quan về kinh tế 12 tháng tới nhưng thận trọng với tài chính gia đình hiện tại.
#  - VnBusiness 11/12/2026 (số NHNN): tiền gửi dân cư cuối 9/2026 đạt 11,612 triệu tỷ đồng, tăng 12,35% so với cuối năm 2025; quý III tăng khoảng 543.000 tỷ;
#    tiền trên tài khoản thanh toán cá nhân quý III giảm 44.058 tỷ, tương đương 3,6% so với quý trước; số dư bình quân khoảng 4,4 triệu/tài khoản.
#  - Báo Pháp luật VN (Doanh nhân) 12/12/2026 (NHNN): riêng tháng 9 tiền gửi dân cư tăng gần 178.000 tỷ (1,56%); quý III tăng khoảng 543.400 tỷ.
#  - Thị trường Tài chính Tiền tệ 3/12/2026 (Cục Thống kê): CPI bình quân 11 tháng 2026 tăng 4,44% so cùng kỳ; CPI 11/2026 tăng 3,14% so cùng kỳ; lạm phát cơ bản bình quân 11 tháng 4,19%.
#  - Thời báo Tài chính VN 3/12/2026 (Cục Thống kê): tổng mức bán lẻ hàng hóa và doanh thu dịch vụ tiêu dùng 11 tháng 2026 ước 7.343 nghìn tỷ đồng, tăng 13,9%.
#  - Thương hiệu & Công luận 6/12/2026 (Cục Thống kê): loại trừ yếu tố giá tăng 8,4% (cùng kỳ năm trước 6,8%); lưu trú, ăn uống 11 tháng +17,3%; du lịch lữ hành +18,5%; tháng 11 lưu trú ăn uống +21,2% so cùng kỳ.
#  - Lần trước (Trung Quốc 2022): Báo Pháp luật VN 9/2/2023 (PBOC): tiền gửi hộ gia đình năm 2022 tăng thêm 17,84 nghìn tỷ NDT (khoảng 2.600 tỷ USD);
#    People's Daily/Xinhua 8–9/3/2023: Phó Thống đốc PBOC: khẩu vị rủi ro của người dân giảm, dịch COVID-19 tác động tới tiêu dùng;
#    gov.cn 11/1/2023 (nguồn website PBOC): 'trong đó tiền gửi hộ gia đình tăng 17,84 nghìn tỷ NDT' – công bố 11/1/2023, Tết Quý Mão 22/1/2023 (11 ngày sau).
#    Cục Thống kê Trung Quốc 18/1/2023: tổng mức bán lẻ 2022 giảm 0,2%; 13/1/2023: CPI 2022 tăng 2,0%.
# Sửa theo người chấm 24/12: bỏ cảnh quy đổi 18 triệu/hộ (số 30 triệu hộ không ghi năm); bìa A đổi; 41/100 ghi rõ khảo sát do Numerator dẫn, không nêu thời điểm.
# Em tự tính:
#   Nhà anh Phong (giả định): thu nhập 2 vợ chồng 34 tr/tháng, chi tiêu 16 tr/tháng; sổ tiết kiệm 90 tr (đã gồm 20 tr vừa chuyển 18/12) + thưởng cuối năm 30 tr = 120 tr.
#   Chị Ngân muốn Tết 30 tr -> còn 90 tr = 90/16 = 5,6 tháng; anh Phong muốn 12 tr -> còn 108 tr = 6,75 tháng; chia ba phong bì: Tết 20 + dự phòng 90 (5,6 tháng) + học phí kỳ hai 10 = 120.
#   Mốc A/B/C (6 tháng, 3 tháng) là mốc tự đặt, không trùng số đã tính.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261224_0102'
KEY = 'CH2912TE'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
SG1 = 'File:Saigon at Blue Hour.jpg'
SG2 = 'File:Ho Chi Minh City skyline at night 12-10-2024 1.jpg'
QUAN = 'File:Saigon Street Corner Dining (at noon).jpg'
AN = 'File:Vietnam 08 - 159 - street food (3187324296).jpg'
CHO = 'File:Saigon market vegetables.JPG'
XE = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
TD = 'File:Thu Duc skyline at night 07-11-2024.jpg'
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

PHONG = 'hung'; NGAN = 'trang'
S = [
 dict(k='noti', ch='Mở đầu', cap=('LƯƠNG VỪA VỀ: GỬI SỔ 20 TRIỆU', 'VỢ GỬI: DANH SÁCH SẮM TẾT'), cols=CR, noti=dict(gio='21:30', ngay='Thứ Sáu 18/12', items=[
        ('Ngân hàng', 'Tiết kiệm trực tuyến', 'Mở tiền gửi có kỳ hạn thành công: 20.000.000 đ', V_),
        ('Tin nhắn', 'Vợ', 'Tết 6/2 rồi anh ơi, danh sách sắm Tết đây', R_)]),
      say=("Tết này nhà anh chị định tiêu bao nhiêu, và để dành bao nhiêu? "
           "Tối thứ Sáu, anh Phong, bốn mươi mốt tuổi, nhân viên văn phòng ở Thành phố Hồ Chí Minh, vừa chuyển hai mươi triệu đồng vào sổ tiết kiệm trực tuyến. "
           "Cùng phút đó, chị Ngân, vợ anh, gửi danh sách sắm Tết.")),
 D3('pk', (PHONG, 'dienthoai', 'worried'), (NGAN, 'noi', 'worried'), 'TỐI THỨ SÁU · CĂN HỘ NHÀ ANH PHONG', ('"TIỀN CÓ MÀ SAO', 'ANH KHÓA HẾT VÀO SỔ?"'),
    ("Chị Ngân hỏi: lương vừa về, Tết còn hơn bảy tuần, sao anh khóa tiền vào sổ trước? "
     "Anh Phong chỉ đáp: cứ để dành cho chắc. Hai đứa nhỏ trong phòng vẫn đang bàn áo mới.")),
 dict(k='bignum', short=True, anh=SG1, cap=('CHỈ SỐ SẴN SÀNG CHI TIÊU: 41/100', 'KHẢO SÁT DO NUMERATOR VN DẪN'), cols=CR,
      value=41, fmt='{:.0f}', unit='/100', top='CHỈ SỐ SẴN SÀNG CHI TIÊU CỦA NGƯỜI VIỆT · KHẢO SÁT DO LÃNH ĐẠO NUMERATOR VIỆT NAM DẪN',
      sub='VietnamFinance 19/12/2026 · bài không nêu thời điểm khảo sát', col=R_,
      say=("Nhà anh Phong không lạ. Theo một khảo sát được lãnh đạo Numerator Việt Nam dẫn trên VietnamFinance ngày mười chín tháng Mười Hai. Bài không nêu thời điểm khảo sát. "
           "Chỉ số sẵn sàng chi tiêu của người Việt chỉ bốn mươi mốt trên một trăm điểm. "
           "Bài không nói bao nhiêu điểm là bình thường, em chỉ đọc nó như dấu hiệu dè dặt. "
           "Nhưng đây là cú lật: đo bằng một cách khác, con số đổi hẳn. Cuối phim có phép thử năm phút cho nhà anh chị.")),
 dict(k='checklist', anh=SG2, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Quán lẩu kín bàn tối thứ Bảy', V_), ('2. Số dư trong ví của anh Phong', V_), ('3. Câu hỏi ở nhóm chat công ty', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, quán lẩu kín bàn tối thứ Bảy. "
           "Hai, số dư trong ví điện thoại của anh Phong. Ba, một câu hỏi trong nhóm chat công ty.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Có tiền, sao chưa dám tiêu?', cap=('HAI VỢ CHỒNG: 34 TRIỆU/THÁNG', 'CHI TIÊU: 16 TRIỆU/THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='SỔ TIỀN NHÀ ANH PHONG (VÍ DỤ GIẢ ĐỊNH)', so='Bốn người · căn hộ thuê ở TP.HCM', dau='SỔ TAY', dieu=[
        ('Thu nhập hai vợ chồng', '34.000.000 Đ/THÁNG'), ('Chi tiêu cả nhà', '16.000.000 Đ/THÁNG')]),
      say=("Em giả định sổ tiền nhà anh Phong thế này. Hai vợ chồng làm được ba mươi tư triệu mỗi tháng, "
           "cả nhà bốn người chi tiêu hết khoảng mười sáu triệu mỗi tháng.")),
 dict(k='giay', cap=('SỔ TIẾT KIỆM 90 TRIỆU', 'THƯỞNG CUỐI NĂM THÊM 30 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='TIỀN NHÀ ANH PHONG TRƯỚC TẾT (GIẢ ĐỊNH)', so='Đã gồm 20 triệu vừa gửi tối 18/12', dau='SỔ TAY', dieu=[
        ('Sổ tiết kiệm', '90.000.000 Đ'), ('Thưởng cuối năm hai vợ chồng', '30.000.000 Đ'), ('Cộng', '120.000.000 Đ')]),
      say=("Trong sổ tiết kiệm có chín mươi triệu, đã gồm khoản vừa gửi. Cuối năm, thưởng của hai vợ chồng thêm ba mươi triệu nữa. "
           "Có tiền thật, nhưng anh Phong vẫn chưa dám tiêu.")),
 dict(k='text', anh=XE, cap=('THU NHẬP BÌNH QUÂN HỘ', 'HƠN 20 TRIỆU · KHÔNG GHI NĂM'), cols=CC,
      say=("Cũng bài báo ấy nêu thu nhập bình quân một hộ gia đình hơn hai mươi triệu đồng mỗi tháng, bài không ghi năm của số này. "
           "Nhà anh Phong cao hơn mức đó, vậy mà vẫn dè dặt.")),
 D3('cf', (PHONG, 'noi', 'worried'), (NGAN, 'noi', 'smile'), 'SÁNG THỨ BẢY · QUÁN CÀ PHÊ ĐẦU HẺM', ('"TẾT NĂM NGOÁI', 'NHÀ HẾT 20 TRIỆU"'),
    ("Sáng thứ Bảy, ở quán cà phê đầu hẻm, chị Ngân mở sổ Tết năm ngoái: hết hai mươi triệu đồng. "
     "Năm nay chị tính ba mươi triệu, vì hai đứa lớn hơn, về quê ngoại ở lâu hơn.")),
 D3('cf', (PHONG, 'noi', 'worried'), (NGAN, 'noi', 'worried'), 'SÁNG THỨ BẢY · QUÁN CÀ PHÊ ĐẦU HẺM', ('"TẾT NÀY CẮT CÒN', '12 TRIỆU THÔI EM"'),
    ("Anh Phong lắc đầu, muốn cắt còn mười hai triệu. Anh không nói lý do, chỉ bảo năm sau chưa biết thế nào."), nguoc=True),
 dict(k='giay', cap=('THEO CHỊ NGÂN: CÒN 90 TRIỆU', 'THEO ANH PHONG: CÒN 108 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='HAI PHƯƠNG ÁN TẾT (EM TÍNH, GIẢ ĐỊNH)', so='Tổng 120 triệu · chi tiêu 16 triệu/tháng', dau='EM TÍNH', dieu=[
        ('Tết 30 triệu, còn 90 triệu', 'ĐỦ KHOẢNG 5,6 THÁNG'), ('Tết 12 triệu, còn 108 triệu', 'ĐỦ KHOẢNG 6,75 THÁNG')]),
      say=("Em tính hộ hai vợ chồng. Tiêu theo chị Ngân, nhà còn chín mươi triệu, đủ sống gần sáu tháng nếu mất hết thu nhập. "
           "Theo anh Phong, nhà còn hơn một trăm triệu. Chênh hơn một tháng chi tiêu.")),
 dict(k='giay', cap=('CPI BÌNH QUÂN 11 THÁNG 2026', 'TĂNG 4,44% SO CÙNG KỲ'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ CẢ 11 THÁNG NĂM 2026', so='Cục Thống kê · Thị trường Tài chính Tiền tệ 3/12/2026', dau='TIN THẬT', dieu=[
        ('CPI bình quân 11 tháng', 'TĂNG 4,44%'), ('CPI tháng 11 so cùng kỳ', 'TĂNG 3,14%')]),
      say=("Thêm một chi tiết nữa. CPI, chỉ số giá tiêu dùng, là giá của một giỏ hàng người dân hay mua. "
           "Theo Cục Thống kê, bình quân mười một tháng năm nay, chỉ số này tăng gần bốn phẩy năm phần trăm so với cùng kỳ.")),
 dict(k='text', anh=CHO, cap=('CPI THÁNG 11/2026', 'CAO HƠN CÙNG KỲ 3,14%'), cols=CC,
      say=("Điều này nghĩa là gì với túi tiền anh chị? Riêng giá tháng Mười Một cao hơn cùng kỳ năm ngoái hơn ba phần trăm. Cùng một giỏ Tết như năm ngoái, năm nay phải chuẩn bị nhiều tiền hơn một chút. "
           "Cắt còn mười hai triệu là cắt mạnh hơn anh Phong tưởng.")),
 D3('cf', (PHONG, 'noi', 'worried'), (NGAN, 'noi', 'smile'), 'TỐI THỨ BẢY · QUÁN LẨU VỈA HÈ', ('"AI CŨNG THAN HẾT TIỀN', 'SAO QUÁN NÀO CŨNG ĐÔNG?"'),
    ("Tối thứ Bảy, cả nhà đi ăn lẩu mừng sinh nhật bé út. Quán kín bàn, phải đứng chờ hơn hai mươi phút. "
     "Anh Phong lẩm bẩm: ai cũng than hết tiền, sao quán nào cũng đông thế này?")),
 D3('cf', (PHONG, 'noi', 'worried'), (NGAN, 'noi', 'smile'), 'TỐI THỨ BẢY · QUÁN LẨU VỈA HÈ', ('CHỊ NGÂN CƯỜI', 'CHỈ VÀO BÀN NHÀ MÌNH'),
    ("Chị Ngân cười, chỉ vào chính bàn của cả nhà. Anh Phong cũng phải cười theo."), nguoc=True),
 dict(k='text', anh=QUAN, cap=('AI CŨNG KÊU DÈ DẶT', 'MÀ QUÁN VẪN KÍN BÀN?'), cols=CC,
      say=("Lời than một đằng, quán xá một nẻo. Em ghi lại chi tiết này.")),
 dict(k='noti', cap=('VÍ ĐIỆN THOẠI CỦA ANH PHONG', 'SỐ DƯ CÒN 2,8 TRIỆU'), cols=CR, moc=True, noti=dict(gio='09:05', ngay='Chủ nhật 20/12', items=[
        ('Ngân hàng', 'Tài khoản thanh toán', 'Số dư: 2.800.000 đ', R_),
        ('Ngân hàng', 'Tiết kiệm trực tuyến', 'Tổng tiền gửi có kỳ hạn: 90.000.000 đ', V_)]),
      say=("Sáng Chủ nhật, chị Ngân mượn điện thoại chồng để chuyển tiền học thêm cho con. Số dư chỉ còn chưa tới ba triệu đồng. "
           "Lương vừa về hai hôm, anh đã chuyển gần hết vào sổ.")),
 dict(k='text', anh=TD, cap=('TÀI KHOẢN THANH TOÁN', 'TIỀN TIÊU HẰNG NGÀY'), cols=CC,
      say=("Tài khoản thanh toán là tài khoản để quẹt thẻ, chuyển khoản hằng ngày, gần như không có lãi. "
           "Tiền gửi có kỳ hạn thì có lãi, nhưng muốn rút sớm phải mất phần lãi.")),
 dict(k='chat', cap=('"QUÝ MỘT CÔNG TY CÓ', 'SẮP XẾP LẠI NHÂN SỰ KHÔNG?"'), cols=CC, moc=True, chat=dict(ten='Phòng Kinh doanh', tv='18 thành viên', gio='17:40', mau=X_, msgs=[
        ('Anh Tùng', 'Nghe nói quý 1 công ty sắp xếp lại nhân sự hả mọi người?'),
        ('Chị Vy', 'Chưa ai biết chắc'),
        ('me', 'Ai có tin gì báo nhau với')]),
      say=("Chiều thứ Hai, trong nhóm chat phòng kinh doanh, một đồng nghiệp hỏi: quý một công ty có sắp xếp lại nhân sự không? "
           "Không ai trả lời chắc. Anh Phong đọc đi đọc lại.")),
 D3('nh', (PHONG, 'noi', 'worried'), (NGAN, 'noi', 'smile'), 'TRƯA THỨ BA · QUẦY GIAO DỊCH GẦN CÔNG TY', ('"ĐỔI ÍT TIỀN MỚI', 'ĐỂ LÌ XÌ CÁC CHÁU"'),
    ("Trưa thứ Ba, hai vợ chồng tranh thủ giờ nghỉ ra quầy giao dịch gần công ty. Chị Ngân đổi ít tiền mới để lì xì các cháu. "
     "Anh Phong hỏi nhân viên về sổ kỳ hạn sáu tháng."), nv=True),
 D3('nh', (PHONG, 'dienthoai', 'worried'), (NGAN, 'noi', 'worried'), 'TRƯA THỨ BA · QUẦY GIAO DỊCH GẦN CÔNG TY', ('"ANH ĐỂ DÀNH NHIỀU THẾ', 'RỐT CUỘC ANH LO GÌ?"'),
    ("Chị Ngân hỏi thẳng: anh để dành nhiều thế, rốt cuộc anh lo cái gì? Anh Phong không đáp, chỉ mở điện thoại."), nguoc=True, nv=True),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Lần trước: Trung Quốc năm 2022', cap=('TQ 2022: TIỀN GỬI HỘ TĂNG THÊM', '17,84 NGHÌN TỶ NHÂN DÂN TỆ'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · TRUNG QUỐC NĂM 2022 (TIN CŨ)', so='Ngân hàng Nhân dân Trung Quốc · Báo Pháp luật VN 9/2/2023', dau='LẦN TRƯỚC', dieu=[
        ('Tiền gửi hộ gia đình tăng thêm năm 2022', '17,84 NGHÌN TỶ NDT'), ('Quy ra đô la Mỹ', 'KHOẢNG 2.600 TỶ USD')]),
      say=("Lần trước có chuyện giống thế là ở Trung Quốc, năm hai nghìn không trăm hai mươi hai. "
           "Theo ngân hàng trung ương nước này, cả năm đó tiền gửi của các hộ gia đình tăng thêm gần mười tám nghìn tỷ nhân dân tệ, khoảng hai nghìn sáu trăm tỷ đô la Mỹ.")),
 dict(k='giay', cap=('TQ 2022: BÁN LẺ CẢ NĂM GIẢM 0,2%', 'GIÁ CẢ CẢ NĂM TĂNG 2%'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · TRUNG QUỐC NĂM 2022 (TIN CŨ)', so='Cục Thống kê Trung Quốc 13/1 và 18/1/2023', dau='LẦN TRƯỚC', dieu=[
        ('Tổng mức bán lẻ năm 2022', 'GIẢM 0,2%'), ('CPI năm 2022', 'TĂNG 2,0%')]),
      say=("Cũng năm đó, tổng mức bán lẻ của Trung Quốc giảm không phẩy hai phần trăm. "
           "Phó Thống đốc ngân hàng trung ương nước này nói người dân bớt ưa rủi ro, và dịch bệnh ảnh hưởng đến tiêu dùng.")),
 dict(k='text', anh=SG2, cap=('TIỀN DỒN VÀO NGÂN HÀNG', 'CỬA HÀNG THƯA KHÁCH'), cols=CC,
      say=("Tiền dồn vào ngân hàng, cửa hàng thưa khách. Việt Nam bây giờ có giống vậy không?")),
 dict(k='checklist', anh=SG1, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: dân nói muốn để dành', V_), ('Giống: giá cả hai nơi vẫn tăng', V_), ('Khác: TQ 2022 phong tỏa vì dịch', G_), ('Khác: TQ 2022 2% · VN 11T 4,44%', R_)],
      say=("Hai điểm giống. Một, dân nói muốn để dành. Ở ta, đây mới là câu trả lời khảo sát: theo dữ liệu Numerator Việt Nam, khi thu nhập tăng, năm mươi sáu phần trăm người được hỏi ưu tiên gửi tiết kiệm. "
           "Hai, giá cả hai nơi vẫn tăng. "
           "Hai điểm khác: Trung Quốc khi đó còn hạn chế đi lại vì dịch, Việt Nam nay không. "
           "Và mức tăng giá khác nhau: Trung Quốc cả năm hai nghìn không trăm hai mươi hai tăng hai phần trăm, còn ở ta, bình quân mười một tháng năm nay tăng gần bốn phẩy năm phần trăm.")),
 D3('pk', (PHONG, 'noi', 'worried'), (NGAN, 'noi', 'worried'), 'TỐI THỨ BA · CĂN HỘ NHÀ ANH PHONG', ('BA CÂU HỎI', 'TRÊN MẶT SAU TỜ DANH SÁCH TẾT'),
    ("Tối đó, chị Ngân viết ba câu lên mặt sau tờ danh sách Tết. Người ta than thật hay vẫn tiêu? "
     "Nhà khác có dồn tiền vào sổ như anh không? Và anh lo cái gì?")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'worried'), 'SÁNG THỨ NĂM · VĂN PHÒNG', ('"CÓ TIỀN MÀ KHÔNG DÁM TIÊU', 'LÀ KHÔN HAY LÀ LO QUÁ?"'),
    ("Sáng thứ Năm, chị Ngân mang tờ giấy đến gặp em. Ba câu hỏi, em ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'worried'), 'CHI TIẾT 1 · QUÁN LẨU KÍN BÀN', ('CHI TIẾT 1: ĂN UỐNG, LƯU TRÚ', '11 THÁNG TĂNG 17,3%'),
    ("Chi tiết một, quán lẩu kín bàn. Theo Cục Thống kê, doanh thu lưu trú, ăn uống mười một tháng năm nay tăng mười bảy phẩy ba phần trăm so với cùng kỳ. "
     "Số này gồm cả khách du lịch, không riêng các gia đình. Nhưng quán đông không phải ảo giác của anh Phong."), nguoc=True),
 dict(k='bars', anh=SG2, cap=('LỜI THAN MỘT ĐẰNG', 'HÓA ĐƠN MỘT NẺO'), cols=CC, moc=True,
      top='TỔNG MỨC BÁN LẺ HÀNG HÓA VÀ DỊCH VỤ TIÊU DÙNG 11 THÁNG, SO CÙNG KỲ · CỤC THỐNG KÊ, THỜI BÁO TÀI CHÍNH VN 3/12 VÀ THƯƠNG HIỆU & CÔNG LUẬN 6/12/2026',
      bars=[('Năm 2026', 13.9, V_, 'TĂNG 13,9%'), ('2026 trừ giá', 8.4, G_, 'TĂNG 8,4%'), ('2025 trừ giá', 6.8, X_, 'TĂNG 6,8%')],
      say=("Rộng hơn, tổng mức bán lẻ hàng hóa và dịch vụ tiêu dùng mười một tháng tăng mười ba phẩy chín phần trăm. "
           "Trừ phần giá tăng, vẫn tăng tám phẩy bốn phần trăm, nhanh hơn cùng kỳ năm ngoái.")),
 dict(k='giay', cap=('KHẢO SÁT ĐO CẢM GIÁC', 'SỔ BÁN LẺ ĐO TIỀN ĐÃ CHI'), cols=CC, moc=True, giay=dict(
        tieu_de='VÌ SAO HAI CON SỐ ĐỔI HẲN?', so='Em đối chiếu: khảo sát Numerator dẫn và số Cục Thống kê', dau='EM ĐỐI CHIẾU', dieu=[
        ('Khảo sát', 'ĐO CẢM GIÁC, Ý ĐỊNH'), ('Sổ bán lẻ', 'ĐO TIỀN ĐÃ TIÊU THẬT')]),
      say=("Đây là lời giải cho cú lật đầu phim. Khảo sát đo cảm giác và ý định, sổ bán lẻ đo tiền đã tiêu thật. "
           "Điều này nghĩa là gì với túi tiền anh chị? Người ta nói dè dặt, nhưng vẫn tiêu, chỉ tiêu kỹ hơn.")),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'worried'), 'CHI TIẾT 2 · SỐ DƯ TRONG VÍ', ('CHI TIẾT 2: TIỀN GỬI DÂN CƯ', '9 THÁNG TĂNG 12,35%'),
    ("Chi tiết hai, ví anh Phong gần cạn vì tiền đã chạy vào sổ. Nhiều nhà cũng làm vậy. Theo số liệu Ngân hàng Nhà nước, đến cuối tháng Chín, "
     "tiền gửi của dân cư tăng hơn mười hai phần trăm so với cuối năm ngoái."), nguoc=True),
 dict(k='giay', cap=('QUÝ III: TIỀN GỬI DÂN CƯ', 'TĂNG KHOẢNG 543.000 TỶ'), cols=CC, moc=True, giay=dict(
        tieu_de='TIỀN CỦA DÂN ĐI ĐÂU? (SỐ NHNN, QUÝ III/2026)', so='VnBusiness 11/12/2026 · Báo Pháp luật VN 12/12/2026', dau='TIN THẬT', dieu=[
        ('Tiền gửi dân cư, riêng quý III', 'TĂNG KHOẢNG 543.000 TỶ'), ('Tài khoản thanh toán cá nhân', 'GIẢM 3,6% SO QUÝ II')]),
      say=("Riêng quý Ba, tiền gửi dân cư tăng khoảng năm trăm bốn mươi ba nghìn tỷ đồng. "
           "Cùng quý, tiền gửi tăng mạnh, còn tiền trên tài khoản thanh toán cá nhân lại giảm ba phẩy sáu phần trăm. Báo cáo không nói hai dòng này là một.")),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'worried'), 'CHI TIẾT 3 · CÂU HỎI TRONG NHÓM CHAT', ('CHI TIẾT 3: LẠC QUAN TÌM VIỆC', 'CHỈ 37 TRÊN 100 ĐIỂM'),
    ("Chi tiết ba, câu hỏi trong nhóm chat công ty: quý một có sắp xếp lại nhân sự không? "
     "Cũng chỉ số khảo sát ấy cho thấy mức lạc quan về khả năng tìm việc làm chỉ ba mươi bảy trên một trăm điểm, còn thấp hơn mức sẵn sàng chi tiêu."), nguoc=True),
 dict(k='giay', cap=('CÓ THỂ LẠC QUAN VỀ KINH TẾ', 'THẬN TRỌNG VỚI TIỀN TRONG NHÀ'), cols=CC, moc=True, giay=dict(
        tieu_de='NGƯỜI TIÊU DÙNG NÓI GÌ TRƯỚC TẾT 2027', so='Numerator Việt Nam dẫn · VnBusiness 14/12/2026', dau='TIN THẬT', dieu=[
        ('Kinh tế 12 tháng tới', 'CÓ THỂ LẠC QUAN'), ('Tài chính gia đình hiện tại', 'THẬN TRỌNG'), ('Có thói quen so sánh giá', '71%')]),
      say=("Bài báo tả người tiêu dùng có thể lạc quan về kinh tế mười hai tháng tới, nhưng thận trọng với tài chính gia đình hiện tại. "
           "Bảy mươi mốt phần trăm có thói quen so sánh giá.")),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA CHỊ NGÂN', ('ANH PHONG LO MẤT VIỆC', 'KHÔNG PHẢI LO HẾT TIỀN'),
    ("Vậy em trả lời thẳng câu chị Ngân hỏi: anh Phong để dành vì lo gì? Lo chuyện việc làm sau Tết, chứ nhà anh không thiếu tiền. Khảo sát cũng cho thấy người Việt chưa lạc quan về khả năng tìm việc làm. "
     "Khảo sát không đo riêng từng lý do, em chỉ ghép những gì số liệu cho thấy.")),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA CHỊ NGÂN', ('THỨ CHỐNG NỖI LO MẤT VIỆC', 'LÀ QUỸ DỰ PHÒNG'),
    ("Thứ chống lại nỗi lo mất việc không phải là cắt Tết về gần bằng không. Đó là quỹ dự phòng, tức khoản tiền để riêng, đủ sống mấy tháng nếu thu nhập dừng. "
     "Nhà anh Phong có sẵn khoản này rồi, chỉ chưa đặt tên cho nó."), nguoc=True),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường chia tiền Tết', anh=SG1, cap=('3 CON ĐƯỜNG', 'CHIA 120 TRIỆU TRƯỚC TẾT'), cols=CC, moc=True,
      cards=[('TẾT 30 TRIỆU', 'Cả nhà vui, về quê lâu', 'Dự phòng còn gần 6 tháng'), ('TẾT 12 TRIỆU', 'Dự phòng gần 7 tháng', 'Con thiệt, vợ chồng căng'), ('BA PHONG BÌ', 'Tết 20 tr, dự phòng 90 tr', '10 tr học phí kỳ hai')],
      say=("Ba con đường, em không chọn thay nhà anh Phong. Một, Tết ba mươi triệu: cả nhà vui, dự phòng còn gần sáu tháng. "
           "Hai, Tết mười hai triệu: dự phòng gần bảy tháng, nhưng con thiệt, vợ chồng căng. "
           "Ba, chia ba phong bì: Tết hai mươi triệu có trần, quỹ dự phòng chín mươi triệu không đụng, và mười triệu cho học phí kỳ hai của hai con.")),
 dict(k='giay', cap=('PHONG BÌ TẾT: 20 TRIỆU', 'QUỸ DỰ PHÒNG: 90 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='BA PHONG BÌ NHÀ ANH PHONG (GIẢ ĐỊNH, EM TÍNH)', so='Chi tiêu 16 triệu/tháng', dau='EM TÍNH', dieu=[
        ('Phong bì Tết, bằng năm ngoái', '20.000.000 Đ'), ('Quỹ dự phòng, không đụng', '90.000.000 Đ'), ('Học phí kỳ hai của hai con', '10.000.000 Đ')]),
      say=("Phong bì Tết hai mươi triệu, bằng năm ngoái. Giá cả tăng, nên chị Ngân bớt vài món trong danh sách. "
           "Quỹ dự phòng chín mươi triệu, đủ sống gần sáu tháng. Theo phép thử cuối phim, nhà anh Phong đứng ở nhóm giữa.")),
 dict(k='call', cap=('"TẾT 20 TRIỆU, CÓ TRẦN', 'CÒN LẠI LÀ QUỸ DỰ PHÒNG"'), cols=CC, moc=True, call=dict(ten='Vợ', phu='Đang gọi', mau=G_, loi=[
        'Anh đồng ý Tết 20 triệu', 'Quỹ dự phòng để riêng một sổ', 'Áo mới cho hai đứa vẫn mua']),
      say=("Chiều thứ Năm, anh Phong gọi cho vợ: anh đồng ý phong bì Tết hai mươi triệu, quỹ dự phòng để riêng một sổ, áo mới cho hai đứa vẫn mua.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=SG2, cap=('PHÉP THỬ 5 PHÚT', 'SAU TẾT, DỰ PHÒNG ĐỦ MẤY THÁNG?'), cols=CC, moc=True,
      items=[('A. Từ 6 tháng trở lên', G_), ('B. Từ 3 đến dưới 6 tháng', V_), ('C. Dưới 3 tháng', R_)],
      say=("Phép thử cho nhà anh chị: lấy tiền để dành, trừ tiền Tết định tiêu, rồi chia cho chi tiêu một tháng của cả nhà. "
           "A, từ sáu tháng trở lên. B, từ ba đến dưới sáu tháng. C, dưới ba tháng. Đây là mốc tự soi cho riêng mỗi nhà.")),
 dict(k='checklist', anh=SG1, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC VÀ SAU TẾT'), cols=CC, moc=True,
      items=[('CPI tháng 12 của Cục Thống kê', V_), ('Số tiền gửi dân cư mới của NHNN', V_), ('Sổ chi Tết nhà mình so với trần', V_)],
      say=("Ba điều nên theo dõi. Một, chỉ số giá tiêu dùng tháng Mười Hai, Cục Thống kê công bố đầu tháng Một. "
           "Hai, số tiền gửi dân cư mới của Ngân hàng Nhà nước. Ba, sổ chi Tết của chính nhà anh chị so với mức trần đã đặt.")),
 D3('pk', (PHONG, 'noi', 'relief'), (NGAN, 'noi', 'smile'), 'KẾT · CHỦ NHẬT · CĂN HỘ NHÀ ANH PHONG', ('BA PHONG BÌ TRÊN BÀN', 'MỘT PHONG BÌ GHI CHỮ TẾT'),
    ("Chủ nhật, trên bàn có ba phong bì. Chị Ngân ghi lên một cái chữ Tết, anh Phong ghi lên cái kia chữ dự phòng. "
     "Phong bì thứ ba ghi chữ học phí. Bé út hỏi Tết được mấy bộ áo, hai vợ chồng cùng cười."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'QUỸ DỰ PHÒNG NHÀ ANH CHỊ'), cols=CC,
      say=("Sau khi trừ tiền Tết, quỹ dự phòng nhà anh chị đủ sống mấy tháng? "
           "A, từ sáu tháng trở lên. B, từ ba đến dưới sáu tháng. Hay C, dưới ba tháng? Nếu là C, Tết này anh chị sẽ cắt khoản nào trước?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Sắm Tết 2027: Sẵn Sàng Chi 41/100, Có Tiền Sao Chưa Tiêu?'
MT = ("Mùa Tết 2027 (mùng 1 Tết là thứ Bảy 6/2/2027): một khảo sát được lãnh đạo Numerator Việt Nam dẫn trên VietnamFinance 19/12/2026 (bài không nêu thời điểm khảo sát) cho thấy chỉ số sẵn sàng chi tiêu của người Việt chỉ 41/100. Có tiền, sao chưa dám tiêu? "
      "Anh Phong, 41 tuổi, nhân viên văn phòng ở TP.HCM, vừa có lương đã chuyển vào sổ tiết kiệm; vợ là chị Ngân muốn Tết cho hai con đủ đầy. "
      "Ba chi tiết, một lần trước (Trung Quốc 2022) và một phép thử 5 phút. Thu nhập, chi tiêu, tiền để dành của gia đình anh Phong là ví dụ giả định để minh hoạ cách tính.\n\n"
      "Nguồn số liệu (nên xem hết phim rồi đọc):\n"
      "• VietnamFinance 19/12/2026 – Mùa Tết 2027: người tiêu dùng có tiền nhưng chưa sẵn sàng chi tiêu (lãnh đạo Numerator Việt Nam dẫn khảo sát, bài không nêu thời điểm khảo sát): chỉ số sẵn sàng chi tiêu 41/100; thu nhập bình quân hộ hơn 20 triệu đồng/tháng (bài không ghi năm); 56% ưu tiên gửi tiết kiệm khi thu nhập tăng\n"
      "• VnBusiness 14/12/2026 – Sức mua Tết 2027 phân hóa (khảo sát do Numerator Việt Nam dẫn)\n"
      "• VnBusiness 11/12/2026 và Báo Pháp luật Việt Nam 12/12/2026 – số liệu tiền gửi của Ngân hàng Nhà nước đến hết tháng 9/2026\n"
      "• Thị trường Tài chính Tiền tệ 3/12/2026 (Cục Thống kê) – CPI bình quân 11 tháng 2026 tăng 4,44%; CPI tháng 11/2026 tăng 3,14% so cùng kỳ\n"
      "• Thời báo Tài chính Việt Nam 3/12/2026 và Thương hiệu & Công luận 6/12/2026 (Cục Thống kê) – tổng mức bán lẻ hàng hóa và doanh thu dịch vụ tiêu dùng 11 tháng 2026\n"
      "• Lần trước – Báo Pháp luật Việt Nam 9/2/2023 (Ngân hàng Nhân dân Trung Quốc): tiền gửi hộ gia đình Trung Quốc năm 2022 tăng thêm 17,84 nghìn tỷ NDT; Chính phủ Trung Quốc (gov.cn) 11/1/2023: số tiền gửi năm 2022 do Ngân hàng Nhân dân Trung Quốc công bố; Tân Hoa xã 8/3/2023: ý kiến Phó Thống đốc ngân hàng trung ương Trung Quốc; "
      "Cục Thống kê Trung Quốc 18/1/2023: bán lẻ 2022 giảm 0,2%; 13/1/2023: CPI 2022 tăng 2,0%\n"
      "• Em tự tính – gia đình anh Phong (giả định): thu nhập 34 triệu, chi tiêu 16 triệu/tháng; 90 triệu tiết kiệm + 30 triệu thưởng cuối năm = 120 triệu; Tết 30 triệu còn 90 triệu (gần 6 tháng chi tiêu); "
      "Tết 12 triệu còn 108 triệu (gần 7 tháng); ba phong bì: Tết 20 triệu, dự phòng 90 triệu, học phí 10 triệu. Mốc 3 tháng, 6 tháng trong phép thử là mốc tự đặt để soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-29', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 29/12 đã đủ thì chuyển 30/12 10:00 (kiểm lại trước khi đăng: NHNN đã công bố tiền gửi dân cư tháng 10/2026 chưa – nếu có thì cập nhật cảnh chi tiết 2; Cục Thống kê công bố số 12/2026 ngày nào)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Tết 2027', 'chi tiêu Tết 2027', 'sắm Tết 2027', 'tâm lý tiêu dùng Tết', 'tiền gửi dân cư', 'gửi tiết kiệm cuối năm', 'CPI 11 tháng 2026', 'quỹ dự phòng', 'chia tiền Tết', 'chứng khoán Huy Nguyễn'],
    bia_hook=['ĐIỂM DÁM TIÊU', 'CHỈ 41/100???'], badge='KHẢO SÁT · 12/2026', bia_anh=HCM,
    bia_hook_b=['TIÊU TẾT', 'HAY GỬI SỔ?'], badge_b='TẾT 6/2/2027',
    bia_hook_c=['CPI +4,44%', 'TIỀN TẾT ĐỦ?'], badge_c='11 THÁNG 2026 · CỤC TK',
    reel_hook='CÓ TIỀN MÀ CHƯA DÁM TIÊU|TẾT 2027 NHÀ MÌNH CHIA SAO???',
    fb_post=("Mùa Tết 2027: chỉ số sẵn sàng chi tiêu của người Việt chỉ 41/100 (khảo sát do lãnh đạo Numerator Việt Nam dẫn, VietnamFinance 19/12/2026). Có tiền, sao chưa dám tiêu?\n"
             "👉 Lương vừa về đã chuyển hết vào sổ, vợ muốn Tết đủ đầy – ai đúng?\n👉 Trung Quốc 2022 từng dồn tiền vào ngân hàng – Việt Nam bây giờ giống hay khác?\n"
             "Ba chi tiết và một phép thử 5 phút để chia tiền Tết nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: TẾT 2027 – CÓ TIỀN MÀ CHƯA DÁM TIÊU (NV1 24/12/2026). %d cảnh 3D.\n" % n3 +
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
