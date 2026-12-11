# -*- coding: utf-8 -*-
# NV1 12/12/2026 01:05 – VIDEO DÀI kênh chính "Trấu từng 40 đồng, nay hơn 1.000 đồng/kg: ai được lợi?" (KEY CH1612VT, đăng 16/12/2026 20:00)
# Lý do chọn: xu hướng YouTube tuần (phóng sự vỏ trấu VTV8) -> góc TÚI TIỀN: phụ phẩm lúa gạo thành tiền, ai giữ được phần tiền ấy. Không chép phóng sự.
# Nguồn (đã mở trang gốc 12/12/2026):
#  - Người Lao Động 6/10/2025 ("Tạo năng lượng sạch từ trấu"): khảo sát Viện NC Phát triển ĐBSCL (ĐH Cần Thơ) 108 nhà máy xay xát ở Cần Thơ, An Giang:
#    "Giá trấu khi đó dao động 40-170 đồng/kg - nay đã hơn 1.000 đồng, tùy theo địa phương và thời điểm trong năm"; 100 kg lúa cho 20 kg trấu -> ĐBSCL khoảng 5 triệu tấn trấu/năm;
#    khoảng 50% trấu ở nhà máy xay được bán làm chất đốt dân dụng, phân bón; Nhà máy Điện sinh khối Hậu Giang 20 MW cần khoảng 117.000 tấn trấu/năm;
#    chất đốt ép từ trấu "chi phí lại rẻ hơn dầu diesel 50%, rẻ hơn than đá 40%" (lời bài báo).
#  - Kinh tế Chứng khoán 23/4/2025: giá trấu tăng 200 đồng, 900–1.150 đồng/kg. The Investor 15/7/2025: năm 2023 giá viên nén rơi dưới giá vốn.
#  - Nhân Dân 25/4/2025: Nhà máy Điện sinh khối Hậu Giang ở thị xã Long Mỹ (Hậu Giang cũ, nay thuộc Cần Thơ), khoảng 117,6 nghìn tấn trấu/năm.
#  - Nhân Dân 13/8/2024 (Cục Trồng trọt): cả nước khoảng 45 triệu tấn rơm, 8–9 triệu tấn trấu mỗi năm.
#  - VOV 19/10/2026: ĐBSCL khoảng 24 triệu tấn rơm rạ/năm; khảo sát 2023–2024 khoảng 66% rơm chưa được thu gom, tái sử dụng; rơm thu gom bán gần 1.000 đồng/kg.
#  - VnEconomy 23/11/2026 (Forest Trends, số Hải quan): VIÊN NÉN GỖ xuất khẩu 2022: 4,9 triệu tấn – 787,1 triệu USD; 2023: 4,7 triệu tấn – 679,6 triệu USD;
#    2024: 6,0 triệu tấn – 805,2 triệu USD; 2025: 8,3 triệu tấn – 1,212 tỷ USD; 9T/2026: 5,9 triệu tấn – 874,5 triệu USD, giá bình quân 148,3 USD/tấn (+1,5%);
#    Nhật khoảng 4,4 triệu tấn (74,4% lượng), 153 USD/tấn (+3,1%); Hàn Quốc 786,7 nghìn tấn, 114,2 USD/tấn (-12,7%), quý 3 lượng giảm hơn 9,5%, giá trị giảm 17%;
#    nguyên liệu phụ thuộc mùn cưa, dăm bào; khó đáp ứng FSC, PEFC, SBP, EUDR.
#  - Nhà đầu tư 22/11/2026: 9T/2026 viên nén khoảng 5,9 triệu tấn (-2,2%), 874,5 triệu USD (-0,7%).
#  - Lần trước – VnEconomy 7/12/2023: năm 2022 viên nén xuất khẩu 4,9 triệu tấn, 790 triệu USD, lượng +30%, giá trị +67% so 2021;
#    11 tháng 2023: 597 triệu USD, -14%; người mua bắt đầu đòi bằng chứng nguồn gốc; Hàn Quốc mua thêm từ nguồn khác (có Nga).
#  - VietNamNet 23/1/2026: năm 2024 Nhật Bản và Hàn Quốc chiếm 94% viên nén xuất khẩu.
# Em tự tính: 787,1 -> 679,6 triệu USD = -13,7% (nói "giảm gần 14%"); 1.212 / 805,2 = +50,5% (nói "tăng khoảng một nửa");
#   ví dụ giả định nhà máy chú Sáu: xay 3.000 tấn lúa/năm x 20% = 600 tấn trấu; giá cũ 40 đồng/kg -> 24 triệu đồng; giá nay 1.000 đồng/kg -> 600 triệu đồng;
#   lò sấy tự đốt một nửa (giả định) -> bán 300 tấn = 300 triệu/năm = 25 triệu mỗi tháng.
# KHÔNG dùng: số "xuất khẩu viên nén trấu" (không tìm thấy số chính thức riêng cho trấu); giá trấu 2026 (bảng giá lúa gạo 12/2026 chỉ có tấm, cám – không có trấu).
# Chú Sáu, Diễm, anh Tâm là nhân vật hư cấu; số nhà máy chú Sáu là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH").
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261212_0105'
KEY = 'CH1612VT'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='giay', ch='Mở đầu', cap=('TRẤU TỪNG 40 ĐỒNG MỘT KÝ', 'NĂM 2025: HƠN 1.000 ĐỒNG'), cols=CC, giay=dict(
        tieu_de='GIÁ TRẤU Ở NHÀ MÁY XAY ĐBSCL', so='Khảo sát Viện NC Phát triển ĐBSCL, theo Người Lao Động 6/10/2025', dau='TIN THẬT', dieu=[
        ('Khảo sát trước đây (báo không ghi năm)', '40–170 ĐỒNG/KG'), ('Báo viết tháng 10/2025', 'HƠN 1.000 ĐỒNG/KG'), ('Tùy theo', 'ĐỊA PHƯƠNG, THỜI ĐIỂM')]),
      say=("Nhà anh chị đã bao giờ đốt bỏ một thứ mà về sau người ta trả tiền để mua chưa? "
           "Ở miền Tây, trấu ở nhà máy xay lúa từng chỉ bốn mươi đến một trăm bảy mươi đồng một ký, nhiều nơi đem đốt hoặc đổ xuống sông. "
           "Tháng mười năm ngoái, báo Người Lao Động viết, giá đã hơn một nghìn đồng một ký.")),
 dict(k='noti', cap=('VIÊN NÉN XUẤT KHẨU 2025', 'HƠN 1,2 TỶ USD'), cols=CR, noti=dict(gio='19:40', ngay='Thứ Bảy 5/12', items=[
        ('Tin tức', 'Tóm tắt theo VnEconomy · 23/11/2026', 'Năm 2025 xuất khẩu viên nén đạt 8,3 triệu tấn, hơn 1,2 tỷ USD', V_),
        ('Zalo', 'Anh Tâm thương lái', 'Chú Sáu ơi, mai con ghé bàn chuyện trấu nha', G_)]),
      say=("Còn viên nén, thứ chất đốt ép thành từng viên nhỏ, năm ngoái xuất khẩu hơn một tỷ hai trăm triệu đô la Mỹ. Số liệu theo VnEconomy. "
           "Chú Sáu, chủ một nhà máy xay nhỏ ở Cần Thơ, đọc tin ấy đúng lúc thương lái nhắn tới. "
           "Nhưng tờ báo tỷ đô ấy có một chữ chú đọc sót. Cuối phim em gửi anh chị một phép thử năm phút để tự soi túi tiền nhà mình.")),
 D3('pk', ('cuong', 'dienthoai', 'smile'), ('trang', 'noi', 'worried'), 'TỐI THỨ BẢY · NHÀ CHÚ SÁU', ('NHÀ MÁY XAY NHỎ', 'CÓ THÊM LÒ SẤY LÚA'),
    ("Em, Huy Nguyễn, kể anh chị nghe chuyện nhà chú Sáu. Chú năm mươi tám tuổi, ba mươi năm xay lúa ven sông, sau nhà có thêm cái lò sấy. "
     "Con gái chú, Diễm, làm ở phòng tín dụng một ngân hàng trong thành phố, cuối tuần mới về. Tối đó, chú khoe con tờ báo tỷ đô.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Câu "hàng đi Hàn" của anh Tâm', V_), ('2. Cái lò sấy sau nhà', V_), ('3. Đống rơm cháy ngoài đồng', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, câu anh Tâm thương lái nói: hàng đi Hàn. "
           "Hai, cái lò sấy lúa sau nhà chú Sáu. Ba, đống rơm hàng xóm đốt ngoài đồng chiều hôm ấy.")),
 # ---- Chương 1
 D3('cf', ('hung', 'noi', 'smile'), ('cuong', 'noi', 'smile'), 'SÁNG CHỦ NHẬT · QUÁN CÀ PHÊ', ('"CHÚ ÉP VIÊN ĐI', 'CON BAO HẾT"'),
    ("Sáng Chủ nhật, anh Tâm hẹn chú ở quán cà phê đầu bến. Anh Tâm nói: chú mua cái máy ép viên đi, ép bao nhiêu con bao hết, hàng đi Hàn. "
     "Anh đưa luôn tờ hợp đồng một năm, giá chốt cứng. Chú Sáu về nhà, mắt sáng rỡ."), ch='Chương 1 – Lời mời ở quán cà phê'),
 dict(k='giay', cap=('TRẤU NHÀ CHÚ SÁU', 'TỪ 24 TRIỆU LÊN 600 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='TRẤU NHÀ MÁY CHÚ SÁU (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · 100 kg lúa ra 20 kg trấu (Người Lao Động 6/10/2025)', dau='VÍ DỤ', dieu=[
        ('Lúa xay mỗi năm', '3.000 TẤN'), ('Trấu ra', '600 TẤN'), ('Lấy mức thấp nhất 40 đồng/kg', '24 TRIỆU'), ('Giá 2025: 1.000 đồng/kg', '600 TRIỆU')]),
      say=("Em giả định nhà máy chú xay ra sáu trăm tấn trấu trong một năm. "
           "Lấy mức giá thấp nhất ngày trước, đống trấu ấy chỉ đáng hai mươi tư triệu đồng.")),
 D3('pk', ('trang', 'noi', 'worried'), ('cuong', 'noi', 'smile'), 'TRƯA CHỦ NHẬT · NHÀ CHÚ SÁU', ('"BA ĐỊNH VAY', 'MUA MÁY ÉP HẢ?"'),
    ("Theo giá năm ngoái, cũng đống trấu ấy đáng sáu trăm triệu đồng. Trưa đó, chú bảo Diễm: ba định vay ngân hàng chừng một tỷ đồng mua máy ép. Con xem giùm ba hồ sơ vay. "
     "Diễm không trả lời ngay. Chị chỉ nói: ba để con đọc kỹ hợp đồng đã."), nguoc=True),
 # ---- Chương 2
 dict(k='bars', ch='Chương 2 – Thứ từng bị đổ xuống sông', anh=HCM, cap=('VIÊN NÉN XUẤT KHẨU', '2025 TĂNG KHOẢNG MỘT NỬA'), cols=CC, moc=True,
      top='VIÊN NÉN XUẤT KHẨU, TRIỆU USD · FOREST TRENDS, THEO VNECONOMY 23/11/2026',
      bars=[('Năm 2023', 679.6, X_, '679,6 triệu'), ('Năm 2024', 805.2, X_, '805,2 triệu'), ('Năm 2025', 1212, G_, '1.212 triệu')],
      say=("Viên nén lớn cỡ nào? Theo số liệu Hải quan do nhóm nghiên cứu Forest Trends tổng hợp, năm ngoái Việt Nam xuất hơn tám triệu tấn viên nén, tăng khoảng một nửa về tiền so với năm trước. "
           "Hai năm liền, con số đi lên.")),
 dict(k='noti', cap=('NHẬT MUA 74,4%', 'LƯỢNG VIÊN NÉN 9 THÁNG'), cols=CC, moc=True, noti=dict(gio='06:30', ngay='Thứ Hai 7/12', items=[
        ('Tin tức', 'Tóm tắt theo VnEconomy · 23/11/2026', '9 tháng 2026: Nhật Bản nhập khoảng 4,4 triệu tấn, chiếm 74,4% lượng viên nén xuất khẩu', V_),
        ('Tin tức', 'Tóm tắt theo VietNamNet · 23/1/2026', 'Năm 2024, Nhật Bản và Hàn Quốc chiếm 94% viên nén xuất khẩu', X_)]),
      say=("Sáng thứ Hai, chú Sáu đọc tiếp. Khách lớn nhất là Nhật Bản, chiếm bảy mươi tư phẩy bốn phần trăm lượng viên nén chín tháng qua. "
           "Cộng thêm Hàn Quốc, hai nước gần như mua trọn, anh chị xem trên thẻ. Họ đốt viên nén trong nhà máy điện, thay cho than.")),
 dict(k='giay', cap=('CẢ NƯỚC MỖI NĂM', '8–9 TRIỆU TẤN TRẤU'), cols=CC, moc=True, giay=dict(
        tieu_de='PHỤ PHẨM LÚA GẠO MỖI NĂM', so='Cục Trồng trọt, theo Nhân Dân 13/8/2024 · VOV 19/10/2026', dau='TIN THẬT', dieu=[
        ('Rơm cả nước', 'KHOẢNG 45 TRIỆU TẤN'), ('Trấu cả nước', '8–9 TRIỆU TẤN'), ('Rơm riêng ĐBSCL', 'KHOẢNG 24 TRIỆU TẤN')]),
      say=("Lúa gạo còn để lại bao nhiêu phụ phẩm? Theo Cục Trồng trọt, cả nước có khoảng bốn mươi lăm triệu tấn rơm và từ tám triệu đến chín triệu tấn trấu trong một năm. "
           "Phụ phẩm là phần còn lại sau khi lấy hạt gạo, như vỏ trấu, rơm rạ.")),
 dict(k='noti', cap=('NHÀ MÁY ĐIỆN TRẤU', 'CẦN 117.000 TẤN MỘT NĂM'), cols=CC, moc=True, noti=dict(gio='12:10', ngay='Thứ Hai 7/12', items=[
        ('Tin tức', 'Tóm tắt theo Người Lao Động · 6/10/2025', 'Nhà máy Điện sinh khối Hậu Giang 20 MW cần khoảng 117.000 tấn trấu mỗi năm', G_),
        ('Tin tức', 'Tóm tắt theo Người Lao Động · 6/10/2025', 'Khoảng 50% trấu ở nhà máy xay được bán làm chất đốt, phân bón', V_)]),
      say=("Ngay ở Long Mỹ, thuộc Hậu Giang cũ, nay là Cần Thơ, nhà máy điện đốt trấu công suất hai mươi megawatt cần khoảng một trăm mười bảy nghìn tấn trấu một năm. "
           "Khảo sát ở các nhà máy xay cho thấy khoảng một nửa lượng trấu đã được bán làm chất đốt và phân bón. "
           "Điều này nghĩa là gì với túi tiền anh chị? Thứ từng phải trả công chở đi đổ, giờ có người tranh mua.")),
 D3('pk', ('cuong', 'noi', 'smile'), ('trang', 'noi', 'worried'), 'TỐI THỨ HAI · NHÀ CHÚ SÁU', ('"TRẤU GIỜ LÀ VÀNG', 'CON CÒN LO GÌ?"'),
    ("Tối thứ Hai, chú gọi video cho Diễm: trấu giờ là vàng rồi con, còn lo gì. "
     "Diễm cười, nhưng chị vẫn mở lại bài báo tỷ đô, đọc chậm từng dòng. Chị dừng ở một chữ nhỏ ngay đầu bảng số.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Cú lật: chữ nhỏ trong bài báo', cap=('CON SỐ TỶ ĐÔ', 'LÀ VIÊN NÉN GỖ'), cols=CR, moc=True, giay=dict(
        tieu_de='VIÊN NÉN XUẤT KHẨU · ĐỌC KỸ CHỮ NHỎ', so='Forest Trends, theo VnEconomy 23/11/2026', dau='TIN THẬT', dieu=[
        ('Loại hàng trong bảng số', 'VIÊN NÉN GỖ'), ('Nguyên liệu chính', 'MÙN CƯA, DĂM BÀO'), ('Số riêng cho viên nén trấu', 'EM CHƯA TÌM THẤY')]),
      say=("Chữ nhỏ ấy là chữ gỗ. Con số hơn một tỷ đô la Mỹ là viên nén gỗ, nguyên liệu chủ yếu là mùn cưa, dăm bào từ xưởng gỗ. "
           "Em tìm kỹ mà chưa thấy số chính thức nào đếm riêng viên nén làm từ trấu. Trấu có người mua thật, nhưng tỷ đô kia không phải của trấu.")),
 dict(k='bignum', short=True, anh=HN, cap=('9 THÁNG 2026', 'VIÊN NÉN GẦN ĐI NGANG'), cols=CR, moc=True,
      value=-0.7, fmt='{:,.1f}', unit='%', top='GIÁ TRỊ VIÊN NÉN XUẤT KHẨU 9 THÁNG 2026 SO VỚI CÙNG KỲ',
      sub='Lượng khoảng 5,9 triệu tấn, giảm 2,2% · Forest Trends, theo Nhà đầu tư 22/11/2026', col=R_,
      say=("Cú lật thứ hai. Sau năm tăng vọt, chín tháng năm nay viên nén gần như đi ngang. Lượng giảm hai phẩy hai phần trăm, tiền thu về giảm nhẹ. "
           "Báo VnEconomy còn nói có tình trạng doanh nghiệp hạ giá bán để giành đơn hàng.")),
 D3('cf', ('trang', 'noi', 'worried'), ('cuong', 'noi', 'worried'), 'SÁNG THỨ BA · QUÁN CÀ PHÊ', ('"CON KHÔNG CẢN BA', 'CON CHỈ HỎI KỸ"'),
    ("Sáng thứ Ba, Diễm xin nghỉ nửa buổi, về ngồi với ba ở quán cà phê. Chị nói: con không cản ba, con chỉ hỏi kỹ như hỏi mọi khách vay. "
     "Chú Sáu im một lúc, rồi kể chuyện cái Tết năm nào nhà mình đổ cả ghe trấu xuống sông.")),
 # ---- Chương 4
 dict(k='bars', ch='Chương 4 – Lần trước: viên nén năm 2022', anh=HCM, cap=('2022 TĂNG 67%', '2023 QUAY ĐẦU GIẢM'), cols=CR, moc=True,
      top='VIÊN NÉN GỖ XUẤT KHẨU, TRIỆU USD · FOREST TRENDS, THEO VNECONOMY 23/11/2026',
      bars=[('Năm 2022', 787.1, G_, '787,1 triệu'), ('Năm 2023', 679.6, R_, '679,6 triệu'), ('Năm 2024', 805.2, X_, '805,2 triệu')],
      say=("Lần trước viên nén sốt là năm hai nghìn không trăm hai mươi hai. Theo VnEconomy, năm ấy tiền xuất khẩu viên nén tăng sáu mươi bảy phần trăm. "
           "Sang năm sau, con số quay đầu, em tính ra giảm gần mười bốn phần trăm. Phải tới năm hai nghìn không trăm hai mươi tư mới lấy lại được mức cũ.")),
 dict(k='noti', cap=('NĂM 2023: NGƯỜI MUA', 'ĐÒI GIẤY NGUỒN GỐC'), cols=CC, moc=True, noti=dict(gio='21:05', ngay='Thứ Ba 8/12', items=[
        ('Tin tức', 'Tóm tắt theo VnEconomy · 7/12/2023', '11 tháng 2023: viên nén xuất khẩu 597 triệu USD, giảm 14%', R_),
        ('Tin tức', 'Tóm tắt theo VnEconomy · 7/12/2023', 'Người mua bắt đầu yêu cầu bằng chứng nguồn gốc nguyên liệu', V_)]),
      say=("Tối thứ Ba, Diễm gửi ba mẩu tin cũ. Mười một tháng năm hai nghìn không trăm hai mươi ba, viên nén chỉ thu về năm trăm chín mươi bảy triệu đô la Mỹ. "
           "Người mua lúc ấy cũng bắt đầu đòi giấy tờ chứng minh nguyên liệu lấy từ đâu.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: Nhật là khách lớn nhất', V_), ('Giống: đòi giấy nguồn gốc', V_), ('Khác: 2023 giảm 14%, nay ngang', G_), ('Khác: 2023 dưới vốn, nay +1,5%', G_)],
      say=("Hai điểm giống: cả năm ấy lẫn năm nay, Nhật Bản đều là khách mua viên nén lớn nhất. Và cả hai lần, người mua đều đòi giấy chứng minh nguồn gốc nguyên liệu. "
           "Hai điểm khác: năm ấy tiền xuất khẩu giảm khoảng mười bốn phần trăm, năm nay chín tháng gần đi ngang. "
           "Năm ấy, theo The Investor, giá rơi xuống dưới giá vốn, nhiều nhà sản xuất khốn đốn. Năm nay giá bình quân chín tháng còn nhích lên một phẩy năm phần trăm. Nghĩa là thị trường chưa sập, nhưng không phải chỗ nào cũng đang lên.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHIỀU THỨ TƯ · VĂN PHÒNG', ('"BA EM CÓ NÊN', 'VAY MUA MÁY ÉP?"'),
    ("Chiều thứ Tư, Diễm ghé văn phòng em. Chị hỏi: ba em có nên vay một tỷ mua máy ép không anh? "
     "Em nói em không quyết thay nhà chị được, em chỉ ghép lại ba chi tiết, theo thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHI TIẾT 1 · "HÀNG ĐI HÀN"', ('CHI TIẾT 1: VIÊN NÉN GỖ', 'SANG HÀN GIẢM 12,7%'),
    ("Chi tiết một, câu hàng đi Hàn. Chín tháng năm nay, giá bình quân viên nén gỗ bán sang Hàn Quốc giảm mười hai phẩy bảy phần trăm. "
     "Em chưa có giá riêng của viên nén trấu. Viên nén gỗ là chất đốt cùng loại, bán sang cùng thị trường Hàn Quốc, nên em xem giá của nó như cái nhiệt kế. "
     "Báo Người Lao Động cũng viết, nhiều đơn vị mua trấu ép thành củi bán sang Hàn Quốc, Nhật Bản."), nguoc=True),
 dict(k='noti', cap=('GIÁ VIÊN NÉN GỖ SANG HÀN', '114,2 USD MỘT TẤN'), cols=CR, moc=True, noti=dict(gio='15:20', ngay='Thứ Tư 9/12', items=[
        ('Tin tức', 'Tóm tắt theo VnEconomy · 23/11/2026', 'Viên nén gỗ sang Hàn Quốc 9 tháng 2026: giá bình quân 114,2 USD/tấn, giảm 12,7%', R_),
        ('Tin tức', 'Tóm tắt theo VnEconomy · 23/11/2026', 'Quý 3: lượng sang Hàn giảm hơn 9,5%, giá trị giảm 17%', R_)]),
      say=("Riêng quý ba, lượng sang Hàn giảm hơn chín phần trăm. Người bao tiêu chốt giá cứng cho chú, trong khi giá đầu ra bên Hàn đang giảm. Hợp đồng một năm thì năm sau tính lại giá. Còn khoản vay mua máy thì trả góp nhiều năm. "
           "Điều này nghĩa là gì với túi tiền anh chị? Khoản nợ dài mà đầu ra chỉ chắc trong một năm thì phần rủi ro nằm ở người đi vay.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 2 · CÁI LÒ SẤY', ('CHI TIẾT 2: TRẤU KHÔNG BÁN', 'CŨNG ĐANG LÀM RA TIỀN'),
    ("Chi tiết hai, cái lò sấy sau nhà. Lò ấy đang đốt chính trấu của chú. Ép hết thành viên đem bán thì lò sấy phải mua chất đốt khác. "
     "Nếu phải mua lại trấu cho lò sấy, giá cũng khoảng một nghìn đồng một ký. Trấu chú tự đốt cũng là tiền chú khỏi phải chi.")),
 dict(k='giay', cap=('PHẦN TRẤU CHÚ BÁN ĐƯỢC', 'KHOẢNG 25 TRIỆU MỖI THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='TRẤU NHÀ CHÚ SÁU, TÍNH LẠI (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · giá 1.000 đồng/kg', dau='EM TÍNH', dieu=[
        ('Trấu ra mỗi năm', '600 TẤN'), ('Lò sấy tự đốt (giả định)', 'MỘT NỬA, 300 TẤN'), ('Trấu còn bán được', '300 TẤN'), ('Thu thêm', '300 TRIỆU, 25 TRIỆU MỖI THÁNG')]),
      say=("Em giả định lò sấy đốt một nửa. Nửa còn lại bán thô, mỗi tháng chú thu thêm khoảng hai mươi lăm triệu đồng. "
           "Khoản ấy chú có ngay mà không cần vay đồng nào.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 3 · ĐỐNG RƠM CHÁY', ('CHI TIẾT 3: RƠM BÁN', 'GẦN 1.000 ĐỒNG/KG'),
    ("Chi tiết ba, đống rơm hàng xóm đốt ngoài đồng. Theo VOV, rơm thu gom có thể bán gần một nghìn đồng một ký. "
     "Vậy mà các khảo sát những năm gần đây cho thấy khoảng sáu mươi sáu phần trăm rơm ở đồng bằng chưa được thu gom. Tiền nằm ngay ngoài ruộng, không cần chờ tàu sang Hàn."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'TIỀN PHỤ PHẨM CÓ NHIỀU CỬA'), cols=CC, moc=True,
      items=[('Giá sang Hàn đang giảm', V_), ('Trấu tự đốt cũng là tiền', V_), ('Rơm: 2/3 chưa được gom', V_)],
      say=("Ghép lại, câu hỏi đúng không phải là trấu có thành tiền không, mà là tiền ấy đi qua mấy cửa, và nhà mình có đang dồn hết vào một cửa bằng tiền vay hay không. Vậy ai được lợi? Người được lợi chắc nhất là người bán nhiều mối, không ôm nợ.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho chú Sáu', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ MÁY CHÚ SÁU'), cols=CC, moc=True,
      cards=[('VAY MUA MÁY ÉP', 'Lời cao nếu giá giữ', 'Nợ dài, đầu ra 1 năm'), ('BÁN TRẤU THÔ', 'Hợp đồng ngắn, nhiều mối', 'Giữ phần cho lò sấy'), ('THÊM RƠM', 'Gom rơm cho bà con', 'Thêm một nguồn thu')],
      say=("Nhà chú Sáu có ba con đường. Một, vay mua máy ép: nếu giá giữ được thì lời cao, nhưng khoản nợ dài hơn hợp đồng. "
           "Hai, bán trấu thô theo hợp đồng ngắn, chia cho vài mối, giữ phần trấu cho lò sấy. "
           "Ba, thuê máy cuộn rơm cho bà con quanh xóm, thêm một nguồn thu không phụ thuộc giá bên Hàn.")),
 dict(k='chat', cap=('"BA CHƯA KÝ', 'BA HỎI THÊM 2 MỐI NỮA"'), cols=CC, moc=True, chat=dict(ten='Ba', tv='Đang hoạt động', gio='20:15', mau=G_, msgs=[
        ('Ba', 'Ba chưa ký hợp đồng của thằng Tâm'),
        ('Ba', 'Ba hỏi thêm hai mối mua trấu nữa rồi'),
        ('me', 'Dạ, giữ trấu cho lò sấy nha ba')]),
      say=("Tối thứ Năm, chú Sáu nhắn con gái: ba chưa ký hợp đồng của anh Tâm, ba hỏi thêm hai mối mua trấu nữa rồi. "
           "Diễm nhắn lại một dòng: giữ trấu cho lò sấy nha ba.")),
 D3('pk', ('cuong', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'TỐI THỨ BẢY · NHÀ CHÚ SÁU', ('KHÔNG ĐỐT, KHÔNG ĐỔ', 'CŨNG KHÔNG DỒN MỘT CỬA'),
    ("Tối thứ Bảy, Diễm về nhà. Chú Sáu đã gọi thêm cậu em họ có máy cuộn rơm, hẹn mùa tới đi gom cho cả xóm. "
     "Chú nói: hồi xưa đổ trấu xuống sông, giờ bán được rồi, thì đừng để cái nợ nó đổ ngược lên mình.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'KHOẢN THU THÊM DỰA MẤY CỬA?'), cols=CC, moc=True,
      items=[('A. Từ 3 nguồn trở lên', G_), ('B. 2 nguồn, chưa vay để mở rộng', V_), ('C. 1 người mua, tính vay thêm', R_)],
      say=("Phép thử cho nhà mình. Anh chị viết ra những khoản thu thêm ngoài lương, rồi xem mỗi khoản đến từ ai. "
           "A, từ ba nguồn trở lên, không nguồn nào chiếm quá một nửa. B, hai nguồn, chưa vay tiền để mở rộng. "
           "C, chỉ một người mua, mà đang tính vay thêm để làm lớn. Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo nhà mình.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN TẾT'), cols=CC, moc=True,
      items=[('Số viên nén cả năm 2026', V_), ('Giá viên nén sang Hàn Quốc', V_), ('Giá trấu, giá rơm ở địa phương', V_)],
      say=("Ba điều nên theo dõi. Một, số viên nén xuất khẩu cả năm nay khi có số Hải quan. "
           "Hai, giá viên nén bán sang Hàn Quốc có còn giảm. "
           "Ba, giá trấu, giá rơm ngay ở nhà máy xay và cánh đồng quanh nhà mình.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN CÀ PHÊ', ('TRẤU VẪN BÁN', 'NHƯNG BÁN NHIỀU MỐI'),
    ("Sáng Chủ nhật, anh Tâm ghé quán hỏi lại chuyện máy ép. Chú Sáu rót cà phê, nói: trấu chú vẫn bán cho con, bán phần của con thôi. "
     "Anh Tâm gãi đầu, rồi cười: vậy mùa tới con lấy thêm rơm nha chú."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('NÔNG SẢN, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Tin nông sản, vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin nông sản và vĩ mô em cập nhật mỗi ngày trên web chứng khoán Huy Nguyễn chấm com. Cần tính một khoản vay cho nhà mình, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'THU THÊM DỰA MẤY CỬA?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: khoản thu thêm nhà anh chị đang dựa vào mấy cửa? A, ba nguồn trở lên. B, hai nguồn và chưa vay. Hay C, một người mua mà đang tính vay thêm? "
           "Nhà nào chọn C thì kể em nghe nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Trấu Từng 40 Đồng, Năm 2025 Hơn 1.000 Đồng/kg: Ai Được Lợi?'
MT = ("Ở miền Tây, trấu ở nhà máy xay từng chỉ 40–170 đồng/kg (khảo sát trước đây), nhiều nơi đốt hoặc đổ xuống sông; tháng 10/2025 báo viết đã hơn 1.000 đồng/kg. Viên nén xuất khẩu năm 2025 vượt 1,2 tỷ USD. "
      "Chú Sáu, chủ một nhà máy xay nhỏ ở Cần Thơ, được thương lái mời vay tiền mua máy ép viên. Con gái chú làm ở phòng tín dụng ngân hàng thì hỏi lại từng chữ. "
      "Tiền phụ phẩm lúa gạo thật sự nằm ở đâu? Ba chi tiết, một lần trước (viên nén 2022–2023) và một phép thử 5 phút. "
      "Chú Sáu, Diễm, anh Tâm là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• Người Lao Động 6/10/2025 (khảo sát Viện Nghiên cứu Phát triển ĐBSCL, ĐH Cần Thơ, 108 nhà máy xay xát ở Cần Thơ, An Giang): giá trấu khi khảo sát (báo không ghi năm) 40–170 đồng/kg, nay hơn 1.000 đồng/kg tùy địa phương, thời điểm; 100 kg lúa cho khoảng 20 kg trấu; khoảng 50% trấu ở nhà máy xay được bán làm chất đốt dân dụng, phân bón; Nhà máy Điện sinh khối Hậu Giang 20 MW cần khoảng 117.000 tấn trấu/năm; nhiều đơn vị mua trấu ép thành củi bán sang Hàn Quốc, Nhật Bản\n"
      "• Kinh tế Chứng khoán 23/4/2025: giá trấu 900–1.150 đồng/kg\n"
      "• Nhân Dân 25/4/2025: Nhà máy Điện sinh khối Hậu Giang (thị xã Long Mỹ, Hậu Giang cũ – nay thuộc Cần Thơ) 20 MW, khoảng 117,6 nghìn tấn trấu/năm\n"
      "• The Investor 15/7/2025: năm 2023 giá viên nén xuất khẩu rơi xuống dưới giá vốn\n"
      "• Nhân Dân 13/8/2024 (Cục Trồng trọt): cả nước khoảng 45 triệu tấn rơm, 8–9 triệu tấn trấu mỗi năm\n"
      "• VOV 19/10/2026: ĐBSCL khoảng 24 triệu tấn rơm rạ/năm; khảo sát 2023–2024 khoảng 66% rơm chưa được thu gom, tái sử dụng; rơm thu gom bán gần 1.000 đồng/kg\n"
      "• VnEconomy 23/11/2026 (Forest Trends, số liệu Hải quan): viên nén gỗ xuất khẩu 2022: 787,1 triệu USD; 2023: 679,6 triệu USD; 2024: 6,0 triệu tấn – 805,2 triệu USD; 2025: 8,3 triệu tấn – 1,212 tỷ USD; 9 tháng 2026: 5,9 triệu tấn – 874,5 triệu USD; Nhật Bản 74,4% lượng; giá bình quân 9 tháng 148,3 USD/tấn (+1,5%); viên nén gỗ sang Hàn Quốc 114,2 USD/tấn (-12,7%; em dùng như nhiệt kế vì chưa có giá riêng viên nén trấu), quý 3 lượng giảm hơn 9,5%, giá trị giảm 17%; nguyên liệu chủ yếu mùn cưa, dăm bào; doanh nghiệp hạ giá giành đơn hàng\n"
      "• Nhà đầu tư 22/11/2026 (Forest Trends): 9 tháng 2026 viên nén khoảng 5,9 triệu tấn (-2,2%), 874,5 triệu USD (-0,7%)\n"
      "• VietNamNet 23/1/2026: năm 2024 Nhật Bản và Hàn Quốc chiếm 94% viên nén xuất khẩu\n"
      "• Lần trước – VnEconomy 7/12/2023: năm 2022 viên nén xuất khẩu tăng 67% về giá trị; 11 tháng 2023 đạt 597 triệu USD (-14%); người mua bắt đầu yêu cầu bằng chứng nguồn gốc nguyên liệu\n"
      "• Em tự tính: 787,1 → 679,6 triệu USD = giảm khoảng 13,7%; 1.212 ÷ 805,2 ≈ tăng 50,5%. Ví dụ giả định nhà máy chú Sáu: xay 3.000 tấn lúa/năm × 20% = 600 tấn trấu; lấy mức thấp nhất 40 đồng/kg = 24 triệu (mức 170 đồng = 102 triệu), theo giá 2025 1.000 đồng/kg = 600 triệu; lò sấy tự đốt một nửa (giả định), bán 300 tấn = 300 triệu/năm ≈ 25 triệu/tháng. Khoản vay 1 tỷ là giả định. "
      "Em không tìm thấy số xuất khẩu chính thức riêng cho viên nén trấu; số tỷ USD là viên nén gỗ. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Tin nông sản, vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính một khoản vay cho nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-16', gio_goi_y='20:00', gio='20:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 16/12 đã đủ thì chuyển 17/12 20:00 (đề dùng được tới khi có số viên nén cả năm 2026)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['vỏ trấu', 'giá trấu', 'viên nén trấu', 'viên nén gỗ xuất khẩu', 'phụ phẩm lúa gạo', 'rơm rạ', 'nhà máy xay lúa miền Tây', 'kinh tế tuần hoàn lúa gạo', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['TỪNG 40Đ/KÝ', '2025: >1.000Đ'], badge='GIÁ TRẤU MỖI KÝ', bia_anh=HCM,
    bia_hook_b=['VAY MUA MÁY ÉP', 'HAY BÁN TRẤU?'], badge_b='NHÀ MÁY XAY HỎI',
    bia_hook_c=['TỶ ĐÔ VIÊN NÉN', 'CÓ PHẦN TRẤU?'], badge_c='ĐỌC KỸ CHỮ NHỎ',
    reel_hook='TRẤU TỪNG 40 ĐỒNG MỘT KÝ|NĂM 2025 HƠN 1.000 ĐỒNG???',
    fb_post=("Trấu ở nhà máy xay miền Tây từng chỉ 40–170 đồng/kg, nay đã hơn 1.000 đồng/kg (khảo sát Viện NC Phát triển ĐBSCL, theo Người Lao Động).\n"
             "👉 Viên nén xuất khẩu năm 2025 vượt 1,2 tỷ USD (Forest Trends) – nhưng đọc kỹ chữ nhỏ\n👉 9 tháng 2026, viên nén gần đi ngang\n"
             "Tiền phụ phẩm lúa gạo thật sự nằm ở đâu?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: TRẤU TỪNG 40 ĐỒNG, NAY HƠN 1.000 ĐỒNG/KG (NV1 12/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
