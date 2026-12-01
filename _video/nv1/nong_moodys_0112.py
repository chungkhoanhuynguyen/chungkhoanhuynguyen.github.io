# -*- coding: utf-8 -*-
# NV1B 01/12/2026 – VIDEO NÓNG kênh chính: Moody's nâng xếp hạng tín nhiệm quốc gia Việt Nam từ Ba2 lên Ba1 (27/11/2026), còn cách hạng đầu tư 1 bậc.
#   Cú lật: phiên thứ Hai 30/11 VN-Index giảm nhẹ, khối ngoại bán ròng khoảng 647 tỷ; lần trước Moody's nâng Ba3 → Ba2 ngày 6/9/2022, VN-Index 1.277,4 → 15/11/2022 còn 911,9.
#   Xếp hạng là "điểm tín dụng" của quốc gia đi vay, không phải điểm của cổ phiếu; Moody's còn lo tín dụng tăng nhanh, đòn bẩy cao – chạm thẳng người đang vay.
# Không trùng 7 ngày: NONG3011A lãi tiết kiệm, NONG2711A HPG, NONG2611A NOXH, NONG2511A gạo, NONG2411A tỷ giá; CH0112DG đấu giá đất, CH0312TS nhà đất, CH0412DH đất hiếm. Chưa lô nào nói Moody's.
# WiData hết credit tới 00:00 4/12 → nguồn báo, ghi tên báo + ngày cho từng số.
# Nguồn:
#  - CafeF 28/11/2026 (dẫn Bộ Tài chính), Báo Quốc tế 29/11/2026 (TTXVN), Sputnik Việt Nam 29/11/2026: ngày 27/11/2026 Moody's nâng xếp hạng nhà phát hành dài hạn nội tệ, ngoại tệ
#    của Chính phủ từ Ba2 lên Ba1, triển vọng ổn định; "chỉ còn cách ngưỡng Đầu tư một bậc"; lý do: GDP thực tăng 9% trong 9 tháng 2026 (cả năm 2025: 8%); FDI đăng ký 10 tháng +74%;
#    nợ Chính phủ khoảng 30% GDP năm 2026, dự báo khoảng 35% cuối thập kỷ, "vừa phải"; cải cách thể chế. Giữ triển vọng ổn định vì: chất lượng, minh bạch số liệu; chất lượng pháp luật;
#    hiệu quả chính sách tiền tệ; tăng trưởng tín dụng; đòn bẩy hệ thống tài chính. Hạ hạng nếu tín dụng và đòn bẩy tăng nhanh làm yếu ngân hàng.
#    S&P và Fitch: BB+ ổn định (cách hạng đầu tư 1 bậc). R&I (Nhật Bản) nâng ngoại tệ lên BBB- ngày 8/10/2026. Mục tiêu: đến 2030 đạt hạng đầu tư (Sputnik dẫn QĐ 1919/QĐ-TTg 2/10/2026).
#  - SGGP 6/9/2022, Thị trường Tài chính Tiền tệ 7/9/2022: ngày 6/9/2022 Moody's nâng Việt Nam từ Ba3 lên Ba2, triển vọng ổn định.
#  - VOH 6/9/2022: VN-Index kết phiên 6/9/2022 1.277,4 điểm. TT Tài chính Tiền tệ 15/11/2022: VN-Index 15/11/2022 xuống đáy mới 911,9 điểm.
#  - Người Quan Sát 16/11/2022: đỉnh 1.524 điểm (4/4/2022), mất hơn 40% sau 7 tháng; dư nợ margin cuối quý 3/2022 khoảng 165.000 tỷ; call margin, giải chấp, lãi suất tăng.
#  - Thương Trường 30/11/2026, index.vn 30/11/2026: VN-Index 30/11/2026 giảm 1,26 điểm (0,08%) còn 1.652,64; khối ngoại bán ròng khoảng 647 tỷ toàn thị trường.
#  - VinaCapital Insights 29/1/2026: ước tính việc nâng lên hạng đầu tư có thể giúp giảm chi phí vay vốn tới 150 điểm cơ bản; quỹ hưu trí, bảo hiểm thường giới hạn tài sản dưới hạng đầu tư (VCCI 30/10/2026).
#  - Diễn đàn Doanh nghiệp (qua Vninfor 30/11/2026): đến đầu 11/2026 cả 46 NHTM giảm lãi huy động từ 6 tháng (lần này lãi đi xuống; năm 2022 lãi tăng – Người Quan Sát 16/11/2022).
# SỐ TỰ TÍNH: (1.277,4 − 911,9) / 1.277,4 = 28,6%. Giả định anh Tuấn: vốn mình 200 triệu + vay 100 triệu = 300 triệu cổ phiếu; giảm 20% → mất 60 triệu = 30% vốn mình;
#   không vay: 200 triệu giảm 20% → mất 40 triệu = 20%. Trả bớt 50 triệu vay: 250 triệu cổ phiếu (bán bớt 50) giảm 20% → mất 50 triệu = 25%. 150 điểm cơ bản = 1,5 điểm phần trăm.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
from lib import GOLD, RED, GREEN, BLUE, WHITE
CW = os.environ.get('CW', '/tmp/cw')
LO = CW + '/_video/queue/20261201_0815_nong'
KEY = 'NONG0112A'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
TP = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline night'
HN = 'ov:Hanoi skyline night||Hanoi skyline night'
SGD = 'ov:Ho Chi Minh City Stock Exchange||Ho Chi Minh City Stock Exchange'
BIT = 'ov:Bitexco Financial Tower||Bitexco Financial Tower'
NHA = 'ov:Hanoi apartment buildings||Hanoi apartment buildings'
S = [
 # ---------------- MỞ ĐẦU ----------------
 dict(k='noti', ch='Mở đầu', cap=('VIỆT NAM ĐƯỢC NÂNG HẠNG TÍN NHIỆM', 'NHÀ MÌNH ĐƯỢC GÌ???'), cols=CR, noti=dict(gio='07:40', ngay='Thứ Bảy 28/11', items=[
        ('Tin tức', 'Kinh tế', "Moody's nâng xếp hạng tín nhiệm Việt Nam, còn 1 bậc là hạng đầu tư", G_),
        ('Zalo', 'Nhóm Chứng Khoán Văn Phòng', 'Tin cực tốt! Thứ Hai vào hàng đi anh em', V_),
        ('Vợ', 'Tin nhắn', 'Tin tốt thế, nhà mình có được gì không anh?', X_)]),
      say=("Anh chị có từng nghe một tin rất tốt cho đất nước, rồi tự hỏi: vậy tiền lương, khoản vay hay mấy cổ phiếu nhà mình được gì? "
           "Ngày hai mươi bảy tháng mười một, Moody's, một hãng chuyên chấm điểm khả năng trả nợ của các nước, vừa nâng điểm của Việt Nam thêm một bậc. "
           "Sáng thứ Bảy, anh Tuấn, kế toán ở Hà Nội, thấy nhóm Zalo chứng khoán ở cơ quan hô: thứ Hai vào hàng đi anh em. Vợ anh nhắn: tin tốt thế, nhà mình có được gì không?")),
 dict(k='bignum', anh=HN, cap=('CHỈ CÒN 1 BẬC', 'LÀ TỚI HẠNG ĐẦU TƯ'), cols=CC, value=1, fmt='{:,.0f}', unit=' BẬC', top="MOODY'S NÂNG TÍN NHIỆM VIỆT NAM, 27/11/2026", sub='Còn cách hạng đầu tư 1 bậc (CafeF 28/11/2026)', col=GOLD,
      say=("Theo báo CafeF, sau lần nâng này, Việt Nam chỉ còn cách hạng đầu tư đúng một bậc. Hạng đầu tư là nhóm điểm được coi là đáng tin để cho vay. "
           "Nhưng buổi giao dịch chứng khoán thứ Hai ngay sau đó lại không như nhóm Zalo mong. Và chuyện năm 2022 cho thấy chỗ cần soi nhất là khoản vay của chính mỗi nhà.")),
 # ---------------- CHƯƠNG 1 ----------------
 dict(k='giay', ch='Chương 1 – Điểm tín dụng của cả nước', short=True, cap=('BẢNG ĐIỂM CỦA MỘT QUỐC GIA', 'VIỆT NAM ĐANG Ở ĐÂU?'), cols=CC, moc=True, giay=dict(tieu_de="THANG ĐIỂM CỦA MOODY'S (RÚT GỌN)", so='Theo CafeF 28/11/2026 và SGGP 6/9/2022', dau='ĐÃ ĐỌC', dieu=[
        ('Bậc trên: hạng đầu tư (Baa3).', 'MỤC TIÊU'),
        ('Bậc giữa: Việt Nam từ 27/11/2026 (Ba1).', 'HIỆN TẠI'),
        ('Bậc dưới: Việt Nam từ 6/9/2022 (Ba2).', 'LẦN TRƯỚC'),
        ('Thấp hơn nữa: trước tháng 9/2022.', 'CŨ HƠN')]),
      say=("Xếp hạng tín nhiệm hiểu đơn giản là điểm tín dụng của cả một quốc gia. Giống như khi anh chị đi vay ngân hàng, lịch sử trả nợ tốt thì dễ được duyệt và lãi thấp hơn. "
           "Quốc gia cũng vậy. Điểm càng cao, Chính phủ và doanh nghiệp đi vay nước ngoài càng dễ, càng rẻ. Tháng chín năm 2022 Việt Nam lên một bậc, nay lên thêm một bậc nữa. Bậc kế tiếp là hạng đầu tư.")),
 dict(k='cards', anh=TP, cap=('VÌ SAO ĐƯỢC NÂNG?', 'KINH TẾ TĂNG NHANH, NỢ KHÔNG NẶNG'), cols=CC, moc=True,
      cards=[('Khoảng 9%', 'Kinh tế 9 tháng đầu 2026', 'TĂNG TRƯỞNG'), ('74%', 'Vốn nước ngoài đăng ký', 'TĂNG TRONG 10 THÁNG'), ('Khoảng 30%', 'Nợ Chính phủ so với cả nền kinh tế', 'VỪA PHẢI')],
      say=("Vì sao được nâng? Theo báo CafeF, kinh tế chín tháng đầu năm nay tăng khoảng chín phần trăm. Vốn nước ngoài đăng ký đầu tư vào Việt Nam, mười tháng tăng bảy mươi tư phần trăm. "
           "Và nợ của Chính phủ chỉ khoảng ba mươi phần trăm quy mô nền kinh tế, mức Moody's đánh giá là vừa phải. Nói gọn: kinh tế tăng nhanh, nợ không nặng.")),
 dict(k='chat', cap=('"VẬY NHÀ MÌNH', 'ĐƯỢC GÌ HẢ ANH?"'), cols=CC, moc=True, chat=dict(ten='Vợ', tv='Đang hoạt động', gio='08:15', mau=X_, msgs=[
        ('Vợ', 'Vậy nhà mình được gì hả anh?'),
        ('me', 'Trước mắt chủ yếu là người vay tiền nước ngoài'),
        ('me', 'Tới nhà mình thì chậm và gián tiếp')]),
      say=("Anh Tuấn trả lời vợ: trước mắt, chuyện này chủ yếu liên quan tới những ai vay tiền nước ngoài, như Chính phủ, ngân hàng và các công ty lớn. "
           "Còn tới túi tiền từng nhà thì chậm và gián tiếp hơn nhiều.")),
 # ---------------- CHƯƠNG 2 ----------------
 dict(k='bignum', ch='Chương 2 – Thứ Hai sau tin tốt', anh=SGD, short=True, cap=('VN-INDEX GẦN NHƯ ĐỨNG YÊN', 'KHỐI NGOẠI BÁN RÒNG KHOẢNG 647 TỶ'), cols=CR, moc=True, value=647, fmt='{:,.0f}', unit=' tỷ', top='KHỐI NGOẠI BÁN RÒNG PHIÊN 30/11/2026', sub='VN-Index giảm 1,26 điểm, còn 1.652,64 (Thương Trường 30/11)', col=RED,
      say=("Rồi thứ Hai ba mươi tháng mười một đến. Theo báo Thương Trường, VN-Index, chỉ số chung của sàn chứng khoán, cuối buổi giảm hơn một điểm, tức là gần như đứng yên. "
           "Nhà đầu tư nước ngoài, thường gọi là khối ngoại, bán ra nhiều hơn mua vào khoảng sáu trăm bốn mươi bảy tỷ đồng. Mới một phiên, chưa nói lên điều gì dài hạn. Nhưng làn sóng mua mà nhóm Zalo chờ đã không đến.")),
 dict(k='chat', cap=('"TIN TỐT THẾ', 'SAO GIÁ KHÔNG LÊN?"'), cols=CR, moc=True, chat=dict(ten='Nhóm Chứng Khoán Văn Phòng', tv='12 thành viên', gio='15:10', mau=V_, msgs=[
        ('Anh Hưng', 'Tin tốt thế sao giá không lên?'),
        ('Chị Mai', 'Chắc tuần sau mới lên'),
        ('me', 'Điểm của đất nước đâu phải điểm cổ phiếu')]),
      say=("Chiều đó cả nhóm hỏi nhau: tin tốt thế sao giá không lên? Có người đoán chắc tuần sau mới lên. Anh Tuấn gõ một dòng: điểm tín dụng của đất nước đâu phải điểm của cổ phiếu. "
           "Hãng chấm điểm xem Chính phủ có trả được nợ hay không. Còn giá một cổ phiếu lên hay xuống, phụ thuộc vào lãi của từng công ty và chuyện mua bán mỗi ngày.")),
 dict(k='checklist', anh=TP, cap=("MOODY'S CHƯA YÊN TÂM", 'CHUYỆN TIỀN VAY TĂNG NHANH'), cols=CR, moc=True,
      items=[('Tiền ngân hàng cho vay tăng nhanh', RED), ('Cả hệ thống vay nhiều so với vốn', RED), ('Số liệu cần rõ ràng hơn', GOLD)],
      say=("Và đây là phần ít người đọc. Theo CafeF, Moody's chưa báo hiệu sẽ nâng tiếp, vì còn vài điều chưa yên tâm. Trong đó có tiền ngân hàng cho vay tăng nhanh. Và cả hệ thống vay nhiều so với vốn tự có, gọi là đòn bẩy cao. "
           "Theo báo Sputnik Việt Nam, Moody's nêu rủi ro: nếu tiền vay và đòn bẩy tăng nhanh làm ngân hàng yếu đi, điểm có thể bị hạ.")),
 dict(k='giay', cap=('2 HÃNG LỚN CÒN LẠI', 'VẪN CHƯA ĐỔI ĐIỂM'), cols=CC, moc=True, giay=dict(tieu_de='BA HÃNG CHẤM ĐIỂM LỚN', so='Theo CafeF 28/11, Sputnik Việt Nam 29/11/2026', dau='SO SÁNH', dieu=[
        ("Moody's: Ba1, dưới hạng đầu tư 1 bậc.", 'VỪA NÂNG'),
        ('S&P: BB+, dưới hạng đầu tư 1 bậc.', 'GIỮ NGUYÊN'),
        ('Fitch: BB+, dưới hạng đầu tư 1 bậc.', 'GIỮ NGUYÊN'),
        ('Mục tiêu: hạng đầu tư vào năm 2030.', 'CHÍNH PHỦ')]),
      say=("Hai hãng lớn còn lại, như trên màn hình, cũng xếp Việt Nam ngay dưới hạng đầu tư một bậc, và chưa đổi điểm. "
           "Theo báo Sputnik Việt Nam, Chính phủ đặt mục tiêu đạt hạng đầu tư vào năm 2030. Tức là con đường còn dài, không phải chuyện của tuần sau.")),
 # ---------------- CHƯƠNG 3 ----------------
 dict(k='call', ch='Chương 3 – Lần trước là tháng 9/2022', cap=('"2022 CŨNG NÂNG TÍN NHIỆM', 'ANH CÒN VAY THÊM ĐỂ MUA"'), cols=CR, moc=True, call=dict(ten='Anh Hưng', phu='Đồng nghiệp, mua cổ phiếu từ 2018', mau=V_, loi=[
        'Tháng 9/2022 Moody\'s cũng nâng hạng', 'Anh vay thêm để mua, rồi bị bán để thu nợ']),
      say=("Tối đó, anh Hưng, đồng nghiệp mua cổ phiếu đã lâu, gọi điện: chuyện này anh gặp rồi. "
           "Tháng chín năm 2022, Moody's cũng nâng điểm Việt Nam. Anh vay thêm tiền công ty chứng khoán để mua. Rồi giá giảm, công ty chứng khoán tự bán cổ phiếu của anh để thu nợ.")),
 dict(k='bars', anh=SGD, cap=('LẦN TRƯỚC: ĐÃ GIẢM TỪ THÁNG 4', 'TIN NÂNG HẠNG KHÔNG CHẶN ĐƯỢC'), cols=CR, moc=True, top='VN-INDEX NĂM 2022 (ĐIỂM ĐÓNG CỬA)',
      bars=[('Đỉnh 4/4/2022', 1524, GREEN, '1.524'), ('Ngày nâng 6/9', 1277.4, GOLD, '1.277,4'), ('Ngày 15/11/2022', 911.9, RED, '911,9')],
      say=("Đây là những con số của lần trước. Đầu tháng tư năm đó, VN-Index ở đỉnh hơn một nghìn năm trăm điểm. Đến đúng ngày nâng hạng, chỉ số đã giảm còn khoảng một nghìn hai trăm bảy mươi bảy điểm, theo báo VOH. "
           "Đến ngày mười lăm tháng mười một, chỉ số đóng cửa ở chín trăm mười một điểm.")),
 dict(k='bignum', anh=HN, cap=('ĐÀ GIẢM CÓ TỪ TRƯỚC', 'TIN TỐT KHÔNG GIỮ ĐƯỢC GIÁ'), cols=CR, moc=True, value=28.6, fmt='{:,.1f}', unit='%', top='VN-INDEX GIẢM THÊM, 6/9 ĐẾN 15/11/2022', sub='Từ 1.277,4 còn 911,9 điểm (em tự tính)', col=RED,
      say=("Em tự tính: từ ngày nâng hạng đến giữa tháng mười một, chỉ số mất thêm gần hai mươi chín phần trăm. "
           "Không phải tin nâng hạng làm giá giảm. Đà giảm đã có từ tháng tư, vì lãi suất và tiền vay. Tin tốt chỉ không đủ để chặn nó lại.")),
 dict(k='cards', anh=TP, cap=('LẦN TRƯỚC AI ĐAU NHẤT?', 'NGƯỜI ĐANG VAY ĐỂ MUA'), cols=CR, moc=True,
      cards=[('165.000 tỷ', 'Tiền vay mua cổ phiếu', 'CUỐI QUÝ 3/2022'), ('Hơn 40%', 'Mất từ đỉnh tháng 4', 'SAU 7 THÁNG'), ('911,9', 'Điểm đóng cửa thấp nhất', 'NGÀY 15/11/2022')],
      say=("Theo báo Người Quan Sát, năm đó lãi suất tăng. Tiền nhà đầu tư vay công ty chứng khoán để mua cổ phiếu, gọi là vay ký quỹ, khoảng một trăm sáu mươi lăm nghìn tỷ đồng. "
           "Khi giá giảm, người vay phải nộp thêm tiền, không nộp thì bị bán cổ phiếu để trả nợ. Càng nhiều tài khoản bị bán, giá càng rơi, lại kéo thêm người bị bán. Người đau nhất không phải người mua, mà là người vay để mua.")),
 dict(k='checklist', anh=TP, cap=('GIỐNG 2, KHÁC 2', 'SO VỚI THÁNG 9/2022'), cols=CC, moc=True,
      items=[('Giống: tin nâng hạng tốt thật', GREEN), ('Giống: chỉ số đã giảm trước tin', RED), ('Khác: chỉ còn 1 bậc là hạng đầu tư', GOLD), ('Khác: 46 ngân hàng giảm lãi tiền gửi', GOLD)],
      say=("So với lần trước, có hai điểm giống. Tin nâng hạng là tin tốt thật. Và chỉ số đã giảm trước khi có tin. Theo bản tin của một công ty chứng khoán, từ đầu tháng mười một tới hôm có tin, chỉ số đã giảm khoảng năm phần trăm. Nhưng mức độ khác xa: lần trước, trước ngày có tin, chỉ số đã mất hơn mười sáu phần trăm. "
           "Hai điểm khác. Lần này chỉ còn một bậc là hạng đầu tư. Và lần trước lãi suất đi lên, còn năm nay, theo Diễn đàn Doanh nghiệp, bốn mươi sáu ngân hàng đã giảm lãi tiền gửi. Lãi gửi giảm thì người gửi tiết kiệm dễ bị rủ rút tiền đi mua cổ phiếu, có khi kèm tiền vay. Đó là lúc cần nhớ chuyện của anh Hưng.")),
 # ---------------- CHƯƠNG 4 ----------------
 dict(k='bignum', ch='Chương 4 – Ai được lợi thật?', anh=BIT, cap=('KHI LÊN HẠNG ĐẦU TƯ', 'CHI PHÍ VAY CÓ THỂ GIẢM TỚI 1,5 ĐIỂM'), cols=CC, moc=True, value=1.5, fmt='{:,.1f}', unit=' điểm %', top='ƯỚC TÍNH: CHI PHÍ VAY GIẢM TỚI', sub='Khi đạt hạng đầu tư, chưa phải bây giờ (VinaCapital 29/1/2026)', col=GOLD,
      say=("Vậy cái lợi lớn nằm ở đâu? Theo báo cáo của VinaCapital đầu năm nay, các chuyên gia ước tính khi lên được hạng đầu tư, chi phí vay vốn có thể giảm tới một phẩy năm điểm phần trăm. Giả sử một khoản vay lãi sáu phần trăm, giảm tối đa thì còn bốn phẩy năm phần trăm. "
           "Đó là bậc kế tiếp, chưa phải bây giờ. Và đó là chi phí vay của Chính phủ và doanh nghiệp vay trên thị trường quốc tế.")),
 dict(k='checklist', anh=TP, cap=('NẾU LÊN HẠNG ĐẦU TƯ', 'AI THẤY TRƯỚC, AI THẤY SAU'), cols=CC, moc=True,
      items=[('Chính phủ: vay dài hạn rẻ hơn', GREEN), ('Ngân hàng, công ty lớn vay nước ngoài', GREEN), ('Quỹ hưu trí, bảo hiểm dễ rót vốn', GOLD), ('Người dân: chậm và gián tiếp', RED)],
      say=("Theo cách em hiểu, nếu lên được hạng đầu tư, Chính phủ thấy trước, vì vay dài hạn rẻ hơn. Rồi tới ngân hàng và công ty lớn vay nước ngoài. "
           "Theo báo VCCI, nhiều quỹ hưu trí, công ty bảo hiểm bị giới hạn khi mua tài sản dưới hạng đầu tư. Tới bậc đó, cửa mới mở rộng. Người dân như anh Tuấn thấy sau cùng.")),
 dict(k='chat', cap=('"VẬY KHOẢN VAY NHÀ MÌNH', 'CÓ GIẢM LÃI KHÔNG?"'), cols=CC, moc=True, chat=dict(ten='Vợ', tv='Đang hoạt động', gio='21:00', mau=X_, msgs=[
        ('Vợ', 'Vậy khoản vay mua nhà có giảm lãi không anh?'),
        ('me', 'Chưa đâu, lãi nhà mình theo ngân hàng trong nước'),
        ('me', 'Cái anh lo là khoản vay chứng khoán')]),
      say=("Vợ hỏi: thế khoản vay mua nhà có giảm lãi không? Anh Tuấn bảo chưa đâu, lãi đó theo ngân hàng trong nước. "
           "Cái anh lo là khoản vay để mua cổ phiếu của chính anh.")),
 # ---------------- CHƯƠNG 5 ----------------
 dict(k='giay', ch='Chương 5 – Tài khoản của anh Tuấn', short=True, cap=('VỐN 200 TRIỆU, VAY 100 TRIỆU', 'GIẢM 20% MẤT 60 TRIỆU'), cols=CR, moc=True, giay=dict(tieu_de='TÀI KHOẢN CỦA ANH TUẤN (EM GIẢ ĐỊNH)', so='Số tự tính, chưa tính lãi vay và phí', dau='GIẢ ĐỊNH', dieu=[
        ('Tiền của mình: 200 triệu.', 'VỐN'),
        ('Vay công ty chứng khoán: 100 triệu.', 'VAY'),
        ('Tổng cổ phiếu đang giữ: 300 triệu.', 'TỔNG'),
        ('Nếu cổ phiếu giảm 20%: mất 60 triệu.', 'MẤT 30% VỐN')]),
      say=("Em giả định tài khoản của anh Tuấn: hai trăm triệu tiền của mình, vay thêm một trăm triệu, tổng cổ phiếu đang giữ là ba trăm triệu. "
           "Nếu cổ phiếu giảm hai mươi phần trăm, tài khoản mất sáu mươi triệu. Sáu mươi triệu trên hai trăm triệu tiền của mình, tức là mất ba mươi phần trăm vốn, dù cổ phiếu chỉ giảm hai mươi.")),
 dict(k='cards', anh=NHA, cap=('CÙNG GIẢM 20%', 'MẤT 20%, 25% HAY 30% VỐN?'), cols=CC, moc=True,
      cards=[('30%', 'Giữ nguyên khoản vay 100 triệu', 'MẤT NHIỀU NHẤT'), ('25%', 'Bán bớt, trả 50 triệu vay', 'NHẸ HƠN'), ('20%', 'Không vay đồng nào', 'BẰNG ĐÚNG MỨC GIẢM')],
      say=("Ba con đường cho cùng một lần giảm hai mươi phần trăm. Một, giữ nguyên khoản vay: mất ba mươi phần trăm vốn. Hai, bán năm mươi triệu cổ phiếu để trả nửa khoản vay. Còn hai trăm năm mươi triệu cổ phiếu, giảm hai mươi phần trăm là mất năm mươi triệu, bằng hai mươi lăm phần trăm vốn. "
           "Ba, không vay đồng nào: mất đúng hai mươi phần trăm, và không có khoản nợ nào phải lo. Đây chỉ là phép tính minh họa, chưa tính lãi vay và phí, không ai biết trước cổ phiếu sẽ lên hay xuống.")),
 dict(k='chat', cap=('"ANH TRẢ HẾT KHOẢN VAY', 'RỒI MỚI TÍNH TIẾP"'), cols=CC, moc=True, chat=dict(ten='Vợ', tv='Đang hoạt động', gio='22:10', mau=X_, msgs=[
        ('me', 'Anh trả hết khoản vay chứng khoán trước'),
        ('me', 'Không mua thêm chỉ vì một tin'),
        ('Vợ', 'Vậy em ngủ ngon hơn')]),
      say=("Mười giờ tối, anh Tuấn chốt: bán bớt để trả hết khoản vay chứng khoán, không mua thêm chỉ vì một tin tốt. Vợ nhắn: vậy em ngủ ngon hơn. "
           "Đó là lựa chọn của anh Tuấn, không phải lời khuyên chung cho mọi người.")),
 # ---------------- CHƯƠNG 6 ----------------
 dict(k='checklist', ch='Chương 6 – Phép thử tiền vay', anh=HN, cap=('PHÉP THỬ', 'CỔ PHIẾU GIẢM 20%, MẤT BAO NHIÊU VỐN?'), cols=CC, moc=True,
      items=[('Dưới 20%: còn để riêng tiền mặt', GREEN), ('Đúng 20%: không vay', GREEN), ('20 đến 30%: có vay, cần theo dõi', GOLD), ('Trên 30%: vay nhiều so với vốn', RED)],
      say=("Em gợi ý một phép thử tự soi. Nếu cổ phiếu anh chị đang giữ giảm hai mươi phần trăm, anh chị mất bao nhiêu phần trăm tiền của chính mình? "
           "Dưới hai mươi phần trăm, nghĩa là anh chị vẫn để riêng ít tiền ngoài cổ phiếu. Đúng hai mươi, anh chị không vay. Từ hai mươi đến ba mươi, có vay, cần theo dõi. Trên ba mươi, anh chị đang vay nhiều so với vốn. Đó cũng là điều Moody's lo, ở tầm cả hệ thống. "
           "Còn nếu anh chị chưa từng mua cổ phiếu, chỉ cần nhớ một điều: đừng bắt đầu bằng tiền vay. Đây là mốc tự soi cho riêng mỗi nhà.")),
 dict(k='checklist', anh=TP, cap=('3 ĐIỀU THEO DÕI', 'CHUNGKHOANHUYNGUYEN.COM'), cols=CC, moc=True,
      items=[('Hai hãng còn lại có nâng theo?', GOLD), ('Tiền ngân hàng cho vay cuối năm?', RED), ('Khối ngoại có quay lại mua?', GOLD)],
      say=("Ba điều đáng theo dõi tới Tết. Hai hãng còn lại có nâng điểm theo không. Tiền ngân hàng cho vay cuối năm tăng bao nhiêu. Và khối ngoại có quay lại mua nhiều hơn bán không. "
           "Muốn hiểu vay ký quỹ hoạt động thế nào, anh chị có thể đọc bài miễn phí trên chứng khoán Huy Nguyễn chấm com.")),
 # ---------------- KẾT ----------------
 dict(k='chat', ch='Kết – Tin nhắn cuối ngày', cap=('"ĐIỂM CỦA ĐẤT NƯỚC TĂNG', 'ĐIỂM NHÀ MÌNH DO MÌNH CHẤM"'), cols=CC, moc=True, chat=dict(ten='Anh Hưng', tv='Đang hoạt động', gio='22:40', mau=V_, msgs=[
        ('Anh Hưng', 'Lần trước anh thua vì tiền vay, không vì tin nâng hạng'),
        ('me', 'Điểm của đất nước tăng là tin vui'),
        ('me', 'Còn điểm nhà mình thì mình tự chấm')]),
      say=("Gần mười một giờ đêm, anh Hưng nhắn: lần trước anh thua không phải vì tin nâng hạng, mà vì tiền vay. "
           "Anh Tuấn gõ lại: điểm của đất nước tăng là tin vui thật. Còn điểm của nhà mình thì mình tự chấm.")),
 dict(k='end', cap=('CỔ PHIẾU GIẢM 20%', 'ANH CHỊ MẤT BAO NHIÊU % VỐN?'), cols=CC,
      say=("Còn anh chị, nếu cổ phiếu trong tài khoản giảm hai mươi phần trăm, anh chị mất bao nhiêu phần trăm tiền của chính mình?")),
]
import ql_post; S = ql_post.tach(S, max_tu=50, anh_mac_dinh='Ho Chi Minh City skyline night')
for c in S: c['say'] = lib.doc(c['say'])
TIEU = "Moody's Nâng Hạng Tín Nhiệm Việt Nam: Nhà Mình Được Gì?"
MT = ("NÓNG: Ngày 27/11/2026, Moody's nâng xếp hạng tín nhiệm quốc gia Việt Nam từ Ba2 lên Ba1 (triển vọng ổn định), chỉ còn cách hạng đầu tư 1 bậc. "
      "Xếp hạng tín nhiệm là gì, phiên thứ Hai sau đó thị trường ra sao, lần trước tháng 9/2022 vì sao tin tốt không giữ được giá, Moody's còn lo điều gì, ai được lợi khi lên hạng đầu tư – và phép thử tiền vay cho tài khoản của anh chị.\n\n"
      "Nguồn số liệu:\n"
      "• CafeF 28/11/2026 (dẫn Bộ Tài chính), Báo Quốc tế 29/11/2026 (TTXVN), Sputnik Việt Nam 29/11/2026: Moody's nâng Việt Nam từ Ba2 lên Ba1 ngày 27/11/2026, triển vọng ổn định, cách hạng đầu tư 1 bậc; GDP 9 tháng 2026 tăng khoảng 9%; FDI đăng ký 10 tháng tăng 74%; nợ Chính phủ khoảng 30% GDP (Moody's đánh giá vừa phải); giữ triển vọng ổn định vì tín dụng tăng nhanh, đòn bẩy hệ thống tài chính, minh bạch số liệu, chất lượng pháp luật, chính sách tiền tệ; S&P và Fitch BB+ (cách hạng đầu tư 1 bậc); mục tiêu hạng đầu tư năm 2030 (Sputnik dẫn QĐ 1919/QĐ-TTg); Moody's nêu rủi ro hạ hạng nếu tín dụng và đòn bẩy tăng nhanh làm yếu ngân hàng (Sputnik)\n"
      "• HDBS bản tin 30/11/2026: đến phiên 27/11/2026 VN-Index giảm 87,72 điểm (5,04%) so với đầu tháng 11\n"
      "• SGGP 6/9/2022, Thị trường Tài chính Tiền tệ 7/9/2022: Moody's nâng Việt Nam từ Ba3 lên Ba2 ngày 6/9/2022\n"
      "• VOH 6/9/2022: VN-Index kết phiên 6/9/2022 ở 1.277,4 điểm; Thị trường Tài chính Tiền tệ 15/11/2022: VN-Index đóng cửa 15/11/2022 ở 911,9 điểm (thấp nhất năm theo giá đóng cửa)\n"
      "• Người Quan Sát 16/11/2022: đỉnh 1.524 điểm (4/4/2022), mất hơn 40% sau 7 tháng; dư nợ margin cuối quý 3/2022 khoảng 165.000 tỷ; call margin, giải chấp, lãi suất tăng\n"
      "• Thương Trường 30/11/2026: VN-Index 30/11/2026 giảm 1,26 điểm còn 1.652,64; khối ngoại bán ròng khoảng 647 tỷ\n"
      "• VinaCapital Insights 29/1/2026: ước tính nâng lên hạng đầu tư có thể giúp giảm chi phí vay vốn tới 150 điểm cơ bản (1,5 điểm phần trăm); VCCI 30/10/2026: nhiều quỹ hưu trí, bảo hiểm giới hạn tài sản dưới hạng đầu tư\n"
      "• Diễn đàn Doanh nghiệp (qua Vninfor 30/11/2026): đến đầu 11/2026, 46 ngân hàng thương mại đã giảm lãi huy động\n"
      "• Tự tính: (1.277,4 − 911,9) / 1.277,4 ≈ 28,6%. Giả định tài khoản 200 triệu vốn + 100 triệu vay: cổ phiếu giảm 20% mất 60 triệu = 30% vốn; trả 50 triệu vay (giữ 250 triệu cổ phiếu) mất 50 triệu = 25%; không vay mất 40 triệu = 20% (chưa tính lãi vay, phí); (1.524 − 1.277,4)/1.524 ≈ 16,2% (đã giảm trước ngày nâng hạng)\n\n"
      "Margin – con dao hai lưỡi: https://chungkhoanhuynguyen.com/hoc/margin-con-dao-hai-luoi-giam-30-mat-60-von-khi-nao-bi-call.html\n"
      "Cần trao đổi riêng về kế hoạch tài chính: Zalo 0365.188.286\n\n"
      "Nhân vật anh Tuấn, vợ anh, anh Hưng là hư cấu; số liệu là thật theo nguồn trên.")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Tin nóng trong ngày', ngay='2026-12-01', gio_goi_y='19:30', gio='19:30', nhac='lofi',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=["Moody's nâng hạng Việt Nam", 'xếp hạng tín nhiệm', 'Moody\'s Ba1', 'hạng đầu tư', 'khối ngoại bán ròng', 'VN-Index hôm nay', 'chứng khoán 2022', 'margin', 'đòn bẩy', 'tin nóng tài chính'],
    bia_hook=["MOODY'S NÂNG", 'CÒN 1 BẬC'], badge='NHÀ MÌNH ĐƯỢC GÌ???',
    bia_anh='Ho Chi Minh City skyline night||Ho Chi Minh City skyline night',
    bia_hook_b=['2022 NÂNG HẠNG', 'VẪN MẤT 29%'], badge_b='NGƯỜI VAY ĐAU NHẤT',
    bia_hook_c=['VỐN 200 TRIỆU', 'MẤT 60 TRIỆU'], badge_c='CỔ PHIẾU CHỈ GIẢM 20%',
    reel_hook="MOODY'S NÂNG HẠNG VIỆT NAM|NHÀ MÌNH ĐƯỢC GÌ???",
    fb_post=("Việt Nam vừa được Moody's nâng hạng tín nhiệm 🇻🇳\n\n👉 Ba2 lên Ba1, chỉ còn 1 bậc là hạng đầu tư\n👉 Thứ Hai sau đó khối ngoại vẫn bán ròng khoảng 647 tỷ\n"
             "👉 Lần trước 9/2022: tin tốt không chặn được đà giảm, người vay đau nhất\n\nCổ phiếu giảm 20%, anh chị mất bao nhiêu % vốn?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – NÓNG 01/12: Moody's nâng Việt Nam lên Ba1; khối ngoại vẫn bán; lần trước 9/2022; đòn bẩy (NV1B 01/12/2026).\n"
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
assert len(TIEU) <= 60, 'TIEU > 60'
m = META[KEY]
for k in ('badge', 'badge_b', 'badge_c'): print(k, len(m[k]), m[k])
for k in ('bia_hook', 'bia_hook_b', 'bia_hook_c'): print(k, [len(x) for x in m[k]])
sys.path.insert(0, CW + '/_video'); import kiem_loi
for q in kiem_loi.kiem([{"loi": c['say']} for c in S], None, True):
    if 'câu cụt' not in q: print(q)
