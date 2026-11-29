# -*- coding: utf-8 -*-
# NV1 30/11/2026 00:36 – VIDEO DÀI kênh chính "Đất Nhật mất 87%, cổ phiếu chờ 34 năm: Việt Nam có thành Nhật Bản thứ hai?"
# Lý do chọn: đề 5 trong lo_video_dai_tui_tien_2711 (anh Huy duyệt 27/11: "Việt Nam có thành Nhật Bản thứ hai?" – nối đà "Thái Lan thứ hai" +76 view);
#   xu_huong tuần 29/11: "Năm 2027 nên giữ tiền hay mua BĐS…" ~40 nghìn, "Vì sao giá vàng và BĐS giảm là tin tốt" ~39 nghìn; Short "mua 5,5 tỷ bán 1,8 tỷ" +849.
#   Không trùng 7 ngày (CH0112NH là nhà lãi 0% – góc hợp đồng; CH0812LS lãi tiết kiệm). Cách CH0212TL (Thái Lan) 1 ngày – khác góc (nhà đất, dân số).
# Nguồn (agent mở từng trang 30/11/2026):
#  - Nippon.com 6/3/2024: Nikkei đỉnh 38.915,87 (29/12/1989), đóng cửa 39.098,68 ngày 22/2/2024 – "34 years and 2 months"; đáy 7.054,98 tháng 3/2009.
#  - Nippon.com 6/3/2019: giá đất thương mại 6 thành phố lớn giảm 87% từ đỉnh.
#  - RTÉ 23/3/2006: giá đất ở vùng Tokyo năm 2006 khoảng 41% mức năm 1991.
#  - Bộ Tài chính Nhật (MOF/PRI, Chương 3-2): ngân hàng "aggressive lending for the real estate"; lãi suất chiết khấu 2,5% giữ đến 5/1989, tăng 5 lần lên 6,00% ngày 30/8/1990.
#  - Reuters (qua Yahoo) 3/2024: lãi 0% từ 2/1999; âm từ 1/2016; bỏ lãi âm 3/2024. Al Jazeera 18/7/2023 (OECD): lương bình quân Nhật 1991–2022 chỉ +2,8%, OECD +32,5%.
#  - Nippon.com 29/10/2014: Nhật từ 7% lên 14% dân số 65+ mất 24 năm (1970–1994). Japan Times 14/9/2025: 29,4% dân số từ 65 tuổi. Nippon.com 3/6/2026: TFR Nhật 2025 = 1,14.
#  - VietNamNet 11/7/2025 + Nhân Dân 5/3/2026 (Cục Thống kê): mức sinh VN 2023 1,96; 2024 1,91; 2025 1,93 con/phụ nữ.
#  - Cục Thống kê 13/1/2025: VN già hoá từ 2011. Tuổi Trẻ 27/1/2026 (dự báo Cục Thống kê – UNFPA): VN thành "dân số già" (65+ ≥14%) từ 2034; dân số vàng kết thúc khoảng 2036.
#  - Pháp luật VN 8/8/2026 (UN-Habitat): giá nhà/thu nhập VN 23,5 lần (thế giới 11,2).
#  - CafeF 2/11/2026 + VnBusiness 15/10/2026 (Savills): căn hộ sơ cấp Hà Nội quý 3/2026 107 triệu/m², thứ cấp 75 triệu/m². Doanh nghiệp Hội nhập 13/10/2024 (Savills): quý 3/2024 69 triệu/m².
#  - VnBusiness 15/10/2026 (Phó Thống đốc NHNN): dư nợ BĐS 31/8/2026 5,21 triệu tỷ, 25,39% tổng dư nợ; kinh doanh BĐS +19,59% so với cuối 2025.
#  - CafeF 29/10/2026: nợ công VN khoảng 34% GDP. IMF F&D 9/2026: nợ công gộp Nhật khoảng 207% GDP. Báo Chính phủ 5/1/2026: GDP 2025 +8,02%.
# Số tự tính: 107 ÷ 69 = 1,55 → tăng khoảng 55% trong 2 năm; 2011 → 2034 = 23 năm (Nhật 24 năm);
#   ví dụ giả định: căn 60 m² sơ cấp 107 triệu = 6,42 tỷ; có 1,9 tỷ, vay 4,52 tỷ, lãi giả định 9%/năm = 33,9 triệu/tháng; thu nhập giả định 45 triệu/tháng → lãi bằng 75% thu nhập;
#   6,42 tỷ ÷ (45 triệu × 12 = 540 triệu) = 11,9 năm thu nhập; căn thứ cấp 60 m² × 75 triệu = 4,5 tỷ.
# Trang, Hùng, mẹ Hùng, ông Tanaka (khách cũ của công ty Trang) là nhân vật hư cấu. Không dự đoán giá nhà, không hô mua bán.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261130_0300'
KEY = 'CH0312NB'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
HNA = 'ov:Hanoi apartment buildings||Hanoi skyline'
CAM_VP = {'from': [[0.9, 1.5, 4.4], [0.3, 1.3, -1.0], 44], 'to': [[0.6, 1.45, 3.4], [0.2, 1.35, -1.2], 39]}
SOFA_T = [0.35, 0, -1.85]; SOFA_P = [1.65, 0, -1.85]
CAM_PK = {'from': [[1.0, 1.3, 2.6], [1.0, 0.9, -1.8], 38], 'to': [[1.0, 1.25, 2.0], [1.0, 0.9, -1.8], 33]}

