# -*- coding: utf-8 -*-
# NV1 5/12/2026 04:00 – VIDEO DÀI kênh chính "Đóng gần 100 triệu, muốn rút chỉ còn hơn 10 triệu: vì sao?" (sửa theo người chấm 5/12)
# Đề NV1 giao: bảo hiểm nhân thọ liên kết đầu tư bán kèm khoản vay/sổ tiết kiệm. Trung lập: bảo hiểm có giá trị bảo vệ thật; KHÔNG nêu tên ngân hàng/DN bảo hiểm thật; không hô mua/huỷ; không nói giá cổ phiếu.
# Nguồn (đã mở trang gốc 5/12/2026, xem MT): CafeF 27/8/2025 (đóng hơn 20 triệu/năm, hơn 4 năm, xấp xỉ 100 triệu, nếu rút chỉ hơn 10 triệu; phạt tới 90% năm 1-3);
#   CafeF 14/8/2025 (năm 1-2 giá trị hoàn lại thường bằng 0; năm 4-5 có thể chỉ bằng 20% tiền đã đóng); Luật sư Việt Nam (lsvn.vn) 1/7/2023 (Bộ Tài chính công bố 30/6/2023 kết luận thanh tra 4 DN BHNT bán qua ngân hàng; tư vấn không đảm bảo chất lượng, khách hàng không hiểu rõ sản phẩm);
#   Tuổi Trẻ 1/4/2024 (kết luận thanh tra 1 DN BHNT: 57% hủy, mất hiệu lực năm đầu với HĐ mua qua ngân hàng, tính theo phí – tỷ lệ duy trì theo phí 43%, năm 2022; 2022: 73.474 HĐ qua ngân hàng, 4.440 HĐ hủy trong 21 ngày cân nhắc = 6%, hoàn 222,8 tỷ);
#   Báo Đầu tư 30/12/2023 (doanh thu phí BHNT 2023 ước gần 156.000 tỷ, giảm 12,5%); Thị trường Tài chính Tiền tệ 29/10/2026 (số liệu IAV 9 tháng 2026: phí BHNT ~101.621 tỷ, khai thác mới 15.894 tỷ giảm 10,6%; HĐ khai thác mới 1.141.841 tăng 4,3%; tử kỳ 50,3% số HĐ mới; LKĐT mới giảm 23%;
#   11.252.913 HĐ còn hiệu lực, LKĐT 67,4%; kênh ngân hàng gần 45% phí khai thác mới) – KHÔNG dùng 55.733 tỷ chi trả vì không tách phần bồi thường; VietnamFinance qua Stockbiz 30/6/2024 (1 SP LKĐT phí ban đầu 85% năm 1, 75% năm 2, 20% năm 3; TT67 trần 50%/30%/20%);
#   thuvienphapluat – Thông tư 67/2023/TT-BTC Điều 22 k3 (trần phí ban đầu SP LKĐT: năm 1 50%, năm 2 30%, năm 3-5 20%), Điều 27 k5 (thời gian cân nhắc tính từ ngày bên mua xác nhận đã nhận tài liệu);
#   VnEconomy 14/11/2023 (TT67: 60 ngày trước/sau giải ngân; ghi âm tư vấn LKĐT; 21 ngày cân nhắc); LuatVietnam (TT67 hiệu lực 2/11/2023; ghi âm chậm nhất sau 1 năm); Người Quan sát 2/7/2024 (Luật Các TCTD 2024 Điều 15, hiệu lực 1/7/2024: cấm gắn bán bảo hiểm không bắt buộc với dịch vụ ngân hàng);
#   Tiền Phong 26/4/2023 (giá trị hoàn lại tích luỹ nhanh hơn về sau, thường sau 7-10 năm); LuatVietnam 2026 (Thông tư 96/2026/TT-BTC ngày 2/7/2026 sửa TT67: điều chỉnh phí phải báo bằng văn bản trước ít nhất 3 tháng; hoa hồng/thưởng đại lý mới áp dụng từ 1/1/2027);
#   VnBusiness 31/12/2024 (lãi 12 tháng điều kiện thường năm 2024 dao động 4,7-6,05%; nhóm NH lớn 4,6-4,8%).
# Hợp đồng cô Hiền giả định ký 12/2023 (sau TT67 2/11/2023): KHÔNG khẳng định HĐ của cô bị chặn trần 50% vì VietnamFinance 30/6/2024 nói SP cũ đã duyệt vẫn bán; lời chỉ nói trần áp cho SP LKĐT theo TT67, mức đúng nằm trong bảng.
# Cách tính (em tự tính, python): 20 x 3 = 60 triệu; giả định nhận lại 20% (mức CafeF nêu cho năm 4-5; năm 3 tạm dùng mức này, số thật xem bảng) = 12 triệu;
#   gửi tiết kiệm 20 triệu đầu mỗi năm, lãi 5%/năm (VnBusiness 31/12/2024: lãi 12 tháng điều kiện thường 2024 dao động 4,7-6,05%), tái tục: 20 x (1,05^3 + 1,05^2 + 1,05) = 66,20 triệu; 66,2 - 12 = 54,2 (khoảng 54 triệu); 54,2 / 7 (lương hưu giả định) = 7,7 (gần 8 tháng);
#   20 / 7 = 2,9 (gần 3 tháng lương hưu); hơn 10 / xấp xỉ 100 = khoảng 10%; 222,8 tỷ / 4.440 HĐ = 50,2 triệu/HĐ (khoảng 50 triệu); 67,4% ~ 2/3.
# Cô Hiền, Vinh, chú Sáu là nhân vật hư cấu; mọi số hợp đồng của cô Hiền là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH"). Không nêu tên ngân hàng/DN bảo hiểm thật.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261205_0304'
KEY = 'CH1012BH'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

