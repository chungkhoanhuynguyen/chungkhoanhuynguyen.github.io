# -*- coding: utf-8 -*-
# NV1 24/12/2026 – VIDEO DÀI kênh chính "Nhập Khẩu Từ Trung Quốc 240 Tỷ USD, Xuất 90,5 Tỷ: Mua Gì?" (KEY CH2912HT, lô 20261224_0103, đăng thứ Ba 29/12/2026 12:00)
# Đề: VIỆT NAM MUA GÌ CỦA TRUNG QUỐC MÀ HƠN 200 TỶ ĐÔ? (xu hướng tuần "What Does Vietnam Buy From China That Costs Over $240 Billion?"). Góc túi tiền:
#   phần lớn hàng nhập không vào chợ mà vào nhà máy; nhập siêu với Trung Quốc đi cùng xuất siêu sang Mỹ. Trung tính, không chính trị. Không nhắc nhập siêu chung kiểu CH1812SP.
# Nguồn (đã mở trang gốc 24/12/2026, đọc ngày đăng):
#  - Báo Văn hoá 21/12/2026 (số liệu sơ bộ Cục Hải quan), 11 tháng 2026: nhập khẩu từ Trung Quốc 240,05 tỷ USD (+43,1%); xuất sang Trung Quốc 90,5 tỷ USD (+43,3%);
#    nhập siêu 149,5 tỷ USD (149,53 ở chú thích); nhập từ Trung Quốc: máy vi tính, sản phẩm điện tử và linh kiện 94,05 tỷ USD; máy móc thiết bị 43,23 tỷ USD; vải các loại hơn 10 tỷ USD.
#  - Thời báo Tài chính Việt Nam 3/12/2026 (Cục Thống kê, Bộ Tài chính): Hoa Kỳ là thị trường xuất khẩu lớn nhất, 179,03 tỷ USD; xuất siêu sang Hoa Kỳ 157,67 tỷ USD (+29,5%);
#    Trung Quốc là thị trường nhập khẩu lớn nhất, 240,05 tỷ USD; nhập siêu từ Trung Quốc 149,53 tỷ USD.
#    (Báo Đầu tư 3/12/2026 ghi xuất siêu Hoa Kỳ 157,68 – lệch 0,01 do làm tròn; lời đọc nói "gần một trăm năm mươi tám tỷ", thẻ ghi 157,67 theo Thời báo Tài chính.)
#  - Báo Đấu thầu 3/12/2026 và Báo Đầu tư 3/12/2026, 11 tháng 2026: tổng nhập khẩu 572,49 tỷ USD; nhập siêu chung 7,81 tỷ USD (cùng kỳ năm trước xuất siêu 20,63 tỷ);
#    tư liệu sản xuất 538,71 tỷ USD, chiếm 94,1%; vật phẩm tiêu dùng 33,78 tỷ USD, chiếm 5,9% (tính chung MỌI thị trường, không riêng Trung Quốc);
#    khu vực FDI nhập 426,12 tỷ USD (+45,9%), xuất 461,02 tỷ USD (+37,3%, 81,6%); khu vực trong nước xuất 103,66 tỷ USD (+9,0%).
#  - Báo Đầu tư 10/7/2026 (Cục Hải quan, 6 tháng đầu 2026): doanh nghiệp FDI tăng nhập nguyên liệu đầu vào "để đáp ứng nhu cầu từ các thị trường xuất khẩu chủ lực như Mỹ, EU và Đông Bắc Á".
#  - Việt Báo 5/12/2026 (theo Thương hiệu & Công luận): Trung Quốc, Hàn Quốc, ASEAN "cung cấp lượng lớn hàng hóa đầu vào cho hoạt động sản xuất trong nước"; giữ lại giá trị gia tăng trong nước còn hạn chế.
#  - Lần trước: The Leader 28/12/2019 (Tổng cục Thống kê): năm 2019 Hoa Kỳ là thị trường xuất khẩu lớn nhất, xuất sang Hoa Kỳ tăng 28%; Trung Quốc là thị trường nhập khẩu lớn nhất, nhập tăng 15%.
#    VnEconomy 27/12/2019 (Tổng cục Thống kê, SỐ ƯỚC): xuất khẩu khu vực trong nước tăng 17,7%, khu vực FDI tăng 4,2% (ước xuất siêu 9,9 tỷ – KHÔNG dùng).
#    Vietstock 14/1/2020 (Hải quan, số chốt): năm 2019 xuất siêu 11,12 tỷ USD (2018: 6,8 tỷ).
# Em tự tính: 240,05 - 90,5 = 149,55 (khớp 149,53 Hải quan); 240,05 tỷ / 334 ngày (1/1–30/11/2026) = 0,719 tỷ -> khoảng 720 triệu USD mỗi ngày;
#   (94,05 + 43,23) / 240,05 = 57,2% -> "hơn một nửa"; 426,12 / 572,49 = 74,4% -> "khoảng ba phần tư hàng nhập do doanh nghiệp FDI nhập".
#   KHÔNG nói "linh kiện Trung Quốc nào đi Mỹ bao nhiêu" – không có số tách; chỉ nói hai số đi cạnh nhau và nguồn nói nhập đầu vào để phục vụ thị trường xuất khẩu.
# Chị Diệp, Khoa là nhân vật minh hoạ; thu nhập, đơn hàng của họ là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261224_0103'
KEY = 'CH2912HT'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
KCN = 'File:Song Cong 1 Industrial Park 1.jpg'
CANG = 'File:Haiphong industrial park and docks in 2015 02.jpg'
PHO = 'File:Old Quarter street scene, Hanoi (9) (38441045676).jpg'
XE = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
CHUNGCU = 'File:Hoang Mai apartment complexes in 2016.jpg'
CHO = 'File:Hanoi - Vegetables for sale.jpg'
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