S = [
 dict(k='noti', ch='Mở đầu', cap=('NHẬT 1989: MUA ĐỈNH', 'CHỜ 34 NĂM???'), cols=CR, noti=dict(gio='20:30', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 2/11/2026', 'Căn hộ mới Hà Nội quý 3: khoảng 107 triệu/m²', R_),
        ('Zalo', 'Hùng', 'Mua đi em, đất không bao giờ giảm', V_)]),
      say=("Phiên cuối cùng của năm một nghìn chín trăm tám mươi chín, chứng khoán Nhật Bản lập đỉnh. Ai mua hôm ấy phải chờ ba mươi tư năm mới thấy chỉ số về lại. "
           "Còn tối nay ở Hà Nội, chị Trang đọc tin căn hộ mới đã khoảng một trăm lẻ bảy triệu mỗi mét vuông, và chồng chị nhắn: mua đi em, đất không bao giờ giảm.")),
 dict(k='bignum', short=True, anh=HCM, cap=('MUA ĐỈNH 1989', 'CHỈ SỐ 34 NĂM MỚI VỀ LẠI'), cols=CR,
      value=34, fmt='{:,.0f}', unit=' NĂM', top='NIKKEI: ĐỈNH 38.915 (29/12/1989), VƯỢT LẠI 22/2/2024 · NIPPON.COM 6/3/2024', sub='Giữa chừng có lúc chỉ còn 7.054 điểm (3/2009)', col=R_,
      say=("Giữa chừng, có lúc chỉ số ấy mất hơn tám mươi phần trăm. Việt Nam có đang đi vào con đường của Nhật Bản? "
           "Cuối phim em gửi anh chị một phép thử mười giây, trước khi vay mua nhà.")),
 dict(k='3d', set='phongkhach', light='day', cam=CAM_PK, label='TỐI THỨ HAI · NHÀ TRANG VÀ HÙNG',
      cast=[{'a': 'trang', 'p': SOFA_T, 'act': 'dienthoai', 'ngoi': True, 'expr': 'worried'},
            {'a': 'hung', 'p': SOFA_P, 'act': 'noi', 'ngoi': True, 'expr': 'grin'}],
      cap=('"VAY 4,5 TỶ', 'RỒI GIÁ CỨ LÊN LÀ ỔN"'), cols=CC,
      say=("Em, Huy Nguyễn, kể chuyện chị Trang và anh Hùng. Nhân vật hư cấu, số liệu thật. Trang làm kế toán cho một công ty xuất khẩu, Hùng chạy xe tải. "
           "Hùng muốn mua một căn hộ mới sáu mươi mét vuông. Anh bảo vay hơn bốn tỷ năm trăm triệu, rồi giá cứ lên là ổn.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. "Đất không bao giờ giảm"', V_), ('2. Bức ảnh ông Tanaka gửi', V_), ('3. Câu hỏi của mẹ Hùng', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, câu nói của Hùng: đất không bao giờ giảm. "
           "Hai, bức ảnh cũ mà ông Tanaka, một khách hàng người Nhật của công ty Trang, gửi cho chị. Ba, câu mẹ Hùng hỏi mỗi lần gọi điện: bao giờ nhà mình có đứa thứ hai?")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Căn hộ 6,4 tỷ của nhà Trang', short=True, cap=('CĂN 6,42 TỶ', 'TRẢ LÃI 33,9 TRIỆU/THÁNG'), cols=CR, moc=True, giay=dict(
        tieu_de='BẢNG TÍNH CỦA TRANG (VÍ DỤ GIẢ ĐỊNH)', so='Giá Savills quý 3/2026 · lãi vay em giả định 9% một năm', dau='VÍ DỤ', dieu=[
        ('Căn 60 m² × 107 triệu', '6,42 TỶ'),
        ('Tiền nhà có', '1,9 TỶ'),
        ('Phải vay', '4,52 TỶ'),
        ('Tiền lãi mỗi tháng', '33,9 TRIỆU')]),
      say=("Trang ngồi tính. Căn sáu mươi mét, hơn sáu tỷ bốn trăm triệu. Nhà có gần hai tỷ, phải vay hơn bốn tỷ rưỡi. "
           "Em giả định lãi vay mỗi năm chín phần trăm, riêng tiền lãi đã gần ba mươi tư triệu mỗi tháng, trong khi hai vợ chồng làm ra khoảng bốn mươi lăm triệu.")),
 dict(k='bignum', anh=HNA, cap=('2 NĂM, GIÁ CHÀO BÁN', 'CĂN MỚI HÀ NỘI TĂNG 55%'), cols=CR,
      value=107, fmt='{:,.0f}', unit=' TRIỆU/M²', top='GIÁ CHÀO BÁN CĂN HỘ MỚI HÀ NỘI QUÝ 3/2026 · SAVILLS QUA CAFEF, VNBUSINESS', sub='Quý 3/2024: 69 triệu/m²', col=R_,
      say=("Theo Savills, hai năm trước, giá chào bán căn hộ mới ở Hà Nội khoảng sáu mươi chín triệu mỗi mét. "
           "Quý ba năm nay đã khoảng một trăm lẻ bảy triệu, tăng khoảng năm mươi lăm phần trăm trong hai năm. Hùng nhìn con số ấy và tin rằng giá còn lên.")),
 dict(k='cards', short=True, anh=HN, cap=('GIÁ NHÀ BẰNG', '23,5 NĂM THU NHẬP'), cols=CR, moc=True,
      cards=[('23,5 LẦN', 'Giá nhà so với thu nhập', 'Việt Nam, theo UN-Habitat'), ('11,2 LẦN', 'Mức trung bình thế giới', 'Cùng nguồn, PLVN 8/8/2026'), ('5,21 TRIỆU TỶ', 'Dư nợ bất động sản', 'NHNN, cuối tháng 8/2026')],
      say=("Theo số liệu của UN-Habitat mà báo Pháp luật dẫn tháng tám năm nay, giá nhà ở Việt Nam bằng khoảng hai mươi ba năm rưỡi thu nhập, gấp đôi mức trung bình thế giới. "
           "Và theo Ngân hàng Nhà nước, đến cuối tháng tám, cứ bốn đồng ngân hàng cho vay, có hơn một đồng chảy vào bất động sản.")),
 dict(k='chat', cap=('ÔNG TANAKA', 'CHỈ GỬI MỘT BỨC ẢNH'), cols=CC, moc=True, chat=dict(ten='Ông Tanaka', tv='Đang hoạt động', gio='21:15', mau=X_, msgs=[
        ('me', 'Bên Nhật nhà có giảm giá bao giờ không ạ?'),
        ('Ông Tanaka', '[ảnh] Căn nhà tôi mua năm 1990'),
        ('Ông Tanaka', 'Mai tôi kể cô nghe')]),
      say=("Trang nhắn hỏi ông Tanaka, khách hàng lâu năm của công ty: bên Nhật nhà có giảm giá bao giờ không. "
           "Ông không trả lời ngay, chỉ gửi một bức ảnh cũ: căn nhà ông mua năm một nghìn chín trăm chín mươi.")),
 # ---- Chương 2: lần trước của Nhật
 dict(k='giay', ch='Chương 2 – Nước Nhật năm 1989', short=True, cap=('LÃI 2,5% LÊN 6%', 'TRONG HƠN MỘT NĂM'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ CỦA NHẬT LẦN TRƯỚC', so='Bộ Tài chính Nhật · Nippon.com 6/3/2019 · RTÉ 23/3/2006', dau='LẦN TRƯỚC', dieu=[
        ('Lãi suất chiết khấu 5/1989', '2,5%'),
        ('Lãi suất chiết khấu 8/1990', '6%'),
        ('Đất thương mại 6 thành phố', 'GIẢM 87% TỪ ĐỈNH'),
        ('Đất ở vùng Tokyo năm 2006', '41% MỨC 1991')]),
      say=("Đây là những con số của Nhật lần trước. Lãi suất thấp hai phẩy năm phần trăm được giữ đến tháng năm năm một nghìn chín trăm tám mươi chín, trong lúc giá đất, giá cổ phiếu tăng vọt. "
           "Rồi chỉ hơn một năm, qua năm lần nâng, lãi lên sáu phần trăm. Đất thương mại ở sáu thành phố lớn về sau giảm tám mươi bảy phần trăm từ đỉnh. Đến năm hai nghìn không trăm lẻ sáu, đất ở vùng Tokyo chỉ còn khoảng bốn mươi mốt phần trăm mức năm một nghìn chín trăm chín mươi mốt.")),
 dict(k='bignum', anh=HCM, cap=('31 NĂM, LƯƠNG NGƯỜI NHẬT', 'CHỈ TĂNG 2,8%'), cols=CR,
      value=2.8, fmt='{:,.1f}', unit='%', top='LƯƠNG BÌNH QUÂN NHẬT 1991–2022 · OECD, AL JAZEERA 18/7/2023', sub='Trung bình các nước OECD: tăng 32,5%', col=R_,
      say=("Cái đau không chỉ nằm ở giá nhà. Theo số liệu của OECD, ba mươi mốt năm, lương bình quân người Nhật chỉ tăng chưa tới ba phần trăm. Ông Tanaka nhắn thêm cho Trang: năm ấy ông ba mươi hai tuổi. "
           "Nhà mất giá, lương gần như không tăng, còn nợ thì vẫn nguyên.")),
 dict(k='cards', anh=HN, cap=('NHẬT BÂY GIỜ', 'GIÀ VÀ ÍT TRẺ EM'), cols=CR, moc=True,
      cards=[('29,4%', 'Dân số từ 65 tuổi', 'Japan Times 14/9/2025'), ('1,14', 'Số con mỗi phụ nữ 2025', 'Thấp kỷ lục'), ('24 NĂM', 'Từ 7% lên 14% người già', 'Nhật, 1970 đến 1994')],
      say=("Và Nhật già đi rất nhanh. Năm ngoái, cứ trăm người Nhật thì gần ba mươi người đã từ sáu mươi lăm tuổi trở lên. Mỗi phụ nữ Nhật chỉ còn khoảng một phẩy một con. "
           "Nhật mất hai mươi tư năm để tỷ lệ người già đi từ bảy phần trăm lên mười bốn phần trăm.")),
 # ---- Chương 3: Việt Nam
 dict(k='bignum', ch='Chương 3 – Việt Nam có giống không', short=True, anh=HN, cap=('VIỆT NAM', 'CŨNG GIÀ HOÁ RẤT NHANH'), cols=CR,
      value=2034, fmt='{:.0f}', unit='', top='NĂM VIỆT NAM THÀNH "DÂN SỐ GIÀ" · DỰ BÁO CỤC THỐNG KÊ, UNFPA · TUỔI TRẺ 27/1/2026', sub='Người từ 65 tuổi chiếm 14% dân số', col=R_,
      say=("Còn Việt Nam? Theo Cục Thống kê, Việt Nam bước vào giai đoạn già hoá từ năm hai nghìn không trăm mười một. "
           "Dự báo mới nhất cho rằng khoảng năm hai nghìn không trăm ba mươi tư, cứ trăm người Việt có mười bốn người từ sáu mươi lăm tuổi trở lên. Chỉ còn khoảng tám năm nữa.")),
 dict(k='bars', anh=HCM, cap=('SỐ CON MỖI PHỤ NỮ', 'ĐÃ DƯỚI MỨC THAY THẾ'), cols=CR, top='MỨC SINH VIỆT NAM (CON/PHỤ NỮ) · CỤC THỐNG KÊ QUA VIETNAMNET, NHÂN DÂN',
      bars=[('Năm 2023', 1.96, V_, '1,96'), ('Năm 2024', 1.91, R_, '1,91'), ('Năm 2025', 1.93, V_, '1,93')],
      say=("Số con mỗi phụ nữ Việt Nam đã xuống dưới hai, năm ngoái chỉ nhích nhẹ, theo Cục Thống kê. "
           "Dân số vàng, giai đoạn người trong tuổi lao động đông nhất, được dự báo kết thúc khoảng năm hai nghìn không trăm ba mươi sáu, sớm hơn dự báo cũ.")),
 dict(k='call', cap=('"BAO GIỜ NHÀ MÌNH', 'CÓ ĐỨA THỨ HAI?"'), cols=CC, moc=True, call=dict(ten='Mẹ Hùng', phu='Đang gọi', mau=V_, loi=[
        'Bao giờ nhà mình có đứa thứ hai?', 'Nuôi một đứa đã hết lương mẹ ạ']),
      say=("Đúng lúc ấy mẹ Hùng gọi lên, hỏi câu bà vẫn hỏi mỗi tuần: bao giờ nhà mình có đứa thứ hai. "
           "Trang cười, trả lời rằng nuôi một đứa đã hết lương.")),
 dict(k='cards', short=True, anh=HN, cap=('CÚ LẬT: VIỆT NAM', 'KHÁC NHẬT Ở 2 CHỖ LỚN'), cols=CC, moc=True,
      cards=[('34%', 'Nợ công Việt Nam so với GDP', 'CafeF 29/10/2026'), ('HƠN 200%', 'Nợ công Nhật so với GDP', 'IMF, tháng 9/2026'), ('8,02%', 'Việt Nam tăng trưởng 2025', 'Cục Thống kê')],
      say=("Nhưng đây là cú lật. Việt Nam khác Nhật ngày ấy ở hai chỗ lớn. Một, nợ công của Việt Nam khoảng ba mươi tư phần trăm quy mô nền kinh tế, còn Nhật hơn hai trăm phần trăm. "
           "Hai, năm ngoái kinh tế Việt Nam vẫn tăng hơn tám phần trăm, và còn khoảng mười năm dân số vàng.")),
 dict(k='checklist', anh=HNA, cap=('SO VỚI NHẬT 1990', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: giá nhà chạy trước lương', R_), ('Giống: tiền vay dồn vào nhà đất', R_), ('Khác: nợ công thấp hơn nhiều', G_), ('Khác: còn đà tăng trưởng', G_)],
      say=("So với Nhật ngày ấy, hai điểm giống: giá nhà chạy nhanh hơn lương rất nhiều, và nhiều tiền vay chảy vào nhà đất. "
           "Hai điểm khác: nợ công thấp hơn nhiều, và nền kinh tế còn đà tăng. Giống, không có nghĩa là Việt Nam sẽ thành Nhật Bản. Khác, cũng không có nghĩa là giá nhà chỉ có lên.")),
 # ---- Chương 4: ghép 3 chi tiết
 dict(k='3d', ch='Chương 4 – Huy Nguyễn ghép ba chi tiết', set='vanphong', light='day', cam=CAM_VP, label='SÁNG THỨ BA · VĂN PHÒNG',
      cast=[{'a': 'huy', 'p': [-0.7, 0, 0.5], 'act': 'chitay', 'side': -1, 'expr': 'smile'},
            {'a': 'hung', 'p': [0.9, 0, 0.7], 'act': 'noi', 'side': -1, 'expr': 'worried'}],
      cap=('"VIỆT NAM KHÁC NHẬT', 'THÌ CỨ VAY MÀ MUA?"'), cols=CC,
      say=("Sáng hôm sau Hùng ghé văn phòng em, hỏi thẳng: Việt Nam khác Nhật, vậy thì cứ vay mà mua chứ? Em bảo chuyện cả nước khác với chuyện một căn nhà. Rồi em ghép ba chi tiết, đúng theo thứ tự.")),
 dict(k='checklist', cap=('CHI TIẾT 1 VÀ 2', 'GIÁ CÓ THỂ ĐỨNG RẤT LÂU'), cols=CC, moc=True,
      items=[('Tokyo 15 năm sau: chưa tới nửa', R_), ('Mua đỉnh bằng vay: chờ rất lâu', R_), ('Lương đứng yên thì nợ càng nặng', V_)],
      say=("Chi tiết một, câu đất không bao giờ giảm. Ở Nhật, người ta cũng từng tin như vậy, rồi mười lăm năm sau, đất ở vùng Tokyo chỉ còn chưa tới một nửa. "
           "Chi tiết hai, bức ảnh của ông Tanaka. Hôm sau ông kể: ông trả nợ căn nhà ấy gần hết đời. Cái làm ông khổ không chỉ là giá giảm. Đó là khoản nợ phải trả trong lúc lương gần như đứng yên. Giá nhà không cần sập, chỉ cần đứng yên mười năm là người vay nặng đã rất mệt.")),
 dict(k='checklist', cap=('CHI TIẾT 3', 'AI SẼ MUA LẠI CĂN NHÀ?'), cols=CC, moc=True,
      items=[('Mức sinh dưới 2 con', V_), ('Dân số già từ khoảng 2034', V_), ('Mua để ở thì nhẹ lòng hơn', G_)],
      say=("Chi tiết ba, câu hỏi của mẹ Hùng. Khi mỗi gia đình chỉ còn một đến hai con, số người trẻ bước vào tuổi mua nhà sẽ tăng chậm dần, dù thành phố lớn vẫn có người từ tỉnh lên. "
           "Em không nói giá nhà Việt Nam sẽ giảm. Em chỉ nói mua để ở thì nhẹ lòng, còn vay nặng để chờ giá lên là đặt cược vào chuyện người đến sau sẽ trả giá cao hơn.")),
 dict(k='cards', anh=HNA, cap=('3 CON ĐƯỜNG', 'CHO NHÀ TRANG'), cols=CC, moc=True,
      cards=[('CÁCH 1', 'Căn cũ 60 m², khoảng 4,5 tỷ', 'Giá thứ cấp 75 triệu/m²'), ('CÁCH 2', 'Thuê thêm 2 năm, để dành', 'Đợi tiền có nhiều hơn'), ('CÁCH 3', 'Căn mới, vay 4,52 tỷ', 'Chỉ khi chịu được lãi cao')],
      say=("Nhà Trang có ba con đường. Một, căn cũ cùng diện tích, theo giá thứ cấp khoảng bảy mươi lăm triệu mỗi mét là khoảng bốn tỷ rưỡi, vay ít hơn gần hai tỷ, tiền lãi còn khoảng mười chín triệu rưỡi mỗi tháng. "
           "Hai, thuê thêm hai năm, để dành cho phần trả trước dày hơn. Ba, vẫn mua căn mới, nhưng chỉ khi chịu được cả kịch bản lãi vay tăng mà giá nhà đứng yên.")),
 dict(k='chat', cap=('"MÌNH MUA CHỖ Ở', 'KHÔNG MUA ĐỂ CHỜ GIÁ"'), cols=CC, moc=True, chat=dict(ten='Trang', tv='Đang hoạt động', gio='22:40', mau=V_, msgs=[
        ('Trang', 'Em chọn cách 1 anh ạ'),
        ('me', 'Căn cũ thì hơi chật'),
        ('Trang', 'Chật mà ngủ ngon vẫn hơn')]),
      say=("Tối ấy Trang nhắn chồng rằng chị chọn cách một. Hùng bảo căn cũ hơi chật. Trang trả lời: chật mà ngủ ngon vẫn hơn. Hai vợ chồng thống nhất mua chỗ ở, không mua để chờ giá.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', cap=('PHÉP THỬ', 'GIÁ NHÀ BẰNG MẤY NĂM THU NHẬP?'), cols=CC, moc=True,
      items=[('Dưới 10 năm: còn dư địa', G_), ('Từ 10 đến 20 năm: phải tính kỹ', V_), ('Trên 20 năm: đang đặt cược', R_)],
      say=("Phép thử cho nhà mình. Lấy giá căn nhà định mua chia cho thu nhập cả năm của cả nhà. Dưới mười năm, anh chị còn dư địa. "
           "Từ mười đến hai mươi năm, phải tính kỹ từng kỳ trả nợ. Trên hai mươi năm, ngang mức cả nước hiện nay, là anh chị đang đặt cược vào giá tương lai. Căn mới của nhà Trang khoảng mười hai năm thu nhập, căn cũ khoảng tám năm. Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo nhà mình.")),
 dict(k='3d', ch='Kết', set='phongkhach', light='day', cam=CAM_PK, label='MỘT TUẦN SAU · NHÀ TRANG VÀ HÙNG',
      cast=[{'a': 'trang', 'p': SOFA_T, 'act': 'noi', 'ngoi': True, 'expr': 'relief'},
            {'a': 'hung', 'p': SOFA_P, 'act': 'dienthoai', 'ngoi': True, 'expr': 'smile'}],
      cap=('VIỆT NAM CHƯA PHẢI NHẬT', 'NHƯNG NỢ THÌ Ở ĐÂU CŨNG NẶNG'), cols=CC,
      say=("Một tuần sau, Trang nhắn cảm ơn ông Tanaka. Ông trả lời một câu Trang chép vào sổ: nước nào cũng khác nhau, nhưng khoản nợ thì ở đâu cũng nặng như nhau.")),
 dict(k='cards', anh=HCM, cap=('VAY BAO NHIÊU LÀ VỪA?', 'EM TÍNH CÙNG ANH CHỊ'), cols=CC, moc=True,
      cards=[('Trên web', 'Lãi suất, tỷ giá', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Tính vẫn rối?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Lãi suất cập nhật mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com, anh chị thay vào chỗ chín phần trăm em giả định. "
           "Nếu anh chị đang định vay mua nhà và muốn tính nhà mình gánh được bao nhiêu, cứ nhắn Zalo cho em. Em chỉ tính khả năng trả nợ, không khuyến nghị mua hay bán, anh chị tự quyết.")),
 dict(k='end', cap=('NẾU LÀ TRANG', 'ANH CHỊ CHỌN CÁCH 1, 2 HAY 3?'), cols=CC,
      say=("Kể em nghe ở phần bình luận nhé: nếu là Trang, anh chị chọn cách một, hai hay ba?")),
]
import ql_post; S = ql_post.tach(S, max_tu=50)
for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))