HIEN = 'trang'; VINH = 'hung'; SAU = 'cuong'
S = [
 dict(k='noti', ch='Mở đầu', cap=('ĐÓNG GẦN 100 TRIỆU', 'MUỐN RÚT: CÒN HƠN 10 TRIỆU'), cols=CR, noti=dict(gio='20:40', ngay='Thứ Bảy 21/11', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 27/8/2025', 'Đóng hơn 20 triệu/năm, sau hơn 4 năm muốn rút: được báo chỉ nhận hơn 10 triệu', R_),
        ('Thông báo', 'Hợp đồng của mẹ (cô Hiền)', 'Nhắc kỳ phí năm thứ 4: 20.000.000 đồng', V_)]),
      say=("Hợp đồng bảo hiểm nhà anh chị đang đóng bao nhiêu tiền một năm, và nếu huỷ hôm nay thì nhận lại được bao nhiêu? "
           "Một người ở Hà Nội đóng hơn bốn năm, gần một trăm triệu, muốn rút ra thì được báo chỉ nhận về hơn mười triệu đồng. "
           "Vinh vừa đọc xong thì điện thoại mẹ anh báo: kỳ phí năm thứ tư, hai mươi triệu đồng.")),
 dict(k='bignum', short=True, anh=HCM, cap=('ĐÓNG GẦN 100 TRIỆU', 'NHẬN LẠI CHỪNG 10%'), cols=CR,
      value=10, fmt='{:,.0f}', unit='%', top='SỐ NHẬN VỀ SO VỚI SỐ ĐÃ ĐÓNG · EM TỰ TÍNH',
      sub='Hơn 10 triệu chia gần 100 triệu · theo CafeF 27/8/2025', col=R_,
      say=("Số được báo nhận về chỉ chừng mười phần trăm số đã đóng. Cuối phim em gửi anh chị một phép thử năm phút để tự soi hợp đồng nhà mình. "
           "Còn hai mươi triệu mỗi năm của mẹ Vinh, cô vẫn tưởng là một cuốn sổ tiết kiệm.")),
 D3('pk', (HIEN, 'noi', 'smile'), (VINH, 'dienthoai', 'worried'), 'TỐI THỨ BẢY · CẦN THƠ', ('"SỔ TIẾT KIỆM CỦA MẸ"', 'SAO LẠI CÓ KỲ PHÍ?'),
    ("Em, Huy Nguyễn, kể chuyện cô Hiền. Nhân vật hư cấu, số liệu thật. Cô Hiền năm mươi bảy tuổi, giáo viên tiểu học ở Cần Thơ, nghỉ hưu sớm. "
     "Con trai cô là Vinh, làm ở Thành phố Hồ Chí Minh, vừa về nghỉ phép một tuần với mẹ. Vinh hỏi kỳ phí gì. "
     "Cô Hiền cười: sổ tiết kiệm mẹ gửi ở ngân hàng, năm nào người ta cũng nhắc đóng thêm.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Cuốn giấy dày chưa từng mở', V_), ('2. Cuộc gọi hỏi đã nhận giấy', V_), ('3. "Cứ coi như gửi tiết kiệm"', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, cuốn giấy dày chưa từng mở. "
           "Hai, cuộc gọi hỏi cô đã nhận đủ giấy chưa. Ba, câu của chị nhân viên: cứ coi như gửi tiết kiệm.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Cuốn giấy trong hộp sổ hưu', cap=('SỔ TIẾT KIỆM CỦA MẸ?', 'BÌA GHI LIÊN KẾT ĐẦU TƯ'), cols=CR, moc=True, giay=dict(
        tieu_de='HỢP ĐỒNG CỦA CÔ HIỀN (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · ký tháng 12/2023', dau='VÍ DỤ', dieu=[
        ('Loại hợp đồng', 'BẢO HIỂM LIÊN KẾT ĐẦU TƯ'), ('Nơi ký', 'TẠI QUẦY, LÚC TẤT TOÁN SỔ'), ('Phí mỗi năm', '20 TRIỆU'), ('Đã đóng 3 năm', '60 TRIỆU')]),
      say=("Cạnh sổ lương hưu của mẹ, Vinh thấy một cuốn giấy dày, bìa ghi bảo hiểm liên kết đầu tư. "
           "Cuối năm hai nghìn không trăm hai mươi ba, cô ra ngân hàng tất toán sổ tiết kiệm và được mời sang gói này. "
           "Em giả định cô đóng hai mươi triệu mỗi năm, ba năm là sáu mươi triệu đồng. "
           "Loại này vừa bảo vệ khi có rủi ro, vừa đem một khoản tiền phí đi đầu tư, lên xuống chứ không cố định như lãi tiết kiệm.")),
 D3('pk', (HIEN, 'noi', 'smile'), (VINH, 'noi', 'worried'), 'TỐI THỨ BẢY · PHÒNG KHÁCH', ('"CHỊ ẤY NÓI RÕ RỒI', 'ĐỌC LÀM GÌ CON"'),
    ("Vinh hỏi mẹ đã đọc cuốn này chưa. Cô Hiền xua tay: chị nhân viên nói rõ rồi, cứ coi như gửi tiết kiệm, mười năm rút ra cả gốc lẫn lãi. "
     "Hôm ký xong, chị ấy còn gọi điện hỏi cô đã nhận đủ giấy tờ chưa. Cô bảo nhận rồi, cảm ơn em, rồi cất cuốn giấy vào hộp."), nguoc=True),
 # ---- Chương 2
 dict(k='call', ch='Chương 2 – Huỷ bây giờ, nhận lại bao nhiêu?', cap=('"HUỶ BÂY GIỜ', 'NHẬN GIÁ TRỊ HOÀN LẠI"'), cols=CC, moc=True, call=dict(ten='Tổng đài chăm sóc khách hàng', phu='Đang gọi', mau=V_, loi=[
        'Hợp đồng vẫn đang có hiệu lực', 'Huỷ bây giờ: nhận giá trị hoàn lại', 'Số cụ thể xem bảng trong hợp đồng']),
      say=("Sáng Chủ nhật, Vinh gọi tổng đài. Nếu huỷ bây giờ, khách nhận giá trị hoàn lại, tức số tiền trả lại khi huỷ trước hạn, không phải tổng phí đã đóng.")),
 dict(k='noti', cap=('NĂM ĐẦU THƯỜNG BẰNG 0', 'NĂM THỨ 4, 5 CÓ THỂ CHỈ 20%'), cols=CR, moc=True, noti=dict(gio='09:20', ngay='Chủ nhật 22/11', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 14/8/2025', 'Huỷ năm thứ nhất, thứ hai: giá trị hoàn lại thường bằng 0', R_),
        ('Tin tức', 'Tóm tắt theo CafeF · 14/8/2025', 'Năm thứ 4, 5: có thể chỉ bằng 20% số tiền đã đóng', V_)]),
      say=("Theo một bài trên CafeF, huỷ trong hai năm đầu, giá trị hoàn lại thường bằng không. "
           "Sang năm thứ tư, thứ năm, có thể chỉ bằng hai mươi phần trăm số đã đóng.")),
 dict(k='giay', short=True, cap=('ĐÓNG 60 TRIỆU', 'HUỶ CÒN KHOẢNG 12 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='PHÉP TÍNH CỦA VINH (VÍ DỤ GIẢ ĐỊNH)', so='Em tự tính · lãi tiết kiệm giả định 5%/năm', dau='VÍ DỤ', dieu=[
        ('Đã đóng 3 năm', '60 TRIỆU'), ('Huỷ, giả định nhận 20%', 'KHOẢNG 12 TRIỆU'), ('Nếu gửi tiết kiệm 3 năm', 'KHOẢNG 66,2 TRIỆU'), ('Chênh lệch', 'KHOẢNG 54 TRIỆU')]),
      say=("Em giả định cô Hiền nhận lại hai mươi phần trăm, mức một bài báo nêu cho năm thứ tư, thứ năm. Số thật nằm trong bảng giá trị hoàn lại. "
           "Hai mươi phần trăm của sáu mươi triệu là khoảng mười hai triệu đồng.")),
 dict(k='giay', short=True, cap=('NẾU GỬI TIẾT KIỆM', 'SAU 3 NĂM: KHOẢNG 66,2 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='NẾU GỬI TIẾT KIỆM (VÍ DỤ GIẢ ĐỊNH)', so='Em tự tính · lãi 12 tháng năm 2024 phổ biến 4,7–6,05% (VnBusiness 31/12/2024)', dau='VÍ DỤ', dieu=[
        ('Gửi mỗi năm', '20 TRIỆU'), ('Kỳ hạn', '12 THÁNG, TÁI TỤC'), ('Lãi giả định', '5%'), ('Sau 3 năm', 'KHOẢNG 66,2 TRIỆU')]),
      say=("Còn nếu mỗi năm gửi tiết kiệm hai mươi triệu, kỳ hạn mười hai tháng, em giả định lãi năm phần trăm, mức phổ biến mấy năm qua. "
           "Sau ba năm, số tiền ấy thành khoảng sáu mươi sáu triệu hai trăm nghìn đồng.")),
 dict(k='bars', anh=HN, cap=('SAU 3 NĂM', 'HAI CON ĐƯỜNG XA NHAU'), cols=CR, moc=True,
      top='TRIỆU ĐỒNG · VÍ DỤ GIẢ ĐỊNH CỦA CÔ HIỀN · EM TỰ TÍNH',
      bars=[('Gửi tiết kiệm', 66.2, G_, '66,2 triệu'), ('Đã đóng phí', 60, V_, '60 triệu'), ('Huỷ nhận lại', 12, R_, '12 triệu')],
      say=("Khoảng cách là khoảng năm mươi tư triệu đồng. Điều này nghĩa là gì với túi tiền anh chị? "
           "Em giả định lương hưu của cô Hiền bảy triệu mỗi tháng, thì khoản chênh ấy bằng gần tám tháng lương hưu.")),
 D3('pk', (VINH, 'noi', 'worried'), (HIEN, 'noi', 'worried'), 'TRƯA CHỦ NHẬT · PHÒNG KHÁCH', ('"VẬY BA NĂM QUA', 'MẸ KHÔNG ĐƯỢC GÌ SAO?"'),
    ("Vinh định nói mẹ dừng ngay. Cô Hiền im một lúc rồi hỏi lại: thế ba năm qua, lỡ mẹ có chuyện gì, hợp đồng này có lo cho mẹ không? "
     "Vinh khựng lại, anh chưa đọc trang quyền lợi.")),
 # ---- Chương 3
 dict(k='call', ch='Chương 3 – Lần trước: năm 2023', cap=('"CHÚ HUỶ NĂM 2023', 'MẤT GẦN HẾT TIỀN PHÍ"'), cols=CC, moc=True, call=dict(ten='Chú Sáu (hàng xóm)', phu='Đang gọi', mau=V_, loi=[
        'Năm 2022 chú vay tiền sửa nhà', 'Được mời mua kèm bảo hiểm', 'Năm sau huỷ, nhận lại chẳng bao nhiêu']),
      say=("Chiều đó chú Sáu hàng xóm kể: năm hai nghìn không trăm hai mươi hai chú vay ngân hàng sửa nhà, được mời mua kèm bảo hiểm, năm sau huỷ, nhận lại chẳng bao nhiêu. "
           "Chú Sáu là nhân vật hư cấu, con số năm ấy thì có thật.")),
 dict(k='giay', cap=('2023: THANH TRA', '4 DOANH NGHIỆP'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · BÁN BẢO HIỂM QUA NGÂN HÀNG', so='Luật sư VN 1/7/2023', dau='TIN THẬT', dieu=[
        ('Bộ Tài chính công bố 30/6/2023', 'THANH TRA 4 DOANH NGHIỆP'), ('Kết luận nêu', 'TƯ VẤN KHÔNG ĐẢM BẢO CHẤT LƯỢNG'), ('Hệ quả', 'KHÁCH KHÔNG HIỂU RÕ SẢN PHẨM')]),
      say=("Năm hai nghìn không trăm hai mươi ba, Bộ Tài chính công bố thanh tra bốn doanh nghiệp bảo hiểm nhân thọ bán qua ngân hàng. Có nơi tư vấn kém, khách không hiểu rõ sản phẩm.")),
 dict(k='giay', cap=('57% TIỀN PHÍ THUỘC', 'HỢP ĐỒNG BỎ NĂM ĐẦU'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · MỘT DOANH NGHIỆP, NĂM 2022', so='Kết luận thanh tra, theo Tuổi Trẻ 1/4/2024', dau='TIN THẬT', dieu=[
        ('Kênh bán', 'QUA NGÂN HÀNG'), ('Cách tính', 'THEO SỐ PHÍ'), ('Huỷ, mất hiệu lực năm đầu', '57%')]),
      say=("Ở một doanh nghiệp khác, năm hai nghìn không trăm hai mươi hai, có một con số về hợp đồng mua qua ngân hàng. Cứ mười đồng phí của nhóm này thì gần sáu đồng thuộc về hợp đồng bị huỷ hoặc mất hiệu lực ngay năm đầu. "
           "Mất hiệu lực là ngừng đóng phí, hết bảo vệ.")),
 dict(k='noti', cap=('NĂM 2023: PHÍ NHÂN THỌ', 'GIẢM 12,5%'), cols=CC, moc=True, noti=dict(gio='07:00', ngay='Thứ Bảy 30/12/2023', items=[
        ('Tin tức', 'Tóm tắt theo Báo Đầu tư · 30/12/2023', 'Doanh thu phí bảo hiểm nhân thọ 2023 ước gần 156.000 tỷ, giảm 12,5%', R_),
        ('Tin tức', 'Tóm tắt theo Báo Đầu tư · 30/12/2023', 'Lần đầu tăng trưởng âm trong 20 năm của ngành', V_)]),
      say=("Cả năm ấy, doanh thu phí bảo hiểm nhân thọ ước giảm mười hai phẩy năm phần trăm, lần đầu đi lùi trong hai mươi năm. "
           "Đại diện cơ quan quản lý gọi đó là khủng hoảng niềm tin.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: được mời mua ở ngân hàng', V_), ('Giống: huỷ sớm, nhận lại ít', V_), ('Khác: luật cấm gắn với vay, gửi', G_), ('Khác: tư vấn phải ghi âm', G_)],
      say=("So với lần trước, hai điểm giống: vẫn có thể được mời mua tại quầy, và huỷ sớm vẫn nhận lại ít. "
           "Hai điểm khác. Một, từ tháng bảy năm hai nghìn không trăm hai mươi tư, luật cấm ngân hàng gắn bảo hiểm không bắt buộc với khoản vay hay dịch vụ của mình. "
           "Hai, tư vấn bảo hiểm liên kết đầu tư phải được ghi âm. Hợp đồng của cô Hiền ký trước cả hai mốc ấy.")),
 # ---- Chương 4
 dict(k='noti', ch='Chương 4 – Bây giờ thị trường ra sao?', cap=('9 THÁNG 2026: PHÍ HỢP ĐỒNG', 'MỚI KÝ GIẢM 10,6%'), cols=CC, moc=True, noti=dict(gio='21:05', ngay='Thứ Hai 23/11', items=[
        ('Tin tức', 'Tóm tắt theo Thị trường Tài chính Tiền tệ · 29/10/2026', '9 tháng 2026: phí hợp đồng nhân thọ mới ký 15.894 tỷ, giảm 10,6%', R_),
        ('Tin tức', 'Tóm tắt theo Thị trường Tài chính Tiền tệ · 29/10/2026', 'Hợp đồng liên kết đầu tư mới giảm 23%; tử kỳ chiếm 50,3% hợp đồng mới', V_)]),
      say=("Còn bây giờ? Chín tháng năm nay, phí hợp đồng nhân thọ mới ký giảm mười phẩy sáu phần trăm. "
           "Hợp đồng liên kết đầu tư mới giảm hai mươi ba phần trăm.")),
 dict(k='giay', cap=('CỨ 3 HỢP ĐỒNG CÒN HIỆU LỰC', 'CÓ 2 LÀ LIÊN KẾT ĐẦU TƯ'), cols=CC, moc=True, giay=dict(
        tieu_de='HỢP ĐỒNG NHÂN THỌ CÒN HIỆU LỰC · CUỐI THÁNG 9/2026', so='Hiệp hội Bảo hiểm VN, theo Thị trường Tài chính Tiền tệ 29/10/2026', dau='TIN THẬT', dieu=[
        ('Hợp đồng còn hiệu lực', 'HƠN 11,25 TRIỆU'), ('Phần là liên kết đầu tư', '67,4%'), ('Phí hợp đồng mới ký qua ngân hàng', 'GẦN 45%')]),
      say=("Hơn một nửa hợp đồng mới là tử kỳ, loại chỉ bảo vệ, không tích luỹ. Nhưng cả thị trường vẫn còn hơn mười một triệu hợp đồng nhân thọ có hiệu lực, cứ ba hợp đồng thì khoảng hai là liên kết đầu tư. "
           "Điều này nghĩa là gì với túi tiền anh chị? Rất nhiều nhà đang giữ đúng loại hợp đồng như của cô Hiền.")),
 D3('pk', (VINH, 'dienthoai', 'worried'), (HIEN, 'noi', 'worried'), 'TỐI THỨ HAI · PHÒNG KHÁCH', ('"HỢP ĐỒNG CỦA MẸ LÀ MỘT', 'TRONG HƠN 11 TRIỆU"'),
    ("Vinh đọc số ấy cho mẹ nghe: vậy hợp đồng của mẹ là một trong hơn mười một triệu hợp đồng ấy. Cô Hiền thở dài, hoá ra không chỉ mình cô chưa đọc.")),
 D3('cf', (SAU, 'noi', 'smile'), (VINH, 'noi', 'worried'), 'SÁNG THỨ BA · QUÁN NƯỚC', ('"ĐÓNG TIẾP THÌ TIẾC TIỀN', 'DỪNG THÌ TIẾC CÔNG"'),
    ("Sáng thứ Ba, Vinh ngồi quán nước với chú Sáu. Chú bảo đóng tiếp thì tiếc tiền, dừng thì tiếc công ba năm. "
     "Vinh không muốn mẹ mất thêm tiền, cũng không muốn mẹ mất phần bảo vệ.")),
 dict(k='chat', short=True, cap=('"MẸ EM NÊN ĐÓNG TIẾP', 'HAY DỪNG HẢ ANH?"'), cols=CC, moc=True, chat=dict(ten='Huy Nguyễn', tv='Đang hoạt động', gio='10:15', mau=G_, msgs=[
        ('me', 'Mẹ em nên đóng tiếp hay dừng hả anh?'),
        ('Huy Nguyễn', 'Em chưa trả lời được khi chưa đọc hợp đồng'),
        ('Huy Nguyễn', 'Thứ Năm mang cuốn giấy qua văn phòng anh nhé')]),
      say=("Em trả lời Vinh: chưa đọc hợp đồng thì chưa nói được đóng tiếp hay dừng. Thứ Năm, Vinh mang cuốn giấy đến văn phòng em.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), (VINH, 'noi', 'worried'), 'CHIỀU THỨ NĂM · VĂN PHÒNG', ('"SÁU MƯƠI TRIỆU', 'ĐI ĐÂU HẾT RỒI ANH?"'),
    ("Chiều thứ Năm, Vinh hỏi em: sáu mươi triệu của mẹ đi đâu hết rồi anh? "
     "Em bảo cứ ghép lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (VINH, 'noi', 'worried'), 'CHI TIẾT 1 · CUỐN GIẤY', ('CHI TIẾT 1: CUỐN GIẤY', 'CÓ BẢNG PHÍ BAN ĐẦU'),
    ("Chi tiết một, cuốn giấy chưa từng mở. Trong đó có bảng phí ban đầu, khoản bị trừ ngay từ tiền phí trước khi đem đi đầu tư. "
     "Theo VietnamFinance, trước đây có sản phẩm trừ tới tám mươi lăm phần trăm phí năm đầu. "
     "Thông tư sáu mươi bảy là quy định của Bộ Tài chính, hiệu lực từ tháng mười một năm hai nghìn không trăm hai mươi ba. Nó chặn sản phẩm liên kết đầu tư ở mức tối đa một nửa phí năm đầu. "
     "Mức trừ đúng của cô nằm trong bảng mà cô chưa đọc."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), (VINH, 'noi', 'worried'), 'CHI TIẾT 2 · CUỘC GỌI', ('CHI TIẾT 2: CUỘC GỌI', 'MỞ 21 NGÀY CÂN NHẮC'),
    ("Chi tiết hai, cuộc gọi hỏi cô đã nhận đủ giấy tờ chưa. Theo Thông tư sáu mươi bảy, thời gian cân nhắc tính từ ngày người mua xác nhận đã nhận tài liệu, và kéo dài hai mươi mốt ngày. "
     "Huỷ trong thời gian này thì được trả lại phí. Ở doanh nghiệp em kể lúc nãy, người huỷ kịp được hoàn bình quân khoảng năm mươi triệu mỗi hợp đồng, em tự tính. "
     "Cô Hiền nói nhận rồi, nhưng không đọc, nên cánh cửa ấy đã khép.")),
 D3('vp', ('huy', 'chitay', 'smile'), (VINH, 'noi', 'relief'), 'CHI TIẾT 3 · CÂU CỦA NHÂN VIÊN', ('CHI TIẾT 3: KHÔNG PHẢI SỔ', 'MÀ LÀ MUA SỰ BẢO VỆ'),
    ("Chi tiết ba, câu cứ coi như gửi tiết kiệm. Sổ tiết kiệm rút sớm vẫn đủ gốc. Hợp đồng này thì khác: theo một doanh nghiệp trả lời Tiền Phong, giá trị hoàn lại thường tích luỹ nhanh sau bảy đến mười năm. "
     "Nhưng bảo hiểm có giá trị thật: khi người mua ốm đau hay qua đời, hợp đồng chi trả cho gia đình, điều sổ tiết kiệm không làm. "
     "Nó đáng tiền khi người mua cần bảo vệ và giữ được đủ lâu."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'ĐỌC BẢNG TRƯỚC KHI KÝ'), cols=CC, moc=True,
      items=[('Phí ban đầu trừ trước', V_), ('21 ngày cân nhắc là để đọc', V_), ('Bảo hiểm là mua sự bảo vệ', V_)],
      say=("Ghép lại, câu hỏi đúng không phải là bảo hiểm tốt hay xấu, mà là: người mua có cần phần bảo vệ ấy không, và có đóng nổi đến hết hạn không.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho cô Hiền', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO CÔ HIỀN'), cols=CC, moc=True,
      cards=[('ĐƯỜNG 1', 'Giữ, nếu cần bảo vệ', 'Và đóng nổi tới cuối kỳ'), ('ĐƯỜNG 2', 'Hỏi các lựa chọn khác', 'Theo điều khoản, bằng văn bản'), ('ĐƯỜNG 3', 'Dừng, nhận giá trị hoàn lại', 'Nếu phí phải đi vay mượn')],
      say=("Cô Hiền có ba con đường. Một, giữ hợp đồng, nếu cô cần phần bảo vệ và đóng nổi đến cuối kỳ. "
           "Hai, hỏi doanh nghiệp bằng văn bản xem điều khoản cho những lựa chọn nào khác. "
           "Ba, dừng và nhận giá trị hoàn lại, nếu tiền phí phải đi vay mượn, vì hai mươi triệu là gần ba tháng lương hưu của cô.")),
 dict(k='chat', cap=('VINH GỬI CÂU HỎI', 'BẰNG VĂN BẢN'), cols=CC, moc=True, chat=dict(ten='Hộp thư doanh nghiệp bảo hiểm', tv='Đã gửi', gio='20:30', mau=G_, msgs=[
        ('me', 'Xin bảng giá trị hoàn lại từng năm của hợp đồng'),
        ('me', 'Nếu không đóng phí năm thứ 4, hợp đồng ra sao?'),
        ('me', 'Quyền lợi bảo vệ hiện tại của mẹ tôi là gì?')]),
      say=("Tối thứ Năm, Vinh gửi thư cho doanh nghiệp, xin bảng giá trị hoàn lại từng năm. Anh hỏi thêm: không đóng phí năm thứ tư thì sao, và mẹ đang được bảo vệ những gì.")),
 D3('pk', (HIEN, 'noi', 'relief'), (VINH, 'noi', 'smile'), 'TỐI THỨ SÁU · CẦN THƠ', ('LẦN ĐẦU MỞ CUỐN GIẤY', 'SAU BA NĂM'),
    ("Tối thứ Sáu, hai mẹ con ngồi đọc cuốn giấy từ trang đầu. Cô Hiền gạch chân bảng phí và trang quyền lợi. "
     "Cô chưa quyết đóng tiếp hay dừng, nhưng lần này cô sẽ quyết khi đã hiểu cô đang giữ thứ gì.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'HỢP ĐỒNG NHÀ MÌNH Ở ĐÂU?'), cols=CC, moc=True,
      items=[('A. Biết rõ quyền lợi, đóng nhẹ', G_), ('B. Biết rõ, nhưng phí phải gom', V_), ('C. Tưởng là sổ tiết kiệm', R_)],
      say=("Phép thử cho nhà mình. Anh chị mở hợp đồng, tìm bảng giá trị hoàn lại. "
           "A, biết rõ quyền lợi, biết huỷ hôm nay nhận bao nhiêu, và phí không quá một tháng thu nhập. "
           "B, biết rõ hợp đồng, nhưng phí mỗi kỳ phải gom góp hoặc cắt chi tiêu. "
           "C, vẫn tưởng đó là sổ tiết kiệm, hoặc chưa từng mở bảng giá trị hoàn lại. Đây là mốc em tự đặt.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN ĐẦU NĂM SAU'), cols=CC, moc=True,
      items=[('Thư báo đổi phí, trước 3 tháng', V_), ('Hoa hồng đại lý mới từ 1/1/2027', V_), ('Số liệu bảo hiểm cả năm 2026', V_)],
      say=("Ba điều nên theo dõi. Một, thư báo đổi phí: theo quy định mới, phải báo trước ít nhất ba tháng. "
           "Hai, nếu định ký hợp đồng mới, từ đầu năm sau có quy định mới về hoa hồng đại lý, tức tiền công trả người bán bảo hiểm. "
           "Ba, số liệu cả năm nay của thị trường bảo hiểm nhân thọ.")),
 D3('cf', (SAU, 'noi', 'smile'), (VINH, 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('KÝ THÌ ĐỌC TRƯỚC', 'HUỶ THÌ TÍNH TRƯỚC'),
    ("Sáng thứ Bảy, chú Sáu hỏi Vinh rốt cuộc mẹ huỷ chưa. Vinh rót trà cho chú và đáp: "
     "mẹ con chưa huỷ, cũng chưa đóng vội, mẹ đang đọc. Lần sau nhà con đọc trước rồi mới ký, chú ạ."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('TIỀN NHÀ MÌNH, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Tài chính gia đình, vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin tài chính gia đình, vĩ mô mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Muốn tính thử hợp đồng nhà mình, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'HỢP ĐỒNG NHÀ MÌNH Ở ĐÂU?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: hợp đồng nhà anh chị ở A, B hay C? "
           "Nhà nào chọn C thì tối nay mở bảng giá trị hoàn lại ra xem nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Đóng Gần 100 Triệu, Muốn Rút Chỉ Còn Hơn 10 Triệu: Vì Sao?'
MT = ("Đóng hơn 20 triệu mỗi năm, sau hơn 4 năm gần 100 triệu, muốn rút thì được báo chỉ nhận về hơn 10 triệu (CafeF). Cô Hiền, giáo viên về hưu sớm ở Cần Thơ, ký hợp đồng tháng 12/2023 (giả định, sau khi Thông tư 67 có hiệu lực 2/11/2023) và đã đóng 3 năm cho thứ cô gọi là \"sổ tiết kiệm\" – cho tới khi con trai Vinh mở cuốn giấy trong hộp. "
      "Hợp đồng ấy là gì? Đóng tiếp hay dừng? Ba chi tiết, một lần trước (bán bảo hiểm qua ngân hàng 2023) và một phép thử 5 phút để tự soi hợp đồng nhà mình. "
      "Bảo hiểm có giá trị bảo vệ thật; video không khuyên mua hay huỷ. Cô Hiền, Vinh, chú Sáu là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• CafeF 27/8/2025: một khách ở Hà Nội đóng hơn 20 triệu/năm, sau hơn 4 năm tổng xấp xỉ 100 triệu, muốn rút được tư vấn viên báo chỉ nhận hơn 10 triệu (chưa huỷ)\n"
      "• CafeF 14/8/2025: huỷ năm 1–2 giá trị hoàn lại thường bằng 0; năm 4–5 có thể chỉ bằng 20% số tiền đã đóng\n"
      "• Báo Luật sư Việt Nam 1/7/2023: ngày 30/6/2023 Bộ Tài chính công bố kết luận thanh tra 4 doanh nghiệp bảo hiểm nhân thọ bán qua ngân hàng; tư vấn không đảm bảo chất lượng, khách hàng không hiểu rõ sản phẩm\n"
      "• Tuổi Trẻ 1/4/2024 (kết luận thanh tra một doanh nghiệp bảo hiểm nhân thọ): tính theo phí, 57% hợp đồng mua qua ngân hàng bị huỷ, mất hiệu lực năm đầu (tỷ lệ duy trì theo phí 43%); năm 2022 phát hành 73.474 hợp đồng qua ngân hàng, 4.440 hợp đồng huỷ trong 21 ngày cân nhắc (6%), hoàn trả 222,8 tỷ đồng\n"
      "• Báo Đầu tư 30/12/2023: doanh thu phí bảo hiểm nhân thọ 2023 ước gần 156.000 tỷ đồng, giảm 12,5%, lần đầu tăng trưởng âm trong 20 năm\n"
      "• Thị trường Tài chính Tiền tệ 29/10/2026 (số liệu Hiệp hội Bảo hiểm VN, 9 tháng 2026): phí khai thác mới nhân thọ 15.894 tỷ, giảm 10,6%; hợp đồng liên kết đầu tư mới giảm 23%; tử kỳ chiếm 50,3% hợp đồng mới; 11.252.913 hợp đồng còn hiệu lực, liên kết đầu tư 67,4%; kênh ngân hàng gần 45% phí khai thác mới\n"
      "• VietnamFinance 30/6/2024: trước quy định mới có sản phẩm liên kết đầu tư thu phí ban đầu 85% năm 1; sản phẩm cũ đã duyệt vẫn còn bán\n• VnBusiness 31/12/2024: lãi tiết kiệm 12 tháng điều kiện thường năm 2024 dao động 4,7–6,05%\n"
      "• Thông tư 67/2023/TT-BTC (hiệu lực 2/11/2023): Điều 22 – trần phí ban đầu sản phẩm liên kết đầu tư 50% năm 1, 30% năm 2, 20% năm 3–5; Điều 27 – thời gian cân nhắc tính từ ngày bên mua xác nhận đã nhận tài liệu; tổ chức tín dụng không chào bán bảo hiểm liên kết đầu tư trong 60 ngày trước và sau giải ngân khoản vay; ghi âm tư vấn (VnEconomy 14/11/2023, LuatVietnam)\n"
      "• Người Quan sát 2/7/2024: Luật Các tổ chức tín dụng 2024 (Điều 15, hiệu lực 1/7/2024) cấm gắn việc bán bảo hiểm không bắt buộc với cung ứng dịch vụ ngân hàng dưới mọi hình thức\n"
      "• Tiền Phong 26/4/2023: giá trị hoàn lại tích luỹ nhanh hơn về sau, thường sau 7–10 năm (theo một doanh nghiệp bảo hiểm)\n"
      "• Thông tư 96/2026/TT-BTC (2/7/2026, theo LuatVietnam): điều chỉnh phí phải báo bằng văn bản trước ít nhất 3 tháng; quy định hoa hồng, thưởng đại lý áp dụng từ 1/1/2027\n"
      ""
      "• Em tự tính: hơn 10 ÷ gần 100 ≈ 10%; ví dụ giả định cô Hiền: 20 triệu × 3 năm = 60 triệu; giả định nhận lại 20% = 12 triệu; giả định nhận lại 20% là mức một bài báo nêu cho năm 4–5, số thật nằm trong bảng giá trị hoàn lại; gửi tiết kiệm 20 triệu đầu mỗi năm, lãi giả định 5%/năm: 20 × (1,05³ + 1,05² + 1,05) ≈ 66,2 triệu; chênh khoảng 54 triệu ≈ gần 8 tháng lương hưu giả định 7 triệu; "
      "222,8 tỷ ÷ 4.440 ≈ 50 triệu/hợp đồng. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Tài chính gia đình, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính thử hợp đồng nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-10', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Đề không gắn tin nóng, dùng được tới hết quý I/2027 (trước khi có số liệu cả năm 2026)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['bảo hiểm liên kết đầu tư', 'huỷ hợp đồng bảo hiểm', 'giá trị hoàn lại', 'bảo hiểm qua ngân hàng', 'bancassurance', 'Thông tư 67', '21 ngày cân nhắc', 'bảo hiểm nhân thọ 2026', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['GẦN 100TR VÀO', 'HƠN 10TR RA?'], badge='HUỶ BẢO HIỂM SỚM', bia_anh=HCM,
    bia_hook_b=['SỔ TIẾT KIỆM', 'HAY BẢO HIỂM?'], badge_b='TỜ GIẤY MẸ ĐÃ KÝ',
    bia_hook_c=['ĐÓNG TIẾP', 'HAY DỪNG?'], badge_c='PHÉP THỬ 5 PHÚT',
    reel_hook='ĐÓNG GẦN 100 TRIỆU|MUỐN RÚT CHỈ CÒN HƠN 10 TRIỆU???',
    fb_post=("Đóng hơn 20 triệu mỗi năm, sau hơn 4 năm gần 100 triệu, muốn rút thì được báo chỉ nhận về hơn 10 triệu (theo CafeF).\n"
             "👉 Năm 2023, Bộ Tài chính công bố kết luận thanh tra bán bảo hiểm qua ngân hàng; ở một doanh nghiệp năm 2022, tính theo phí, 57% hợp đồng mua qua ngân hàng bị huỷ, mất hiệu lực ngay năm đầu\n"
             "👉 Cuối 9/2026, cứ 3 hợp đồng nhân thọ còn hiệu lực thì khoảng 2 là liên kết đầu tư (Hiệp hội Bảo hiểm VN)\n"
             "Hợp đồng bảo hiểm nhà anh chị đang ở đâu: A, B hay C?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: ĐÓNG GẦN 100 TRIỆU, MUỐN RÚT CHỈ CÒN HƠN 10 TRIỆU (NV1 5/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
