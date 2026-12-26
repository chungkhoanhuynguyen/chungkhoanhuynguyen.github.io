# -*- coding: utf-8 -*-
# NV1 27/12/2026 – VIDEO DÀI kênh chính "Chung Cư Tồn Kho 70.609 Căn, Thu Nhập 28 Triệu Mua Nổi?" (KEY CH0201TC, lô 20261227_0102, đăng thứ Bảy 2/1/2027 10:00)
# LỜI GIẢI 3 chi tiết (KHÔNG lộ trước chương 4): (1) bốn cái tên = Hưng Yên, Hà Nội, Đà Nẵng, Bắc Ninh giữ khoảng 3/4 số căn tồn, không có TP.HCM;
#   (2) dòng chữ nhỏ tờ gấp = lãi sau ưu đãi 13–15%; (3) "bên em chưa vội" = vốn vay phía kinh doanh BĐS +19,59%, phía mua nhà +1,02%.
# Nguồn (mở trang 27/12/2026):
#  - Tạp chí Doanh nghiệp và Hội nhập 25/12/2026 16:24 (báo cáo HoREA 25/12/2026, 11 tháng 2026): 32 địa phương, tồn kho chung cư 70.609 căn, khoảng 298.732 tỷ, "tăng hơn 300%";
#    căn hộ giao dịch 60.299 căn, +90% so cùng kỳ; giá căn hộ TP.HCM bình quân khoảng 85–115 tr/m2; NOXH TP.HCM 12,4–35,3 tr/m2, 4 dự án/1.975 căn đủ điều kiện bán;
#    lãi vay mua nhà sau ưu đãi phổ biến 13–15%/năm; "chưa có căn cứ khẳng định giá nhà sẽ giảm đồng loạt" (nhận định của bài báo).
#  - Việt Báo 26/12/2026 10:38 (dẫn Tạp chí Kinh tế Tài chính, HoREA): 70.609 căn = 51,39% tổng 137.404 căn/nền; Hưng Yên 23.764, Hà Nội 15.980, Đà Nẵng 7.549, Bắc Ninh 6.152;
#    giá chung cư từ đầu 2026 giảm trung bình khoảng 5–15%; 63,6% chủ đầu tư khó thanh khoản ngắn hạn; đến 31/8 tín dụng kinh doanh BĐS +19,59%, mua nhà +1,02% so cuối 2025.
#    MỐC SO CỦA 300%: cả hai bài KHÔNG ghi lại mốc ở riêng câu chung cư; câu liền trước về tổng tồn kho ghi "so với cùng kỳ năm 2025". Kịch bản nói đúng như vậy.
#  - Việt Báo 11/12/2026 (HoREA): TP.HCM đến 30/11/2026, 15 dự án báo cáo, 1.266 căn chung cư tồn (1.209 thương mại hơn 4.350 tỷ, 57 xã hội); cả nước quý III căn hộ + nhà riêng lẻ 22.847 giao dịch, -14% q/q.
#  - 24HMoney 18/10/2026 (Bộ Xây dựng quý III/2026): cả nước chung cư tồn 15.319 căn => lệch xa 70.609, chưa thấy nguồn giải thích, không trừ/chia hai số.
#  - 24HMoney 21/8/2026 (Bộ Xây dựng quý II): tồn kho tính từ lúc BĐS đủ điều kiện đưa vào kinh doanh mà chưa bán được.
#  - Cục Thống kê 3/10/2026: thu nhập bình quân lao động quý III/2026 thành thị 10,9 tr/tháng (cả nước 9,2).
#  - Lần trước: VnExpress 3/1/2013 (CBRE quý IV/2012): TP.HCM hơn 28.000 căn đã chào bán chưa có chủ; giảm giá ở tất cả phân khúc; nhu cầu ở 10–14 tr/m2; ít nhất 5 năm mới vượt thừa cung.
#    Báo Đầu tư 13/6/2014 (Bộ Xây dựng): cả nước chung cư tồn 17.445 căn, 26.512 tỷ.
# Em tự tính (python): 298.732/70.609 = 4,23 tỷ; 26.512/17.445 = 1,52 tỷ; 4.350/1.209 = 3,60 tỷ; (23.764+15.980+7.549+6.152)/70.609 = 75,7%.
#   Căn 3,6 tỷ, tự có 30% = 1,08 tỷ, vay 2,52 tỷ, 300 tháng gốc đều 8,4 tr; ưu đãi giả định 8,5% (người chấm dẫn Diễn đàn Doanh nghiệp: ưu đãi phổ biến 8,5–11%; biên kịch chưa tự mở): lãi 17,85 -> 26,25 tr; sau 24 tháng dư nợ 2,318 tỷ, 13%: lãi 25,1 -> 33,5 tr.
#   Giá giảm 15% (3,06 tỷ), vay 2,142 tỷ: gốc 7,14 + lãi 21,35 -> 28,5 tr. Vay 1 tỷ, 25 năm, 13%: 3,33 + 10,83 = 14,2 tr tháng đầu.
#   Trả tối đa 40% của 28 tr = 11,2 tr -> vay được khoảng 790 tr; + 600 tr = 1,39 tỷ. 50 m2 NOXH: 620 tr đến 1,765 tỷ.
# Nhà anh Khoa, chị Nhi (thu nhập 28 tr, để dành 600 tr, thuê 8 tr, căn 3,6 tỷ), anh Thịnh: ví dụ giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261227_0102'
KEY = 'CH0201TC'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
SG = 'File:Saigon at Blue Hour.jpg'
SG2 = 'File:Ho Chi Minh City skyline at night 12-10-2024 1.jpg'
TD = 'File:Thu Duc skyline at night 07-11-2024.jpg'
Q7 = 'File:Tân Hưng, District 7, Ho Chi Minh, Vietnam - panoramio (4).jpg'
XE = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
CCU = 'File:Hoang Mai apartment complexes in 2016.jpg'
CAM = {'pk': {'from': [[1.0, 1.3, 2.6], [1.0, 0.9, -1.8], 38], 'to': [[1.0, 1.25, 2.0], [1.0, 0.9, -1.8], 33]},
       'vp': {'from': [[0.9, 1.5, 4.4], [0.3, 1.3, -1.0], 44], 'to': [[0.6, 1.45, 3.4], [0.2, 1.35, -1.2], 39]},
       'cf': {'from': [[-27.4, 1.5, 2.3], [-27.7, 0.8, 5.2], 42], 'to': [[-27.6, 1.42, 3.0], [-27.7, 0.8, 5.2], 38]},
       'nh': {'from': [[0.5, 1.55, 4.0], [0.0, 1.1, -1.5], 42], 'to': [[0.4, 1.5, 3.3], [0.0, 1.1, -1.5], 38]}}
