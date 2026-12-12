# -*- coding: utf-8 -*-
# NV1 13/12/2026 01:01 – VIDEO DÀI kênh chính "GDP 2026 Dự Báo 9%, Đông Nam Á 5%: Sao Túi Mình Chưa Thấy?" (KEY CH1712GD, đăng 17/12/2026 07:00)
# Nguồn (đã mở trang gốc 13/12/2026):
#  - VietnamPlus 9/12/2026 11:06 (ADB, ADO tháng 12/2026): nâng dự báo tăng trưởng VN 2026 từ 7,8% (tháng 9) lên 9%; động lực "xuất khẩu tăng mạnh và đầu tư công gia tăng";
#    Đông Nam Á đang phát triển: nâng lên 5% cho cả 2026 và 2027; Trung Quốc 4,5% (2026). CafeF 9/12/2026 20:50 (theo Nhịp sống thị trường/MarketTimes): ADB dự báo VN 2027 8,2%;
#    WB nâng 2026 lên 9,2% (tháng 10 dự báo 7,4%); WB: "trên đà đạt tốc độ tăng trưởng cao nhất trong 3 thập kỷ".
#  - VietnamPlus 9/12/2026 14:54 (WB): 2027 8,6%, 2028 8,2%; DN FDI chiếm khoảng 80% tổng kim ngạch xuất khẩu, tăng 29,3% trong 9 tháng; xuất khẩu DN trong nước chỉ tăng 7,3%;
#    WB dự báo lạm phát bình quân có thể lên 5,5% năm 2027; tỷ lệ DN trong nước tham gia chuỗi cung ứng toàn cầu giảm từ 35% (2009) xuống 18% (2023).
#  - VietnamNet (EN) 9/12/2026 20:17: WB – tiền lương thực tế tăng khiêm tốn (modest); VietnamPlus (EN) 9/12/2026: WB – thêm việc làm chính thức trả lương tốt hơn và an sinh xã hội mạnh hơn sẽ nâng thu nhập hộ gia đình; WB khuyên nâng thu nhập khả dụng thực tế, cần nhiều DN trong nước đủ mạnh.
#  - VnExpress 3/10/2026 (Cục Thống kê): GDP quý III/2026 +9,95%, 9 tháng +9,01%; CPI bình quân 9 tháng +4,52%; vốn đầu tư thuộc ngân sách Nhà nước 9 tháng 661.800 tỷ, +19%, bằng 59,9% kế hoạch;
#    xuất khẩu 9 tháng 434,3 tỷ USD +24,5%; nhập siêu 9 tháng 19,42 tỷ USD.
#  - VietnamPlus 3/10/2026 (Cục Thống kê): thu nhập bình quân lao động quý III/2026 9,2 triệu/tháng, +823.800 đ (+9,9%); 9 tháng 9,1 triệu, +752.800 đ (+9,1%).
#  - Thanh Tra 10/10/2026: 9 tháng, nhóm nhà ở-điện nước-chất đốt-VLXD +6,68%, ăn uống và dịch vụ ăn uống +4,72%, giao thông +6,06%; 35,9% số hộ gặp sự kiện tiêu cực là do giá cả tăng cao (37,9% hộ có ít nhất 1 sự kiện).
#  - Thị trường Tài chính Tiền tệ 3/12/2026: CPI bình quân 11 tháng 2026 +4,44%; tháng 11 so cùng kỳ +3,14%.
#  - Lần trước – Cục Thống kê 29/12/2022: GDP 2022 ƯỚC +8,02% (số ước, sau điều chỉnh; GDP 2025 cũng 8,02% – Tuổi Trẻ 5/1/2026 – nên chỉ dùng 'lần báo đưa tin cao nhất từ 2011'), cao nhất giai đoạn 2011-2022; XK 2022 +10,6%; CPI bình quân 2022 +3,15%; xuất siêu 11,2 tỷ USD; lao động việc làm 2022 phục hồi tích cực.
#    Thị trường Tài chính Tiền tệ 19/1/2023: thu nhập bình quân lao động 2022 là 6,7 triệu/tháng, tăng 927 nghìn so năm trước; thị trường lao động mở cửa trở lại sau dịch.
# Em tự tính: thu nhập thực 9 tháng/2026 ≈ 1,091/1,0452 − 1 = 4,4%; 2022: 927 / (6.700 − 927) ≈ 16%.
#   Ví dụ giả định nhà Thịnh: lương 17 → 18 triệu từ tháng 1/2026 (+5,9%); giỏ chi tiêu 17 triệu × 4,44% (CPI bình quân 11 tháng) = 754.800 đ ≈ 755 nghìn; 1.000.000 − 754.800 = 245.200 đ ≈ 245 nghìn;
#   lương thực ≈ 1,0588/1,0444 − 1 ≈ 1,4%. (Ước tính thô: coi cả lương là giỏ chi tiêu bình quân.)
# Thịnh, Mai, bố anh Thịnh là nhân vật hư cấu; số nhà Thịnh là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH").
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261213_0101'
KEY = 'CH1712GD'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('KINH TẾ DỰ BÁO TĂNG 9%', 'TÚI NHÀ MÌNH TĂNG MẤY?'), cols=CR, noti=dict(gio='21:05', ngay='Thứ Tư 9/12', items=[
        ('Tin tức', 'Tóm tắt theo VietnamPlus · 9/12/2026', 'ADB nâng dự báo tăng trưởng kinh tế Việt Nam năm 2026 lên 9%', G_),
        ('Tin tức', 'Tóm tắt theo CafeF · 9/12/2026', 'World Bank nâng dự báo GDP năm 2026 của Việt Nam lên 9,2%', G_),
        ('Ngân hàng', 'Tin nhắn từ thứ Hai', 'Tài khoản lương: +18.000.000 đ. Lương tháng 11', X_)]),
      say=("Kinh tế cả nước được dự báo tăng chín phần trăm, vậy túi tiền nhà anh chị năm nay dày thêm được mấy phần trăm? "
           "Tối thứ Tư vừa rồi, Ngân hàng Phát triển châu Á, gọi tắt là ADB, nâng dự báo tăng trưởng của Việt Nam năm nay lên chín phần trăm. "
           "Cùng ngày, Ngân hàng Thế giới nâng từ bảy phẩy bốn phần trăm lên chín phẩy hai phần trăm, và nói Việt Nam đang trên đà tăng nhanh nhất ba thập kỷ.")),
 dict(k='bars', anh=HN, cap=('VIỆT NAM 9%', 'ĐÔNG NAM Á 5%'), cols=CR, top='DỰ BÁO TĂNG TRƯỞNG NĂM 2026 · ADB THÁNG 12/2026 (%)',
      bars=[('Việt Nam', 9.0, G_, '9'), ('Đông Nam Á', 5.0, V_, '5'), ('Trung Quốc', 4.5, X_, '4,5')],
      say=("Cùng báo cáo, ADB dự báo khu vực Đông Nam Á đang phát triển tăng năm phần trăm, Trung Quốc bốn phẩy năm phần trăm. "
           "Nghe rất sướng tai, nhưng có một anh nhân viên văn phòng ở Hà Nội, lương tăng một triệu từ đầu năm, mà cuối tháng vẫn chẳng thấy dư. Cuối phim em gửi anh chị một phép thử năm phút để tự soi.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'smile'), 'TỐI THỨ TƯ · CĂN HỘ THUÊ', ('CẢ NƯỚC TĂNG 9%', 'SAO NHÀ MÌNH CHƯA THẤY?'),
    ("Em kể anh chị nghe chuyện nhà anh Thịnh. Thịnh ba mươi tám tuổi, nhân viên văn phòng ở Hà Nội. Vợ anh là chị Mai, kế toán một cửa hàng nhỏ. "
     "Tối thứ Tư, Thịnh đọc tin rồi quay sang vợ: cả nước tăng chín phần trăm, sao nhà mình chẳng thấy dư ra đồng nào? Lương anh đã tăng một triệu từ đầu năm, vậy mà cuối tháng sổ của Mai vẫn trống trơn. Mai cười: thì anh tự đi tìm xem.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tin nhắn báo lương của Thịnh', V_), ('2. Dòng chữ nhỏ dưới đáy hộp', V_), ('3. Hàng rào tôn đầu phố', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, tin nhắn báo lương tháng mười một của Thịnh. "
           "Hai, dòng chữ nhỏ dưới đáy hộp chiếc điện thoại Mai mua cho con. Ba, hàng rào tôn ở đầu phố, nơi Thịnh đi qua mỗi sáng.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Con số 9% từ đâu ra', cap=('GDP LÀ GÌ', 'NÓI MỘT CÂU'), cols=CC, moc=True, giay=dict(
        tieu_de='TĂNG TRƯỞNG GDP NĂM 2026', so='Theo VnExpress 3/10/2026 (Cục Thống kê), VietnamPlus 9/12/2026', dau='TIN THẬT', dieu=[
        ('Quý I/2026', 'TĂNG 8,15%'), ('Quý II/2026', 'TĂNG 8,81%'), ('Quý III/2026', 'TĂNG 9,95%'), ('Cả năm 2026, ADB dự báo', 'TĂNG 9%')]),
      say=("GDP là gì? Nói một câu đời thường: đó là tổng giá trị hàng hóa, dịch vụ mới mà cả nước làm ra trong một năm. "
           "Năm nay, quý một tăng hơn tám phần trăm, quý ba tăng gần mười phần trăm so với cùng kỳ. Tính chung chín tháng, tăng khoảng chín phần trăm.")),
 dict(k='chat', cap=('SÁNG THỨ NĂM', 'TIN NHẮN CỦA CHỊ MAI'), cols=CC, moc=True, chat=dict(ten='Chị Mai', tv='Đang hoạt động', gio='10:20', mau=X_, msgs=[
        ('Chị Mai', 'Em mua cho con cái điện thoại mới rồi nhé'),
        ('Chị Mai', 'Hộp có dòng chữ nhỏ dưới đáy, em chưa đọc'),
        ('me', 'Ừ. Sáng nay đầu phố lại rào thêm đoạn nữa')]),
      say=("Sáng thứ Năm, Mai nhắn chồng: em vừa mua cho con một chiếc điện thoại, hộp còn nguyên dòng chữ nhỏ dưới đáy, em chưa kịp đọc. "
           "Thịnh trả lời: ừ, sáng nay đầu phố lại rào tôn thêm một đoạn, xe tắc cả mười phút.")),
 dict(k='bignum', short=True, anh=HN, cap=('THU NHẬP QUÝ III/2026', 'TĂNG 823.800 ĐỒNG'), cols=CC, moc=True,
      value=9.2, fmt='{:,.1f}', unit=' TRIỆU', top='THU NHẬP BÌNH QUÂN THÁNG CỦA LAO ĐỘNG · QUÝ III/2026',
      sub='Tăng 9,9% so cùng kỳ (theo báo) · VietnamPlus 3/10/2026, số Cục Thống kê', col=G_,
      say=("Thịnh tra thêm: thu nhập bình quân của người lao động cả nước quý ba là chín triệu hai trăm nghìn đồng mỗi tháng. "
           "So với cùng kỳ, tức là so với quý ba năm ngoái, tăng gần mười phần trăm. Nghe như lương tăng ngang GDP. Vậy sao nhà anh chưa thấy?")),
 D3('vp', ('hung', 'noi', 'worried'), None, 'TRƯA THỨ NĂM · VĂN PHÒNG', ('LƯƠNG LÊN 1 TRIỆU', 'MÀ TÚI VẪN THẾ'),
    ("Trưa thứ Năm, Thịnh mở lại tin nhắn báo lương. Từ tháng một, lương anh lên mười tám triệu, năm ngoái mười bảy triệu. Hồi ấy anh mừng lắm. "
     "Vậy mà cuối tháng, sổ chi tiêu của Mai vẫn chẳng thấy dư ra bao nhiêu. Anh tự hỏi, hay là anh đang làm nhầm chỗ?"), nguoc=True),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Sổ chi tiêu của Mai', cap=('GIÁ 9 THÁNG 2026', 'NHÀ Ở, ĐIỆN NƯỚC TĂNG NHẤT'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ TĂNG SO CÙNG KỲ · 9 THÁNG 2026', so='Theo Thanh Tra 10/10/2026, số Cục Thống kê', dau='TIN THẬT', dieu=[
        ('Nhà ở, điện nước, chất đốt', 'TĂNG 6,68%'), ('Giao thông', 'TĂNG 6,06%'), ('Ăn uống', 'TĂNG 4,72%'), ('Hộ gặp chuyện khó, do giá', '35,9%')]),
      say=("Tối đó, Mai giở sổ chi tiêu. Chín tháng đầu năm, giá nhóm nhà ở, điện nước tăng gần bảy phần trăm so với cùng kỳ, ăn uống gần năm phần trăm. Đi lại cũng tăng. "
           "Trong số các hộ gặp chuyện khó khăn, cứ ba hộ thì hơn một hộ nói lý do là giá cả tăng cao.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ NĂM · CĂN HỘ THUÊ', ('"MỘT TRIỆU ẤY', 'ĐI ĐÂU HẾT RỒI ANH?"'),
    ("Mai hỏi: thế một triệu ấy đi đâu hết rồi anh? Thịnh lắc đầu. "
     "Anh nghĩ mãi mà chưa ra.")),
 # ---- Chương 3
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'SÁNG THỨ BẢY · QUÁN NƯỚC', ('"NĂM 2022 BÁO CŨNG NÓI', 'TĂNG CAO NHẤT NHIỀU NĂM"'),
    ("Sáng thứ Bảy, Thịnh chở bố ra quán nước đầu ngõ. Nghe con kể, ông cụ cười: năm hai nghìn không trăm hai mươi hai, báo cũng đưa tin kinh tế tăng cao nhất nhiều năm. "
     "Năm ấy bố còn đi làm bảo vệ, lương tăng thật, nhưng là vì năm trước đó cả xưởng nghỉ dịch. Con tìm lại mà đọc."), ch='Chương 3 – Bố nhớ năm 2022'),
 dict(k='giay', cap=('LẦN TRƯỚC: CUỐI NĂM 2022', 'BÁO CŨNG NÓI CAO NHẤT'), cols=CC, moc=True, giay=dict(
        tieu_de='NĂM 2022 · CỤC THỐNG KÊ', so='Cục Thống kê 29/12/2022; Thị trường Tài chính Tiền tệ 19/1/2023', dau='LẦN TRƯỚC', dieu=[
        ('GDP 2022, cao nhất từ 2011', '8,02% (SỐ ƯỚC 12/2022)'), ('GDP 2026', '9T 9,01%, CẢ NĂM DỰ BÁO 9%'), ('Thu nhập lao động 2022', '6,7 TRIỆU MỖI THÁNG'), ('So với năm 2021', 'TĂNG 927 NGHÌN, KHOẢNG 16%')]),
      say=("Lần gần nhất báo đưa tin kinh tế tăng cao nhất kể từ năm hai nghìn không trăm mười một là cuối năm hai nghìn không trăm hai mươi hai. Số ước khi ấy là tám phẩy không hai phần trăm. "
           "Năm ấy, thu nhập bình quân của lao động lên sáu triệu bảy trăm nghìn đồng mỗi tháng, em tính ra tăng khoảng mười sáu phần trăm so với năm trước.")),
 dict(k='noti', cap=('VÌ SAO NĂM 2022', 'THU NHẬP TĂNG VỌT?'), cols=CC, moc=True, noti=dict(gio='10:15', ngay='Thứ Bảy 12/12', items=[
        ('Tin tức', 'Tóm tắt theo Thị trường Tài chính Tiền tệ · 19/1/2023', 'Năm 2022 thị trường lao động mở cửa trở lại sau dịch', V_),
        ('Tin tức', 'Tóm tắt theo Cục Thống kê · 29/12/2022', 'Lao động, việc làm năm 2022 phục hồi tích cực', G_)]),
      say=("Vì sao năm ấy thu nhập tăng vọt? Vì năm hai nghìn không trăm hai mươi mốt nhiều nơi đóng cửa vì dịch, sang năm sau thị trường lao động mở lại.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: báo đưa tin cao nhất', V_), ('Giống: GDP đều trên 8%', V_), ('Khác: 2022 bật lại sau dịch', G_), ('Khác: thu nhập 2022 tăng 16%', G_)],
      say=("Hai điểm giống: cả hai lần báo đều đưa tin mức tăng cao nhất nhiều năm, và cả hai lần GDP đều tăng trên tám phần trăm. "
           "Hai điểm khác: năm hai nghìn không trăm hai mươi hai kinh tế bật lại sau dịch, còn năm nay không có cú bật ấy. Và năm ấy thu nhập lao động tăng khoảng mười sáu phần trăm, còn chín tháng năm nay khoảng chín phần trăm.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'relief'), 'TRƯA THỨ BẢY · QUÁN NƯỚC', ('"TIN VUI THÌ CỨ VUI', 'NHƯNG ĐẾM TÚI MÌNH ĐÃ"'),
    ("Ông cụ dặn: tin vui thì cứ vui, nhưng đếm túi mình đã con ạ. "
     "Thịnh gật đầu, quyết định mang ba thứ đi hỏi một người quen làm nghề phân tích số liệu.")),
 # ---- Chương 4
 dict(k='giay', ch='Chương 4 – Các tổ chức nói gì tiếp', cap=('SAU NĂM 2026', 'WB DỰ BÁO CHẬM DẦN'), cols=CC, moc=True, giay=dict(
        tieu_de='DỰ BÁO CỦA NGÂN HÀNG THẾ GIỚI', so='VietnamPlus 9/12/2026, VietnamNet 9/12/2026', dau='DỰ BÁO', dieu=[
        ('Năm 2026', 'TĂNG 9,2%'), ('Năm 2027', 'TĂNG 8,6%'), ('Năm 2028', 'TĂNG 8,2%'), ('Lưu ý', 'DỰ BÁO, CHƯA PHẢI SỐ THẬT')]),
      say=("Tối Chủ nhật, Thịnh đọc tiếp báo cáo. Ngân hàng Thế giới dự báo các năm sau tăng chậm dần, đến năm hai nghìn không trăm hai mươi tám còn tám phẩy hai phần trăm, và đó vẫn chỉ là dự báo.")),
 dict(k='noti', cap=('WB CÒN NÓI GÌ', 'VỀ NGƯỜI LÀM CÔNG?'), cols=CR, moc=True, noti=dict(gio='20:40', ngay='Chủ nhật 13/12', items=[
        ('Tin tức', 'Tóm tắt theo VietnamPlus · 9/12/2026', 'World Bank: cần thêm việc làm chính thức, trả lương tốt hơn', V_),
        ('Tin tức', 'Tóm tắt theo VietnamPlus · 9/12/2026', 'World Bank: an sinh xã hội mạnh hơn giúp tăng thu nhập hộ gia đình', G_)]),
      say=("Báo cáo còn nói về người làm công. Ngân hàng Thế giới cho rằng cần thêm việc làm chính thức, tức là có hợp đồng, có bảo hiểm, lương tốt hơn. Cùng với an sinh xã hội mạnh hơn, thu nhập hộ gia đình mới tăng bền. "
           "Anh vẫn chưa hiểu một triệu của mình đi đâu.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ HAI · VĂN PHÒNG', ('KINH TẾ TĂNG 9%', 'TÚI NHÀ THỊNH Ở ĐÂU?'),
    ("Chiều thứ Hai, Thịnh ghé văn phòng em, đặt lên bàn ba thứ. Anh hỏi thẳng vì sao kinh tế tăng chín phần trăm mà túi nhà anh chưa thấy gì. "
     "Em mời anh xem lần lượt từng chi tiết."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · TIN NHẮN LƯƠNG', ('CHI TIẾT 1: GDP ĐÃ TRỪ GIÁ', 'LƯƠNG THÌ CHƯA'),
    ("Chi tiết một, tin nhắn lương. Con số tăng trưởng GDP là tính theo giá so sánh, tức đã trừ phần giá cả tăng. Con số gần mười phần trăm của thu nhập anh tra hôm thứ Năm là chưa trừ giá, còn GDP thì đã trừ giá. Đặt hai số cạnh nhau là so lệch thước. "
     "Tính chung chín tháng, thu nhập cả nước tăng khoảng chín phần trăm; trừ phần giá tăng đi, em tính ra chỉ còn khoảng bốn phần trăm, chưa tới một nửa. Đúng như Ngân hàng Thế giới nhận xét: tiền lương thực tế chỉ tăng khiêm tốn."), nguoc=True),
 dict(k='giay', cap=('MỘT TRIỆU TĂNG THÊM', 'GIÁ CẢ ĂN MẤT 755 NGHÌN'), cols=CR, moc=True, giay=dict(
        tieu_de='LƯƠNG NHÀ THỊNH (VÍ DỤ GIẢ ĐỊNH)', so='Giá tăng bình quân 11 tháng 4,44% (Thị trường Tài chính Tiền tệ 3/12/2026) · em tự tính', dau='EM TÍNH', dieu=[
        ('Lương mỗi tháng', '17 TRIỆU LÊN 18 TRIỆU'), ('Giỏ đồ cũ nay đắt thêm', 'KHOẢNG 755 NGHÌN'), ('Còn lại thật sự', 'KHOẢNG 245 NGHÌN'), ('Lương thực tế tăng', 'KHOẢNG 1,4%')]),
      say=("Với nhà Thịnh, em ước tính thô, nếu giỏ đồ nhà Thịnh tăng giá đúng bằng bình quân cả nước mười một tháng qua. Giỏ đồ năm ngoái hết mười bảy triệu đồng, năm nay đắt thêm khoảng bảy trăm năm mươi lăm nghìn đồng. "
           "Trừ đi phần ấy, khoản lương tăng thêm chỉ còn khoảng hai trăm bốn mươi lăm nghìn. Lương anh tăng gần sáu phần trăm, thấp hơn mức bình quân cả nước, nên phần còn lại càng mỏng. Điều này nghĩa là gì với túi tiền anh chị? Lương tăng chưa chắc là túi dày thêm.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 2 · DÒNG CHỮ DƯỚI ĐÁY HỘP', ('CHI TIẾT 2: XUẤT KHẨU FDI', 'TĂNG 29,3%, TRONG NƯỚC 7,3%'),
    ("Chi tiết hai, dòng chữ nhỏ dưới đáy hộp: sản xuất tại Việt Nam, cho một thương hiệu nước ngoài. Có một mảng tăng rất nhanh năm nay nằm ở đây. "
     "Theo Ngân hàng Thế giới, doanh nghiệp có vốn đầu tư nước ngoài, gọi là khối FDI, chiếm khoảng tám mươi phần trăm kim ngạch xuất khẩu, tức tổng tiền hàng bán ra nước ngoài. Chín tháng, xuất khẩu của khối này tăng hai mươi chín phẩy ba phần trăm, còn doanh nghiệp trong nước chỉ tăng bảy phẩy ba phần trăm."), nguoc=True),
 dict(k='bars', anh=HN, cap=('XUẤT KHẨU 9 THÁNG 2026', 'AI ĐANG CHẠY NHANH?'), cols=CC, moc=True, top='TĂNG SO CÙNG KỲ, 9 THÁNG 2026 (%) · WB QUA VIETNAMPLUS 9/12/2026',
      bars=[('Khối FDI', 29.3, G_, '29,3'), ('DN trong nước', 7.3, R_, '7,3')],
      say=("Không phải ai cũng đứng gần dòng chảy ấy như nhau. Công ty của Thịnh là một doanh nghiệp trong nước, không xuất khẩu. "
           "Ngân hàng Thế giới cũng khuyên cần nhiều doanh nghiệp trong nước đủ mạnh để bước vào chuỗi cung ứng toàn cầu, tức là làm hàng, làm linh kiện cho các hãng lớn trên thế giới. Theo báo cáo, tỷ lệ doanh nghiệp trong nước làm được việc này còn giảm đi so với trước.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · HÀNG RÀO TÔN', ('CHI TIẾT 3: VỐN NGÂN SÁCH', '661.800 TỶ, TĂNG 19%'),
    ("Chi tiết ba, hàng rào tôn đầu phố. ADB nêu đầu tư công gia tăng là một động lực tăng trưởng. Chín tháng, vốn đầu tư từ ngân sách nhà nước khoảng sáu trăm sáu mươi hai nghìn tỷ đồng, tăng mười chín phần trăm. "
     "Tiền công trình được tính vào kinh tế ngay khi làm ra, chảy trước hết tới nhà thầu, vật liệu, máy móc. Nhà ở ven đường như Thịnh chỉ hưởng trọn khi đường làm xong, còn lúc này anh chỉ thấy bụi và tắc."), nguoc=True),
 dict(k='checklist', anh=HN, cap=('LỜI GIẢI', 'TÚI CHƯA THẤY VÌ ĐÂU'), cols=CC, moc=True,
      items=[('GDP đã trừ giá, lương thì chưa', V_), ('Phần tăng nhanh nằm ở khối FDI', V_), ('Đường xong mới tới túi dân', V_)],
      say=("Ghép lại, chín phần trăm là thật, nhưng là tốc độ của cả nền kinh tế, không phải tốc độ của từng túi tiền. "
           "Phần chạy nhanh nằm ở xuất khẩu khối FDI và ở công trường. Túi của người làm công ăn lương chỉ dày thêm khi lương tăng nhanh hơn giá.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà Thịnh', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ THỊNH'), cols=CC, moc=True,
      cards=[('ĐO LƯƠNG THẬT', 'Lấy mức tăng lương', 'Trừ mức tăng giá cả'), ('ĐỨNG GẦN DÒNG TĂNG', 'Xem ngành nào đang tuyển', 'Học thêm kỹ năng cần'), ('GIỮ TIỀN KHÔNG THUA GIÁ', 'So lãi gửi với giá cả', 'Tích lũy đều mỗi tháng')],
      say=("Nhà Thịnh có ba con đường. Một, mỗi năm đo lương thật: mức tăng lương trừ mức tăng giá. Hai, xem ngành nào đang tuyển nhiều, học thêm kỹ năng nếu cần. "
           "Ba, giữ phần để dành không thua giá cả, so lãi gửi với mức tăng giá.")),
 dict(k='chat', cap=('TIN NHẮN TỐI THỨ HAI', '"MỖI NĂM ĐO MỘT LẦN"'), cols=CC, moc=True, chat=dict(ten='Chị Mai', tv='Đang hoạt động', gio='20:45', mau=G_, msgs=[
        ('me', 'Lương anh tăng thật chỉ khoảng 1,4% thôi em'),
        ('me', 'Từ năm sau mỗi năm nhà mình đo một lần'),
        ('Chị Mai', 'Ừ, em ghi vào trang đầu sổ chi tiêu')]),
      say=("Tối thứ Hai, Thịnh nhắn vợ: lương anh tăng thật chỉ khoảng một phẩy bốn phần trăm thôi em, từ năm sau mỗi năm nhà mình đo một lần. "
           "Mai trả lời: em ghi ngay vào trang đầu sổ chi tiêu.")),
 D3('pk', ('trang', 'noi', 'smile'), ('hung', 'noi', 'relief'), 'TỐI THỨ BA · CĂN HỘ THUÊ', ('TIN VUI VẪN LÀ TIN VUI', 'CHỈ CẦN ĐO ĐÚNG THƯỚC'),
    ("Tối thứ Ba, Mai dán lên tủ lạnh một tờ giấy nhỏ: mức tăng lương, trừ mức tăng giá. "
     "Thịnh nói: tin vui vẫn là tin vui, chỉ là anh thôi đặt nó cạnh tin nhắn lương nữa. Hai vợ chồng nhìn nhau cười.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HN, cap=('PHÉP THỬ 5 PHÚT', 'LƯƠNG NĂM NAY TĂNG MẤY %?'), cols=CC, moc=True,
      items=[('A. Dưới 5%', R_), ('B. Từ 5% đến 10%', V_), ('C. Trên 10%', G_)],
      say=("Phép thử cho nhà mình. Anh chị lấy lương tháng này trừ lương cùng tháng năm ngoái, rồi chia cho lương năm ngoái. "
           "A, tăng dưới năm phần trăm. B, từ năm phần trăm đến mười phần trăm. C, trên mười phần trăm. Mốc này em tự đặt. Rồi trừ mức tăng giá đi, phần còn lại mới là túi tiền dày thêm thật.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN ĐẦU NĂM SAU'), cols=CC, moc=True,
      items=[('GDP cả năm 2026 công bố', V_), ('Giá tiêu dùng tháng 12', V_), ('Thu nhập lao động quý IV', V_)],
      say=("Ba điều nên theo dõi. Một, số GDP cả năm của Cục Thống kê, xem có đúng chín phần trăm như dự báo. "
           "Hai, giá tiêu dùng tháng mười hai. Ba, thu nhập lao động quý bốn, đem trừ mức tăng giá.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('"TÚI CON DÀY THÊM CHƯA?"', '"MỘT PHẨY BỐN, BỐ Ạ"'),
    ("Sáng thứ Tư, bố hỏi: thế túi con dày thêm chưa? Thịnh cười: một phẩy bốn phần trăm bố ạ, nhưng giờ con biết đo rồi. "
     "Ông cụ gật gù: biết đo là được."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'LƯƠNG NĂM NAY TĂNG MẤY %?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: thu nhập nhà anh chị năm nay tăng bao nhiêu so với năm ngoái? A, dưới năm phần trăm, B, từ năm phần trăm đến mười phần trăm, hay C, trên mười phần trăm? "
           "Nhà nào chọn A thì kể em nghe nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'GDP 2026 Dự Báo 9%, Đông Nam Á 5%: Sao Túi Mình Chưa Thấy?'
MT = ("Ngày 9/12/2026, ADB nâng dự báo tăng trưởng kinh tế Việt Nam năm 2026 lên 9% – gần gấp đôi mức 5% của khu vực Đông Nam Á đang phát triển – và World Bank nâng lên 9,2%, mức cao nhất ba thập kỷ. "
      "Vậy sao túi nhà anh Thịnh, nhân viên văn phòng ở Hà Nội, chưa thấy dày thêm? Ba chi tiết, một lần trước (năm 2022) và một phép thử 5 phút để tự soi lương nhà mình. "
      "Thịnh,\n\n"
      "Nguồn số liệu:\n"
      "• VietnamPlus 9/12/2026: ADB (báo cáo ADO tháng 12/2026) nâng dự báo tăng trưởng Việt Nam 2026 từ 7,8% lên 9%, nhờ xuất khẩu tăng mạnh và đầu tư công gia tăng; Đông Nam Á đang phát triển 5% (2026 và 2027); Trung Quốc 4,5% (2026)\n"
      "• CafeF 9/12/2026 (theo Nhịp sống thị trường): World Bank nâng dự báo GDP 2026 lên 9,2% (tháng 10 là 7,4%), \"trên đà đạt tốc độ tăng trưởng cao nhất trong 3 thập kỷ\"; ADB dự báo 2027 tăng 8,2%\n"
      "• VietnamPlus 9/12/2026: World Bank dự báo 2027 tăng 8,6%, 2028 tăng 8,2%; lạm phát bình quân 2027 có thể lên 5,5%; DN FDI chiếm khoảng 80% kim ngạch xuất khẩu, xuất khẩu tăng 29,3% trong 9 tháng, DN trong nước chỉ tăng 7,3%; tỷ lệ DN trong nước tham gia chuỗi cung ứng toàn cầu giảm từ 35% (2009) xuống 18% (2023)\n"
      "• VietnamNet 9/12/2026: World Bank nhận xét tiền lương thực tế tăng khiêm tốn. VietnamPlus (tiếng Anh) 9/12/2026: World Bank cho rằng thêm việc làm chính thức trả lương tốt hơn và an sinh xã hội mạnh hơn sẽ nâng thu nhập hộ gia đình\n"
      "• VnExpress 3/10/2026 (Cục Thống kê): GDP quý I/2026 +8,15%, quý II +8,81%, quý III +9,95%, 9 tháng +9,01%; CPI bình quân 9 tháng +4,52%; vốn đầu tư thuộc ngân sách Nhà nước 9 tháng 661.800 tỷ đồng, +19%; 9 tháng nhập siêu 19,42 tỷ USD\n"
      "• VietnamPlus 3/10/2026 (Cục Thống kê): thu nhập bình quân tháng của lao động quý III/2026 là 9,2 triệu đồng, +823.800 đồng (+9,9%); 9 tháng 9,1 triệu đồng, +9,1%\n"
      "• Thanh Tra 10/10/2026: giá 9 tháng – nhà ở, điện nước, chất đốt, vật liệu xây dựng +6,68%; giao thông +6,06%; ăn uống +4,72%; 35,9% số hộ gặp sự kiện tiêu cực là do giá cả tăng cao\n"
      "• Thị trường Tài chính Tiền tệ 3/12/2026: CPI bình quân 11 tháng 2026 +4,44%; tháng 11 giảm 1,41% so tháng trước do xăng dầu giảm\n"
      "• Lần trước – Cục Thống kê 29/12/2022: GDP 2022 ước +8,02% (số ước công bố 12/2022, sau đó được điều chỉnh), cao nhất giai đoạn 2011–2022; xuất khẩu 2022 +10,6%; lao động, việc làm phục hồi tích cực. Thị trường Tài chính Tiền tệ 19/1/2023: thu nhập bình quân lao động 2022 là 6,7 triệu đồng/tháng, tăng 927 nghìn đồng; thị trường lao động mở cửa trở lại sau dịch\n"
      "• Em tự tính: thu nhập thực 9 tháng/2026 ≈ 1,091 ÷ 1,0452 − 1 ≈ 4,4%; năm 2022: 927 nghìn ÷ (6,7 triệu − 927 nghìn) ≈ 16%. "
      "Ví dụ giả định nhà Thịnh: lương 17 → 18 triệu từ tháng 1/2026; giỏ chi tiêu 17 triệu × 4,44% ≈ 755 nghìn; 1 triệu − 755 nghìn ≈ 245 nghìn; lương thực tế ≈ 1,0588 ÷ 1,0444 − 1 ≈ 1,4% (ước tính thô). Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tự đo lương thật và kế hoạch tích lũy cho nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-17', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 17/12 đã đủ thì chuyển 18/12 07:00 (đề dùng được tới khi Cục Thống kê công bố GDP cả năm 2026)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['GDP 2026', 'tăng trưởng GDP Việt Nam 2026', 'ADB dự báo 9%', 'World Bank 9,2%', 'kinh tế tăng 9%', 'thu nhập thực tế', 'lương tăng hay giảm', 'CPI 2026', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['WB CŨ: 7,4%', 'WB MỚI: 9,2%'], badge='WORLD BANK DỰ BÁO 2026', bia_anh=HN,
    bia_hook_b=['KINH TẾ TĂNG', 'TÚI MÌNH THÌ?'], badge_b='DÂN VĂN PHÒNG HỎI',
    bia_hook_c=['LƯƠNG TĂNG', 'THẬT KHÔNG???'], badge_c='3 CHI TIẾT NHÀ THỊNH',
    reel_hook='KINH TẾ DỰ BÁO TĂNG 9%|TÚI NHÀ MÌNH TĂNG MẤY???',
    fb_post=("9/12/2026: ADB nâng dự báo tăng trưởng Việt Nam năm 2026 lên 9%, World Bank lên 9,2% – mức cao nhất ba thập kỷ (VietnamPlus, CafeF).\n"
             "👉 Cùng báo cáo, ADB dự báo Đông Nam Á đang phát triển tăng 5%\n👉 Lần trước: cuối 2022 báo đưa tin GDP ước tăng 8,02%, cao nhất từ 2011\n"
             "Kinh tế tăng 9%, sao túi nhà mình chưa thấy?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: GDP 2026 DỰ BÁO 9%%, SAO TÚI CHƯA THẤY (NV1 13/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
