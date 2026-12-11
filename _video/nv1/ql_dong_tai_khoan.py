# -*- coding: utf-8 -*-
# NV1 12/12/2026 – VIDEO DÀI kênh chính "256,7 triệu tài khoản, 3 năm im lặng: tài khoản nào bị đóng?" (KEY CH1612TK, đăng 16/12/2026 10:00)
# Lý do chọn: Nghị định 436/2026/NĐ-CP (ký 5/12/2026, hiệu lực 1/3/2027) sửa NĐ 52/2024 – ngân hàng được đóng tài khoản thanh toán
#   không phát sinh giao dịch từ 3 năm trở lên (kèm điều kiện). Góc túi tiền: thẻ lương công ty cũ, tài khoản của bố mẹ già, tiền còn lại đi đâu.
# Nguồn (đã mở trang gốc 12/12/2026):
#  - Thị trường Tài chính Tiền tệ 11/12/2026 + 8/12/2026; CafeF 8/12/2026; VCCI 8/12/2026; An ninh Thủ đô 8/12/2026; Báo Lào Cai 8/12/2026;
#    Cổng PBGDPL Cần Thơ 9/12/2026: NĐ 436/2026/NĐ-CP ban hành 5/12/2026, hiệu lực 1/3/2027, sửa Điều 12 NĐ 52/2024:
#    đóng theo thỏa thuận trước bằng văn bản; KHÔNG có thỏa thuận -> chỉ được đóng khi (i) không phát sinh giao dịch từ 03 năm trở lên VÀ
#    (ii) giấy tờ trong hồ sơ mở tài khoản hết hiệu lực/hết thời hạn HOẶC khách hàng chưa đối chiếu khớp đúng sinh trắc học.
#    Số dư: người thụ hưởng hợp pháp đã được thông báo mà không đến nhận -> ngân hàng tiếp tục theo dõi để trả lại khi có yêu cầu, hoặc xử lý theo pháp luật.
#    Ví điện tử: phải thu thập, đối chiếu sinh trắc học chủ ví; duy trì số dư tài khoản đảm bảo thanh toán; vi phạm có thể bị thu hồi giấy phép;
#    (mức vốn 50 tỷ đã có từ NĐ 52/2024 – không đưa vào phim).
#    Lào Cai/ANTĐ 8/12: đóng tài khoản không cho phép ngân hàng tự ý giữ tiền; chủ tài khoản nên kiểm tra phí quản lý để biết số dư thật.
#  - LuatVietnam (văn bản NĐ 52/2024, Điều 12 bản gốc): đóng khi chủ yêu cầu, chết, tổ chức chấm dứt, vi phạm, thỏa thuận trước, trường hợp khác theo luật.
#  - VnEconomy 4/6/2026 (dự thảo): NHNN thuyết minh – nhiều tài khoản không còn nhu cầu; có tài khoản nặc danh, mạo danh, mở bằng giấy tờ giả (bài còn nhắc giấy tờ cũ – không đưa vào để khỏi lộ manh mối 2);
#    Mỹ: không giao dịch 3–5 năm có thể coi là không hoạt động.
#  - VietnamFinance 23/9/2026 (số NHNN): gần 256,7 triệu tài khoản thanh toán cá nhân cuối tháng 6/2026, cao kỷ lục.
#  - Nhân Dân 5/3/2026 (Cục Thống kê): dân số trung bình 2025 là 102,3 triệu người.
#  - VietnamPlus 6/10/2026: 88,96% người trưởng thành có tài khoản cuối 2025 (Phó Vụ trưởng Vụ Thanh toán NHNN phát biểu).
#  - CafeF 9/12/2026 (theo Thời báo Ngân hàng, Vụ Thanh toán): đến đầu tháng 10/2026 đối chiếu sinh trắc học hơn 174 triệu hồ sơ khách hàng cá nhân.
#  - Lần trước: SGGP 25/12/2024 – từ 1/1/2025 theo TT 17/2024 và 18/2024, chưa cập nhật sinh trắc học và giấy tờ hợp lệ thì tạm dừng giao dịch trực tuyến,
#    rút/chuyển tại ATM; CMND hết giá trị sử dụng sau 31/12/2024; từ 7/2024 số vụ lừa đảo giảm khoảng 50%, tài khoản nhận tiền lừa đảo giảm trên 70% (NHNN).
#    VCCI 27/12/2024 (Vụ Thanh toán, theo VietnamFinance): đến 13/12/2024 có 66,6 triệu hồ sơ khách hàng cá nhân đã đối chiếu sinh trắc học.
#    Diễn đàn Doanh nghiệp 14/8/2025 (NHNN): đến 30/7/2025 hơn 120,9 triệu hồ sơ khách hàng cá nhân.
# Em tự tính (đã bỏ phép chia 256,7/102,3 khỏi phim):
#   14/12/2026 -> 1/3/2027 = 77 ngày (khoảng 2,5 tháng); thẻ lương Hiền giao dịch cuối 8/2022 -> đủ 3 năm từ 8/2025.
# Hiền, Toàn, Bống, ông Tư là nhân vật hư cấu; số dư các tài khoản trong truyện là ví dụ giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261212_0102'
KEY = 'CH1612TK'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('3 NĂM IM LẶNG', 'NGÂN HÀNG ĐƯỢC ĐÓNG?'), cols=CR, noti=dict(gio='21:05', ngay='Thứ Ba 8/12', items=[
        ('Tin tức', 'Tóm tắt theo An ninh Thủ đô · 8/12/2026', 'Tài khoản không phát sinh giao dịch từ 3 năm trở lên có thể bị ngân hàng đóng', R_),
        ('Tin tức', 'Tóm tắt theo An ninh Thủ đô · 8/12/2026', 'Nghị định 436/2026/NĐ-CP có hiệu lực từ 1/3/2027', V_)]),
      say=("Trong ví anh chị có tấm thẻ ngân hàng nào nằm im mấy năm nay không? "
           "Tối thứ Ba, Hiền đọc được tin: theo nghị định mới, ngân hàng được đóng tài khoản thanh toán chưa phát sinh giao dịch nào trong ba năm trở lên. "
           "Nghị định có hiệu lực từ ngày mùng một tháng ba năm hai nghìn không trăm hai mươi bảy.")),
 dict(k='bignum', short=True, anh=HN, cap=('256,7 TRIỆU TÀI KHOẢN', 'NHIỀU HƠN SỐ DÂN'), cols=CR,
      value=256.7, fmt='{:,.1f}', unit=' TRIỆU', top='TÀI KHOẢN THANH TOÁN CÁ NHÂN · CUỐI 6/2026',
      sub='Số NHNN, theo VietnamFinance 23/9/2026', col=R_,
      say=("Cú lật đầu tiên nằm ở quy mô. Cuối tháng sáu năm nay, cả nước có gần hai trăm năm mươi sáu phẩy bảy triệu tài khoản thanh toán cá nhân, cao nhất từ trước tới nay. "
           "Trong khi dân số chỉ hơn một trăm triệu người. Nghĩa là nhiều người đang có hơn một tài khoản. "
           "Vậy trong hai trăm năm mươi sáu triệu ấy, bao nhiêu cái đang nằm quên trong ví?")),
 D3('pk', ('trang', 'dienthoai', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ BA · PHÒNG KHÁCH', ('THẺ LƯƠNG CÔNG TY CŨ', 'NẰM TRONG VÍ TỪ 2022'),
    ("Em, Huy Nguyễn, kể anh chị nghe chuyện nhà chị Hiền ở Hà Nội. Hiền bốn mươi tư tuổi, làm văn phòng, chồng là anh Toàn, con gái Bống học lớp chín. "
     "Đọc tin xong, Hiền lục ví, rút ra tấm thẻ lương của công ty cũ. Chị nghỉ ở đó từ tháng tám năm hai nghìn không trăm hai mươi hai, từ đó chưa rút đồng nào.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Buổi quét khuôn mặt 12/2024', V_), ('2. Tờ chứng minh 9 số của ông Tư', V_), ('3. Câu "đóng là mất trắng"', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, buổi tối tháng mười hai năm hai nghìn không trăm hai mươi tư, Hiền xếp hàng ở ngân hàng để quét khuôn mặt cho mọi tài khoản của mình. "
           "Hai, tờ chứng minh nhân dân chín số mà bố chị, ông Tư, vẫn kẹp trong cuốn sổ ngân hàng. Ba, câu ông Tư nói qua điện thoại: đóng là mất trắng.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Ba tài khoản nằm quên', cap=('NHÀ HIỀN CÓ MẤY', 'TÀI KHOẢN ĐANG NGỦ?'), cols=CC, moc=True, giay=dict(
        tieu_de='CÁC TÀI KHOẢN NHÀ HIỀN (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để kể', dau='VÍ DỤ', dieu=[
        ('Thẻ lương công ty cũ của Hiền', 'GIAO DỊCH CUỐI 8/2022'), ('Tài khoản bán lúa của ông Tư', 'GIAO DỊCH CUỐI 2021'), ('Tài khoản mẹ mở hộ Bống', 'BỐNG VẪN DÙNG HẰNG THÁNG'), ('Số dư ông Tư nhớ', 'KHOẢNG 3 TRIỆU')]),
      say=("Hiền lấy giấy ra ghi. Thẻ lương cũ, giao dịch cuối năm hai nghìn không trăm hai mươi hai, còn chừng hơn một triệu. "
           "Tài khoản của bố chị ở quê, mở để nhận tiền bán lúa, ông nhớ còn khoảng ba triệu đồng. Riêng tài khoản mẹ mở hộ Bống thì Bống vẫn tự quét mã mua sách hằng tháng.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'worried'), 'TỐI THỨ BA · PHÒNG KHÁCH', ('"VÀI TRIỆU THÔI', 'ĐÓNG THÌ ĐÓNG"'),
    ("Toàn cười: vài triệu thôi, đóng thì đóng, bận tâm làm gì. Hiền không cười. "
     "Chị nghĩ đến bố. Ông bảy mươi mốt tuổi, chưa từng cài ứng dụng ngân hàng.")),
 dict(k='call', cap=('"ĐÓNG LÀ MẤT TRẮNG,', 'BỐ BIẾT MÀ"'), cols=CR, moc=True, call=dict(ten='Bố', phu='Đang gọi', mau=R_, loi=[
        'Tiền trong đó là tiền bán lúa', 'Ngân hàng đóng là mất trắng, bố biết mà']),
      say=("Tối thứ Tư, ông Tư gọi lên. "
           "Ông bảo tiền trong đó là tiền bán lúa, ngân hàng mà đóng tài khoản là mất trắng. Chính Hiền cũng chưa chắc.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Nghị định nói gì', cap=('NGHỊ ĐỊNH 436/2026', 'HIỆU LỰC 1/3/2027'), cols=CC, moc=True, giay=dict(
        tieu_de='NGHỊ ĐỊNH 436/2026/NĐ-CP', so='Ký ngày 5/12/2026 · theo Cổng PBGDPL Cần Thơ 9/12/2026', dau='TIN THẬT', dieu=[
        ('Sửa đổi', 'NGHỊ ĐỊNH 52/2024 VỀ THANH TOÁN'), ('Điểm mới về tài khoản', 'ĐÓNG KHI IM 3 NĂM, KÈM ĐIỀU KIỆN'), ('Ngày có hiệu lực', '1/3/2027')]),
      say=("Nghị định này số bốn trăm ba mươi sáu, ký ngày mùng năm tháng mười hai, sửa nghị định năm mươi hai về thanh toán không dùng tiền mặt. "
           "Điểm nhiều người để ý nhất là chuyện đóng tài khoản ba năm im lặng. Nhưng câu chữ đầy đủ của điều khoản dài hơn tiêu đề báo nhiều, em để dành đến chương năm đọc kỹ.")),
 dict(k='noti', cap=('VÍ ĐIỆN TỬ KHÔNG QUÉT MẶT', 'CÓ THỂ MẤT GIẤY PHÉP'), cols=CC, moc=True, noti=dict(gio='12:10', ngay='Thứ Năm 10/12', items=[
        ('Tin tức', 'Tóm tắt theo VCCI · 8/12/2026', 'Ví điện tử không đối chiếu sinh trắc học chủ ví có thể bị thu hồi giấy phép', V_),
        ('Tin tức', 'Tóm tắt theo VCCI · 8/12/2026', 'Không duy trì đủ số dư tài khoản đảm bảo thanh toán cũng có thể bị thu hồi', G_)]),
      say=("Trưa thứ Năm, Hiền đọc thêm. Nghị định còn bổ sung chuyện thu hồi giấy phép ví điện tử. "
           "Đơn vị nào không đối chiếu sinh trắc học chủ ví, tức là khớp khuôn mặt với dữ liệu căn cước, hoặc không giữ đủ tiền đảm bảo ở ngân hàng, có thể bị thu hồi giấy phép.")),
 dict(k='chat', cap=('"SAO TỰ DƯNG', 'LẠI ĐÓNG TÀI KHOẢN?"'), cols=CC, moc=True, chat=dict(ten='Anh Toàn', tv='Đang hoạt động', gio='12:30', mau=V_, msgs=[
        ('me', 'Sao tự dưng lại cho đóng tài khoản của dân hả anh?'),
        ('Anh Toàn', 'Chắc ngân hàng muốn bớt chi phí thôi')]),
      say=("Hiền nhắn hỏi chồng: sao tự dưng lại cho ngân hàng đóng tài khoản của dân? "
           "Toàn trả lời, chắc ngân hàng muốn bớt chi phí. Hiền chưa tin.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Cú lật: nhắm vào ai?', cap=('LUẬT CŨ: KHÔNG CÓ', 'ĐƯỜNG ĐÓNG VÌ IM LẶNG'), cols=CC, moc=True, giay=dict(
        tieu_de='ĐÓNG TÀI KHOẢN THEO NGHỊ ĐỊNH 52/2024 (BẢN GỐC)', so='Điều 12, theo LuatVietnam', dau='LUẬT CŨ', dieu=[
        ('Chủ tài khoản yêu cầu', 'ĐÃ XONG NGHĨA VỤ'), ('Chủ tài khoản qua đời', 'HOẶC BỊ TUYÊN BỐ ĐÃ CHẾT'), ('Vi phạm, thỏa thuận trước', 'HOẶC LUẬT KHÁC QUY ĐỊNH')]),
      say=("Cú lật ở đây. Theo bản gốc nghị định năm mươi hai, ngân hàng chỉ đóng tài khoản khi chủ tài khoản yêu cầu, qua đời, vi phạm, hoặc đã thỏa thuận trước. "
           "Chưa có dòng nào cho tài khoản chỉ đơn giản là nằm im.")),
 dict(k='noti', cap=('NHNN: CÓ TÀI KHOẢN', 'MẠO DANH, GIẤY TỜ GIẢ'), cols=CR, moc=True, noti=dict(gio='21:30', ngay='Thứ Năm 10/12', items=[
        ('Tin tức', 'Tóm tắt theo VnEconomy · 4/6/2026', 'NHNN: có tài khoản nặc danh, mạo danh, mở bằng giấy tờ giả', R_),
        ('Tin tức', 'Tóm tắt theo VnEconomy · 4/6/2026', 'Ở Mỹ, tài khoản không giao dịch 3–5 năm có thể bị coi là không hoạt động', V_)]),
      say=("Tối đó Hiền tìm được lời thuyết minh của Ngân hàng Nhà nước từ hồi dự thảo. Lý do không chỉ là khách hết nhu cầu. "
           "Có những tài khoản nặc danh, tài khoản mạo danh, mở bằng giấy tờ giả. Mốc ba năm được tham khảo từ nước ngoài, như Mỹ.")),
 D3('pk', ('trang', 'dienthoai', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ NĂM · PHÒNG KHÁCH', ('MỘT LÝ DO:', 'TÀI KHOẢN MẠO DANH'),
    ("Hiền đọc to cho chồng nghe. Một lý do là tài khoản mạo danh. Nhưng điều luật không phân biệt ai đứng sau, tài khoản vài triệu tiền lúa của người già cũng xét theo cùng điều kiện. "
     "Nhưng Hiền vẫn chưa biết ba tài khoản trong nhà rơi vào loại nào.")),
 # ---- Chương 4
 dict(k='noti', ch='Chương 4 – Lần trước: hạn chót 1/1/2025', cap=('1/1/2025: CHƯA QUÉT MẶT', 'DỪNG CHUYỂN TIỀN ONLINE'), cols=CR, moc=True, noti=dict(gio='08:30', ngay='Chủ nhật 13/12', items=[
        ('Tin tức', 'Tóm tắt theo SGGP · 25/12/2024', 'Từ 1/1/2025, chưa cập nhật sinh trắc học và giấy tờ hợp lệ thì tạm dừng giao dịch trực tuyến, rút tiền ATM', R_),
        ('Tin tức', 'Tóm tắt theo SGGP · 25/12/2024', 'NHNN: từ 7/2024, số vụ lừa đảo giảm khoảng 50% so với các tháng đầu năm', V_)]),
      say=("Lần trước cả nước xếp hàng vì tài khoản là cuối năm hai nghìn không trăm hai mươi tư. Hạn chót là ngày mùng một tháng một năm hai nghìn không trăm hai mươi lăm. "
           "Theo hai thông tư của Ngân hàng Nhà nước, ai chưa cập nhật sinh trắc học và giấy tờ hợp lệ thì bị tạm dừng chuyển tiền trực tuyến và rút tiền ở cây ATM.")),
 dict(k='bars', anh=HCM, cap=('HỒ SƠ CÁ NHÂN ĐÃ QUÉT MẶT', 'TRƯỚC VÀ SAU HẠN CHÓT'), cols=CC, moc=True,
      top='HỒ SƠ KHÁCH HÀNG CÁ NHÂN ĐÃ ĐỐI CHIẾU SINH TRẮC HỌC, TRIỆU · NHNN',
      bars=[('13/12/2024', 66.6, V_, '66,6 triệu'), ('30/7/2025', 120.9, G_, '120,9 triệu')],
      say=("Đến ngày mười ba tháng mười hai năm ấy, mới có sáu mươi sáu phẩy sáu triệu hồ sơ khách hàng cá nhân quét mặt xong. "
           "Bảy tháng sau hạn chót, con số lên hơn một trăm hai mươi phẩy chín triệu. Mỗi hồ sơ là một khách hàng ở một ngân hàng.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'smile'), 'SÁNG CHỦ NHẬT · PHÒNG KHÁCH', ('"HỒI ĐÓ EM XẾP HÀNG', 'CẢ BUỔI TỐI"'),
    ("Toàn nhắc lại hồi vợ xếp hàng cả buổi tối ở ngân hàng, về nhà còn càu nhàu. "
     "Ngân hàng Nhà nước cho biết sau khi bắt đầu quét mặt từ tháng bảy năm ấy, số vụ lừa đảo giảm khoảng một nửa so với các tháng đầu năm."), nguoc=True),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: có mốc báo trước', V_), ('Giống: cùng nhằm chặn mạo danh', V_), ('Khác: 2025 dừng online', G_), ('Khác: 2027 có thể đóng hẳn', G_)],
      say=("Hai điểm giống: cả hai lần đều có mốc ngày báo trước vài tháng, và đều nhằm chặn tài khoản mạo danh, lừa đảo. "
           "Hai điểm khác: lần trước chỉ tạm dừng giao dịch trực tuyến, ra quầy làm lại giấy tờ là dùng tiếp. Lần này, tài khoản có thể bị đóng hẳn chứ không chỉ tạm dừng.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHIỀU THỨ HAI · VĂN PHÒNG', ('"BA TÀI KHOẢN NHÀ EM', 'CÁI NÀO BỊ ĐÓNG?"'),
    ("Chiều thứ Hai, Hiền ghé văn phòng em, hỏi: cái nào sẽ bị đóng, và tiền của bố em có mất không? "
     "Em bảo chị nhìn lại ba chi tiết, theo thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 dict(k='giay', cap=('ĐIỀU KHOẢN ĐẦY ĐỦ', '3 NĂM LÀ CHƯA ĐỦ'), cols=CC, moc=True, giay=dict(
        tieu_de='ĐÓNG TÀI KHOẢN KHI KHÔNG CÓ THỎA THUẬN TRƯỚC', so='NĐ 436/2026, theo Thị trường Tài chính Tiền tệ 8/12/2026', dau='TIN THẬT', dieu=[
        ('Điều kiện bắt buộc', 'KHÔNG GIAO DỊCH TỪ 3 NĂM'), ('Kèm một trong hai', 'GIẤY TỜ MỞ TÀI KHOẢN HẾT HẠN'), ('Hoặc', 'CHƯA ĐỐI CHIẾU SINH TRẮC HỌC')]),
      say=("Đây là câu chữ đầy đủ. Nếu hợp đồng chưa thỏa thuận gì về việc đóng, ngân hàng chỉ được đóng khi có đủ hai điều. "
           "Thứ nhất, ba năm trở lên chưa phát sinh giao dịch. Thứ hai, kèm thêm một trong hai: giấy tờ trong hồ sơ mở tài khoản đã hết hạn, hoặc chủ tài khoản chưa đối chiếu sinh trắc học.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 1 · QUÉT MẶT 12/2024', ('CHI TIẾT 1: ĐÃ QUÉT MẶT', 'THẺ LƯƠNG CŨ CHƯA ĐỦ ĐIỀU KIỆN'),
    ("Chi tiết một, buổi quét khuôn mặt tháng mười hai năm hai nghìn không trăm hai mươi tư. Thẻ lương cũ đã im lặng hơn ba năm, đủ điều thứ nhất. "
     "Nhưng hôm quét mặt ấy, ngân hàng đã cập nhật căn cước gắn chip vào hồ sơ. Nên giấy tờ còn hạn, lại đã đối chiếu, thiếu cả hai nhánh của điều thứ hai. Đến đầu tháng mười năm nay, cả nước có hơn một trăm bảy mươi tư triệu hồ sơ cá nhân quét mặt xong, chị nằm trong số đó. "
     "Chỉ cần hỏi thêm hợp đồng mở thẻ có điều khoản riêng không."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHI TIẾT 2 · CHỨNG MINH 9 SỐ', ('CHI TIẾT 2: CHỨNG MINH 9 SỐ', 'HẾT GIÁ TRỊ SAU 31/12/2024'),
    ("Chi tiết hai, tờ chứng minh nhân dân chín số của ông Tư. Chứng minh nhân dân đã hết giá trị sử dụng sau ngày ba mươi mốt tháng mười hai năm hai nghìn không trăm hai mươi tư. "
     "Hồ sơ mở tài khoản của ông dùng giấy tờ đó, ông lại chưa quét mặt, chưa giao dịch từ năm hai nghìn không trăm hai mươi mốt. Cả hai điều đều đủ. Đây mới là tài khoản có thể bị đóng.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 3 · "ĐÓNG LÀ MẤT TRẮNG"', ('CHI TIẾT 3: SỐ DƯ ĐƯỢC THEO DÕI', 'NHƯNG NÊN ĐẾN NHẬN SỚM'),
    ("Chi tiết ba, câu đóng là mất trắng. Đóng tài khoản không có nghĩa ngân hàng được giữ tiền. Nghị định ghi: số dư còn lại đã thông báo mà người thụ hưởng hợp pháp chưa đến nhận, thì ngân hàng tiếp tục theo dõi. "
     "Ngân hàng trả lại khi người thụ hưởng hợp pháp, ở đây là ông Tư, đến yêu cầu, hoặc xử lý theo pháp luật. Vì có vế sau, nên nhận sớm. Từ hôm nay còn khoảng hai tháng rưỡi trước khi nghị định có hiệu lực để ông tự xử lý."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', '3 NĂM CỘNG THÊM 1 ĐIỀU'), cols=CC, moc=True,
      items=[('Thẻ lương: đã quét mặt, chưa đủ', V_), ('Ông Tư: giấy cũ, chưa quét mặt', V_), ('Số dư: theo dõi, trả khi yêu cầu', V_)],
      say=("Ghép lại, câu hỏi đúng không phải là tài khoản im lặng bao lâu, mà là hồ sơ của nó còn hợp lệ không, và chủ đã quét mặt chưa. "
           "Số dư thì được theo dõi để trả, nhưng nhận sớm vẫn chắc hơn. Phí quản lý tài khoản cũng có thể làm số dư thật thấp hơn anh chị nhớ.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà Hiền', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO TÀI KHOẢN ĐANG NGỦ'), cols=CC, moc=True,
      cards=[('GIỮ VÀ DÙNG LẠI', 'Cập nhật căn cước, quét mặt', 'Rồi giao dịch nhỏ'), ('CHỦ ĐỘNG ĐÓNG', 'Rút hết số dư', 'Đỡ phí, đỡ lo bị mạo danh'), ('ĐỂ YÊN', 'Nếu bị đóng, mang giấy tờ', 'Ra quầy đòi số dư')],
      say=("Mỗi tài khoản đang ngủ có ba con đường. Một, cần giữ thì ra quầy cập nhật căn cước, quét mặt, rồi giao dịch một khoản nhỏ. "
           "Hai, không cần nữa thì chủ động đóng, rút hết số dư, đỡ phí và đỡ lo bị kẻ gian lợi dụng. Ba, để yên, bị đóng thì mang giấy tờ ra quầy đòi số dư.")),
 dict(k='chat', cap=('ÔNG TƯ CHỌN', 'RA HUYỆN RÚT TIỀN'), cols=CC, moc=True, chat=dict(ten='Bố', tv='Đang hoạt động', gio='19:40', mau=G_, msgs=[
        ('me', 'Bố ơi, tiền không mất đâu, nhưng bố nên tự rút'),
        ('Bố', 'Thứ Năm bố mang căn cước ra huyện'),
        ('Bố', 'Rút hết rồi đóng luôn cho gọn')]),
      say=("Tối thứ Hai, Hiền nhắn bố. Ông Tư chọn con đường thứ hai. "
           "Thứ Năm ông sẽ mang căn cước gắn chip ra quầy ở huyện, rút hết tiền bán lúa rồi đóng tài khoản cho gọn.")),
 D3('pk', ('trang', 'noi', 'smile'), ('hung', 'noi', 'relief'), 'TỐI THỨ HAI · PHÒNG KHÁCH', ('THẺ LƯƠNG CŨ', 'ĐƯỢC ĐÁNH THỨC'),
    ("Còn tấm thẻ lương cũ, Hiền chọn con đường thứ nhất. Chị cài ứng dụng, chuyển đi năm mươi nghìn đồng sang tài khoản chính để thẻ cũ có giao dịch trở lại, rồi gọi tổng đài hỏi điều khoản hợp đồng. "
     "Tài khoản của Bống có giao dịch hằng tháng, nên không thuộc diện này.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'TÀI KHOẢN NHÀ MÌNH ĐANG NGỦ?'), cols=CC, moc=True,
      items=[('A. Mọi tài khoản đều có dùng', G_), ('B. Có cái ngủ, đã quét mặt', V_), ('C. Có cái ngủ, giấy tờ cũ', R_)],
      say=("Phép thử cho nhà mình. Anh chị gom thẻ, sổ ngân hàng của cả nhà, kể cả của bố mẹ và con cái. "
           "A, cái nào cũng có giao dịch trong năm nay. B, có cái im lặng trên hai năm, nhưng đã quét mặt và giấy tờ còn hạn. "
           "C, có cái im lặng trên hai năm, mở bằng chứng minh nhân dân cũ, chưa quét mặt. Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo nhà mình.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC NGÀY 1/3/2027'), cols=CC, moc=True,
      items=[('Thông báo từ ngân hàng của mình', V_), ('Hạn căn cước của bố mẹ', V_), ('Biểu phí quản lý tài khoản', V_)],
      say=("Ba điều nên theo dõi. Một, thông báo của ngân hàng nơi anh chị mở tài khoản, nhất là khi đổi số điện thoại. "
           "Hai, hạn căn cước của bố mẹ, vì giấy tờ hết hạn là một trong hai điều kiện. Ba, biểu phí quản lý tài khoản, để biết số dư thật còn bao nhiêu.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('trang', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('TIỀN BÁN LÚA', 'VẪN LÀ TIỀN CỦA BỐ'),
    ("Tối thứ Ba mười lăm tháng mười hai, ông Tư lên Hà Nội thăm cháu. Ông cười, bảo hóa ra đóng tài khoản không phải là mất tiền. "
     "Hiền nói thêm: tiền vẫn là của bố, cầm căn cước ra là nhận."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('NGÂN HÀNG, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Tin ngân hàng, vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần hỏi cùng?', 'Zalo 0365.188.286', 'Em xem cùng anh chị')],
      say=("Tin ngân hàng, vĩ mô em cập nhật mỗi ngày trên web chứng khoán Huy Nguyễn chấm com. Cần soi tài khoản cùng em, cứ nhắn Zalo.")),
 dict(k='end', cap=('A, B HAY C?', 'TÀI KHOẢN NHÀ MÌNH ĐANG NGỦ?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: tài khoản nhà anh chị đang ở mức nào? A, cái nào cũng có dùng. B, có cái đang ngủ nhưng đã quét mặt. Hay C, có cái đang ngủ mà giấy tờ đã cũ? "
           "Nhà nào chọn C thì kể em nghe nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = '256,7 Triệu Tài Khoản, 3 Năm Im Lặng: Cái Nào Bị Đóng?'
MT = ("Cuối tháng 6/2026, cả nước có gần 256,7 triệu tài khoản thanh toán cá nhân. Nghị định 436/2026/NĐ-CP (ký 5/12/2026, hiệu lực 1/3/2027) cho phép ngân hàng đóng tài khoản không phát sinh giao dịch từ 3 năm trở lên. "
      "Chị Hiền có tấm thẻ lương công ty cũ nằm trong ví từ 2022, bố chị còn tài khoản tiền bán lúa ở quê. Tài khoản nào bị đóng thật, tiền còn lại đi đâu? "
      "Ba chi tiết, một lần trước (hạn chót sinh trắc học 1/1/2025) và một phép thử 5 phút. "
      "Hiền, Toàn, Bống, ông Tư là nhân vật hư cấu; số dư trong truyện là ví dụ giả định; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• Thị trường Tài chính Tiền tệ 8/12/2026; CafeF 8/12/2026; VCCI 8/12/2026; An ninh Thủ đô 8/12/2026; Báo Lào Cai 8/12/2026; Cổng PBGDPL Cần Thơ 9/12/2026: Nghị định 436/2026/NĐ-CP ban hành 5/12/2026, hiệu lực 1/3/2027, sửa Nghị định 52/2024/NĐ-CP. Không có thỏa thuận trước bằng văn bản, ngân hàng chỉ được đóng tài khoản khi không phát sinh giao dịch từ 3 năm trở lên VÀ giấy tờ trong hồ sơ mở tài khoản hết hiệu lực hoặc khách hàng chưa đối chiếu sinh trắc học; số dư đã thông báo mà người thụ hưởng hợp pháp chưa đến nhận thì ngân hàng tiếp tục theo dõi để trả lại khi có yêu cầu, hoặc xử lý theo pháp luật. Ví điện tử không đối chiếu sinh trắc học chủ ví hoặc không duy trì đủ số dư tài khoản đảm bảo thanh toán có thể bị thu hồi giấy phép (VCCI 8/12/2026)\n"
      "• LuatVietnam: Điều 12 Nghị định 52/2024/NĐ-CP bản gốc (các trường hợp đóng tài khoản)\n"
      "• VnEconomy 4/6/2026: thuyết minh dự thảo của NHNN – có tài khoản nặc danh, mạo danh, mở bằng giấy tờ giả; tham khảo Mỹ 3–5 năm\n"
      "• VietnamFinance 23/9/2026 (số liệu NHNN): gần 256,7 triệu tài khoản thanh toán cá nhân cuối tháng 6/2026, cao kỷ lục\n"
      "• Nhân Dân 5/3/2026 (Cục Thống kê): dân số trung bình năm 2025 là 102,3 triệu người\n"
      "• CafeF 9/12/2026 (theo Thời báo Ngân hàng, Vụ Thanh toán NHNN): đến đầu tháng 10/2026 hơn 174 triệu hồ sơ khách hàng cá nhân đã đối chiếu sinh trắc học\n"
      "• Lần trước – SGGP 25/12/2024: từ 1/1/2025 (Thông tư 17/2024, 18/2024) chưa cập nhật sinh trắc học và giấy tờ hợp lệ thì tạm dừng giao dịch trực tuyến, rút tiền ATM; chứng minh nhân dân hết giá trị sau 31/12/2024; từ 7/2024 số vụ lừa đảo giảm khoảng 50% (NHNN). VCCI 27/12/2024 (Vụ Thanh toán): 66,6 triệu hồ sơ cá nhân đã đối chiếu đến 13/12/2024. Diễn đàn Doanh nghiệp 14/8/2025 (NHNN): hơn 120,9 triệu hồ sơ cá nhân đến 30/7/2025\n"
      "• Em tự tính: từ 14/12/2026 (ngày Hiền gặp Huy Nguyễn) đến 1/3/2027 là 77 ngày ≈ 2,5 tháng; thẻ lương giao dịch cuối 8/2022 đã quá 3 năm từ 8/2025. Hồ sơ sinh trắc học tính theo khách hàng tại từng ngân hàng, không so trực tiếp với số tài khoản. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Tin ngân hàng, vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn soi tài khoản nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-16', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 16/12 đã đủ thì chuyển 17/12 10:00 (đề dùng được tới trước 1/3/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['đóng tài khoản ngân hàng', 'tài khoản 3 năm không giao dịch', 'Nghị định 436/2026/NĐ-CP', 'Nghị định 52/2024', 'sinh trắc học ngân hàng', 'chứng minh nhân dân hết hạn', 'ví điện tử 2027', 'tài khoản ngủ đông', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['TỪ 1/3/2027', 'ĐƯỢC ĐÓNG TK?'], badge='NGHỊ ĐỊNH 436/2026', bia_anh=HCM,
    bia_hook_b=['THẺ LƯƠNG CŨ', 'BỊ ĐÓNG?'], badge_b='TÀI KHOẢN IM 3 NĂM',
    bia_hook_c=['TIỀN CÒN LẠI', 'ĐI ĐÂU???'], badge_c='ĐỌC KỸ ĐIỀU KHOẢN',
    reel_hook='256,7 TRIỆU TÀI KHOẢN|3 NĂM IM LẶNG BỊ ĐÓNG???',
    fb_post=("Nghị định 436/2026/NĐ-CP (hiệu lực 1/3/2027): ngân hàng được đóng tài khoản thanh toán không phát sinh giao dịch từ 3 năm trở lên.\n"
             "👉 Cả nước có gần 256,7 triệu tài khoản thanh toán cá nhân (cuối 6/2026, NHNN)\n👉 Đọc kỹ điều khoản: 3 năm im lặng có phải là đủ?\n"
             "Thẻ lương cũ, tài khoản của bố mẹ: cái nào bị đóng, tiền còn lại đi đâu?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: 256,7 TRIỆU TÀI KHOẢN, 3 NĂM IM LẶNG (NV1 12/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
