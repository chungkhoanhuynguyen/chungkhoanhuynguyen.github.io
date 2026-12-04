# -*- coding: utf-8 -*-
# NV1B 04/12/2026 – VIDEO NÓNG kênh chính: cổ phiếu Vinhomes (VHM) giảm sàn −6,78% phiên 3/12/2026 giữa tin "giãn tiến độ hàng loạt dự án vì thiếu tiền";
#   lãnh đạo tài chính Vinhomes bác: chỉ điều chỉnh tiến độ hạng mục CHƯA BÁN, hàng đã bán giữ tiến độ cam kết, "bán đến đâu xây đến đó".
#   Cú lật: tiền không cạn (gần 44.711 tỷ tiền + tiền gửi) nhưng nợ vay 240.622 tỷ gấp hơn 12 lần cuối 2021 – tiền đổ vào dự án mới nhiều hơn tiền làm ra;
#   cú lật 2: hơn 127.000 tỷ là tiền người mua trả trước khi có nhà → người mua nhà hình thành trong tương lai được luật che chắn ra sao (5% / 30% / 70% / 95%, bảo lãnh ngân hàng).
# Không trùng 7 ngày: NONG0112A Moody's, NONG3011A lãi tiết kiệm, NONG2711A HPG; CH0512CK (margin, phiên 26/11) khác góc; chưa lô nào nói Vinhomes/nhà hình thành trong tương lai.
# Nguồn:
#  - WiData ai_news 3/12/2026 (id 41781, 41783): VN-Index 3/12 giảm 20,00 điểm (−1,20%) còn 1.649,74; VHM kéo giảm 6,69 điểm; khối ngoại bán ròng 976 tỷ, riêng VHM 385 tỷ.
#  - WiData eod_adjust VHM (giá đã điều chỉnh): 2/12 59.000 → 3/12 55.000; 7/1/2026 71.980; 9/3/2026 42.570; 8/5/2026 78.970 (cao nhất năm).
#  - Tuổi Trẻ qua Stockbiz 3/12/2026: VHM giảm sàn (−6,78%) phiên 3/12 cùng lúc xuất hiện thông tin giãn tiến độ; Giám đốc tài chính – đầu tư Vinhomes nói đây là "cách hiểu hoàn toàn sai".
#  - Diễn đàn Doanh nghiệp qua Stockbiz 3/12/2026, Vietnambiz 3/12/2026: rà soát, điều chỉnh tiến độ các hạng mục chưa bán; sản phẩm đã bán giữ tiến độ cam kết; "bán đến đâu xây đến đó";
#    250.000 công nhân trong hệ sinh thái xây dựng; VinCons 160.000, mục tiêu 200.000 quý I/2027.
#  - MarketTimes 4/12/2026 ("Vinhomes thực sự đang có bao nhiêu tiền?", BCTC hợp nhất quý III/2026): tiền và tương đương tiền 39.530 tỷ (−19% đầu năm); cộng tiền gửi có kỳ hạn ≈ 44.711 tỷ;
#    dòng tiền kinh doanh 9 tháng +181.070 tỷ; đầu tư −259.781 tỷ (góp vốn đơn vị khác 272.493 tỷ); vay 142.693, trả gốc 48.368; lưu chuyển thuần −9.555 tỷ;
#    nợ vay + thuê tài chính 240.622 tỷ (+64% đầu năm, khoảng 12 lần cuối 2021 gần 20.000 tỷ); nhận góp vốn, đặt cọc 54.201 → 315.018 tỷ (gần 6 lần); người mua trả tiền trước hơn 127.000 tỷ;
#    doanh số 9 tháng 219.600 tỷ (+35%); đã bán chưa bàn giao 185.600 tỷ (≈1,7 lần bình quân 2021–2025); lãi sau thuế 9 tháng 75.059 tỷ (+390%).
#  - CafeF 21/11/2026 (Luật Kinh doanh bất động sản sửa đổi vừa thông qua): đặt cọc ≤5% giá bán; lần đầu ≤30% gồm cọc; trước bàn giao ≤70%.
#  - 24hmoney 5/9/2026 (Luật KDBĐS 2023 Điều 25): chưa có giấy chứng nhận thì không thu quá 95%. Luật KDBĐS 2023 Điều 26 (thuvienphapluat): bán nhà ở hình thành trong tương lai phải có ngân hàng bảo lãnh.
# SỐ TỰ TÍNH: (59.000 − 55.000)/59.000 = 6,78%; (78.970 − 55.000)/78.970 ≈ 30,4%; (71.980 − 42.570)/71.980 ≈ 40,9%; 240.622/20.000 ≈ 12; +390% = gấp 4,9 lần.
#   Giả định chị Hạnh: căn 3 tỷ; cọc 5% = 150 triệu; lần đầu 30% = 900 triệu; trần trước nhận nhà 70% = 2,1 tỷ; giữ lại 5% đến khi có sổ = 150 triệu.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
from lib import GOLD, RED, GREEN, BLUE, WHITE
CW = os.environ.get('CW', '/tmp/cw')
LO = CW + '/_video/queue/20261204_0830_nong'
KEY = 'NONG0412A'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
TP = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline night'
HN = 'ov:Hanoi skyline night||Hanoi skyline night'
SGD = 'ov:Ho Chi Minh City Stock Exchange||Ho Chi Minh City Stock Exchange'
BIT = 'ov:Bitexco Financial Tower||Bitexco Financial Tower'
NHA = 'ov:Hanoi apartment buildings||Hanoi apartment buildings'
S = [
 # ---------------- MỞ ĐẦU ----------------
 dict(k='noti', ch='Mở đầu', cap=('CỔ PHIẾU VINHOMES GIẢM SÀN', 'NGƯỜI MUA NHÀ CÓ PHẢI LO???'), cols=CR, noti=dict(gio='21:40', ngay='Thứ Năm 3/12', items=[
        ('Tin tức', 'Chứng khoán', 'Cổ phiếu Vinhomes giảm sàn, công ty bác tin giãn tiến độ vì thiếu tiền', R_),
        ('Zalo', 'Nhóm cư dân tương lai', 'Nghe nói chủ đầu tư lớn cũng thiếu tiền, dự án mình có sao không?', V_),
        ('Tùng', 'Tin nhắn', 'Chị ơi, cổ phiếu em mất gần 7% chỉ trong một buổi', X_)]),
      say=("Anh chị đang trả góp một căn hộ chưa xây xong, hay đang giữ vài cổ phiếu bất động sản? Nếu có, tin này chạm thẳng vào túi tiền nhà mình. "
           "Chiều thứ Năm, mùng ba tháng mười hai, cuối buổi giao dịch, cổ phiếu Vinhomes vừa giảm gần bảy phần trăm, đúng lúc lan ra tin đồn công ty giãn tiến độ hàng loạt dự án vì thiếu tiền. "
           "Tối đó, chị Hạnh, giáo viên ở Hà Nội, đang trả góp một căn hộ ở một dự án khác, đọc tin mà mất ngủ. Chị tự hỏi: công ty lớn còn bị đồn thiếu tiền, chủ đầu tư nhà mình thì sao?")),
 dict(k='bignum', anh=SGD, cap=('GIẢM HẾT MỨC CHO PHÉP', 'TRONG MỘT BUỔI'), cols=CR, value=6.78, fmt='{:,.2f}', unit='%', top='VHM GIẢM SÀN PHIÊN 3/12/2026', sub='Còn 55.000 đồng/cổ phiếu (Tuổi Trẻ 3/12/2026)', col=RED,
      say=("Giảm sàn nghĩa là giảm hết mức tối đa sàn chứng khoán cho phép trong một buổi. Theo báo Tuổi Trẻ, mã VHM, tức cổ phiếu của Vinhomes, giảm đúng mức đó. "
           "Hôm ấy, mã này kéo VN-Index, chỉ số chung của cả sàn, đi xuống nhiều nhất. Nhưng chính công ty lại nói một câu khác hẳn tin đồn.")),
 # ---------------- CHƯƠNG 1 ----------------
 dict(k='giay', ch='Chương 1 – Tin đồn và lời đáp', cap=('TIN ĐỒN: THIẾU TIỀN', 'CÔNG TY: HIỂU SAI RỒI'), cols=CC, moc=True, giay=dict(tieu_de='TIN ĐỒN VÀ CÂU TRẢ LỜI', so='Theo Tuổi Trẻ, Diễn đàn Doanh nghiệp 3/12/2026', dau='ĐÃ ĐỌC', dieu=[
        ('Tin đồn: giãn tiến độ vì thiếu tiền.', 'TIN ĐỒN'),
        ('Công ty: chỉnh tiến độ phần chưa bán.', 'TRẢ LỜI'),
        ('Căn đã bán: giữ tiến độ cam kết.', 'CAM KẾT'),
        ('Nguyên tắc: bán đến đâu xây đến đó.', 'CÁCH LÀM')]),
      say=("Theo báo Tuổi Trẻ và Diễn đàn Doanh nghiệp, Giám đốc tài chính và đầu tư của Vinhomes nói cách hiểu thiếu tiền là hoàn toàn sai. "
           "Công ty chỉ rà soát, điều chỉnh tiến độ những hạng mục chưa bán, để tránh lãng phí. Những căn đã bán vẫn giữ tiến độ đã cam kết với khách hàng. Nguyên tắc ông nêu là: bán đến đâu, xây đến đó.")),
 dict(k='chat', cap=('"BÁN ĐẾN ĐÂU XÂY ĐẾN ĐÓ', 'LÀ SAO ANH?"'), cols=CC, moc=True, chat=dict(ten='Chồng', tv='Đang hoạt động', gio='22:05', mau=X_, msgs=[
        ('me', 'Bán đến đâu xây đến đó là sao anh?'),
        ('Chồng', 'Chỗ nào chưa có người mua thì chưa vội xây'),
        ('Chồng', 'Đỡ bỏ tiền ra trước cho phần chưa bán')]),
      say=("Chị Hạnh hỏi chồng: bán đến đâu xây đến đó là sao? Anh Quân giải thích: chỗ nào chưa có người mua thì chưa vội xây. "
           "Xây trước một tòa nhà chưa ai mua giống như mua sẵn hàng trăm thùng hàng khi chưa có khách. Tiền nằm chết ở đó, mà có khi là tiền vay.")),
 # ---------------- CHƯƠNG 2 ----------------
 dict(k='bignum', ch='Chương 2 – Thiếu tiền thật không?', anh=BIT, cap=('TIỀN MẶT VÀ TIỀN GỬI', 'GẦN 45.000 TỶ'), cols=CC, moc=True, value=44711, fmt='{:,.0f}', unit=' tỷ', top='TIỀN VÀ TIỀN GỬI NGÂN HÀNG, 30/9/2026', sub='Báo cáo tài chính quý 3 (MarketTimes 4/12/2026)', col=GOLD,
      say=("Vậy có thiếu tiền thật không? Báo cáo tài chính là bản công ty công bố mỗi quý về tài sản, nợ, lãi lỗ và dòng tiền. "
           "Theo báo MarketTimes, đọc bản quý ba, cuối tháng chín Vinhomes có gần bốn mươi lăm nghìn tỷ đồng tiền mặt và tiền gửi ngân hàng. Con số đó không giống một công ty cạn tiền.")),
 dict(k='cards', anh=TP, cap=('LÀM ĂN VẪN LỚN', 'LÃI 9 THÁNG GẤP 4,9 LẦN'), cols=CC, moc=True,
      cards=[('75.059 tỷ', 'Lãi sau thuế 9 tháng', 'GẤP 4,9 LẦN CÙNG KỲ'), ('219.600 tỷ', 'Doanh số bán hàng 9 tháng', 'TĂNG 35%'), ('181.070 tỷ', 'Dòng tiền kinh doanh', 'TRONG 9 THÁNG')],
      say=("Chín tháng đầu năm, tiền lãi sau khi nộp thuế hơn bảy mươi lăm nghìn tỷ đồng, gấp gần năm lần chín tháng năm ngoái. Doanh số bán hàng tăng ba mươi lăm phần trăm, tiền thu về từ kinh doanh cũng dồi dào. "
           "Nói gọn: việc bán nhà vẫn chạy. Vậy vì sao tin thiếu tiền lại làm nhiều người tin đến thế?")),
 dict(k='bignum', anh=HN, short=True, cap=('NỢ VAY GẤP KHOẢNG 12 LẦN', 'SO VỚI CUỐI NĂM 2021'), cols=CR, moc=True, value=240622, fmt='{:,.0f}', unit=' tỷ', top='NỢ VAY CỦA VINHOMES, 30/9/2026', sub='Cuối 2021 gần 20.000 tỷ (MarketTimes 4/12/2026)', col=RED,
      say=("Đây là điều khiến tin đồn dễ được tin. Cùng bản báo cáo, công ty đang nợ vay hơn hai trăm bốn mươi nghìn tỷ đồng, khoảng mười hai lần so với cuối năm 2021. "
           "Doanh nghiệp lớn vay để làm dự án là chuyện thường. Điều đáng để ý là nợ tăng rất nhanh, riêng từ đầu năm đã thêm sáu mươi tư phần trăm.")),
 dict(k='giay', cap=('TIỀN LÀM RA NHIỀU', 'TIỀN BỎ RA CÒN NHIỀU HƠN'), cols=CC, moc=True, giay=dict(tieu_de='TIỀN ĐI ĐÂU TRONG 9 THÁNG', so='Một số dòng chính, theo MarketTimes 4/12/2026', dau='ĐÃ ĐỌC', dieu=[
        ('Dòng tiền kinh doanh: 181.070 tỷ.', 'VÀO'),
        ('Góp vốn vào đơn vị khác: 272.493 tỷ.', 'RA'),
        ('Vay thêm 142.693 tỷ, trả 48.368 tỷ.', 'VAY'),
        ('Cả 9 tháng, tiền giảm 9.555 tỷ.', 'CÒN LẠI')]),
      say=("Tiền đi đâu? Theo MarketTimes, chín tháng qua tiền thu từ kinh doanh rất lớn. Nhưng tiền góp vốn vào các đơn vị khác còn lớn hơn, khoảng hai trăm bảy mươi hai nghìn tỷ, trong lúc nhiều khu đô thị lớn đang làm cùng một lúc. "
           "Phần thiếu được bù chủ yếu bằng tiền vay. Khi đó, chậm lại phần chưa bán là cách bớt tiền phải bỏ ra.")),
 dict(k='chat', cap=('"VẬY LÀ THIẾU TIỀN', 'HAY KHÔNG HẢ CHỊ?"'), cols=CC, moc=True, chat=dict(ten='Tùng', tv='Đang hoạt động', gio='22:30', mau=V_, msgs=[
        ('Tùng', 'Vậy là thiếu tiền hay không hả chị?'),
        ('me', 'Không cạn, nhưng đang tiêu rất mạnh'),
        ('me', 'Câu đúng hơn là: đang vay nhiều để làm nhiều')]),
      say=("Tùng, em trai chị Hạnh, nhắn hỏi: rốt cuộc thiếu tiền hay không? Chị trả lời: theo những con số trên báo, tiền không cạn, nhưng đang chi rất mạnh. "
           "Chính bài báo nhận xét, xây theo tiến độ bán giúp công ty giảm nhu cầu huy động thêm vốn.")),
 dict(k='cards', anh=NHA, cap=('TIỀN NHẬN TRƯỚC', 'VÀ NHÀ ĐANG CHỜ GIAO'), cols=CR, moc=True,
      cards=[('315.018 tỷ', 'Đối tác góp vốn, đặt cọc', 'GẤP GẦN 6 LẦN ĐẦU NĂM'), ('127.000 tỷ', 'Người mua trả tiền trước', 'GHI TRÊN SỔ SÁCH'), ('185.600 tỷ', 'Nhà đã bán, chưa giao', 'GẤP 1,7 LẦN BÌNH QUÂN 5 NĂM')],
      say=("Bảng cân đối còn có tiền đối tác góp vốn, đặt cọc theo thỏa thuận, tăng gần sáu lần từ đầu năm. Nhưng chi tiết chạm tới mọi người mua nhà chưa xây xong, kể cả chị Hạnh, là dòng này. "
           "Trên sổ sách, công ty ghi nhận hơn một trăm hai mươi bảy nghìn tỷ đồng người mua trả trước khi nhận nhà. Còn tổng giá trị nhà đã bán mà chưa giao là hơn một trăm tám mươi lăm nghìn tỷ, cao hơn hẳn mức thường thấy những năm trước. "
           "Đó là những lời hứa đang chờ được giao. Và không riêng công ty này: ai mua nhà chưa xây xong, đều trả tiền trước như vậy.")),
 # ---------------- CHƯƠNG 3 ----------------
 dict(k='giay', ch='Chương 3 – Người mua nhà được che chắn gì?', short=True, cap=('NHÀ CHƯA XÂY XONG', 'LUẬT CHO THU TỐI ĐA BAO NHIÊU?'), cols=CC, moc=True, giay=dict(tieu_de='MUA NHÀ CHƯA XÂY XONG: TRẦN THU TIỀN', so='Luật KDBĐS 2023 và bản sửa đổi (CafeF 21/11/2026)', dau='LUẬT', dieu=[
        ('Tiền đặt cọc: tối đa 5% giá bán.', 'CỌC'),
        ('Lần đầu: tối đa 30%, gồm cả cọc.', 'LẦN ĐẦU'),
        ('Trước khi nhận nhà: tối đa 70%.', 'TRẦN'),
        ('Chưa có sổ: tối đa 95% (luật 2023).', 'GIỮ LẠI')]),
      say=("Vậy người mua như chị Hạnh được che chắn gì? Luật đặt mức trần, tức mức tối đa chủ đầu tư được thu ở từng bước. Theo Luật Kinh doanh bất động sản năm 2023 đang áp dụng, khi dự án đã đủ điều kiện bán, tiền đặt cọc tối đa năm phần trăm giá bán. "
           "Lần đóng đầu tiên tối đa ba mươi phần trăm, tính cả tiền cọc. Trước khi nhận nhà, tối đa bảy mươi phần trăm, nếu chủ đầu tư có vốn nước ngoài thì năm mươi phần trăm. Chưa có sổ thì không thu quá chín mươi lăm phần trăm. "
           "Theo báo CafeF, bản luật sửa đổi Quốc hội vừa thông qua vẫn giữ ba mức: năm phần trăm, ba mươi phần trăm và bảy mươi phần trăm.")),
 dict(k='checklist', anh=NHA, cap=('LƯỚI AN TOÀN THỨ HAI', 'THƯ BẢO LÃNH CỦA NGÂN HÀNG'), cols=CC, moc=True,
      items=[('Có thư bảo lãnh ngân hàng chưa?', GOLD), ('Đã đóng bao nhiêu % hợp đồng?', GOLD), ('Ngày giao nhà trong hợp đồng?', GOLD), ('Chậm giao thì bồi thường ra sao?', RED)],
      say=("Lưới an toàn thứ hai là thư bảo lãnh. Theo luật hiện hành, chủ đầu tư bán nhà ở chưa xây xong phải có ngân hàng đứng ra bảo lãnh. "
           "Hiểu đơn giản: nếu chủ đầu tư không giao nhà đúng hẹn đã cam kết, người mua có quyền yêu cầu ngân hàng hoàn lại khoản đã đóng, trong phạm vi bảo lãnh. Bốn câu trên màn hình là bốn điều nên hỏi, bắt đầu bằng thư bảo lãnh.")),
 dict(k='giay', cap=('CĂN 3 TỶ, ĐÃ ĐÓNG 900 TRIỆU', 'TRƯỚC KHI NHẬN NHÀ TỐI ĐA 2,1 TỶ'), cols=CC, moc=True, giay=dict(tieu_de='HỢP ĐỒNG CỦA CHỊ HẠNH (GIẢ ĐỊNH)', so='Số tự tính theo các mức trong luật', dau='GIẢ ĐỊNH', dieu=[
        ('Giá căn hộ: 3 tỷ đồng.', 'GIÁ'),
        ('Đã đóng lần đầu 30%: 900 triệu.', 'ĐÃ ĐÓNG'),
        ('Tối đa trước khi nhận nhà: 2,1 tỷ.', '70%'),
        ('Giữ lại tới khi có sổ: 150 triệu.', '5%')]),
      say=("Em giả định hợp đồng của chị Hạnh: căn hộ ba tỷ đồng, chủ đầu tư trong nước, chị đã đóng lần đầu ba mươi phần trăm, tức là chín trăm triệu. "
           "Trước khi nhận nhà, chủ đầu tư chỉ được thu tối đa hai tỷ một trăm triệu. Nhận nhà xong chị đóng tiếp, nhưng một trăm năm mươi triệu cuối cùng, chị giữ lại cho tới khi cầm sổ trong tay.")),
 dict(k='chat', cap=('"CĂN CỦA CHỊ', 'CÓ THƯ BẢO LÃNH CHƯA EM?"'), cols=CC, moc=True, chat=dict(ten='Phòng bán hàng dự án', tv='Đang hoạt động', gio='08:30', mau=G_, msgs=[
        ('me', 'Căn của chị có thư bảo lãnh của ngân hàng chưa em?'),
        ('Phòng bán hàng dự án', 'Dạ có ạ, em gửi chị bản chụp'),
        ('me', 'Cảm ơn em, chị lưu cùng hợp đồng')]),
      say=("Sáng hôm sau, chị Hạnh nhắn phòng bán hàng của dự án: căn của chị đã có thư bảo lãnh của ngân hàng chưa? Bên kia gửi bản chụp. "
           "Chị lưu cùng hợp đồng. Chỉ một tin nhắn, nhưng đó là thứ đứng giữa chín trăm triệu của chị và một tin đồn.")),
 # ---------------- CHƯƠNG 4 ----------------
 dict(k='call', ch='Chương 4 – Lần trước, ngay đầu năm nay', cap=('"ĐẦU NĂM NAY EM ĐÃ HOẢNG', 'MỘT LẦN RỒI CHỊ Ạ"'), cols=CR, moc=True, call=dict(ten='Tùng', phu='Em trai, mua cổ phiếu từ 2024', mau=V_, loi=[
        'Tháng 1 đến tháng 3 mã này mất khoảng 40%', 'Em bán lúc sợ nhất, rồi lại mua vào']),
      say=("Trưa đó Tùng gọi điện. Cậu kể: đầu năm nay cậu đã hoảng một lần rồi. Từ đầu tháng một tới đầu tháng ba, mã này mất khoảng bốn mươi phần trăm. "
           "Cậu bán lúc sợ nhất, mấy tháng sau lại mua vào. Bán hay mua, lần nào cậu cũng quyết theo tin trên nhóm, chứ không theo kế hoạch của mình.")),
 dict(k='bars', anh=SGD, cap=('MỘT MÃ, BA MỐC GIÁ', 'TRONG CÙNG MỘT NĂM'), cols=CC, moc=True, top='GIÁ VHM NĂM 2026 (ĐỒNG/CỔ PHIẾU, ĐÃ ĐIỀU CHỈNH)',
      bars=[('Ngày 9/3', 42570, RED, '42.570'), ('Ngày 8/5 (cao nhất)', 78970, GREEN, '78.970'), ('Ngày 3/12', 55000, GOLD, '55.000')],
      say=("Đây là giá từ WiData, đã điều chỉnh để so được qua các thời điểm. Đầu tháng ba, giá xuống quanh bốn mươi hai nghìn đồng một cổ phiếu. Đầu tháng năm lên gần bảy mươi chín nghìn, cao nhất năm. Ngày ba tháng mười hai còn năm mươi lăm nghìn, thấp hơn đỉnh khoảng ba mươi phần trăm. "
           "Giá có thể đi rất xa theo cả hai chiều. Không ai biết lần này sẽ ra sao.")),
 dict(k='checklist', anh=TP, cap=('HAI NỖI LO KHÁC NHAU', 'ĐỪNG TRỘN VÀO NHAU'), cols=CC, moc=True,
      items=[('Cổ phiếu: giá đổi theo từng phút', RED), ('Cổ đông: tự chịu lên xuống', RED), ('Căn nhà: giữ bằng hợp đồng', GREEN), ('Người mua nhà: có luật che chắn', GREEN)],
      say=("Chị Hạnh nhận ra mình đang trộn hai nỗi lo làm một. Giá cổ phiếu thay đổi theo từng phút, người giữ cổ phiếu tự chịu lên xuống. "
           "Còn căn nhà của chị được giữ bằng hợp đồng, có mức trần thu tiền và thư bảo lãnh. Giá một mã giảm trong một buổi không làm hợp đồng của chị thay đổi. Điều chị vẫn phải để mắt là công trường thật.")),
 # ---------------- CHƯƠNG 5 ----------------
 dict(k='cards', ch='Chương 5 – Ba mốc tiền của chị Hạnh', anh=NHA, cap=('BA MỐC TIỀN', 'CẦN NHỚ KHI CHƯA NHẬN NHÀ'), cols=CC, moc=True,
      cards=[('900 triệu', 'Đã đóng, cần có bảo lãnh', 'KIỂM GIẤY TỜ'), ('2,1 tỷ', 'Mức tối đa trước khi nhận nhà', 'ĐÓNG ĐÚNG HẠN'), ('150 triệu', 'Giữ lại tới khi có sổ', 'KHÔNG ĐÓNG ĐỦ 100%')],
      say=("Chị ghi lại ba mốc tiền. Một, chín trăm triệu đã đóng: phải có thư bảo lãnh đi kèm. Hai, hai tỷ một trăm triệu là mức tối đa trước khi nhận nhà: đóng đúng hạn, không đóng vượt. "
           "Ba, một trăm năm mươi triệu cuối cùng: giữ lại tới khi có sổ.")),
 dict(k='chat', cap=('"KHÔNG BÁN THEO TIN ĐỒN', 'KHÔNG VAY ĐỂ MUA THÊM"'), cols=CC, moc=True, chat=dict(ten='Tùng', tv='Đang hoạt động', gio='21:15', mau=V_, msgs=[
        ('me', 'Chị kiểm xong giấy tờ rồi, yên tâm hơn'),
        ('Tùng', 'Em không bán theo tin đồn nữa'),
        ('Tùng', 'Cũng không vay tiền để mua thêm')]),
      say=("Tối đó, chị nhắn em trai: chị kiểm xong giấy tờ rồi, yên tâm hơn. Tùng trả lời rằng cậu sẽ không bán theo tin đồn nữa, nhưng cũng không vay tiền để mua thêm. "
           "Đó là lựa chọn của từng người trong nhà chị Hạnh.")),
 # ---------------- CHƯƠNG 6 ----------------
 dict(k='checklist', ch='Chương 6 – Phép thử', anh=HN, cap=('PHÉP THỬ', 'NHÀ CHƯA NHẬN, ĐÃ ĐÓNG BAO NHIÊU %?'), cols=CC, moc=True,
      items=[('Mọi mức: đã có thư bảo lãnh?', GOLD), ('Dưới 30%: đúng mức đóng lần đầu', GREEN), ('30 đến 70%: so với công trường', GOLD), ('Trên 70% chưa nhận nhà: hỏi ngay', RED)],
      say=("Em gợi ý một phép thử. Căn nhà anh chị chưa nhận, anh chị đã đóng bao nhiêu phần trăm giá trị hợp đồng? "
           "Ở mức nào cũng nên có thư bảo lãnh trong tay. Dưới ba mươi phần trăm: anh chị mới ở mức đóng lần đầu. Từ ba mươi đến bảy mươi phần trăm: đối chiếu tiến độ đóng tiền với tiến độ xây thật ở công trường. "
           "Trên bảy mươi phần trăm mà chưa nhận nhà: cần hỏi lại chủ đầu tư và đối chiếu hợp đồng ngay. Còn nếu chưa mua, hãy đọc hợp đồng trước khi đặt cọc. Đây là mốc tự soi cho riêng mỗi nhà.")),
 dict(k='checklist', anh=TP, cap=('3 ĐIỀU THEO DÕI', 'CHUNGKHOANHUYNGUYEN.COM'), cols=CC, moc=True,
      items=[('Công trường có xây đúng hẹn?', GOLD), ('Báo cáo quý 4: nợ vay, tiền mặt', GOLD), ('Khối ngoại còn bán ra nhiều?', GOLD)],
      say=("Ba điều đáng theo dõi tới Tết. Những căn đã bán có được xây đúng hẹn. Báo cáo tài chính quý bốn: nợ vay và tiền mặt thay đổi ra sao. "
           "Và với người giữ cổ phiếu: nhà đầu tư nước ngoài, thường gọi là khối ngoại, còn bán ra nhiều hơn mua vào không. Ngày ba tháng mười hai, họ bán ra nhiều hơn mua vào khoảng ba trăm tám mươi lăm tỷ đồng ở mã này. "
           "Số liệu của mã này được cập nhật trên chứng khoán Huy Nguyễn chấm com.")),
 # ---------------- KẾT ----------------
 dict(k='chat', ch='Kết – Tin nhắn cuối ngày', cap=('"TIN ĐỒN LÀM GIÁ RƠI MỘT BUỔI', 'HỢP ĐỒNG GIỮ NHÀ CỦA MÌNH"'), cols=CC, moc=True, chat=dict(ten='Nhóm cư dân tương lai', tv='86 thành viên', gio='22:40', mau=V_, msgs=[
        ('Chị Lan', 'Vậy giờ mình nên làm gì mọi người?'),
        ('me', 'Mỗi nhà xin bản chụp thư bảo lãnh'),
        ('me', 'Rồi đối chiếu tiền đã đóng với hợp đồng')]),
      say=("Gần mười một giờ đêm, nhóm cư dân vẫn còn hỏi nhau nên làm gì. Chị Hạnh gõ: mỗi nhà xin bản chụp thư bảo lãnh, rồi đối chiếu số tiền đã đóng với hợp đồng. "
           "Tin đồn có thể làm giá cổ phiếu rơi trong một buổi. Còn căn nhà chưa nhận, được giữ bằng giấy tờ mà mình chịu khó đọc.")),
 dict(k='end', cap=('CĂN NHÀ CHƯA NHẬN', 'ANH CHỊ ĐÃ ĐÓNG BAO NHIÊU %?'), cols=CC,
      say=("Còn anh chị, căn nhà chưa nhận, anh chị đã đóng bao nhiêu phần trăm, và đã cầm thư bảo lãnh trong tay chưa?")),
]
import ql_post; S = ql_post.tach(S, max_tu=50, anh_mac_dinh='Ho Chi Minh City skyline night')
for c in S: c['say'] = lib.doc(c['say'])
TIEU = "Vinhomes Giảm Sàn 6,78% Giữa Tin Đồn: Người Mua Nhà Lo Gì?"
MT = ("NÓNG: Phiên 3/12/2026, cổ phiếu Vinhomes (VHM) giảm sàn 6,78% đúng lúc lan ra tin đồn giãn tiến độ hàng loạt dự án vì thiếu tiền; lãnh đạo tài chính Vinhomes bác bỏ: chỉ điều chỉnh tiến độ hạng mục chưa bán, căn đã bán giữ tiến độ cam kết, \"bán đến đâu xây đến đó\". "
      "Báo cáo tài chính quý III nói gì về tiền mặt, nợ vay, tiền người mua trả trước – và người mua nhà chưa xây xong được luật che chắn những gì (5% – 30% – 70% – 95%, thư bảo lãnh ngân hàng). Kèm phép thử cho căn nhà chưa nhận của anh chị.\n\n"
      "Nguồn số liệu:\n"
      "• Tuổi Trẻ (qua Stockbiz) 3/12/2026: VHM giảm sàn 6,78% phiên 3/12; Giám đốc tài chính – đầu tư Vinhomes gọi thông tin thiếu tiền là cách hiểu sai\n"
      "• Diễn đàn Doanh nghiệp (qua Stockbiz) 3/12/2026, Vietnambiz 3/12/2026: rà soát, điều chỉnh tiến độ hạng mục chưa bán; sản phẩm đã bán giữ tiến độ cam kết; \"bán đến đâu xây đến đó\"\n"
      "• MarketTimes 4/12/2026 (BCTC hợp nhất quý III/2026): tiền và tiền gửi ngân hàng ≈ 44.711 tỷ; lưu chuyển tiền thuần từ hoạt động kinh doanh 9 tháng 181.070 tỷ; lãi sau thuế 9 tháng 75.059 tỷ (+390%); doanh số 9 tháng 219.600 tỷ (+35%); góp vốn vào đơn vị khác 272.493 tỷ; vay 142.693 tỷ, trả gốc 48.368 tỷ; lưu chuyển tiền thuần −9.555 tỷ; nợ vay 240.622 tỷ (+64% từ đầu năm, khoảng 12 lần cuối 2021 gần 20.000 tỷ); nhận góp vốn, đặt cọc 315.018 tỷ (đầu năm 54.201 tỷ); người mua trả tiền trước hơn 127.000 tỷ; đã bán chưa bàn giao 185.600 tỷ (≈1,7 lần bình quân 2021–2025)\n"
      "• WiData 3/12/2026: VN-Index giảm 20,00 điểm còn 1.649,74; VHM kéo giảm 6,69 điểm; khối ngoại bán ròng 976 tỷ, riêng VHM 385 tỷ. Giá VHM đã điều chỉnh: 9/3/2026 42.570; 8/5/2026 78.970; 3/12/2026 55.000\n"
      "• CafeF 21/11/2026 (Luật Kinh doanh bất động sản sửa đổi): đặt cọc tối đa 5% giá bán (khi đủ điều kiện kinh doanh); lần đầu tối đa 30% gồm cọc; trước bàn giao tối đa 70% (50% nếu bên bán có vốn đầu tư nước ngoài thuộc diện quy định). 24hmoney 5/9/2026 (Luật KDBĐS 2023 Điều 25): chưa có giấy chứng nhận không thu quá 95%. Luật KDBĐS 2023 Điều 26: nhà ở hình thành trong tương lai phải được ngân hàng bảo lãnh; khi chủ đầu tư không bàn giao đúng tiến độ cam kết, bên mua có quyền yêu cầu ngân hàng thực hiện nghĩa vụ trong phạm vi bảo lãnh. Mức thu cụ thể còn tùy hợp đồng\n"
      "• Tự tính: (59.000 − 55.000)/59.000 ≈ 6,78%; (78.970 − 55.000)/78.970 ≈ 30%; (71.980 − 42.570)/71.980 ≈ 41% (7/1 đến 9/3/2026); +390% = gấp 4,9 lần. Giả định căn hộ 3 tỷ: lần đầu 30% = 900 triệu; trần trước nhận nhà 70% = 2,1 tỷ; giữ 5% = 150 triệu tới khi có sổ\n\n"
      "Số liệu VHM cập nhật: https://chungkhoanhuynguyen.com/ma/VHM.html\n"
      "Cần trao đổi riêng về kế hoạch tài chính: Zalo 0365.188.286\n\n"
      "Chị Hạnh, anh Quân, Tùng, chị Lan là nhân vật hư cấu; số liệu là thật theo nguồn trên.")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Tin nóng trong ngày', ngay='2026-12-04', gio_goi_y='19:30', gio='19:30', nhac='lofi',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Vinhomes', 'VHM', 'Vinhomes giãn tiến độ', 'cổ phiếu VHM giảm sàn', 'mua nhà hình thành trong tương lai', 'bảo lãnh ngân hàng', 'Luật Kinh doanh bất động sản', 'tiến độ thanh toán 30% 70%', 'VN-Index hôm nay', 'tin nóng tài chính'],
    bia_hook=['VINHOMES', 'GIẢM SÀN 6,78%'], badge='NGƯỜI MUA NHÀ LO GÌ???',
    bia_anh='Hanoi apartment buildings||Hanoi apartment buildings',
    bia_hook_b=['TIỀN 44.711 TỶ', 'VAY 240.622 TỶ'], badge_b='CÔNG TY BÁC TIN ĐỒN',
    bia_hook_c=['CĂN 3 TỶ', 'THU TỐI ĐA 70%'], badge_c='HỢP ĐỒNG CẦN ĐỌC GÌ?',
    reel_hook='VINHOMES GIẢM SÀN 6,78%|NGƯỜI MUA NHÀ LO GÌ???',
    fb_post=("Cổ phiếu Vinhomes giảm sàn 6,78% phiên 3/12 vì tin \"giãn tiến độ vì thiếu tiền\" 🏗️\n\n👉 Công ty bác: chỉ giãn phần chưa bán, căn đã bán giữ tiến độ\n👉 Tiền + tiền gửi ≈ 44.711 tỷ, nhưng nợ vay 240.622 tỷ\n"
             "👉 Người mua nhà chưa xây xong: cọc ≤5%, lần đầu ≤30%, trước nhận nhà ≤70%, có thư bảo lãnh\n\nCăn nhà chưa nhận, anh chị đã đóng bao nhiêu %?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – NÓNG 04/12: Vinhomes giảm sàn, bác tin thiếu tiền; BCTC quý III; người mua nhà hình thành trong tương lai (NV1B 04/12/2026).\n"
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
for c in S:
    for x in c.get('cards', []): assert all(len(str(t)) <= 30 for t in x), x
    for x in c.get('items', []): assert len(x[0]) <= 32, x
    for x in c.get('bars', []): assert len(x[0]) <= 20, x
sys.path.insert(0, CW + '/_video'); import kiem_loi
for q in kiem_loi.kiem([{"loi": c['say']} for c in S], None, True):
    if 'câu cụt' not in q: print(q)
import xung_ho
for i, c in enumerate(S):
    if xung_ho.le_phep(c['say']) != c['say']: print('XUNG HO doi canh', i + 1)
