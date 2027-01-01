# -*- coding: utf-8 -*-
# NV1 1/1/2027 – VIDEO DÀI kênh chính "Giá Xăng 1/1/2027 Tăng 1.891 Đồng: Đầy Bình Thêm Bao Nhiêu?" (KEY CH0301XG, lô 20270102_0103, đăng Chủ nhật 3/1/2027 17:00)
# Góc: VIỆC ĐÃ XẢY RA 0h 1/1/2027 (giá thật) + gia hạn ưu đãi. KHÔNG lặp CH3012VX (đề xuất, can nhựa, dòng hoá đơn, tờ lịch), CH2012XG (dầu thô giảm), CH1212XG (so Thái), CH0101VA (VAT hàng hoá).
# LỜI GIẢI (không lộ trước Chương 4): 1) bảng giá thay lúc nửa đêm: VAT 10% trở lại từ 0h 1/1, không phải kỳ thứ Năm; 2) tấm ảnh mất nửa dưới: phần bị cắt nói VAT không nằm trong gia hạn; 3) tờ cọc chở xoài tháng Tư: ưu đãi hết 31/3, từ 1/4 ba khoản trở về quy định cũ nếu không có văn bản mới.
# Nguồn mở 1/1/2027:
#  - Báo Gia Lai 1/1/2027 05:11 (theo Bộ Công Thương, VNN) + 24h 1/1/2027: liên Bộ Công Thương - Tài chính, từ 0h 1/1/2027: E10RON95-III 18.904 -> 20.795 (+1.891); E5RON92 18.144 -> 19.958 (+1.814); diesel 21.512 -> 23.664 (+2.152). Không trích, không chi quỹ.
#    24h: kỳ 15h 31/12/2026 so kỳ 24/12: E10 +273, E5 +241, diesel -845; lý do giá 0h 1/1: VAT trở lại 10%. Ngoisao.vn 1/1/2027: cùng bảng giá.
#    (Số 20.790 của WiData KHÔNG khớp mức công bố 20.795 -> không dùng.)
#  - Nhân Dân 31/12/2026 15:42; LuatVietnam 31/12/2026 20:02; VnEconomy 31/12/2026: NQ 54/2026/NQ-CP hiệu lực 1/1/2027: thuế NK ưu đãi 0%, BVMT 0 đ/lít (xăng trừ etanol) đến hết 31/3/2027; TTĐB xăng 0% đến hết 31/3/2027 theo NQ 45/2026/NQ-CP, từ 1/4/2027 theo Luật 66/2025/QH15;
#    VAT theo luật hiện hành từ 1/1/2027; Bộ Công Thương có thể đề xuất rút ngắn hoặc kéo dài; ước giảm thu 12.000 tỷ. VnEconomy: đến hết 31/12/2026 không phải kê khai, tính nộp VAT, từ 1/1/2027 là 10%.
#  - VnEconomy 10/3/2026: thuế NK ưu đãi xăng động cơ không pha chì 10% xuống 0% (NĐ 72/2026/NĐ-CP), hết giảm thì về NĐ 26/2023/NĐ-CP.
#  - Lần trước: Báo Đầu tư 1/1/2023 08:43: 0h 1/1/2023 RON95-III +1.045 lên 21.807; hai lý do: giá thế giới 10 ngày trước đó + thuế BVMT; BVMT xăng 2.000 đ/lít (+1.000), đến hết 31/12/2023 (NQ 30/2022/UBTVQH15).
#    LuatVietnam 10/7/2022: BVMT xăng 1.000 đ/lít từ 11/7 đến 31/12/2022 (NQ 20/2022); lần giảm đầu 1/4/2022 giảm 50% (NQ 18/2022). LuatVietnam 3/1/2023: mức 2023.
#  - Báo Văn Hoá 31/12/2026: bảng một hệ thống lớn từ 15h 24/12/2026: E10 RON95 Mức 3 vùng 1 18.630, vùng 2 19.000 (+370).
# Nguồn đã mở ở script trước, lượt này KHÔNG mở lại: CafeF 24/12/2026 (E10 18.631, ql_vat_xang_27.py), Tạp chí Công Thương 29/10/2026 (E10 25.734), LuatVietnam 23/10/2018 + VnExpress 17/10/2025 (BVMT xăng 4.000 đ/lít từ 2027 theo NQ 579/2018), An ninh Thủ đô 1/10/2026 (TTĐB E10 7% theo Luật 66/2025) – ql_xang_dau_giam.py.
# EM TỰ TÍNH: 18.904 x 10% = 1.890,4 (công bố 1.891); 273 + 1.891 = 2.164; 20.795 - 2.164 = 18.631 (khớp kỳ 24/12). Bình 10 lít +18.910; bình 4 lít +7.564. 100 lít/tháng: 1.890.400 -> 2.079.500 (+189.100); 15 lít +28.365; cả nhà 115 lít +217.465.
#   50 chuyến/tháng (2 chuyến x 25 ngày): 189.100/50 = 3.782 đ/chuyến. BVMT xăng E10 = 4.000 x 90% = 3.600 đ/lít (etanol không chịu thuế); x 100 lít = 360.000, chưa kể VAT tính chồng lên. Mốc A/B/C dùng mức làm tròn 1.900: 25 lít 47.500; 70 lít 133.000. 50.000 đ: 2,64 lít -> 2,40 lít. 12.000 tỷ / khoảng 100 triệu dân = 120.000 đ/người. Bớt 10% quãng đường = 10 lít = 207.950 đ.
# Chú Bảy Hoà, Mỹ Duyên là nhân vật minh hoạ; số lít, số chuyến là giả định. Không dự đoán giá sau 7/1 và sau 31/3/2027.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20270102_0103'
KEY = 'CH0301XG'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
TOI = 'File:Saigon at Blue Hour.jpg'
CHO = 'File:Can Tho City - Street Market, vegetable.jpg'
XE = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
XE2 = 'File:Lascar Ho Chi Minh City - The capital of motorbikes (4607953274).jpg'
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

