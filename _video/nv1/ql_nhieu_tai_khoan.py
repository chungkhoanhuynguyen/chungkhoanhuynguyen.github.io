# -*- coding: utf-8 -*-
# NV1 25/12/2026 – VIDEO DÀI kênh chính "Tài Khoản Ngân Hàng: Cho Thuê 5 Triệu, Bị Phạt 100 Triệu?" (KEY CH3112TK, lô 20261225_0203, đăng thứ Năm 31/12/2026 12:00)
# Nguồn (đã mở trang/văn bản gốc 25/12/2026):
#  - Vietnambiz 24/12/2026 (dẫn Doanh nghiệp & Kinh doanh; họp báo NHNN 23/12/2026, Vụ trưởng Vụ Thanh toán): năm 2027 DỰ KIẾN thay 4 thông tư; người mở số lượng lớn tài khoản tại nhiều nơi sẽ được mời làm rõ lý do,
#    đối chiếu số điện thoại, căn cước, VNeID, xác minh tài chính; hơn 100 triệu dân, hơn 72 triệu người trên 18 tuổi, gần 183 triệu hồ sơ khách hàng cá nhân. Bài KHÔNG nêu bao nhiêu tài khoản là nhiều.
#    Khách nghi liên quan lừa đảo: tạm dừng toàn bộ giao dịch điện tử, mời ra quầy định danh lại. Từ đầu 3/2027: hạn mức mặc định 400 triệu và thời gian chờ tối thiểu 24 giờ (Công văn 6190/NHNN-TT) khi chuyển từ hạn mức trở lên
#    tới tài khoản chưa từng nhận khoản như vậy trong 1 năm. NHNN không gọi điện, nhắn tin, email riêng cho từng khách; TT 50/2024: không gửi SMS, email có đường dẫn (trừ khi khách yêu cầu).
#  - Nghị định 340/2025/NĐ-CP (bản PDF, Cổng văn bản Chính phủ; hiệu lực 9/2/2026), Điều 30: khoản 5a mua, bán, thuê, cho thuê, mượn, cho mượn tài khoản từ 1 đến dưới 10: 100–150 triệu; khoản 6b từ 10 trở lên: 150–200 triệu;
#    khoản 10a buộc nộp số lợi bất hợp pháp; Điều 5.3: mức cho cá nhân, tổ chức gấp 2. (CafeF/VTC 12/11/2026 ghi 50–75 triệu là SAI so với văn bản gốc.) Mức cũ 40–50 triệu: Luật sư Việt Nam 8/1/2026.
#  - CafeF 15/12/2026: Nghị định 436/2026/NĐ-CP ngày 5/12/2026, hiệu lực 1/3/2027 – đóng tài khoản không giao dịch từ 3 năm VÀ (hồ sơ hết hiệu lực HOẶC chưa đối chiếu sinh trắc học).
#  - Nghị định 330/2026/NĐ-CP (hiệu lực 19/8/2026), Điều 14 – Luật sư Việt Nam 27/8/2026, Báo Lào Cai 26/8/2026: bán, cho thuê, cho mượn, tặng thông tin tài khoản số của chính mình phạt 5–10 triệu, tịch thu tiền trong tài khoản vi phạm.
#  - CafeF 1/10/2026: Điều 291 Bộ luật Hình sự – từ 20 tài khoản của người khác hoặc thu lợi từ 20 triệu; khung nặng tới 7 năm tù.
#  - CafeF (dẫn VTC News) 12/11/2026: sinh viên cho thuê khoảng 5 triệu/tháng mỗi tài khoản; một sinh viên năm 3 mở 14 tài khoản; phải giao thẻ, thông tin đăng nhập, sim.
#  - Singapore – The Star (dẫn The Straits Times) 6/4/2025: hướng dẫn mức án từ 21/8/2024; 230 người bị truy tố 8/2024–3/2025; mọi người lớn đều nhận án tù ít nhất 6 tháng; một người 23 tuổi giao 5 tài khoản, nhận 5.200 SGD, tù 19 tháng 2 tuần, phạt đúng 5.200 SGD.
# Em tự tính (python): 183/72 = 2,54 (cứ 2 người lớn khoảng 5 bộ hồ sơ; hồ sơ có thể gồm cả người dưới 18, nên chỉ là phép chia cho dễ hình dung); 100/5 = 20 tháng tiền thuê; 5 x 12 = 60 triệu.
# Anh Tùng, Quý, mẹ Tùng và sáu tài khoản là minh hoạ. Cuộc gọi giả là dựng lại thủ đoạn NHNN cảnh báo.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261225_0203'
KEY = 'CH3112TK'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HN = 'ov:Hanoi skyline night||Hanoi skyline'
SING = 'ov:Singapore skyline night||Singapore skyline'
HP = 'File:Haiphong industrial park and docks in 2015 02.jpg'
PHO = 'File:Old Quarter street scene, Hanoi (9) (38441045676).jpg'
NHA = 'File:Hoang Mai apartment complexes in 2016.jpg'
SG = 'File:Saigon at Blue Hour.jpg'
CHO = 'File:Hanoi - Vegetables for sale.jpg'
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