SET = {'pk': 'phongkhach', 'vp': 'vanphong', 'cf': 'cafevh', 'nh': 'nganhang'}
POS = {'pk': ([0.35, 0, -1.85], [1.65, 0, -1.85]), 'vp': ([-0.7, 0, 0.5], [0.9, 0, 0.7]), 'cf': ([-28.25, 0.15, 5.2], [-27.15, 0.15, 5.2]),
       'nh': ([0, 0, 0.6], [0.8, 0, 0.6])}
def D3(t, a, b, label, cap, say, nguoc=False, nv=False, **kw):
    cam = CAM[t] if not nguoc else {'from': CAM[t]['to'], 'to': CAM[t]['from']}
    cast = [{'a': 'nv', 'p': [0, 0, -2.3], 'act': 'noi'}] if nv else []
    for i, (p, x) in enumerate(zip(POS[t], (a, b))):
        if not x: continue
        c = {'a': x[0], 'p': p, 'act': x[1], 'expr': x[2]}
        if t in ('pk', 'cf'): c['ngoi'] = True
        elif t == 'nh':
            if i == 1: c['side'] = -1
        else: c['side'] = -1
        cast.append(c)
    return dict(k='3d', set=SET[t], light='day', cam=cam, label=label, cast=cast, cap=cap, cols=CC, say=say, **kw)