BAY = 'bohung'; DUYEN = 'linh'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('XĂNG E10 TỪ 0H NGÀY 1/1', '20.795 ĐỒNG MỘT LÍT'), cols=CC, noti=dict(gio='05:40', ngay='Thứ Sáu 1/1', items=[
        ('Tin nhắn', 'Mỹ Duyên · tối qua', 'Ba ơi, người ta gia hạn giảm thuế xăng rồi nè!', G_),
        ('Tin tức', 'Tóm tắt theo Báo Gia Lai · 1/1/2027', 'Từ 0 giờ 1/1, xăng E10 RON95-III tối đa 20.795 đồng/lít, tăng 1.891 đồng', R_)]),
      say=("Đầu năm đổ đầy bình xăng, anh chị trả thêm bao nhiêu tiền? "
           "Chú Bảy Hòa, năm mươi hai tuổi, chạy xe ba gác ở Cần Thơ. Tối cuối năm, con gái nhắn: gia hạn giảm thuế xăng rồi ba ơi. Chú mừng, đi ngủ sớm.")),
 dict(k='bignum', short=True, anh=XE, cap=('NGỦ MỘT ĐÊM DẬY', 'MỖI LÍT THÊM 1.891 ĐỒNG'), cols=CR,
      value=1891, fmt='{:,.0f}', unit=' ĐỒNG/LÍT', top='XĂNG E10 RON95-III TĂNG TỪ 0 GIỜ NGÀY 1/1/2027', sub='18.904 lên 20.795 đồng · Báo Gia Lai, 24h 1/1/2027', col=V_,
      say=("Sáng đầu năm dương lịch, chú ra cây xăng, mỗi lít đắt hơn gần một nghìn chín trăm đồng. "
           "Đã gia hạn giảm thuế, sao xăng lại tăng? Cả tháng nhà chú mất thêm bao nhiêu? Và ba tháng nữa, chuyện gì chờ sẵn?")),
 D3('cf', (BAY, 'noi', 'worried'), (DUYEN, 'dienthoai', 'worried'), 'SÁNG MÙNG 1/1 · QUÁN CÀ PHÊ, CẦN THƠ', ('"CON NHẮN GIẢM THUẾ', 'SAO XĂNG LẠI LÊN?"'),
    ("Chú ghé quán cà phê đầu đường, Mỹ Duyên đang ngồi chờ. Chú hỏi liền: con nhắn giảm thuế, sao xăng lại lên? "
     "Duyên mở điện thoại tìm lại tấm ảnh tối qua, chưa biết trả lời ba thế nào.")),
 dict(k='checklist', anh=XE2, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Bảng giá thay lúc nửa đêm', V_), ('2. Tấm ảnh mất nửa dưới', V_), ('3. Tờ cọc chở xoài tháng Tư', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, tấm bảng giá ở cây xăng được thay lúc nửa đêm. Hai, tấm ảnh Duyên gửi bị mất nửa dưới. "
           "Ba, tờ giấy nhận cọc chở xoài tháng Tư của chú Bảy. Cuối phim có phép thử năm phút cho nhà mình.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Giá xăng 1/1/2027 đổi thế nào?', cap=('GIÁ TỐI ĐA TỪ 0H 1/1/2027', 'BA LOẠI ĐỀU TĂNG'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ BÁN LẺ TỐI ĐA, ĐỒNG/LÍT', so='Liên Bộ Công Thương - Tài chính · theo Báo Gia Lai, 24h 1/1/2027', dau='TIN THẬT', dieu=[
        ('Xăng E10 RON95-III', '20.795 (+1.891)'), ('Xăng E5 RON92', '19.958 (+1.814)'), ('Dầu diesel 0,05S', '23.664 (+2.152)')]),
      say=("Xăng E mười là xăng pha khoảng mười phần trăm cồn sinh học, loại nhiều xe máy đang đổ. Giá tối đa giờ là hai mươi nghìn bảy trăm chín mươi lăm đồng một lít. "
           "Dầu diesel, loại xe tải hay dùng, còn tăng mạnh hơn, trên hai nghìn một trăm đồng.")),
 dict(k='bars', anh=HCM, cap=('CHƯA TỚI NỬA NGÀY', 'XĂNG E10 TĂNG HAI LẦN'), cols=CR, moc=True,
      top='XĂNG E10 RON95-III, GIÁ TỐI ĐA, ĐỒNG/LÍT · 24H 1/1/2027, CAFEF 24/12/2026',
      bars=[('Kỳ 24/12', 18631, G_, '18.631 Đ'), ('15h ngày 31/12', 18904, V_, '18.904 Đ'), ('0h ngày 1/1', 20795, R_, '20.795 Đ')],
      say=("Nhìn kỹ thì xăng tăng hai lần, cách nhau chưa tới nửa ngày. Ba giờ chiều ba mươi mốt tháng Mười Hai, thêm hai trăm bảy mươi ba đồng. "
           "Rồi đúng nửa đêm, sang mùng một, thêm một cú lớn gấp gần bảy lần.")),
 dict(k='giay', cap=('CÂY XĂNG NHÀ MÌNH', 'CÓ THỂ LỆCH ĐÔI CHÚT'), cols=CC, moc=True, giay=dict(
        tieu_de='MỘT HỆ THỐNG CÂY XĂNG, KỲ 24/12/2026', so='Xăng E10 RON95 mức 3, đồng/lít · Báo Văn Hoá 31/12/2026', dau='TIN THẬT', dieu=[
        ('Vùng 1', '18.630'), ('Vùng 2 (xa cảng, xa kho)', '19.000'), ('Chênh nhau', '370 ĐỒNG')]),
      say=("Giá ở cây xăng nhà mình có thể lệch đôi chút. Vùng hai, là nơi xa cảng, xa kho, được bán nhỉnh hơn vùng một. Kỳ trước lễ, chênh nhau ba trăm bảy mươi đồng một lít. "
           "Muốn tính cho đúng, anh chị nhìn bảng giá ngay chỗ mình đổ.")),
 dict(k='text', anh=XE2, cap=('CUỐI THÁNG 10/2026: 25.734Đ', 'NAY: 20.795Đ'), cols=CC,
      say=("Để công bằng, giá này vẫn thấp hơn cuối tháng Mười, lúc một lít E mười còn hơn hai mươi lăm nghìn bảy trăm đồng. "
           "Điều này nghĩa là gì với túi tiền anh chị? Xăng chưa phải đắt nhất, nhưng phần tăng thì tới ngay trong một đêm.")),
 # ---- Chương 2
 D3('cf', (DUYEN, 'noi', 'smile'), (BAY, 'noi', 'worried'), 'SÁNG MÙNG 1/1 · QUÁN CÀ PHÊ, CẦN THƠ', ('BÌNH 10 LÍT: THÊM 18.910 Đ', 'BÌNH 4 LÍT: THÊM 7.564 Đ'),
    ("Duyên lấy giấy ra tính cho ba. Xe ba gác máy của chú, em giả định bình chừng mười lít. "
     "Đổ đầy, chú trả thêm gần mười chín nghìn đồng. Xe tay ga của Duyên, bình chừng bốn lít, thêm hơn bảy nghìn năm trăm đồng. Chú thở phào: tưởng nhiều, hóa ra bằng ly cà phê. Duyên chưa cười, cô viết tiếp: vậy một tháng ba đổ mấy bình?"), nguoc=True, ch='Chương 2 – Đầy bình và cả tháng thêm bao nhiêu?'),
 dict(k='giay', cap=('CẦM 50 NGHÌN ĐI ĐỔ XĂNG', 'NAY HỤT KHOẢNG 0,24 LÍT'), cols=CC, moc=True, giay=dict(
        tieu_de='50 NGHÌN ĐỔ ĐƯỢC MẤY LÍT XĂNG E10?', so='Em tính theo giá tối đa trước và sau 0h ngày 1/1/2027', dau='EM TÍNH', dieu=[
        ('Giá 18.904 đồng', '2,64 LÍT'), ('Giá 20.795 đồng', '2,40 LÍT')]),
      say=("Ai quen đổ năm mươi nghìn một lần thì khó thấy giá tăng, vì tiền đưa ra vẫn vậy. Chỉ có kim xăng lên ít hơn: trước hơn hai phẩy sáu lít, nay còn hai phẩy bốn lít. "
           "Nghĩa là phải ghé cây xăng sớm hơn.")),
 dict(k='bars', anh=XE, cap=('CẢ NHÀ THÊM MỖI THÁNG', 'KHOẢNG 217 NGHÌN ĐỒNG'), cols=CR, moc=True,
      top='TIỀN XĂNG THÊM MỖI THÁNG, NGHÌN ĐỒNG · VÍ DỤ GIẢ ĐỊNH, EM TÍNH: SỐ LÍT X 1.891 ĐỒNG',
      bars=[('Xe chú: 100 lít', 189.1, V_, '189.100 Đ'), ('Xe Duyên: 15 lít', 28.365, X_, '28.365 Đ'), ('Cả nhà: 115 lít', 217.465, R_, '217.465 Đ')],
      say=("Một bình thì nhỏ, cả tháng mới thấy. Xe chú Bảy thêm một trăm tám mươi chín nghìn. "
           "Cộng xe Duyên, cả nhà thêm khoảng hai trăm mười bảy nghìn đồng mỗi tháng.")),
 D3('pk', (BAY, 'noi', 'worried'), (DUYEN, 'noi', 'worried'), 'TRƯA MÙNG 1/1 · NHÀ CHÚ BẢY', ('"HAY BA TĂNG CƯỚC', 'HAI CHỤC NGHÌN MỘT CHUYẾN?"'),
    ("Trưa về nhà, chú Bảy tính tăng cước hai mươi nghìn một chuyến. "
     "Duyên lắc đầu: khách của ba toàn người quen ngoài chợ, ba chia thử ra từng chuyến đã.")),
 dict(k='giay', cap=('CHIA RA TỪNG CHUYẾN', 'THÊM CHƯA TỚI 4 NGHÌN'), cols=CC, moc=True, giay=dict(
        tieu_de='SỔ XĂNG XE BA GÁC MỘT THÁNG (VÍ DỤ GIẢ ĐỊNH)', so='Em tính theo giá E10 trước và sau 0h ngày 1/1/2027', dau='EM TÍNH', dieu=[
        ('100 lít theo giá cũ', '1.890.400 Đ'), ('100 lít theo giá mới', '2.079.500 Đ'), ('Số chuyến mỗi tháng', '50 CHUYẾN'), ('Thêm mỗi chuyến', 'KHOẢNG 3.800 Đ')]),
      say=("Mỗi tháng chú chạy chừng năm mươi chuyến. Chia ra, mỗi chuyến chỉ thêm gần bốn nghìn đồng tiền xăng. "
           "Xin thêm hai mươi nghìn là gấp hơn năm lần phần tăng thật, khách quen dễ bỏ đi. Có con số trong tay thì nói chuyện mới dễ.")),
 dict(k='chat', cap=('TẤM ẢNH DUYÊN GỬI', '20:30 TỐI 31/12'), cols=CC, moc=True, chat=dict(ten='Mỹ Duyên', tv='Con gái', gio='20:30', mau=G_, msgs=[
        ('Duyên', '[Ảnh chụp màn hình: gia hạn giảm thuế xăng dầu]'), ('me', 'Hình bị cắt nửa dưới rồi con'), ('Duyên', 'Dạ con chụp vội, mai con coi lại')]),
      say=("Duyên mở lại tấm ảnh đã gửi cho ba tối hôm trước. Dòng chữ lớn phía trên ghi gia hạn giảm thuế xăng dầu. "
           "Nửa dưới bài báo thì mất, vì cô chụp vội. Chú Bảy nheo mắt nhìn một lúc, rồi trả điện thoại lại cho con.")),
 D3('nh', (BAY, 'noi', 'smile'), None, 'SÁNG THỨ NĂM 31/12 · QUẦY GIAO DỊCH', ('TIỀN CỌC CHỞ XOÀI', 'GỬI VÀO SỔ CHO CHẮC'),
    ("Còn tờ giấy thứ ba có từ sáng hôm trước. Một nhà vườn đặt chú chở xoài suốt tháng Tư, đưa cọc hai triệu, chốt sẵn giá từng chuyến. "
     "Chú mang tiền ra quầy gửi, gấp tờ giấy cọc bỏ vào bóp."), nv=True),
 dict(k='text', anh=CHO, cap=('GIÁ CHUYẾN GHI SẴN', 'TRONG TỜ GIẤY CỌC'), cols=CC,
      say=("Tờ giấy cọc ghi rõ giá mỗi chuyến, có chữ ký hai bên. Chú Bảy làm ăn giữ lời, đã ký là chạy. "
           "Chú khoe với con: đầu năm đã có mối quen, khỏi chạy lòng vòng kiếm khách. Duyên đọc xong, dừng lại ở hai chữ tháng Tư.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: thuế xăng giảm rồi tăng lại', cap=('LẦN TRƯỚC: NĂM 2022', 'THUẾ MÔI TRƯỜNG GIẢM 2 LẦN'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · THUẾ BẢO VỆ MÔI TRƯỜNG VỚI XĂNG', so='LuatVietnam 10/7/2022 và 3/1/2023 · Báo Đầu tư 1/1/2023', dau='LẦN TRƯỚC', dieu=[
        ('Từ 1/4/2022', 'GIẢM MỘT NỬA'), ('Từ 11/7/2022', 'CÒN 1.000 Đ/LÍT'), ('Từ 1/1/2023', 'LÊN 2.000 Đ/LÍT')]),
      say=("Chuyện thuế xăng giảm rồi lên lại, mình từng gặp. Thuế bảo vệ môi trường là khoản thu thẳng trên từng lít xăng. "
           "Năm hai nghìn không trăm hai mươi hai, xăng đắt, khoản này được giảm hai lần, còn một nghìn đồng. "
           "Sang đầu năm sau, nó lên lại hai nghìn đồng.")),
 dict(k='giay', cap=('0H NGÀY 1/1/2023', 'XĂNG RON95 THÊM 1.045 ĐỒNG'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · GIÁ XĂNG NGÀY ĐẦU NĂM 2023', so='Báo Đầu tư 1/1/2023', dau='LẦN TRƯỚC', dieu=[
        ('Xăng RON95-III', '21.807 Đ/LÍT (+1.045)'), ('Lý do thứ nhất', 'GIÁ THẾ GIỚI'), ('Lý do thứ hai', 'THUẾ MÔI TRƯỜNG')]),
      say=("Đúng nửa đêm hôm ấy, xăng chín lăm tăng một nghìn không trăm bốn mươi lăm đồng. Báo khi đó nêu hai lý do: giá thế giới, và khoản thuế môi trường lên lại. "
           "Ai chạy xe nhiều thì sáng đầu năm ấy thấm trước tiên.")),
 dict(k='checklist', anh=TOI, cap=('SO VỚI ĐẦU NĂM 2023', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: giá mới từ 0 giờ 1/1', V_), ('Giống: trước đó có giảm thuế', V_), ('Khác: nay pha 10% cồn', G_), ('Khác: nay tăng 2 lần sát nhau', G_)],
      say=("Hai điểm giống: giá mới đều chạy từ nửa đêm, rạng ngày đầu năm, và trước đó đều có một đợt giảm thuế. "
           "Hai điểm khác: loại xăng trong bảng giá nay pha mười phần trăm cồn. Và lần này giá tăng hai lần, cách nhau chưa tới nửa ngày. Duyên ngỡ ngàng cũng phải.")),
 D3('pk', (DUYEN, 'noi', 'worried'), (BAY, 'noi', 'worried'), 'ĐẦU GIỜ CHIỀU MÙNG 1/1 · NHÀ CHÚ BẢY', ('BA CÂU HỎI', 'SAU LƯNG TỜ GIẤY CỌC'),
    ("Duyên lật tờ giấy cọc, ghi ba câu hỏi. Bảng giá thay lúc nửa đêm thì liên quan gì? "
     "Tấm ảnh mất nửa dưới thì liên quan gì? Chuyến xoài tháng Tư thì liên quan gì?"), nguoc=True),
 # ---- Chương 4
 D3('vp', HUY, (BAY, 'noi', 'worried'), 'CHIỀU MÙNG 1/1 · VĂN PHÒNG', ('"GIA HẠN GIẢM THUẾ', 'MÀ SAO CHÚ TRẢ THÊM?"'),
    ("Chiều mùng một, hai cha con ghé chỗ em ngồi. Chú Bảy hỏi thẳng: gia hạn giảm thuế, mà sao chú trả thêm? "
     "Em ghép ba chi tiết theo đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (BAY, 'noi', 'worried'), 'CHI TIẾT 1 · BẢNG GIÁ THAY LÚC NỬA ĐÊM', ('CHI TIẾT 1: 18.904 X 10%', 'GẦN ĐÚNG 1.891 ĐỒNG'),
    ("Chi tiết một, bảng giá thay lúc nửa đêm. Thường ngày, giá xăng đổi vào chiều thứ Năm, theo giá thế giới. "
     "Còn đổi đúng nửa đêm, rạng mùng một, là vì thuế đổi theo ngày. "
     "Thuế giá trị gia tăng, hay gọi là VAT, khoản thuế cộng vào giá món hàng, trở lại mười phần trăm. "
     "Lấy giá cũ nhân mười phần trăm, ra gần đúng một nghìn tám trăm chín mươi mốt đồng. Cú tăng nửa đêm là tiền thuế."), nguoc=True),
 dict(k='giay', cap=('VAT XĂNG DẦU', 'ĐỔI TỪ 0H NGÀY 1/1/2027'), cols=CC, moc=True, giay=dict(
        tieu_de='THUẾ GIÁ TRỊ GIA TĂNG (VAT) VỚI XĂNG DẦU', so='VnEconomy 31/12/2026 · 24h 1/1/2027', dau='TIN THẬT', dieu=[
        ('Đến hết 31/12/2026', 'KHÔNG PHẢI TÍNH NỘP'), ('Từ 1/1/2027', '10%')]),
      say=("Trước đó, tới hết ngày ba mươi mốt tháng Mười Hai, xăng dầu không phải tính nộp khoản này. "
           "Vì thuế tính theo phần trăm, xăng lên thì tiền thuế lên theo, xăng xuống thì tiền thuế xuống theo.")),
 D3('vp', HUY, (DUYEN, 'dienthoai', 'worried'), 'CHI TIẾT 2 · TẤM ẢNH MẤT NỬA DƯỚI', ('CHI TIẾT 2: GIA HẠN 3 THUẾ', 'KHÔNG CÓ VAT'),
    ("Chi tiết hai, tấm ảnh mất nửa dưới. Nửa trên đúng: nhà nước giữ ưu đãi cho ba loại thuế. Thuế bảo vệ môi trường không đồng. Thuế tiêu thụ đặc biệt, đánh vào món nhà nước muốn hạn chế, và thuế nhập khẩu, đánh vào hàng mua từ nước ngoài, đều không phần trăm. "
     "Nửa dưới, chỗ bị cắt, mới ghi: riêng VAT thu lại theo luật.")),
 dict(k='giay', cap=('NGHỊ QUYẾT 54/2026/NQ-CP', 'GIỮ 3 LOẠI, THU LẠI 1 LOẠI'), cols=CC, moc=True, giay=dict(
        tieu_de='BỐN LOẠI THUẾ TRONG GIÁ XĂNG, TỪ 1/1/2027', so='Nhân Dân, LuatVietnam, VnEconomy 31/12/2026', dau='TIN THẬT', dieu=[
        ('Thuế bảo vệ môi trường', '0 ĐỒNG/LÍT'), ('Thuế tiêu thụ đặc biệt', '0%'), ('Thuế nhập khẩu ưu đãi', '0%'), ('Thuế giá trị gia tăng', '10%')]),
      say=("Nói dễ hiểu: gia hạn là giữ nguyên chỗ đang được giảm, chứ không giảm thêm. "
           "Ba khoản giữ nguyên thì không đẩy giá lên, một khoản thu lại thì giá tăng. Duyên đọc đúng, chỉ là đọc thiếu nửa trang.")),
 dict(k='giay', cap=('GIỮ ƯU ĐÃI CŨNG TỐN TIỀN', 'NGÂN SÁCH THU ÍT HƠN'), cols=CC, moc=True, giay=dict(
        tieu_de='PHẦN ƯU ĐÃI ĐƯỢC GIA HẠN', so='VnEconomy, Nhân Dân 31/12/2026 · chia đầu người: em tính', dau='SỐ ƯỚC', dieu=[
        ('Ngân sách giảm thu', 'KHOẢNG 12.000 TỶ'), ('Chia 100 triệu dân', 'KHOẢNG 120.000 Đ/NGƯỜI')]),
      say=("Giữ ba chỗ ấy cũng tốn tiền. Ngân sách ước giảm thu khoảng mười hai nghìn tỷ đồng, chia cho chừng một trăm triệu dân là khoảng một trăm hai mươi nghìn đồng mỗi người.")),
 D3('vp', HUY, (BAY, 'noi', 'worried'), 'CHI TIẾT 3 · TỜ CỌC CHỞ XOÀI THÁNG TƯ', ('CHI TIẾT 3: ƯU ĐÃI HẾT 31/3', 'XOÀI CHỞ TỪ 1/4'),
    ("Chi tiết ba, tờ cọc chở xoài tháng Tư. Ưu đãi chỉ kéo tới hết ngày ba mươi mốt tháng Ba. "
     "Chuyến xoài đầu tiên chạy đúng lúc ưu đãi vừa hết. "
     "Nếu tới hôm ấy chưa có văn bản mới, thì các ưu đãi này hết hạn, cả ba khoản trở về quy định cũ. Chú đã chốt giá chuyến mà chưa tính chuyện đó."), nguoc=True),
 dict(k='giay', cap=('TỪ 1/4/2027, VỀ QUY ĐỊNH CŨ', 'NẾU KHÔNG CÓ VĂN BẢN MỚI'), cols=CR, moc=True, giay=dict(
        tieu_de='HẾT ƯU ĐÃI, BA LOẠI THUẾ VỀ ĐÂU?', so='NQ 579/2018 · Luật 66/2025/QH15 · VnEconomy 10/3/2026', dau='NẾU HẾT HẠN', dieu=[
        ('Thuế bảo vệ môi trường', '4.000 Đ/LÍT XĂNG GỐC'), ('Thuế tiêu thụ đặc biệt E10', '7%'), ('Thuế nhập khẩu ưu đãi', 'VỀ BIỂU THUẾ CŨ')]),
      say=("Thuế bảo vệ môi trường về bốn nghìn đồng một lít xăng gốc. Thuế tiêu thụ đặc biệt với xăng E mười về bảy phần trăm. Thuế nhập khẩu thì trở về biểu thuế cũ, mức cụ thể còn tùy nguồn hàng. "
           "Còn giá xăng khi ấy bao nhiêu, em không đoán, vì còn tùy giá thế giới và văn bản mới.")),
 dict(k='bignum', anh=XE, cap=('CHỈ RIÊNG THUẾ MÔI TRƯỜNG', 'NẾU VỀ MỨC THEO LUẬT'), cols=CR, moc=True,
      value=3600, fmt='{:,.0f}', unit=' ĐỒNG/LÍT E10', top='EM TÍNH: 4.000 ĐỒNG X 90% XĂNG GỐC', sub='Chưa kể VAT · phép tính giả định, không phải dự đoán', col=V_,
      say=("Chỉ thử một khoản cho dễ hình dung. Xăng E mười có chín phần xăng gốc, nên thuế môi trường là khoảng ba nghìn sáu trăm đồng một lít. "
           "Với một trăm lít của chú Bảy, đó là ba trăm sáu mươi nghìn đồng mỗi tháng, gần gấp đôi phần tăng lần này. Con số ấy chưa kể VAT.")),
 D3('vp', HUY, (BAY, 'noi', 'relief'), 'TRẢ LỜI CHÚ BẢY', ('ĐẦY BÌNH THÊM 19 NGHÌN', 'CẢ THÁNG THÊM 189 NGHÌN'),
    ("Vậy em trả lời thẳng. Xe chú đầy bình thêm gần mười chín nghìn, cả tháng thêm một trăm tám mươi chín nghìn. "
     "Gia hạn là tin thật, nhờ nó mà chú chưa phải trả thêm ba khoản kia. Nhưng chỉ được ba tháng.")),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường của chú Bảy', anh=CHO, cap=('3 CON ĐƯỜNG', 'CHO XE BA GÁC CHÚ BẢY'), cols=CC, moc=True,
      cards=[('GHI THÊM MỘT DÒNG', 'Xăng đổi trên 10%', 'thì tính lại giá chuyến'), ('GỘP CHUYẾN', 'Bớt 10% quãng đường', 'Đỡ 10 lít mỗi tháng'), ('GHI SỐ LÍT', 'Không ghi số tiền', 'Giá đổi là nhân ra ngay')],
      say=("Em không chọn thay chú. Một, xin nhà vườn ghi thêm một dòng: xăng đổi trên mười phần trăm thì hai bên tính lại giá chuyến. "
           "Hai, gộp chuyến cùng hướng, bớt mười phần trăm quãng đường là đỡ mười lít, hơn hai trăm nghìn đồng, bù được phần tăng. "
           "Ba, ghi sổ theo số lít, giá đổi lúc nào cũng nhân ra được.")),
 dict(k='call', cap=('CHÚ BẢY GỌI NHÀ VƯỜN', 'CHIỀU MÙNG 1/1'), cols=CC, moc=True, call=dict(ten='Nhà vườn xoài', phu='Đang gọi', mau=G_, loi=[
        'Tôi vẫn giữ giá đã hứa', 'Xin ghi thêm một dòng về xăng', 'Xăng xuống tôi cũng bớt']),
      say=("Chú Bảy gọi luôn cho nhà vườn: giá đã hứa chú vẫn giữ, chỉ xin ghi thêm một dòng về xăng. Xăng lên thì tính lại, xăng xuống chú cũng bớt. Đầu dây bên kia đồng ý.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=XE2, cap=('PHÉP THỬ 5 PHÚT', 'CẢ NHÀ ĐỔ MẤY LÍT MỘT THÁNG?'), cols=CC, moc=True,
      items=[('A. Dưới 25 lít: thêm dưới 48K', G_), ('B. 25 đến 70 lít: tới 133K', V_), ('C. Trên 70 lít: hơn 133K', R_)],
      say=("Phép thử cho nhà mình: cộng số lít xăng cả nhà đổ trong một tháng, nhân với một nghìn chín trăm đồng. "
           "A, dưới hai mươi lăm lít, thêm chưa tới năm mươi nghìn, chưa cần đổi gì. B, từ hai mươi lăm tới bảy mươi lít, nên ghi sổ. "
           "C, trên bảy mươi lít, xăng là tiền làm ăn, nên xem lại tuyến đường và giá cước.")),
 dict(k='checklist', anh=HCM, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY TỚI 1/4'), cols=CC, moc=True,
      items=[('Kỳ giá xăng thứ Năm 7/1', V_), ('Văn bản mới trước 31/3', V_), ('Số lít của nhà mình', V_)],
      say=("Ba điều nên theo dõi. Một, kỳ điều hành thứ Năm, mùng bảy tháng Một dương lịch, mọi con số ở trên có thể đổi. "
           "Hai, văn bản mới trước cuối tháng Ba, vì thời hạn ưu đãi có thể được kéo dài, cũng có thể rút ngắn. Ba, số lít của chính nhà mình.")),
 D3('cf', (BAY, 'noi', 'relief'), (DUYEN, 'noi', 'smile'), 'KẾT · CHIỀU MUỘN MÙNG 1/1 · QUÁN CÀ PHÊ', ('"LẦN SAU CON GỬI', 'NHỚ GỬI ĐỦ CẢ TRANG"'),
    ("Chiều muộn, chú Bảy gấp tờ giấy cọc, trên đó có thêm một dòng về xăng. "
     "Chú cười với con gái: lần sau gửi tin, nhớ gửi đủ cả trang nghe con."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'CẢ NHÀ ĐỔ MẤY LÍT MỘT THÁNG'), cols=CC,
      say=("Một tháng nhà anh chị đổ bao nhiêu lít xăng? A, dưới hai mươi lăm lít. B, từ hai mươi lăm tới bảy mươi lít. Hay C, trên bảy mươi lít?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Giá Xăng 1/1/2027 Tăng 1.891 Đồng: Đầy Bình Thêm Bao Nhiêu?'
MT = ("Từ 0 giờ ngày 1/1/2027, giá xăng E10 RON95-III tăng 1.891 đồng mỗi lít, lên tối đa 20.795 đồng, so với mức 18.904 đồng của kỳ 15 giờ ngày 31/12/2026. Cùng lúc đó có tin gia hạn ưu đãi thuế xăng dầu. Vậy đổ đầy bình thêm bao nhiêu, cả tháng thêm bao nhiêu? "
      "Chú Bảy Hòa, 52 tuổi, chạy xe ba gác ở Cần Thơ, và con gái Mỹ Duyên cùng ngồi tính. Ba chi tiết, một lần trước (2022–2023) và một phép thử 5 phút. "
      "Số lít, số chuyến của nhà chú Bảy là ví dụ giả định để minh hoạ cách tính. Giá theo công bố ngày 1/1/2027; kỳ điều hành kế tiếp là thứ Năm 7/1/2027 nên con số có thể đổi.\n\n"
      "Nguồn số liệu:\n"
      "• Báo Gia Lai 1/1/2027 (theo Bộ Công Thương); 24h 1/1/2027: giá xăng dầu từ 0 giờ 1/1/2027 và kỳ 15 giờ 31/12/2026\n"
      "• Báo Văn Hoá 31/12/2026: giá vùng 1, vùng 2; CafeF 24/12/2026: giá kỳ 24/12/2026; Tạp chí Công Thương 29/10/2026: xăng E10 25.734 đồng/lít\n"
      "• Nhân Dân, LuatVietnam, VnEconomy 31/12/2026: Nghị quyết 54/2026/NQ-CP; Nghị quyết 45/2026/NQ-CP\n"
      "• Biểu thuế gốc: Nghị quyết 579/2018/UBTVQH14 (LuatVietnam 23/10/2018, VnExpress 17/10/2025); Luật 66/2025/QH15 (An ninh Thủ đô 1/10/2026); VnEconomy 10/3/2026 (Nghị định 72/2026/NĐ-CP)\n"
      "• Lần trước: LuatVietnam 10/7/2022 và 3/1/2023; Báo Đầu tư 1/1/2023\n"
      "• Em tự tính: số lít nhân mức tăng mỗi lít; chia cho số chuyến trong tháng; thuế bảo vệ môi trường tính trên phần xăng gốc của E10. Mốc A/B/C là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-03', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Chậm nhất nên đăng trước 15:00 thứ Năm 7/1/2027 (kỳ điều hành mới đổi giá). Trễ hơn phải sửa giá và câu kỳ điều hành 7/1.',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    link_web='https://chungkhoanhuynguyen.com/hoc/gia-xang-1-1-2027-tang-1-891-dong-day-binh-them-bao-nhieu.html',
    tags=['giá xăng', 'giá xăng hôm nay', 'giá xăng 1/1/2027', 'giá xăng dầu', 'giá xăng E10', 'thuế xăng dầu', 'gia hạn giảm thuế xăng dầu', 'tiền xăng xe máy', 'nghị quyết 54/2026', 'chứng khoán Huy Nguyễn'],
    bia_hook=['31/12: 18.904Đ', '1/1: 20.795Đ'], badge='1 LÍT XĂNG E10 RON95', bia_anh=HCM,
    bia_hook_b=['ĐỔ ĐẦY BÌNH', 'THÊM MẤY TIỀN?'], badge_b='XĂNG TĂNG TỪ 0H 1/1',
    bia_hook_c=['GIA HẠN ƯU ĐÃI', 'XĂNG VẪN TĂNG?'], badge_c='CHUYỆN XE BA GÁC',
    reel_hook='XĂNG TĂNG 1.891 ĐỒNG MỘT LÍT|ĐẦY BÌNH THÊM BAO NHIÊU???',
    fb_post=("Từ 0 giờ 1/1/2027, xăng E10 tăng 1.891 đồng/lít, lên 20.795 đồng, dù có tin gia hạn giảm thuế.\n"
             "👉 Chú Bảy chạy xe ba gác ở Cần Thơ: đầy bình thêm bao nhiêu, cả tháng thêm bao nhiêu?\n👉 Con gái nhắn tin mừng, sáng ra xăng lại đắt hơn. Vì sao?\n"
             "Ba chi tiết và một phép thử 5 phút cho tiền xăng nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: GIÁ XĂNG 1/1/2027 LÊN 20.795 ĐỒNG – XE BA GÁC CHÚ BẢY (NV1 1/1/2027). %d cảnh 3D.\n" % n3 +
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
