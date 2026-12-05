# -*- coding: utf-8 -*-
# NV1 6/12/2026 – VIDEO DÀI kênh chính "Cho mượn sổ đỏ lãi 500 triệu/năm, giấy ghi bán nhà 1 tỷ?" (bản dài của Short cùng đề, 521 view – cao nhất tuần).
# Vụ án: một vụ lừa đảo huy động vốn đang xét xử sơ thẩm tại TAND TP. Hà Nội (từ 1/12/2026, dự kiến đến 14/12/2026). KHÔNG nêu tên bị cáo, biệt danh, doanh nghiệp.
# Nguồn (mở trang gốc 6/12/2026):
#   Tuổi Trẻ 4/12/2026 11:04 ("...lấy lãi 500 triệu mỗi năm, bị hại bất ngờ khi biết phải ở nhờ trong căn nhà của mình"): ông Q. và vợ sống bằng lương hưu, nhà phố Tạ Quang Bửu (Bạch Mai, Hà Nội);
#     giao sổ đỏ theo chương trình huy động vốn bằng bất động sản; thỏa thuận hợp tác ghi giá trị nhà 5 tỷ, tương ứng 500 triệu lợi nhuận mỗi năm; hợp đồng chuyển nhượng ngày 23/2/2018 ghi 1 tỷ;
#     sau 2 năm nhận 1 tỷ nhưng đầu tư lại; danh sách bị hại ghi đã nhận 2 tỷ (ông nói chỉ trên giấy); 19/6/2024 nhân viên ngân hàng đến nhà, gọi ông là người "ở nhờ" trong nhà của ngân hàng;
#     ông nói không bán nhà; xin được ở "cho đến khi chết". Bị cáo vẫn cho rằng các giao dịch chuyển nhượng ban đầu đúng pháp luật.
#   Tiền Phong 3/12/2026 (post1899616): ông Q. tự định giá căn nhà khoảng 6 tỷ năm 2018; ông nói "đây chỉ là hợp đồng giả cách".
#   Tạp chí Tòa án nhân dân 30/11/2026: TAND TP. Hà Nội xét xử từ 8h30 1/12, dự kiến đến 14/12; 29 bị cáo; tội Lừa đảo chiếm đoạt tài sản, Đưa hối lộ, Nhận hối lộ;
#     chiếm đoạt hơn 8.459 tỷ đồng; triệu tập 10.123 bị hại; giai đoạn 2015–2023.
#   Báo Đầu tư 1/12/2026: 10.123 nhà đầu tư; ban đầu trả gốc, lãi đúng hạn, tặng tiền, vàng dịp lễ Tết để tạo niềm tin; 37 nhà đầu tư góp 60 bất động sản, giá trị thỏa thuận 815 tỷ;
#     28 tài sản đem thế chấp ngân hàng; 28 tài sản của bị hại được chuyển nhượng hoặc ủy quyền cho 3 công ty, 7 cá nhân; 5 công chứng viên chứng nhận (8/2016–6/2021), không đủ căn cứ xử lý hình sự công chứng viên.
#   Tạp chí Tòa án nhân dân 9/8/2023: Điều 124 Bộ luật Dân sự 2015 – giao dịch giả tạo nhằm che giấu giao dịch khác thì giao dịch giả tạo vô hiệu, giao dịch bị che giấu vẫn có hiệu lực (trừ khi cũng vô hiệu).
#   Lần trước – VnEconomy 4/10/2013 ("Nguy cơ mất nhà vì... tạm bán sổ đỏ"): ông T. (xã Kim Sơn, Gia Lâm, Hà Nội) vay 150 triệu, ký hợp đồng chuyển nhượng thửa 233 m² nhà đang ở;
#     người cho vay sang tên rồi thế chấp ngân hàng, ngân hàng định giá 1,208 tỷ; 5 hộ ở Gia Lâm, Đông Anh, Sóc Sơn cùng cảnh; 27/9/2013 TAND TP. Hà Nội tuyên phát mãi tài sản 5 hộ; luật sư cho là giao dịch giả tạo.
# Em tự tính: 8.459 tỷ / 10.123 ≈ 836 triệu (chia đều, không phải mức của từng người); 500 triệu / 5 tỷ = 10%/năm; 1 tỷ / 5 tỷ = 20%; 1 tỷ / 6 tỷ ≈ 17%;
#   1.208 / 150 ≈ 8 lần; 815 tỷ / 60 ≈ 13,6 tỷ một bất động sản (không đưa lên màn).
# VÍ DỤ GIẢ ĐỊNH nhà bà Hòa: nhà 5 tỷ; "lãi" hứa 500 triệu/năm = 41,7 triệu/tháng (500/12); lương hưu giả định 7 triệu/tháng -> 41,7/7 ≈ 6 tháng lương hưu;
#   nhà 5 tỷ / (7 x 12 = 84 triệu) ≈ 59,5 năm lương hưu; bản nháp ghi giá 1 tỷ = 20% giá trị nhà.
# Bà Hòa, Tùng, ông Lâm, cô tư vấn, công ty trong truyện là hư cấu. Không tư vấn pháp lý cá nhân.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261206_0001'
KEY = 'CH1212SD'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