DIEP = 'trang'; KHOA = 'cuong'
S = [
 dict(k='noti', ch='Mở đầu', cap=('NHẬP TỪ TRUNG QUỐC: 240 TỶ USD', 'XUẤT SANG: 90,5 TỶ · 11 THÁNG'), cols=CR, noti=dict(gio='21:15', ngay='Thứ Ba 22/12', items=[
        ('Tin tức', 'Số liệu Hải quan', '11 tháng: nhập từ Trung Quốc 240,05 tỷ USD', R_),
        ('Tin tức', 'Số liệu Hải quan', 'Xuất sang Trung Quốc: 90,5 tỷ USD', V_),
        ('Tin nhắn', 'Khách quen', 'Áo này hàng bên kia về hả chị?', X_)]),
      say=("Trong nhà anh chị, bao nhiêu món đồ từng đi qua Trung Quốc? "
           "Tối thứ Ba, chị Diệp, ba mươi lăm tuổi, bán quần áo online ở Hà Đông, đọc tin trên điện thoại. Mười một tháng năm nay, nước ta mua của Trung Quốc hai trăm bốn mươi tỷ đô la hàng hoá, "
           "còn bán sang chỉ chín mươi phẩy năm tỷ.")),
 D3('pk', (DIEP, 'dienthoai', 'worried'), (KHOA, 'noi', 'smile'), 'TỐI THỨ BA · NHÀ CHỊ DIỆP, HÀ ĐÔNG', ('"TIỀN CỨ CHẢY SANG BÊN ĐÓ', 'NHÀ MÌNH CÓ SAO KHÔNG?"'),
    ("Chị Diệp lo hai chuyện. Tiền cứ chảy sang bên đó, nước mình có nghèo đi không? Hàng bên kia rẻ thế, shop nhỏ của chị bán sao lại? "
     "Khoa, em trai chị, làm kỹ thuật viên một nhà máy linh kiện ở Bắc Giang cũ. Nơi đó nay thuộc thành phố Bắc Ninh. Tối đó Khoa ghé chị. "
     "Khoa chỉ cười: chị nhìn chợ, còn em ngày nào cũng nhìn cổng nhà máy.")),
 dict(k='bignum', short=True, anh=CANG, cap=('MUA NHIỀU HƠN BÁN', '149,53 TỶ USD · 11 THÁNG 2026'), cols=CR,
      value=149.53, fmt='{:,.2f}', unit=' TỶ USD', top='NHẬP SIÊU TỪ TRUNG QUỐC 11 THÁNG 2026 · CỤC THỐNG KÊ, HẢI QUAN',
      sub='Nhập siêu: mua của một nước nhiều hơn bán cho nước đó', col=R_,
      say=("Phần chênh gọi là nhập siêu, tức mua nhiều hơn bán: gần một trăm năm mươi tỷ đô la. "
           "Nhưng đây là cú lật: đo theo một cách khác, con số này đổi nghĩa hẳn. Cuối phim có phép thử năm phút cho nhà anh chị.")),
 dict(k='chat', cap=('"TIỀN ĐỔ HẾT SANG ĐÓ', 'RỒI CÒN GÌ"'), cols=CR, chat=dict(ten='Hội shop thời trang Hà Đông', tv='128 thành viên', gio='22:30', mau=X_, msgs=[
        ('Chị Loan', 'Hàng nhập sẵn bên kia giá rẻ quá, bán sao lại'),
        ('Anh Tú', 'Mua nhiều hơn bán thế, tiền đổ hết sang đó rồi'),
        ('me', 'Em trai em bảo cứ nhìn cổng nhà máy')]),
      say=("Đêm đó, trong nhóm chat của các shop thời trang Hà Đông, ai cũng than: hàng nhập sẵn rẻ quá, tiền đổ hết sang bên kia rồi. "
           "Chị Diệp gõ lại câu của em trai.")),
 dict(k='checklist', anh=KCN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Thùng hàng ở cổng nhà máy', V_), ('2. Cuộn vải ở xưởng may', V_), ('3. Tờ thông báo tăng ca', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, những thùng hàng ở cổng nhà máy của Khoa. "
           "Hai, cuộn vải ở xưởng may chị Diệp đặt hàng. Ba, tờ thông báo tăng ca dán ở nhà ăn công nhân.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Hai trăm bốn mươi tỷ đô to cỡ nào?', cap=('11 THÁNG: 240,05 TỶ USD', 'KHOẢNG 720 TRIỆU USD MỖI NGÀY'), cols=CC, moc=True, giay=dict(
        tieu_de='HÀNG MUA TỪ TRUNG QUỐC · 11 THÁNG 2026', so='Cục Hải quan, theo Báo Văn hoá 21/12/2026', dau='TIN THẬT', dieu=[
        ('Nhập từ Trung Quốc, tăng 43,1%', '240,05 TỶ USD'), ('Chia đều 334 ngày (em tính)', 'KHOẢNG 720 TRIỆU USD')]),
      say=("Em chia đều cho ba trăm ba mươi tư ngày từ đầu năm tới hết tháng Mười Một: "
           "mỗi ngày khoảng bảy trăm hai mươi triệu đô la hàng đi qua biên giới và cảng biển.")),
 dict(k='giay', cap=('TRUNG QUỐC: NƠI NƯỚC TA', 'NHẬP KHẨU NHIỀU NHẤT'), cols=CC, moc=True, giay=dict(
        tieu_de='THỊ TRƯỜNG NHẬP KHẨU LỚN NHẤT', so='Cục Thống kê, theo Thời báo Tài chính VN 3/12/2026', dau='TIN THẬT', dieu=[
        ('Tổng nhập khẩu cả nước 11 tháng', '572,49 TỶ USD'), ('Nhập từ Trung Quốc', '240,05 TỶ USD')]),
      say=("Theo Cục Thống kê, Trung Quốc là thị trường nước ta nhập khẩu nhiều nhất. "
           "Tổng nhập khẩu cả nước mười một tháng là năm trăm bảy mươi hai tỷ đô la, cứ mười đồng nhập khẩu thì hơn bốn đồng mua từ Trung Quốc.")),
 dict(k='text', anh=PHO, cap=('ĐIỀU NÀY NGHĨA LÀ GÌ', 'VỚI TÚI TIỀN ANH CHỊ?'), cols=CC,
      say=("Điều này nghĩa là gì với túi tiền anh chị? Nếu số hàng ấy đổ hết ra chợ, mỗi nhà hẳn phải mua rất nhiều đồ bên kia.")),
 dict(k='noti', cap=('LỊCH SỬ MUA HÀNG CỦA CHỊ DIỆP', 'CẢ NĂM: VÀI MÓN'), cols=CC, moc=True, noti=dict(gio='22:50', ngay='Thứ Ba 22/12', items=[
        ('Đơn hàng', 'Ứng dụng mua sắm', 'Củ sạc điện thoại · đã giao', V_),
        ('Đơn hàng', 'Ứng dụng mua sắm', 'Nồi cơm điện · đã giao', V_),
        ('Đơn hàng', 'Ứng dụng mua sắm', 'Móc treo quần áo · đã giao', V_)]),
      say=("Chị Diệp mở lịch sử mua hàng của mình cả năm: một củ sạc điện thoại, một nồi cơm, mấy bộ móc treo quần áo. "
           "Vậy hàng trăm tỷ đô kia đi đâu?")),
 dict(k='text', anh=CHO, cap=('Ở CHỢ CÓ HÀNG NHẬP', 'NHƯNG BAO NHIÊU?'), cols=CC,
      say=("Ở chợ, hàng nhập bày bán là có thật. Câu hỏi là nó chiếm bao nhiêu trong hai trăm bốn mươi tỷ đô.")),
 D3('cf', (KHOA, 'dienthoai', 'smile'), (DIEP, 'noi', 'worried'), 'SÁNG THỨ TƯ · QUÁN TRÀ ĐÁ GẦN BẾN XE', ('"CHỊ ĐỂ Ý XEM, XE CONTAINER', 'VÀO CỔNG RỒI CÒN RA CỔNG"'),
    ("Sáng thứ Tư, hai chị em uống trà đá gần bến xe trước khi Khoa về Bắc Ninh. "
     "Khoa kể, cổng nhà máy em ngày nào cũng có xe container vào, xe container ra. "
     "Chị Diệp hỏi, thế hàng vào là hàng gì? Khoa bảo, trưa nay em chụp cho chị xem.")),
 dict(k='chat', cap=('ẢNH KHOA GỬI LÚC 12:40', 'TRƯA THỨ TƯ'), cols=CC, moc=True, chat=dict(ten='Khoa', tv='Em trai', gio='12:40', mau=G_, msgs=[
        ('Khoa', '[Ảnh] Thùng hàng ở cổng sáng nay'),
        ('Khoa', '[Ảnh] Chữ in bên ngoài em không đọc được'),
        ('me', 'Gửi chị làm gì thế em?')]),
      say=("Trưa thứ Tư, Khoa gửi hai tấm ảnh thùng hàng ở cổng nhà máy. Chữ in bên ngoài, Khoa cũng không đọc được. "
           "Chị Diệp lưu ảnh lại, chưa hiểu vì sao em gửi.")),
 dict(k='text', anh=KCN, cap=('KHU CÔNG NGHIỆP', 'MIỀN BẮC'), cols=CC,
      say=("Ở các khu công nghiệp phía Bắc, xe container ra vào như thế mỗi ngày.")),
 D3('nh', (DIEP, 'noi', 'worried'), None, 'SÁNG THỨ NĂM · QUẦY GIAO DỊCH, HÀ ĐÔNG', ('"CHỊ CHUYỂN TIỀN ĐẶT', 'LÔ VÁY TẾT CHO XƯỞNG"'),
    ("Sáng thứ Năm, chị Diệp ra quầy giao dịch chuyển tiền đặt cọc lô váy Tết cho một xưởng may nhỏ ở Hà Đông. "
     "Chị không nhập áo bên kia về bán: chị đặt xưởng trong nước may theo mẫu của chị. "
     "Nhân viên quầy hỏi nội dung chuyển khoản, chị ghi: cọc váy Tết, ba trăm chiếc."), nv=True),
 dict(k='giay', cap=('HOÁ ĐƠN ĐẶT CỌC', 'LÔ VÁY TẾT · 300 CHIẾC'), cols=CC, moc=True, giay=dict(
        tieu_de='PHIẾU ĐẶT HÀNG XƯỞNG MAY (GIẢ ĐỊNH)', so='Hà Đông · thứ Năm 24/12', dau='SỔ TAY', dieu=[
        ('Váy Tết, may theo mẫu riêng', '300 CHIẾC'), ('Đặt cọc', '30%')]),
      say=("Trong lúc chờ, chị nhớ lại hôm đi xem mẫu ở kho của xưởng. Cuộn vải xếp cao tới trần, nhãn in chữ chị không đọc được. "
           "Chị chụp lại, chưa nghĩ gì thêm.")),
 D3('nh', (DIEP, 'dienthoai', 'worried'), None, 'SÁNG THỨ NĂM · QUẦY GIAO DỊCH, HÀ ĐÔNG', ('BIÊN LAI ĐẶT CỌC', 'CẤT VÀO VÍ'),
    ("Nhân viên quầy đưa lại biên lai. Chị Diệp cất vào ví. Trong điện thoại, tấm ảnh kho vải nằm cạnh hai tấm ảnh Khoa gửi."), nguoc=True, nv=True),
 dict(k='noti', cap=('THÔNG BÁO TĂNG CA', 'THÁNG 12 · NHÀ ĂN CÔNG NHÂN'), cols=CC, moc=True, noti=dict(gio='18:05', ngay='Thứ Năm 24/12', items=[
        ('Tin nhắn', 'Khoa', '[Ảnh] Tờ thông báo dán ở nhà ăn', V_),
        ('Tin nhắn', 'Khoa', 'Tăng ca hết tháng 12, kịp đơn cuối năm', V_),
        ('Tin nhắn', 'Khoa', 'Tháng này lương em khá hơn chị ạ', G_)]),
      say=("Tối thứ Năm, Khoa gửi thêm ảnh tờ thông báo dán ở nhà ăn: tăng ca đến hết tháng Mười Hai để kịp đơn hàng cuối năm. "
           "Khoa nhắn, tháng này lương em khá hơn. Chị Diệp ghép ba tấm ảnh vào một thư mục.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Lần trước: năm 2019', cap=('NĂM 2019: NHẬP TỪ TRUNG QUỐC', 'TĂNG 15% · LỚN NHẤT'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · NĂM 2019', so='Tổng cục Thống kê, theo The Leader 28/12/2019', dau='LẦN TRƯỚC', dieu=[
        ('Nhập từ Trung Quốc, thị trường lớn nhất', 'TĂNG 15%')]),
      say=("Cảnh này không phải lần đầu. Năm hai nghìn không trăm mười chín, theo Tổng cục Thống kê, Trung Quốc cũng là nơi nước ta nhập khẩu nhiều nhất, tăng mười lăm phần trăm. "
           "Nhiều người khi đó cũng lo tiền chảy sang bên kia.")),
 dict(k='giay', cap=('NĂM 2019 · CẢ NƯỚC', 'XUẤT SIÊU 11,12 TỶ USD'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · CẢ NĂM 2019, MỌI THỊ TRƯỜNG', so='Tổng cục Hải quan (số chốt), theo Vietstock 14/1/2020', dau='LẦN TRƯỚC', dieu=[
        ('Cán cân thương mại cả nước 2019', 'XUẤT SIÊU 11,12 TỶ USD'), ('Xuất siêu nghĩa là', 'BÁN NHIỀU HƠN MUA')]),
      say=("Nhưng cũng năm đó, theo số chốt của Hải quan, tính chung mọi thị trường, cả nước xuất siêu, tức bán nhiều hơn mua, mười một phẩy một tỷ đô la. "
           "Mười một tháng năm nay thì ngược lại: cả nước nhập siêu gần bảy phẩy tám tỷ.")),
 dict(k='checklist', anh=CANG, cap=('SO VỚI NĂM 2019', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: TQ là nơi nhập nhiều nhất', V_), ('Giống: nhập từ TQ tăng nhanh', V_),
             ('Khác: 2019 cả nước xuất siêu', G_), ('Khác: 2019 DN nội tăng nhanh', R_)],
      say=("Hai điểm giống: Trung Quốc là nơi nước ta mua nhiều nhất, và hàng nhập từ đó tăng nhanh. "
           "Hai điểm khác. Năm đó cả nước xuất siêu, năm nay nhập siêu. "
           "Và năm đó, theo số ước của Tổng cục Thống kê, doanh nghiệp trong nước tăng xuất khẩu mười bảy phẩy bảy phần trăm, nhanh hơn khối vốn nước ngoài; năm nay thì ngược lại.")),
 D3('pk', (DIEP, 'noi', 'worried'), None, 'TỐI THỨ SÁU · NHÀ CHỊ DIỆP', ('BA CÂU HỎI', 'TRONG SỔ BÁN HÀNG CỦA CHỊ DIỆP'),
    ("Tối thứ Sáu, chị Diệp viết ba câu vào cuối sổ bán hàng. Hai trăm bốn mươi tỷ kia mua những gì? "
     "Có bao nhiêu thật sự ra chợ, cạnh tranh với shop của chị? Và mua nhiều hơn bán như thế, nước mình có nghèo đi không?")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (DIEP, 'noi', 'worried'), 'SÁNG THỨ BẢY · VĂN PHÒNG', ('"HÀNG BÊN ĐÓ VỀ', 'RỒI ĐI ĐÂU HẢ ANH?"'),
    ("Sáng thứ Bảy, chị Diệp ghé em, mang theo ba tấm ảnh. Em ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (DIEP, 'noi', 'worried'), 'CHI TIẾT 1 · THÙNG HÀNG Ở CỔNG NHÀ MÁY', ('CHI TIẾT 1: ĐIỆN TỬ, LINH KIỆN', '94,05 TỶ USD TỪ TRUNG QUỐC'),
    ("Chi tiết một, hai tấm ảnh ở cổng. Tấm thứ hai là thùng ra: hàng thành phẩm, dán nhãn tiếng Anh. Còn thùng vào là linh kiện. Theo Hải quan, mười một tháng, nhóm máy tính, sản phẩm điện tử và linh kiện nhập từ Trung Quốc hơn chín mươi tư tỷ đô la, "
     "dẫn đầu danh sách. Đứng sau là máy móc, thiết bị, hơn bốn mươi ba tỷ."), nguoc=True),
 dict(k='bars', anh=KCN, cap=('NHẬP GÌ TỪ TRUNG QUỐC?', '11 THÁNG 2026 · TỶ USD'), cols=CC, moc=True,
      top='MỘT SỐ NHÓM HÀNG NHẬP TỪ TRUNG QUỐC 11 THÁNG 2026 · CỤC HẢI QUAN, BÁO VĂN HOÁ 21/12/2026',
      bars=[('Hàng điện tử', 94.05, R_, '94,05 TỶ'), ('Máy móc', 43.23, V_, '43,23 TỶ'), ('Vải các loại', 10.0, X_, 'HƠN 10 TỶ')],
      say=("Hai nhóm này cộng lại đã hơn một nửa số hàng mua từ Trung Quốc, em tự tính. "
           "Đó là thứ đặt vào dây chuyền, không phải thứ bày ở sạp.")),
 D3('vp', ('huy', 'chitay', 'smile'), (DIEP, 'noi', 'worried'), 'CHI TIẾT 2 · CUỘN VẢI Ở XƯỞNG MAY', ('CHI TIẾT 2: VẢI HƠN 10 TỶ USD', 'ĐẦU VÀO CHO XƯỞNG MAY'),
    ("Chi tiết hai, cuộn vải trong xưởng. Vải nhập từ Trung Quốc mười một tháng hơn mười tỷ đô la. Vải không ai mua về mặc ngay: nó đi vào xưởng may, thành chiếc váy chị Diệp bán. "
     "Tính chung mọi thị trường, Cục Thống kê xếp nhập khẩu thành hai nhóm: hàng để sản xuất, và hàng tiêu dùng."), nguoc=True),
 dict(k='giay', cap=('CẢ NƯỚC: TIÊU DÙNG CHỈ 5,9%', 'TƯ LIỆU SẢN XUẤT: 94,1%'), cols=CC, moc=True, giay=dict(
        tieu_de='NHẬP KHẨU CẢ NƯỚC CHIA THEO CÔNG DỤNG · 11 THÁNG 2026', so='Báo Đấu thầu, Báo Đầu tư 3/12/2026 · tính chung mọi thị trường', dau='TIN THẬT', dieu=[
        ('Tư liệu sản xuất: máy móc, nguyên liệu', '94,1%'), ('Vật phẩm tiêu dùng', '5,9%')]),
      say=("Tư liệu sản xuất, tức máy móc và nguyên liệu để làm ra hàng khác, chiếm chín mươi tư phẩy một phần trăm. Hàng tiêu dùng chỉ năm phẩy chín phần trăm. "
           "Điều này nghĩa là gì với túi tiền anh chị? Cứ một trăm đồng nhập khẩu, chưa tới sáu đồng là hàng tiêu dùng.")),
 D3('vp', ('huy', 'chitay', 'smile'), (DIEP, 'noi', 'worried'), 'CHI TIẾT 3 · TỜ THÔNG BÁO TĂNG CA', ('CHI TIẾT 3: XUẤT SANG MỸ', '179,03 TỶ USD · 11 THÁNG'),
    ("Chi tiết ba, tờ thông báo tăng ca. Hàng làm xong ở những nhà máy như thế bán đi đâu nhiều nhất? Theo Cục Thống kê, Mỹ là nơi nước ta xuất khẩu nhiều nhất, mười một tháng một trăm bảy mươi chín tỷ đô la. "
     "Xuất sang Mỹ nhiều hơn mua của Mỹ gần một trăm năm mươi tám tỷ đô."), nguoc=True),
 dict(k='bars', anh=CANG, cap=('HAI CHIỀU ĐI CẠNH NHAU', '11 THÁNG 2026 · TỶ USD'), cols=CC, moc=True,
      top='NHẬP SIÊU TỪ TRUNG QUỐC VÀ XUẤT SIÊU SANG MỸ · CỤC THỐNG KÊ, THỜI BÁO TÀI CHÍNH VN 3/12/2026',
      bars=[('Nhập siêu từ TQ', 149.53, R_, '149,53 TỶ'), ('Xuất siêu Mỹ', 157.67, G_, '157,67 TỶ')],
      say=("Đặt hai con số cạnh nhau: phần mua dư của Trung Quốc, và phần bán dư sang Mỹ, xấp xỉ nhau. "
           "Báo cáo không tách được bao nhiêu linh kiện Trung Quốc nằm trong hàng đi Mỹ, nên em không nói số đó.")),
 dict(k='giay', cap=('LỜI GIẢI CÚ LẬT', 'RIÊNG TQ KHÁC CẢ NƯỚC'), cols=CC, moc=True, giay=dict(
        tieu_de='NHẬP SIÊU · 11 THÁNG 2026', so='Cục Thống kê, theo Thời báo Tài chính VN, Báo Đấu thầu 3/12/2026', dau='TIN THẬT', dieu=[
        ('Riêng với Trung Quốc', '149,53 TỶ USD'), ('Chung mọi thị trường, cả nước', '7,81 TỶ USD')]),
      say=("Đây là lời giải cú lật: tính riêng Trung Quốc thì nhập siêu gần một trăm năm mươi tỷ, nhưng tính chung mọi thị trường, mười một tháng cả nước chỉ nhập siêu gần tám tỷ.")),
 dict(k='giay', cap=('KHỐI FDI NHẬP 426,12 TỶ USD', 'KHOẢNG 74% HÀNG NHẬP KHẨU'), cols=CC, moc=True, giay=dict(
        tieu_de='AI ĐỨNG TÊN NHẬP KHẨU? · 11 THÁNG 2026', so='Báo Đầu tư 3/12/2026 · Báo Đầu tư 10/7/2026 (Hải quan)', dau='TIN THẬT', dieu=[
        ('Doanh nghiệp vốn nước ngoài nhập', '426,12 TỶ USD'), ('Trên tổng 572,49 tỷ (em tính)', 'KHOẢNG 74%')]),
      say=("Ai đứng tên mua? Doanh nghiệp có vốn nước ngoài, gọi tắt là FDI, nhập khoảng bảy mươi tư phần trăm hàng nhập khẩu cả nước, em tự tính. "
           "Theo Hải quan, sáu tháng đầu năm, khối này đã tăng nhập nguyên liệu đầu vào để đáp ứng đơn từ các thị trường xuất khẩu chủ lực như Mỹ, châu Âu và Đông Bắc Á.")),
 D3('vp', ('huy', 'chitay', 'smile'), (DIEP, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA CHỊ DIỆP', ('MUA ĐẦU VÀO ĐỂ LÀM HÀNG BÁN', 'NHƯNG PHẦN GIỮ LẠI CÒN MỎNG'),
    ("Không đơn giản là tiền chảy đi: phần lớn là mua đầu vào, rồi thành hàng bán sang Mỹ, châu Âu và Đông Bắc Á. "
     "Đó là câu trả lời thẳng cho câu chị Diệp hỏi, nước mình có nghèo đi không. Mặt tốt: nguyên liệu sẵn, giá cạnh tranh, giữ việc làm cho người như Khoa. "
     "Mặt cần theo dõi: phần giá trị giữ lại trong nước còn mỏng, và doanh nghiệp trong nước năm nay chỉ tăng xuất khẩu chín phần trăm. "
     "Còn shop của chị? Hàng tiêu dùng chỉ là phần nhỏ, nhưng là phần chị đang cạnh tranh trực tiếp.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho shop chị Diệp', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO SHOP QUẦN ÁO NHỎ'), cols=CC, moc=True,
      cards=[('ĐUA GIÁ VỚI HÀNG NHẬP', 'Dễ bán nhanh', 'Lời mỏng, khó trụ lâu'), ('MẪU RIÊNG, XƯỞNG TRONG NƯỚC', 'Khách nhớ tên shop', 'Vốn đọng, cần đặt sớm'), ('KẾT HỢP CẢ HAI', 'Hàng phổ thông + mẫu riêng', 'Phải theo dõi tồn kho')],
      say=("Ba con đường, em không chọn thay chị Diệp. Một, đua giá với hàng nhập sẵn: bán nhanh nhưng lời mỏng. "
           "Hai, giữ mẫu riêng, đặt xưởng trong nước: khách nhớ shop, nhưng vốn đọng lâu hơn. "
           "Ba, kết hợp: vài mặt hàng phổ thông, cộng mẫu riêng cho dịp Tết.")),
 dict(k='call', cap=('"CHỊ GIỮ XƯỞNG CŨ', 'EM CỨ TĂNG CA CHO KỊP"'), cols=CC, moc=True, call=dict(ten='Khoa', phu='Đang gọi', mau=G_, loi=[
        'Chị hiểu thùng hàng của em rồi', 'Chị vẫn đặt xưởng cũ', 'Tết em về sớm nhé']),
      say=("Chiều thứ Bảy, chị Diệp gọi Khoa: chị hiểu rồi, thùng vào của em và cuộn vải của chị là cùng một câu chuyện. Chị vẫn đặt xưởng cũ.")),
 dict(k='text', anh=CANG, cap=('VÀO LÀ LINH KIỆN, VẢI', 'RA LÀ HÀNG THÀNH PHẨM'), cols=CC,
      say=("Ở các cảng biển, container vào mang linh kiện, vải, máy móc; container ra mang điện thoại, máy tính, quần áo đã may xong.")),
 dict(k='text', anh=XE, cap=('NHÀ ANH CHỊ', 'ĐỨNG Ở KHÚC NÀO?'), cols=CC,
      say=("Còn nhà anh chị đứng ở khúc nào của dòng hàng này?")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=CHUNGCU, cap=('PHÉP THỬ 5 PHÚT', 'THU NHẬP NHÀ MÌNH ĐI QUA ĐÂU?'), cols=CC, moc=True,
      items=[('A. Có người làm nhà máy XK', G_), ('B. Có người buôn bán hàng nhập', V_), ('C. Chỉ là người mua cuối', X_)],
      say=("Phép thử năm phút: viết ra các nguồn thu nhập trong nhà. "
           "A, có người làm ở nhà máy, khu công nghiệp làm hàng xuất khẩu. B, có người buôn bán hàng nhập hoặc hàng may từ vải nhập. "
           "C, không ai cả, nhà mình chỉ là người mua cuối cùng. Đây là mốc tự soi cho riêng mỗi nhà.")),
 dict(k='checklist', anh=PHO, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ ĐẦU THÁNG 1/2027'), cols=CC, moc=True,
      items=[('Xuất khẩu sang Mỹ cả năm 2026', V_), ('Tỷ trọng hàng tiêu dùng nhập', V_), ('Xuất khẩu của DN trong nước', V_)],
      say=("Ba điều nên theo dõi khi có số cả năm. Một, xuất khẩu sang Mỹ, con số gắn với đơn hàng của nhiều nhà máy. "
           "Hai, phần hàng tiêu dùng trong nhập khẩu, thứ cạnh tranh thẳng với sạp nhỏ. Ba, xuất khẩu của doanh nghiệp trong nước, phần giữ lại cho mình.")),
 dict(k='giay', cap=('NHÃN VÁY TẾT CỦA SHOP DIỆP', 'GHI RÕ CẢ HAI DÒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='NHÃN MÁC MỚI · VÁY TẾT', so='Shop chị Diệp · Hà Đông', dau='SỔ TAY', dieu=[
        ('Vải', 'NHẬP KHẨU'), ('May tại', 'HÀ ĐÔNG, VIỆT NAM')]),
      say=("Chị Diệp in lại nhãn váy Tết, ghi rõ hai dòng: vải nhập khẩu, may tại Hà Đông.")),
 D3('cf', (DIEP, 'noi', 'relief'), (KHOA, 'noi', 'smile'), 'KẾT · CHỦ NHẬT · QUÁN TRÀ ĐÁ', ('BA TẤM ẢNH', 'MỘT CÂU CHUYỆN'),
    ("Chủ nhật, Khoa xuống Hà Nội lấy đồ Tết. Chị Diệp mở ba tấm ảnh: thùng vào, cuộn vải, tờ tăng ca. "
     "Khoa bảo, giờ chị nhìn cổng nhà máy giống em rồi."), ch='Kết'),
 dict(k='noti', cap=('TIN NHẮN CUỐI', 'CỦA KHOA'), cols=CC, moc=True, noti=dict(gio='21:40', ngay='Chủ nhật 27/12', items=[
        ('Tin nhắn', 'Khoa', 'Nhà máy chưa báo kế hoạch tháng 1', V_),
        ('Tin nhắn', 'Khoa', 'Em sẽ để ý đơn hàng đi Mỹ chị ạ', G_)]),
      say=("Tối Chủ nhật, về tới phòng trọ, Khoa nhắn: nhà máy chưa báo kế hoạch tháng Một, em sẽ để ý xem đơn đi Mỹ năm tới thế nào.")),
 dict(k='end', cap=('A, B HAY C?', 'NHÀ ANH CHỊ Ở KHÚC NÀO?'), cols=CC,
      say=("Thu nhập nhà anh chị đi qua khúc nào của dòng hàng hai trăm bốn mươi tỷ đô? "
           "A, nhà máy làm hàng xuất khẩu. B, buôn bán hàng nhập. Hay C, chỉ là người mua cuối? Nếu là A, đơn hàng năm tới của nhà anh chị phụ thuộc vào điều gì?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Nhập Khẩu Từ Trung Quốc 240 Tỷ USD, Xuất 90,5 Tỷ: Mua Gì?'
MT = ("11 tháng năm 2026, Việt Nam nhập khẩu từ Trung Quốc 240,05 tỷ USD, xuất sang Trung Quốc 90,5 tỷ USD (số liệu sơ bộ Cục Hải quan). Mua gì mà nhiều thế, và nhà mình có sao không? "
      "Chị Diệp, 35 tuổi, bán quần áo online ở Hà Đông, và em trai Khoa, kỹ thuật viên nhà máy linh kiện ở Bắc Giang cũ (nay thuộc thành phố Bắc Ninh), lần theo ba chi tiết đời thường. "
      "Có một lần trước (năm 2019) và một phép thử 5 phút. Đơn hàng, phiếu đặt cọc của chị Diệp là ví dụ giả định để minh hoạ.\n\n"
      "Nguồn số liệu (có lời giải ba chi tiết – nên xem hết phim rồi đọc):\n"
      "• Báo Văn hoá 21/12/2026 (số liệu sơ bộ Cục Hải quan, 11 tháng 2026): nhập khẩu từ Trung Quốc, xuất khẩu sang Trung Quốc, nhập siêu; các nhóm hàng nhập từ Trung Quốc\n"
      "• Thời báo Tài chính Việt Nam 3/12/2026 (Cục Thống kê, Bộ Tài chính): thị trường xuất khẩu, nhập khẩu lớn nhất; cán cân thương mại với từng thị trường 11 tháng 2026\n"
      "• Báo Đấu thầu 3/12/2026, Báo Đầu tư 3/12/2026: tổng nhập khẩu, nhập siêu chung 11 tháng 2026; nhập khẩu chia theo công dụng (tính chung mọi thị trường); khu vực FDI và khu vực trong nước\n"
      "• Báo Đầu tư 10/7/2026 (Cục Hải quan, 6 tháng đầu 2026): nhập khẩu của khối doanh nghiệp vốn nước ngoài\n"
      "• Việt Báo 5/12/2026 (theo Thương hiệu & Công luận): giá trị gia tăng giữ lại trong nước còn hạn chế\n"
      "• Lần trước – The Leader 28/12/2019 (Tổng cục Thống kê): nhập khẩu từ Trung Quốc năm 2019; Vietstock 14/1/2020 (Tổng cục Hải quan, số chốt): cán cân thương mại năm 2019; VnEconomy 27/12/2019 (Tổng cục Thống kê, số ước): xuất khẩu khu vực trong nước và FDI năm 2019\n"
      "• Em tự tính: chia đều nhập khẩu từ Trung Quốc cho 334 ngày (1/1–30/11/2026); tỷ trọng hai nhóm hàng lớn nhất trong nhập khẩu từ Trung Quốc; tỷ trọng khối FDI trong tổng nhập khẩu. "
      "Báo cáo chính thức không tách nguồn gốc đầu vào trong từng lô hàng xuất khẩu. Mốc A/B/C trong phép thử là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-29', gio_goi_y='12:00', gio='12:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 29/12 đã đủ thì chuyển 30/12 12:00 (kiểm lại: Cục Hải quan đã công bố số chính thức 11 tháng hoặc số cả năm 2026 chưa – nếu có số mới thì sửa thẻ, ghi đúng kỳ)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['nhập khẩu từ Trung Quốc', 'nhập siêu Trung Quốc', 'Việt Nam mua gì của Trung Quốc', 'xuất nhập khẩu 11 tháng 2026', 'hàng Trung Quốc',
          'thương mại Việt Nam Trung Quốc', 'vĩ mô chạm túi tiền', 'chứng khoán Huy Nguyễn'],
    bia_hook=['HÀNG VÀO 240', 'HÀNG RA 90,5'], badge='TỶ USD · 11 THÁNG 2026', bia_anh=HCM,
    bia_hook_b=['HÀNG TQ VỀ', 'ĐI ĐÂU???'], badge_b='THÙNG HÀNG Ở CỔNG',
    bia_hook_c=['NHẬP SIÊU', '149,5 TỶ ĐÔ'], badge_c='HẢI QUAN · 11 THÁNG',
    reel_hook='MUA TRUNG QUỐC 240 TỶ ĐÔ|HÀNG ĐI ĐÂU HẾT???',
    fb_post=("11 tháng 2026, Việt Nam nhập từ Trung Quốc 240,05 tỷ USD, xuất sang 90,5 tỷ USD (Cục Hải quan). Mua gì mà nhiều thế?\n"
             "👉 Chiếc điện thoại, bộ quần áo trong nhà – có phải phần lớn số hàng ấy không?\n👉 Năm 2019 cũng từng có cảnh này – lần này giống và khác gì?\n"
             "Ba chi tiết và một phép thử 5 phút cho thu nhập nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: VIỆT NAM MUA GÌ CỦA TRUNG QUỐC (NV1 24/12/2026). %d cảnh 3D.\n" % n3 +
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
