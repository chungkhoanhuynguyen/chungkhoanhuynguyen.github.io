# -*- coding: utf-8 -*-
# NV1 6/12/2026 – VIDEO DÀI kênh chính "Mua 4,8 tỷ năm 2022, nay 3,6 tỷ vẫn ế: đất nhà giữ hay bán?" (bản dài của Shorts "Có người trả 10 tỷ, 4 anh em không bán").
# Góc: quyết định GIỮ HAY BÁN đất chung trong gia đình (thừa kế), neo giá đỉnh, chi phí cơ hội, lạm phát. Không trùng 11/12 (bảng giá đất ven đô +25%, căn bán lại -15%).
# Khu vực: vùng Bảo Lộc – Bảo Lâm (Lâm Đồng). Truyện hư cấu: 10 tỷ (giá trả miệng Tết 2/2022) -> 7,5 tỷ (12/2026) = GIẢ ĐỊNH giảm 25% theo mức giảm khu vực.
# Nguồn (mở trang gốc 6/12/2026):
#   VnExpress 12/5/2026 "Đất nền phía Nam giảm cả tỷ đồng vẫn ế": lô farmstay ~1.200 m2 ở Bảo Lâm (Lâm Đồng) mua đầu 2022 4,8 tỷ, rao ~3,6 tỷ chưa có người mua (-25%);
#     báo ghi Bảo Lâm thanh khoản gần như đóng băng từ giữa 2023; ĐẠI DIỆN MỘT SÀN Ở ĐỒNG NAI: 2023–2024 giảm 10–15%, 2025 25–30%, đầu 2026 lỗ tới 50% vẫn chưa bán.
#   VTC News 12/10/2026 (DKRA quý 3/2026): lượng tiêu thụ đất nền sơ cấp TP.HCM và vùng phụ cận giảm khoảng 66% so quý 2/2026.
#   VnExpress 16/4/2026 "Đất nền ế khách" (DKRA Consulting): quý 1/2026 TP.HCM và vùng giáp ranh 94 dự án, gần 7.500 nền chào bán, khoảng 224 nền bán được, tỷ lệ hấp thụ 3%, bằng một nửa quý trước.
#   VOV 21/8/2026 (Bộ Xây dựng): quý 2/2026 đất nền 73.438 giao dịch, bằng 67,4% quý 1 và 59,9% cùng kỳ 2025 (giảm hơn 40%).
#   VnExpress 26/9/2024: thị trường Lâm Đồng sốt 2021–2022; năm 2022 hơn 48.000 giao dịch đất; 2023 giao dịch BĐS (số lượng và giá trị) giảm đến 60%.
#   Người Quan Sát 7/7/2025 (dẫn Kinh tế & Đầu tư 6/7/2025, báo cáo VARS quý 2/2025): một số điểm nóng như Bảo Lộc, Bình Phước giảm sâu 25–30%.
#   Dân trí 30/6/2026: Bình Phước, Bảo Lộc, Hòa Bình, Thái Nguyên vẫn chưa phục hồi về mức giá đỉnh năm 2022 (chuyên gia, theo khảo sát).
#   SGGP 26/6/2025: Quốc hội kéo dài miễn thuế sử dụng đất nông nghiệp đến hết 31/12/2030, hiệu lực 1/1/2026.
#   VCCI 2/2/2026 (dẫn Tạp chí Tài chính Doanh nghiệp): thuế TNCN chuyển nhượng BĐS 2% trên tổng số tiền thu được (Luật Thuế TNCN 2025, hiệu lực 1/7/2026; luật cũ cũng 2% giá chuyển nhượng).
#   VietnamPlus 10/11/2026: lãi tiết kiệm 12 tháng online đa số 5,3–6,8%/năm, trung vị khoảng 6%. VietnamFinance 7/2/2024: cuối 2023 kỳ hạn 12 tháng phổ biến khoảng 5%/năm; đầu 2023 có nơi 12%.
#   CPI bình quân: 2022 +3,15%, 2023 +3,25%, 2024 +3,63% (VnEconomy 6/7/2025); 2025 +3,31% (VnEconomy 6/1/2026); 11 tháng 2026 +4,44% (Báo Pháp luật VN 3/12/2026, Cục Thống kê).
#   Lần trước – VTC News 10/6/2013 (dẫn VnMedia): đất nền nhiều khu Hà Nội giảm 30–50% so với 3 năm trước; đất thổ cư Đông Anh giảm 30–50% so với năm 2010 "khi giá đất ở đây dao động từ 14–20 triệu/m2" (câu gốc, không rõ là giá 2010 hay 2013); giao dịch rất ít.
#     Kinh doanh và Phát triển 11/8/2026 (Batdongsan.com.vn, giá rao): Uy Nỗ, Đông Anh khoảng 133 triệu/m2 (6/2026). Khác lô, giá rao – chỉ để minh họa.
# EM TỰ TÍNH (python): 3,6/4,8 = 0,75 -> giảm 25%; truyện: 10 tỷ x 0,75 = 7,5 tỷ; chia 4 = 2,5 tỷ -> 1,875 tỷ mỗi người (trước thuế).
#   Bán Tết 2/2022: 10 x 0,98 = 9,8 tỷ; mỗi người 2,45 tỷ; gửi giả định lãi 5%/năm nhập gốc, 58 tháng: x 1,05^(58/12) = 1,266 -> khoảng 3,1 tỷ.
#   Bán hôm nay: 7,5 x 0,98 / 4 = 1,8375 tỷ -> khoảng 1,84 tỷ; chênh 3,10 - 1,84 = khoảng 1,26 tỷ mỗi người.
#   CPI cộng dồn so với bình quân 2022: 1,0325 x 1,0363 x 1,0331 x 1,0444 = 1,154 -> khoảng 15%; 7,5 / 1,154 = 6,5 tỷ "tiền năm 2022"; so 10 tỷ: thấp hơn khoảng 35%.
#   Đông Anh: 133 so 14–20 -> "cao hơn nhiều lần" (khác lô, giá rao). 224 / 7.500 = 3%.
#   Hải (giả định, thuê nhà): phần vườn sau thuế 1,84 tỷ + tiết kiệm 600 triệu -> 1,84 / 2,44 = 75% -> C. Bà Ngân đã nhường phần thừa kế cho các con.
# Anh Hải, bà Ngân, chị Quyên, em Toàn là nhân vật hư cấu; giá trả 10 tỷ và 7,5 tỷ là giả định theo mức giảm khu vực Bảo Lộc – Bảo Lâm.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261206_0305'
KEY = 'CH1312NT'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

