# -*- coding: utf-8 -*-
# NV1B 30/11/2026 – VIDEO NÓNG kênh chính: Agribank vừa giảm mạnh lãi tiết kiệm online (6–11 tháng 6,6% → 3,5%, giảm 3,1 điểm) giữa làn sóng hạ lãi;
#   NHNN bơm ròng hơn 97.000 tỷ qua thị trường mở 2 phiên 26–27/11; Quốc hội đề nghị giảm lãi cho vay. Cú lật: người gửi thiệt ngay, người vay chưa chắc được;
#   lãi 6 tháng 3,5% thấp hơn giá cả tháng 10 tăng 5,09% so cùng kỳ (lãi thật âm); mức 9% có thật nhưng kèm điều kiện; lần trước 2023 lãi rơi từ 9–11% về quanh 5%.
# Không trùng 7 ngày: NONG2711A HPG, NONG2611A NOXH, NONG2311A vay hết ưu đãi (phía vay), NONG2211A NHNN hút ròng; reel 29/11 so 2 ngân hàng 50 triệu (reel, góc khác).
# WiData hết credit tới 00:00 4/12 → nguồn báo, ghi tên báo + ngày cho từng số.
# Nguồn:
#  - Kenh14 29/11/2026 (theo An ninh tiền tệ), VnExpress 28/11/2026, Znews 29/11/2026, Bnews 29/11/2026: Agribank online 1–2 tháng 4,75 → 2,6; 3–5 tháng 4,75 → 2,9;
#    6–11 tháng 6,6 → 3,5 (giảm 3,1 điểm); 12–18 tháng 6,8 → 5,4; 24–36 tháng 6,8 → 5,5; tại quầy cao nhất 5,5%; online không còn cao hơn quầy (trước cao hơn 0,8–2,6 điểm).
#  - Znews 29/11/2026: 12 tháng niêm yết tốt nhất khoảng 7–7,1% (MBV, Sacombank, VCBNeo, VPBank); niêm yết cao nhất 7,9% Saigonbank 13 tháng.
#  - Bnews 29/11/2026: mức 9–9,6% là chương trình ưu đãi kèm điều kiện (NCB 9% kèm phong tỏa khoản lãi trả trước; Vikki 9% từ 10 triệu, 6–13 tháng;
#    VPBank/Cake cộng 2,2 điểm đến hết 30/11), có sản phẩm buộc tất toán toàn bộ nếu rút trước hạn.
#  - MoneyF 30/11/2026 (theo Kinh tế Chứng khoán): Vietcombank, BIDV, VietinBank giảm 0,5 điểm kỳ hạn 6 tháng tại quầy, còn 3%/năm.
#  - Vninfor 30/11/2026 (theo Diễn đàn Doanh nghiệp): NHNN bơm ròng hơn 97 nghìn tỷ qua thị trường mở 2 phiên 26–27/11 (27/11: 76.363 tỷ; 26/11: 20.667 tỷ), lãi 4,5%/năm;
#    đến đầu 11/2026 cả 46 ngân hàng thương mại giảm tối thiểu 0,5 điểm lãi huy động từ 6 tháng; lãi cho vay khoản mới giảm bình quân 0,2–0,5 điểm;
#    lãi cho vay bình quân tháng 10/2026 tại 21 ngân hàng: 12 ngân hàng tăng so tháng trước; Nghị quyết 47/2026/QH16: tăng trưởng từ 10% trở lên, đề nghị giảm lãi cho vay.
#  - Nhân Dân 3/11/2026 (Cục Thống kê): CPI tháng 10/2026 +5,09% so cùng kỳ.
#  - PLO (2023): đầu năm 2023 lãi tiết kiệm phổ biến 9–11%/năm, đến giữa năm có nơi giảm một nửa.
#  - Báo Lào Cai 27/11/2023 (dẫn VTC News, NHNN): cuối 9/2023 BIDV, VietinBank, Agribank 12 tháng 5,3%, Vietcombank 5%; tiền gửi dân cư hơn 6,449 triệu tỷ,
#    +9,95% so cuối 2022 (+583.494 tỷ), 13 tháng liên tiếp tăng.
#  - VietnamPlus 20/7/2026: Thông tư 05/2026/TT-NHNN – bảo hiểm tiền gửi tối đa 350 triệu (gốc + lãi, 1 người, 1 tổ chức) từ 13/7/2026.
# SỐ TỰ TÍNH (giả định nhân vật chú Bình gửi 500 triệu online 6 tháng): 500 × 6,6% × 6/12 = 16,5 triệu; 500 × 3,5% × 6/12 = 8,75 triệu; hụt 7,75 triệu (khoảng 47%).
#   12 tháng: 500 × 5,4% = 27 triệu; 500 × 7% = 35 triệu. 3,5 − 5,09 = −1,59 điểm (lãi thật âm). 6,6 − 3,5 = 3,1. 250 + 250 = 500 (mỗi nơi dưới 350 triệu cả gốc lẫn lãi).
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
from lib import GOLD, RED, GREEN, BLUE, WHITE
CW = os.environ.get('CW', '/tmp/cw')
LO = CW + '/_video/queue/20261130_0815_nong'
KEY = 'NONG3011A'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
TP = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline night'
HN = 'ov:Hanoi skyline night||Hanoi skyline night'
BT = 'ov:Ben Thanh Market||Ben Thanh Market'
NHA = 'ov:Hanoi apartment buildings||Hanoi apartment buildings'
S = [
 # ---------------- MỞ ĐẦU ----------------
 dict(k='noti', ch='Mở đầu', short=True, cap=('LÃI 6 THÁNG', 'TỪ 6,6% CÒN 3,5%'), cols=CR, noti=dict(gio='07:30', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Ngân hàng', 'Agribank giảm mạnh lãi tiết kiệm online, có kỳ hạn giảm 3,1 điểm', R_),
        ('Ngân hàng', 'Sổ tiết kiệm', 'Sổ 500 triệu kỳ hạn 6 tháng của quý khách sắp đáo hạn', V_),
        ('Con gái', 'Tin nhắn', 'Bố ơi, lãi mới còn khoảng một nửa thôi, bố xem chưa?', X_)]),
      say=("Anh chị có cuốn sổ tiết kiệm nào sắp đáo hạn, tức là sắp hết kỳ để rút cả gốc lẫn lãi, trong tháng này không? Nếu có, tin này chạm thẳng vào túi tiền nhà mình. "
           "Agribank vừa cập nhật biểu lãi suất mới, báo chí đưa tin từ tối hai mươi tám tháng mười một. Gửi online kỳ hạn sáu đến mười một tháng, lãi từ sáu phẩy sáu phần trăm mỗi năm còn ba phẩy năm phần trăm, gần như chia đôi. "
           "Sáng nay chú Bình, lái xe đã nghỉ hưu ở Nam Định, nhận tin nhắn của con gái: bố ơi, lãi mới còn khoảng một nửa thôi.")),
 dict(k='bignum', anh=TP, cap=('6,6% CÒN 3,5%', 'LÃI TÍNH CHO CẢ NĂM'), cols=CR, value=3.5, fmt='{:,.1f}', unit='%', top='LÃI ONLINE 6 ĐẾN 11 THÁNG, AGRIBANK', sub='Trước đó 6,6% mỗi năm (Kenh14, Znews 29/11/2026)', col=RED,
      say=("Ba phẩy năm phần trăm. Giảm ba phẩy một điểm phần trăm nghĩa là trừ thẳng vào con số lãi: sáu phẩy sáu trừ ba phẩy một, còn ba phẩy năm. Con số này là lãi tính cho cả năm, gửi sáu tháng thì nhận khoảng một nửa số đó. "
           "Vì sao lãi giảm nhanh như vậy, ai được lợi, và cuốn sổ của chú Bình nên đi đâu?")),
 # ---------------- CHƯƠNG 1 ----------------
 dict(k='giay', ch='Chương 1 – Biểu lãi mới nói gì?', cap=('BIỂU LÃI ONLINE MỚI', 'KỲ HẠN NÀO CŨNG GIẢM'), cols=CR, moc=True, giay=dict(tieu_de='LÃI ONLINE AGRIBANK, CŨ VÀ MỚI', so='Theo Kenh14 và Znews, 29/11/2026', dau='ĐÃ ĐỌC', dieu=[
        ('1 đến 2 tháng: 4,75% còn 2,6%.', 'GIẢM 2,15'),
        ('6 đến 11 tháng: 6,6% còn 3,5%.', 'GIẢM 3,1'),
        ('12 đến 18 tháng: 6,8% còn 5,4%.', 'GIẢM 1,4'),
        ('24 đến 36 tháng: 6,8% còn 5,5%.', 'GIẢM 1,3')]),
      say=("Con gái gửi sang bảng so sánh, theo báo Znews và trang tin Kênh Mười Bốn. Kỳ hạn sáu đến mười một tháng giảm mạnh nhất. "
           "Kỳ hạn mười hai tháng còn năm phẩy bốn phần trăm. Các kỳ hạn khác, như anh chị thấy trên màn hình, kỳ nào cũng giảm.")),
 dict(k='cards', anh=BT, short=True, cap=('GỬI 500 TRIỆU, 6 THÁNG', 'HỤT GẦN 8 TRIỆU TIỀN LÃI'), cols=CR, moc=True,
      cards=[('16,5 triệu', 'Lãi 6,6%, biểu cũ', 'KỲ TRƯỚC'), ('8,75 triệu', 'Lãi 3,5%, biểu mới', 'KỲ NÀY'), ('7,75 triệu', 'Phần lãi bị hụt', 'GẦN MỘT NỬA')],
      say=("Em giả định chú Bình gửi online năm trăm triệu đồng, kỳ hạn sáu tháng. Theo biểu cũ, chú nhận khoảng mười sáu triệu rưỡi tiền lãi. "
           "Theo biểu mới, chưa tới chín triệu. Cùng số tiền, cùng kỳ hạn, phần lãi hụt gần tám triệu đồng.")),
 dict(k='chat', cap=('"RA QUẦY GỬI', 'CÓ CAO HƠN KHÔNG?"'), cols=CR, moc=True, chat=dict(ten='Con gái', tv='Đang hoạt động', gio='08:10', mau=G_, msgs=[
        ('me', 'Thế ra quầy gửi có cao hơn không con?'),
        ('Con gái', 'Giờ online với tại quầy gần như bằng nhau rồi bố'),
        ('Con gái', 'Tại quầy cao nhất cũng chỉ 5,5%')]),
      say=("Chú Bình hỏi lại: thế ra quầy gửi thì có cao hơn không? Con gái trả lời: theo báo, sau lần điều chỉnh này, lãi online và tại quầy gần như bằng nhau, tại quầy cao nhất cũng chỉ năm phẩy năm phần trăm. "
           "Trước đây gửi online cao hơn khá nhiều, giờ ở ngân hàng này thì gần như hết.")),
 # ---------------- CHƯƠNG 2 ----------------
 dict(k='bignum', ch='Chương 2 – Vì sao lãi gửi giảm?', anh=HN, cap=('HƠN 97.000 TỶ', 'NHÀ NƯỚC CHO NGÂN HÀNG VAY'), cols=CC, moc=True, value=97000, fmt='{:,.0f}', unit=' tỷ', top='NHNN BƠM RÒNG 26 VÀ 27/11/2026', sub='Hơn 97.000 tỷ qua 2 phiên (Diễn đàn Doanh nghiệp)', col=GOLD,
      say=("Vì sao lãi giảm? Nói gọn: Nhà nước đang cho các ngân hàng vay tiền dễ hơn. Theo Diễn đàn Doanh nghiệp, chỉ trong hai ngày hai mươi sáu và hai mươi bảy tháng mười một, Ngân hàng Nhà nước bơm ròng hơn chín mươi bảy nghìn tỷ đồng. "
           "Bơm ròng nghĩa là cho các ngân hàng vay ngắn hạn nhiều hơn số tiền thu về. Khi dễ vay tiền từ đó, ngân hàng bớt phải tranh nhau trả lãi cao cho người gửi. Đây là một trong những lý do lãi gửi đi xuống.")),
 dict(k='cards', anh=TP, cap=('NGƯỜI GỬI GIẢM NGAY', 'NGƯỜI VAY CHỜ ƯU ĐÃI'), cols=CC, moc=True,
      cards=[('46 ngân hàng', 'Đã giảm lãi gửi từ 6 tháng', 'TỪ NỬA ĐIỂM TRỞ LÊN'), ('3%', 'Vietcombank, BIDV, VietinBank', '6 THÁNG TẠI QUẦY'), ('0,2 đến 0,5 điểm', 'Lãi vay khoản mới giảm', 'BÌNH QUÂN')],
      say=("Theo cùng nguồn, đến đầu tháng mười một, cả bốn mươi sáu ngân hàng thương mại đã giảm lãi gửi từ kỳ hạn sáu tháng trở lên, mỗi nơi giảm từ nửa điểm phần trăm trở lên. "
           "Vietcombank, BIDV, VietinBank chỉ còn ba phần trăm cho kỳ hạn sáu tháng tại quầy. Còn lãi của khoản vay mới, tính bình quân, giảm từ không phẩy hai đến không phẩy năm điểm phần trăm.")),
 dict(k='chat', cap=('"NGƯỜI VAY CHẮC', 'MỪNG LẮM NHỈ?"'), cols=CC, moc=True, chat=dict(ten='Anh Quân (con rể)', tv='Đang hoạt động', gio='10:20', mau=X_, msgs=[
        ('me', 'Lãi gửi giảm thế, người vay chắc mừng lắm nhỉ?'),
        ('Anh Quân (con rể)', 'Hơn 20 nơi cho vay có gói ưu đãi giảm lãi, kèm điều kiện'),
        ('Anh Quân (con rể)', 'Tháng 10, 12 trên 21 ngân hàng lãi vay bình quân còn tăng')]),
      say=("Chú hỏi con rể, anh Quân, đang trả góp căn hộ: người vay chắc mừng lắm? Anh Quân trả lời: cũng có hơn hai mươi ngân hàng và công ty cho vay công bố gói ưu đãi, giảm lãi khá nhiều, nhưng kèm điều kiện. Còn tính chung thì chỉ giảm chút ít. "
           "Còn tính bình quân mọi khoản vay, tháng mười, mười hai trong hai mươi mốt ngân hàng lại có lãi vay tăng. Vay mới thì rẻ hơn chút, người đang vay như anh Quân thì gần như chưa được giảm. Người gửi thấy lãi giảm ngay, người vay thì phải chờ.")),
 # ---------------- CHƯƠNG 3 ----------------
 dict(k='bignum', ch='Chương 3 – Lãi thật đang âm?', anh=BT, short=True, cap=('LÃI GỬI 3,5%', 'GIÁ CẢ TĂNG KHOẢNG 5%'), cols=CR, moc=True, value=5.09, fmt='{:,.2f}', unit='%', top='GIÁ CẢ THÁNG 10/2026 SO VỚI CÙNG KỲ', sub='Chỉ số giá tiêu dùng, Cục Thống kê (Nhân Dân 3/11/2026)', col=RED,
      say=("Còn một con số chú Bình chưa để ý. Theo Cục Thống kê, giá cả tháng mười cao hơn cùng kỳ năm ngoái khoảng năm phần trăm. "
           "Lãi thật là lãi gửi trừ đi phần giá cả tăng. Nếu giá cả cứ tăng khoảng năm phần trăm như vậy, gửi ba phẩy năm phần trăm thì lãi thật xấp xỉ âm một phẩy năm. Tiền trong sổ vẫn tăng về con số, nhưng mua được ít hàng hơn.")),
 dict(k='bars', anh=TP, cap=('CÙNG KỲ 12 THÁNG', 'NƠI 5,4%, NƠI 7,1%'), cols=CC, moc=True,
      bars=[('Agribank 12 tháng', 5.4, GOLD, '5,4%'), ('Giá cả tăng', 5.09, RED, '5,09%'), ('Tốt nhất 12 tháng', 7.1, GREEN, '7,1%')],
      say=("So cùng kỳ hạn mười hai tháng cho công bằng. Agribank năm phẩy bốn phần trăm, vừa nhỉnh hơn mức giá cả tăng. "
           "Mức tốt nhất được công bố công khai hiện nay, theo Znews, khoảng bảy đến bảy phẩy một phần trăm, ở vài ngân hàng.")),
 dict(k='giay', cap=('LÃI 9% CÓ THẬT', 'NHƯNG ĐI KÈM ĐIỀU KIỆN'), cols=CR, moc=True, giay=dict(tieu_de='NHỮNG MỨC 9% TRÊN BÁO', so='Theo Bnews (TTXVN), 29/11/2026', dau='ĐỌC KỸ', dieu=[
        ('Có nơi phải phong tỏa khoản lãi trả trước.', 'ĐIỀU KIỆN'),
        ('Có nơi chỉ vài kỳ hạn, có tiền tối thiểu.', 'ĐIỀU KIỆN'),
        ('Có chương trình ưu đãi chỉ chạy vài tuần.', 'CÓ HẠN'),
        ('Có nơi rút trước hạn phải tất toán hết.', 'RỦI RO')]),
      say=("Trên mạng, chú Bình vẫn thấy quảng cáo lãi chín phần trăm. Theo Bnews, những mức này có thật, nhưng là chương trình ưu đãi. "
           "Có nơi phải phong tỏa, tức là khóa lại khoản lãi trả trước. Có nơi chỉ áp dụng vài kỳ hạn và đòi số tiền tối thiểu. Và có sản phẩm, nếu rút trước hạn, phải tất toán, tức là đóng luôn cả sổ.")),
 dict(k='chat', cap=('"CHUYỂN HẾT SANG', 'CHỖ 9% LUÔN HẢ BỐ?"'), cols=CR, moc=True, chat=dict(ten='Con gái', tv='Đang hoạt động', gio='11:30', mau=G_, msgs=[
        ('me', 'Thôi bố chuyển hết sang chỗ 9% cho xong'),
        ('Con gái', 'Bố đọc điều kiện trước đã'),
        ('Con gái', 'Rút sớm thì 9% còn gần như 0%')]),
      say=("Chú nhắn: thôi bố chuyển hết sang chỗ chín phần trăm cho xong. Con gái can: bố đọc điều kiện trước đã. "
           "Nếu giữa chừng nhà cần tiền mà rút trước hạn, thường chỉ được lãi không kỳ hạn, rất thấp, gần như bằng không, thì con số chín phần trăm trên quảng cáo gần như không còn ý nghĩa.")),
 # ---------------- CHƯƠNG 4 ----------------
 dict(k='call', ch='Chương 4 – Lần trước là năm 2023', cap=('"NĂM 2023 LÃI CŨNG RƠI', 'TỪ 9% VỀ KHOẢNG 5%"'), cols=CC, moc=True, call=dict(ten='Bác Hòa', phu='Bạn cũ, gửi tiết kiệm 30 năm', mau=V_, loi=[
        'Năm 2023 lãi cũng rơi như thế này', 'Đầu năm 9%, đến tháng 9 còn khoảng 5%']),
      say=("Buổi trưa, chú Bình gọi cho bác Hòa, người bạn cũ gửi tiết kiệm ba mươi năm. Bác cười: chuyện này không mới. "
           "Năm 2023, lãi cũng rơi như thế. Đầu năm nhiều nơi còn chín phần trăm, đến tháng chín, ngân hàng lớn chỉ còn khoảng năm phần trăm.")),
 dict(k='giay', cap=('NĂM 2023', 'NHỮNG CON SỐ CỦA LẦN TRƯỚC'), cols=CC, moc=True, giay=dict(tieu_de='NHỮNG CON SỐ CỦA NĂM 2023', so='Theo PLO và VTC News (số liệu NHNN), 2023', dau='SO SÁNH', dieu=[
        ('Đầu năm 2023: phổ biến 9 đến 11% mỗi năm.', 'CAO'),
        ('Từ tháng 3/2023: lãi giảm liên tục.', 'RƠI'),
        ('Cuối 9/2023, ngân hàng lớn: 5 đến 5,3%.', '12 THÁNG'),
        ('Tiền gửi dân cư: vẫn tăng 13 tháng liền.', 'VẪN GỬI')]),
      say=("Những con số của năm đó. Đầu năm 2023, lãi tiết kiệm phổ biến từ chín đến mười một phần trăm mỗi năm, theo báo PLO. Từ tháng ba, lãi giảm liên tục. "
           "Đến cuối tháng chín, kỳ hạn mười hai tháng ở các ngân hàng lớn còn từ năm đến năm phẩy ba phần trăm, theo VTC News dẫn số liệu Ngân hàng Nhà nước.")),
 dict(k='bignum', anh=HN, cap=('LÃI RƠI MẠNH', 'TIỀN GỬI DÂN CƯ VẪN TĂNG 9,95%'), cols=CC, moc=True, value=9.95, fmt='{:,.2f}', unit='%', top='TIỀN GỬI DÂN CƯ, 9 THÁNG ĐẦU 2023', sub='So với cuối 2022 (VTC News, số liệu NHNN)', col=GREEN,
      say=("Và đây là điều bất ngờ của lần trước. Lãi rơi mạnh, nhưng chín tháng đầu năm đó, tổng tiền gửi của người dân vẫn tăng gần mười phần trăm, và tăng mười ba tháng liền. "
           "Chưa thấy cảnh tiền rời ngân hàng ồ ạt. Sổ tiết kiệm, không phải bảo hiểm hay trái phiếu bán kèm, thì không mất gốc chỉ vì lãi giảm.")),
 dict(k='checklist', anh=TP, cap=('GIỐNG 2, MỚI 2', 'SO VỚI NĂM 2023'), cols=CC, moc=True,
      items=[('Giống: lãi giảm ở mọi kỳ hạn', RED), ('Giống: người gửi thấy ngay ở kỳ đáo hạn', RED), ('Lần này: nhiều mức 9% kèm điều kiện', GOLD), ('Mới: bảo hiểm tiền gửi 350 triệu', GREEN)],
      say=("So với năm 2023, có hai điểm giống. Lãi giảm ở mọi kỳ hạn, và người gửi thấy ngay ở kỳ đáo hạn kế tiếp. "
           "Hai điểm đáng chú ý của lần này. Quảng cáo lãi rất cao kèm điều kiện xuất hiện nhiều, dễ làm người gửi chạy theo. Và lưới an toàn dày hơn. Từ tháng bảy năm nay, nếu một ngân hàng đổ vỡ, bảo hiểm tiền gửi trả tối đa ba trăm năm mươi triệu đồng cho một người, tính cả gốc lẫn lãi. Mức cũ chỉ là một trăm hai mươi lăm triệu.")),
 # ---------------- CHƯƠNG 5 ----------------
 dict(k='cards', ch='Chương 5 – Ba con đường cho 500 triệu', anh=NHA, cap=('CÙNG 1 NĂM', 'NƠI 17,5 TRIỆU, NƠI 35 TRIỆU'), cols=CC, moc=True,
      cards=[('17,5 triệu', 'Gửi 6 tháng 2 lần, 3,5%', 'NẾU LÃI GIỮ NGUYÊN'), ('27 triệu', 'Kỳ 12 tháng, lãi 5,4%', 'SAU 1 NĂM'), ('35 triệu', 'Nơi khác 12 tháng, lãi 7%', 'SAU 1 NĂM')],
      say=("Quy hết về một năm cho dễ so. Một, gửi sáu tháng hai lần, nếu lãi giữ nguyên ba phẩy năm phần trăm, được khoảng mười bảy triệu rưỡi. Hai, kỳ hạn mười hai tháng ở chính ngân hàng đó, lãi năm phẩy bốn phần trăm, được hai mươi bảy triệu. "
           "Ba, nơi công bố bảy phần trăm cho kỳ hạn mười hai tháng, được khoảng ba mươi lăm triệu. Đổi lại, kỳ hạn mười hai tháng thì tiền nằm lâu hơn. Đây chỉ là phép tính minh họa, mức bảy phần trăm có thể kèm điều kiện, phải hỏi lại ngân hàng trước khi gửi.")),
 dict(k='chat', cap=('"BỐ CHIA ĐÔI 2 NƠI', 'MỖI NƠI 250 TRIỆU"'), cols=CC, moc=True, chat=dict(ten='Con gái', tv='Đang hoạt động', gio='20:15', mau=G_, msgs=[
        ('me', 'Bố chia đôi, mỗi nơi 250 triệu, kỳ 12 tháng'),
        ('me', 'Một nơi gửi lại chỗ cũ, một nơi lãi cao hơn'),
        ('Con gái', 'Mỗi nơi dưới 350 triệu, bố yên tâm')]),
      say=("Tối đó chú Bình chốt kế hoạch. Năm trăm triệu để ở một ngân hàng đã vượt mức bảo hiểm ba trăm năm mươi triệu, nên chú chia đôi, mỗi nơi hai trăm năm mươi triệu, kỳ hạn mười hai tháng. Một nửa gửi lại chỗ cũ, một nửa sang nơi lãi cao hơn sau khi đọc kỹ điều kiện. "
           "Con gái nhắn lại: mỗi nơi dưới ba trăm năm mươi triệu cả gốc lẫn lãi, bố yên tâm. Đó là lựa chọn của chú Bình, không phải lời khuyên chung cho mọi người.")),
 # ---------------- CHƯƠNG 6 ----------------
 dict(k='checklist', ch='Chương 6 – Phép thử cho cuốn sổ', anh=HN, cap=('PHÉP THỬ', 'LÃI CỦA ANH CHỊ TRỪ 5%'), cols=CC, moc=True,
      items=[('Ra số âm: tiền đang mất sức mua', RED), ('Từ 0 đến 2,5 điểm: giữ được sức mua', GREEN), ('Trên 2,5 điểm: đọc kỹ điều kiện', GOLD), ('Sổ nào đáo hạn trong 30 ngày?', GOLD)],
      say=("Em gợi ý một phép thử tự soi. Lấy lãi suất cuốn sổ của anh chị, trừ đi khoảng năm phần trăm giá cả tăng. Ví dụ sổ năm phẩy bốn phần trăm, trừ năm còn dương một chút. Nếu ra số âm, tiền đang mất sức mua. "
           "Nếu dương dưới hai phẩy năm điểm, tiền đang giữ được sức mua. Nếu cao hơn nữa, nhiều khả năng là mức ưu đãi, hãy đọc kỹ điều kiện. Đây là mốc tự soi, không phải lời khuyên.")),
 dict(k='checklist', anh=TP, cap=('3 ĐIỀU THEO DÕI TỚI TẾT', 'CHUNGKHOANHUYNGUYEN.COM'), cols=CC, moc=True,
      items=[('Các ngân hàng khác có giảm theo?', GOLD), ('Giá cả tháng 11 tăng bao nhiêu?', GOLD), ('Lãi vay có giảm thật?', RED)],
      say=("Ba điều đáng theo dõi từ nay tới Tết. Các ngân hàng khác có giảm theo hay không. Giá cả tháng mười một, công bố đầu tháng tới, tăng bao nhiêu. Và lãi cho vay có giảm thật hay không. Muốn hiểu vì sao gửi tiết kiệm an toàn mà chưa chắc giữ được sức mua, anh chị có thể đọc bài miễn phí trên chứng khoán Huy Nguyễn chấm com.")),
 # ---------------- KẾT ----------------
 dict(k='chat', ch='Kết – Tin nhắn cuối ngày', cap=('"TIỀN GỬI KHÔNG MẤT', 'NHƯNG LÃI THÌ PHẢI ĐI TÌM"'), cols=CC, moc=True, chat=dict(ten='Bác Hòa', tv='Đang hoạt động', gio='21:30', mau=V_, msgs=[
        ('Bác Hòa', 'Năm 2023 bác cũng không chạy theo ai'),
        ('me', 'Vâng, em chia hai nơi, đọc kỹ rồi mới ký'),
        ('me', 'Tiền gửi không mất, nhưng lãi thì phải đi tìm')]),
      say=("Chín giờ rưỡi tối, bác Hòa nhắn: năm đó bác cũng không chạy theo ai, chỉ đọc kỹ rồi mới gửi. "
           "Chú Bình gõ thêm một dòng: tiền gửi không mất, nhưng lãi thì giờ phải tự đi tìm.")),
 dict(k='end', cap=('LÃI SỔ TIẾT KIỆM CỦA ANH CHỊ', 'TRỪ 5% CÒN ÂM HAY DƯƠNG?'), cols=CC,
      say=("Còn anh chị, lãi cuốn sổ tiết kiệm của nhà mình, trừ đi khoảng năm phần trăm giá cả tăng, đang ra số âm hay số dương?")),
]
import ql_post; S = ql_post.tach(S, max_tu=50, anh_mac_dinh='Ho Chi Minh City skyline night')
for c in S: c['say'] = lib.doc(c['say'])
TIEU = 'Lãi Suất Tiết Kiệm Giảm Mạnh: Agribank 6 Tháng 6,6% Còn 3,5%, Gửi 500 Triệu Hụt Gần 8 Triệu?'
MT = ("NÓNG: Agribank vừa giảm mạnh lãi suất tiết kiệm online – kỳ hạn 6–11 tháng từ 6,6%/năm còn 3,5%/năm (giảm 3,1 điểm), giữa làn sóng hạ lãi. "
      "Vì sao lãi giảm khi NHNN bơm ròng hơn 97.000 tỷ, vì sao người gửi thiệt ngay mà người vay chưa chắc được, lãi thật đang âm ra sao, mức 9% kèm điều kiện gì, lần trước năm 2023 người gửi đã làm gì, và phép thử cho cuốn sổ của anh chị.\n\n"
      "Nguồn số liệu:\n"
      "• Kenh14 29/11/2026 (theo An ninh tiền tệ), Znews 29/11/2026, VnExpress 28/11/2026: Agribank online 1–2 tháng 4,75% còn 2,6%; 3–5 tháng 4,75% còn 2,9%; 6–11 tháng 6,6% còn 3,5%; 12–18 tháng 6,8% còn 5,4%; 24–36 tháng 6,8% còn 5,5%; tại quầy cao nhất 5,5%; online trước đây cao hơn quầy 0,8–2,6 điểm, nay gần như không còn chênh\n"
      "• Znews 29/11/2026: kỳ hạn 12 tháng niêm yết tốt nhất khoảng 7–7,1%/năm (MBV, Sacombank, VCBNeo, VPBank)\n"
      "• Bnews (TTXVN) 29/11/2026: các mức 9–9,6%/năm là chương trình ưu đãi kèm điều kiện (NCB 9% kèm phong tỏa khoản lãi trả trước; Vikki Bank 9% kỳ 6–13 tháng từ 10 triệu; VPBank/Cake cộng thêm 2,2 điểm đến hết 30/11; có sản phẩm buộc tất toán toàn bộ nếu rút trước hạn)\n"
      "• MoneyF 30/11/2026 (theo Kinh tế Chứng khoán): Vietcombank, BIDV, VietinBank kỳ hạn 6 tháng tại quầy còn 3%/năm\n"
      "• Vninfor 30/11/2026 (theo Diễn đàn Doanh nghiệp): NHNN bơm ròng hơn 97 nghìn tỷ qua thị trường mở 2 phiên 26–27/11 (lãi 4,5%/năm); đến đầu tháng 11/2026 cả 46 NHTM giảm tối thiểu 0,5 điểm lãi huy động từ 6 tháng; lãi cho vay khoản mới giảm bình quân 0,2–0,5 điểm; lãi cho vay bình quân tháng 10/2026: 12/21 ngân hàng tăng so tháng trước; hơn 20 TCTD công bố gói giảm lãi cho vay 1,5–2 điểm (kèm điều kiện); Nghị quyết 47/2026/QH16: tăng trưởng từ 10% trở lên, đề nghị giảm lãi cho vay\n"
      "• Nhân Dân 3/11/2026 (Cục Thống kê): CPI tháng 10/2026 tăng 5,09% so cùng kỳ\n"
      "• PLO 2023: đầu năm 2023 lãi tiết kiệm phổ biến 9–11%/năm; Báo Lào Cai 27/11/2023 (dẫn VTC News, số liệu NHNN): cuối 9/2023 kỳ hạn 12 tháng Vietcombank 5%, BIDV/VietinBank/Agribank 5,3%; tiền gửi dân cư tăng 9,95% so cuối 2022 (thêm 583.494 tỷ), 13 tháng liên tiếp tăng\n"
      "• VietnamPlus 20/7/2026: Thông tư 05/2026/TT-NHNN – bảo hiểm tiền gửi tối đa 350 triệu đồng (gốc và lãi, một người, một tổ chức) từ 13/7/2026, mức cũ 125 triệu\n"
      "• Tự tính (giả định 500 triệu, kỳ 6 tháng): 6,6% ≈ 16,5 triệu; 3,5% ≈ 8,75 triệu; hụt 7,75 triệu; gửi 6 tháng 2 lần nếu lãi giữ 3,5% ≈ 17,5 triệu/năm; kỳ 12 tháng 5,4% = 27 triệu, 7% = 35 triệu; lãi thật xấp xỉ 3,5% − 5,09% ≈ âm 1,5 điểm (giả định giá cả giữ mức tăng tháng 10)\n\n"
      "Gửi tiết kiệm an toàn chưa chắc lãi thực – lạm phát và sức mua: https://chungkhoanhuynguyen.com/hoc/gui-tiet-kiem-an-toan-chua-chac-lai-thuc-lam-phat-va-suc-mua-sau-10.html\n"
      "Lãi suất giảm ở 46 ngân hàng – ai được giảm: https://chungkhoanhuynguyen.com/hoc/lai-suat-giam-o-46-ngan-hang-ai-duoc-giam-2-vi-sao-khoan-vay-mua-nha.html\n"
      "Cần trao đổi riêng về kế hoạch tài chính: Zalo 0365.188.286\n\n"
      "Nhân vật chú Bình, con gái, anh Quân, bác Hòa là hư cấu; số liệu là thật theo nguồn trên. Lãi suất thay đổi thường xuyên, anh chị kiểm tra trực tiếp với ngân hàng.\n"
      "Chia sẻ góc nhìn, không phải khuyến nghị.")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Tin nóng trong ngày', ngay='2026-11-30', gio_goi_y='19:30', gio='19:30', nhac='lofi',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['lãi suất tiết kiệm', 'lãi suất ngân hàng hôm nay', 'Agribank giảm lãi suất', 'lãi suất giảm', 'gửi tiết kiệm', 'lãi suất thực', 'NHNN bơm tiền', 'bảo hiểm tiền gửi', 'tin nóng tài chính', 'lãi suất tháng 12'],
    bia_hook=['LÃI 6 THÁNG', '6,6% CÒN 3,5%'], badge='GIẢM 3,1 ĐIỂM',
    bia_anh='Ho Chi Minh City skyline night||Ho Chi Minh City skyline night',
    bia_hook_b=['GỬI 500 TRIỆU', 'HỤT 7,75 TRIỆU'], badge_b='TIỀN LÃI 6 THÁNG',
    bia_hook_c=['GỬI 3,5%', 'GIÁ CẢ 5,09%'], badge_c='LÃI THẬT ĐANG ÂM???',
    reel_hook='LÃI TIẾT KIỆM 6,6% CÒN 3,5%|500 TRIỆU HỤT GẦN 8 TRIỆU???',
    fb_post=("Lãi tiết kiệm vừa giảm mạnh 😳\n\n👉 Agribank online 6–11 tháng: 6,6% còn 3,5%\n👉 Gửi 500 triệu 6 tháng: lãi từ 16,5 triệu còn 8,75 triệu\n"
             "👉 Giá cả tháng 10 tăng 5,09% – lãi thật đang âm\n\nLãi sổ của anh chị trừ 5% còn âm hay dương?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – NÓNG 30/11: Agribank giảm lãi tiết kiệm 6,6%% còn 3,5%%; làn sóng hạ lãi, lãi thật âm, lần trước 2023 (NV1B 30/11/2026).\n"
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({}, open(LO + '/px_tuan.json', 'w'))
CX = {'noti': ('tò mò', 'chuông thông báo'), 'chat': ('tâm sự', 'tiếng gõ phím'), 'call': ('trầm, lo', 'chuông gọi'), 'giay': ('căng', 'lật giấy'),
      'bignum': ('sốc', 'trống nhấn'), 'cards': ('suy nghĩ', 'nền phố'), 'bars': ('so sánh', 'nền phố'), 'checklist': ('quyết tâm', 'tick'), 'text': ('ngộ ra', 'nền nhẹ'), 'end': ('mở', 'nhạc kết')}
with open(LO + '/phan_canh.md', 'w', encoding='utf-8') as f:
    f.write('| # | loại | hình (thẻ form cũ) | cảm xúc | tiếng động |\n|---|---|---|---|---|\n')
    for i, c in enumerate(S, 1):
        cx = CX.get(c['k'], ('', '')); f.write('| %d | the/%s | %s | %s | %s |\n' % (i, c['k'], ' / '.join(c.get('cap', ('', ''))), cx[0], cx[1]))
from collections import Counter
cnt = Counter(c['k'] for c in S); dt = sum(cnt[k] for k in ('chat', 'noti', 'call', 'giay'))
print('so chu', lib.dem(S), 'canh', len(S), dict(cnt), 'dien thoai/giay %d/%d' % (dt, len(S)), 'tieu de', len(TIEU))
m = META[KEY]
for k in ('badge', 'badge_b', 'badge_c'): print(k, len(m[k]), m[k])
for k in ('bia_hook', 'bia_hook_b', 'bia_hook_c'): print(k, [len(x) for x in m[k]])
sys.path.insert(0, CW + '/_video'); import kiem_loi
for q in kiem_loi.kiem([{"loi": c['say']} for c in S], None, True):
    if 'câu cụt' not in q: print(q)
