# -*- coding: utf-8 -*-
# NV1 1/1/2027 – VIDEO DÀI kênh chính "Chuyển khoản nhầm" (KEY CH0301CN, lô 20270102_0102, đăng Chủ nhật 3/1/2027 10:00)
# LỜI GIẢI 3 CHI TIẾT (KHÔNG được lộ trước chương ghép):
#  1. Mấy chữ viết tắt ở dòng nội dung ("GN HD") = có thể là GIẢI NGÂN một khoản vay đứng tên chị Duyên, không phải tiền của "anh Phúc".
#  2. Cái tên dưới số tài khoản trong tin nhắn = tài khoản THỨ BA (khác tên người gọi, khác số đã chuyển tới) -> trả vào đó thì vẫn còn nợ chủ thật 10 triệu.
#  3. Mấy dòng ghi trong sổ bán bún (giờ gọi tổng đài, mã tra soát, số tiền còn nguyên) = bằng chứng KHÔNG cố tình chiếm giữ.
# Nguồn (mở trang gốc 1/1/2027):
#  - Thư viện Pháp luật, toàn văn NĐ 282/2025/NĐ-CP (ban hành 30/10/2025, hiệu lực 15/12/2025, thay NĐ 144/2021): điểm đ khoản 2 Điều 18 chiếm giữ trái phép tài sản người khác, chưa tới mức hình sự: 3–5 triệu; khoản 4 buộc trả lại; Điều 5 mức phạt áp cho cá nhân. LuatVietnam: ngày hiệu lực; NĐ 144/2021 hết hiệu lực.
#  - Báo Lào Cai 15/12/2026: NĐ 282 điểm đ khoản 2 Điều 18; Điều 176 BLHS 2015 (10 tới dưới 200tr: phạt tiền 10–50tr, cải tạo không giam giữ tới 2 năm, tù 3 tháng–2 năm); Điều 159 BLHS 2026 (20 tới dưới 400tr; phạt tiền 20–100tr), áp dụng từ 1/3/2027; chiêu lấy thông tin bị lộ đăng ký vay rồi đòi tiền giải ngân; 5 bước xử lý.
#  - Hiệp hội Ngân hàng (vnba.org.vn, dẫn Bộ Công an) 1/2/2023: khoản 2 Điều 176, từ 200tr trở lên tù 1–5 năm.
#  - CafeF 22/10/2026: Điều 579, 580 BLDS, tiêu rồi vẫn phải trả; "cố tình không trả sau khi có yêu cầu hợp pháp", không phải mọi trường hợp chậm trả đều là tội; TT 15/2024/TT-NHNN Điều 6: nhận tra soát tối thiểu 60 ngày; ngân hàng không tự trích tiền người nhận chỉ theo báo của người chuyển.
#  - VietnamPlus 4/12/2026: NQ 54/2026/QH16; BLHS số 36/2026/QH16 áp dụng hành vi từ 0h 1/3/2027. Tạp chí Tòa án 11/12/2026: từ 3/12/2026 hành vi không còn là tội phạm theo BLHS 2026 thì không xử lý hình sự.
#    Mốc 20 triệu của Điều 159 chỉ thấy ở Báo Lào Cai (chưa đọc được nguyên văn Bộ luật) -> lời, màn, MT đều ghi "theo Báo Lào Cai"; không suy luận cách xử khoản dưới mốc.
#  - Tuổi Trẻ 6/8/2026: vụ Quảng Trị (10/11/2025 chuyển nhầm 499.999.999 đ; 19/11/2025 công an yêu cầu trả trong 3 ngày; 12/1/2026 khởi tố; đầu 4/2026 thu hồi, trả lại; 6/8/2026 tuyên 12 tháng tù).
#  - VOV 6/8/2026: Thanh Hóa, người nhận tự nguyện trả đủ 120 triệu sau khi công an xã vận động.
#  - CafeF 29/11/2026 (dẫn Tiền Phong), Văn Hóa 30/11/2026: Công an Hà Nội cảnh báo đòi chuyển sang tài khoản thứ ba, giả nhân viên ngân hàng, lý do tài khoản bị khóa.
#  - Hiệp hội Ngân hàng 12/6/2023: chuyển nhầm rồi giả thu hồi nợ, ép thành khoản vay lãi cao.
#  - Thị trường Tài chính Tiền tệ 30/12/2026: ngân hàng nghỉ 1/1 tới hết 3/1/2027, làm lại thứ Hai 4/1; kênh số và kênh hỗ trợ khách hàng duy trì theo thông báo từng ngân hàng.
# Em tự tính (ví dụ giả định 10.000.000 đ): giữ mà bị phạt = trả 10tr + 3–5tr phạt = 13–15tr; trả vào số lạ: vào 10, ra 10, chủ thật đòi 10 -> mất 10tr. 10.000.000 / 40.000 đ một tô = 250 tô.
# Chị Duyên, Nam, "anh Phúc", dòng nội dung, số tài khoản rút gọn đều là ví dụ giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20270102_0102'
KEY = 'CH0301CN'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HN = 'ov:Hanoi skyline night||Hanoi skyline'
HP = 'File:Haiphong industrial park and docks in 2015 02.jpg'
PHO = 'File:Old Quarter street scene, Hanoi (9) (38441045676).jpg'
QUAN = 'File:Pho Restaurant, Hanoi, Vietnam (8120871726).jpg'
CHO = 'File:Hanoi - Vegetables for sale.jpg'
CC_ = 'File:Hoang Mai apartment complexes in 2016.jpg'
HO = 'File:Công viên hồ Đền Lừ vào buổi tối.jpg'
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