HOA = ('trang', 'noi', 'worried'); TUNG = ('hung', 'noi', 'worried'); HUY = ('huy', 'chitay', 'smile'); LAM = ('cuong', 'noi', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('CHO MƯỢN SỔ ĐỎ LẤY LÃI', 'GIẤY LẠI GHI BÁN NHÀ 1 TỶ'), cols=CR, noti=dict(gio='21:30', ngay='Thứ Sáu 4/12', items=[
        ('Tin tức', 'Tóm tắt theo Tuổi Trẻ · 4/12/2026', 'Vụ án đang xử ở Hà Nội: vợ chồng hưu trí cho mượn sổ đỏ lấy lãi 500 triệu/năm', R_),
        ('Tin tức', 'Tóm tắt theo Tuổi Trẻ · 4/12/2026', 'Hợp đồng chuyển nhượng căn nhà ký ngày 23/2/2018 ghi giá 1 tỷ đồng', V_)]),
      say=("Sổ đỏ nhà anh chị đang nằm ở đâu? "
           "Tại một phiên tòa đang xử ở Hà Nội, một cặp vợ chồng sống bằng lương hưu kể: họ đưa sổ đỏ cho một công ty để nhận khoảng năm trăm triệu đồng tiền lãi mỗi năm. "
           "Nhưng trong hồ sơ, họ đã ký hợp đồng bán căn nhà ấy, giá một tỷ đồng.")),
 dict(k='bignum', short=True, anh=HN, cap=('THỎA THUẬN GHI NHÀ 5 TỶ', 'HỢP ĐỒNG BÁN GHI 1 TỶ'), cols=CR,
      value=1, fmt='{:.0f}', unit=' TỶ', top='GIÁ GHI TRÊN HỢP ĐỒNG CHUYỂN NHƯỢNG NGÀY 23/2/2018',
      sub='Thỏa thuận hợp tác ghi giá trị nhà 5 tỷ · Tuổi Trẻ 4/12/2026', col=R_,
      say=("Thỏa thuận hợp tác ghi căn nhà đáng năm tỷ, còn tờ hợp đồng bán chỉ ghi một tỷ. "
           "Rồi một ngày, nhân viên ngân hàng gõ cửa nhà ông bà, nói một câu khiến hai người sững sờ. Cuối phim có phép thử năm phút.")),
 D3('pk', HOA, TUNG, 'TỐI THỨ SÁU · NHÀ BÀ HÒA', ('BÀ HÒA, 64 TUỔI, HƯU TRÍ', 'SỔ ĐỎ ĐÃ GỬI CÔNG TY'),
    ("Em, Huy Nguyễn, kể chuyện bà Hòa. Nhân vật hư cấu, số liệu thật. Bà Hòa sáu mươi tư tuổi, nghỉ hưu, sống trong một căn nhà ống ở Hà Nội. "
     "Tối thứ Sáu, con trai bà là Tùng đọc mẩu tin ấy, rồi quay sang hỏi mẹ: sổ đỏ nhà mình đâu hả mẹ?")),
 D3('pk', TUNG, HOA, 'TỐI THỨ SÁU · NHÀ BÀ HÒA', ('"MẸ GỬI CÔNG TY RỒI', 'THÁNG TRƯỚC LÃI VỀ ĐÚNG NGÀY"'),
    ("Bà Hòa cười: mẹ gửi công ty từ tháng Mười rồi, tháng trước đã có lãi về đúng ngày, sướng hơn gửi tiết kiệm. "
     "Thứ Hai này mẹ ra phòng công chứng ký nốt mấy tờ cho đủ thủ tục. Tùng xin mẹ cho xem hết giấy tờ."), nguoc=True),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng chữ in đậm trên bản nháp', V_), ('2. Con số trong ô giá tiền', V_), ('3. Tin báo tiền về ngày 5/11', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần. Một, dòng chữ in đậm đầu bản nháp. "
           "Hai, con số trong ô giá tiền của bản nháp ấy. Ba, tin nhắn báo tiền về tài khoản bà Hòa sáng mùng năm tháng Mười Một.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Sổ đỏ trong tủ của công ty', cap=('"CHO MƯỢN SỔ ĐỎ"', 'LÃI 500 TRIỆU MỖI NĂM'), cols=CR, moc=True, giay=dict(
        tieu_de='THỎA THUẬN HỢP TÁC (VÍ DỤ GIẢ ĐỊNH)', so='Công ty trong truyện là hư cấu', dau='VÍ DỤ', dieu=[
        ('Nhà bà Hòa, theo công ty', 'ĐỊNH GIÁ 5 TỶ'), ('Bên công ty trả', '500 TRIỆU MỖI NĂM'), ('Trả hằng tháng', 'KHOẢNG 41,7 TRIỆU'), ('Bà Hòa giao', 'SỔ ĐỎ BẢN GỐC')]),
      say=("Tháng Mười, một người quen giới thiệu bà Hòa với một công ty nói đang cần tài sản để huy động vốn, tức gom tiền và nhà đất của nhiều người để làm ăn. "
           "Em giả định họ định giá nhà bà năm tỷ đồng, hứa trả năm trăm triệu đồng mỗi năm, chia ra hơn bốn mươi mốt triệu mỗi tháng. Đổi lại, bà giao sổ đỏ bản gốc.")),
 dict(k='bars', anh=HN, cap=('1 THÁNG "LÃI" BẰNG', 'GẦN 6 THÁNG LƯƠNG HƯU'), cols=CR, moc=True,
      top='TRIỆU ĐỒNG · VÍ DỤ GIẢ ĐỊNH, EM TỰ TÍNH',
      bars=[('Lương hưu/tháng', 7, V_, '7 triệu'), ('Lãi hứa/tháng', 41.7, R_, '41,7 triệu')],
      say=("Lương hưu của bà, em giả định bảy triệu đồng mỗi tháng. Vậy một tháng tiền lãi bằng gần sáu tháng lương hưu. "
           "Điều này nghĩa là gì với túi tiền anh chị? Nhà vẫn ở, mà tiền về gấp mấy lần lương.")),
 dict(k='noti', cap=('SÁNG 5/11', 'TIỀN LÃI THÁNG ĐẦU ĐÃ VỀ'), cols=CC, moc=True, noti=dict(gio='08:02', ngay='Thứ Năm 5/11', items=[
        ('Ngân hàng', 'Biến động số dư', 'TK của bà Hòa: +41.700.000 VND. Nội dung: chi tra loi nhuan hop tac thang 1', G_),
        ('Zalo', 'Cô tư vấn', 'Công ty mình uy tín lắm cô ạ, tháng nào cũng đúng ngày', V_)]),
      say=("Sáng mùng năm tháng Mười Một, điện thoại bà Hòa báo tiền về, hơn bốn mươi mốt triệu đồng, đúng ngày.")),
 dict(k='chat', cap=('"THỨ HAI CÔ QUA', 'KÝ CHO ĐỦ THỦ TỤC NHÉ"'), cols=CC, moc=True, chat=dict(ten='Cô tư vấn', tv='Đang hoạt động', gio='16:20', mau=V_, msgs=[
        ('Cô tư vấn', 'Cô xem trước bản nháp em gửi nhé'),
        ('Cô tư vấn', 'Thứ Hai 7/12 cô qua phòng công chứng ký cho đủ thủ tục'),
        ('me', 'Ừ, cô ký xong là yên tâm nhận lãi đúng không cháu')]),
      say=("Chiều thứ Năm, cô tư vấn gửi qua Zalo ảnh một bản nháp, hẹn thứ Hai bà ra phòng công chứng ký. "
           "Bà Hòa đọc lướt, chỉ hỏi: ký xong là yên tâm nhận lãi phải không cháu.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Vụ án đang xử ở Hà Nội', cap=('29 BỊ CÁO, HƠN 10 NGHÌN BỊ HẠI', 'HƠN 8.459 TỶ BỊ CHIẾM ĐOẠT'), cols=CR, moc=True, giay=dict(
        tieu_de='VỤ ÁN XÉT XỬ TẠI TAND TP. HÀ NỘI', so='Tạp chí Tòa án nhân dân 30/11/2026', dau='TIN THẬT', dieu=[
        ('Mở phiên xử', '1/12/2026, DỰ KIẾN ĐẾN 14/12'), ('Số bị cáo', '29')]),
      say=("Phiên tòa ấy mở từ mùng một tháng Mười Hai, có hai mươi chín bị cáo.")),
 dict(k='giay', cap=('HƠN 10 NGHÌN BỊ HẠI', 'HƠN 8.459 TỶ BỊ CHIẾM ĐOẠT'), cols=CR, moc=True, giay=dict(
        tieu_de='VỤ ÁN XÉT XỬ TẠI TAND TP. HÀ NỘI', so='Tạp chí Tòa án nhân dân 30/11/2026', dau='TIN THẬT', dieu=[
        ('Số bị hại triệu tập', '10.123 NGƯỜI'), ('Bị cáo buộc chiếm đoạt', 'HƠN 8.459 TỶ ĐỒNG')]),
      say=("Viện kiểm sát cáo buộc họ chiếm đoạt hơn tám nghìn bốn trăm năm mươi chín tỷ đồng của hơn mười nghìn người.")),
 dict(k='bignum', anh=HN, cap=('CHIA ĐỀU CHO MỖI BỊ HẠI', 'KHOẢNG 836 TRIỆU ĐỒNG'), cols=CR, moc=True,
      value=836, fmt='{:.0f}', unit=' TRIỆU', top='TIỀN BỊ CÁO BUỘC CHIẾM ĐOẠT CHIA ĐỀU CHO 10.123 BỊ HẠI · EM TỰ TÍNH',
      sub='Hơn 8.459 tỷ chia 10.123 người · Tạp chí Tòa án nhân dân 30/11/2026', col=R_,
      say=("Em chia đều thử thì mỗi người khoảng tám trăm ba mươi sáu triệu đồng. Đây chỉ là chia đều, có người mất cả căn nhà. "
           "Với lương hưu bảy triệu, tám trăm ba mươi sáu triệu là gần mười năm lương.")),
 dict(k='giay', cap=('37 NGƯỜI GÓP 60 BẤT ĐỘNG SẢN', '28 TÀI SẢN BỊ ĐEM THẾ CHẤP'), cols=CR, moc=True, giay=dict(
        tieu_de='HUY ĐỘNG BẰNG NHÀ ĐẤT CỦA NHÀ ĐẦU TƯ', so='Báo Đầu tư 1/12/2026', dau='TIN THẬT', dieu=[
        ('Nhà đầu tư góp nhà đất', '37 NGƯỜI'), ('Số bất động sản', '60'), ('Giá trị theo thỏa thuận', '815 TỶ ĐỒNG'), ('Đem thế chấp ngân hàng', '28 TÀI SẢN')]),
      say=("Theo cáo buộc, ba mươi bảy nhà đầu tư đã góp sáu mươi bất động sản, giá trị theo thỏa thuận tám trăm mười lăm tỷ đồng.")),
 dict(k='giay', cap=('28 TÀI SẢN', 'BỊ ĐEM THẾ CHẤP NGÂN HÀNG'), cols=CR, moc=True, giay=dict(
        tieu_de='THẾ CHẤP LÀ GÌ?', so='Báo Đầu tư 1/12/2026', dau='TIN THẬT', dieu=[
        ('Thế chấp', 'NHÀ ĐẢM BẢO CHO KHOẢN VAY'), ('Không trả được nợ', 'NGÂN HÀNG XỬ LÝ NHÀ'), ('Trong vụ án', '28 TÀI SẢN BỊ THẾ CHẤP')]),
      say=("Thế chấp là dùng nhà làm vật bảo đảm cho khoản vay, không trả được nợ thì ngân hàng được xử lý căn nhà. "
           "Hai mươi tám tài sản trong số đó bị đem thế chấp ngân hàng.")),
 D3('pk', TUNG, HOA, 'ĐÊM THỨ SÁU · NHÀ BÀ HÒA', ('"CÔNG TY MẸ GỬI', 'CÓ GIỐNG THẾ NÀY KHÔNG?"'),
    ("Bà Hòa xua tay: công ty của mẹ khác, người ta trả lãi đều, có giấy tờ đàng hoàng. "
     "Tùng hỏi lại: thế bản nháp thứ Hai mẹ ký, mẹ đọc hết chưa? Bà bảo chưa, chữ nhỏ quá.")),
 # ---- Chương 3
 dict(k='noti', ch='Chương 3 – Cú lật: ở nhờ trong nhà mình', cap=('19/6/2024: NGÂN HÀNG ĐẾN NHÀ', 'GỌI ÔNG BÀ LÀ NGƯỜI Ở NHỜ'), cols=CR, moc=True, noti=dict(gio='22:10', ngay='Thứ Sáu 4/12', items=[
        ('Tin tức', 'Tóm tắt theo Tuổi Trẻ · 4/12/2026', 'Ngày 19/6/2024, nhân viên ngân hàng đến nhà, nói ông bà đang ở nhờ trong nhà của ngân hàng', R_),
        ('Tin tức', 'Tóm tắt theo Tuổi Trẻ · 4/12/2026', 'Ông khẳng định chưa từng bán nhà', V_)]),
      say=("Rồi Tùng thấy cú lật. "
           "Năm hai nghìn không trăm hai mươi tư, ngân hàng đến nhà, nói ông bà đang ở nhờ trong nhà của ngân hàng.")),
 dict(k='giay', cap=('TRÊN GIẤY: ĐÃ NHẬN 2 TỶ', 'ÔNG NÓI: CHỈ LÀ CON SỐ'), cols=CR, moc=True, giay=dict(
        tieu_de='LỜI KHAI CỦA BỊ HẠI TẠI TÒA', so='Tuổi Trẻ 4/12/2026 · Tiền Phong 3/12/2026', dau='TIN THẬT', dieu=[
        ('Hợp đồng chuyển nhượng', 'KÝ NGÀY 23/2/2018'), ('Tiền lãi 2 năm đầu', 'KHOẢNG 1 TỶ, ĐẦU TƯ LẠI'), ('Danh sách bị hại ghi', 'ĐÃ NHẬN 2 TỶ'), ('Ông nói', 'CHỈ LÀ HỢP ĐỒNG GIẢ CÁCH')]),
      say=("Danh sách bị hại ghi ông đã nhận hai tỷ đồng, nhưng ông nói tiền lại đưa vào công ty, ông không cầm về. Ông bảo không hề bán nhà, tờ chuyển nhượng chỉ là hợp đồng giả cách. "
           "Trước tòa, ông xin: nếu không lấy lại được nhà, cho vợ chồng ông ở đó đến khi chết.")),
 dict(k='giay', cap=('HỢP ĐỒNG GIẢ CÁCH', 'BỘ LUẬT DÂN SỰ, ĐIỀU 124'), cols=CC, moc=True, giay=dict(
        tieu_de='GIAO DỊCH DÂN SỰ VÔ HIỆU DO GIẢ TẠO', so='Bộ luật Dân sự 2015 · theo Tạp chí Tòa án 9/8/2023', dau='LUẬT', dieu=[
        ('Ký giả để che giấu', 'MỘT GIAO DỊCH KHÁC'), ('Giao dịch giả', 'VÔ HIỆU'), ('Giao dịch bị che giấu', 'VẪN CÓ HIỆU LỰC')]),
      say=("Hợp đồng giả cách nghĩa là ký một tờ giấy để che một thỏa thuận khác. Bộ luật Dân sự, điều một trăm hai mươi tư, nói tờ giả ấy vô hiệu, tức coi như không có giá trị. "
           "Nhưng muốn tòa tuyên như vậy, phải đi kiện và có chứng cứ, mà trong lúc chờ, sổ đỏ có thể đã nằm ở ngân hàng.")),
 D3('pk', HOA, TUNG, 'ĐÊM THỨ SÁU · NHÀ BÀ HÒA', ('"MẸ KÝ CHO ĐỦ THỦ TỤC THÔI', 'MẸ CHỈ CHO MƯỢN SỔ"'),
    ("Bà Hòa im lặng một lúc rồi nói: mẹ ký mấy tờ cho đủ thủ tục thôi, mẹ chỉ cho mượn sổ. "
     "Tùng nhìn ra cửa. Ông bà ở phiên tòa kia chắc cũng từng nghĩ y như mẹ."), nguoc=True),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Lần trước: Gia Lâm năm 2013', cap=('"NĂM 2013 Ở GIA LÂM', 'CÓ NĂM NHÀ Y HỆT"'), cols=CC, moc=True, call=dict(ten='Ông Lâm', phu='Đang gọi', mau=G_, loi=[
        'Chuyện này không mới đâu cháu', 'Gia Lâm năm 2013 có năm nhà', 'Ký giấy tờ để vay tiền']),
      say=("Sáng thứ Bảy, Tùng gọi ông Lâm, người cùng phố với mẹ. Ông kể một vụ ở Gia Lâm. Ông Lâm là hư cấu, số năm ấy là thật.")),
 dict(k='giay', short=True, cap=('VAY 150 TRIỆU, KÝ BÁN ĐẤT', 'TÒA TUYÊN PHÁT MÃI 5 HỘ'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC: GIA LÂM, HÀ NỘI, NĂM 2013', so='VnEconomy 4/10/2013', dau='LẦN TRƯỚC', dieu=[
        ('Ông T. vay', '150 TRIỆU ĐỒNG'), ('Ký chuyển nhượng', 'THỬA 233 M² NHÀ ĐANG Ở'), ('Ngân hàng định giá', 'HƠN 1,2 TỶ'), ('27/9/2013, tòa tuyên', 'PHÁT MÃI TÀI SẢN 5 HỘ')]),
      say=("Một người dân ở Gia Lâm cần vay một trăm năm mươi triệu đồng. Người cho vay đề nghị ông ký hợp đồng chuyển nhượng mảnh đất hai trăm ba mươi ba mét vuông nhà đang ở. "
           "Họ sang tên rồi đem thế chấp ngân hàng.")),
 dict(k='bignum', anh=HN, cap=('NHÀ ĐƯỢC ĐỊNH GIÁ', 'GẤP KHOẢNG 8 LẦN KHOẢN VAY'), cols=CR, moc=True,
      value=8, fmt='{:.0f}', unit=' LẦN', top='NGÂN HÀNG ĐỊNH GIÁ 1,208 TỶ SO VỚI KHOẢN VAY 150 TRIỆU · EM TỰ TÍNH',
      sub='VnEconomy 4/10/2013 · Gia Lâm, Hà Nội', col=R_,
      say=("Ngân hàng định giá mảnh đất hơn một tỷ hai trăm triệu đồng, gấp khoảng tám lần khoản vay.")),
 dict(k='giay', cap=('27/9/2013, TÒA SƠ THẨM', 'TUYÊN PHÁT MÃI NHÀ 5 HỘ'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC: GIA LÂM, HÀ NỘI, NĂM 2013', so='VnEconomy 4/10/2013', dau='LẦN TRƯỚC', dieu=[
        ('Công ty người cho vay', 'NGỪNG HOẠT ĐỘNG'), ('27/9/2013, tòa sơ thẩm', 'TUYÊN PHÁT MÃI TÀI SẢN 5 HỘ')]),
      say=("Công ty của người cho vay ngừng hoạt động. Tháng Chín năm hai nghìn không trăm mười ba, tòa sơ thẩm tuyên phát mãi, tức bán tài sản để trả nợ, nhà của năm hộ.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: người ký nghĩ chuyện khác', V_), ('Giống: sổ bị đem thế chấp', V_), ('Khác: 2013 là đi vay tiền', R_), ('Khác: 2013 tòa sơ thẩm đã xử', G_)],
      say=("So với lần trước, hai điểm giống. Người ký đều nghĩ đó là chuyện khác, chỉ là vay hay cho mượn. Và sổ đều bị đem thế chấp ngân hàng. "
           "Hai điểm khác. Năm ấy người ký đi vay vì cần tiền, còn vụ năm nay người ký có nhà và muốn nhận lãi. "
           "Năm ấy tòa sơ thẩm, tức tòa xử lần đầu, đã tuyên phát mãi nhà. Còn vụ năm nay là án hình sự, tức xử tội phạm, đang xét xử, chưa có bản án.")),
 D3('cf', LAM, TUNG, 'SÁNG THỨ BẢY · QUÁN NƯỚC', ('"NGƯỜI TA KHÔNG LỪA BẰNG LỜI', 'MÀ BẰNG TỜ GIẤY"'),
    ("Ở quán nước, ông Lâm bảo Tùng: người ta không lừa bằng lời nói, mà bằng tờ giấy mình ký. "
     "Tùng phóng to ảnh bản nháp, vẫn chưa chắc hiểu đúng.")),
 # ---- Chương 5
 D3('vp', HUY, TUNG, 'CHIỀU CHỦ NHẬT · VĂN PHÒNG', ('"MẸ EM CÓ ĐANG', 'SẮP KÝ BÁN NHÀ KHÔNG ANH?"'),
    ("Chiều Chủ nhật, Tùng mang ảnh bản nháp đến văn phòng em. Anh hỏi: mẹ em có đang sắp ký bán nhà hay sao, anh? Em bảo cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, TUNG, 'CHI TIẾT 1 · DÒNG CHỮ IN ĐẬM', ('CHI TIẾT 1: "CHUYỂN NHƯỢNG"', 'NGHĨA LÀ BÁN'),
    ("Chi tiết một, dòng chữ in đậm đầu bản nháp: hợp đồng chuyển nhượng quyền sử dụng đất và tài sản gắn liền với đất. Chuyển nhượng nghĩa là bán. "
     "Sang tên xong, nhà đứng tên người kia, họ đem thế chấp ngân hàng được. "
     "Còn nếu chỉ là vay, giấy phải là hợp đồng thế chấp, nhà vẫn tên mình."), nguoc=True),
 D3('vp', HUY, ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · PHÒNG CÔNG CHỨNG', ('28 TÀI SẢN CỦA BỊ HẠI', 'ĐÃ ĐƯỢC CÔNG CHỨNG SANG TAY'),
    ("Nhiều người nghĩ có công chứng là an toàn. Công chứng chỉ xác nhận anh chị tự ký vào đúng tờ đó, không biết lời hứa ngoài giấy. "
     "Ủy quyền là giao cho người khác đứng ra làm thay chủ nhà. Trong vụ án, hai mươi tám tài sản của bị hại đã được chuyển nhượng hoặc ủy quyền sang tay người khác, qua năm công chứng viên, là người được Nhà nước giao chứng nhận hợp đồng.")),
 D3('vp', HUY, TUNG, 'CHI TIẾT 2 · Ô GIÁ TIỀN', ('CHI TIẾT 2: NHÀ 5 TỶ', 'GIẤY GHI 1 TỶ'),
    ("Chi tiết hai, ô giá tiền trên bản nháp ghi một tỷ đồng, trong khi chính công ty định giá nhà bà năm tỷ. Giá ghi chỉ bằng hai mươi phần trăm. "
     "Ở phiên tòa thật cũng vậy: thỏa thuận ghi năm tỷ, hợp đồng bán ghi một tỷ. Giá thấp bất thường là dấu hiệu tờ giấy không nói thật."), nguoc=True),
 D3('vp', HUY, ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · TIN BÁO TIỀN VỀ', ('CHI TIẾT 3: LÃI ĐÚNG NGÀY', 'LÀ ĐỂ TẠO NIỀM TIN'),
    ("Chi tiết ba, tiền lãi về đúng ngày ngay tháng đầu. Theo cáo buộc, thời gian đầu nhóm này trả gốc lãi đúng hạn, tặng cả tiền, vàng dịp lễ Tết để tạo niềm tin. "
     "Cặp vợ chồng ở phiên tòa nhận khoảng một tỷ đồng trong hai năm đầu, rồi đưa lại cả vào công ty.")),
 dict(k='checklist', anh=HN, cap=('LỜI GIẢI', 'ĐỌC TÊN GIẤY TRƯỚC TIỀN LÃI'), cols=CC, moc=True,
      items=[('Chuyển nhượng là bán, không mượn', V_), ('Giá ghi chỉ 20% giá trị nhà', V_), ('Lãi đều tháng đầu để tạo tin', V_)],
      say=("Ghép lại, câu hỏi đúng không phải lãi bao nhiêu, mà là tờ giấy mình ký tên là gì, ghi giá bao nhiêu, và ai đang giữ sổ.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho bà Hòa', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO SỔ ĐỎ CỦA BÀ HÒA'), cols=CC, moc=True,
      cards=[('KÝ TIẾP', 'Nhận lãi 500 triệu/năm', 'Có thể mất quyền với nhà'), ('KHÔNG KÝ, ĐÒI SỔ', 'Trả lại tiền lãi đã nhận', 'Giữ giấy biên nhận sổ'), ('ĐỔI ĐÚNG TÊN GIẤY', 'Vay thì ký thế chấp', 'Vẫn rủi ro nếu công ty vỡ nợ')],
      say=("Bà Hòa có ba con đường. Một, ký tiếp để nhận lãi, chấp nhận nhà có thể sang tên người khác. "
           "Hai, không ký, đòi lại sổ, trả lại số lãi đã nhận. "
           "Ba, nếu công ty thật sự cần vay, đòi ký đúng hợp đồng thế chấp, ghi đúng giá. Nhưng thế chấp cho công ty vay thì công ty vỡ nợ, ngân hàng vẫn xử lý nhà. Cụ thể từng nhà, anh chị hỏi luật sư hoặc công an phường.")),
 dict(k='chat', cap=('"MẸ KHÔNG KÝ NỮA', 'CHÁU TRẢ SỔ CHO CÔ"'), cols=CC, moc=True, chat=dict(ten='Cô tư vấn', tv='Đang hoạt động', gio='20:15', mau=V_, msgs=[
        ('me', 'Cô không ký hợp đồng chuyển nhượng đâu cháu'),
        ('me', 'Thứ Hai cô với con trai qua lấy lại sổ đỏ'),
        ('Cô tư vấn', 'Vâng cô, để cháu báo công ty ạ')]),
      say=("Tối Chủ nhật, bà Hòa nhắn cô tư vấn: cô không ký hợp đồng chuyển nhượng đâu, thứ Hai cô với con trai qua lấy lại sổ đỏ.")),
 dict(k='giay', cap=('KẾ HOẠCH SÁNG THỨ HAI', 'LẤY LẠI SỔ, KHÔNG KÝ GÌ THÊM'), cols=CC, moc=True, giay=dict(
        tieu_de='KẾ HOẠCH CỦA BÀ HÒA (VÍ DỤ GIẢ ĐỊNH)', so='Không phải tư vấn pháp lý', dau='VÍ DỤ', dieu=[
        ('Mang theo', 'GIẤY BIÊN NHẬN SỔ ĐỎ'), ('Trả lại', 'KHOẢNG 41,7 TRIỆU TIỀN LÃI'), ('Không ký', 'BẤT CỨ TỜ NÀO MỚI'), ('Không trả sổ', 'TRÌNH BÁO CÔNG AN')]),
      say=("Mang giấy biên nhận sổ đỏ, trả lại hơn bốn mươi mốt triệu tiền lãi, không ký thêm tờ nào. Nếu họ không trả sổ, đến công an phường trình báo.")),
 D3('pk', ('trang', 'noi', 'relief'), ('hung', 'noi', 'smile'), 'TỐI THỨ BA · NHÀ BÀ HÒA', ('SỔ ĐỎ ĐÃ VỀ', 'NẰM LẠI TRONG TỦ'),
    ("Tối thứ Ba, sổ đỏ đã về lại ngăn tủ. Bà Hòa mất khoản lãi hứa hẹn năm trăm triệu đồng mỗi năm. "
     "Nhưng căn nhà bà đáng năm tỷ, bằng gần sáu mươi năm lương hưu, vẫn đứng tên bà. Bà bảo: lãi mất thì thôi, nhà còn là được.")),
 dict(k='giay', ch='Phép thử cho nhà mình', cap=('PHÉP THỬ 5 PHÚT', 'MỞ TỦ, XEM BA THỨ'), cols=CC, moc=True, giay=dict(
        tieu_de='TỰ SOI GIẤY TỜ NHÀ ĐẤT', so='Em tự đặt mốc để soi', dau='VÍ DỤ', dieu=[
        ('Thứ 1', 'SỔ ĐỎ BẢN GỐC ĐANG Ở ĐÂU'), ('Thứ 2', 'TỜ GẦN NHẤT ĐÃ KÝ TÊN GÌ'), ('Thứ 3', 'GIÁ GHI CÓ ĐÚNG GIÁ NHÀ')]),
      say=("Phép thử năm phút. Mở tủ xem sổ đỏ bản gốc đang ở đâu, tờ gần nhất anh chị ký về căn nhà tên là gì, giá ghi có đúng giá nhà.")),
 dict(k='checklist', anh=HN, cap=('PHÉP THỬ 5 PHÚT', 'SỔ ĐỎ NHÀ MÌNH Ở ĐÂU?'), cols=CC, moc=True,
      items=[('A. Sổ gốc trong tủ nhà mình', G_), ('B. Thế chấp, mình là bên vay', V_), ('C. Người khác giữ, ký giấy lạ', R_)],
      say=("A, sổ gốc trong tủ nhà mình. B, đang thế chấp ở ngân hàng, đúng khoản vay của chính nhà mình. "
           "C, sổ đang ở tay người khác, và anh chị đã ký một tờ mà không nhớ tên. Bà Hòa suýt ở C. Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'SAU PHIÊN TÒA NÀY'), cols=CC, moc=True,
      items=[('Bản án sơ thẩm vụ án', V_), ('Số phận các căn nhà thế chấp', V_), ('Lời mời "cho mượn sổ" quanh mình', V_)],
      say=("Ba điều nên theo dõi. Một, bản án sơ thẩm của vụ án này. Hai, tòa xử lý thế nào các căn nhà đã bị thế chấp ngân hàng. "
           "Ba, những lời mời cho mượn sổ đỏ lấy lãi quanh anh chị.")),
 D3('cf', LAM, ('trang', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('LÃI CÓ THỂ MẤT', 'NHÀ THÌ KHÔNG ĐƯỢC MẤT'),
    ("Sáng hôm sau, ông Lâm hỏi bà Hòa lấy lại sổ chưa. Bà cười, bảo lấy rồi, giờ ai bảo ký gì, bà đọc tên tờ giấy trước, rồi mới nghe tiền lãi."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('TIỀN, NHÀ ĐẤT, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Giá cả, đất đai, vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần xem cùng?', 'Zalo 0365.188.286', 'Em đọc cùng anh chị')],
      say=("Tin vĩ mô mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Có tờ giấy nhà đất nào chưa rõ, anh chị nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'SỔ ĐỎ NHÀ MÌNH Ở ĐÂU?'), cols=CC,
      say=("Sổ đỏ nhà anh chị đang ở đâu? A, trong tủ nhà mình. B, đang thế chấp đúng khoản vay của nhà mình. Hay C, ở tay người khác? Nhà nào đang ở C, anh chị đã đọc tên tờ giấy mình ký chưa?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Cho Mượn Sổ Đỏ Lãi 500 Triệu/Năm, Giấy Ghi Bán Nhà 1 Tỷ?'
MT = ("Sổ đỏ nhà anh chị đang nằm ở đâu? Tại một vụ án lừa đảo huy động vốn đang xét xử ở Hà Nội, một cặp vợ chồng sống bằng lương hưu kể đã đưa sổ đỏ cho một công ty để nhận khoảng 500 triệu đồng mỗi năm, nhưng hồ sơ ghi họ đã ký hợp đồng chuyển nhượng căn nhà giá 1 tỷ đồng. Bà Hòa, 64 tuổi, cũng vừa cho mượn sổ đỏ và nhận lãi tháng đầu. Ba chi tiết, một lần trước (Gia Lâm 2013) và một phép thử 5 phút. Bà Hòa, Tùng, ông Lâm, cô tư vấn và công ty trong truyện là hư cấu; số liệu là thật. Video không nêu tên bị cáo, không phải tư vấn pháp lý cho từng trường hợp.\n\nNguồn số liệu:\n• Tuổi Trẻ 4/12/2026: vợ chồng bị hại sống bằng lương hưu; thỏa thuận hợp tác ghi giá trị nhà 5 tỷ, tương ứng 500 triệu lợi nhuận mỗi năm; hợp đồng chuyển nhượng ngày 23/2/2018 ghi 1 tỷ; 2 năm đầu nhận khoảng 1 tỷ nhưng đầu tư lại; danh sách bị hại ghi đã nhận 2 tỷ; ngày 19/6/2024 nhân viên ngân hàng đến nhà nói ông bà ở nhờ trong nhà của ngân hàng\n• Tiền Phong 3/12/2026: bị hại tự định giá căn nhà khoảng 6 tỷ năm 2018, cho rằng đây là hợp đồng giả cách\n• Tạp chí Tòa án nhân dân 30/11/2026: TAND TP. Hà Nội xét xử từ 1/12/2026, dự kiến đến 14/12; 29 bị cáo; cáo buộc chiếm đoạt hơn 8.459 tỷ đồng; triệu tập 10.123 bị hại\n• Báo Đầu tư 1/12/2026: thời gian đầu trả gốc, lãi đúng hạn, tặng tiền, vàng dịp lễ Tết để tạo niềm tin; 37 nhà đầu tư góp 60 bất động sản, giá trị thỏa thuận 815 tỷ; 28 tài sản đem thế chấp ngân hàng; 28 tài sản của bị hại được chuyển nhượng hoặc ủy quyền cho 3 công ty, 7 cá nhân, qua 5 công chứng viên\n• Bộ luật Dân sự 2015 Điều 124 (theo Tạp chí Tòa án nhân dân 9/8/2023): giao dịch giả tạo nhằm che giấu giao dịch khác thì vô hiệu, giao dịch bị che giấu vẫn có hiệu lực\n• Lần trước – VnEconomy 4/10/2013: một người dân Gia Lâm vay 150 triệu, ký hợp đồng chuyển nhượng thửa đất 233 m²; bên cho vay sang tên, thế chấp ngân hàng, được định giá 1,208 tỷ; ngày 27/9/2013 TAND TP. Hà Nội tuyên phát mãi tài sản của 5 hộ ở Gia Lâm, Đông Anh, Sóc Sơn\n• Em tự tính: 8.459 tỷ ÷ 10.123 ≈ 836 triệu (chia đều, không phải mức thiệt hại của từng người); 1 tỷ ÷ 5 tỷ = 20%; 1,208 tỷ ÷ 150 triệu ≈ 8 lần. Ví dụ giả định nhà bà Hòa: nhà 5 tỷ, lãi hứa 500 triệu/năm ≈ 41,7 triệu/tháng; lương hưu giả định 7 triệu/tháng nên một tháng lãi ≈ 6 tháng lương hưu; 836 triệu ≈ 10 năm lương hưu; nhà 5 tỷ ≈ 60 năm lương hưu. Mốc A/B/C là mốc tự đặt để soi.\n\nGiá cả, đất đai, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\nCó giấy tờ nhà đất chưa rõ, muốn đọc cùng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-12', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 12/12 đã đủ thì chuyển 13/12 hoặc kho dự phòng',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['cho mượn sổ đỏ', 'hợp đồng giả cách', 'hợp đồng chuyển nhượng', 'hợp đồng thế chấp', 'lừa đảo huy động vốn', 'mất nhà vì sổ đỏ', 'công chứng nhà đất', 'Điều 124 Bộ luật Dân sự', 'người hưu trí', 'chứng khoán Huy Nguyễn'],
    bia_hook=['NHẬN 500TR/NĂM', 'MẤT NHÀ???'], badge='VỤ ÁN ĐANG XỬ HÀ NỘI', bia_anh=HN,
    bia_hook_b=['SỔ ĐỎ NHÀ MÌNH', 'ĐANG Ở ĐÂU?'], badge_b='CHO MƯỢN SỔ LẤY LÃI',
    bia_hook_c=['THÀNH NGƯỜI', 'Ở NHỜ NHÀ MÌNH'], badge_c='KÝ NHẦM MỘT TỜ???',
    reel_hook='MƯỢN SỔ ĐỎ: LÃI 500 TRIỆU|GIẤY GHI BÁN 1 TỶ???',
    fb_post=("Một vụ án đang xét xử ở Hà Nội: vợ chồng hưu trí đưa sổ đỏ cho một công ty để nhận khoảng 500 triệu đồng mỗi năm, nhưng hồ sơ ghi họ đã ký hợp đồng chuyển nhượng căn nhà giá 1 tỷ (Tuổi Trẻ 4/12/2026).\n👉 Năm 2024 nhân viên ngân hàng đến nhà, gọi ông bà là người ở nhờ\n👉 Vụ án: 29 bị cáo, hơn 10.000 bị hại, cáo buộc chiếm đoạt hơn 8.459 tỷ đồng (Tạp chí Tòa án)\nSổ đỏ nhà anh chị đang nằm ở đâu?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: CHO MƯỢN SỔ ĐỎ LẤY LÃI (NV1 6/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