TIEU = 'Đất Phố Nhật Mất 87%, Chờ 34 Năm: Việt Nam Có Như Nhật?'
MT = ("Ngày 29/12/1989 chỉ số Nikkei đóng cửa 38.915 điểm – người mua hôm ấy chờ 34 năm mới thấy chỉ số vượt lại. Đất thương mại (đất phố) ở 6 thành phố lớn của Nhật giảm 87% từ đỉnh, lương người Nhật 31 năm chỉ tăng 2,8%. "
      "Việt Nam bây giờ: căn hộ mới Hà Nội khoảng 107 triệu/m² (tăng khoảng 55% trong 2 năm), giá nhà bằng 23,5 năm thu nhập, mức sinh dưới 2 con, dân số già từ khoảng 2034 – nhưng nợ công chỉ khoảng 34% GDP và kinh tế còn tăng hơn 8%. "
      "Giống gì, khác gì, và phép thử trước khi vay mua nhà. Trang, Hùng, mẹ Hùng và ông Tanaka là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• Nippon.com 6/3/2024: Nikkei đỉnh 38.915,87 (29/12/1989), vượt lại ngày 22/2/2024 (39.098,68) sau 34 năm 2 tháng; đáy 7.054,98 tháng 3/2009\n"
      "• Nippon.com 6/3/2019: đất thương mại 6 thành phố lớn giảm 87% từ đỉnh; RTÉ 23/3/2006: đất ở vùng Tokyo năm 2006 khoảng 41% mức 1991\n"
      "• Bộ Tài chính Nhật (MOF/PRI): ngân hàng cho vay bất động sản ồ ạt cuối thập niên 1980; lãi suất chiết khấu 2,5% đến 5/1989, tăng 5 lần lên 6% ngày 30/8/1990\n"
      "• Al Jazeera 18/7/2023 (OECD): lương bình quân Nhật 1991–2022 tăng 2,8%, trung bình OECD 32,5%\n"
      "• Japan Times 14/9/2025: 29,4% dân số Nhật từ 65 tuổi; Nippon.com 3/6/2026: số con mỗi phụ nữ Nhật 2025 là 1,14; Nippon.com 29/10/2014: từ 7% lên 14% người 65+ mất 24 năm (1970–1994)\n"
      "• IMF F&D 9/2026: nợ công gộp Nhật khoảng 207% GDP; CafeF 29/10/2026: nợ công Việt Nam khoảng 34% GDP; Báo Chính phủ 5/1/2026: GDP Việt Nam 2025 tăng 8,02% (số liệu Cục Thống kê)\n"
      "• Cục Thống kê 13/1/2025: Việt Nam già hoá từ năm 2011; Tuổi Trẻ 27/1/2026 (dự báo Cục Thống kê – UNFPA): dân số già từ 2034, dân số vàng kết thúc khoảng 2036 (sớm hơn 3 năm so với dự báo 2019)\n"
      "• VietNamNet 11/7/2025, Nhân Dân 5/3/2026 (Cục Thống kê): mức sinh 1,96 (2023), 1,91 (2024), 1,93 (2025) con/phụ nữ\n"
      "• Savills qua CafeF 2/11/2026, VnBusiness 15/10/2026: căn hộ sơ cấp Hà Nội quý 3/2026 107 triệu/m², thứ cấp 75 triệu/m²; Doanh nghiệp Hội nhập 13/10/2024: quý 3/2024 69 triệu/m²\n"
      "• Pháp luật Việt Nam 8/8/2026 (UN-Habitat): giá nhà/thu nhập Việt Nam 23,5 lần, thế giới 11,2\n"
      "• VnBusiness 15/10/2026 (NHNN): dư nợ bất động sản 31/8/2026 khoảng 5,21 triệu tỷ đồng, 25,39% tổng dư nợ\n"
      "• Em tự tính: 107 ÷ 69 ≈ +55% (giá chào bán sơ cấp); 6,42 tỷ ÷ 540 triệu ≈ 12 năm thu nhập, 4,5 tỷ ÷ 540 triệu ≈ 8 năm; ví dụ giả định căn 60 m² × 107 triệu = 6,42 tỷ, vay 4,52 tỷ, lãi giả định 9%/năm ≈ 33,9 triệu/tháng; thu nhập giả định 45 triệu/tháng; căn thứ cấp 60 m² × 75 triệu = 4,5 tỷ.\n\n"
      "Lãi suất, tỷ giá cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần tính khoản vay mua nhà nhà mình gánh được bao nhiêu: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-03', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='anh Huy duyệt trước khi hẹn',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Việt Nam có thành Nhật Bản', 'bong bóng Nhật Bản 1990', 'Nikkei 1989', 'giá căn hộ Hà Nội', 'giá nhà so với thu nhập', 'già hoá dân số Việt Nam', 'mức sinh Việt Nam', 'vay mua nhà', 'thập kỷ mất mát', 'bất động sản 2026'],
    bia_hook=['ĐẤT PHỐ MẤT 87%', 'CHỜ 34 NĂM???'], badge='VIỆT NAM CÓ GIỐNG?', bia_anh='ov:Hanoi apartment buildings||Hanoi skyline',
    bia_hook_b=['CĂN 6,42 TỶ', 'TRẢ LÃI 33,9 TR'], badge_b='MUA ĐỂ Ở HAY CHỜ GIÁ?',
    bia_hook_c=['MUA ĐỈNH 1989', 'VỀ LẠI NĂM 2024'], badge_c='NHẬT BẢN THỨ HAI?',
    reel_hook='ĐẤT NHẬT MẤT 87%|CHỜ 34 NĂM???',
    fb_post=("Ngày 29/12/1989 chứng khoán Nhật lập đỉnh 38.915 điểm – 34 năm sau mới vượt lại.\n"
             "👉 Đất thương mại 6 thành phố lớn của Nhật giảm 87% từ đỉnh\n👉 Căn hộ mới Hà Nội khoảng 107 triệu/m², giá nhà bằng 23,5 năm thu nhập\n👉 Việt Nam thành dân số già từ khoảng 2034 – nhưng nợ công chỉ khoảng 34% GDP\n"
             "Căn nhà anh chị định mua bằng mấy năm thu nhập?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: VIỆT NAM – NHẬT BẢN THỨ HAI (NV1 30/11/2026). 3 cảnh 3D.\n"
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