KHOA = 'hung'; NHI = 'trang'; THINH = 'cuong'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('CHUNG CƯ TỒN KHO', '70.609 CĂN, TĂNG HƠN 300%'), cols=CC, noti=dict(gio='20:40', ngay='Thứ Bảy 26/12', items=[
        ('Tin tức', 'Tóm tắt báo cáo HoREA · 25/12/2026', 'Tồn kho chung cư ở 32 địa phương: 70.609 căn, tăng hơn 300%', R_),
        ('Tin nhắn', 'Chị Nhi', 'Hai vợ chồng 28 triệu/tháng, mua được chưa anh?', V_)]),
      say=("Nhà ế nhiều gấp mấy lần, sao anh chị vẫn chưa mua nổi một căn? "
           "Tối thứ Bảy, chị Nhi, ba mươi mốt tuổi, đang thuê trọ ở Thành phố Hồ Chí Minh, đọc được một tin: chung cư tồn kho hơn bảy mươi nghìn căn, tăng hơn ba trăm phần trăm. "
           "Chị gửi ngay cho chồng, anh Khoa. Hai vợ chồng cộng lại thu nhập hai mươi tám triệu mỗi tháng, em giả định.")),
 dict(k='bignum', short=True, anh=SG, cap=('CHIA BÌNH QUÂN', 'KHOẢNG 4,2 TỶ ĐỒNG MỘT CĂN'), cols=CR,
      value=4.2, fmt='{:.1f}', unit=' TỶ ĐỒNG', top='298.732 TỶ CHIA 70.609 CĂN · EM TỰ TÍNH', sub='Số gốc: HoREA, 32 địa phương, 11 tháng 2026', col=V_,
      say=("Nhưng lấy tổng giá trị chia bình quân cho số căn, ra khoảng bốn phẩy hai tỷ đồng một căn. "
           "Tồn nhiều mà bình quân vẫn cao. Vì sao? Cuối phim có phép thử năm phút, để anh chị biết nhà mình vay tới đâu là vừa.")),
 D3('pk', (NHI, 'dienthoai', 'smile'), (KHOA, 'noi', 'smile'), 'TỐI THỨ BẢY 26/12 · PHÒNG THUÊ, TP.HCM', ('"Ế GẤP BỐN LẦN', 'THÌ PHẢI RẺ CHỨ EM"'),
    ("Hai vợ chồng thuê căn phòng tám triệu mỗi tháng, để dành được sáu trăm triệu. Anh Khoa cười: ế gấp bốn lần thì phải rẻ chứ. "
     "Chị Nhi in bài ra đọc hết, lấy bút đỏ khoanh bốn cái tên, rồi im lặng.")),
 dict(k='checklist', anh=TD, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Bốn cái tên khoanh bút đỏ', V_), ('2. Dòng cuối tờ gấp ngân hàng', V_), ('3. Câu nói ở căn nhà mẫu', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, bốn cái tên chị Nhi khoanh bút đỏ. "
           "Hai, dòng cuối của một tờ gấp ngân hàng. Ba, một câu nói ở căn nhà mẫu.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Chung cư tồn kho tăng 300% là số gì?', cap=('70.609 CĂN CHƯA BÁN ĐƯỢC', 'TỔNG GẦN 300 NGHÌN TỶ'), cols=CC, moc=True, giay=dict(
        tieu_de='TỒN KHO CHUNG CƯ · 11 THÁNG 2026', so='HoREA 25/12/2026 · Doanh nghiệp và Hội nhập, Việt Báo', dau='TIN THẬT', dieu=[
        ('Số căn tồn kho', '70.609 CĂN'), ('Giá trị', 'KHOẢNG 298.732 TỶ'), ('Mức tăng', 'HƠN 300%'), ('Phạm vi', '32 ĐỊA PHƯƠNG')]),
      say=("Số này nằm trong báo cáo của Hiệp hội Bất động sản Thành phố Hồ Chí Minh, tổng hợp từ ba mươi hai địa phương. "
           "Bộ Xây dựng tính tồn kho là căn đủ điều kiện bán mà chưa bán được. Còn báo cáo của hiệp hội, các bài em đọc không ghi rõ cách đếm. Nên đừng vội hiểu là hơn bảy mươi nghìn căn xây xong bỏ không.")),
 dict(k='text', anh=Q7, cap=('TĂNG HƠN 300%', 'LÀ GẤP HƠN 4 LẦN'), cols=CC,
      say=("Tăng hơn ba trăm phần trăm nghĩa là gấp hơn bốn lần, tính theo số căn. Bài báo so tổng tồn kho với cùng kỳ năm ngoái; riêng dòng chung cư, bài không nhắc lại mốc so sánh.")),
 dict(k='giay', cap=('HAI BẢN ĐẾM', 'CHÊNH NHAU RẤT XA'), cols=CR, moc=True, giay=dict(
        tieu_de='CHUNG CƯ TỒN KHO: HAI BẢN ĐẾM', so='24HMoney 18/10/2026 · Doanh nghiệp và Hội nhập 25/12/2026', dau='ĐỌC KỸ', dieu=[
        ('Bộ Xây dựng, quý III/2026', '15.319 CĂN'), ('HoREA, 11 tháng 2026', '70.609 CĂN'), ('Lý do chênh', 'CHƯA THẤY NGUỒN NÀO NÓI RÕ')]),
      say=("Có một điều phải nói thật. Quý Ba, Bộ Xây dựng chỉ đếm hơn mười lăm nghìn căn. "
           "Hai nơi tổng hợp riêng, phạm vi có thể khác nhau, và em chưa thấy nguồn nào nói rõ vì sao chênh xa thế. Nên đừng lấy hai số trừ cho nhau.")),
 dict(k='bars', anh=SG2, cap=('TỒN NHIỀU HƠN', 'GIAO DỊCH CŨNG NHIỀU HƠN'), cols=CC, moc=True,
      top='CĂN HỘ CHUNG CƯ, 11 THÁNG 2026, NGHÌN CĂN · HOREA',
      bars=[('Giao dịch', 60.299, G_, '60.299 CĂN'), ('Tồn kho', 70.609, R_, '70.609 CĂN')],
      say=("Lạ hơn nữa: cùng báo cáo ấy, mười một tháng, căn hộ giao dịch hơn sáu mươi nghìn căn, tăng hơn chín mươi phần trăm. "
           "Tức là tồn nhiều hơn, mà giao dịch cũng nhiều hơn. Nhưng theo báo cáo, từ quý Ba, sức mua và giao dịch đã giảm.")),
 dict(k='text', anh=XE, cap=('NGHĨA LÀ GÌ', 'VỚI TÚI TIỀN ANH CHỊ?'), cols=CC,
      say=("Điều này nghĩa là gì với túi tiền anh chị? Hơn ba trăm phần trăm là số căn chưa bán được tăng lên, không phải giá giảm đi. Nhà ế gấp bốn không có nghĩa là giá chia bốn. Muốn biết nhà mình mua nổi chưa, phải đặt bút tính.")),
 # ---- Chương 2
 D3('cf', (KHOA, 'noi', 'smile'), (THINH, 'noi', 'smile'), 'SÁNG CHỦ NHẬT 27/12 · QUÁN CÀ PHÊ VỈA HÈ', ('"ĐỢI THÊM ÍT NỮA', 'KIỂU GÌ CŨNG RẺ"'),
    ("Sáng Chủ nhật, anh Khoa ngồi quán cà phê vỉa hè với anh Thịnh, đồng nghiệp. Anh Khoa khoe bài in: đợi thêm ít nữa, kiểu gì cũng rẻ. "
     "Anh Thịnh liếc bốn cái tên khoanh đỏ, chỉ nói: đi xem nhà đi đã, rồi tính."), ch='Chương 2 – Một căn 3,6 tỷ và 28 triệu mỗi tháng'),
 dict(k='giay', cap=('CĂN HAI PHÒNG NGỦ', 'GIÁ 3,6 TỶ ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='PHIẾU BÁO GIÁ (VÍ DỤ GIẢ ĐỊNH)', so='Căn hộ ngoại thành TP.HCM · xem ngày 27/12', dau='VÍ DỤ', dieu=[
        ('Diện tích', '60 M2'), ('Giá', '3,6 TỶ ĐỒNG'), ('Tự có 30%', '1,08 TỶ'), ('Vay 70%', '2,52 TỶ')]),
      say=("Chiều hôm ấy, hai vợ chồng đi xem nhà mẫu ở ngoại thành. Căn hai phòng ngủ, sáu mươi mét vuông, em giả định giá ba tỷ sáu trăm triệu, mức này còn mềm hơn mặt bằng chung của thành phố. "
           "Muốn mua, phải có sẵn hơn một tỷ, còn lại đi vay.")),
 dict(k='chat', cap=('"BÊN EM CHƯA VỘI', 'ANH CHỊ CỨ NGHĨ THÊM"'), cols=CC, moc=True, chat=dict(ten='Nhi', tv='Đang hoạt động', gio='16:10', mau=G_, msgs=[
        ('Nhi', 'Em hỏi bớt 300 triệu được không'), ('Nhi', 'Người ta cười, bảo: bên em chưa vội'), ('me', 'Ế mà chưa vội là sao?')]),
      say=("Chị Nhi hỏi bớt ba trăm triệu được không. Người ở nhà mẫu cười, đáp một câu: bên em chưa vội, anh chị cứ nghĩ thêm. "
           "Anh Khoa đứng ngoài bãi xe đọc tin nhắn của vợ, không hiểu: ế mà chưa vội là sao?")),
 dict(k='giay', cap=('THU NHẬP CẢ NHÀ', '28 TRIỆU MỖI THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='SỔ TIỀN NHÀ ANH KHOA (VÍ DỤ GIẢ ĐỊNH)', so='Bình quân lao động thành thị 10,9 triệu: Cục Thống kê, quý III/2026', dau='SỔ TAY', dieu=[
        ('Thu nhập hai vợ chồng', '28 TRIỆU/THÁNG'), ('Tiền thuê nhà', '8 TRIỆU/THÁNG'), ('Để dành được', '600 TRIỆU'), ('Bình quân lao động thành thị', '10,9 TRIỆU/THÁNG')]),
      say=("Hai mươi tám triệu là của hai người cộng lại. Mức này không thấp: "
           "theo Cục Thống kê, quý Ba, một người lao động ở thành thị bình quân gần mười một triệu mỗi tháng.")),
 D3('nh', (KHOA, 'noi', 'smile'), (NHI, 'noi', 'smile'), 'TRƯA THỨ HAI 28/12 · QUẦY GIAO DỊCH', ('VAY 2,52 TỶ, 25 NĂM', 'THÁNG ĐẦU KHOẢNG 26,3 TRIỆU'),
    ("Trưa thứ Hai, hai người ra ngân hàng hỏi vay. Phần tự có còn thiếu bốn trăm tám mươi triệu, tạm coi người nhà cho mượn, chưa tính tiền trả khoản này. Vay hơn hai tỷ rưỡi trong hai mươi lăm năm, lãi em giả định tám phẩy năm phần trăm, tính theo năm, trả gốc đều, lãi tính trên nợ còn lại. "
     "Tháng đầu trả cả gốc lẫn lãi hơn hai mươi sáu triệu."), nv=True),
 D3('nh', (NHI, 'dienthoai', 'worried'), (KHOA, 'noi', 'worried'), 'TRƯA THỨ HAI 28/12 · QUẦY GIAO DỊCH', ('"CÒN CHƯA TỚI 2 TRIỆU', 'THÌ ĂN BẰNG GÌ ANH?"'),
    ("Thu nhập hai mươi tám triệu, trả nợ hơn hai mươi sáu triệu. Chị Nhi hỏi khẽ: còn chưa tới hai triệu thì ăn bằng gì? "
     "Chị cầm tờ gấp về, tới bãi xe mới đọc dòng cuối, rồi chụp lại, không nói gì."), nguoc=True, nv=True),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: nhà đất đóng băng 2011–2013', cap=('CUỐI NĂM 2012, TP.HCM', 'HƠN 28.000 CĂN CHƯA CÓ CHỦ'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · CĂN HỘ TP.HCM QUÝ IV/2012', so='CBRE, theo VnExpress 3/1/2013', dau='LẦN TRƯỚC', dieu=[
        ('Chào bán, chưa có chủ', 'HƠN 28.000 CĂN'), ('Giá', 'GIẢM Ở MỌI PHÂN KHÚC'), ('Người mua tìm nhiều', '10 ĐẾN 14 TRIỆU/M2'), ('CBRE: hết thừa cung cần', 'ÍT NHẤT 5 NĂM')]),
      say=("Nhà ế hàng loạt, Việt Nam từng gặp rồi, thời đóng băng từ năm hai nghìn không trăm mười một tới năm hai nghìn không trăm mười ba. "
           "Theo công ty nghiên cứu CBRE, cuối năm hai nghìn không trăm mười hai, riêng thành phố có hơn hai mươi tám nghìn căn chào bán mà chưa có chủ. Loại người mua tìm nhiều nhất là nhà giá rẻ.")),
 dict(k='giay', cap=('GIỮA NĂM 2014', 'BÌNH QUÂN KHOẢNG 1,5 TỶ/CĂN'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · CHUNG CƯ TỒN KHO CẢ NƯỚC', so='Bộ Xây dựng, theo Báo Đầu tư 13/6/2014', dau='LẦN TRƯỚC', dieu=[
        ('Số căn tồn', '17.445 CĂN'), ('Giá trị', '26.512 TỶ'), ('Bình quân mỗi căn (em tính)', 'KHOẢNG 1,5 TỶ')]),
      say=("Tới giữa năm hai nghìn không trăm mười bốn, Bộ Xây dựng đếm cả nước còn hơn mười bảy nghìn căn chung cư tồn kho. "
           "Chia bình quân khoảng một tỷ rưỡi một căn. Còn bây giờ, chia bình quân là hơn bốn tỷ, tính theo tiền của từng thời. Hai số do hai nơi đếm, chỉ nên xem để hình dung.")),
 dict(k='checklist', anh=SG, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: hàng chục nghìn căn ế', V_), ('Giống: giá đã có giảm', V_), ('Khác: bình quân 1,5 và 4,2 tỷ', R_), ('Khác: nay có đề án 1 triệu căn', G_)],
      say=("Hai điểm giống: hàng chục nghìn căn chưa bán được, và giá đã có giảm. Theo hiệp hội, từ đầu năm hai nghìn không trăm hai mươi sáu, giá chung cư giảm trung bình từ năm phần trăm tới mười lăm phần trăm. "
           "Hai điểm khác: giá trị chia bình quân mỗi căn nay cao hơn, và nay có đề án một triệu căn nhà ở xã hội.")),
 D3('pk', (KHOA, 'noi', 'worried'), (NHI, 'noi', 'worried'), 'TỐI THỨ HAI 28/12 · PHÒNG THUÊ', ('BA CÂU HỎI', 'TRÊN MẶT SAU TỜ BÁO GIÁ'),
    ("Tối đó, chị Nhi ghi ba câu lên mặt sau tờ báo giá. Bốn cái tên thì liên quan gì? "
     "Dòng cuối tờ gấp thì liên quan gì? Câu bên em chưa vội thì liên quan gì tới nhà mình?")),
 # ---- Chương 4
 D3('vp', HUY, (KHOA, 'noi', 'worried'), 'CHIỀU THỨ BA 29/12 · VĂN PHÒNG', ('"NHÀ Ế THẾ', 'SAO EM CHƯA MUA NỔI HẢ ANH?"'),
    ("Chiều thứ Ba, hai vợ chồng ghé văn phòng em. Anh Khoa hỏi thẳng: nhà ế thế, sao em vẫn chưa mua nổi? "
     "Em bảo anh chị đặt ba chi tiết lên bàn, theo đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (NHI, 'noi', 'worried'), 'CHI TIẾT 1 · BỐN CÁI TÊN KHOANH BÚT ĐỎ', ('CHI TIẾT 1: 4 NƠI GIỮ', 'KHOẢNG 76% SỐ CĂN TỒN'),
    ("Chi tiết một, bốn cái tên: Hưng Yên, Hà Nội, Đà Nẵng, Bắc Ninh. Em cộng lại, bốn nơi này giữ khoảng bảy mươi sáu phần trăm số căn chung cư tồn kho trong báo cáo. "
     "Trong bốn tên này không có Thành phố Hồ Chí Minh, nơi anh chị đang đi làm. Nhà ế ở Hưng Yên thì không kéo giá căn hộ gần chỗ làm của anh chị xuống ngay được."), nguoc=True),
 dict(k='giay', cap=('TP.HCM: 1.266 CĂN TỒN', 'BÌNH QUÂN KHOẢNG 3,6 TỶ'), cols=CC, moc=True, giay=dict(
        tieu_de='CHUNG CƯ TỒN KHO TP.HCM · ĐẾN 30/11/2026', so='HoREA, 15 dự án có báo cáo · Việt Báo 11/12/2026', dau='TIN THẬT', dieu=[
        ('Chung cư tồn kho', '1.266 CĂN'), ('Trong đó thương mại', '1.209 CĂN, HƠN 4.350 TỶ'), ('Bình quân mỗi căn (em tính)', 'KHOẢNG 3,6 TỶ'), ('Nhà xã hội', '57 CĂN')]),
      say=("Riêng thành phố, tới cuối tháng Mười Một, các chủ đầu tư báo cáo hơn một nghìn hai trăm căn chung cư tồn kho. Số này chỉ gồm mười lăm dự án, chưa phải cả thị trường. "
           "Chia bình quân, một căn thương mại cũng khoảng ba tỷ sáu trăm triệu, đúng tầm căn anh chị vừa xem.")),
 D3('vp', HUY, (KHOA, 'noi', 'worried'), 'CHI TIẾT 2 · DÒNG CUỐI TỜ GẤP NGÂN HÀNG', ('CHI TIẾT 2: SAU ƯU ĐÃI', 'LÃI PHỔ BIẾN 13 ĐẾN 15%'),
    ("Chi tiết hai, dòng cuối tờ gấp: hết thời gian ưu đãi, lãi sẽ tính lại theo thị trường. "
     "Theo báo cáo của hiệp hội, lãi vay mua nhà sau ưu đãi đang phổ biến từ mười ba đến mười lăm phần trăm, tính theo năm. "
     "Lãi thấp chỉ là mấy năm đầu, còn khoản nợ kéo dài hai mươi lăm năm."), nguoc=True),
 dict(k='bars', anh=TD, cap=('GIÁ GIẢM 15%', 'VẪN PHẢI TRẢ 28,5 TRIỆU'), cols=CR, moc=True,
      top='TIỀN TRẢ MỖI THÁNG, TRIỆU ĐỒNG · THU NHẬP CẢ NHÀ 28 TRIỆU · EM TỰ TÍNH, VÍ DỤ GIẢ ĐỊNH',
      bars=[('Lãi 8,5% lúc đầu', 26.25, V_, '26,3 TRIỆU'), ('Lãi 13%, năm 3', 33.5, R_, '33,5 TRIỆU'), ('Giá bớt 15%', 28.5, R_, '28,5 TRIỆU')],
      say=("Em tính thử. Sau hai năm ưu đãi, lãi lên mười ba phần trăm, mỗi tháng phải trả hơn ba mươi ba triệu, nhiều hơn cả thu nhập. "
           "Giả sử căn nhà bớt hẳn mười lăm phần trăm, khoản trả vẫn hơn thu nhập một chút. Giá có giảm, mà lãi ăn mất phần giảm. Ngay cả lúc còn ưu đãi, tiền trả đã ngốn gần hết lương hai người.")),
 D3('vp', HUY, (NHI, 'noi', 'worried'), 'CHI TIẾT 3 · CÂU "BÊN EM CHƯA VỘI"', ('CHI TIẾT 3: VỐN VAY KINH DOANH', 'TĂNG 19,59%, MUA NHÀ TĂNG 1,02%'),
    ("Chi tiết ba, câu bên em chưa vội. Từ đầu năm tới cuối tháng Tám, tiền ngân hàng cho vay kinh doanh bất động sản tăng gần hai mươi phần trăm. "
     "Còn tiền cho người dân vay mua nhà chỉ tăng khoảng một phần trăm. Em đoán, một số bên bán vẫn còn vốn vay nên chưa phải bán gấp. Báo cáo không viết thẳng như vậy."), nguoc=True),
 dict(k='text', anh=CCU, cap=('63,6% CHỦ ĐẦU TƯ ĐƯỢC HỎI', 'KHÓ XOAY TIỀN NGẮN HẠN'), cols=CC,
      say=("Cũng phải nói chiều ngược lại. Cùng báo cáo ấy, hơn sáu mươi ba phần trăm chủ đầu tư gặp khó về tiền mặt ngắn hạn. "
           "Nên có nơi sẽ phải bớt giá, có nơi thì chưa. Đi hỏi từng nơi vẫn hơn ngồi đoán cả thị trường.")),
 D3('vp', HUY, (KHOA, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA ANH KHOA', ('GIÁ CÓ GIẢM', 'NHƯNG CHƯA TỚI TẦM NHÀ MÌNH'),
    ("Vậy em trả lời thẳng. Giá có rẻ hơn đầu năm, nhưng chưa tới tầm nhà anh Khoa, vì nhà ế phần lớn ở nơi khác, căn tồn thì đắt, và lãi sau ưu đãi quá cao. "
     "Nếu chỉ dành bốn mươi phần trăm thu nhập trả nợ, với lãi mười ba phần trăm, nhà mình vay được chừng tám trăm triệu. Cộng tiền để dành, tầm mua là khoảng một tỷ bốn trăm triệu.")),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường cho vợ chồng anh Khoa', anh=HCM, cap=('3 CON ĐƯỜNG', 'VỚI TẦM TIỀN 1,4 TỶ'), cols=CC, moc=True,
      cards=[('HỎI NHÀ Ở XÃ HỘI', '12,4 đến 35,3 triệu/m2', 'Mới 1.975 căn đủ điều kiện bán'), ('THUÊ TIẾP, ĐỂ DÀNH', 'Giữ 600 triệu sinh lãi', 'Dò giá lại mỗi quý'), ('MUA CĂN NHỎ, XA HƠN', 'Vay không quá 800 triệu', 'Tính cả tiền đi lại')],
      say=("Em không chọn thay anh chị. Một, hỏi nhà ở xã hội: ở thành phố, giá từ hơn mười hai đến hơn ba mươi lăm triệu đồng một mét vuông. Nhưng mới gần hai nghìn căn đủ điều kiện bán, và người mua phải được xét duyệt. Căn năm mươi mét vuông ở mức giá cao nhất vẫn vượt tầm này. "
           "Hai, thuê tiếp, để dành thêm, dò giá lại mỗi quý. Ba, mua căn nhỏ hơn, xa hơn, nhưng cộng cả tiền đi lại.")),
 dict(k='call', cap=('"TẾT NÀY CON', 'CHƯA MUA NHÀ MẸ Ạ"'), cols=CC, moc=True, call=dict(ten='Mẹ (quê)', phu='Đang gọi', mau=G_, loi=[
        'Tết này con chưa mua nhà mẹ ạ', 'Con đi hỏi nhà ở xã hội trước', 'Tiền để dành vẫn còn nguyên']),
      say=("Tối thứ Tư, chị Nhi gọi về quê, báo mẹ: Tết này chưa mua nhà. Qua nghỉ lễ, chị đi hỏi hồ sơ nhà ở xã hội trước. Tiền để dành vẫn còn nguyên.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=SG2, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN TRẢ NỢ SO VỚI THU NHẬP'), cols=CC, moc=True,
      items=[('Vay 1 tỷ: khoảng 14 triệu/tháng', X_), ('A. Dưới 40% thu nhập', G_), ('B. Từ 40 đến 60%', V_), ('C. Trên 60%', R_)],
      say=("Phép thử cho nhà mình. Cứ vay một tỷ trong hai mươi lăm năm, lãi mười ba phần trăm, tháng đầu trả khoảng mười bốn triệu. "
           "Vay hai tỷ là khoảng hai mươi tám triệu. Lấy số ấy chia cho thu nhập cả nhà. A, dưới bốn mươi phần trăm. B, từ bốn mươi đến sáu mươi. C, trên sáu mươi. "
           "Mốc này em tự đặt để anh chị soi. Ở C, chỉ cần một người nghỉ việc là hụt tiền trả nợ.")),
 dict(k='checklist', anh=Q7, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KHI ĐẶT CỌC'), cols=CC, moc=True,
      items=[('Tồn kho ở đúng nơi mình ở', V_), ('Lãi sau ưu đãi, ghi rõ cách tính', V_), ('Giá người khác thật sự đã mua', V_)],
      say=("Ba điều nên theo dõi. Một, tồn kho ở đúng nơi mình định ở, đừng nhìn số cả nước. "
           "Hai, lãi sau ưu đãi, đòi ghi rõ cách tính. Ba, giá người ta thật sự đã mua, không phải giá trên tờ rao.")),
 D3('cf', (KHOA, 'noi', 'relief'), (NHI, 'noi', 'smile'), 'KẾT · TỐI THỨ NĂM 31/12 · QUÁN CÀ PHÊ VỈA HÈ', ('TỜ BÁO GIÁ GẤP LẠI', 'CHƯA ĐẶT CỌC'),
    ("Tối cuối năm, hai vợ chồng ngồi lại quán vỉa hè. Anh Khoa gấp tờ báo giá, ghi ra mặt sau: vay không quá tám trăm triệu. "
     "Chị Nhi cười: nhà ế là chuyện của người bán, còn trả nợ hai mươi lăm năm là chuyện của mình."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN TRẢ NỢ SO VỚI THU NHẬP'), cols=CC,
      say=("Nếu vay mua căn nhà đang nhắm, tiền trả mỗi tháng chiếm bao nhiêu thu nhập nhà anh chị: A, dưới bốn mươi phần trăm, B, từ bốn mươi đến sáu mươi, hay C, trên sáu mươi?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Chung Cư Tồn Kho 70.609 Căn, Thu Nhập 28 Triệu Mua Nổi?'
MT = ("Chung cư tồn kho 70.609 căn, trị giá khoảng 298.732 tỷ đồng, tăng hơn 300% (HoREA, tổng hợp 32 địa phương, 11 tháng 2026). Em chia bình quân: khoảng 4,2 tỷ đồng một căn. "
      "Nhà ế nhiều như vậy, sao vợ chồng thu nhập bình thường vẫn chưa mua nổi, và giá chung cư có rẻ hơn không? "
      "Anh Khoa và chị Nhi đang thuê trọ ở TP.HCM, hai người cộng lại thu nhập 28 triệu đồng/tháng (giả định). Ba chi tiết, một lần trước (nhà đất đóng băng 2011–2013) và một phép thử 5 phút. "
      "Sổ tiền và căn hộ 3,6 tỷ của gia đình anh Khoa là ví dụ giả định để minh hoạ cách tính.\n\n"
      "Nguồn số liệu:\n"
      "• Tạp chí Doanh nghiệp và Hội nhập 25/12/2026; Việt Báo 26/12/2026 (dẫn báo cáo HoREA): tồn kho, giao dịch, giá căn hộ, nhà ở xã hội và các số liệu đi kèm trong báo cáo. Hai bài không ghi lại mốc so sánh ở riêng dòng chung cư tăng hơn 300%; tổng tồn kho được so với cùng kỳ năm 2025\n"
      "• Việt Báo 11/12/2026 (HoREA): số liệu tại TP.HCM đến 30/11/2026\n"
      "• 24HMoney 18/10/2026 (Bộ Xây dựng): quý III/2026 cả nước tồn kho 15.319 căn chung cư, khác xa bản tổng hợp của HoREA, chưa thấy nguồn giải thích; 24HMoney 21/8/2026: cách tính tồn kho của Bộ Xây dựng\n"
      "• Cục Thống kê 3/10/2026: thu nhập bình quân lao động thành thị quý III/2026 là 10,9 triệu đồng/tháng\n"
      "• Lần trước – VnExpress 3/1/2013 (CBRE): cuối 2012 TP.HCM hơn 28.000 căn hộ đã chào bán chưa có chủ; Báo Đầu tư 13/6/2014 (Bộ Xây dựng): cả nước tồn 17.445 căn chung cư, 26.512 tỷ đồng\n"
      "• Em tự tính: bình quân mỗi căn = giá trị tồn kho chia số căn; khoản trả hằng tháng theo cách trả gốc đều 25 năm, tự có 30%, lãi vay 8,5%/năm lúc đầu, thu nhập và giá nhà là giả định. Mốc A/B/C là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-02', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu lùi ngày đăng thì kiểm lại: Bộ Xây dựng đã công bố tồn kho quý IV/2026 chưa, HoREA có đính chính 70.609 căn không',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['chung cư tồn kho', 'giá chung cư', 'tồn kho chung cư tăng 300%', 'giá chung cư TP.HCM', 'giá chung cư 2027', 'mua nhà trả góp', 'vay mua nhà', 'nhà ở xã hội TP.HCM', 'bất động sản 2027', 'chứng khoán Huy Nguyễn'],
    bia_hook=['TỒN 70.609 CĂN', 'TĂNG HƠN 300%'], badge='CHUNG CƯ 11 THÁNG 2026', bia_anh=HCM,
    bia_hook_b=['TỒN 70.609', 'MUA BÁN 60.299'], badge_b='CĂN HỘ · 11 THÁNG 2026',
    bia_hook_c=['298.732 TỶ', 'NHÀ CHƯA BÁN?'], badge_c='GIÁ CÓ RẺ HƠN KHÔNG?',
    reel_hook='CHUNG CƯ TỒN KHO TĂNG HƠN 300%|SAO VẪN CHƯA MUA NỔI???',
    fb_post=("Chung cư tồn kho 70.609 căn, tăng hơn 300% (HoREA, 32 địa phương, 11 tháng 2026). Chia bình quân khoảng 4,2 tỷ đồng một căn.\n"
             "👉 Hai vợ chồng thuê trọ ở TP.HCM, hai người thu nhập 28 triệu mỗi tháng (ví dụ): đã mua nổi chưa?\n👉 Lần đóng băng 2011–2013 giống và khác gì?\n"
             "Ba chi tiết và một phép thử 5 phút trước khi vay mua nhà.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: TỒN KHO CHUNG CƯ TĂNG MẠNH, SAO CHƯA MUA NỔI (NV1 27/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ntp = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ntp, len(S)))
    print('ảnh thật File:', sum(1 for c in S if str(c.get('anh', '')).startswith('File:')))
    from collections import defaultdict
    bc = defaultdict(int)
    for c in S:
        if c['k'] == '3d': bc[c['set']] += len(c['say'].split())
    print('bối cảnh 3D:', {k: '%.1f%%' % (100 * v / t3) for k, v in bc.items()}, '| số bối cảnh', len(bc))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