HAI = ('hung', 'noi', 'worried'); HAI_S = ('hung', 'noi', 'relief'); HAI_DT = ('hung', 'dienthoai', 'worried')
QUYEN = ('trang', 'noi', 'worried'); QUYEN_S = ('trang', 'noi', 'smile')
TOAN = ('cuong', 'noi', 'smile'); TOAN_W = ('cuong', 'noi', 'worried')
HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('TRUYỆN: NĂM 2022 TRẢ 10 TỶ', 'NAY CÓ NGƯỜI TRẢ 7,5 TỶ'), cols=CR, noti=dict(gio='21:05', ngay='Thứ Sáu 4/12', items=[
        ('Zalo', 'Nhóm "Bốn anh em" · Chị Quyên', 'Có người trả 7,5 tỷ vườn chè của ba. Bán đi mấy đứa', V_),
        ('Zalo', 'Nhóm "Bốn anh em" · Toàn', 'Tết 2022 người ta trả 10 tỷ. Giờ bán là dại', R_)]),
      say=("Nhà anh chị có mảnh đất nào từng được trả giá cao hơn bây giờ không? "
           "Tối thứ Sáu, nhóm Zalo bốn anh em nhà anh Hải sáng đèn. Chị cả Quyên nhắn: có người trả bảy tỷ năm trăm triệu cho vườn chè của ba, bán đi mấy đứa. "
           "Em út Toàn nhắn lại ngay: Tết năm hai nghìn không trăm hai mươi hai người ta trả mười tỷ, giờ bán là dại.")),
 dict(k='bignum', short=True, anh=HCM, cap=('ĐẦU 2022 MUA 4,8 TỶ', '5/2026 RAO 3,6 TỶ, CHƯA AI MUA'), cols=CR,
      value=25, fmt='{:.0f}', unit='%', top='LÔ ĐẤT FARMSTAY Ở BẢO LÂM, LÂM ĐỒNG · GIÁ RAO THẤP HƠN GIÁ MUA',
      sub='VnExpress 12/5/2026 · em tự tính: 3,6 chia 4,8', col=R_,
      say=("Nhà Hải là hư cấu, mức giảm thì có thật. Giữa tháng năm, báo kể một lô đất làm farmstay nghỉ dưỡng ở Bảo Lâm, Lâm Đồng, mua đầu năm hai nghìn không trăm hai mươi hai giá bốn tỷ tám trăm triệu. "
           "Đang rao ba tỷ sáu trăm triệu, thấp hơn hai mươi lăm phần trăm, vẫn chưa ai mua. Cuối phim có phép thử năm phút cho mảnh đất nhà anh chị.")),
 D3('pk', HAI, None, 'TỐI THỨ SÁU · NHÀ ANH HẢI, TP.HCM', ('ANH HẢI, 42 TUỔI', 'CON THỨ BA TRONG BỐN ANH EM'),
    ("Em, Huy Nguyễn, kể chuyện anh Hải. Nhân vật hư cấu, số liệu thật. Hải bốn mươi hai tuổi, con thứ ba trong bốn anh em, làm kỹ sư ở Sài Gòn. "
     "Ba anh mất năm hai nghìn không trăm hai mươi, để lại vườn chè hai nghìn năm trăm mét vuông ở Bảo Lâm, gần Bảo Lộc. Mẹ là bà Ngân, bảy mươi ba tuổi, đã nhường phần thừa kế cho các con, nên bốn anh em cùng đứng tên.")),
 D3('pk', QUYEN, HAI, 'SÁNG THỨ BẢY · NHÀ ANH HẢI', ('CHỊ QUYÊN MUỐN BÁN', 'EM TOÀN MUỐN GIỮ'),
    ("Sáng thứ Bảy, chị Quyên ghé nhà Hải. Con chị sắp vào đại học, chị lại muốn góp tiền thuốc cho mẹ. "
     "Còn Toàn, ba mươi lăm tuổi, nhất quyết giữ, đợi giá về lại mười tỷ. Anh thứ hai theo số đông. Hải đứng giữa."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tờ giấy kẹp trong cuốn lịch', V_), ('2. Cuốn sổ tiết kiệm của mẹ', V_), ('3. Câu cửa miệng của em út Toàn', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, tờ giấy bà Ngân kẹp trong cuốn lịch treo tường. "
           "Hai, cuốn sổ tiết kiệm của bà. Ba, câu cửa miệng của em út Toàn.")),
 # ---- Chương 1
 dict(k='call', ch='Chương 1 – Con số mười tỷ năm Nhâm Dần', cap=('"MẸ CÒN GIỮ TỜ GIẤY', 'ÔNG KHÁCH GHI GIÁ ĐÓ"'), cols=CC, moc=True, call=dict(ten='Mẹ (Bảo Lộc)', phu='Gọi video', mau=G_, loi=[
        'Mẹ mới đi gửi tiếp sổ tiết kiệm', 'Mẹ còn giữ tờ giấy ổng ghi', 'Đất của ba, tụi con tính']),
      say=("Hải gọi video cho mẹ. Cạnh bà Ngân là cuốn sổ tiết kiệm bà vừa đi gửi tiếp. Bà rút từ cuốn lịch treo tường ra một tờ giấy ố vàng. "
           "Tết Nhâm Dần, một ông khách dưới Sài Gòn lên hỏi mua vườn, ghi giá vào tờ giấy này.")),
 dict(k='giay', cap=('TỜ GIẤY TẾT NHÂM DẦN', 'GIÁ GHI: 10 TỶ (TRUYỆN)'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ ÔNG KHÁCH HỎI MUA (VÍ DỤ HƯ CẤU)', so='Giả định theo mức giảm khu vực Bảo Lộc, Bảo Lâm', dau='VÍ DỤ', dieu=[
        ('Thời điểm', 'TẾT NHÂM DẦN, 2/2022'), ('Diện tích', '2.500 M2 VƯỜN CHÈ'), ('Giá', '10 TỶ ĐỒNG'), ('Ông khách', 'HẸN QUAY LẠI')]),
      say=("Tờ giấy ghi: vườn chè hai nghìn năm trăm mét vuông, trả mười tỷ đồng. Hôm ấy Toàn bảo khoan, đất đang lên. "
           "Ông khách hẹn quay lại.")),
 D3('cf', TOAN, HAI, 'CHIỀU THỨ BẢY · QUÁN CÀ PHÊ', ('"ĐẤT CÓ MỌC CHÂN', 'CHẠY ĐI ĐÂU MÀ SỢ"'),
    ("Chiều thứ Bảy ở quán cà phê, Toàn cười, nói câu cửa miệng: đất có mọc chân chạy đi đâu mà sợ, anh. "
     "Giữ vài năm, giá về lại mười tỷ thì bán.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Đất vùng Bảo Lộc sau cơn sốt', cap=('LÂM ĐỒNG 2022: HƠN 48.000', 'GIAO DỊCH ĐẤT'), cols=CC, moc=True, giay=dict(
        tieu_de='ĐẤT LÂM ĐỒNG SAU CƠN SỐT', so='VnExpress 26/9/2024', dau='TIN THẬT', dieu=[
        ('Giai đoạn sốt đất', '2021 ĐẾN 2022'), ('Giao dịch đất năm 2022', 'HƠN 48.000'), ('Giao dịch BĐS 2023', 'GIẢM ĐẾN 60%')]),
      say=("Đêm đó Hải đọc lại báo. Đất Lâm Đồng lên cơn sốt từ năm hai nghìn không trăm hai mươi mốt. "
           "Năm hai nghìn không trăm hai mươi hai, cả tỉnh có hơn bốn mươi tám nghìn giao dịch đất. Năm sau, giao dịch bất động sản cả số lượng lẫn giá trị giảm đến sáu mươi phần trăm.")),
 dict(k='noti', cap=('BẢO LỘC GIẢM 25–30%', 'VẪN CHƯA VỀ ĐỈNH NĂM 2022'), cols=CC, moc=True, noti=dict(gio='22:40', ngay='Thứ Bảy 5/12', items=[
        ('Tin tức', 'Người Quan Sát · 7/7/2025, dẫn báo cáo quý 2/2025', 'Một số điểm nóng như Bảo Lộc, Bình Phước giảm sâu 25–30% so với thời cao trào', R_),
        ('Tin tức', 'Dân trí · 30/6/2026', 'Bình Phước, Bảo Lộc, Hòa Bình, Thái Nguyên vẫn chưa về mức giá đỉnh năm 2022', V_)]),
      say=("Giữa năm ngoái, báo dẫn báo cáo quý hai ghi nhận đất nền ở điểm nóng như Bảo Lộc giảm sâu hai mươi lăm đến ba mươi phần trăm so với thời cao trào. "
           "Giữa năm nay, một chuyên gia nói Bảo Lộc vẫn chưa về đỉnh năm hai nghìn không trăm hai mươi hai.")),
 dict(k='bars', anh=HCM, cap=('VƯỜN NHÀ HẢI (GIẢ ĐỊNH)', 'TỪ 10 TỶ CÒN 7,5 TỶ'), cols=CR, moc=True,
      top='TỶ ĐỒNG · GIẢ ĐỊNH GIẢM 25% NHƯ LÔ FARMSTAY BẢO LÂM (VNEXPRESS 12/5/2026) · EM TỰ TÍNH',
      bars=[('Giá trả 2/2022', 10, V_, '10 tỷ'), ('Giá trả 12/2026', 7.5, R_, '7,5 tỷ')],
      say=("Em giả định vườn nhà Hải giảm hai mươi lăm phần trăm như lô farmstay ở Bảo Lâm, gần với mức báo ghi nhận ở Bảo Lộc. Lô farmstay khác vườn chè, nên chỉ là giả định. Mười tỷ thành bảy tỷ năm trăm triệu. "
           "Điều này nghĩa là gì với túi tiền? Phần mỗi anh em từ hai tỷ năm trăm triệu còn gần một tỷ chín trăm triệu, chưa trừ thuế.")),
 dict(k='noti', cap=('QUÝ 1: 100 NỀN DỰ ÁN, BÁN 3', 'Q3 BÁN ÍT HƠN Q2 KHOẢNG 66%'), cols=CC, moc=True, noti=dict(gio='06:30', ngay='Chủ Nhật 6/12', items=[
        ('Tin tức', 'DKRA, theo VnExpress · 16/4/2026', 'TP.HCM và vùng giáp ranh, quý 1/2026: gần 7.500 sản phẩm đất nền sơ cấp, khoảng 224 bán được', V_),
        ('Tin tức', 'DKRA, theo VTC News · 12/10/2026', 'TP.HCM và vùng phụ cận, quý 3/2026: lượng tiêu thụ đất nền sơ cấp giảm khoảng 66% so với quý 2', R_)]),
      say=("Quý một năm nay, quanh Thành phố Hồ Chí Minh, cứ một trăm nền đất dự án mở bán thì chỉ khoảng ba nền có người mua. "
           "Sang quý ba, số nền dự án bán được còn ít hơn quý hai khoảng sáu mươi sáu phần trăm.")),
 D3('pk', QUYEN, HAI, 'TRƯA CHỦ NHẬT · NHÀ ANH HẢI', ('"CÒN NGƯỜI TRẢ GIÁ', 'LÀ MAY RỒI EM"'),
    ("Trưa Chủ Nhật, chị Quyên gọi lại. Chị nói: báo nói giao dịch đất nền giảm hơn bốn mươi phần trăm, có người hỏi là may rồi em. "
     "Hải hỏi: lỡ năm sau giá lên lại thì sao chị? Chị Quyên im lặng."), nguoc=True),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Cú lật: rẻ hơn chưa chắc bán được', cap=('CHẤP NHẬN LỖ TỚI 50%', 'VẪN CHƯA BÁN ĐƯỢC'), cols=CR, moc=True, giay=dict(
        tieu_de='ĐẤT NỀN PHÍA NAM ĐẦU NĂM 2026', so='Một sàn giao dịch ở Đồng Nai, theo VnExpress 12/5/2026', dau='TIN THẬT', dieu=[
        ('Năm 2023 đến 2024', 'CHỦ ĐẤT GIẢM 10–15%'), ('Năm 2025', 'GIẢM PHỔ BIẾN 25–30%'), ('Đầu năm 2026', 'CÓ NGƯỜI LỖ TỚI 50%, CHƯA BÁN'), ('Bảo Lâm (báo ghi nhận)', 'GẦN NHƯ ĐỨNG TỪ GIỮA 2023')]),
      say=("Giờ là điều ngược với suy nghĩ của nhiều người: cứ hạ giá là bán được. Một sàn giao dịch ở Đồng Nai cho biết, đầu năm nay có chủ đất chấp nhận lỗ tới một nửa mà vẫn chưa bán được. "
           "Báo cũng ghi nhận ở Bảo Lâm, từ giữa năm hai nghìn không trăm hai mươi ba đến nay, giao dịch gần như đứng yên.")),
 dict(k='giay', short=True, cap=('ĐẤT NÔNG NGHIỆP ĐANG MIỄN THUẾ', 'ĐẾN HẾT 2030, SAU ĐÓ THEO LUẬT'), cols=CC, moc=True, giay=dict(
        tieu_de='GIỮ VƯỜN CHÈ CÓ PHẢI ĐÓNG THUẾ?', so='Nghị quyết của Quốc hội · SGGP 26/6/2025', dau='TIN THẬT', dieu=[
        ('Thuế sử dụng đất nông nghiệp', 'ĐANG MIỄN'), ('Hiệu lực', 'TỪ 1/1/2026'), ('Đến hết ngày', '31/12/2030')]),
      say=("Toàn nói đúng một điều: vườn chè đang được miễn thuế sử dụng đất nông nghiệp, đến hết năm hai nghìn không trăm ba mươi. Sau đó theo luật lúc ấy.")),
 dict(k='giay', short=True, cap=('BÁN ĐẤT: THUẾ 2%', 'TRÊN SỐ TIỀN THU ĐƯỢC'), cols=CC, moc=True, giay=dict(
        tieu_de='BÁN ĐẤT ĐÓNG THUẾ BAO NHIÊU?', so='Tạp chí Tài chính Doanh nghiệp, theo VCCI 2/2/2026', dau='TIN THẬT', dieu=[
        ('Thuế thu nhập cá nhân', '2%'), ('Tính trên', 'TỔNG SỐ TIỀN THU ĐƯỢC'), ('Vườn 7,5 tỷ (giả định)', 'THUẾ 150 TRIỆU')]),
      say=("Còn bán thì đóng thuế thu nhập cá nhân hai phần trăm trên số tiền thu được. Với bảy tỷ năm trăm triệu, khoảng một trăm năm mươi triệu đồng.")),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Lần trước: đất ven Hà Nội 2010–2013', cap=('"NĂM 2013 ĐẤT ĐÔNG ANH', 'CŨNG RỚT MẠNH"'), cols=CC, moc=True, call=dict(ten='Anh Hai (Bình Dương)', phu='Đang gọi', mau=V_, loi=[
        'Hồi đó anh làm ngoài Hà Nội', 'Đất Đông Anh rớt cả nửa', 'Ai giữ nổi thì giữ']),
      say=("Tối Chủ Nhật, anh thứ hai gọi, nhắc cơn sốt đất ven Hà Nội năm hai nghìn không trăm mười. Anh thứ hai là hư cấu, chuyện năm ấy là thật.")),
 dict(k='giay', cap=('ĐÔNG ANH 2013', 'GIẢM 30–50% SO VỚI 2010'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC: ĐẤT NỀN HÀ NỘI, 6/2013', so='VTC News 10/6/2013 (dẫn VnMedia)', dau='LẦN TRƯỚC', dieu=[
        ('Nhiều khu ở Hà Nội', 'GIẢM 30–50% SO 3 NĂM TRƯỚC'), ('Đất ở Đông Anh so 2010', 'GIẢM 30–50%'), ('Giao dịch', 'RẤT ÍT')]),
      say=("Giữa năm hai nghìn không trăm mười ba, đất nền nhiều khu ở Hà Nội thấp hơn ba năm trước từ ba mươi đến năm mươi phần trăm. "
           "Đất ở Đông Anh thấp hơn năm hai nghìn không trăm mười từ ba mươi đến năm mươi phần trăm, giao dịch rất ít.")),
 dict(k='giay', short=True, cap=('UY NỖ, ĐÔNG ANH 6/2026', 'RAO KHOẢNG 133 TRIỆU/M2'), cols=CC, moc=True, giay=dict(
        tieu_de='MƯỜI BA NĂM SAU (GIÁ ĐẤT NỀN, KHÁC LÔ)', so='Kinh doanh và Phát triển 11/8/2026 · VTC News 10/6/2013', dau='LẦN TRƯỚC', dieu=[
        ('Đông Anh, VTC 2013 nêu', '14–20 TRIỆU/M2'), ('Uy Nỗ, Đông Anh 6/2026', 'KHOẢNG 133 TRIỆU/M2'), ('So sánh', 'CAO HƠN NHIỀU LẦN')]),
      say=("Mười ba năm sau, đất ở Uy Nỗ, Đông Anh khoảng một trăm ba mươi ba triệu mỗi mét vuông, cao hơn nhiều lần mức mười bốn đến hai mươi triệu mà báo năm ấy nêu. Khác lô, chỉ để minh họa. "
           "Người giữ đủ lâu, đúng chỗ, có lúc thắng lớn, nhưng phải chờ hơn mười năm.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: sau sốt, giá giảm mạnh', V_), ('Giống: rất ít người mua', V_), ('Khác: Đông Anh sát thủ đô', G_), ('Khác: Đông Anh là đất ở', R_)],
      say=("So với lần trước, hai điểm giống. Sau cơn sốt, giá giảm mạnh. Và rất ít người mua. "
           "Hai điểm khác. Đông Anh sát thủ đô, vườn nhà Hải xa phố lớn. Và đất Đông Anh là đất ở, vườn chè là đất nông nghiệp.")),
 # ---- Chương 5
 D3('vp', HUY, HAI, 'CHIỀU THỨ HAI · VĂN PHÒNG', ('"BÁN THÌ TIẾC, GIỮ THÌ', 'CHỊ EM GIẬN, EM TÍNH SAO?"'),
    ("Chiều thứ Hai, Hải ghé văn phòng em. Anh hỏi: bán thì tiếc, giữ thì chị Quyên giận, em tính sao? "
     "Em bảo em không chọn thay, nhưng cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, HAI, 'CHI TIẾT 1 · TỜ GIẤY TRONG CUỐN LỊCH', ('CHI TIẾT 1: GIÁ TRẢ MIỆNG', 'KHÔNG PHẢI GIÁ ĐÃ BÁN'),
    ("Chi tiết một, tờ giấy kẹp trong cuốn lịch. Mười tỷ là giá trả miệng, chưa đặt cọc, đưa ra đúng năm cả tỉnh sốt đất, hơn bốn mươi tám nghìn giao dịch. "
     "Người ta gọi đây là neo giá đỉnh: con số đầu tiên lọt vào đầu, giá nào sau đó cũng thấy như lỗ."), nguoc=True),
 D3('vp', HUY, HAI_S, 'CHI TIẾT 1 · TỜ GIẤY TRONG CUỐN LỊCH', ('BẢO LỘC GIẢM 25–30% (Q2/2025)', 'MƯỜI TỶ LÀ GIÁ CỦA CƠN SỐT'),
    ("Báo dẫn báo cáo quý hai năm ngoái ghi nhận Bảo Lộc giảm sâu hai mươi lăm đến ba mươi phần trăm so với thời cao trào. Câu hỏi đúng là hôm nay mảnh vườn đáng bao nhiêu, "
     "và nhà anh cần gì.")),
 D3('vp', HUY, HAI, 'CHI TIẾT 2 · SỔ TIẾT KIỆM CỦA MẸ', ('CHI TIẾT 2: NẾU BÁN TẾT 2022', 'GỬI TIẾT KIỆM, NAY KHOẢNG 3,1 TỶ'),
    ("Chi tiết hai, cuốn sổ tiết kiệm mẹ vừa đi gửi tiếp: năm nào cũng sinh lãi, vườn chè thì không. Kể cả nếu thương vụ mười tỷ hồi Tết Nhâm Dần thành, trừ hai phần trăm thuế, mỗi người còn hai tỷ bốn trăm năm mươi triệu. "
     "Gửi tiết kiệm, em giả định lãi năm phần trăm mỗi năm, thấp hơn mức phổ biến hiện nay, lãi nhập gốc đến nay, khoảng ba tỷ một trăm triệu."), nguoc=True),
 D3('vp', HUY, HAI, 'CHI TIẾT 2 · CHI PHÍ CƠ HỘI', ('BÁN HÔM NAY: KHOẢNG 1,84 TỶ', 'CHÊNH KHOẢNG 1,26 TỶ MỖI NGƯỜI'),
    ("Bán hôm nay bảy tỷ năm trăm triệu, trừ thuế, mỗi người khoảng một tỷ tám trăm bốn mươi triệu. Chênh khoảng một tỷ hai trăm sáu mươi triệu mỗi người. "
     "Đó gọi là chi phí cơ hội: phần tiền bỏ lỡ vì đã chọn giữ, không ai gửi hóa đơn.")),
 D3('vp', HUY, HAI, 'CHI TIẾT 3 · CÂU CỬA MIỆNG CỦA TOÀN', ('CHI TIẾT 3: ĐẤT ĐỨNG YÊN', 'GIÁ CẢ THÌ VẪN CHẠY'),
    ("Chi tiết ba, câu cửa miệng của Toàn: đất có mọc chân chạy đi đâu. Đất không chạy, nhưng giá cả thì chạy. "
     "Cộng dồn giá tiêu dùng bình quân từ năm hai nghìn không trăm hai mươi hai đến nay, em tính ra cao hơn khoảng mười lăm phần trăm."), nguoc=True),
 D3('vp', HUY, HAI_S, 'CHI TIẾT 3 · SỨC MUA', ('7,5 TỶ HÔM NAY', 'BẰNG 6,5 TỶ, SO BÌNH QUÂN 2022'),
    ("Nghĩa là bảy tỷ năm trăm triệu hôm nay chỉ mua được lượng đồ mà năm hai nghìn không trăm hai mươi hai cần khoảng sáu tỷ năm trăm triệu. "
     "So với tờ giấy mười tỷ, sức mua thật của mảnh vườn đã thấp hơn khoảng ba mươi lăm phần trăm.")),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'BỎ TỜ GIẤY, TÍNH LẠI TỪ HÔM NAY'), cols=CC, moc=True,
      items=[('Giá trả miệng không phải giá bán', V_), ('Giữ đất có chi phí cơ hội', V_), ('Đất đứng yên, giá cả vẫn chạy', V_)],
      say=("Ghép lại, câu hỏi đúng là: nếu hôm nay có đúng bảy tỷ năm trăm triệu tiền mặt, nhà anh có mua lại mảnh vườn này không?")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho vườn chè', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO VƯỜN CHÈ CỦA BA'), cols=CC, moc=True,
      cards=[('BÁN CẢ VƯỜN', 'Mỗi người khoảng 1,84 tỷ', 'Mất vườn của ba'), ('GIỮ TIẾP', 'Đang miễn thuế tới 2030', 'Chưa biết chờ bao lâu'), ('MUA LẠI PHẦN CHỊ', 'Chị Quyên có tiền ngay', 'Người mua phải đủ tiền')],
      say=("Nhà Hải có ba con đường. Một, bán cả vườn, chia bốn, nhưng mất vườn của ba. "
           "Hai, giữ tiếp, không ai biết phải chờ bao lâu. "
           "Ba, ai muốn giữ thì mua lại phần của chị Quyên theo giá hôm nay. Em không chọn thay.")),
 dict(k='chat', cap=('"NẾU CÓ 7,5 TỶ TIỀN MẶT', 'CÓ MUA LẠI VƯỜN NÀY KHÔNG?"'), cols=CC, moc=True, chat=dict(ten='Bốn anh em', tv='4 thành viên', gio='21:30', mau=G_, msgs=[
        ('me', 'Mỗi người trả lời giúp em một câu'),
        ('me', 'Nếu hôm nay có 7,5 tỷ tiền mặt, có mua lại đúng vườn này không?'),
        ('Chị Quyên', 'Chị không mua'),
        ('Toàn', 'Để em nghĩ đã')]),
      say=("Tối thứ Ba, Hải hỏi cả nhóm: nếu hôm nay có bảy tỷ năm trăm triệu tiền mặt, có mua lại đúng vườn này không? "
           "Chị Quyên trả lời: chị không mua. Toàn nhắn: để em nghĩ đã.")),
 D3('cf', TOAN_W, HAI, 'TỐI THỨ TƯ · QUÁN CÀ PHÊ', ('"CÓ TIỀN MẶT CHẮC EM KHÔNG MUA', 'NHƯNG ĐÓ LÀ VƯỜN CỦA BA"'),
    ("Tối thứ Tư, Toàn nói nhỏ: có tiền mặt chắc em không mua, nhưng đó là vườn của ba. "
     "Hải hỏi lại: vậy em giữ vì ba, hay vì tờ giấy mười tỷ? Toàn không trả lời ngay."), nguoc=True),
 dict(k='call', cap=('"MẸ CHỈ CẦN', 'TỤI CON ĐỪNG GIẬN NHAU"'), cols=CC, moc=True, call=dict(ten='Mẹ (Bảo Lộc)', phu='Gọi video', mau=G_, loi=[
        'Mẹ bỏ tờ giấy đó rồi', 'Mẹ chỉ cần tụi con đừng giận nhau', 'Thứ Bảy về nhà ăn cơm']),
      say=("Hôm sau bà Ngân gọi: mẹ gỡ tờ giấy khỏi cuốn lịch rồi. Mẹ chỉ cần tụi con đừng giận nhau, thứ Bảy về nhà ăn cơm rồi tính.")),
 # ---- Phép thử
 dict(k='giay', ch='Phép thử cho nhà mình', cap=('MẢNH ĐẤT CHIẾM BAO NHIÊU', 'TÀI SẢN NHÀ MÌNH?'), cols=CC, moc=True, giay=dict(
        tieu_de='PHÉP THỬ 5 PHÚT', so='Mốc A, B, C là mốc em tự đặt để soi', dau='VÍ DỤ', dieu=[
        ('Bước 1', 'CỘNG TỔNG TÀI SẢN NHÀ MÌNH'), ('Bước 2', 'GIÁ ĐẤT HÔM NAY, KHÔNG LẤY ĐỈNH'), ('Bước 3', 'CHIA RA PHẦN TRĂM')]),
      say=("Phép thử cho nhà anh chị: lấy giá mảnh đất hôm nay, không lấy giá đỉnh, chia cho tổng tài sản nhà mình.")),
 dict(k='checklist', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'ĐẤT CHIẾM BAO NHIÊU %?'), cols=CC, moc=True,
      items=[('A. Dưới 30% tài sản', G_), ('B. Từ 30% đến 60%', V_), ('C. Trên 60% tài sản', R_)],
      say=("A, dưới ba mươi phần trăm. B, từ ba mươi đến sáu mươi phần trăm. C, trên sáu mươi phần trăm. "
           "Hải đang thuê nhà, tài sản khác là sáu trăm triệu tiết kiệm. Phần vườn sau thuế chiếm khoảng bảy mươi lăm phần trăm, tức C. Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HCM, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KHI NGỒI LẠI CẢ NHÀ'), cols=CC, moc=True,
      items=[('Giao dịch đất nền mỗi quý', V_), ('Giá rao vùng mình, theo quý', V_), ('Lãi tiết kiệm 12 tháng', V_)],
      say=("Ba điều nên theo dõi: số giao dịch đất nền mỗi quý của Bộ Xây dựng, giá rao ở chính vùng mình, và lãi tiết kiệm mười hai tháng.")),
 D3('pk', QUYEN_S, HAI_S, 'KẾT · THỨ BẢY 12/12, NHÀ BÀ NGÂN', ('KHÔNG AI NHẮC', 'CON SỐ MƯỜI TỶ NỮA'),
    ("Thứ Bảy, bốn anh em về Bảo Lộc ăn cơm với mẹ. Bà Ngân gấp tờ giấy mười tỷ lại, kẹp vào cuốn sổ tiết kiệm, cất vào tủ. Chưa ai chốt, nhưng không ai nhắc con số mười tỷ nữa. "
     "Chị Quyên nói: giờ cả nhà bàn từ con số hôm nay."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('ĐẤT, TIẾT KIỆM, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Nhà đất, lãi suất, vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin vĩ mô mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com, cần tính cùng thì nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'ĐẤT CHIẾM BAO NHIÊU % TÀI SẢN?'), cols=CC,
      say=("Mảnh đất nhà anh chị đang chiếm bao nhiêu phần trăm tài sản? A, dưới ba mươi phần trăm. B, từ ba mươi đến sáu mươi phần trăm. Hay C, trên sáu mươi phần trăm? "
           "Và nếu hôm nay có đúng số tiền ấy trong tay, anh chị có mua lại mảnh đất đó không? Kể em nghe nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Mua 4,8 Tỷ Năm 2022, Rao 3,6 Tỷ Tháng 5 Vẫn Ế: Giữ Hay Bán?'
MT = ("Một lô đất ở Bảo Lâm, Lâm Đồng mua đầu năm 2022 giá 4,8 tỷ, tháng 5/2026 rao 3,6 tỷ vẫn chưa ai mua (VnExpress). Anh Hải, 42 tuổi, con thứ ba trong bốn anh em, cùng đứng tên vườn chè ba để lại gần Bảo Lộc. "
      "Tết 2022 có người trả 10 tỷ, nhà không bán; nay có người trả 7,5 tỷ. Chị cả Quyên muốn bán, em út Toàn muốn giữ, mẹ là bà Ngân, 73 tuổi. Giữ hay bán, tính sao cho đúng? "
      "Ba chi tiết, một lần trước (đất ven Hà Nội 2010–2013) và một phép thử 5 phút. Anh Hải, bà Ngân, chị Quyên, Toàn là nhân vật hư cấu; số liệu là thật. "
      "Giá 10 tỷ và 7,5 tỷ là giả định theo mức giảm khu vực Bảo Lộc – Bảo Lâm. Video không dự đoán giá, không khuyến nghị mua bán.\n\n"
      "Nguồn số liệu:\n"
      "• VnExpress 12/5/2026 (https://vnexpress.net/dat-nen-phia-nam-giam-ca-ty-dong-van-e-5072400.html): lô farmstay nghỉ dưỡng gần 1.200 m² ở Bảo Lâm, Lâm Đồng mua đầu 2022 giá 4,8 tỷ, đang rao khoảng 3,6 tỷ chưa có người mua; thanh khoản ở Bảo Lâm gần như đóng băng từ giữa 2023; theo đại diện một sàn giao dịch ở Đồng Nai: 2023–2024 chủ đất giảm 10–15%, 2025 giảm phổ biến 25–30%, đầu 2026 có người chấp nhận lỗ tới 50% vẫn chưa bán được\n"
      "• VTC News 12/10/2026 (https://vtcnews.vn/luong-tieu-thu-can-ho-dat-nen-o-tp-hcm-va-vung-phu-can-giam-den-66-ar1044734.html, số liệu DKRA): quý 3/2026 lượng tiêu thụ đất nền sơ cấp ở TP.HCM và vùng phụ cận giảm khoảng 66% so với quý 2\n"
      "• VnExpress 16/4/2026 (Đất nền ế khách, số liệu DKRA): quý 1/2026 TP.HCM và vùng giáp ranh 94 dự án với gần 7.500 sản phẩm sơ cấp, khoảng 224 sản phẩm bán được, tỷ lệ hấp thụ 3%\n"
      "• VOV 21/8/2026 (Bộ Xây dựng): quý 2/2026 đất nền 73.438 giao dịch, bằng 67,4% quý 1 và 59,9% cùng kỳ 2025\n"
      "• VnExpress 26/9/2024 (https://vnexpress.net/giao-dich-dat-nen-da-lat-bao-loc-giam-20-4797242.html): thị trường Lâm Đồng sốt 2021–2022; năm 2022 hơn 48.000 giao dịch đất; năm 2023 giao dịch bất động sản cả về số lượng và giá trị giảm đến 60%\n"
      "• Người Quan Sát 7/7/2025 (https://nguoiquansat.vn/gia-dat-nen-giam-den-30-o-loat-khu-vuc-tung-sot-nong-thi-truong-da-hinh-thanh-day-229669.html, dẫn Kinh tế & Đầu tư, báo cáo quý 2/2025): một số điểm nóng như Bảo Lộc, Bình Phước giá đất nền giảm sâu 25–30%\n"
      "• Dân trí 30/6/2026 (https://dantri.com.vn/bat-dong-san/dat-nen-het-thoi-la-ga-de-trung-vang-20260630104615828.htm): Bình Phước, Bảo Lộc, Hòa Bình, Thái Nguyên vẫn chưa phục hồi về mức giá đỉnh năm 2022 (theo khảo sát của một chuyên gia)\n"
      "• SGGP 26/6/2025: Quốc hội kéo dài miễn thuế sử dụng đất nông nghiệp đến hết 31/12/2030, hiệu lực từ 1/1/2026 (sau 2030 theo luật lúc đó)\n"
      "• VCCI 2/2/2026 (dẫn Tạp chí Tài chính Doanh nghiệp): thuế thu nhập cá nhân khi chuyển nhượng bất động sản 2% trên tổng số tiền thu được\n"
      "• VietnamPlus 10/11/2026: lãi tiết kiệm 12 tháng online đa số 5,3–6,8%/năm, trung vị khoảng 6%; VietnamFinance 7/2/2024: cuối 2023 kỳ hạn 12 tháng phổ biến khoảng 5%/năm, đầu 2023 có nơi 12%\n"
      "• CPI bình quân: 2022 tăng 3,15%, 2023 tăng 3,25%, 2024 tăng 3,63% (VnEconomy 6/7/2025); 2025 tăng 3,31% (VnEconomy 6/1/2026); 11 tháng 2026 tăng 4,44% (Báo Pháp luật Việt Nam 3/12/2026, Cục Thống kê)\n"
      "• Lần trước – VTC News 10/6/2013 (dẫn VnMedia): đất nền nhiều khu ở Hà Nội giảm 30–50% so với ba năm trước; đất thổ cư Đông Anh giảm 30–50% so với năm 2010, “khi giá đất ở đây dao động từ 14–20 triệu đồng/m2”; giao dịch rất ít. Kinh doanh và Phát triển 11/8/2026 (https://kinhdoanhvaphattrien.vn/bat-dong-san-qua-thoi-mua-ky-vong-ban-tuong-lai-48375.html): đất nền Uy Nỗ, Đông Anh khoảng 133 triệu đồng/m² (6/2026), giảm 23,1% so với đỉnh 173 triệu (2/2026) – khác lô, giá rao, chỉ để minh họa\n"
      "• Em tự tính (ví dụ giả định): lô Bảo Lâm 3,6/4,8 = 0,75, tức giảm 25%; vườn nhà Hải giả định giảm cùng mức: 10 tỷ x 0,75 = 7,5 tỷ. Kể cả nếu thương vụ Tết 2/2022 thành: 10 tỷ trừ thuế 2% còn 9,8 tỷ, mỗi người 2,45 tỷ; gửi tiết kiệm giả định lãi 5%/năm, lãi nhập gốc 58 tháng: x 1,266 ≈ 3,1 tỷ. Bán hôm nay: 7,5 tỷ x 0,98 / 4 ≈ 1,84 tỷ mỗi người; chênh ≈ 1,26 tỷ. "
      "Giá tiêu dùng cộng dồn (bình quân 2026 11 tháng so với bình quân 2022): 1,0325 x 1,0363 x 1,0331 x 1,0444 ≈ 1,154 (khoảng 15%); 7,5 / 1,154 ≈ 6,5 tỷ tính theo sức mua năm 2022, thấp hơn 10 tỷ khoảng 35%. Uy Nỗ 133 triệu/m² so với mức 14–20 triệu báo năm 2013 nêu: cao hơn nhiều lần (khác lô, giá rao). 224/7.500 ≈ 3%. "
      "Hải giả định đang thuê nhà, tài sản khác là 600 triệu tiết kiệm: phần vườn bán hôm nay sau thuế 1,84 tỷ; 1,84 / (1,84 + 0,6) ≈ 75%. Mốc A/B/C là mốc tự đặt để soi. Trong truyện, bà Ngân đã nhường phần thừa kế cho các con.\n\n"
      "Nhà đất, lãi suất, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính thử mảnh đất nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-13', gio_goi_y='20:00', gio='20:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 13/12 đã đủ thì chuyển kho dự phòng (số liệu đất nền đến quý 3/2026, dùng được tới trước Tết Đinh Mùi)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giữ hay bán đất', 'đất thừa kế anh em', 'giá đất Bảo Lộc', 'giá đất Lâm Đồng 2026', 'đất nền giảm giá', 'sốt đất 2022', 'thanh khoản đất nền', 'thuế bán đất 2%', 'đất nông nghiệp miễn thuế 2030', 'chứng khoán Huy Nguyễn'],
    bia_hook=['NỀN BÁN ĐƯỢC', 'CHỈ CÒN 1/3???'], badge='DKRA Q3 SO Q2/2026', bia_anh=HCM,
    bia_hook_b=['ĐẤT CỦA BA', 'GIỮ HAY BÁN???'], badge_b='BỐN ANH EM CHUNG SỔ',
    bia_hook_c=['ĐẤT NỀN Q2', 'GIẢM HƠN 40%'], badge_c='GIAO DỊCH SO CÙNG KỲ',
    reel_hook='MUA 4,8 TỶ NĂM 2022|RAO 3,6 TỶ VẪN Ế???',
    fb_post=("Một lô đất ở Bảo Lâm, Lâm Đồng mua đầu năm 2022 giá 4,8 tỷ, tháng 5/2026 rao 3,6 tỷ vẫn chưa ai mua (VnExpress).\n"
             "👉 Quý 2/2026, giao dịch đất nền cả nước bằng 59,9% cùng kỳ (Bộ Xây dựng)\n👉 Quanh TP.HCM, quý 3/2026 lượng tiêu thụ đất nền dự án giảm khoảng 66% so với quý 2 (DKRA)\n"
             "Mảnh đất nhà anh chị đang chiếm bao nhiêu phần trăm tài sản?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: MUA 4,8 TỶ NĂM 2022, NAY 3,6 TỶ – GIỮ HAY BÁN ĐẤT NHÀ (NV1 6/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