TUNG = 'quang'; QUY = 'thang'; ME = 'me'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('MỞ NHIỀU TÀI KHOẢN: DỰ KIẾN', 'MỜI ĐẾN LÀM RÕ LÝ DO'), cols=CC, noti=dict(gio='20:15', ngay='Thứ Năm 24/12', items=[
        ('Tin tức', 'Tóm tắt theo Vietnambiz · 24/12/2026', 'Dự kiến năm 2027: người mở số lượng lớn tài khoản được mời đến làm rõ mục đích', V_),
        ('Tin nhắn', 'Quý', 'Tùng ơi, cho mượn một cái tài khoản, tháng gửi 5 triệu', R_)]),
      say=("Anh chị đang đứng tên mấy tài khoản ngân hàng, và có nhớ hết không? "
           "Tối thứ Năm, anh Tùng, hai mươi chín tuổi, bán hàng online ở Hải Phòng, nhận hai tin gần như cùng lúc. "
           "Tin thứ nhất: năm tới, người mở quá nhiều tài khoản dự kiến được mời đến làm rõ. Tin thứ hai, từ Quý, bạn thân.")),
 dict(k='bignum', short=True, anh=HP, cap=('NHẬN 5 TRIỆU MỖI THÁNG', 'ĐỔI LẠI CÓ THỂ MẤT'), cols=CR,
      value=100000000, fmt='{:,.0f}', unit=' ĐỒNG', top='MỨC PHẠT THẤP NHẤT KHI CHO THUÊ TÀI KHOẢN', sub='Nghị định 340/2025/NĐ-CP · hiệu lực từ 9/2/2026', col=R_,
      say=("Quý trả năm triệu đồng mỗi tháng để dùng một tài khoản của Tùng. "
           "Nhưng cho thuê tài khoản, mức phạt thấp nhất đã là một trăm triệu đồng. "
           "Cuối phim có phép thử năm phút để anh chị tự soát tài khoản nhà mình.")),
 D3('pk', (TUNG, 'dienthoai', 'worried'), (ME, 'noi', 'smile'), 'TỐI THỨ NĂM 24/12 · NHÀ TÙNG, HẢI PHÒNG', ('SÁU DÒNG', 'TRONG CUỐN SỔ TAY'),
    ("Tùng lật sổ tay, ghi ra từng tài khoản mình đứng tên. Được sáu dòng. "
     "Dòng cuối cùng gắn với một chiếc sim cũ, nằm trong ngăn kéo từ hồi sinh viên. Mẹ Tùng ngồi cạnh, hỏi: làm gì mà lắm thế con?")),
 dict(k='checklist', anh=PHO, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Sáu dòng trong sổ tay', V_), ('2. Chiếc sim cũ trong ngăn kéo', V_), ('3. Một chữ trong tin của Quý', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, sáu dòng trong cuốn sổ tay. Hai, chiếc sim cũ trong ngăn kéo. "
           "Ba, một chữ trong tin nhắn của Quý.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Ai sẽ được mời đến xác minh?', cap=('NĂM 2027, NGÂN HÀNG NHÀ NƯỚC', 'DỰ KIẾN THAY 4 THÔNG TƯ'), cols=CC, moc=True, giay=dict(
        tieu_de='SIẾT ĐỊNH DANH KHÁCH HÀNG NĂM 2027', so='Họp báo 23/12/2026 · Vietnambiz 24/12/2026', dau='DỰ KIẾN', dieu=[
        ('Ai được mời', 'MỞ SỐ LƯỢNG LỚN, NHIỀU NƠI'), ('Để làm gì', 'LÀM RÕ LÝ DO MỞ'), ('Tình trạng văn bản', 'CHƯA BAN HÀNH')]),
      say=("Tin này từ đâu ra? Ngày hai mươi ba tháng Mười Hai, tại họp báo của Ngân hàng Nhà nước, Vụ trưởng Vụ Thanh toán nói về kế hoạch năm tới. "
           "Cơ quan này dự kiến thay bốn thông tư, siết lại việc định danh khách hàng, tức là xác nhận đúng người thật đứng tên tài khoản. "
           "Dự kiến nghĩa là văn bản mới chưa ban hành.")),
 dict(k='bignum', short=True, anh=NHA, cap=('CẢ NƯỚC CÓ', 'GẦN 183 TRIỆU HỒ SƠ KHÁCH'), cols=CC,
      value=183, fmt='{:,.0f}', unit=' TRIỆU HỒ SƠ', top='HỒ SƠ KHÁCH HÀNG CÁ NHÂN TẠI CÁC NGÂN HÀNG', sub='Trong khi hơn 72 triệu người trên 18 tuổi · Vietnambiz 24/12/2026', col=V_,
      say=("Vì sao lại siết? Các ngân hàng đang giữ gần một trăm tám mươi ba triệu hồ sơ khách hàng cá nhân, trong khi người trên mười tám tuổi chỉ hơn bảy mươi hai triệu. "
           "Chia cho dễ hình dung: cứ hai người lớn thì có khoảng năm bộ hồ sơ.")),
 dict(k='text', anh=CHO, cap=('NHIỀU TÀI KHOẢN', 'CHƯA PHẢI LÀ CÓ LỖI'), cols=CC,
      say=("Có nhiều tài khoản không phải là có lỗi. Người bán hàng tách tiền hàng với tiền nhà, người khác thì mở để săn quà tặng. "
           "Cái cơ quan quản lý lo là tài khoản bị kẻ lừa đảo lợi dụng.")),
 dict(k='giay', cap=('SÁU TÀI KHOẢN CỦA TÙNG', 'BỐN CÁI DÙNG, HAI CÁI QUÊN'), cols=CC, moc=True, giay=dict(
        tieu_de='SỔ TAY CỦA TÙNG (VÍ DỤ)', so='Ghi tối 24/12', dau='SỔ TAY', dieu=[
        ('1, 2. Bán hàng', 'KHÁCH TRẢ, TRẢ TIỀN HÀNG'), ('3, 4. Việc nhà', 'CHI TIÊU, ĐỂ DÀNH'), ('5. Mở lấy quà tặng', 'BỎ KHÔNG'), ('6. Mở hồi sinh viên', 'QUÊN MẬT KHẨU')]),
      say=("Xem lại sổ của Tùng. Hai tài khoản để bán hàng, hai tài khoản lo việc nhà. "
           "Cái thứ năm mở để lấy quà rồi bỏ không. Cái thứ sáu mở hồi sinh viên, mật khẩu cũng quên. "
           "Vậy sáu cái đã là quá nhiều chưa? Em giữ câu này tới lúc ghép chi tiết.")),
 dict(k='call', cap=('CUỘC GỌI SÁNG THỨ SÁU', 'CÓ THẬT LÀ NGÂN HÀNG?'), cols=CR, moc=True, call=dict(ten='Số lạ', phu='Đang gọi cho mẹ Tùng', mau=R_, loi=[
        'Cháu gọi từ ngân hàng đây cô', 'Con cô mở nhiều tài khoản quá', 'Cô đọc mã OTP để xác minh nhé']),
      say=("Sáng thứ Sáu, máy mẹ Tùng đổ chuông. Đầu dây xưng là người ngân hàng, nói con trai cô mở nhiều tài khoản quá, cần đọc mã OTP để xác minh. "
           "OTP là mã dùng một lần để duyệt giao dịch. Đọc mã ấy ra, tiền có thể đi luôn.")),
 dict(k='giay', cap=('NGÂN HÀNG NHÀ NƯỚC KHÔNG GỌI', 'KHÔNG NHẮN RIÊNG TỪNG KHÁCH'), cols=CC, moc=True, giay=dict(
        tieu_de='BA DẤU HIỆU MẠO DANH', so='Họp báo 23/12/2026 · Thông tư 50/2024/TT-NHNN', dau='CẢNH GIÁC', dieu=[
        ('Gọi điện đòi mã OTP', 'CÚP MÁY'), ('Tin nhắn có đường dẫn', 'KHÔNG BẤM'), ('Muốn kiểm tra', 'TỰ RA QUẦY, TỰ GỌI TỔNG ĐÀI')]),
      say=("Kẻ gian đi nhanh hơn thông tư. Ngân hàng Nhà nước nói rõ: họ không gọi điện, không nhắn tin hay gửi email riêng cho từng khách để báo thay đổi. "
           "Ngân hàng cũng không được gửi tin nhắn kèm đường dẫn, trừ khi khách yêu cầu. "
           "Ai gọi đòi mã OTP, anh chị cúp máy, rồi tự ra quầy hỏi.")),
 # ---- Chương 2
 D3('cf', (QUY, 'noi', 'smile'), (TUNG, 'noi', 'worried'), 'CHIỀU THỨ SÁU 25/12 · CÀ PHÊ VỈA HÈ, HẢI PHÒNG', ('"MỘT CÁI THÔI', 'THÁNG GỬI ÔNG 5 TRIỆU"'),
    ("Chiều thứ Sáu, Quý hẹn Tùng ở quán cà phê vỉa hè. Quý nói có mối làm ăn, cần một tài khoản để nhận tiền hộ. "
     "Tùng chỉ việc đưa thẻ, mật khẩu và cái sim. Mỗi tháng Quý gửi năm triệu đồng, coi như cà phê."), ch='Chương 2 – Năm triệu mỗi tháng'),
 D3('cf', (TUNG, 'dienthoai', 'worried'), (QUY, 'noi', 'smile'), 'CHIỀU THỨ SÁU 25/12 · CÀ PHÊ VỈA HÈ, HẢI PHÒNG', ('"ĐỂ TÔI', 'VỀ TÍNH ĐÃ"'),
    ("Năm triệu là gần bằng tiền Tùng trả mặt bằng kho hàng. Tùng nhìn ly cà phê, chưa gật, chỉ hẹn về nhà tính lại."), nguoc=True),
 dict(k='noti', cap=('GIÁ THUÊ ẤY CÓ THẬT', 'VÀ ĐÃ CÓ NGƯỜI DÍNH'), cols=CR, moc=True, noti=dict(gio='19:03', ngay='Thứ Năm 12/11', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 12/11/2026', 'Có sinh viên được trả khoảng 5 triệu đồng mỗi tháng cho mỗi tài khoản cho thuê', V_),
        ('Tin tức', 'Tóm tắt theo CafeF · 12/11/2026', 'Một sinh viên năm thứ ba ở Hà Nội đã mở tới 14 tài khoản', R_)]),
      say=("Mức giá ấy có thật. Hồi tháng Mười Một, báo đăng chuyện sinh viên được trả khoảng năm triệu đồng mỗi tháng cho mỗi tài khoản. "
           "Có người mới học năm thứ ba đã mở tới mười bốn cái. Tiền chạy qua những tài khoản đó là tiền của đường dây đánh bạc trên mạng.")),
 dict(k='giay', cap=('BÁN, CHO THUÊ TÀI KHOẢN', 'PHẠT 100 ĐẾN 200 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='MỨC PHẠT CHO THUÊ, MUA BÁN TÀI KHOẢN', so='Điều 30 Nghị định 340/2025/NĐ-CP · từ 9/2/2026', dau='ĐANG HIỆU LỰC', dieu=[
        ('Dưới 10 tài khoản', '100 ĐẾN 150 TRIỆU'), ('Từ 10 tài khoản trở lên', '150 ĐẾN 200 TRIỆU'), ('Tiền đã nhận', 'PHẢI NỘP LẠI')]),
      say=("Còn đây là luật đang áp dụng, từ mùng chín tháng Hai năm nay. Mua bán, cho thuê dưới mười tài khoản, phạt từ một trăm tới một trăm năm mươi triệu đồng. "
           "Từ mười tài khoản trở lên, mức phạt cao nhất là hai trăm triệu. Tiền đã nhận cũng phải nộp lại.")),
 dict(k='bars', anh=HP, cap=('20 THÁNG TIỀN THUÊ', 'MỚI BẰNG MỨC PHẠT THẤP NHẤT'), cols=CR, moc=True,
      top='TRIỆU ĐỒNG · EM TỰ TÍNH TỪ 5 TRIỆU/THÁNG',
      bars=[('Thuê 1 tháng', 5, G_, '5 TRIỆU'), ('Thuê 1 năm', 60, V_, '60 TRIỆU'), ('Phạt thấp nhất', 100, R_, '100 TRIỆU')],
      say=("Điều này nghĩa là gì với túi tiền? Cho thuê đủ một năm được sáu mươi triệu. Phải hai mươi tháng tiền thuê mới bằng mức phạt thấp nhất. "
           "Mà tiền thuê đã nhận thì cũng không giữ được.")),
 dict(k='giay', cap=('CÒN MỘT NGHỊ ĐỊNH NỮA', 'VÀ CẢ BỘ LUẬT HÌNH SỰ'), cols=CC, moc=True, giay=dict(
        tieu_de='HAI VĂN BẢN KHÁC CŨNG ĐỤNG TỚI', so='Luật sư Việt Nam 27/8/2026 · CafeF 1/10/2026', dau='ĐANG HIỆU LỰC', dieu=[
        ('Nghị định 330/2026, an ninh mạng', '5 ĐẾN 10 TRIỆU, TỊCH THU TIỀN'), ('Gom từ 20 tài khoản người khác', 'CÓ THỂ XỬ LÝ HÌNH SỰ'), ('Khung nặng nhất', 'TỚI 7 NĂM TÙ')]),
      say=("Nhiều người nghe nói chỉ phạt từ năm triệu tới mười triệu đồng. Đúng là có mức ấy, ở nghị định về an ninh mạng, kèm tịch thu tiền trong tài khoản. "
           "Áp văn bản nào là do cơ quan xử lý, đừng đem mức nhẹ ra đánh cược. "
           "Còn gom từ hai mươi tài khoản của người khác, hoặc thu lợi từ hai mươi triệu đồng, đã có thể bị xử lý hình sự.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Singapore: năm tài khoản, mười chín tháng tù', cap=('SINGAPORE: GIAO 5 TÀI KHOẢN', 'TÙ 19 THÁNG 2 TUẦN'), cols=CR, moc=True, giay=dict(
        tieu_de='CHUYỆN Ở SINGAPORE', so='The Star, dẫn The Straits Times, 6/4/2025', dau='NƯỚC KHÁC', dieu=[
        ('Người đứng tên', '23 TUỔI, GIAO 5 TÀI KHOẢN'), ('Tiền nhận được', '5.200 ĐÔ LA SINGAPORE'), ('Án', 'TÙ 19 THÁNG 2 TUẦN'), ('Phạt thêm', '5.200 ĐÔ LA SINGAPORE')]),
      say=("Nhìn sang Singapore. Một thanh niên hai mươi ba tuổi giao năm tài khoản cho người lạ trên mạng, nhận năm nghìn hai trăm đô la Singapore. "
           "Tòa tuyên mười chín tháng hai tuần tù, phạt thêm đúng bằng số tiền đã nhận.")),
 dict(k='text', anh=SING, cap=('230 NGƯỜI BỊ TRUY TỐ', 'NGƯỜI LỚN ĐỀU TỪ 6 THÁNG TÙ'), cols=CR,
      say=("Từ tháng Tám năm hai nghìn không trăm hai mươi tư tới tháng Ba năm sau, bên đó truy tố hai trăm ba mươi người giao tài khoản như vậy. "
           "Người lớn nào cũng nhận án tù ít nhất sáu tháng.")),
 dict(k='checklist', anh=SG, cap=('TA SO VỚI SINGAPORE', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: rủ rê qua mạng xã hội', V_), ('Giống: trả tiền người đứng tên', V_), ('Khác: họ xử tù từ 6 tháng', G_), ('Khác: ta phạt tiền trước', G_)],
      say=("Hai điểm giống: kẻ gian đều rủ rê qua mạng, và đều trả tiền cho người đứng tên. "
           "Hai điểm khác: bên đó, người lớn bị truy tố đợt ấy đều đi tù. Còn ở ta, chưa tới mức hình sự thì phạt tiền, nhưng tiền phạt tính bằng trăm triệu.")),
 D3('nh', (TUNG, 'noi', 'worried'), (ME, 'noi', 'worried'), 'SÁNG THỨ HAI 28/12 · QUẦY GIAO DỊCH', ('"EM MUỐN HỎI', 'MẤY TÀI KHOẢN CŨ"'),
    ("Sáng thứ Hai, Tùng chở mẹ ra quầy giao dịch, mang theo căn cước và cuốn sổ tay. "
     "Mẹ kể chuyện cuộc gọi hôm trước, cô giao dịch dặn ngay: tổng đài hỏi mã thì cô cứ cúp máy."), nv=True),
 D3('nh', (TUNG, 'dienthoai', 'worried'), (ME, 'noi', 'smile'), 'SÁNG THỨ HAI 28/12 · QUẦY GIAO DỊCH', ('"TÀI KHOẢN NÀY', 'ANH CÒN DÙNG KHÔNG Ạ?"'),
    ("Tới tài khoản mở hồi sinh viên, đúng ở ngân hàng này, cô giao dịch dừng tay, nhìn màn hình rồi hỏi: tài khoản này anh còn dùng không ạ? "
     "Tùng ngập ngừng. Chiếc sim vẫn nằm trong ngăn kéo ở nhà."), nguoc=True, nv=True),
 D3('cf', (TUNG, 'noi', 'worried'), None, 'TRƯA THỨ HAI 28/12 · CÀ PHÊ VỈA HÈ, HẢI PHÒNG', ('BA CÂU HỎI', 'Ở CUỐI CUỐN SỔ TAY'),
    ("Trưa đó Tùng ngồi một mình, viết ba câu cuối sổ. Sáu tài khoản đã là quá nhiều? "
     "Nếu bị mời, người ta sẽ soi cái gì? Và với Quý, chỉ một cái, chỉ vài tháng, có sao đâu?")),
 # ---- Chương 4
 D3('vp', HUY, (TUNG, 'noi', 'worried'), 'CHIỀU THỨ BA 29/12 · VĂN PHÒNG', ('"EM CÓ SÁU TÀI KHOẢN', 'EM CÓ BỊ MỜI KHÔNG ANH?"'),
    ("Chiều thứ Ba, Tùng gặp em ở văn phòng, đặt cuốn sổ lên bàn, hỏi thẳng: em có sáu tài khoản, có bị mời lên không anh? "
     "Em bảo Tùng đặt ba câu hỏi cạnh ba chi tiết, theo đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (TUNG, 'noi', 'worried'), 'CHI TIẾT 1 · SÁU DÒNG TRONG SỔ TAY', ('CHI TIẾT 1: CHƯA CÓ CON SỐ', 'BAO NHIÊU LÀ QUÁ NHIỀU'),
    ("Chi tiết một, sáu dòng trong sổ. Tới hôm nay, Ngân hàng Nhà nước chưa công bố con số nào là quá nhiều. Họ chỉ nói mở số lượng lớn ở nhiều nơi. "
     "Ai nói chắc với anh chị năm cái hay mười cái là bị mời, thì người đó đang đoán. "
     "Điều đã rõ là họ sẽ hỏi lý do. Bốn dòng đầu của Tùng trả lời được ngay. Hai dòng cuối thì chưa."), nguoc=True),
 D3('vp', HUY, (TUNG, 'noi', 'worried'), 'CHI TIẾT 2 · CHIẾC SIM CŨ', ('CHI TIẾT 2: ĐỐI CHIẾU 3 THỨ', 'SỐ MÁY, CĂN CƯỚC, VNEID'),
    ("Chi tiết hai, chiếc sim cũ. Khi được mời, ngân hàng sẽ đối chiếu ba thứ: số điện thoại, căn cước, và VNeID, tức ứng dụng định danh của Bộ Công an. "
     "Họ còn xác minh thông tin tài chính, theo quy định chống rửa tiền, tức là chống biến tiền bẩn thành tiền sạch. "
     "Số điện thoại bỏ không từ lâu là chỗ dễ lệch nhất. Nếu sim đã bị thu hồi, sang tay người khác, mã duyệt giao dịch có thể rơi vào máy người lạ."), nguoc=True),
 dict(k='giay', cap=('NGHI LIÊN QUAN LỪA ĐẢO', 'DỪNG HẾT GIAO DỊCH QUA MẠNG'), cols=CR, moc=True, giay=dict(
        tieu_de='HAI KIỂU ĐƯỢC MỜI RA QUẦY', so='Họp báo 23/12/2026 · Vietnambiz 24/12/2026', dau='KẾ HOẠCH 2027', dieu=[
        ('Mở nhiều tài khoản', 'LÀM RÕ LÝ DO, ĐỐI CHIẾU'), ('Nghi liên quan lừa đảo', 'TẠM DỪNG GIAO DỊCH ĐIỆN TỬ'), ('Muốn dùng lại', 'RA QUẦY ĐỊNH DANH LẠI')]),
      say=("Theo kế hoạch, có hai kiểu được mời. Có báo ghi việc mời người mở nhiều tài khoản cũng gắn với dấu hiệu nghi lừa đảo, nên còn chờ văn bản. Mở nhiều tài khoản thì tới nói rõ lý do. "
           "Còn thuộc diện nghi liên quan lừa đảo thì ngân hàng tạm dừng toàn bộ giao dịch qua mạng, cho tới khi khách ra quầy định danh lại. "
           "Với người bán hàng online như Tùng, dừng một ngày là mất một ngày bán.")),
 D3('vp', HUY, (TUNG, 'noi', 'worried'), 'CHI TIẾT 3 · MỘT CHỮ TRONG TIN CỦA QUÝ', ('CHI TIẾT 3: CHỮ "MƯỢN"', 'CŨNG PHẠT 100 ĐẾN 150 TRIỆU'),
    ("Chi tiết ba, một chữ trong tin của Quý: mượn. Quý không nói thuê, không nói bán. "
     "Nhưng nghị định liệt kê đủ sáu việc: mua, bán, thuê, cho thuê, mượn, cho mượn. Chỉ một tài khoản, mức phạt vẫn từ một trăm tới một trăm năm mươi triệu đồng. "
     "Người mượn bị phạt, người cho mượn cũng bị phạt."), nguoc=True),
 D3('vp', HUY, (TUNG, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA TÙNG', ('CÓ THỂ ĐƯỢC MỜI', 'NHƯNG KHÔNG PHẢI BỊ PHẠT'),
    ("Vậy em trả lời thẳng Tùng. Sáu tài khoản có thể được mời, cũng có thể không, vì chưa có ngưỡng. "
     "Được mời là để giải thích, tự nó chưa phải bị phạt. Cái bị phạt là đưa tài khoản cho người khác dùng. "
     "Dọn trước cho gọn thì hôm nào được mời, Tùng nói năm phút là xong.")),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba việc cho cuốn sổ tay', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO TÀI KHOẢN BỎ KHÔNG'), cols=CC, moc=True,
      cards=[('ĐÓNG BỚT', 'Rút hết số dư ra trước', 'Xin giấy xác nhận đã đóng'), ('GIỮ, CẬP NHẬT', 'Đổi sang 1 số đang dùng', 'Mang căn cước ra quầy'), ('GIỮ NGUYÊN, GHI SỔ', 'Mỗi tài khoản ghi 1 việc', 'Bỏ 3 năm có thể bị đóng')],
      say=("Em không chọn thay Tùng. Một, đóng bớt cái không dùng, nhớ rút hết số dư, hỏi rõ phí, xin xác nhận đã đóng. "
           "Hai, giữ lại thì ra quầy đổi về số điện thoại đang dùng. "
           "Ba, giữ nguyên thì ghi rõ mỗi cái dùng việc gì. Nhưng từ mùng một tháng Ba, tài khoản ba năm không giao dịch, lại có giấy tờ hết hạn hoặc chưa đối chiếu khuôn mặt, ngân hàng có thể đóng.")),
 dict(k='chat', cap=('"CẢ HAI ĐỨA', 'CÙNG BỊ PHẠT ĐẤY"'), cols=CC, moc=True, chat=dict(ten='Quý', tv='Đang hoạt động', gio='20:32', mau=V_, msgs=[
        ('Quý', 'Sao rồi, cho mượn được chưa?'), ('me', 'Không được Quý ơi. Cho mượn cũng phạt từ 100 triệu'), ('me', 'Người mượn cũng bị. Ông hỏi lại cái mối ấy đi')]),
      say=("Tối thứ Ba, Tùng nhắn lại cho Quý: không được đâu, cho mượn cũng phạt từ một trăm triệu, mà người mượn cũng bị. "
           "Ông xem lại cái mối ấy đi.")),
 dict(k='checklist', ch='Phép thử cho tài khoản nhà mình', anh=PHO, cap=('PHÉP THỬ 5 PHÚT', 'VIẾT RA TỪNG TÀI KHOẢN'), cols=CC, moc=True,
      items=[('A. Cái nào cũng rõ việc', G_), ('B. Có cái quên hoặc sim cũ', V_), ('C. Có cái người khác đang cầm', R_)],
      say=("Phép thử cho nhà mình: lấy tờ giấy, viết ra từng tài khoản mình đứng tên, cạnh đó ghi dùng làm gì, số điện thoại nào. "
           "A, cái nào cũng rõ việc, đúng số đang dùng: yên tâm. B, có cái bỏ quên hoặc gắn sim cũ: tuần này ra quầy xử lý. "
           "C, có cái người khác đang cầm: báo ngân hàng khóa ngay, rồi trình báo công an.")),
 dict(k='checklist', anh=NHA, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRONG NĂM 2027'), cols=CC, moc=True,
      items=[('4 thông tư mới có nêu số nào', V_), ('Hạn mức 400 triệu, chờ 24 giờ', V_), ('Mốc 1/3: tài khoản bỏ 3 năm', V_)],
      say=("Ba điều nên theo dõi. Một, bốn thông tư mới có nêu con số nào về lượng tài khoản. "
           "Hai, từ đầu tháng Ba, ai không đăng ký thì khoản chuyển từ bốn trăm triệu tới người nhận mới sẽ phải chờ ít nhất hai mươi bốn giờ. "
           "Ba, cũng từ mùng một tháng Ba, tài khoản bỏ không ba năm mà hồ sơ chưa cập nhật thì có thể bị đóng.")),
 D3('pk', (TUNG, 'noi', 'relief'), (ME, 'noi', 'smile'), 'KẾT · TỐI THỨ TƯ 30/12 · NHÀ TÙNG', ('SÁU DÒNG', 'CÒN LẠI BỐN'),
    ("Tối thứ Tư, sau khi ra quầy đóng hai tài khoản bỏ không, Tùng gạch hai dòng cuối trong sổ. Mẹ dán cạnh điện thoại bàn một mẩu giấy: ai hỏi mã thì cúp máy."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TÀI KHOẢN NHÀ ANH CHỊ'), cols=CC,
      say=("Viết ra giấy rồi, tài khoản nhà anh chị đang ở nhóm nào? A, cái nào cũng rõ việc. B, có cái bỏ quên. Hay C, có cái người khác đang cầm? "
           "Nếu là B, anh chị sẽ đóng bớt hay giữ lại?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Tài Khoản Ngân Hàng: Cho Thuê 5 Triệu, Bị Phạt 100 Triệu?'
MT = ("Người mở quá nhiều tài khoản ngân hàng dự kiến được mời đến làm rõ lý do – Ngân hàng Nhà nước nêu kế hoạch cho năm 2027 tại họp báo ngày 23/12/2026. Bao nhiêu là nhiều, mình có thuộc diện đó, và bán, cho thuê tài khoản bị phạt bao nhiêu theo quy định đang hiệu lực? "
      "Anh Tùng, 29 tuổi, bán hàng online ở Hải Phòng, đứng tên sáu tài khoản và nhận một lời đề nghị từ bạn thân. Ba chi tiết và một phép thử 5 phút cho tài khoản nhà mình. "
      "Sổ tay và số tiền của anh Tùng là ví dụ giả định.\n\n"
      "Cảnh giác mạo danh: Ngân hàng Nhà nước không gọi điện, nhắn tin hay gửi email riêng cho từng khách hàng; không đọc mã OTP cho bất kỳ ai.\n\n"
      "Nguồn số liệu:\n"
      "• Vietnambiz 24/12/2026: họp báo Ngân hàng Nhà nước ngày 23/12/2026 (kế hoạch thay 4 thông tư, hồ sơ khách hàng, hạn mức 400 triệu và thời gian chờ 24 giờ, cảnh báo mạo danh, Thông tư 50/2024/TT-NHNN)\n"
      "• Cổng văn bản Chính phủ: Nghị định 340/2025/NĐ-CP, Điều 30 (hiệu lực 9/2/2026)\n"
      "• CafeF 15/12/2026: Nghị định 436/2026/NĐ-CP (5/12/2026, hiệu lực 1/3/2027) – đóng tài khoản không giao dịch từ 3 năm khi hồ sơ hết hiệu lực hoặc chưa đối chiếu sinh trắc học\n"
      "• Luật sư Việt Nam 27/8/2026: Nghị định 330/2026/NĐ-CP về xử phạt trong lĩnh vực an ninh mạng\n"
      "• CafeF 1/10/2026: Điều 291 Bộ luật Hình sự; CafeF 12/11/2026: giá thuê tài khoản, trường hợp sinh viên\n"
      "• Singapore: The Star (dẫn The Straits Times) 6/4/2025\n"
      "• Em tự tính: 183 triệu hồ sơ chia 72 triệu người trên 18 tuổi, khoảng 2,5 (chỉ để dễ hình dung); 100 triệu chia 5 triệu là 20 tháng\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-31', gio_goi_y='12:00', gio='12:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Trước khi đăng kiểm lại: NHNN đã công bố dự thảo hoặc thông tư mới có nêu NGƯỠNG số tài khoản chưa; NĐ 340/2025 có bị sửa không.',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['tài khoản ngân hàng', 'mở nhiều tài khoản ngân hàng', 'cho thuê tài khoản ngân hàng', 'bán tài khoản ngân hàng', 'phạt cho thuê tài khoản ngân hàng', 'Nghị định 340/2025/NĐ-CP', 'xác minh tài khoản ngân hàng', 'định danh khách hàng', 'mã OTP lừa đảo', 'chứng khoán Huy Nguyễn'],
    bia_hook=['CÓ 5 TRIỆU', 'MẤT 100TR?'], badge='TÀI KHOẢN NGÂN HÀNG', bia_anh=HN,
    bia_hook_b=['MẤY TÀI KHOẢN', 'LÀ QUÁ NHIỀU?'], badge_b='DỰ KIẾN NĂM 2027',
    bia_hook_c=['183 TRIỆU', 'HỒ SƠ KHÁCH?'], badge_c='HỌP BÁO 23/12/2026',
    reel_hook='MỞ NHIỀU TÀI KHOẢN NGÂN HÀNG|CÓ BỊ MỜI LÊN KHÔNG???',
    fb_post=("Người mở số lượng lớn tài khoản tại nhiều ngân hàng dự kiến được mời đến làm rõ lý do – kế hoạch năm 2027 Ngân hàng Nhà nước nêu tại họp báo 23/12.\n"
             "👉 Bao nhiêu tài khoản là nhiều?\n👉 Cho thuê tài khoản lấy 5 triệu mỗi tháng, mức phạt đang áp dụng là bao nhiêu?\n"
             "Chuyện anh Tùng bán hàng online và một phép thử 5 phút.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: NHIỀU TÀI KHOẢN NGÂN HÀNG (NV1 25/12/2026). %d cảnh 3D.\n" % n3 +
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
