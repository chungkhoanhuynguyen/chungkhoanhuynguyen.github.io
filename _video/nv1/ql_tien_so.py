# -*- coding: utf-8 -*-
# NV1 4/12/2026 04:02 – VIDEO DÀI kênh chính "Bitcoin mất gần 60%, nhóm chat vẫn hứa lãi 2%/tuần: an toàn?" (sửa theo chấm chéo)
# Đề QL: tài sản mã hoá VN cuối 2026 – thí điểm sàn hợp pháp (NQ 05/2025/NQ-CP), 15 dấu hiệu đáng ngờ (luật hiệu lực 1/12/2026), số người Việt giữ tiền số, Bitcoin giảm từ đỉnh.
# Nguồn (đã mở trang gốc 4/12/2026, xem MT):
#   VnEconomy 9/9/2025 (NQ 05/2025/NQ-CP hiệu lực 9/9/2025; thí điểm 5 năm; vốn góp tối thiểu 10.000 tỷ; giao dịch bằng VND; sau 6 tháng từ khi tổ chức đầu tiên được cấp phép, giao dịch ngoài tổ chức được cấp phép bị xử lý)
#   CafeF 5/9/2026 (chưa sàn nào được cấp phép; 5 doanh nghiệp có hồ sơ đầy đủ, hợp lệ ở vòng đầu); VietnamFinance 12/11/2026 (vẫn chưa nêu sàn nào được cấp phép chính thức; 3/5 DN đủ vốn)
#   Thanh Niên 23/10/2026 (chưa cấp phép); trang chủ đề CafeF "tài sản mã hóa" xem 4/12/2026: không có tin cấp phép chính thức từ 15/11 đến 1/12/2026.
#   Vietstock 5/11/2026 (Thông tư 165/2026/TT-BTC ban hành 31/10/2026, hiệu lực 18/12/2026 – công bố thông tin trên thị trường tài sản mã hóa)
#   LuatVietnam 1/12/2026 (Luật 23/2026/QH16, bổ sung Điều 33a Luật PCRT: 15 dấu hiệu đáng ngờ, hiệu lực 1/12/2026; dấu hiệu 11: khách hàng là nạn nhân lừa đảo, giao dịch theo chỉ dẫn bên thứ ba; dấu hiệu 13: đơn vị không có trong danh sách được cấp phép)
#   VnExpress 24/8/2026 (Quốc hội thông qua luật sửa 3 luật, 94,6% tán thành; 15 dấu hiệu chia 4 nhóm)
#   Hà Nội Mới 2/12/2026 (đề QL giao) – KHÔNG mở được (bị chặn khi tải), nên không dẫn số từ bài này.
#   VTC News qua Stockbiz 14/8/2026 (Triple-A: khoảng 21,2 triệu người trưởng thành ở VN sở hữu tài sản số; 2021 khoảng 17 triệu). Bỏ số 17 triệu (cũ) và Chainalysis 122,2 tỷ USD theo chấm chéo.
#   CafeF 4/12/2026 00:55 (3/12/2026 Bitcoin có lúc thủng 51.000 USD, "bốc hơi gần 60% so với đỉnh 126.000 USD lập vào tháng 10/2025"); CoinDesk 6/10/2026 (đỉnh trên 126.000 USD ngày 6/10/2025)
#   Cổng TTĐT Bộ Công an 25/8/2026 ("cảnh giác với những lời mời đầu tư cam kết lợi nhuận cao, lợi nhuận chắc chắn"; giả mạo sàn, nhân viên hỗ trợ)
#   Lần trước: Reuters qua VnExpress International 12/11/2022 (FTX định giá 32 tỷ USD 1/2022; khách rút 6 tỷ USD trong 72 giờ; nộp đơn phá sản 11/11/2022; hơn 100.000 chủ nợ)
# Cách tính (em tự tính, python): 51/126 = 0,405 -> giảm khoảng 59,5% ("gần 60%", khớp CafeF); 100 triệu x 0,405 = khoảng 40 triệu;
#   20 triệu x 2% = 400 nghìn/tuần; 2% x 52 tuần = 104% > 100% (lãi cả năm nhiều hơn gốc, lãi đơn); 20 triệu - 0,4 triệu = 19,6 triệu; 19,6/11 = 1,8 tháng (gần 2 tháng chạy xe).
# Tùng, Hạnh, chú Tư, "sàn Ngân Long Global", "nhóm Tiền số An Khang", "hỗ trợ viên" là hư cấu; mọi số nhà Tùng là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH").
# Trung lập: không khuyên mua/bán tiền số, không dự đoán giá; không nêu tên doanh nghiệp đang xin phép; FTX chỉ tên tổ chức, không tên cá nhân.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261204_0402'
KEY = 'CH0712TS'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('BITCOIN MẤT GẦN 60%', 'NHÓM CHAT VẪN HỨA LÃI CỐ ĐỊNH'), cols=CR, noti=dict(gio='06:40', ngay='Thứ Sáu 4/12', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 4/12/2026', 'Bitcoin có lúc thủng 51.000 USD, mất gần 60% so với đỉnh 126.000 USD', R_),
        ('Zalo', 'Nhóm Tiền số An Khang (hư cấu)', 'Sàn mình lãi cố định 2% mỗi tuần, giá lên xuống không ảnh hưởng', V_)]),
      say=("Sáng thứ Sáu, điện thoại anh Tùng hiện hai tin sát nhau. Một: Bitcoin, loại tiền số chỉ tồn tại trên mạng, có lúc mất gần sáu mươi phần trăm so với đỉnh. "
           "Hai: nhóm chat anh mới vào vẫn hứa lãi cố định hai phần trăm mỗi tuần.")),
 dict(k='bignum', short=True, anh=HN, cap=('GIÁ RƠI GẦN 60%', 'CÙNG SÁNG ĐÓ: LỜI HỨA LÃI ĐỀU'), cols=CR,
      value=60, fmt='{:,.0f}', unit='%', top='BITCOIN GIẢM GẦN 60% TỪ ĐỈNH · 126.000 USD (6/10/2025) XUỐNG DƯỚI 51.000 USD (3/12/2026)',
      sub='CafeF 4/12/2026 · CoinDesk 6/10/2026 · em tính lại: 51/126, giảm khoảng 59,5%', col=R_,
      say=("Một thứ tài sản có thể mất gần sáu mươi phần trăm. Cùng buổi sáng đó, có người vẫn hứa lãi đều. Hai tin này liên quan gì nhau, cuối phim em ghép. "
           "Việt Nam đã có khung để thí điểm sàn hợp pháp. Vậy hợp pháp rồi thì đã an toàn chưa? Cuối phim em gửi anh chị một phép thử năm phút.")),
 D3('pk', ('hung', 'dienthoai', 'smile'), ('trang', 'noi', 'worried'), 'TỐI CHỦ NHẬT 15/11 · PHÒNG KHÁCH', ('CHƯA TỪNG ĐẦU TƯ', 'CHỈ CÓ MỘT SỔ TIẾT KIỆM'),
    ("Em, Huy Nguyễn, kể chuyện anh Tùng. Nhân vật hư cấu, số liệu thật. Tùng bốn mươi mốt tuổi, chạy xe công nghệ ở Hà Nội. Vợ anh, chị Hạnh, bán hàng ở chợ. "
     "Cả nhà chưa từng đầu tư, chỉ có một sổ tiết kiệm nhỏ dành cho con vào lớp mười.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tên sàn trong tin nhắn đầu', V_), ('2. Con số "2% mỗi tuần"', V_), ('3. Lời nhắn của "hỗ trợ viên"', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, tên sàn trong tin nhắn đầu tiên. "
           "Hai, con số hai phần trăm mỗi tuần. Ba, lời nhắn của người tự xưng là hỗ trợ viên.")),
 # ---- Chương 1
 dict(k='chat', ch='Chương 1 – Lời mời trong nhóm chat', cap=('"VIỆT NAM HỢP PHÁP HÓA', 'TIỀN SỐ RỒI"'), cols=CC, moc=True, chat=dict(ten='Nhóm Tiền số An Khang', tv='1.248 thành viên', gio='21:05', mau=V_, msgs=[
        ('Trưởng nhóm', 'Việt Nam hợp pháp hóa tiền số rồi anh chị ơi'),
        ('Trưởng nhóm', 'Sàn Ngân Long Global làm đúng nghị quyết Chính phủ, lãi cố định 2%/tuần'),
        ('me', 'Nạp tối thiểu bao nhiêu ạ?')]),
      say=("Chuyện bắt đầu từ giữa tháng mười một. Một khách quen kéo Tùng vào nhóm chat đầu tư. Trưởng nhóm nhắn: Việt Nam hợp pháp hóa tiền số rồi. "
           "Sàn Ngân Long Global làm đúng theo nghị quyết của Chính phủ, lãi cố định hai phần trăm mỗi tuần.")),
 dict(k='giay', cap=('CÓ KHUNG THÍ ĐIỂM', 'SÀN PHẢI CÓ VỐN 10.000 TỶ'), cols=CC, moc=True, giay=dict(
        tieu_de='THÍ ĐIỂM THỊ TRƯỜNG TÀI SẢN MÃ HÓA · NGHỊ QUYẾT 05/2025/NQ-CP', so='Chính phủ, hiệu lực 9/9/2025 · theo VnEconomy 9/9/2025', dau='TIN THẬT', dieu=[
        ('Thời gian thí điểm', '5 NĂM'), ('Vốn góp tối thiểu của sàn', '10.000 TỶ ĐỒNG'), ('Giao dịch, thanh toán bằng', 'ĐỒNG VIỆT NAM'), ('Giao dịch ngoài nơi được cấp phép', 'XỬ LÝ 6 THÁNG SAU GIẤY PHÉP ĐẦU')]),
      say=("Phần hợp pháp là có thật. Từ ngày chín tháng chín năm hai nghìn không trăm hai mươi lăm, Việt Nam đã có khung để thí điểm sàn hợp pháp, tức cho làm thử có kiểm soát. "
           "Tài sản mã hóa, tài sản số hay tiền số, ba tên gọi gần như một, em gọi chung là tiền số. Còn sàn là chợ trực tuyến để mua bán tiền số. "
           "Muốn mở sàn, doanh nghiệp phải góp đủ vốn tối thiểu mười nghìn tỷ đồng.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'dienthoai', 'smile'), 'TỐI CHỦ NHẬT · PHÒNG KHÁCH', ('"NHÀ NƯỚC CHO PHÉP RỒI', 'THÌ CHẮC AN TOÀN"'),
    ("Hạnh hỏi: nhà nước cho phép thật à? Tùng đưa điện thoại cho vợ xem. Phía trên là bài báo về nghị quyết, phía dưới là lời mời của nhóm. "
     "Tùng bảo, nhà nước cho phép thì chắc an toàn."), nguoc=True),
 dict(k='giay', cap=('NẠP 20 TRIỆU', 'MỖI TUẦN LÃI 400 NGHÌN?'), cols=CC, moc=True, giay=dict(
        tieu_de='TÙNG TÍNH THỬ (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính', dau='VÍ DỤ', dieu=[
        ('Tiền nạp lần đầu', '20 TRIỆU'), ('Lãi hứa mỗi tuần', '2%, TỨC 400 NGHÌN'), ('Thu nhập chạy xe', 'KHOẢNG 11 TRIỆU MỖI THÁNG'), ('Nguồn tiền', 'RÚT TỪ SỔ TIẾT KIỆM')]),
      say=("Em giả định thế này. Nạp hai mươi triệu, mỗi tuần lãi bốn trăm nghìn đồng. Cứ đều như thế cả năm, tiền lãi còn nhiều hơn tiền gốc. "
           "Khoản tiền ấy rút từ sổ tiết kiệm của nhà.")),
 dict(k='chat', cap=('TUẦN ĐẦU: RÚT LÃI', 'VỀ TÀI KHOẢN THẬT'), cols=CC, moc=True, chat=dict(ten='Hỗ trợ viên Ngân Long', tv='Đang hoạt động', gio='10:12', mau=G_, msgs=[
        ('Hỗ trợ viên', 'Anh đã nạp 20 triệu thành công'),
        ('Hỗ trợ viên', 'Thứ Sáu 27/11: lãi tuần đầu 400.000đ đã chuyển về tài khoản anh'),
        ('me', 'Cảm ơn em, về thật rồi')]),
      say=("Thứ Sáu hai mươi tháng mười một, Tùng chuyển tiền vào số tài khoản do một người tự xưng hỗ trợ viên gửi. "
           "Đúng một tuần sau, bốn trăm nghìn tiền lãi về tài khoản ngân hàng của anh.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'SÁNG THỨ BẢY 28/11 · QUÁN NƯỚC', ('"HỢP PHÁP RỒI', 'LO GÌ NỮA"'),
    ("Sáng thứ Bảy ở quán nước đầu ngõ, chú Tư hàng xóm nghe chuyện thì gật gù: tiền số giờ hợp pháp rồi, lo gì nữa. "
     "Chú còn nhờ Tùng chỉ cách vào nhóm.")),
 # ---- Chương 2
 dict(k='noti', ch='Chương 2 – Người Việt giữ tiền số nhiều cỡ nào?', cap=('KHOẢNG 21 TRIỆU NGƯỜI VIỆT', 'CÓ HOẶC DÙNG TIỀN SỐ'), cols=CC, moc=True, noti=dict(gio='12:20', ngay='Thứ Bảy 28/11', items=[
        ('Tin tức', 'Tóm tắt theo VTC News, qua Stockbiz · 14/8/2026', 'Triple-A: khoảng 21,2 triệu người trưởng thành ở Việt Nam sở hữu tài sản số', V_)]),
      say=("Tùng không đơn độc. Theo thống kê của tổ chức Triple A, được báo chí dẫn lại hồi tháng tám năm nay, khoảng hai mươi mốt triệu người trưởng thành ở Việt Nam có hoặc từng dùng tiền số.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'smile'), 'TỐI THỨ BẢY · PHÒNG KHÁCH', ('ĐÔNG NGƯỜI LÀM', 'NÊN THẤY YÊN TÂM'),
    ("Tùng nói chắc nịch: hơn hai mươi triệu người cơ mà. Hạnh hỏi sàn ấy văn phòng ở đâu. "
     "Tùng bảo sàn ở trên mạng, cần gì văn phòng. Rồi anh đi ngủ, lòng nhẹ tênh.")),
 # ---- Chương 3
 dict(k='chat', ch='Chương 3 – Đêm Bitcoin rơi', cap=('"BITCOIN GIẢM KỆ NÓ', 'AI NẠP THÊM ĐƯỢC THƯỞNG"'), cols=CR, moc=True, chat=dict(ten='Nhóm Tiền số An Khang', tv='1.302 thành viên', gio='22:40', mau=R_, msgs=[
        ('Trưởng nhóm', 'Bitcoin giảm kệ nó, sàn mình lãi cố định'),
        ('Trưởng nhóm', 'Ai nạp thêm trong tuần được thưởng 5%'),
        ('Thành viên', 'Em vừa nạp thêm 50 triệu ạ')]),
      say=("Tối thứ Năm ba tháng mười hai, thị trường tiền số rung lắc. Trưởng nhóm vẫn nhắn: Bitcoin giảm kệ nó, sàn mình lãi cố định. "
           "Ai nạp thêm trong tuần được thưởng năm phần trăm. Vài thành viên khoe vừa nạp thêm.")),
 dict(k='bars', anh=HCM, cap=('TỪ HƠN 126 NGHÌN ĐÔ', 'XUỐNG DƯỚI 51 NGHÌN ĐÔ'), cols=CR, moc=True,
      top='GIÁ BITCOIN, NGHÌN USD · COINDESK 6/10/2026 · CAFEF 4/12/2026',
      bars=[('Đỉnh 6/10/2025', 126, G_, 'Hơn 126 nghìn'), ('Đáy phiên 3/12', 51, R_, 'Dưới 51 nghìn')],
      say=("Đỉnh cao nhất của Bitcoin là hơn một trăm hai mươi sáu nghìn đô. "
           "Hôm ấy, có lúc giá thủng năm mươi mốt nghìn đô.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'worried'), 'NỬA ĐÊM THỨ NĂM · PHÒNG KHÁCH', ('MUA Ở ĐỈNH 100 TRIỆU', 'CÒN CHỪNG 40 TRIỆU'),
    ("Điều này nghĩa là gì với túi tiền anh chị? Ai mua ở đỉnh một trăm triệu, lúc ấy còn chừng bốn mươi triệu. "
     "Đêm đó Tùng không ngủ được. Anh nghĩ, lãi cố định thì chẳng sao, nhưng cứ rút gốc về cho chắc. "
     "Sáng thứ Sáu, anh bấm lệnh rút toàn bộ, rồi ngồi nhìn màn hình.")),
 dict(k='chat', short=True, cap=('MUỐN RÚT 20 TRIỆU', 'PHẢI NẠP THÊM 6 TRIỆU'), cols=CR, moc=True, chat=dict(ten='Hỗ trợ viên Ngân Long', tv='Đang hoạt động', gio='08:15', mau=R_, msgs=[
        ('Hỗ trợ viên', 'Tài khoản anh cần xác minh mới rút được gốc'),
        ('Hỗ trợ viên', 'Anh nạp thêm 6 triệu phí mở khóa, rút được cả 26 triệu'),
        ('me', 'Sao lúc rút lãi không cần?')]),
      say=("Mười phút sau, hỗ trợ viên nhắn: tài khoản của anh cần xác minh mới rút được gốc. Anh nạp thêm sáu triệu phí mở khóa, sau đó rút được cả hai mươi sáu triệu. "
           "Tùng hỏi lại: sao lúc rút lãi không cần? Tin nhắn chỉ hiện chữ đã xem.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'dienthoai', 'worried'), 'SÁNG THỨ SÁU 4/12 · PHÒNG KHÁCH', ('"NẠP NỐT 6 TRIỆU', 'CHO LẤY ĐƯỢC 20 TRIỆU?"'),
    ("Hạnh bảo hay là nạp nốt sáu triệu, mất hai mươi triệu thì tiếc hơn. Tùng mở ứng dụng ngân hàng, gõ xong số tiền. "
     "Ngón tay anh dừng trên nút chuyển. Anh chợt nhớ câu chuyện cậu em họ từng kể, về một sàn rất lớn ở nước ngoài."), nguoc=True),
 # ---- Chương 4
 dict(k='giay', ch='Chương 4 – Lần trước: sàn FTX năm 2022', cap=('ĐỊNH GIÁ 32 TỶ ĐÔ', 'KHÁCH RÚT 6 TỶ ĐÔ TRONG 3 NGÀY'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC: SÀN TIỀN SỐ FTX, THÁNG 11/2022', so='Reuters, theo VnExpress International 12/11/2022', dau='LẦN TRƯỚC', dieu=[
        ('Định giá tháng 1/2022', '32 TỶ USD'), ('Khách rút trong 72 giờ', 'KHOẢNG 6 TỶ USD'), ('Nộp đơn phá sản tại Mỹ', '11/11/2022'), ('Số chủ nợ', 'HƠN 100.000')]),
      say=("Đầu năm hai nghìn không trăm hai mươi hai, sàn FTX được định giá ba mươi hai tỷ đô. Định giá là giới đầu tư ước tính cả công ty đáng bao nhiêu tiền.")),
 dict(k='bignum', short=True, anh=HN, cap=('CHỈ TRONG 3 NGÀY', 'KHÁCH RÚT KHOẢNG 6 TỶ ĐÔ'), cols=CR,
      value=6, fmt='{:,.0f}', unit=' TỶ USD', top='KHÁCH RÚT KHỎI FTX TRONG 72 GIỜ · THÁNG 11/2022', sub='Reuters, theo VnExpress International 12/11/2022', col=R_,
      say=("Tháng mười một năm ấy, chỉ trong ba ngày, khách đổ xô rút khoảng sáu tỷ đô.")),
 dict(k='noti', cap=('FTX NỘP ĐƠN PHÁ SẢN', 'HƠN 100.000 CHỦ NỢ'), cols=CR, moc=True, noti=dict(gio='06:42', ngay='Thứ Bảy 12/11/2022', items=[
        ('Tin tức', 'Tóm tắt theo VnExpress International · 12/11/2022', 'FTX nộp đơn xin bảo hộ phá sản tại Mỹ, hơn 100.000 chủ nợ (theo Reuters)', R_)]),
      say=("Ngày mười một tháng mười một, FTX nộp đơn xin bảo hộ phá sản tại Mỹ, tức nhờ tòa án đứng ra xử lý nợ. "
           "Có hơn một trăm nghìn người và đơn vị bị sàn này nợ tiền.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: tiền nằm trong tay sàn', V_), ('Giống: lộ ra khi nhiều người rút', V_), ('Khác: FTX có tòa chia lại tiền', G_), ('Khác: "sàn" của Tùng không phép', G_)],
      say=("So với lần trước, hai điểm giống: tiền của khách nằm trong tay sàn, và chuyện chỉ lộ ra khi nhiều người cùng muốn rút. "
           "Hai điểm khác: FTX đổ vỡ thì đi theo thủ tục phá sản tại tòa, nơi tài sản còn lại được đem chia cho chủ nợ. "
           "Còn nơi Tùng nạp tiền không tên tuổi, không giấy phép, chẳng có ai đứng ra chia.")),
 dict(k='chat', short=True, cap=('"CÒN 30 PHÚT', 'ƯU ĐÃI MỞ KHÓA"'), cols=CR, moc=True, chat=dict(ten='Hỗ trợ viên Ngân Long', tv='Đang hoạt động', gio='10:30', mau=R_, msgs=[
        ('Hỗ trợ viên', 'Anh ơi còn 30 phút ưu đãi mở khóa'),
        ('Hỗ trợ viên', 'Quá giờ phí tăng, tài khoản có thể bị đóng băng'),
        ('me', 'Để anh suy nghĩ đã')]),
      say=("Hỗ trợ viên giục: còn ba mươi phút ưu đãi mở khóa, quá giờ phí sẽ tăng, tài khoản có thể bị đóng băng. "
           "Tùng gõ: để anh suy nghĩ đã.")),
 dict(k='noti', cap=('TỪ 1/12: 15 DẤU HIỆU', 'ĐỂ SÀN, NGÂN HÀNG SOI'), cols=CC, moc=True, noti=dict(gio='10:40', ngay='Thứ Sáu 4/12', items=[
        ('Tin tức', 'Tóm tắt theo LuatVietnam · 1/12/2026', 'Từ 1/12/2026: luật hóa 15 dấu hiệu đáng ngờ trong giao dịch tài sản mã hóa', V_),
        ('Tin tức', 'Tóm tắt theo VnExpress · 24/8/2026', 'Luật sửa đổi được Quốc hội thông qua với 94,6% đại biểu tán thành', X_)]),
      say=("Lướt xuống, anh thấy một tin mấy hôm trước chưa đọc kỹ. Từ ngày một tháng mười hai, luật phòng, chống rửa tiền sửa đổi có hiệu lực. "
           "Luật có danh sách mười lăm dấu hiệu đáng ngờ, để sàn và ngân hàng soi các giao dịch tiền số rồi báo cáo. "
           "Rửa tiền là biến tiền bất chính thành tiền trông như hợp pháp.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'TRƯA THỨ SÁU · VĂN PHÒNG', ('"EM ƠI, NẠP NỐT', 'HAY BỎ?"'),
    ("Trưa thứ Sáu, Tùng mang điện thoại đến văn phòng em, hỏi: nạp nốt sáu triệu hay bỏ? "
     "Em bảo anh khoan bấm, cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · TÊN SÀN', ('CHI TIẾT 1: TÊN SÀN', 'CHƯA SÀN NÀO CÓ GIẤY PHÉP'),
    ("Chi tiết một, cái tên Ngân Long Global trong tin nhắn đầu tiên. Nghị quyết chỉ cho phép tổ chức được Bộ Tài chính cấp phép. "
     "Theo báo chí, đến giữa tháng mười một vẫn chưa sàn nào được cấp phép chính thức, và lúc làm video em chưa thấy tin mới hơn. "
     "Luật mới còn bắt sàn và ngân hàng để ý giao dịch với đơn vị không có giấy phép."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 2 · LÃI CỐ ĐỊNH', ('CHI TIẾT 2: LÃI CỐ ĐỊNH', 'TRÊN THỨ RƠI GẦN 60%'),
    ("Chi tiết hai, hai phần trăm mỗi tuần, cố định. Bitcoin vừa có lúc mất gần sáu mươi phần trăm từ đỉnh, vậy mà nhóm vẫn hứa lãi không đổi. "
     "Đó đúng là kiểu lời mời cam kết lợi nhuận cao, lợi nhuận chắc chắn mà Bộ Công an đã khuyến cáo người dân cảnh giác.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · LỜI NHẮN HỖ TRỢ VIÊN', ('CHI TIẾT 3: NẠP THÊM', 'MỚI CHO RÚT'),
    ("Chi tiết ba, lời nhắn của hỗ trợ viên: nạp thêm sáu triệu mới cho rút. Trong danh sách để sàn, ngân hàng soi có cả trường hợp khách bị lừa, chuyển tiền theo chỉ dẫn người khác. "
     "Tiền lãi tuần đầu là mồi, còn khoản nạp thêm là để kéo anh nạp tiếp."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'HỢP PHÁP CHƯA CHẮC LÀ AN TOÀN'), cols=CC, moc=True,
      items=[('Tên sàn: chưa có giấy phép', V_), ('Lãi cố định: giá rơi gần 60%', V_), ('Nạp thêm để rút: dấu hiệu lừa', R_)],
      say=("Ghép lại, câu hỏi đúng không phải tiền số hợp pháp chưa, mà là nơi mình chuyển tiền vào có tên trong danh sách được cấp phép hay không. "
           "Và kể cả sàn có giấy phép, giá vẫn có thể rơi một nửa. Hợp pháp không có nghĩa là không lỗ.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà Tùng', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ TÙNG'), cols=CC, moc=True,
      cards=[('KHÔNG NẠP THÊM', 'Giữ lại 6 triệu', 'Chụp lại mọi tin nhắn'), ('BÁO CÔNG AN', 'Mang sao kê chuyển tiền', 'Càng sớm càng tốt'), ('NẾU VẪN TÒ MÒ', 'Chờ danh sách cấp phép', 'Không dùng tiền học của con')],
      say=("Nhà Tùng có ba con đường. Một, không nạp thêm đồng nào, chụp lại tin nhắn và số tài khoản đã chuyển. "
           "Hai, mang sao kê, tức bản in các lần chuyển tiền, đến công an trình báo sớm. "
           "Ba, nếu vẫn muốn tìm hiểu tiền số, đợi danh sách sàn được cấp phép chính thức, và không dùng tiền học của con.")),
 dict(k='chat', cap=('ĐÒI LẠI 20 TRIỆU', 'BỊ XÓA KHỎI NHÓM'), cols=CR, moc=True, chat=dict(ten='Nhóm Tiền số An Khang', tv='1.302 thành viên', gio='14:30', mau=R_, msgs=[
        ('me', 'Tôi không nạp thêm. Đề nghị trả lại 20 triệu'),
        ('Hệ thống', 'Quản trị viên đã xóa Tùng khỏi nhóm'),
        ('Hệ thống', 'Không thể gửi tin nhắn')]),
      say=("Chiều thứ Sáu, Tùng nhắn vào nhóm: không nạp thêm, đề nghị trả lại hai mươi triệu. Hai phút sau, quản trị viên xóa anh khỏi nhóm.")),
 dict(k='giay', cap=('CÓ THỂ MẤT 19,6 TRIỆU', 'NHƯNG GIỮ ĐƯỢC 6 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='TÍNH SỔ NHÀ TÙNG (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính', dau='VÍ DỤ', dieu=[
        ('Đã chuyển vào "sàn"', '20 TRIỆU'), ('Lãi đã nhận về', '400 NGHÌN'), ('Có thể mất (em tính)', '19,6 TRIỆU'), ('Không nạp thêm, giữ lại', '6 TRIỆU')]),
      say=("Tính sổ nhà Tùng: chuyển đi hai mươi triệu, nhận về bốn trăm nghìn tiền lãi. "
           "Ngay chiều hôm đó, hai vợ chồng mang sao kê và ảnh chụp tin nhắn đến công an phường trình báo.")),
 D3('pk', ('hung', 'noi', 'relief'), ('trang', 'noi', 'relief'), 'SÁNG THỨ BẢY 5/12 · PHÒNG KHÁCH', ('TIỀN HỌC CỦA CON', 'KHÔNG CHUYỂN CHO NGƯỜI LẠ'),
    ("Nếu không lấy lại được, nhà Tùng mất mười chín triệu sáu trăm nghìn, gần hai tháng chạy xe của anh. Nhưng sáu triệu định nạp thêm vẫn còn nguyên, và chú Tư chưa kịp chuyển đồng nào. "
     "Sáng thứ Bảy, Hạnh không trách chồng, chỉ dán lên cửa tủ lạnh một tờ giấy: tiền học của con, không chuyển cho người lạ.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'LỜI MỜI CÓ MẤY DẤU HIỆU?'), cols=CC, moc=True,
      items=[('A. Không có dấu hiệu nào', G_), ('B. Có 1 dấu hiệu', V_), ('C. Từ 2 dấu hiệu trở lên', R_)],
      say=("Phép thử cho nhà mình. Anh chị mở lời mời đầu tư gần nhất nhận được, rồi đếm ba dấu hiệu. "
           "Nơi nhận tiền không có tên trong danh sách được cấp phép. Lời hứa lãi cố định. Yêu cầu nạp thêm mới cho rút. "
           "Hiện chưa sàn nào được Bộ Tài chính cấp phép, nên nơi nào mời nạp tiền số lúc này đều dính dấu hiệu một. "
           "A, không có dấu hiệu nào. B, có một dấu hiệu. C, từ hai dấu hiệu trở lên, hoặc đã từng nạp thêm để rút. Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'THỊ TRƯỜNG TÀI SẢN MÃ HÓA'), cols=CC, moc=True,
      items=[('Tên sàn đầu tiên được cấp phép', V_), ('Mốc 6 tháng sau giấy phép đầu', V_), ('Ngày 18/12: Thông tư 165', V_)],
      say=("Ba điều nên theo dõi. Một, tên sàn đầu tiên được Bộ Tài chính cấp phép. "
           "Hai, mốc sáu tháng sau đó: theo nghị quyết, giao dịch không qua tổ chức được cấp phép sẽ bị xử lý. "
           "Ba, từ ngày mười tám tháng mười hai, thông tư mới bắt các sàn được cấp phép phải công khai thông tin và báo cáo sự cố.")),
 D3('cf', ('cuong', 'noi', 'worried'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('HỢP PHÁP LÀ CÓ GIẤY PHÉP', 'KHÔNG PHẢI MỌI LỜI MỜI'),
    ("Chiều Chủ nhật, chú Tư lại hỏi cách vào nhóm. Tùng kể hết chuyện, rồi nói: "
     "hợp pháp là cho phép những sàn có giấy phép, chứ không phải cho phép mọi lời mời trên mạng, chú ạ."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('TIỀN SỐ, LÃI SUẤT, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Tin vĩ mô, tài sản số', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần hỏi cùng?', 'Zalo 0365.188.286', 'Em soi cùng anh chị')],
      say=("Tin vĩ mô và quy định mới về tiền số em cập nhật mỗi ngày trên web chứng khoán Huy Nguyễn chấm com. Lời mời nào lạ, cứ nhắn Zalo em soi cùng.")),
 dict(k='end', cap=('A, B HAY C?', 'LỜI MỜI CÓ MẤY DẤU HIỆU?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: lời mời đầu tư gần nhất anh chị nhận được ở mức nào? A, không có dấu hiệu nào. B, có một dấu hiệu. Hay C, từ hai dấu hiệu trở lên? "
           "Nhà nào chọn C, kể em nghe lời mời ấy hứa gì nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Bitcoin Mất Gần 60%, Nhóm Chat Vẫn Hứa Lãi 2%/Tuần: An Toàn?'
MT = ("Bitcoin có lúc thủng 51.000 USD ngày 3/12/2026, mất gần 60% so với đỉnh 126.000 USD – vậy mà nhóm chat anh Tùng mới vào vẫn hứa 'lãi cố định 2% mỗi tuần'. "
      "Việt Nam đã thí điểm sàn tài sản mã hóa hợp pháp; vậy hợp pháp rồi thì đã an toàn chưa? Ba chi tiết, một lần trước (sàn FTX 2022) và một phép thử 5 phút. Bitcoin là một loại tiền số; 'sàn' là chợ trực tuyến mua bán tiền số. "
      "Tùng, Hạnh, chú Tư, 'sàn Ngân Long Global', 'nhóm Tiền số An Khang' là hư cấu; số liệu là thật. Video không khuyên mua/bán tiền số, không dự đoán giá.\n\n"
      "Nguồn số liệu:\n"
      "• VnEconomy 9/9/2025: Nghị quyết 05/2025/NQ-CP hiệu lực 9/9/2025 – thí điểm 5 năm; vốn điều lệ đã góp tối thiểu 10.000 tỷ đồng; chào bán, giao dịch, thanh toán bằng đồng Việt Nam; sau 6 tháng kể từ khi tổ chức đầu tiên được cấp phép, giao dịch không qua tổ chức được cấp phép bị xử lý\n"
      "• CafeF 5/9/2026: chưa có sàn nào được cấp phép thí điểm; 5 doanh nghiệp có hồ sơ đầy đủ, hợp lệ ở vòng đầu. VietnamFinance 12/11/2026: chưa nêu sàn nào được cấp phép chính thức (3/5 doanh nghiệp đủ vốn). Đến 4/12/2026 em chưa thấy tin cấp phép chính thức\n"
      "• LuatVietnam 1/12/2026: Luật 23/2026/QH16 bổ sung Điều 33a Luật Phòng, chống rửa tiền – 15 dấu hiệu đáng ngờ trong giao dịch tài sản mã hóa, hiệu lực 1/12/2026 – tiêu chí để tổ chức cung cấp dịch vụ, ngân hàng nhận diện và báo cáo giao dịch đáng ngờ (trong đó: khách hàng là nạn nhân lừa đảo, giao dịch theo chỉ dẫn bên thứ ba; giao dịch với đơn vị không có trong danh sách được cấp phép). VnExpress 24/8/2026: luật được thông qua với 94,6% đại biểu tán thành\n"
      "• Vietstock 5/11/2026: Thông tư 165/2026/TT-BTC về công bố thông tin trên thị trường tài sản mã hóa, ban hành 31/10/2026, hiệu lực 18/12/2026\n"
      "• VTC News, qua Stockbiz 14/8/2026: theo thống kê của Triple-A, khoảng 21,2 triệu người trưởng thành ở Việt Nam sở hữu tài sản số (năm 2021 khoảng 17 triệu; bài không ghi năm khảo sát của số mới)\n"
      "• CafeF 4/12/2026: ngày 3/12/2026 Bitcoin có lúc thủng 51.000 USD, mất gần 60% so với đỉnh 126.000 USD lập tháng 10/2025; CoinDesk 6/10/2026: đỉnh trên 126.000 USD ngày 6/10/2025\n"
      "• Cổng TTĐT Bộ Công an 25/8/2026: khuyến cáo cảnh giác với lời mời đầu tư cam kết lợi nhuận cao, lợi nhuận chắc chắn; thủ đoạn giả mạo sàn giao dịch, nhân viên hỗ trợ\n"
      "• Lần trước – Reuters, theo VnExpress International 12/11/2022: FTX được định giá 32 tỷ USD (1/2022); khách rút 6 tỷ USD trong 72 giờ; nộp đơn bảo hộ phá sản tại Mỹ 11/11/2022; hơn 100.000 chủ nợ (người và đơn vị bị nợ tiền)\n"
      "• Em tự tính: 51 ÷ 126 ≈ 0,405 → giảm khoảng 59,5% (gần 60%); 100 triệu mua ở đỉnh còn khoảng 40 triệu; 20 triệu × 2% = 400 nghìn/tuần; 2% × 52 tuần = 104% (lãi cả năm nhiều hơn gốc); 20 - 0,4 = 19,6 triệu (khoảng 1,8 tháng thu nhập 11 triệu). "
      "Ví dụ giả định nhà Tùng: thu nhập chạy xe khoảng 11 triệu/tháng, nạp 20 triệu, bị đòi nạp thêm 6 triệu. Mốc A/B/C (đếm 3 dấu hiệu) là mốc tự đặt để soi.\n\n"
      "Tin vĩ mô, quy định mới về tài sản số cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Nhận lời mời đầu tư thấy lạ, cần soi cùng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-07', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 7/12 đã đủ thì chuyển 8/12 10:00 hoặc kho dự phòng; nếu trước giờ đăng có tin sàn đầu tiên được cấp phép thì phải sửa cảnh chi tiết 1 và mục 3 điều theo dõi',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['tài sản mã hóa', 'tiền số Việt Nam', 'sàn tài sản mã hóa hợp pháp', 'Nghị quyết 05/2025/NQ-CP', '15 dấu hiệu đáng ngờ', 'lừa đảo tiền ảo', 'Bitcoin giảm', 'FTX', 'lãi cố định', 'chứng khoán Huy Nguyễn'],
    bia_hook=['126.000 ĐÔ', 'DƯỚI 51.000 ĐÔ'], badge='BITCOIN RƠI TỪ ĐỈNH', bia_anh=HCM,
    bia_hook_b=['NẠP THÊM', 'MỚI CHO RÚT?'], badge_b='LỜI MỜI QUA NHÓM CHAT',
    bia_hook_c=['TIỀN SỐ', 'HỢP PHÁP RỒI?'], badge_c='SÀN PHẢI CÓ GIẤY PHÉP',
    reel_hook='BITCOIN MẤT GẦN 60%|SÀN VẪN HỨA LÃI CỐ ĐỊNH???',
    fb_post=("Bitcoin có lúc thủng 51.000 USD (3/12), mất gần 60% so với đỉnh 126.000 USD (CafeF 4/12/2026) – vậy mà vẫn có nhóm chat hứa 'lãi cố định 2% mỗi tuần'.\n"
             "👉 Nghị quyết 05/2025/NQ-CP cho thí điểm sàn tài sản mã hóa, nhưng chỉ tổ chức được cấp phép mới hợp pháp\n👉 Từ 1/12/2026, luật hóa 15 dấu hiệu đáng ngờ trong giao dịch tài sản mã hóa\n"
             "Lời mời đầu tư gần nhất nhà anh chị có mấy dấu hiệu?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: TIỀN SỐ HỢP PHÁP RỒI, ĐÃ AN TOÀN CHƯA? (NV1 4/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
