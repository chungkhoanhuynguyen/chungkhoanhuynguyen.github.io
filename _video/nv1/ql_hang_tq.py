# -*- coding: utf-8 -*-
# NV1 4/12/2026 01:03 – VIDEO DÀI kênh chính "212 tỷ USD hàng Trung Quốc, giá xuất xưởng tăng 5,7%: hàng rẻ còn rẻ mãi?" (đăng 6/12/2026 07:00)
# Lý do chọn: đề giao (hàng Trung Quốc giá rẻ – người mua lợi, người bán nhỏ đau); số 10 tháng 2026 vừa công bố (Cục Hải quan 11/11, Cục Thống kê 3/11);
#   giá xuất xưởng Trung Quốc vừa tăng 5,7% (10/2026) sau 41 tháng giảm – cú lật "rẻ mãi?". Không trùng các đề 7 ngày.
# Lưu ý trung thực: số liệu 2026 cho thấy giảm phát giá sản xuất ở Trung Quốc ĐÃ KẾT THÚC từ 3/2026 (không còn "đang giảm phát") – kịch bản nói đúng như vậy.
#   Hơn một nửa giá trị nhập từ Trung Quốc là linh kiện điện tử + máy móc (em tự tính: (81,25+38,78)/212,46 = 56,5%) – không phải hàng tiêu dùng; nói rõ trong lời.
#   "4–5 triệu đơn/ngày" là số Bộ Tài chính nêu cuối 2024 (VnEconomy 2/12/2024, VCCI 14/7/2025) – lời nói rõ mốc thời gian.
# Cách tính: 212,46 – 77,52 = 134,94 (khớp Cục Thống kê); gần 42% = 212,46/511,31 = 41,55%; 12,6 triệu tấn HRC nhập > 8,5 triệu tấn năng lực trong nước (VCCI 28/2/2025).
# Lộc, Mai, Ngân, ông Tư là nhân vật hư cấu; mọi số nhà Lộc là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH"). Không nêu tên sàn thương mại điện tử.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261204_0103'
KEY = 'CH0612TQ'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
CONT = 'ov:shipping containers port aerial||container ship port'
MAY = 'ov:sewing machines small garment workshop||sewing machine fabric'
GOI = 'ov:cardboard parcels delivery boxes stack||parcel boxes'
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
 dict(k='noti', ch='Mở đầu', cap=('212 TỶ USD HÀNG TRUNG QUỐC', 'GIÁ XUẤT XƯỞNG TĂNG 5,7%'), cols=CC, noti=dict(gio='20:40', ngay='Thứ Năm 3/12', items=[
        ('Tin tức', 'Theo Cục Hải quan · 11/11/2026', '10 tháng 2026: Việt Nam nhập 212,46 tỷ USD hàng từ Trung Quốc, tăng 40,5%', V_),
        ('Tin tức', 'Theo Reuters · 9/11/2026', 'Giá xuất xưởng Trung Quốc tháng 10 tăng 5,7% so với cùng kỳ', R_)]),
      say=("Hai trăm mười hai tỷ đô hàng Trung Quốc, giá xuất xưởng bên đó tăng năm phẩy bảy phần trăm: túi tiền nhà anh chị đang được hay đang mất? "
           "Mười tháng năm nay, Việt Nam nhập hơn hai trăm mười hai tỷ đô la hàng hoá từ Trung Quốc. Đổi ra tiền Việt, chừng năm mươi tư triệu đồng mỗi người dân, em tự tính. "
           "Còn giá bán tại cổng nhà máy Trung Quốc, tháng mười lại tăng năm phẩy bảy phần trăm.")),
 dict(k='bignum', anh=CONT, cap=('CỨ 10 ĐÔ HÀNG NHẬP KHẨU', 'HƠN 4 ĐÔ TỪ TRUNG QUỐC'), cols=CC,
      value=41.6, fmt='{:,.1f}', unit='%', top='TỶ TRỌNG HÀNG NHẬP TỪ TRUNG QUỐC, 10 THÁNG 2026 · CỤC THỐNG KÊ, THEO BÁO VĂN HÓA 12/11/2026',
      sub='212,46 tỷ USD trên 511,31 tỷ USD nhập khẩu cả nước', col=V_,
      say=("Nghĩa là cứ mười đô la hàng Việt Nam mua từ nước ngoài, hơn bốn đô đến từ Trung Quốc. "
           "Vậy hàng rẻ đang giúp hay đang hại nhà mình, và nó có rẻ mãi không? Cuối phim em gửi anh chị một phép thử, tự soi được trong năm phút.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'smile'), 'TỐI THỨ NĂM · PHÒNG KHÁCH', ('3 GÓI HÀNG TRƯỚC CỬA', 'XƯỞNG THÌ VẮNG ĐƠN'),
    ("Em, Huy Nguyễn, kể chuyện anh Lộc. Nhân vật hư cấu, số liệu thật. Lộc bốn mươi sáu tuổi, chủ một xưởng may nhỏ sáu máy ở ven thành phố, vợ là chị Mai bán tạp hoá. "
     "Tối nay trước cửa có ba gói hàng con gái anh đặt trên mạng. Lộc nhìn mấy gói hàng, rồi nhìn sổ đơn xưởng còn trống một nửa.")),
 dict(k='checklist', anh=MAY, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Chiếc áo thun 49.000 đồng', V_), ('2. Cuộn vải trong góc xưởng', V_), ('3. Câu "rẻ thì rẻ mãi"', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, chiếc áo thun bốn mươi chín nghìn đồng con gái Lộc đặt trên mạng. "
           "Hai, cuộn vải dựng trong góc xưởng. Ba, câu ông Tư, bố của Mai, hay nói: hàng rẻ thì rẻ mãi.")),
 # ---- Chương 1
 dict(k='chat', ch='Chương 1 – Chiếc áo 49 nghìn và sổ đơn của xưởng', cap=('"ÁO 49 NGHÌN, GIAO 5 NGÀY', 'RẺ HƠN XƯỞNG BỐ NỮA"'), cols=CC, moc=True, chat=dict(ten='Ngân', tv='Đang hoạt động', gio='20:55', mau=X_, msgs=[
        ('Ngân', 'Bố ơi áo thun có 49 nghìn thôi'),
        ('Ngân', 'Giao 5 ngày, rẻ hơn áo xưởng bố nữa'),
        ('me', 'Áo xưởng bố bán sỉ 65 nghìn đấy con')]),
      say=("Ngân, mười chín tuổi, nhắn cho bố: áo thun trên mạng chỉ bốn mươi chín nghìn, giao năm ngày, rẻ hơn áo xưởng bố. "
           "Lộc đáp áo xưởng bán sỉ sáu mươi lăm nghìn. Mức giá này có thật, báo chí từng nêu.")),
 dict(k='giay', short=True, cap=('NHÀ MUA RẺ: LỢI 600 NGHÌN', 'XƯỞNG MẤT 18 TRIỆU MỖI THÁNG'), cols=CR, moc=True, giay=dict(
        tieu_de='SỔ TAY NHÀ LỘC (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · lãi giả định 15 nghìn mỗi áo', dau='VÍ DỤ', dieu=[
        ('Áo xưởng bán sỉ đầu năm', '3.000 ÁO MỖI THÁNG'), ('Áo bán sỉ bây giờ', '1.800 ÁO MỖI THÁNG'), ('Tiền lãi xưởng mất đi', '18 TRIỆU MỖI THÁNG'), ('Nhà mua hàng rẻ tiết kiệm', '600 NGHÌN MỖI THÁNG')]),
      say=("Em giả định sổ tay nhà Lộc thế này. Đầu năm xưởng bán sỉ ba nghìn áo mỗi tháng, giờ còn một nghìn tám trăm áo. Lãi mỗi áo em giả định mười lăm nghìn đồng, vậy xưởng mất mười tám triệu đồng tiền lãi mỗi tháng. "
           "Trong khi đó, cả nhà mua hàng rẻ trên mạng tiết kiệm khoảng sáu trăm nghìn đồng mỗi tháng. Cùng một nhà, vừa được, vừa mất.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'PHÒNG KHÁCH · MAI TÍNH SỔ', ('TIỆM TẠP HOÁ CŨNG VẮNG', 'KHÁCH MUA TRÊN MẠNG'),
    ("Mai lật sổ tiệm tạp hoá. Khách quen giờ mua dầu gội, đồ nhựa trên mạng, chỉ ghé tiệm khi cần gấp. "
     "Lộc nói nhỏ: thế thì hàng rẻ là lợi cho người mua, khổ cho người bán, mà nhà mình đứng cả hai bên."), nguoc=True),
 dict(k='noti', cap=('4 ĐẾN 5 TRIỆU ĐƠN NHỎ', 'MỖI NGÀY, CUỐI NĂM 2024'), cols=CR, moc=True, noti=dict(gio='21:30', ngay='Thứ Năm 3/12', items=[
        ('Tin tức', 'Theo VnEconomy · 2/12/2024', 'Bộ Tài chính: khoảng 4 đến 5 triệu đơn hàng giá trị nhỏ từ Trung Quốc về Việt Nam mỗi ngày', R_),
        ('Tin tức', 'Theo Tuổi Trẻ · 25/7/2025', 'Nửa đầu 2025, hơn 80.000 gian hàng rời sàn thương mại điện tử so với cùng kỳ', V_)]),
      say=("Không phải trường hợp riêng nhà Lộc. Cuối năm hai nghìn không trăm hai mươi tư, Bộ Tài chính nêu con số khoảng bốn đến năm triệu đơn hàng nhỏ mỗi ngày. Đó là hàng từ Trung Quốc về Việt Nam qua các sàn mua bán trên mạng. "
           "Báo Tuổi Trẻ dẫn số của công ty dữ liệu Metric: nửa đầu năm hai nghìn không trăm hai mươi lăm, hơn tám mươi nghìn gian hàng rời sàn. Đó là so với cùng kỳ, tức cùng giai đoạn năm ngoái.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'SÁNG THỨ SÁU · QUÁN NƯỚC', ('"HÀNG RẺ THÌ RẺ MÃI', 'ĐÁNH SAO LẠI"'),
    ("Sáng thứ Sáu, Lộc ra quán nước với ông Tư, bố vợ anh. Nghe con rể kể, ông lắc đầu: hàng bên ấy rẻ thì rẻ mãi, xưởng nhỏ đánh sao lại, đóng cửa cho xong. "
     "Lộc không cãi, chỉ nghĩ đến mấy người thợ đã theo anh mười năm.")),
 # ---- Chương 2
 dict(k='bignum', ch='Chương 2 – Hàng nhập từ Trung Quốc thật ra là gì?', anh=CONT, cap=('NHẬP NHIỀU HƠN BÁN', 'GẦN 135 TỶ USD'), cols=CR, moc=True,
      value=134.94, fmt='{:,.2f}', unit=' tỷ USD', top='NHẬP SIÊU VỚI TRUNG QUỐC, 10 THÁNG 2026 · CỤC THỐNG KÊ, THEO BÁO ĐẤU THẦU 3/11/2026',
      sub='Tăng 43,2% so với cùng kỳ năm trước', col=R_,
      say=("Mười tháng qua, Việt Nam mua của Trung Quốc nhiều hơn bán sang gần một trăm ba mươi lăm tỷ đô la, người ta gọi là nhập siêu. "
           "Khoảng cách này tăng hơn bốn mươi ba phần trăm so với cùng kỳ.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'worried'), 'TỐI THỨ SÁU · PHÒNG KHÁCH', ('"VẬY LÀ TOÀN', 'ÁO VỚI DẦU GỘI À?"'),
    ("Mai hỏi: hơn hai trăm tỷ đô, vậy là toàn áo quần với dầu gội như khách của em mua à? "
     "Lộc tra lại bài báo, và dừng ở một dòng không ngờ tới.")),
 dict(k='bars', anh=CONT, cap=('HƠN MỘT NỬA LÀ', 'LINH KIỆN VÀ MÁY MÓC'), cols=CC, moc=True,
      top='NHẬP TỪ TRUNG QUỐC 10 THÁNG 2026, TỶ USD · CỤC HẢI QUAN, THEO TẠP CHÍ THUẾ HẢI QUAN 11/11/2026',
      bars=[('Điện tử', 81.25, X_, '81,25'), ('Máy móc', 38.78, V_, '38,78'), ('Vải các loại', 9.07, G_, '9,07')],
      say=("Nhóm lớn nhất là máy tính, hàng điện tử và linh kiện, hơn tám mươi mốt tỷ đô la, tăng gần chín mươi phần trăm. Thứ hai là máy móc, thiết bị, gần ba mươi chín tỷ đô. "
           "Cộng lại, hơn một nửa là linh kiện, máy móc, phần lớn cho nhà máy, không phải đồ trong giỏ hàng của Ngân.")),
 dict(k='giay', cap=('70,4% VẢI NHẬP KHẨU', 'ĐẾN TỪ TRUNG QUỐC'), cols=CC, moc=True, giay=dict(
        tieu_de='HÀNG NHẬP TỪ TRUNG QUỐC 10 THÁNG 2026', so='Cục Hải quan · Tạp chí Thuế Hải quan 11/11/2026', dau='TIN THẬT', dieu=[
        ('Tổng nhập từ Trung Quốc', '212,46 TỶ USD'), ('So với cùng kỳ', 'TĂNG 40,5%'), ('Vải các loại', '9,07 TỶ USD'), ('Tỷ trọng trong vải nhập khẩu', '70,4%')]),
      say=("Và còn một dòng nữa: vải các loại, hơn chín tỷ đô la, chiếm khoảng bảy mươi phần trăm số vải cả nước nhập về. "
           "Điều này nghĩa là gì với túi tiền anh chị? Dòng này sẽ quay lại ở cuối phim.")),
 # ---- Chương 3
 dict(k='noti', ch='Chương 3 – Thuế với gói hàng nhỏ', cap=('HÀNG DƯỚI 1 TRIỆU ĐỒNG', 'HẾT MIỄN THUẾ TỪ 18/2/2025'), cols=CC, moc=True, noti=dict(gio='09:10', ngay='Thứ Bảy 5/12', items=[
        ('Tin tức', 'Theo Đại biểu Nhân dân · 15/2/2025', 'Hàng nhập trị giá thấp qua chuyển phát nhanh không còn miễn thuế giá trị gia tăng từ 18/2/2025', V_),
        ('Tin tức', 'Theo VCCI · 14/7/2025', 'Từ 1/8/2025, hải quan thu tự động thuế với hàng dưới 1 triệu đồng', G_)]),
      say=("Còn những gói hàng nhỏ như của Ngân thì sao? Từ tháng hai năm hai nghìn không trăm hai mươi lăm, hàng nhập dưới một triệu đồng gửi qua chuyển phát nhanh hết được miễn thuế giá trị gia tăng. "
           "Đó là khoản thuế cộng vào giá bán mà hàng trong nước vẫn phải chịu.")),
 dict(k='bignum', short=True, anh=GOI, cap=('THUẾ THU TỪ GÓI HÀNG NHỎ', 'KHOẢNG 1.720 TỶ ĐỒNG'), cols=CC, moc=True,
      value=1720, fmt='{:,.0f}', unit=' tỷ đồng', top='THUẾ GIÁ TRỊ GIA TĂNG HÀNG NHẬP TRỊ GIÁ THẤP, HƠN 1 NĂM · THEO VCCI 8/4/2026',
      sub='Riêng gần 3 tháng đầu 2026: gần 240 tỷ đồng', col=V_,
      say=("Sau hơn một năm, khoản thuế này thu được khoảng một nghìn bảy trăm hai mươi tỷ đồng, chia ra chừng mười bảy nghìn đồng mỗi người dân. "
           "Nghĩa là gói hàng rẻ không còn được ưu đãi hơn hàng trong nước ở khoản thuế này. Nhưng nó vẫn rẻ.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ BẢY · PHÒNG KHÁCH', ('ĐÃ CÓ THUẾ', 'SAO VẪN RẺ HƠN?'),
    ("Mai hỏi: đã có thuế rồi, sao áo bên ấy vẫn rẻ hơn áo xưởng nhà mình? "
     "Lộc không trả lời được ngay. Anh chỉ biết suốt hơn ba năm, tới đầu năm nay, giá hàng bên ấy cứ đi xuống.")),
 dict(k='giay', cap=('41 THÁNG GIÁ XUẤT XƯỞNG GIẢM', 'BẮT ĐẦU TỪ 10/2022'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ BÁN TẠI CỔNG NHÀ MÁY TRUNG QUỐC', so='China Daily 13/4/2026 · Reuters, theo NST 9/11/2026', dau='TIN THẬT', dieu=[
        ('Bắt đầu giảm', 'THÁNG 10/2022'), ('Số tháng liên tục giảm', '41 THÁNG'), ('Sau đó thì sao?', 'CUỐI PHIM EM KỂ')]),
      say=("Một lý do nằm ở đây. Giá bán tại cổng nhà máy Trung Quốc, người ta gọi là giá xuất xưởng, đã giảm liên tục bốn mươi mốt tháng, từ tháng mười năm hai nghìn không trăm hai mươi hai. "
           "Giá xuất xưởng giảm thì hàng làm ra ở đó cũng rẻ đi.")),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Lần trước: thép cán nóng', cap=('"HỒI ĐÓ THÉP NHẬP RẺ', 'NHÀ MÁY TRONG NƯỚC KÊU CỨU"'), cols=CC, moc=True, call=dict(ten='Anh Phong', phu='Đang gọi', mau=V_, loi=[
        'Hồi đó thép nhập về rẻ lắm', 'Bên anh bán chậm cả năm', 'Sau đó mới có thuế chống bán phá giá']),
      say=("Lộc gọi anh Phong, người quen cũ buôn thép, cũng là nhân vật hư cấu. Phong kể hồi đó thép cuộn nhập về rẻ lắm, bên anh bán chậm cả năm. "
           "Sau đó nhà nước mới áp thuế chống bán phá giá, tức là thuế đánh thêm vào hàng nước ngoài bị cho là bán thấp hơn giá bình thường.")),
 dict(k='giay', cap=('NHẬP 12,6 TRIỆU TẤN', 'TRONG NƯỚC LÀM 8,5 TRIỆU TẤN'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (THÉP CÁN NÓNG)', so='VCCI 28/2/2025 · Bộ Công Thương 7/7/2025', dau='LẦN TRƯỚC', dieu=[
        ('Thép cán nóng nhập năm 2024', '12,6 TRIỆU TẤN'), ('Năng lực trong nước', 'KHOẢNG 8,5 TRIỆU TẤN'), ('Thuế chính thức từ 7/2025', '23,10% ĐẾN 27,83%')]),
      say=("Lần trước là thép cán nóng, loại thép cuộn dùng làm ống, tôn, khung xe. Năm hai nghìn không trăm hai mươi tư, Việt Nam nhập mười hai phẩy sáu triệu tấn. Trong khi đó, năng lực của các nhà máy trong nước chỉ khoảng tám phẩy năm triệu tấn. "
           "Tháng ba năm sau, thuế tạm thời được áp, rồi tháng bảy thành thuế chính thức, cao nhất gần hai mươi tám phần trăm với hàng từ Trung Quốc. Lần đó ai thắng, người mua hay nhà máy?")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: hàng nhập rẻ hơn', V_), ('Giống: trong nước bị ép giá', V_), ('Khác: xưởng nhỏ không kiện được', R_), ('Khác: một điểm em để dành cuối', G_)],
      say=("So với lần trước, hai điểm giống: hàng nhập rẻ hơn hàng làm trong nước, và người sản xuất trong nước bị ép. "
           "Lần đó, nhà máy thép được thuế che chắn, còn người mua phải trả giá cao hơn, vì trước đó thép nhập rẻ hơn thép trong nước mười lăm đến bốn mươi lăm đô một tấn. "
           "Hai điểm khác: ngành thép lớn, đủ sức đề nghị điều tra, còn xưởng sáu máy của Lộc thì không. "
           "Và còn một điểm khác, em để dành đến cuối.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU CHỦ NHẬT · VĂN PHÒNG', ('"CÓ NÊN ĐÓNG XƯỞNG', 'NHƯ BỐ VỢ NÓI?"'),
    ("Chiều Chủ nhật, Lộc ghé văn phòng em. Anh hỏi: có nên đóng xưởng như bố vợ nói không? "
     "Em bảo anh khoan quyết, cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · CHIẾC ÁO 49 NGHÌN', ('CHI TIẾT 1: CHIẾC ÁO', 'ĐỪNG ĐUA GIÁ VỚI NÓ'),
    ("Chi tiết một, chiếc áo bốn mươi chín nghìn. Xưởng sáu máy không thể đua giá với nhà máy làm ra hàng triệu chiếc. "
     "Nhưng chiếc áo ấy phải chờ năm ngày, không sửa theo ý, không in tên công ty. Đó là chỗ xưởng nhỏ còn đứng được."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 2 · CUỘN VẢI', ('CHI TIẾT 2: CUỘN VẢI', 'XƯỞNG CŨNG LÀ NGƯỜI MUA'),
    ("Chi tiết hai, cuộn vải trong góc xưởng. Cuộn vải ấy cũng nhập từ Trung Quốc. "
     "Lộc vừa là người bị hàng rẻ ép, vừa là người được vải rẻ đỡ. Giá xuất xưởng bên ấy tăng, thì giá vải của anh cũng có thể đắt lên.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · CÂU CỦA ÔNG TƯ', ('CHI TIẾT 3: RẺ THÌ RẺ MÃI?', 'KHÔNG GÌ RẺ MÃI'),
    ("Chi tiết ba, câu của ông Tư: hàng rẻ thì rẻ mãi. Bốn mươi mốt tháng giảm giá đã dừng, tháng mười giá xuất xưởng tăng năm phẩy bảy phần trăm. "
     "Báo chí quốc tế cho biết đà tăng có nguyên nhân từ giá năng lượng leo thang vì chiến sự ở Trung Đông. Có nhà kinh tế cho rằng giá có thể giảm lại. Nên không gì rẻ mãi, nhưng cũng đừng đặt cược nó sẽ đắt lên."), nguoc=True),
 dict(k='bars', short=True, anh=GOI, cap=('HÀNG DƯỚI 200 NGHÌN', 'CHIẾM ÍT HƠN TRONG GIỎ HÀNG'), cols=CC, moc=True,
      top='TỶ TRỌNG DOANH SỐ HÀNG DƯỚI 200 NGHÌN ĐỒNG, QUÝ III · METRIC, THEO BÁO PHÁP LUẬT 28/10/2026',
      bars=[('Quý III/2025', 50.1, R_, '50,1%'), ('Quý III/2026', 42.2, V_, '42,2%')],
      say=("Một chuyển động khác trên các sàn: người mua đang chuộng món đắt hơn. Hàng dưới hai trăm nghìn còn bốn mươi hai phần trăm doanh số, từ năm mươi phần trăm cùng kỳ năm ngoái.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho xưởng của Lộc', anh=MAY, cap=('3 CON ĐƯỜNG', 'CHO XƯỞNG CỦA LỘC'), cols=CC, moc=True,
      cards=[('Đơn đặt riêng', 'Đồng phục, in tên', 'Giao nhanh, sửa theo ý'), ('70,4%', 'Vải nhập từ Trung Quốc', 'Tính lại giá vải'), ('Tiệm của Mai', 'Bán thứ cần gấp', 'Không đua giá rẻ nhất')],
      say=("Lộc có ba con đường. Một, nhận đơn đặt riêng như đồng phục công ty, áo in tên, thứ hàng nhập khó theo kịp về thời gian và sửa theo ý. "
           "Hai, tính lại giá vải và hỏi thêm nguồn khác, vì gần bảy mươi phần trăm vải nhập đến từ một nơi. "
           "Ba, tiệm của Mai tập trung vào thứ khách cần ngay trong ngày.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'MỘT THÁNG SAU · PHÒNG KHÁCH', ('2 ĐƠN ĐỒNG PHỤC', 'GỠ LẠI 8 TRIỆU MỖI THÁNG'),
    ("Lộc chọn con đường một và hai. Em giả định anh nhận được hai đơn đồng phục cho trường học và một công ty, gỡ lại khoảng tám triệu đồng tiền lãi mỗi tháng. "
     "Anh vẫn để Ngân mua áo trên mạng. Lần này, anh nhờ con chụp giúp mẫu áo đang bán chạy.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'HÀNG RẺ LỢI HAY HẠI NHÀ MÌNH?'), cols=CC, moc=True,
      items=[('A. Dưới 20% thu nhập', G_), ('B. Từ 20% đến 50% thu nhập', V_), ('C. Trên 50% thu nhập', R_)],
      say=("Phép thử cho nhà mình. Anh chị tính xem bao nhiêu phần trăm thu nhập của gia đình đến từ việc bán hàng phổ thông, loại hàng mà người mua có thể đặt bản rẻ hơn từ nước ngoài. "
           "A, dưới hai mươi phần trăm: nhà mình chủ yếu là người mua, đang được lợi. B, từ hai mươi đến năm mươi phần trăm: nên có thêm một nguồn thu không đua giá. "
           "C, trên năm mươi phần trăm: cần tìm lợi thế ngoài giá rẻ ngay. Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo nhà mình.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN TẾT'), cols=CC, moc=True,
      items=[('Giá xuất xưởng Trung Quốc', V_), ('Số nhập khẩu 11 tháng', V_), ('Quy định thuế hàng nhập nhỏ', V_)],
      say=("Ba điều nên theo dõi. Một, giá xuất xưởng Trung Quốc mỗi tháng, xem đà tăng có giữ được không. "
           "Hai, số liệu nhập khẩu mười một tháng, nhất là nhóm vải. Ba, các quy định thuế với hàng nhập giá trị nhỏ.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('KHÔNG GÌ RẺ MÃI', 'CŨNG KHÔNG GÌ ĐẮT MÃI'),
    ("Sáng thứ Sáu sau đó, ông Tư lại nói câu cũ: hàng rẻ thì rẻ mãi. Lần này Lộc rót trà cho ông và đáp: "
     "không gì rẻ mãi đâu bố, nhưng con cũng không đợi nó đắt lên. Con may thứ người ta không đặt được ở xa."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('GIÁ CẢ, TIN VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Giá cả, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Giá cả và tin vĩ mô cập nhật mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Muốn tính xem hàng rẻ đang lợi hay hại nhà mình bao nhiêu, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'HÀNG RẺ LỢI HAY HẠI NHÀ MÌNH?'), cols=CC,
      say=("Bình luận một chữ thôi nhé. Phần thu nhập nhà anh chị đến từ bán hàng phổ thông đang ở mức A, B hay C? Nhà nào chọn C thì kể thêm đang bán món gì nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = '212 Tỷ USD Hàng Trung Quốc, Giá Xuất Xưởng +5,7%: Rẻ Mãi?'
MT = ("10 tháng 2026, Việt Nam nhập 212,46 tỷ USD hàng từ Trung Quốc (tăng 40,5%), nhưng giá xuất xưởng Trung Quốc tháng 10 lại tăng 5,7% sau 41 tháng giảm. "
      "Anh Lộc, chủ xưởng may 6 máy, mất đơn vì áo 49.000 đồng trên mạng, trong khi con gái anh mua hàng rẻ mỗi tuần. Hàng rẻ lợi cho người mua, khổ cho người bán – và cùng một nhà có thể đứng cả hai bên. "
      "Ba chi tiết, một lần trước (thép cán nóng 2024–2025) và một phép thử 5 phút. Lộc, Mai, Ngân, ông Tư, anh Phong là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• Tạp chí Thuế Hải quan 11/11/2026 (số liệu Cục Hải quan): 10 tháng 2026 thương mại Việt Nam – Trung Quốc khoảng 290 tỷ USD (+39,3%); xuất sang Trung Quốc 77,52 tỷ USD (+36,2%); nhập từ Trung Quốc 212,46 tỷ USD (+40,5%); máy tính, sản phẩm điện tử và linh kiện 81,25 tỷ USD (+88,6%); máy móc, thiết bị 38,78 tỷ USD (+23,4%); vải các loại 9,07 tỷ USD, khoảng 70,4% tổng nhập khẩu vải\n"
      "• Báo Đấu thầu 3/11/2026 (Cục Thống kê): nhập siêu với Trung Quốc 10 tháng 2026 là 134,94 tỷ USD, tăng 43,2%\n"
      "• Báo Văn Hóa 12/11/2026 (Cục Thống kê): nhập từ Trung Quốc chiếm 41,56% tổng kim ngạch nhập khẩu (511,31 tỷ USD) – \"cứ 10 USD hơn 4 USD\"\n"
      "• China Daily (chinaservicesinfo) 13/4/2026: chỉ số giá sản xuất (PPI) Trung Quốc tháng 3/2026 +0,5%, chấm dứt 41 tháng giảm bắt đầu từ 10/2022\n"
      "• Reuters, theo New Straits Times 9/11/2026: PPI Trung Quốc tháng 10/2026 +5,7% (cao nhất từ 6/2022), CPI +0,7%; trước chiến sự Trung Đông PPI đang giảm; Capital Economics cho rằng có thể quay lại giảm khi cú sốc giá qua đi\n"
      "• VnEconomy 2/12/2024, VCCI 14/7/2025: Bộ Tài chính – khoảng 4–5 triệu đơn hàng giá trị nhỏ từ Trung Quốc về Việt Nam mỗi ngày qua sàn thương mại điện tử\n"
      "• Đại biểu Nhân dân 15/2/2025: Quyết định 01/2025/QĐ-TTg – hàng nhập trị giá thấp qua chuyển phát nhanh không còn miễn thuế GTGT từ 18/2/2025; VCCI 14/7/2025: thu tự động thuế GTGT hàng dưới 1 triệu đồng từ 1/8/2025\n"
      "• VCCI 8/4/2026: thuế GTGT hàng nhập trị giá thấp thu khoảng 1.720 tỷ đồng sau hơn 1 năm; riêng gần 3 tháng đầu 2026 gần 240 tỷ đồng\n"
      "• Tuổi Trẻ 25/7/2025 (Metric): nửa đầu 2025 hơn 80.000 gian hàng rời sàn so với cùng kỳ\n"
      "• Báo Pháp luật (Doanh nhân) 28/10/2026 (Metric): quý III/2026 hàng dưới 200.000 đồng chiếm 42,2% doanh số (cùng kỳ 50,1%); \n"
      "• 24h Money 28/2/2026: áo thun 49.000 đồng như mức giá quen thuộc của người mua trẻ, hàng giao 4–6 ngày\n"
      "• VCCI 28/2/2025: thép cán nóng (HRC) nhập năm 2024 là 12,6 triệu tấn (+33%), năng lực trong nước khoảng 8,5 triệu tấn, thuế chống bán phá giá tạm thời 19,38–27,83% từ 8/3/2025; Bộ Công Thương 7/7/2025: Quyết định 1959/QĐ-BCT thuế chính thức 23,10–27,83%\n"
      "• Quy đổi em tự tính: 212,46 tỷ USD × 26.100 đồng (giá bán USD Vietcombank 1/12/2026, theo tygiausd.org) ≈ 5.545 nghìn tỷ đồng; chia 102,3 triệu dân (Cục Dân số, năm 2025, theo Doanh nghiệp Hội nhập 23/1/2026) ≈ 54 triệu đồng/người; 1.720 tỷ đồng / 102,3 triệu ≈ 16.800 đồng/người\n• VCCI 28/2/2025 (dẫn VPBankS): giá HRC Hòa Phát, Formosa thường cao hơn HRC nhập từ Trung Quốc 15–45 USD/tấn\n• Em tự tính: (81,25 + 38,78) / 212,46 = 56,5% (hơn một nửa là linh kiện điện tử và máy móc). Ví dụ giả định nhà Lộc: áo bán sỉ 65.000 đồng, lãi giả định 15.000 đồng/áo; 3.000 xuống 1.800 áo/tháng → mất 1.200 × 15.000 = 18 triệu/tháng; cả nhà mua hàng rẻ tiết kiệm khoảng 600 nghìn/tháng; 2 đơn đồng phục gỡ khoảng 8 triệu/tháng. Mốc A/B/C (20%, 50% thu nhập) là mốc tự đặt để soi.\n\n"
      "Giá cả, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính hàng rẻ đang lợi hay hại nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-06', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 6/12 đã đủ thì chuyển 7/12 07:00 hoặc kho dự phòng (nên đăng trước khi có số 11 tháng thay số 10 tháng; nếu đăng sau 10/12 cần cập nhật số 11 tháng)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['hàng Trung Quốc giá rẻ', 'nhập khẩu từ Trung Quốc 2026', 'nhập siêu Trung Quốc', 'giá xuất xưởng Trung Quốc', 'thương mại điện tử xuyên biên giới', 'thuế hàng giá trị nhỏ', 'xưởng may nhỏ', 'tiểu thương', 'thép chống bán phá giá', 'chứng khoán Huy Nguyễn'],
    bia_hook=['HÀNG RẺ', 'LỢI HAY HẠI?'], badge='10 THÁNG 2026 · +40,5%', bia_anh=CONT,
    bia_hook_b=['MUA: ĐƯỢC LỢI', 'BÁN: ĐAU?'], badge_b='NGƯỜI MUA, NGƯỜI BÁN',
    bia_hook_c=['RẺ MÃI', 'ĐƯỢC KHÔNG?'], badge_c='GIÁ XUẤT XƯỞNG +5,7%',
    reel_hook='212 TỶ USD HÀNG TRUNG QUỐC|GIÁ XUẤT XƯỞNG ĐÃ TĂNG 5,7%???',
    fb_post=("10 tháng 2026: Việt Nam nhập 212,46 tỷ USD hàng từ Trung Quốc, tăng 40,5% (Cục Hải quan).\n"
             "👉 Hơn một nửa là linh kiện điện tử và máy móc, không phải đồ trong giỏ hàng\n👉 Giá xuất xưởng Trung Quốc tháng 10 tăng 5,7% sau 41 tháng giảm\n"
             "Hàng rẻ đang lợi hay hại túi tiền nhà anh chị?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: 212 TỶ USD HÀNG TRUNG QUỐC, GIÁ XUẤT XƯỞNG TĂNG 5,7%% (NV1 4/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