DUYEN = 'xoi'; NAM = 'lam'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('BỖNG DƯNG CÓ 10 TRIỆU', 'KHÔNG BIẾT CỦA AI'), cols=CR, noti=dict(gio='19:45', ngay='Thứ Tư 30/12', items=[
        ('Ngân hàng', 'Biến động số dư (ví dụ)', '+10.000.000 đ. Từ TK ...6688. ND: GN HD 3012 TRAN THI DUYEN', G_),
        ('Điện thoại', 'Cuộc gọi đến', 'Số lạ đang gọi', R_)]),
      say=("Nếu tối nay tài khoản của anh chị bỗng có thêm mười triệu đồng, anh chị sẽ làm gì trước tiên? "
           "Tối thứ Tư, chị Duyên, bốn mươi mốt tuổi, bán bún ở vùng Hải Dương cũ, nay thuộc Hải Phòng, gặp đúng chuyện đó. Ba phút sau, một số lạ gọi tới.")),
 dict(k='call', short=True, cap=('"EM LÀ PHÚC, EM CHUYỂN NHẦM', 'CHỊ TRẢ GIÚP EM VỚI"'), cols=CR, moc=True, call=dict(ten='Số lạ', phu='Xưng là anh Phúc', mau=R_, loi=[
        'Em là Phúc, em chuyển nhầm cho chị', 'Chị trả vào số em nhắn nhé', 'Không trả là em báo công an']),
      say=("Người gọi xưng là anh Phúc, xin chị trả lại ngay, không thì báo công an. "
           "Nghe thì hợp lý. Nhưng giữ tiền, chị có thể bị phạt. Mà trả vội, chị có thể mất thêm đúng mười triệu nữa.")),
 D3('pk', (DUYEN, 'dienthoai', 'worried'), (NAM, 'noi', 'worried'), 'TỐI THỨ TƯ 30/12 · NHÀ CHỊ DUYÊN', ('"MẸ KHOAN CHUYỂN', 'ĐỂ GỌI NGÂN HÀNG ĐÃ"'),
    ("Chị Duyên vốn thật thà, định bấm trả luôn cho xong. Con trai chị là Nam ngăn lại: mẹ khoan chuyển, để gọi ngân hàng đã. "
     "Chị gọi tổng đài, rồi lấy cuốn sổ bán bún ra ghi mấy dòng.")),
 dict(k='checklist', anh=QUAN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Chữ viết tắt ở nội dung', V_), ('2. Cái tên dưới số tài khoản', V_), ('3. Mấy dòng trong sổ bán bún', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, mấy chữ viết tắt ở dòng nội dung chuyển khoản. "
           "Hai, cái tên nằm dưới số tài khoản mà anh Phúc nhắn. Ba, mấy dòng chị Duyên ghi trong cuốn sổ bán bún.")),
 dict(k='text', ch='Chương 1 – Không trả lại thì bị phạt bao nhiêu?', anh=CHO, cap=('10 TRIỆU ĐỒNG', 'BẰNG 250 TÔ BÚN'), cols=CC,
      say=("Mười triệu đồng, với tô bún bốn mươi nghìn, là tiền bán hai trăm năm mươi tô. "
           "Nhiều người sẽ nghĩ: tiền tự chạy vào tài khoản, chứ nào có lấy của ai. Luật thì nói khác.")),
 dict(k='giay', cap=('TIỀN VÀO NHẦM', 'VẪN LÀ TIỀN NGƯỜI KHÁC'), cols=CC, moc=True, giay=dict(
        tieu_de='BỘ LUẬT DÂN SỰ 2015: PHẢI HOÀN TRẢ', so='Điều 579, 580 · CafeF 22/10/2026', dau='TIN THẬT', dieu=[
        ('Nhận tiền không có căn cứ', 'PHẢI TRẢ LẠI'), ('Số tiền nhỏ hay lớn', 'ĐỀU PHẢI TRẢ'), ('Đã lỡ tiêu rồi', 'VẪN PHẢI TRẢ')]),
      say=("Theo Bộ luật Dân sự, ai nhận tiền mà không có căn cứ thì phải hoàn trả cho chủ của nó, dù nhiều hay ít. "
           "Lỡ tiêu rồi thì vẫn phải trả.")),
 dict(k='giay', cap=('PHẠT HÀNH CHÍNH', 'TỪ 3 TỚI 5 TRIỆU ĐỒNG'), cols=CR, moc=True, giay=dict(
        tieu_de='CHIẾM GIỮ TRÁI PHÉP TÀI SẢN NGƯỜI KHÁC', so='NĐ 282/2025, Điều 18, từ 15/12/2025, thay NĐ 144/2021 · Thư viện Pháp luật', dau='ĐANG ÁP DỤNG', dieu=[
        ('Mức phạt với cá nhân', '3 TỚI 5 TRIỆU'), ('Kèm theo', 'BUỘC TRẢ LẠI TIỀN'), ('Áp dụng khi', 'CHƯA TỚI MỨC HÌNH SỰ')]),
      say=("Kể cả dưới mười triệu, chiếm giữ trái phép vẫn có thể bị phạt từ ba triệu tới năm triệu đồng, và vẫn phải trả lại tiền. "
           "Nghĩa là gì với túi tiền? Giữ mười triệu, có thể phải đưa ra mười ba tới mười lăm triệu: trả lại mười triệu, cộng thêm tiền phạt.")),
 dict(k='giay', cap=('NẶNG HƠN: HÌNH SỰ', 'PHẢI ĐỦ CẢ 3 ĐIỀU KIỆN'), cols=CR, moc=True, giay=dict(
        tieu_de='ĐIỀU 176 BỘ LUẬT HÌNH SỰ: ĐIỀU KIỆN', so='CafeF 22/10/2026 · Báo Lào Cai 15/12/2026', dau='LUẬT 2015, SẮP THAY', dieu=[
        ('1. Số tiền', 'TỪ 10 TRIỆU ĐỒNG'), ('2. Chủ tiền, cơ quan có quyền', 'ĐÃ YÊU CẦU TRẢ LẠI'), ('3. Người nhận', 'CỐ TÌNH KHÔNG TRẢ')]),
      say=("Nặng hơn là xử lý hình sự. Theo bộ luật năm hai nghìn không trăm mười lăm, sắp được thay, phải đủ cả ba điều. Một là số tiền từ mười triệu đồng. Hai là chủ tiền hoặc cơ quan có trách nhiệm đã yêu cầu trả lại. Ba là người nhận cố tình không trả. "
           "Chứ không phải cứ chậm trả là thành tội.")),
 dict(k='giay', cap=('TỪ 10 TỚI DƯỚI 200 TRIỆU', 'CÓ THỂ TÙ TỚI 2 NĂM'), cols=CR, moc=True, giay=dict(
        tieu_de='ĐIỀU 176 BỘ LUẬT HÌNH SỰ: MỨC PHẠT', so='Báo Lào Cai 15/12/2026 · Hiệp hội Ngân hàng 1/2/2023', dau='LUẬT 2015, SẮP THAY', dieu=[
        ('10 tới dưới 200 triệu', 'PHẠT 10 TỚI 50 TRIỆU'), ('Hoặc cải tạo không giam giữ', 'TỚI 2 NĂM'), ('Hoặc phạt tù', '3 THÁNG TỚI 2 NĂM'), ('Từ 200 triệu trở lên', 'TÙ 1 TỚI 5 NĂM')]),
      say=("Khi đó, người giữ tiền có thể bị phạt tiền, cải tạo không giam giữ, hoặc tù tới hai năm. Cải tạo không giam giữ là không phải vào tù, nhưng bị giám sát. "
           "Từ hai trăm triệu đồng trở lên thì chỉ còn phạt tù.")),
 dict(k='giay', cap=('LUẬT MỚI TỪ 1/3/2027', 'MỐC 20 TRIỆU, THEO BÁO LÀO CAI'), cols=CC, moc=True, giay=dict(
        tieu_de='BỘ LUẬT HÌNH SỰ 2026, ĐIỀU 159', so='Theo Báo Lào Cai 15/12/2026 · Nghị quyết 54/2026/QH16', dau='SẮP ÁP DỤNG', dieu=[
        ('Mốc xử lý hình sự', 'TỪ 20 TRIỆU ĐỒNG'), ('Áp dụng từ', '1/3/2027'), ('Việc không còn là tội', 'THÔI XỬ HÌNH SỰ TỪ 3/12/2026'), ('Dù số tiền bao nhiêu', 'VẪN PHẢI TRẢ LẠI')]),
      say=("Có điểm mới: Bộ luật Hình sự mới áp dụng từ mùng một tháng Ba tới. Theo Báo Lào Cai, mốc mười triệu sẽ nâng lên hai mươi triệu đồng. "
           "Theo Nghị quyết năm mươi tư của Quốc hội, việc gì luật mới không còn coi là tội, thì từ mùng ba tháng Mười Hai đã thôi xử lý hình sự. "
           "Nhưng mốc nào thì cũng đừng hiểu lầm. Dưới mốc ấy vẫn có thể bị phạt hành chính, và vẫn phải trả đủ tiền. Từng vụ xử thế nào là do cơ quan chức năng xác định.")),
 dict(k='chat', ch='Chương 2 – Một đêm, hai số lạ', cap=('TIN NHẮN CỦA "ANH PHÚC"', '19 GIỜ 58, THỨ TƯ 30/12'), cols=CR, moc=True, chat=dict(ten='Số lạ (xưng Phúc)', tv='Vừa truy cập', gio='19:58', mau=R_, msgs=[
        ('Số lạ', 'Chị trả vào số ...2035, tên LE THI H.'),
        ('Số lạ', 'Nhanh giúp em, em đang cần tiền gấp'),
        ('me', 'Để tôi gọi ngân hàng đã')]),
      say=("Trở lại tối thứ Tư. Anh Phúc nhắn một số tài khoản, bên dưới có một cái tên, kèm câu giục: nhanh giúp em, em đang cần tiền gấp. "
           "Chị Duyên nhắn lại là phải gọi ngân hàng đã.")),
 D3('cf', (DUYEN, 'noi', 'worried'), (NAM, 'noi', 'worried'), 'SÁNG THỨ NĂM 31/12 · QUÁN BÚN CỦA CHỊ', ('"CẢ ĐÊM MẸ KHÔNG NGỦ', 'GIỮ THÌ SỢ, TRẢ CŨNG SỢ"'),
    ("Sáng thứ Năm, vừa dọn hàng, chị Duyên kể với con là cả đêm chẳng ngủ được. Giữ thì sợ mang tiếng tham, mà trả thì cũng sợ. Cả đời bán từng tô bún, chị chưa nợ ai đồng nào. "
     "Khách quen khuyên chị: có mười triệu, cứ chuyển đi cho nhẹ đầu.")),
 D3('cf', (DUYEN, 'dienthoai', 'worried'), (NAM, 'chitay', 'worried'), 'SÁNG THỨ NĂM 31/12 · QUÁN BÚN CỦA CHỊ', ('SỐ LẠ THỨ HAI GỌI TỚI', '"TÀI KHOẢN CHỊ SẮP BỊ KHÓA"'),
    ("Đúng lúc đó, số lạ thứ hai gọi tới, xưng là nhân viên ngân hàng. Người này nói tài khoản của chị sắp bị khóa, phải bấm đường link vừa gửi để hoàn tiền. "
     "Nam lắc đầu, chị Duyên tắt máy."), nguoc=True),
 dict(k='giay', cap=('CÔNG AN HÀ NỘI CẢNH BÁO', 'NGÀY 29/11/2026'), cols=CR, moc=True, giay=dict(
        tieu_de='DẤU HIỆU CẦN DỪNG LẠI NGAY', so='Công an TP Hà Nội · CafeF 29/11, Báo Văn Hóa 30/11/2026', dau='CẢNH BÁO', dieu=[
        ('Xưng nhân viên ngân hàng', 'DỌA KHÓA TÀI KHOẢN'), ('Gửi đường link lạ', 'KHÔNG BẤM'), ('Hỏi mật khẩu, mã OTP', 'KHÔNG ĐỌC')]),
      say=("Công an Hà Nội đã cảnh báo kiểu gọi này từ cuối tháng Mười Một. Ai giục gấp, dọa khóa tài khoản, gửi link, hay hỏi mã OTP, tức dãy số để duyệt chuyển tiền, thì anh chị cứ dừng lại. "
           "Kênh Chứng Khoán Huy Nguyễn cũng không bao giờ nhắn trước để hỏi tiền hay hỏi mã xác thực.")),
 D3('nh', (DUYEN, 'noi', 'worried'), (NAM, 'noi', 'worried'), '9 GIỜ SÁNG THỨ NĂM 31/12 · QUẦY GIAO DỊCH', ('"TÔI MUỐN TRẢ LẠI', 'NHƯNG TRẢ CHO ĐÚNG NGƯỜI"'),
    ("Chín giờ, hai mẹ con ra ngân hàng. Chị nói thẳng là chị muốn trả lại, nhưng phải trả cho đúng người. "
     "Nhân viên ghi nhận yêu cầu tra soát, tức là nhờ ngân hàng lần lại xem khoản tiền từ đâu tới."), nv=True),
 D3('nh', (DUYEN, 'chitay', 'worried'), (NAM, 'dienthoai', 'worried'), '9 GIỜ SÁNG THỨ NĂM 31/12 · QUẦY GIAO DỊCH', ('"CHỊ CỨ ĐỂ NGUYÊN TIỀN', 'CHỜ NGÂN HÀNG BÁO LẠI"'),
    ("Nhân viên dặn: chị cứ để nguyên tiền trong tài khoản, đừng rút, đừng tiêu, chờ ngân hàng báo lại. "
     "Chị Duyên xin mã yêu cầu, rồi mở cuốn sổ bán bún ghi thêm một dòng."), nguoc=True, nv=True),
 dict(k='giay', cap=('TRANG SỔ CỦA CHỊ DUYÊN', 'GHI TỪ TỐI 30/12'), cols=CC, moc=True, giay=dict(
        tieu_de='SỔ BÁN BÚN (VÍ DỤ GIẢ ĐỊNH)', so='Chị Duyên ghi tay', dau='VÍ DỤ', dieu=[
        ('19:42 thứ Tư', 'TIỀN LẠ VÀO 10 TRIỆU'), ('20:05 thứ Tư', 'GỌI TỔNG ĐÀI'), ('9:00 thứ Năm', 'RA QUẦY, CÓ MÃ YÊU CẦU')]),
      say=("Trang sổ ấy, bên trên là tiền xương, tiền rau. Bên dưới là ba dòng: mấy giờ tiền vào, mấy giờ gọi tổng đài, mấy giờ ra quầy. "
           "Nam chụp lại, chẳng nói gì thêm.")),
 dict(k='giay', ch='Chương 3 – Lần trước: 500 triệu và 12 tháng tù', cap=('LẦN TRƯỚC Ở QUẢNG TRỊ', 'GẦN 500 TRIỆU VÀO NHẦM'), cols=CR, moc=True, giay=dict(
        tieu_de='VỤ CHUYỂN NHẦM Ở QUẢNG TRỊ', so='Tuổi Trẻ 6/8/2026', dau='LẦN TRƯỚC', dieu=[
        ('10/11/2025', 'VÀO NHẦM GẦN 500 TRIỆU'), ('19/11/2025', 'YÊU CẦU TRẢ TRONG 3 NGÀY'), ('12/1/2026', 'BỊ KHỞI TỐ'), ('6/8/2026', 'TÒA TUYÊN 12 THÁNG TÙ')]),
      say=("Lần trước, chuyện đã ra tới tòa. Tháng Mười Một năm hai nghìn không trăm hai mươi lăm, ở Quảng Trị, một người nhận nhầm gần năm trăm triệu đồng. "
           "Người này có tới công an báo, nhưng rồi không hợp tác nữa. Công an yêu cầu trả trong ba ngày, vẫn không trả. Tháng Tám năm ngoái, tòa tuyên mười hai tháng tù.")),
 dict(k='text', anh=PHO, cap=('CŨNG NHẬN NHẦM: 120 TRIỆU', 'TỰ NGUYỆN TRẢ ĐỦ'), cols=CC,
      say=("Cùng ngày báo đăng vụ ấy, lại có chuyện kết thúc khác hẳn. Ở Thanh Hóa, một người nhận nhầm một trăm hai mươi triệu đồng. "
           "Công an xã tới vận động, người này tự nguyện trả đủ.")),
 dict(k='checklist', anh=HN, cap=('CHỊ DUYÊN SO VỚI QUẢNG TRỊ', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: tiền lạ tự vào', V_), ('Giống: có người đòi lại', V_), ('Khác: gần 500 và 10 triệu', G_), ('Khác: công an đã yêu cầu trả', G_)],
      say=("So chuyện chị Duyên với vụ Quảng Trị. Hai điểm giống: tiền lạ tự vào tài khoản, và có người đòi lại. "
           "Hai điểm khác: số tiền bên kia gần năm trăm triệu, và bên kia công an đã ra thông báo yêu cầu trả.")),
 D3('pk', (DUYEN, 'noi', 'worried'), (NAM, 'noi', 'worried'), 'TRƯA THỨ NĂM 31/12 · NHÀ CHỊ DUYÊN', ('BA CÂU HỎI', 'BÊN MÂM CƠM TRƯA'),
    ("Trưa về, Nam viết ra ba câu hỏi. Mấy chữ viết tắt thì liên quan gì? Cái tên dưới số tài khoản thì liên quan gì? "
     "Và cuốn sổ bán bún thì liên quan gì?")),
 D3('vp', HUY, (DUYEN, 'noi', 'worried'), 'CHIỀU THỨ NĂM 31/12 · VĂN PHÒNG', ('"TÔI CHƯA TRẢ ANH PHÚC', 'CÓ BỊ PHẠT KHÔNG?"'),
    ("Chiều thứ Năm, hai mẹ con ghé văn phòng em. Chị Duyên hỏi thẳng: chưa trả cho anh Phúc thì có bị phạt không? "
     "Em xin xem lại điện thoại, rồi đặt ba chi tiết cạnh nhau."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (NAM, 'noi', 'worried'), 'CHI TIẾT 1 · CHỮ VIẾT TẮT Ở NỘI DUNG', ('CHI TIẾT 1: "GN" CÓ THỂ LÀ', 'GIẢI NGÂN MỘT KHOẢN VAY'),
    ("Chi tiết một, dòng nội dung có chữ gờ nờ, rồi tới tên chị Duyên. Gờ nờ có thể là giải ngân, tức là tiền cho vay vừa được chuyển ra. "
     "Báo Lào Cai giữa tháng Mười Hai cảnh báo: kẻ gian lấy thông tin cá nhân bị lộ để đăng ký vay, rồi đòi nạn nhân trả số tiền ấy cho chúng. "
     "Nếu đúng vậy, đây là khoản vay ai đó lấy tên chị để đăng ký, chứ đâu phải tiền của anh Phúc. Hiệp hội Ngân hàng cũng từng đăng cảnh báo: có kẻ giả làm người thu hồi nợ, ép người nhận trả lãi cao. Ở đây đúng hay sai, chỉ ngân hàng và bên cho vay xác nhận được."), nguoc=True),
 D3('vp', HUY, (DUYEN, 'dienthoai', 'worried'), 'CHI TIẾT 2 · CÁI TÊN DƯỚI SỐ TÀI KHOẢN', ('CHI TIẾT 2: TÀI KHOẢN THỨ BA', 'TRẢ VÀO ĐÓ, VẪN CÒN NỢ'),
    ("Chi tiết hai, cái tên. Người gọi xưng là Phúc, mà tài khoản nhận lại mang tên người khác, số cũng khác số đã chuyển tiền tới. Công an gọi đó là tài khoản thứ ba. "
     "Chị trả vào đó, thì chủ thật của khoản tiền vẫn còn quyền đòi chị. "
     "Vào mười triệu, ra hai lần mười triệu, chị mất trắng mười triệu đồng.")),
 dict(k='bars', anh=HN, cap=('CÙNG 10 TRIỆU TIỀN LẠ', 'BA CÁCH LÀM, BA KẾT QUẢ'), cols=CC, moc=True,
      top='TỔNG TIỀN PHẢI ĐƯA RA (TRIỆU ĐỒNG) · VÍ DỤ, EM TỰ TÍNH',
      bars=[('Cố tình giữ', 15, R_, 'TRẢ 10 + PHẠT 3 TỚI 5'), ('Trả vào số lạ', 20, R_, 'RA 2 LẦN 10 TRIỆU'), ('Qua ngân hàng', 10, G_, 'TRẢ ĐÚNG 10, KHÔNG PHẠT')],
      say=("Đặt ba cách cạnh nhau, tính tổng tiền phải đưa ra. Cố tình giữ: trả lại mười triệu, cộng tiền phạt, có thể tới mười lăm triệu. Giữ số tiền lớn còn có thể bị xử lý hình sự. "
           "Trả vội vào số lạ: có thể phải đưa ra hai lần, thành hai mươi triệu. Trả qua ngân hàng, đúng chủ: trả đúng mười triệu, không bị phạt.")),
 D3('vp', HUY, (DUYEN, 'noi', 'relief'), 'CHI TIẾT 3 · MẤY DÒNG TRONG SỔ BÁN BÚN', ('CHI TIẾT 3: CUỐN SỔ', 'GIÚP CHỨNG MINH ĐÃ BÁO SỚM'),
    ("Chi tiết ba, cuốn sổ bán bún. Luật hình sự phạt người cố tình không trả. Còn chị có giờ gọi tổng đài, có mã yêu cầu tra soát, tiền vẫn còn nguyên. "
     "Mấy dòng ấy giúp chứng minh chị đã báo ngay từ tối đầu tiên, và sẵn sàng trả. "
     "Người ở Quảng Trị thì đã có thông báo ba ngày của công an mà vẫn không trả."), nguoc=True),
 D3('vp', HUY, (DUYEN, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA CHỊ DUYÊN', ('CHƯA TRẢ NGƯỜI LẠ', 'NHƯNG PHẢI BÁO NGÂN HÀNG NGAY'),
    ("Vậy em trả lời thẳng. Chưa trả cho một người lạ chưa ai xác minh, mà báo ngân hàng ngay, thì em thấy chưa phải là cố tình chiếm giữ. "
     "Nhưng khi ngân hàng hoặc công an xác nhận chủ thật và yêu cầu trả, thì chị phải trả ngay. Từ lúc đó, chần chừ mới là nguy hiểm.")),
 dict(k='cards', ch='Chương 5 – Ba con đường cho khoản tiền lạ', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO KHOẢN TIỀN LẠ'), cols=CC, moc=True,
      cards=[('ĐÚNG LÀ CHUYỂN NHẦM', 'Ngân hàng xác minh xong', 'Trả theo hướng dẫn ngân hàng'), ('LÀ KHOẢN VAY LẠ', 'Không tiêu, không trả qua Phúc', 'Báo bên cho vay, công an'), ('BỊ GIỤC, BỊ DỌA', 'Lưu tin nhắn, số điện thoại', 'Báo công an nơi gần nhất')],
      say=("Có ba con đường. Một, đúng là chuyển nhầm: chờ ngân hàng xác minh, rồi trả theo hướng dẫn của ngân hàng. "
           "Hai, là khoản vay lạ: đừng tiêu, báo ngay bên cho vay bằng số công khai, và trình báo công an rằng mình không vay. "
           "Ba, bị giục, bị dọa: lưu tin nhắn, lưu số điện thoại, rồi báo công an nơi gần nhất.")),
 dict(k='call', cap=('NGÀY NGHỈ, QUẦY ĐÓNG CỬA', 'GỌI TỔNG ĐÀI NGÂN HÀNG'), cols=CC, moc=True, call=dict(ten='Tổng đài ngân hàng', phu='Số in ở mặt sau thẻ', mau=G_, loi=[
        'Tôi nhận được một khoản tiền lạ', 'Nhờ tra soát giúp, tôi để nguyên tiền', 'Cho tôi xin mã yêu cầu']),
      say=("Ngày nghỉ quầy đóng cửa, thì gọi tổng đài. Anh chị lấy số in ở mặt sau thẻ hoặc trong ứng dụng chính thức, đừng gọi số người lạ đưa. "
           "Nói đúng ba ý: vừa nhận một khoản tiền lạ, nhờ tra soát giúp, và xin mã yêu cầu.")),
 dict(k='text', anh=CC_, cap=('NẾU MÌNH LÀ NGƯỜI CHUYỂN NHẦM', 'BÁO NGAY, CÓ ÍT NHẤT 60 NGÀY'), cols=CC,
      say=("Còn nếu chính nhà mình chuyển nhầm? Báo ngân hàng ngay. Theo quy định, ngân hàng phải nhận yêu cầu tra soát trong ít nhất sáu mươi ngày kể từ lúc chuyển. "
           "Nhưng ngân hàng chẳng thể tự rút tiền của người nhận để trả, nên càng báo sớm càng tốt.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HO, cap=('PHÉP THỬ 5 PHÚT: XEM LẠI', 'TIỀN VÀO TRONG 30 NGÀY'), cols=CC, moc=True,
      items=[('A. Không có khoản nào lạ', G_), ('B. Có khoản lạ, còn nguyên', V_), ('C. Khoản lạ đã tiêu, đã chuyển', R_)],
      say=("Phép thử năm phút: mở ứng dụng ngân hàng, xem lại các khoản tiền vào trong ba mươi ngày. "
           "A, khoản nào cũng biết của ai: yên tâm. B, có khoản lạ mà còn nguyên: gọi tổng đài ngay hôm nay. "
           "C, khoản lạ đã lỡ tiêu, hoặc đã chuyển cho người lạ: báo ngân hàng và công an, mang theo lịch sử giao dịch, và chuẩn bị tiền để trả lại khi có xác nhận chủ thật.")),
 dict(k='checklist', anh=HP, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY TỚI THÁNG BA'), cols=CC, moc=True,
      items=[('Kết quả tra soát', V_), ('Khoản vay lạ đứng tên mình', V_), ('Luật mới từ 1/3/2027', V_)],
      say=("Ba điều nên theo dõi. Một, kết quả tra soát của ngân hàng. Hai, thư hay tin nhắn báo khoản vay mà mình chưa từng vay. "
           "Ba, mùng một tháng Ba, Bộ luật Hình sự mới bắt đầu áp dụng.")),
 D3('pk', (DUYEN, 'noi', 'relief'), (NAM, 'dienthoai', 'smile'), 'KẾT · TỐI THỨ SÁU 1/1/2027 · NHÀ CHỊ DUYÊN', ('MƯỜI TRIỆU CÒN NGUYÊN', 'CHỜ NGÂN HÀNG TRẢ LỜI'),
    ("Tối mùng một, ngân hàng còn nghỉ, mười triệu vẫn nằm nguyên. Anh Phúc thì thôi gọi, từ lúc chị nhắn: mời anh ra ngân hàng làm việc."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'XEM LẠI TIỀN VÀO 30 NGÀY'), cols=CC,
      say=("Xem lại ba mươi ngày qua, nhà anh chị đang ở đâu? A, không có khoản nào lạ. B, có khoản lạ, còn nguyên. "
           "Hay C, đã lỡ tiêu, lỡ chuyển? Và nếu tối nay có người gọi xin trả lại tiền chuyển nhầm, anh chị sẽ gọi cho ai trước?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Chuyển Khoản Nhầm 10 Triệu: Không Trả Lại Bị Phạt Bao Nhiêu?'
MT = ("Chuyển khoản nhầm: bỗng dưng tài khoản có thêm 10 triệu đồng, không trả lại thì bị phạt bao nhiêu, mà trả vội thì có mất tiền không? "
      "Chị Duyên bán bún ở vùng Hải Dương cũ (nay thuộc Hải Phòng) nhận một khoản tiền lạ, ba phút sau có người gọi xin trả lại. Ba chi tiết, một vụ đã ra tòa và một phép thử 5 phút cho nhà mình. "
      "Khoản 10 triệu của chị Duyên là ví dụ giả định để minh hoạ cách tính.\n\n"
      "Gặp tiền lạ: giữ nguyên tiền, gọi tổng đài ngân hàng (số ở mặt sau thẻ hoặc trong ứng dụng chính thức) nhờ tra soát, không bấm link lạ, không đưa mã OTP. Bị dọa thì báo công an. "
      "Kênh Chứng Khoán Huy Nguyễn không bao giờ nhắn trước để hỏi tiền hay mã xác thực.\n\n"
      "Nguồn số liệu:\n"
      "• Thư viện Pháp luật: Nghị định 282/2025/NĐ-CP, Điều 18 (từ 15/12/2025, thay Nghị định 144/2021/NĐ-CP)\n"
      "• Báo Lào Cai 15/12/2026: mức phạt hành chính, Điều 176 Bộ luật Hình sự 2015, mốc 20 triệu đồng của Bộ luật Hình sự 2026 (từ 1/3/2027, theo báo này), cách xử lý khi nhận tiền lạ\n"
      "• Hiệp hội Ngân hàng Việt Nam 1/2/2023 (dẫn Bộ Công an): mức phạt khi số tiền từ 200 triệu đồng\n"
      "• CafeF 22/10/2026: Điều 579, 580 Bộ luật Dân sự; Thông tư 15/2024/TT-NHNN, tra soát tối thiểu 60 ngày\n"
      "• VietnamPlus 4/12/2026: Nghị quyết 54/2026/QH16; Tạp chí Tòa án 11/12/2026: quy định chuyển tiếp của Bộ luật Hình sự 2026\n"
      "• CafeF 29/11/2026, Báo Văn Hóa 30/11/2026: cảnh báo của Công an TP Hà Nội; Hiệp hội Ngân hàng Việt Nam 12/6/2023\n"
      "• Lần trước – Tuổi Trẻ 6/8/2026: vụ gần 500 triệu đồng ở Quảng Trị; VOV 6/8/2026: 120 triệu đồng ở Thanh Hóa\n"
      "• Thị trường Tài chính Tiền tệ 30/12/2026: ngân hàng nghỉ 1/1 tới hết 3/1/2027\n"
      "• Em tự tính trên ví dụ 10 triệu đồng, tô bún 40.000 đồng. Từng vụ xử thế nào do cơ quan chức năng xác định.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-03', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Lùi ngày được; đăng từ 1/3/2027 thì phải sửa phần luật hình sự (bộ luật mới đã áp dụng)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['chuyển khoản nhầm', 'chuyển khoản nhầm không trả lại', 'nhận tiền chuyển nhầm', 'chiếm giữ trái phép tài sản', 'Nghị định 282/2025', 'Điều 176 Bộ luật Hình sự', 'tra soát ngân hàng', 'lừa đảo chuyển nhầm tiền', 'Bộ luật Hình sự 2026', 'chứng khoán Huy Nguyễn'],
    bia_hook=['TIỀN LẠ VÀO', 'TRẢ CHO AI???'], badge='ĐỪNG VỘI CHUYỂN LẠI', bia_anh=HN,
    bia_hook_b=['GIỮ TIỀN LẠ', 'PHẠT MẤY TR?'], badge_b='CHUYỂN KHOẢN NHẦM',
    bia_hook_c=['TRẢ NGAY', 'VẪN MẤT TIỀN?'], badge_c='TỰ XEM TRONG 5 PHÚT',
    reel_hook='TIỀN LẠ VÀO TÀI KHOẢN|GIỮ BỊ PHẠT, TRẢ NGAY CŨNG MẤT???',
    fb_post=("Chuyển khoản nhầm: cố tình giữ lại có thể bị phạt 3 tới 5 triệu đồng, số tiền lớn còn có thể bị xử lý hình sự. Nhưng trả vội thì có mất tiền không?\n"
             "👉 Chị Duyên bán bún bỗng thấy tài khoản có thêm 10 triệu (ví dụ), ba phút sau có người gọi xin trả lại.\n👉 Mốc xử lý hình sự sắp đổi từ 1/3/2027.\n"
             "Ba chi tiết và một phép thử 5 phút cho nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: CHUYỂN KHOẢN NHẦM (NV1 1/1/2027). %d cảnh 3D.\n" % n3 +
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
