# -*- coding: utf-8 -*-
# NV1 4/12/2026 – VIDEO DÀI kênh chính "Tín dụng tăng 14,4%, gói ưu đãi SME mới cho vay chưa tới 5%: tiền đi đâu?"
# Lý do chọn: NHNN hoán đổi thêm 2 tỷ USD (gần 50.000 tỷ) hỗ trợ thanh khoản cuối năm (Hà Nội Mới 2/12/2026); tín dụng đến cuối 11/2026 tăng 14,4%, sát định hướng khoảng 15%;
#   nhưng SME, hộ kinh doanh vẫn khó vay vì thiếu tài sản bảo đảm. Không trùng góc: lãi tiết kiệm (CH0812LS), margin (CH0512CK), trả góp lãi thẻ (CH0712TG), thu ngân sách (CH0712NS).
# Nguồn (đã mở trang gốc 4/12/2026, xem MT):
#   Hà Nội Mới 2/12/2026 (hoán đổi 2 tỷ USD, gần 50.000 tỷ, kỳ hạn 6 tháng); Hà Nội Mới 3/12/2026 "Điều tiết thanh khoản ngân hàng" (21 triệu tỷ +13,26% đến 13/11; Kafi dẫn NHNN tháng 9-10:
#   CN cao 39,62%, BĐS 19,59%, SME 12,37%, tiêu dùng & mua nhà 1,02%; qua đêm 7,16% ngày 30/11; 48.896 tỷ đáo hạn đầu 6/2027; "nhiều đơn vị thiếu tài sản bảo đảm");
#   Người Quan Sát 3/12/2026 & Doanh Nhân VN (Báo Mới) 3/12/2026 (Phó Vụ trưởng Vụ Tín dụng các ngành kinh tế NHNN: tín dụng cuối 11 +14,4%; nhiều SME thiếu tài sản bảo đảm truyền thống);
#   VietnamPlus 11/1/2026 (định hướng tín dụng 2026 khoảng 15%); VCCI 14/11/2026 theo Tạp chí Đầu tư Tài chính/VietnamFinance (chương trình hơn 407.000 tỷ, dư nợ SME ~18.600 tỷ đầu 10/2026, chưa đến 5%);
#   Báo Tin tức 1/12/2026 (NHNN: chương trình trên 407.000 tỷ, lãi thấp hơn 1-2%/năm); Báo Đầu tư 18/9/2026 (dư nợ SME trên 4,1 triệu tỷ, khoảng 20% tổng dư nợ, 31/8/2026);
#   Thương Trường 11/8/2026 (VCCI: 93,5% khoản vay cần tài sản bảo đảm); Thị trường Tài chính Tiền tệ 2/11/2026 (93,5% so thế giới 68,3%; VCCI BC KTTN 2025: 75,5% DN nói không TSBĐ thì không vay được);
#   Thanh Niên 8/6/2026 (Phó Vụ trưởng NHNN: pháp luật không quy định phải có TSBĐ mới được vay; điều kiện: phương án khả thi, khả năng trả nợ); Diễn đàn Doanh nghiệp 13/11/2026 (đại diện một NH: hợp đồng, đơn hàng có thể dùng làm TSBĐ);
#   Công an Nhân dân 21/6/2025 (NĐ 156/2025/NĐ-CP từ 1/7/2025: tổ hợp tác, hộ kinh doanh vay phục vụ nông nghiệp, nông thôn không TSBĐ từ 300 lên 500 triệu); Đại biểu Nhân dân 9/6/2026 (Quỹ bảo lãnh TD DNNVV TP.HCM:
#   tối đa 100% khoản vay, vốn chủ tối thiểu 20%, vẫn cần biện pháp bảo đảm, đối tượng DNNVV); Vietstock 26/5/2026 (dự thảo quy định mới về quỹ bảo lãnh); VTV 9/4/2026 (trần 20%/năm; từ 100%/năm + thu lợi từ 30 triệu có thể bị xử lý hình sự);
#   CafeF 13/2/2026 (Công an TP.HCM: tuyệt đối không vay qua ứng dụng, MXH quảng cáo "vay nhanh, không cần thế chấp, giải ngân trong ngày");
#   Lần trước: Tạp chí Ngân hàng 31/1/2024 (2023 tín dụng +13,71%, định hướng 14-15%; TCTD "thừa tiền"; một số KH, chủ yếu DNNVV chưa đáp ứng điều kiện vay); Vietstock 26/9/2023 (tín phiếu 30.000 tỷ; qua đêm 0,15-0,18%).
# Cách tính (em tự tính, kiểm bằng python): 15 - 14,4 = 0,6 điểm %; 18.600 / 407.000 = 4,57% (khoảng 4,6%); 39,62 / 12,37 = 3,2 lần;
#   giả định vay 200 triệu trong 3 tháng: ở trần 20%/năm lãi 200 x 20% x 3/12 = 10 triệu; ở 100%/năm lãi 50 triệu; cọc 30% của 500 triệu = 150 triệu; 2.000 hộp x 250 nghìn = 500 triệu.
# Thoa, Tâm, chú Tư là nhân vật hư cấu; mọi số nhà Thoa là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH"). Không tên ngân hàng thật ở cảnh tiêu cực. Không hướng dẫn vay app/tín dụng đen.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261204_0601'
KEY = 'CH0912TD'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('SẮP BƠM THÊM GẦN 50.000 TỶ', 'TIỆM NHỎ VẪN BỊ HỎI SỔ ĐỎ'), cols=CC, noti=dict(gio='15:20', ngay='Thứ Tư 2/12', items=[
        ('Tin tức', 'Tóm tắt theo Hà Nội Mới · 2/12/2026', 'NHNN hoán đổi thêm 2 tỷ USD, gần 50.000 tỷ đồng, kỳ hạn 6 tháng, hỗ trợ thanh khoản cuối năm', V_),
        ('Tin nhắn', 'Nhân viên tín dụng', 'Chị bổ sung giấy tờ tài sản bảo đảm giúp em ạ', R_)]),
      say=("Ngân hàng sắp được bơm thêm gần năm mươi nghìn tỷ đồng, vậy sao tiệm nhỏ đầu ngõ vẫn không vay được? "
           "Chiều thứ Tư, chị Thoa đọc tin ấy: Ngân hàng Nhà nước cho các ngân hàng mượn thêm tiền đồng trong sáu tháng, đợt thứ hai kể từ đầu tháng mười một. "
           "Mười lăm phút sau, một tin nhắn khác đến: chị bổ sung giấy tờ tài sản bảo đảm giúp em.")),
 dict(k='bignum', short=True, anh=HCM, cap=('TÍN DỤNG ĐÃ TĂNG 14,4%', 'SÁT MỤC TIÊU CẢ NĂM'), cols=CC,
      value=14.4, fmt='{:,.1f}', unit='%', top='TĂNG TRƯỞNG TÍN DỤNG ĐẾN CUỐI 11/2026 · NHNN, THEO NGƯỜI QUAN SÁT 3/12/2026',
      sub='Định hướng cả năm 2026 khoảng 15% · VietnamPlus 11/1/2026', col=G_,
      say=("Tín dụng, tức tổng tiền ngân hàng cho vay ra, đến cuối tháng mười một đã tăng mười bốn phẩy bốn phần trăm, sát định hướng cả năm. "
           "Vậy tiền đi đâu? Cuối phim có phép thử năm phút: mai cần vay, nhà mình gõ được cửa nào.")),
 D3('pk', ('trang', 'dienthoai', 'worried'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ TƯ · XƯỞNG NHÀ THOA', ('ĐƠN HÀNG LỚN NHẤT', 'NHƯNG THIẾU VỐN'),
    ("Em, Huy Nguyễn, kể chuyện chị Thoa. Nhân vật hư cấu, số liệu thật. Chị bốn mươi hai tuổi, cùng chồng là anh Tâm làm mứt và hộp quà Tết ở một xã ngoại thành, đăng ký hộ kinh doanh. "
     "Năm nay chị nhận đơn lớn nhất từ trước tới giờ, và lần đầu phải đi vay.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tờ đơn đặt 2.000 hộp quà', V_), ('2. Cuốn sổ bán hàng viết tay', V_), ('3. Tờ rơi dán cột điện', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, tờ đơn đặt hai nghìn hộp quà có chữ ký của khách. "
           "Hai, cuốn sổ bán hàng viết tay, phần lớn ghi tiền mặt. Ba, tờ rơi dán trên cột điện đầu ngõ.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Hai trăm triệu và một câu hỏi', cap=('ĐƠN 500 TRIỆU', 'PHẢI ỨNG TRƯỚC 300 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='ĐƠN HÀNG TẾT CỦA XƯỞNG THOA (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính', dau='VÍ DỤ', dieu=[
        ('Khách đặt', '2.000 HỘP QUÀ'), ('Giá mỗi hộp', '250 NGHÌN'), ('Tiền hàng nhận khi giao', '500 TRIỆU'), ('Phải nhập nguyên liệu, vỏ hộp trước', '300 TRIỆU')]),
      say=("Em giả định một công ty đặt hai nghìn hộp quà Tết, giao hàng xong mới trả tiền. "
           "Muốn làm, chị phải nhập trước ba trăm triệu tiền đường, trái cây, vỏ hộp.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'smile'), 'CHIỀU THỨ TƯ · XƯỞNG NHÀ THOA', ('THIẾU 200 TRIỆU', 'ĐI VAY NGÂN HÀNG'),
    ("Trong nhà chỉ có một trăm triệu, còn thiếu hai trăm triệu. Anh Tâm bảo cứ ra ngân hàng mà vay, đơn hàng có chữ ký đàng hoàng, lo gì. "
     "Chị Thoa đã mang tờ đơn và cuốn sổ ra phòng giao dịch gần chợ."), nguoc=True),
 dict(k='chat', short=True, cap=('"CHỊ CÓ SỔ ĐỎ', 'ĐỨNG TÊN CHỊ KHÔNG Ạ?"'), cols=CR, moc=True, chat=dict(ten='Nhân viên tín dụng', tv='Đang hoạt động', gio='15:35', mau=R_, msgs=[
        ('Nhân viên tín dụng', 'Chị có sổ đỏ đứng tên chị không ạ?'),
        ('me', 'Nhà vẫn đứng tên bố mẹ chồng em'),
        ('Nhân viên tín dụng', 'Không có tài sản bảo đảm thì khó lắm chị')]),
      say=("Nhân viên tín dụng hỏi chị có sổ đỏ đứng tên không. Nhà vẫn đứng tên bố mẹ chồng. "
           "Câu trả lời đến ngay: không có tài sản bảo đảm thì khó lắm chị.")),
 D3('cf', ('cuong', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'SÁNG THỨ NĂM · QUÁN NƯỚC', ('"NGÂN HÀNG CHỈ CHO', 'NGƯỜI CÓ NHÀ CÓ ĐẤT"'),
    ("Sáng thứ Năm, anh Tâm ra quán nước đầu ngõ. Chú Tư, hàng xóm từng mở tiệm tạp hóa, lắc đầu: ngân hàng chỉ cho người có nhà có đất vay thôi cháu ạ. "
     "Đi ngang cột điện, anh Tâm chụp lại một tờ rơi mới dán.")),
 # ---- Chương 2
 dict(k='noti', ch='Chương 2 – Tiền đi đâu?', cap=('TIỀN CÓ CHẢY', 'NHƯNG KHÔNG ĐỀU'), cols=CC, moc=True, noti=dict(gio='16:40', ngay='Thứ Năm 3/12', items=[
        ('Tin tức', 'Tóm tắt theo Hà Nội Mới · 3/12/2026', 'Số NHNN công bố tháng 9, 10 (Kafi dẫn lại): doanh nghiệp nhỏ và vừa tăng 12,37%', V_),
        ('Tin tức', 'Tóm tắt theo Hà Nội Mới · 3/12/2026', 'Tiêu dùng, mua nhà ở chỉ tăng 1,02% · kỳ so sánh: nguồn không nêu', R_)]),
      say=("Chiều thứ Năm, chị Thoa đọc một bài báo. Kafi, một công ty chứng khoán, dẫn lại số Ngân hàng Nhà nước công bố hồi tháng chín, tháng mười. "
           "Tín dụng cho doanh nghiệp nhỏ và vừa tăng hơn mười hai phần trăm, vay tiêu dùng và mua nhà ở chỉ nhích hơn một phần trăm. Báo không nêu so với mốc nào.")),
 dict(k='bars', anh=HN, cap=('TIỀN CHẢY', 'MỖI NHÓM MỘT TỐC ĐỘ'), cols=CC, moc=True,
      top='TĂNG TRƯỞNG TÍN DỤNG THEO NHÓM, % · SỐ NHNN THÁNG 9-10 QUA KAFI, HÀ NỘI MỚI 3/12/2026 · KỲ SO SÁNH: NGUỒN KHÔNG NÊU',
      bars=[('DN công nghệ cao', 39.62, G_, '39,62%'), ('Kinh doanh BĐS', 19.59, V_, '19,59%'), ('DN nhỏ và vừa', 12.37, R_, '12,37%')],
      say=("Trong cùng bài, tín dụng cho doanh nghiệp công nghệ cao tăng nhanh gấp hơn ba lần nhóm nhỏ và vừa, em tự tính. "
           "Báo chỉ nói dòng vốn phân hóa, không nói tiền của tiệm nhỏ bị chuyển sang bất động sản. "
           "Điều này nghĩa là gì với túi tiền anh chị? Tiền chảy nhanh tới đâu còn tùy người vay là ai.")),
 dict(k='giay', cap=('93,5% KHOẢN VAY', 'CẦN TÀI SẢN BẢO ĐẢM'), cols=CR, moc=True, giay=dict(
        tieu_de='TÀI SẢN BẢO ĐẢM: VIỆT NAM SO VỚI THẾ GIỚI', so='VCCI, theo Thương Trường 11/8/2026 · Thị trường Tài chính Tiền tệ 2/11/2026', dau='TIN THẬT', dieu=[
        ('Khoản vay ở Việt Nam cần tài sản bảo đảm', '93,5%'), ('Bình quân thế giới', '68,3%'), ('DN nói không có thì không vay được', '75,5%')]),
      say=("Tài sản bảo đảm là thứ người vay đem cầm cố cho ngân hàng, hay gặp nhất là sổ đỏ. Theo VCCI, ở Việt Nam, chín mươi ba phẩy năm phần trăm khoản vay cần thứ này, bình quân thế giới chỉ khoảng sáu mươi tám phần trăm. "
           "Nói dễ hình dung: cứ mười khoản vay ở mình thì hơn chín khoản phải có thứ để cầm.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ NĂM · XƯỞNG NHÀ THOA', ('KHÔNG CHỈ THIẾU TIỀN', 'CÒN THIẾU HỒ SƠ'),
    ("Chị Thoa đặt điện thoại xuống. Hóa ra chuyện không chỉ là ngân hàng có tiền hay không. Chị thiếu đúng thứ ngân hàng quen đòi. "
     "Anh Tâm hỏi: vậy những gói vay ưu đãi báo nói suốt, đi đâu cả rồi?"), nguoc=True),
 # ---- Chương 3
 dict(k='bignum', ch='Chương 3 – Phần của tiệm nhỏ còn rất mỏng', anh=HCM, cap=('GÓI HƠN 407.000 TỶ', 'PHẦN TIỆM NHỎ CHƯA TỚI 5%'), cols=CR, moc=True,
      value=4.6, fmt='{:,.1f}', unit='%', top='DƯ NỢ RIÊNG NHÓM DN NHỎ VÀ VỪA SO VỚI QUY MÔ GÓI, ĐẦU 10/2026 · VCCI 14/11/2026',
      sub='Khoảng 18.600 tỷ trên hơn 407.000 tỷ · em tự tính', col=R_,
      say=("Đây là cú lật. Có hẳn một chương trình tín dụng ưu đãi hơn bốn trăm nghìn tỷ đồng, cho doanh nghiệp nhỏ và vừa, doanh nghiệp công nghệ cao và kinh tế số. "
           "Lãi thấp hơn mặt bằng một đến hai điểm phần trăm. Ví dụ nơi khác cho vay tám phần trăm mỗi năm, thì gói này còn sáu phần trăm hoặc bảy phần trăm.")),
 dict(k='bignum', anh=HCM, cap=('DƯ NỢ RIÊNG TIỆM NHỎ', 'KHOẢNG 18.600 TỶ'), cols=CR, moc=True,
      value=18600, fmt='{:,.0f}', unit=' TỶ', top='DƯ NỢ NHÓM DN NHỎ VÀ VỪA TRONG GÓI, ĐẦU 10/2026 · VCCI 14/11/2026',
      sub='Chưa tới 5% quy mô gói · tổng đã cho vay của cả gói: nguồn không nêu', col=R_,
      say=("Dư nợ, tức số tiền đang cho vay, của riêng nhóm nhỏ và vừa trong gói, đến đầu tháng mười chỉ khoảng mười tám nghìn sáu trăm tỷ, chưa tới năm phần trăm quy mô gói. "
           "Báo không nói phần còn lại đã cho ai vay.")),
 dict(k='noti', cap=('THIẾU TÀI SẢN BẢO ĐẢM', 'KHÓ QUA KHÂU THẨM ĐỊNH'), cols=CC, moc=True, noti=dict(gio='20:10', ngay='Thứ Năm 3/12', items=[
        ('Tin tức', 'Tóm tắt theo Doanh Nhân Việt Nam · 3/12/2026', 'Phó Vụ trưởng NHNN: nhiều doanh nghiệp nhỏ và vừa thiếu tài sản bảo đảm truyền thống', V_),
        ('Tin tức', 'Tóm tắt theo Hà Nội Mới · 3/12/2026', 'Nhiều đơn vị thiếu tài sản bảo đảm nên khó đáp ứng yêu cầu thẩm định', R_)]),
      say=("Một Phó Vụ trưởng Ngân hàng Nhà nước cũng nói nhiều doanh nghiệp nhỏ và vừa vẫn khó vay vì thiếu tài sản bảo đảm truyền thống. "
           "Với túi tiền anh chị, nghĩa là ngoài chuyện tiền nhiều hay ít, hồ sơ người vay còn phải qua khâu thẩm định, tức khâu xem người vay có trả nổi không.")),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Lần trước: năm 2023, ngân hàng thừa tiền', cap=('"NĂM ĐÓ NGÂN HÀNG THỪA TIỀN', 'MÀ CHÚ VẪN KHÔNG VAY ĐƯỢC"'), cols=CC, moc=True, call=dict(ten='Chú Tư (hàng xóm)', phu='Đang gọi', mau=V_, loi=[
        'Năm 2023 báo nói ngân hàng thừa tiền', 'Chú đi vay nhập hàng vẫn bị từ chối', 'Tiền nhiều chưa chắc đến tay mình']),
      say=("Trưa thứ Sáu, chú Tư gọi sang. Chú kể năm hai nghìn không trăm hai mươi ba, báo nói ngân hàng thừa tiền, vậy mà chú đi vay nhập hàng vẫn bị từ chối. "
           "Chú Tư là nhân vật hư cấu, những con số năm ấy thì có thật.")),
 dict(k='giay', short=True, cap=('NĂM 2023: THỪA TIỀN', 'TÍN DỤNG VẪN HỤT MỤC TIÊU'), cols=CC, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (NĂM 2023)', so='Tạp chí Ngân hàng 31/1/2024 · Vietstock 26/9/2023', dau='LẦN TRƯỚC', dieu=[
        ('Định hướng tín dụng cả năm', '14% ĐẾN 15%'), ('Thực tế cả năm', '13,71%'), ('Lãi qua đêm liên ngân hàng, 9/2023', '0,15% ĐẾN 0,18%'), ('NHNN hút về qua tín phiếu', '30.000 TỶ')]),
      say=("Năm ấy, định hướng tín dụng mười bốn đến mười lăm phần trăm, cả năm chỉ tăng mười ba phẩy bảy phần trăm.")),
 dict(k='giay', short=True, cap=('NĂM 2023: THỪA TIỀN', 'TÍN DỤNG VẪN HỤT MỤC TIÊU'), cols=CC, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (NĂM 2023)', so='Tạp chí Ngân hàng 31/1/2024 · Vietstock 26/9/2023', dau='LẦN TRƯỚC', dieu=[
        ('Định hướng tín dụng cả năm', '14% ĐẾN 15%'), ('Thực tế cả năm', '13,71%'), ('Lãi qua đêm liên ngân hàng, 9/2023', '0,15% ĐẾN 0,18%'), ('NHNN hút về qua tín phiếu', '30.000 TỶ')]),
      say=("Lãi qua đêm, tức lãi ngân hàng cho nhau vay một đêm, có lúc chưa tới không phẩy hai phần trăm. "
           "Ngân hàng Nhà nước phải bán tín phiếu, tức giấy nợ ngắn hạn, cho các ngân hàng để hút bớt tiền về. "
           "Tạp chí Ngân hàng viết các ngân hàng thừa tiền, còn một số khách hàng, nhất là doanh nghiệp nhỏ và vừa, chưa đủ điều kiện vay.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: tiệm nhỏ vẫn khó vay', V_), ('Giống: điều kiện vay là cửa chặn', V_), ('Khác: 2023 hụt, nay sát mục tiêu', G_), ('Khác: 2023 hút tiền, nay bơm', G_)],
      say=("Hai điểm giống: tiệm nhỏ vẫn khó vay, và điều kiện vay vẫn là cửa chặn. "
           "Hai điểm khác: năm ấy tín dụng hụt mục tiêu, năm nay đã tiến sát. Năm ấy tiền thừa phải hút về, năm nay lãi qua đêm ngày ba mươi tháng mười một lên hơn bảy phần trăm, phải bơm thêm.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHIỀU THỨ SÁU · VĂN PHÒNG', ('"KHÔNG CÓ SỔ ĐỎ', 'THÌ EM HẾT CỬA À?"'),
    ("Chiều thứ Sáu, chị Thoa ghé văn phòng em. Chị hỏi: không có sổ đỏ thì hết cửa rồi phải không em? "
     "Em bảo chị khoan kết luận, cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHI TIẾT 1 · TỜ ĐƠN ĐẶT HÀNG', ('CHI TIẾT 1: TỜ ĐƠN', 'CŨNG LÀ MỘT THỨ ĐỂ CẦM'),
    ("Chi tiết một, tờ đơn đặt hai nghìn hộp quà. Chín mươi ba phẩy năm phần trăm khoản vay có tài sản bảo đảm là cách làm phổ biến, không phải luật bắt buộc. "
     "Một Phó Vụ trưởng Ngân hàng Nhà nước nói pháp luật không buộc phải có tài sản bảo đảm mới được vay. Một đại diện ngân hàng còn nói hợp đồng, đơn hàng có thể dùng làm tài sản bảo đảm."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 2 · CUỐN SỔ VIẾT TAY', ('CHI TIẾT 2: CUỐN SỔ', 'NGÂN HÀNG KHÔNG ĐỌC ĐƯỢC'),
    ("Chi tiết hai, cuốn sổ viết tay. Khi không có tài sản bảo đảm, ngân hàng xét phương án làm ăn và khả năng trả nợ. Tiền mặt ghi tay thì ngân hàng khó kiểm. "
     "Với hộ kinh doanh vay phục vụ nông nghiệp, nông thôn, nếu đúng diện, mức vay không cần tài sản bảo đảm đã lên tới năm trăm triệu đồng. Nhưng vẫn phải có phương án và khả năng trả nợ.")),
 D3('vp', ('trang', 'noi', 'worried'), ('huy', 'noi', 'smile'), 'CHIỀU THỨ SÁU · VĂN PHÒNG', ('"VAY QUA ỨNG DỤNG', 'NHẬN TIỀN TRONG NGÀY"'),
    ("Chị Thoa ngập ngừng kể: trưa nay chú Tư nhắc đứa cháu nhà bên vay qua ứng dụng điện thoại, nhận tiền trong ngày, chẳng ai hỏi sổ đỏ. "
     "Anh Tâm vẫn giữ tấm ảnh tờ rơi.")),
 dict(k='giay', short=True, cap=('TRẦN LÃI 20% MỖI NĂM', 'TỪ 100% CÓ THỂ LÀ TỘI'), cols=CR, moc=True, giay=dict(
        tieu_de='LÃI VAY: MỐC PHÁP LUẬT', so='VTV 9/4/2026', dau='TIN THẬT', dieu=[
        ('Lãi vay theo quy định', 'KHÔNG QUÁ 20%/NĂM'), ('Từ 100%/năm và thu lợi từ 30 triệu', 'CÓ THỂ BỊ XỬ LÝ HÌNH SỰ')]),
      say=("Theo quy định, lãi vay không được vượt hai mươi phần trăm mỗi năm. "
           "Từ một trăm phần trăm mỗi năm trở lên, kèm thu lợi từ ba mươi triệu đồng, người cho vay có thể bị xử lý hình sự.")),
 dict(k='giay', short=True, cap=('LÃI 50 TRIỆU', 'ĂN HƠN NỬA TIỀN LỜI'), cols=CR, moc=True, giay=dict(
        tieu_de='VAY 200 TRIỆU TRONG 3 THÁNG (VÍ DỤ GIẢ ĐỊNH)', so='Tiền lãi em tự tính', dau='VÍ DỤ', dieu=[
        ('Ở mức trần 20%/năm', 'LÃI 10 TRIỆU'), ('Ở mức 100%/năm', 'LÃI 50 TRIỆU'), ('Tiền lời của đơn hàng (giả định)', '80 TRIỆU')]),
      say=("Vay hai trăm triệu trong ba tháng, ở mức trần là mười triệu tiền lãi.")),
 dict(k='giay', short=True, cap=('LÃI 50 TRIỆU', 'ĂN HƠN NỬA TIỀN LỜI'), cols=CR, giay=dict(
        tieu_de='VAY 200 TRIỆU TRONG 3 THÁNG (VÍ DỤ GIẢ ĐỊNH)', so='Tiền lãi em tự tính', dau='VÍ DỤ', dieu=[
        ('Ở mức trần 20%/năm', 'LÃI 10 TRIỆU'), ('Ở mức 100%/năm', 'LÃI 50 TRIỆU'), ('Tiền lời của đơn hàng (giả định)', '80 TRIỆU')]),
      say=("Ở một trăm phần trăm mỗi năm là năm mươi triệu, hơn nửa số lời tám mươi triệu em giả định. Chưa kể chuyện đòi nợ bằng đe dọa.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 3 · TỜ RƠI CỘT ĐIỆN', ('CHI TIẾT 3: "KHÔNG CẦN THẾ CHẤP"', 'LÀ CÂU CÔNG AN CẢNH BÁO'),
    ("Chi tiết ba, tờ rơi trên cột điện: vay nhanh, không cần thế chấp, giải ngân trong ngày. Đó gần như nguyên văn câu quảng cáo mà Công an Thành phố Hồ Chí Minh khuyên người dân tuyệt đối không vay. "
     "Cửa dễ nhất có thể là cửa đắt nhất: năm mươi triệu tiền lãi trong ba tháng."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'TIỀN CHẢY THEO HỒ SƠ'), cols=CC, moc=True,
      items=[('Đơn hàng: một thứ để cầm', V_), ('Dòng tiền phải nhìn thấy được', V_), ('"Không thế chấp" là bẫy', V_)],
      say=("Ghép lại, ngân hàng nhiều tiền hay ít, nhà mình không quyết được. Nhà mình chỉ làm được hồ sơ cho thấy trả được nợ.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường hợp pháp', anh=HN, cap=('3 CON ĐƯỜNG', 'HỢP PHÁP, CÓ ĐIỀU KIỆN'), cols=CC, moc=True,
      cards=[('TỚI 500 TRIỆU', 'Hộ KD, nông nghiệp nông thôn', 'Nếu đúng diện, có phương án'), ('QUỸ BẢO LÃNH', 'Chỉ cho doanh nghiệp nhỏ', 'Cần vốn tự có từ 20%'), ('THẺ TÍN DỤNG', 'Hạn mức nhỏ, ngắn ngày', 'Trả trễ là lãi cao')],
      say=("Ba con đường hợp pháp, đường nào cũng có điều kiện. Một, hộ kinh doanh vay phục vụ nông nghiệp, nông thôn, có thể không cần tài sản bảo đảm nếu đúng diện. "
           "Hai, quỹ bảo lãnh tín dụng, tức quỹ cam kết trả thay nếu người vay không trả được. Ở Thành phố Hồ Chí Minh, quỹ chỉ bảo lãnh cho doanh nghiệp nhỏ và vừa, chủ góp từ hai mươi phần trăm vốn. "
           "Hộ kinh doanh như nhà chị Thoa chưa thuộc diện này. Ba, hạn mức thẻ tín dụng, hợp khoản nhỏ, ngắn ngày, trả trễ thì lãi rất cao.")),
 dict(k='chat', cap=('KHÁCH ĐỒNG Ý', 'ĐẶT CỌC 30%'), cols=CC, moc=True, chat=dict(ten='Khách đặt hộp quà', tv='Đang hoạt động', gio='19:45', mau=G_, msgs=[
        ('me', 'Bên em xin đặt cọc 30% để nhập nguyên liệu ạ'),
        ('Khách đặt hộp quà', 'Được, mai chị chuyển 150 triệu'),
        ('me', 'Dạ, em gửi hợp đồng có ghi khoản cọc ạ')]),
      say=("Tối đó, chị Thoa lần đầu nhắn khách xin đặt cọc ba mươi phần trăm. Khách đồng ý chuyển một trăm năm mươi triệu vào tài khoản, ghi trong hợp đồng.")),
 dict(k='giay', cap=('CHỈ CÒN THIẾU 50 TRIỆU', 'HỒ SƠ ĐÃ ĐỔI KHÁC'), cols=CC, moc=True, giay=dict(
        tieu_de='HỒ SƠ MỚI CỦA XƯỞNG THOA (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính', dau='VÍ DỤ', dieu=[
        ('Hợp đồng 2.000 hộp, khách đã cọc', '150 TRIỆU'), ('Tiền bán hàng từ nay', 'QUA TÀI KHOẢN'), ('Còn cần vay thêm', '50 TRIỆU'), ('Tờ rơi cột điện', 'ĐÃ XÓA ẢNH')]),
      say=("Hồ sơ mới khác hẳn. Hợp đồng có khoản cọc, tiền bán hàng từ nay qua tài khoản, số cần vay chỉ còn năm mươi triệu. "
           "Anh Tâm xóa tấm ảnh tờ rơi.")),
 D3('pk', ('trang', 'noi', 'smile'), ('hung', 'noi', 'relief'), 'TỐI THỨ BẢY · XƯỞNG NHÀ THOA', ('CHƯA CHẮC ĐƯỢC VAY', 'NHƯNG KHÔNG VAY NÓNG'),
    ("Tối thứ Bảy, hai vợ chồng soạn lại hồ sơ, thứ Hai mang ra ngân hàng hỏi gói vay hộ kinh doanh. Chưa ai hứa chắc được duyệt. "
     "Nhưng chị Thoa nói, dù kết quả ra sao, nhà chị sẽ không gọi số điện thoại trên tờ rơi.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'MAI CẦN VAY, GÕ CỬA NÀO?'), cols=CC, moc=True,
      items=[('A. Thu nhập đi qua tài khoản', G_), ('B. Chỉ có sổ đỏ để thế chấp', V_), ('C. Chỉ còn cửa "không thế chấp"', R_)],
      say=("Phép thử: giả sử mai cần vay một khoản bằng hai tháng thu nhập, nhà mình gõ được cửa nào? "
           "A, lương hoặc tiền bán hàng đi qua tài khoản đều đặn. B, không có dòng tiền rõ ràng, chỉ trông vào sổ đỏ. "
           "C, chỉ còn những lời mời vay không cần thế chấp. Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY TỚI TẾT'), cols=CC, moc=True,
      items=[('Số tín dụng cả năm 2026', V_), ('Đợt hoán đổi đáo hạn 6/2027', V_), ('Quy định mới về quỹ bảo lãnh', V_)],
      say=("Ba điều nên theo dõi. Một, số tín dụng cả năm. "
           "Hai, đợt hoán đổi vừa rồi đáo hạn khoảng đầu tháng sáu năm sau, lúc ngân hàng trả lại tiền đã mượn. Ba, quy định mới về quỹ bảo lãnh, còn là dự thảo.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('NHÀ ĐẤT CHƯA CÓ', 'HỒ SƠ THÌ LÀM ĐƯỢC'),
    ("Sáng Chủ nhật, chú Tư lại nói câu cũ: ngân hàng chỉ cho người có nhà có đất vay thôi. Lần này anh Tâm cười, rót trà cho chú và đáp: "
     "nhà đất thì cháu chưa có, nhưng hợp đồng với sổ sách thì cháu làm cho ra hồn được, chú ạ."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'MAI CẦN VAY, GÕ CỬA NÀO?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: nếu mai cần vay, nhà anh chị ở mức A, B hay C? Nhà nào chọn C thì kể em nghe, em cùng tính nên chuẩn bị giấy tờ gì trước nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Tín Dụng Tăng 14,4%, Phần Doanh Nghiệp Nhỏ Ở Gói Dưới 5%?'
MT = ("Cuối năm 2026, NHNN cho các ngân hàng mượn thêm gần 50.000 tỷ đồng (hoán đổi 2 tỷ USD, đợt thứ hai kể từ đầu tháng 11), tín dụng đến cuối tháng 11 đã tăng 14,4%, sát định hướng khoảng 15%. Vậy mà chị Thoa, chủ một xưởng mứt và hộp quà Tết nhỏ, cần 200 triệu nhập hàng thì bị hỏi sổ đỏ. "
      "Tiền đi đâu? Vì sao trong gói ưu đãi hơn 407.000 tỷ, dư nợ riêng của nhóm doanh nghiệp nhỏ và vừa chưa tới 5% quy mô gói? Ba chi tiết, một lần trước (năm 2023, ngân hàng thừa tiền), ba con đường hợp pháp và một phép thử 5 phút. "
      "Thoa, Tâm, chú Tư là nhân vật hư cấu; số liệu là thật. Video không hướng dẫn vay qua ứng dụng hay tín dụng đen.\n\n"
      "Nguồn số liệu:\n"
      "• Hà Nội Mới 2/12/2026; Công Luận 2/12/2026 (\"NHNN tiếp tục thông báo... thêm 2 tỷ USD nữa\"): hoán đổi ngoại tệ thêm 2 tỷ USD, kỳ hạn 6 tháng, bổ sung gần 50.000 tỷ đồng cho cuối 2026, đầu 2027. Đợt đầu: Thị trường Tài chính Tiền tệ 13/11/2026 – ngày 9/11 gần 50.000 tỷ được cung ứng qua hoán đổi 2 tỷ USD, đáo hạn khoảng 5/2027\n"
      "• Hà Nội Mới 3/12/2026 (\"Điều tiết thanh khoản ngân hàng\"): NHNN – đến 13/11 dư nợ khoảng 21 triệu tỷ, +13,26%; số NHNN được Kafi Research (công ty chứng khoán) dẫn lại trong tháng 9 và 10/2026, kỳ so sánh nguồn không nêu: tín dụng DN công nghệ cao +39,62%, xuất khẩu +33,32%, kinh doanh BĐS +19,59%, DN nhỏ và vừa +12,37%, tiêu dùng và mua nhà ở +1,02%; "
      "lãi suất qua đêm liên ngân hàng 7,16% ngày 30/11; đợt hoán đổi này dùng hết là 48.896 tỷ, đáo hạn đầu 6/2027; nhiều đơn vị thiếu tài sản bảo đảm nên khó đáp ứng yêu cầu thẩm định\n"
      "• Người Quan Sát 3/12/2026; Doanh Nhân Việt Nam 3/12/2026: Phó Vụ trưởng Vụ Tín dụng các ngành kinh tế (NHNN) – tín dụng đến cuối tháng 11/2026 tăng 14,4%; nhiều DN nhỏ và vừa khó tiếp cận vốn vì thiếu tài sản bảo đảm truyền thống\n"
      "• VietnamPlus 11/1/2026: NHNN dự kiến tăng trưởng tín dụng toàn hệ thống 2026 khoảng 15%\n"
      "• VCCI 14/11/2026 (theo Tạp chí Đầu tư Tài chính, số liệu VietnamFinance): đến đầu tháng 10/2026, dư nợ của nhóm SME khoảng 18.600 tỷ đồng, chưa đến 5% quy mô chương trình tín dụng hơn 407.000 tỷ đồng (chương trình cho cả SME, DN công nghệ cao, kinh tế số; nguồn không nêu tổng đã cho vay của cả gói); Báo Tin tức 1/12/2026 (NHNN): chương trình trên 407.000 tỷ, lãi thấp hơn bình quân 1-2%/năm\n"
      "• Thương Trường 11/8/2026 (VCCI): 93,5% khoản vay ở Việt Nam cần tài sản bảo đảm; Thị trường Tài chính Tiền tệ 2/11/2026: 93,5% so với bình quân thế giới 68,3%; Báo cáo Kinh tế tư nhân Việt Nam 2025 của VCCI – 75,5% doanh nghiệp nói không có tài sản bảo đảm thì không vay được\n"
      "• Thanh Niên 8/6/2026: Phó Vụ trưởng (NHNN) – pháp luật không quy định khách hàng phải có tài sản bảo đảm mới được vay; ngân hàng xét phương án sử dụng vốn khả thi và khả năng trả nợ\n"
      "• Diễn đàn Doanh nghiệp 13/11/2026: đại diện một ngân hàng tại hội thảo VCCI – hợp đồng, đơn hàng đầu ra với đối tác có thể dùng làm tài sản bảo đảm\n"
      "• Công an Nhân dân 21/6/2025: Nghị định 156/2025/NĐ-CP (hiệu lực 1/7/2025, tín dụng phục vụ nông nghiệp, nông thôn) – tổ hợp tác, hộ kinh doanh được vay không tài sản bảo đảm tới 500 triệu đồng (trước 300 triệu)\n"
      "• Đại biểu Nhân dân 9/6/2026: Quỹ Bảo lãnh tín dụng cho DNNVV TP.HCM (QĐ 3204/QĐ-UBND) – bảo lãnh tối đa 100% giá trị khoản vay; đối tượng là DN nhỏ và vừa; vốn chủ sở hữu tối thiểu 20%; có biện pháp bảo đảm; Vietstock 26/5/2026: dự thảo quy định mới về quỹ bảo lãnh tín dụng cho DNNVV\n"
      "• VTV 9/4/2026: lãi vay theo quy định không vượt 20%/năm; từ 100%/năm trở lên và thu lợi bất chính từ 30 triệu đồng có thể bị xử lý về tội cho vay lãi nặng; CafeF 13/2/2026 (Công an TP.HCM): tuyệt đối không vay qua ứng dụng, mạng xã hội quảng cáo \"vay nhanh, không cần thế chấp, giải ngân trong ngày\"\n"
      "• Lần trước – Tạp chí Ngân hàng 31/1/2024: năm 2023 tín dụng tăng 13,71%, định hướng 14-15% (Chỉ thị 01/CT-NHNN); TCTD \"thừa tiền\"; một số khách hàng, chủ yếu DNNVV, chưa đáp ứng điều kiện vay; Vietstock 26/9/2023: NHNN phát hành tổng 30.000 tỷ tín phiếu, lãi qua đêm liên ngân hàng 0,15-0,18%\n"
      "• Em tự tính: 15% - 14,4% = 0,6 điểm phần trăm; 18.600 ÷ 407.000 ≈ 4,6% (dư nợ riêng nhóm SME so với quy mô gói); ví dụ lãi 8%/năm giảm 1-2 điểm còn 6-7%; 50 ÷ 80 = 62,5% tiền lời; 39,62 ÷ 12,37 ≈ 3,2 lần. Ví dụ giả định xưởng Thoa: 2.000 hộp × 250 nghìn = 500 triệu; nhập trước 300 triệu, có sẵn 100 triệu, thiếu 200 triệu; "
      "vay 200 triệu 3 tháng: ở 20%/năm lãi 200 × 20% × 3/12 = 10 triệu, ở 100%/năm lãi 50 triệu; lời đơn hàng giả định 80 triệu; cọc 30% × 500 = 150 triệu. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Tín dụng, lãi suất, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính khoản vay nhà mình cho an toàn: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-09', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 9/12 đã đủ thì chuyển 10/12 17:00 hoặc kho dự phòng (đề dùng được tới khi NHNN công bố tín dụng cả năm 2026, khoảng đầu 1/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['tín dụng 2026', 'tăng trưởng tín dụng 14,4%', 'doanh nghiệp nhỏ khó vay vốn', 'hộ kinh doanh vay vốn', 'tài sản bảo đảm', 'vay không thế chấp', 'hỗ trợ thanh khoản cuối năm', 'tín dụng đen', 'quỹ bảo lãnh tín dụng', 'chứng khoán Huy Nguyễn'],
    bia_hook=['GÓI 407.000 TỶ', 'TIỆM NHỎ: 4,6%'], badge='CHƯA TỚI 5% QUY MÔ GÓI', bia_anh=HCM,
    bia_hook_b=['GẦN 50.000 TỶ', 'VẪN HỎI SỔ ĐỎ'], badge_b='BƠM THÊM CUỐI NĂM',
    bia_hook_c=['KHÔNG SỔ ĐỎ', 'HẾT CỬA VAY?'], badge_c='BA CON ĐƯỜNG HỢP PHÁP',
    reel_hook='TÍN DỤNG TĂNG 14,4%|TIỆM NHỎ VẪN BỊ HỎI SỔ ĐỎ???',
    fb_post=("Tín dụng đến cuối tháng 11/2026 tăng 14,4%, sát định hướng khoảng 15% (NHNN). NHNN còn cho các ngân hàng mượn thêm gần 50.000 tỷ dịp cuối năm.\n"
             "👉 Nhưng trong gói ưu đãi hơn 407.000 tỷ, dư nợ riêng nhóm doanh nghiệp nhỏ và vừa chưa tới 5% quy mô gói\n👉 93,5% khoản vay ở Việt Nam cần tài sản bảo đảm, thế giới khoảng 68,3% (VCCI)\n"
             "Nếu mai cần vay, nhà anh chị gõ được cửa nào?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: TÍN DỤNG TĂNG 14,4%%, TIỆM NHỎ VẪN KHÓ VAY (NV1 4/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
