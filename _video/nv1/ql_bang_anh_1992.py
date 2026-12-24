# -*- coding: utf-8 -*-
# BIÊN KỊCH 25/12/2026 – VIDEO DÀI kênh chính "Lãi Suất Anh 1992: 10% Suýt Lên 15% Trong 1 Ngày?" (KEY CH3112AN, lô 20261225_0205, đăng thứ Năm 31/12/2026 20:00)
# Đề: NƯỚC ANH 16/9/1992 (Thứ Tư Đen). Anh Phong (37, vay mua căn hộ lãi thả nổi ở Đà Nẵng), vợ chị Ngà. Khác ql_lai_vay_thang25.py (chuyện hết ưu đãi): phim này là chuyện tỷ giá – lãi suất và phép thử sức chịu lãi.
# Nguồn (đã mở trang gốc 25/12/2026):
#  - Cambridge University Press 2022, A. Naef, "An Exchange Rate History of the United Kingdom", chương "Britain's Last Currency Crisis": ngày 16/9/1992 báo tăng lãi 2 lần, 11 giờ và 14 giờ 15;
#    19 giờ 30 bộ trưởng tài chính báo Anh rời cơ chế tỷ giá; lần tăng thứ hai (15%) bị huỷ vì vốn chỉ áp dụng từ hôm sau. (Shropshire Star ghi lần đầu 10h30, MoneyWeek ghi 19h40 – phim theo sách.)
#  - The Guardian 13/9/2012 "Black Wednesday, 20 years on": neo 2,95 mark, sàn 2,78; 10% -> 12% -> báo 15% từ sáng hôm sau; lãi hạ còn 6% đầu 1993; bảng mất 15%; Anh suy thoái, gần 3 triệu người thất nghiệp.
#  - MoneyWeek: tối 16/9 lãi về 12%, hôm sau về 10%. Bảng Bank Rate của Ngân hàng Trung ương Anh: khoảng 10% từ 5/5/1992; khoảng 9% từ 22/9/1992; khoảng 8% từ 16/10/1992; khoảng 6% từ 26/1/1993.
#  - Hansard (Quốc hội Anh): 20/12/2000 – nhà bị bên cho vay thu hồi: 1991: 75.540; 1992: 68.540 (Hội đồng các tổ chức cho vay mua nhà); 2/11/1992 – tiền trả góp bình quân khoản vay mới: 250,45 bảng/tháng (quý II/1988),
#    346,10 bảng/tháng (quý II/1992), kỳ hạn 25 năm; 11/6/1992 – lãi vay mua nhà bình quân 10,98%; 16/12/1993 – tháng 10/1990 lãi vay mua nhà trên 15%;
#    30/11/1992 – các hội cho vay nhà hạ lãi về khoảng 8,5%: người vay MỚI áp dụng ngay, phần lớn người vay CŨ tới 1/1/1993.
#  - VietnamFinance 24/12/2026 (15:00) "Lãi suất vay mua nhà bắt đầu hạ nhiệt...": lãi cố định 1–2 năm đầu 9–10,7%/năm (khảo sát tháng 10; quý III 9,5–11,5%); thả nổi = lãi cơ sở + biên độ, có nơi biên độ khoảng 3,35%;
#    Hiệp hội Bất động sản TP.HCM: sau ưu đãi có thể lên 16–18%/năm; chuyên gia Đại học Ngân hàng TP.HCM: tiền trả nợ không nên quá 50% thu nhập.
#  - Pháp luật TP.HCM 24/10/2022: từ 25/10/2022 lãi tái cấp vốn 5% -> 6%, đô la lên giá mạnh gây áp lực lên lãi suất và tỷ giá trong nước; Cafeland 30/10/2022: lần 1 ngày 23/9/2022 cũng tăng 1 điểm.
#  - VietnamFinance 24/12/2026 (họp báo Ngân hàng Nhà nước sáng 23/12/2026): năm 2026 đồng Việt Nam tăng khoảng 0,6% so với đô la.
#  - Người Quan Sát 13/11/2026: GDP 9 tháng 2026 tăng 9,01%.
# Em tự tính (python): 50.000 bảng x (15% − 10%) : 12 = 208,33 bảng TIỀN LÃI/tháng (giả định trả lãi trên cả dư nợ, ngân hàng cộng đủ 5 điểm; thực tế mức 15% bị huỷ).
#   75.540 : 365 = 207 căn/ngày.
#   Anh Phong (GIẢ ĐỊNH): dư nợ 1.200 triệu, còn 240 tháng, gốc đều 5 triệu; lãi 12%/năm -> 12 triệu -> 17 triệu/tháng; +5 điểm (17%) -> 17 triệu lãi -> 22 triệu.
#   Thu nhập hai vợ chồng 38 triệu: 17/38 = 44,7%; 22/38 = 57,9%. Phép thử +3 điểm: 1 tỷ x 3% : 12 = 2,5 triệu; nhà anh Phong +3 triệu -> 20/38 = 52,6%. Mốc A/B (40%) là mốc tự đặt.
# Anh Phong, chị Ngà, anh Thành là nhân vật minh hoạ. Không nêu tên ngân hàng, không nêu tên chính khách.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261225_0205'
KEY = 'CH3112AN'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
LON = 'File:London Skyline (125508655).jpeg'
DN1 = 'File:Bright Da Nang skyline (Unsplash).jpg'
DN2 = 'File:Ba Na Hills and Da Nang - DaNang10237.jpg'
DN3 = 'File:272cDa Nang vom Strand aus.jpg'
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

PHONG = 'cuong'; NGA = 'trang'; THANH = 'hung'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='giay', ch='Mở đầu', cap=('NƯỚC ANH, THỨ TƯ 16/9/1992', 'MỘT NGÀY BÁO TĂNG LÃI 2 LẦN'), cols=CR, giay=dict(
        tieu_de='LÃI SUẤT CƠ BẢN NƯỚC ANH · 16/9/1992', so='Cambridge University Press 2022 · The Guardian 13/9/2012', dau='TIN CŨ', dieu=[
        ('11 giờ sáng', 'TỪ 10% LÊN 12%'), ('14 giờ 15', 'BÁO LÊN 15% TỪ HÔM SAU')]),
      say=("Nếu ngày mai lãi vay mua nhà của anh chị tăng thêm năm điểm phần trăm, nhà mình trụ được mấy tháng? "
           "Nước Anh, thứ Tư, mười sáu tháng Chín năm một nghìn chín trăm chín mươi hai. Lãi suất cơ bản là mức gốc để ngân hàng tính lãi cho vay. Mười một giờ sáng, mức ấy từ mười phần trăm lên mười hai phần trăm. "
           "Hai giờ mười lăm chiều, nhà nước báo sẽ lên mười lăm phần trăm.")),
 dict(k='bignum', short=True, anh=LON, cap=('VAY 50.000 BẢNG', 'SUÝT THÊM TỪNG NÀY MỖI THÁNG'), cols=CR,
      value=208, fmt='{:.0f}', unit=' BẢNG', top='TIỀN LÃI THÊM MỖI THÁNG NẾU LÃI TỪ 10% LÊN 15% · EM TÍNH',
      sub='Giả định ngân hàng cộng đủ 5 điểm · 50.000 x 5% : 12', col=V_,
      say=("Với khoản vay năm mươi nghìn bảng, nếu ngân hàng cộng đủ, đó là thêm khoảng hai trăm lẻ tám bảng tiền lãi mỗi tháng. "
           "Nhưng đây là cú lật: bảy giờ rưỡi tối cùng ngày, nhà nước bỏ cuộc. Mức mười lăm phần trăm chưa kịp áp dụng ngày nào.")),
 dict(k='text', anh=DN1, cap=('ĐÀ NẴNG, THÁNG 12/2026', 'NHÀ ANH PHONG VAY LÃI THẢ NỔI'), cols=CC,
      say=("Ở Việt Nam, lãi vay mua nhà bắt đầu hạ nhiệt, nhưng lãi thả nổi nhiều nơi vẫn cao. "
           "Anh Phong ở Đà Nẵng, người đang vay lãi thả nổi, nghe xong chuyện nước Anh thì mở lại hợp đồng của mình.")),
 dict(k='checklist', anh=DN2, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tờ rơi trên cửa tủ lạnh', V_), ('2. Ảnh chụp cũ trong điện thoại', V_), ('3. Số khoanh tròn cuối cuốn sổ', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, tờ rơi chị Ngà dán trên cửa tủ lạnh. Hai, tấm ảnh chụp màn hình cũ trong điện thoại anh Phong. "
           "Ba, con số khoanh tròn ở cuối cuốn sổ chi tiêu.")),
 # ---- Chương 1
 D3('pk', (PHONG, 'noi', 'smile'), (NGA, 'noi', 'smile'), 'TỐI THỨ SÁU 25/12 · CĂN HỘ Ở ĐÀ NẴNG', ('"BÁO NÓI LÃI HẠ RỒI', 'CHẮC NHÀ MÌNH CŨNG HẠ"'),
    ("Tối thứ Sáu, anh Phong, ba mươi bảy tuổi, đọc báo thấy lãi vay mua nhà bắt đầu hạ nhiệt. Anh mừng: chắc khoản nhà mình cũng hạ theo. "
     "Vợ anh, chị Ngà, vừa dán lên cửa tủ lạnh một tờ rơi lãi vay xin ở quầy ngân hàng."), ch='Chương 1 – Căn hộ của anh Phong, chị Ngà'),
 dict(k='giay', cap=('KHOẢN VAY NHÀ ANH PHONG', '17 TRIỆU MỖI THÁNG (VÍ DỤ)'), cols=CC, moc=True, giay=dict(
        tieu_de='KHOẢN VAY MUA CĂN HỘ', so='Số tiền là giả định để minh hoạ · em tính', dau='VÍ DỤ', dieu=[
        ('Còn nợ', '1,2 TỶ, TRẢ TRONG 20 NĂM'), ('Lãi thả nổi đang trả', '12%/NĂM'), ('Mỗi tháng', 'GỐC 5 + LÃI 12 = 17 TRIỆU')]),
      say=("Em lấy ví dụ: nhà anh còn nợ một tỷ hai trăm triệu đồng, lãi suất mười hai phần trăm, tính theo năm. "
           "Mỗi tháng trả năm triệu tiền gốc và mười hai triệu tiền lãi, tổng là mười bảy triệu. "
           "Lãi thả nổi nghĩa là mức lãi thay đổi theo từng kỳ, chứ không cố định.")),
 D3('cf', (PHONG, 'noi', 'smile'), (THANH, 'noi', 'worried'), 'SÁNG THỨ BẢY 26/12 · QUÁN CÀ PHÊ, ĐÀ NẴNG', ('"BÊN ANH NĂM 1992', 'MỘT NGÀY TĂNG LÃI HAI LẦN"'),
    ("Sáng thứ Bảy, anh Phong khoe tin lãi hạ với đồng nghiệp là anh Thành. Anh Thành từng học ở Anh. "
     "Anh kể: năm một nghìn chín trăm chín mươi hai, bên đó có một ngày báo tăng lãi hai lần. Chủ nhà trọ của anh nhớ mãi.")),
 D3('cf', (PHONG, 'noi', 'worried'), (THANH, 'noi', 'smile'), 'SÁNG THỨ BẢY 26/12 · QUÁN CÀ PHÊ, ĐÀ NẴNG', ('TẤM ẢNH CHỤP MÀN HÌNH CŨ', 'NGÀY 24/10/2022'),
    ("Anh Phong lục điện thoại tìm bài báo hôm qua, lại thấy một tấm ảnh chụp màn hình cũ, ngày hai mươi bốn tháng Mười năm hai nghìn không trăm hai mươi hai. "
     "Anh Thành hỏi chụp làm gì. Anh Phong gãi đầu, bảo lâu quá rồi, không nhớ."), nguoc=True),
 dict(k='chat', cap=('"SỔ CHI TIÊU EM GHI XONG', 'CÓ MỘT SỐ EM KHOANH LẠI"'), cols=CC, moc=True, chat=dict(ten='Vợ', tv='Chị Ngà', gio='11:20', mau=G_, msgs=[
        ('Vợ', 'Sổ chi tiêu tháng này em ghi xong rồi'),
        ('Vợ', 'Có một số em khoanh tròn ở trang cuối'),
        ('me', 'Số gì vậy em?'),
        ('Vợ', 'Số 38. Về rồi mình tính')]),
      say=("Gần trưa, chị Ngà nhắn: sổ chi tiêu tháng này ghi xong rồi, có một con số chị khoanh tròn ở trang cuối, số ba mươi tám. Chị hẹn tối về hai vợ chồng cùng tính.")),
 dict(k='text', anh=DN3, cap=('TỜ RƠI, TẤM ẢNH, CUỐN SỔ', 'BA THỨ RỜI NHAU'), cols=CC,
      say=("Tờ rơi, tấm ảnh, cuốn sổ. Ba thứ chẳng liên quan gì tới nước Anh. Nhưng muốn hiểu chúng, mình phải quay lại ngày thứ Tư ấy.")),
 # ---- Chương 2
 dict(k='text', ch='Chương 2 – Lần trước: ngày thứ Tư của nước Anh', anh=LON, cap=('VÌ SAO ANH PHẢI TĂNG LÃI?', 'ĐỂ GIỮ GIÁ ĐỒNG BẢNG'), cols=CC, moc=True,
      say=("Vì sao nước Anh phải làm thế? Từ năm một nghìn chín trăm chín mươi, họ cam kết giữ giá đồng bảng trong một khung so với đồng mark, tiền của nước Đức khi đó. "
           "Khi nhiều người ồ ạt bán đồng bảng, nhà nước tăng lãi suất, mong họ giữ đồng bảng lại để hưởng lãi.")),
 dict(k='giay', cap=('NGƯỜI VAY MỚI Ở ANH', '250 LÊN 346 BẢNG MỖI THÁNG'), cols=CR, moc=True, giay=dict(
        tieu_de='TIỀN TRẢ GÓP NHÀ BÌNH QUÂN, KHOẢN VAY MỚI', so='Biên bản Quốc hội Anh 2/11/1992 · tính theo kỳ hạn 25 năm', dau='TIN CŨ', dieu=[
        ('Quý II năm 1988', '250 BẢNG MỖI THÁNG'), ('Quý II năm 1992', '346 BẢNG MỖI THÁNG')]),
      say=("Người vay mua nhà bên đó vốn đã mệt. Theo biên bản Quốc hội Anh, một khoản vay mới bình quân phải trả khoảng hai trăm năm mươi bảng mỗi tháng năm một nghìn chín trăm tám mươi tám. "
           "Bốn năm sau, khoản vay mới trả khoảng ba trăm bốn mươi sáu bảng.")),
 dict(k='bignum', anh=LON, cap=('NƯỚC ANH NĂM 1991', 'HƠN 200 CĂN NHÀ MỖI NGÀY'), cols=CR, moc=True,
      value=75540, fmt='{:,.0f}', unit=' CĂN', top='NHÀ BỊ BÊN CHO VAY THU HỒI TRONG NĂM 1991', sub='Biên bản Quốc hội Anh 20/12/2000 · năm 1992: 68.540 căn', col=R_,
      say=("Năm một nghìn chín trăm chín mươi mốt, hơn bảy mươi lăm nghìn căn nhà ở Anh bị bên cho vay thu hồi, vì chủ nhà không trả nổi nợ. "
           "Tính ra hơn hai trăm căn mỗi ngày. Nên khi nghe tin lãi lên mười lăm phần trăm, người ta sợ là phải.")),
 dict(k='giay', cap=('16/9/1992 THEO TỪNG GIỜ', '19 GIỜ 30: BỎ CUỘC'), cols=CR, moc=True, giay=dict(
        tieu_de='NGÀY THỨ TƯ ĐEN', so='Cambridge University Press 2022 · MoneyWeek', dau='TIN CŨ', dieu=[
        ('11 giờ', 'LÃI 10% LÊN 12%'), ('14 giờ 15', 'BÁO 15%, ÁP DỤNG TỪ HÔM SAU'), ('19 giờ 30', 'BỎ KHUNG TỶ GIÁ, HUỶ MỨC 15%'), ('Hôm sau', 'LÃI VỀ 10%')]),
      say=("Vậy mà vẫn thua. Theo báo Guardian, giới buôn tiền biết nhà nước không thể giữ mức mười lăm phần trăm mà không làm kinh tế gãy đổ, nên họ cứ bán. "
           "Bảy giờ rưỡi tối, nước Anh rời khung tỷ giá. Hôm sau, lãi suất về lại mười phần trăm.")),
 dict(k='bars', anh=LON, cap=('SAU NGÀY THUA TRẬN', 'LÃI LẠI ĐI XUỐNG'), cols=CC, moc=True,
      top='LÃI SUẤT CƠ BẢN NƯỚC ANH, LÀM TRÒN · NGÂN HÀNG TRUNG ƯƠNG ANH',
      bars=[('Đầu 9/1992', 10, R_, '10%'), ('Giữa 10/1992', 8, V_, '8%'), ('Cuối 1/1993', 6, G_, '6%')],
      say=("Và chuyện lạ nằm ở đây. Thua trận, không phải giữ giá đồng bảng nữa, nhà nước được hạ lãi. Đầu năm sau chỉ còn khoảng sáu phần trăm. "
           "Người vay mua nhà dễ thở hơn. Đổi lại, đồng bảng mất giá khoảng mười lăm phần trăm.")),
 dict(k='checklist', anh=DN2, cap=('ANH 1992 VÀ VIỆT NAM 2026', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: vay nhà 20, 25 năm', V_), ('Giống: lãi vay có lên có xuống', V_), ('Khác: Anh khi ấy suy thoái', G_), ('Khác: Anh giữ giá theo mark Đức', G_)],
      say=("Hai điểm giống: đều vay mua nhà hai mươi, hai mươi lăm năm, và lãi vay có lên có xuống. "
           "Hai điểm khác: nước Anh khi ấy đang khó khăn vì suy thoái, còn kinh tế Việt Nam chín tháng năm nay tăng khoảng chín phần trăm. "
           "Và nước Anh khi ấy phải giữ giá đồng bảng theo đồng mark của Đức.")),
 D3('nh', (PHONG, 'noi', 'worried'), None, 'TRƯA THỨ HAI 28/12 · QUẦY GIAO DỊCH', ('"CHỊ IN GIÚP TÔI', 'TRANG LÃI SUẤT HỢP ĐỒNG"'),
    ("Trưa thứ Hai, anh Phong mang tờ rơi ra quầy ngân hàng, hỏi đúng một câu: khoản của anh bao giờ thì hạ? "
     "Cô nhân viên xem máy, rồi in cho anh trang lãi suất trong hợp đồng. Anh đọc hai lần, gấp lại, cảm ơn rồi ra về."), nv=True),
 dict(k='noti', cap=('BA CÂU HỎI', 'TRONG ĐIỆN THOẠI ANH PHONG'), cols=CC, moc=True, noti=dict(gio='21:10', ngay='Thứ Hai 28/12', items=[
        ('Ghi chú', 'Câu 1', 'Tờ rơi này nói về khoản vay nào?', V_),
        ('Ghi chú', 'Câu 2', 'Ảnh chụp 24/10/2022 là gì?', V_),
        ('Ghi chú', 'Câu 3', 'Số 38 Ngà khoanh để làm gì?', R_)]),
      say=("Tối đó, anh ghi ba câu hỏi. Tờ rơi này nói về khoản vay nào? Tấm ảnh năm hai nghìn không trăm hai mươi hai chụp cái gì? Và số ba mươi tám Ngà khoanh để làm gì?")),
 # ---- Chương 3
 D3('vp', HUY, (PHONG, 'noi', 'worried'), 'SÁNG THỨ BA 29/12 · VĂN PHÒNG', ('"KHOẢN NHÀ TÔI', 'CÓ TỰ GIẢM KHÔNG?"'),
    ("Sáng thứ Ba, anh Phong mang cả ba thứ tới gặp em. Em ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (PHONG, 'noi', 'worried'), 'CHI TIẾT 1 · TỜ RƠI TRÊN CỬA TỦ LẠNH', ('CHI TIẾT 1: LÃI TRÊN TỜ RƠI', 'LÀ CỦA NGƯỜI VAY MỚI'),
    ("Chi tiết một, tờ rơi. Mức lãi trên đó dành cho người vay mới. Tháng Mười vừa rồi, lãi cố định một đến hai năm đầu từ chín phần trăm tới gần mười một phần trăm. "
     "Khoản của anh Phong là khoản cũ. Lãi của anh bằng lãi cơ sở do ngân hàng đặt, cộng thêm biên độ, tức phần cộng cố định ghi trong hợp đồng."), nguoc=True),
 dict(k='giay', cap=('NĂM 1992 CŨNG THẾ', 'NGƯỜI MỚI TRƯỚC, NGƯỜI CŨ SAU'), cols=CC, moc=True, giay=dict(
        tieu_de='LÃI VAY NHÀ Ở ANH VỀ KHOẢNG 8,5%', so='Biên bản Quốc hội Anh 30/11/1992', dau='TIN CŨ', dieu=[
        ('Người vay mới', 'ÁP DỤNG NGAY'), ('Phần lớn người vay cũ', 'TỚI 1/1/1993')]),
      say=("Nước Anh năm ấy cũng vậy. Cuối tháng Mười Một, các hội cho vay hạ lãi mua nhà về khoảng tám phẩy năm phần trăm. Người vay mới được ngay. "
           "Phần lớn người vay cũ phải chờ tới đầu tháng Một. Nghĩa là đọc tin lãi hạ, anh chị hãy hỏi: hạ cho ai, và bao giờ tới lượt mình.")),
 D3('vp', HUY, (PHONG, 'noi', 'smile'), 'CHI TIẾT 2 · ẢNH CHỤP NGÀY 24/10/2022', ('CHI TIẾT 2: LÃI ĐIỀU HÀNH', 'TỪ 5% LÊN 6%'),
    ("Chi tiết hai, tấm ảnh chụp ngày hai mươi bốn tháng Mười năm hai nghìn không trăm hai mươi hai. Đó là tin Ngân hàng Nhà nước tăng lãi tái cấp vốn từ năm phần trăm lên sáu phần trăm. "
     "Đây là mức lãi Nhà nước cho các ngân hàng vay."), nguoc=True),
 dict(k='giay', cap=('VIỆT NAM MÙA THU 2022', 'HƠN 1 THÁNG TĂNG 2 LẦN'), cols=CR, moc=True, giay=dict(
        tieu_de='LÃI TÁI CẤP VỐN NĂM 2022', so='Pháp luật TP.HCM 24/10/2022 · Cafeland 30/10/2022', dau='LẦN TRƯỚC', dieu=[
        ('Từ 23/9/2022', '4% LÊN 5%'), ('Từ 25/10/2022', '5% LÊN 6%'), ('Bối cảnh', 'ĐÔ LA LÊN GIÁ MẠNH')]),
      say=("Hơn một tháng, tăng hai lần, mỗi lần một điểm. Khi ấy đô la lên giá mạnh, gây sức ép lên tỷ giá và lãi suất trong nước. "
           "Điều này nghĩa là gì? Nhà mình vay bằng tiền đồng, nhưng khi đồng đô la nổi sóng, lãi vay vẫn có thể lên theo. "
           "Năm nay thì khác: đồng Việt Nam tăng khoảng không phẩy sáu phần trăm so với đô la.")),
 D3('vp', HUY, (PHONG, 'noi', 'worried'), 'CHI TIẾT 3 · SỐ 38 KHOANH TRÒN', ('CHI TIẾT 3: 38 TRIỆU', 'LÀ THU NHẬP CẢ NHÀ'),
    ("Chi tiết ba, số ba mươi tám. Đó là thu nhập một tháng của hai vợ chồng, ba mươi tám triệu đồng. Trả nợ mười bảy triệu là khoảng bốn mươi lăm phần trăm. "
     "Một chuyên gia Đại học Ngân hàng Thành phố Hồ Chí Minh khuyên không nên quá năm mươi phần trăm. Vậy là còn dưới mốc ấy, nhưng không dư nhiều. "
     "Nhưng thử đặt nhà anh vào ngày thứ Tư ấy, lãi cộng thêm năm điểm thì sao?"), nguoc=True),
 dict(k='bars', anh=DN1, cap=('THỬ CỘNG 5 ĐIỂM LÃI', '17 LÊN 22 TRIỆU MỖI THÁNG'), cols=CR, moc=True,
      top='NỢ 1,2 TỶ, GỐC 5 TRIỆU MỖI THÁNG · VÍ DỤ GIẢ ĐỊNH, KHÔNG PHẢI DỰ BÁO · EM TÍNH',
      bars=[('Lãi 12%', 17, V_, '17 TRIỆU'), ('Lãi 17%', 22, R_, '22 TRIỆU'), ('Thu nhập', 38, X_, '38 TRIỆU')],
      say=("Tiền trả mỗi tháng từ mười bảy lên hai mươi hai triệu đồng, bằng khoảng năm mươi tám phần trăm thu nhập. "
           "Em không dự báo lãi sẽ lên mức đó. Nhưng Hiệp hội Bất động sản Thành phố Hồ Chí Minh từng nêu lãi sau ưu đãi có thể tới mười sáu, mười tám phần trăm. "
           "Dễ nhớ thế này: nợ một tỷ hai trăm triệu, lãi thêm một điểm là thêm một triệu đồng mỗi tháng.")),
 D3('vp', HUY, (PHONG, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA ANH PHONG', ('KHÔNG TỰ GIẢM NGAY', 'HỎI KỲ CHỈNH LÃI TIẾP THEO'),
    ("Vậy em trả lời thẳng: khoản nhà anh có tự giảm không? Không tự giảm ngay theo tin báo. Nó chỉ đổi vào kỳ chỉnh lãi ghi trong hợp đồng, và chỉ giảm nếu lãi cơ sở của ngân hàng ấy giảm. "
     "Nên anh cần hỏi hai điều: kỳ chỉnh tới là ngày nào, và lãi cơ sở lần này là bao nhiêu.")),
 dict(k='call', cap=('"NGÀ ƠI, LÃI NHÀ MÌNH', 'KHÔNG TỰ GIẢM ĐÂU"'), cols=CC, moc=True, call=dict(ten='Vợ', phu='Đang gọi', mau=G_, loi=[
        'Ngà ơi, tờ rơi là lãi cho người mới', 'Nhà mình phải chờ kỳ chỉnh tới', 'Tối nay mình tính lại cuốn sổ']),
      say=("Anh Phong gọi cho vợ ngay dưới sảnh. Chị Ngà nghe xong, nói gọn: vậy tối nay em gỡ tờ rơi xuống.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho khoản vay thả nổi', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO KHOẢN VAY THẢ NỔI'), cols=CC, moc=True,
      cards=[('GIỮ NGUYÊN, LẬP QUỸ PHÒNG', 'Không tốn phí', 'Phải để dành đều'), ('TRẢ BỚT GỐC', 'Tiền lãi giảm ngay', 'Có thể mất phí trả trước'), ('XIN CỐ ĐỊNH LÃI LẠI', 'Biết trước số phải trả', 'Hỏi kỹ phí và thời hạn')],
      say=("Em không chọn thay anh Phong. Một, giữ nguyên, nhưng lập quỹ dự phòng bằng vài tháng trả góp. "
           "Hai, trả bớt tiền gốc: tiền lãi giảm ngay, nhưng phải hỏi phí trả nợ trước hạn. "
           "Ba, hỏi ngân hàng có gói cố định lãi lại không, và so phí chuyển với số tiền đỡ được.")),
 D3('nh', (PHONG, 'noi', 'smile'), (NGA, 'noi', 'smile'), 'SÁNG THỨ TƯ 30/12 · QUẦY GIAO DỊCH', ('"KỲ CHỈNH LÃI TỚI', 'LÀ NGÀY NÀO HẢ CHỊ?"'),
    ("Sáng thứ Tư, hai vợ chồng quay lại quầy. Lần này họ không cầm tờ rơi. Họ hỏi ba câu: kỳ chỉnh lãi tới là ngày nào, lãi cơ sở đang là bao nhiêu, trả bớt gốc thì mất phí bao nhiêu. "
     "Cô nhân viên ghi cả ba câu trả lời ra giấy."), nv=True),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ: LÃI THÊM 3 ĐIỂM', 'TRẢ NỢ CHIẾM BAO NHIÊU?'), cols=CC, moc=True,
      items=[('A. Dưới 40% thu nhập', G_), ('B. Từ 40% đến 50%', V_), ('C. Trên 50% thu nhập', R_)],
      say=("Phép thử năm phút: thử cộng thêm ba điểm lãi. Cứ còn nợ một tỷ đồng thì cộng hai triệu rưỡi vào tiền trả mỗi tháng, rồi chia cho thu nhập cả nhà. "
           "A, dưới bốn mươi phần trăm. B, từ bốn mươi đến năm mươi. C, trên năm mươi phần trăm. "
           "Mốc năm mươi là lời khuyên của chuyên gia, mốc bốn mươi em tự đặt để nhà mình tự soi.")),
 dict(k='giay', cap=('NHÀ ANH PHONG: Ô C', 'KHOẢNG 53% THU NHẬP'), cols=CC, moc=True, giay=dict(
        tieu_de='PHÉP THỬ NHÀ ANH PHONG (EM TÍNH)', so='Nợ 1,2 tỷ, thu nhập 38 triệu là giả định', dau='EM TÍNH', dieu=[
        ('Đang trả', '17 TRIỆU'), ('Lãi thêm 3 điểm', 'CỘNG 3 TRIỆU'), ('20 : 38 triệu', 'KHOẢNG 53%, Ô C')]),
      say=("Nhà anh Phong: mười bảy triệu cộng ba triệu là hai mươi triệu đồng, khoảng năm mươi ba phần trăm thu nhập, ô C. "
           "Ô C không có nghĩa là phải bán nhà. Nó nhắc nên có quỹ dự phòng trước khi sóng tới.")),
 dict(k='checklist', anh=DN3, cap=('3 ĐIỀU NÊN THEO DÕI', 'KHI VAY LÃI THẢ NỔI'), cols=CC, moc=True,
      items=[('Ngày chỉnh lãi kỳ tới', V_), ('Lãi cơ sở của ngân hàng mình', V_), ('Tỷ giá đô la với tiền đồng', V_)],
      say=("Ba điều nên theo dõi. Một, ngày chỉnh lãi kỳ tới của chính khoản vay nhà mình. "
           "Hai, lãi cơ sở của ngân hàng đang cho vay. Ba, tỷ giá đô la, vì khi nó căng, lãi suất thường khó xuống.")),
 D3('pk', (PHONG, 'noi', 'smile'), (NGA, 'noi', 'relief'), 'KẾT · TỐI THỨ TƯ 30/12 · CĂN HỘ Ở ĐÀ NẴNG', ('CỬA TỦ LẠNH', 'GIỜ DÁN NGÀY CHỈNH LÃI'),
    ("Tối thứ Tư, chị Ngà gỡ tờ rơi, dán lên tủ lạnh mảnh giấy ghi ngày chỉnh lãi. "
     "Trong cuốn sổ, cạnh số ba mươi tám, anh Phong viết thêm một dòng: quỹ dự phòng."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'NẾU LÃI THÊM 3 ĐIỂM'), cols=CC,
      say=("Nếu lãi vay tăng thêm ba điểm, tiền trả nợ chiếm bao nhiêu thu nhập nhà anh chị? "
           "A, dưới bốn mươi phần trăm. B, từ bốn mươi đến năm mươi. Hay C, trên năm mươi phần trăm? Nếu là C, quỹ dự phòng nhà mình đang có mấy tháng?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Lãi Suất Anh 1992: 10% Suýt Lên 15% Trong 1 Ngày?'
MT = ("Lãi suất Anh ngày 16/9/1992: lãi suất cơ bản, mức gốc để ngân hàng tính lãi cho vay, từ 10% lên 12%, rồi nhà nước báo sẽ lên 15% từ hôm sau. Với khoản vay 50.000 bảng, đó là suýt thêm khoảng 208 bảng tiền lãi mỗi tháng. Tối cùng ngày, mức 15% bị huỷ. "
      "Anh Phong, 37 tuổi, vay mua căn hộ lãi thả nổi ở Đà Nẵng, đọc tin lãi vay hạ nhiệt và mừng. Mừng vậy đã đúng chưa? Ba chi tiết, một lần trước và một phép thử 5 phút. "
      "Khoản vay và thu nhập nhà anh Phong là ví dụ giả định để minh hoạ cách tính.\n\n"
      "Nguồn số liệu (nên xem hết phim rồi đọc):\n"
      "• Cambridge University Press 2022 – An Exchange Rate History of the United Kingdom, chương Britain's Last Currency Crisis\n"
      "• The Guardian 13/9/2012 – Black Wednesday, 20 years on; MoneyWeek – 16 September 1992\n"
      "• Ngân hàng Trung ương Anh – bảng lãi suất cơ bản các năm\n"
      "• Biên bản Quốc hội Anh (Hansard) 2/11/1992, 30/11/1992, 20/12/2000\n"
      "• VietnamFinance 24/12/2026 – lãi suất vay mua nhà; tỷ giá năm 2026 (họp báo Ngân hàng Nhà nước 23/12/2026)\n"
      "• Pháp luật TP.HCM 24/10/2022; Cafeland 30/10/2022; Người Quan Sát 13/11/2026 – GDP 9 tháng\n"
      "• Em tự tính: 208 bảng = 50.000 x 5% : 12, giả định ngân hàng cộng đủ 5 điểm và tính lãi trên cả khoản vay. Các phép tính nhà anh Phong là ví dụ, không phải dự báo lãi suất.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-31', gio_goi_y='20:00', gio='20:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Trước khi đăng kiểm lại: Ngân hàng Nhà nước có đổi lãi suất điều hành trong tuần 25–31/12/2026 không; nếu có thì sửa câu "đang hạ nhiệt" ở cảnh 3.',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['lãi vay mua nhà', 'lãi suất thả nổi', 'vay mua nhà', 'thứ tư đen 1992', 'black wednesday 1992', 'lai suat vay mua nha', 'lãi suất vay mua nhà 2026', 'tỷ giá và lãi suất',
          'vay mua căn hộ Đà Nẵng', 'trả nợ ngân hàng', 'lịch sử tiền tệ', 'chứng khoán Huy Nguyễn'],
    bia_hook=['SÁNG: 10%', 'CHIỀU BÁO: 15%'], badge='NƯỚC ANH 16/9/1992', bia_anh=HCM,
    bia_hook_b=['LÃI THẢ NỔI', 'NHÀ MÌNH SAO?'], badge_b='ANH PHONG Ở ĐÀ NẴNG',
    bia_hook_c=['ANH NĂM 1991', '75.540 CĂN NHÀ'], badge_c='BỊ THU HỒI TRONG NĂM',
    reel_hook='SÁNG LÃI 10%, CHIỀU BÁO 15%|NHÀ ĐANG VAY THÌ SAO???',
    fb_post=("Nước Anh, 16/9/1992: 11 giờ sáng lãi suất từ 10% lên 12%, 14 giờ 15 báo sẽ lên 15%. Tối cùng ngày, nhà nước bỏ cuộc.\n"
             "👉 Vay 50.000 bảng thì suýt thêm khoảng 208 bảng tiền lãi mỗi tháng (tính trên giả định ngân hàng cộng đủ).\n"
             "👉 Anh Phong ở Đà Nẵng, đang vay lãi thả nổi, đọc tin lãi vay hạ nhiệt và mừng. Mừng vậy đã đúng chưa?\n"
             "Ba chi tiết và một phép thử 5 phút cho nhà đang vay.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: NƯỚC ANH 16/9/1992 – LÃI THẢ NỔI NHÀ MÌNH (biên kịch 25/12/2026). %d cảnh 3D.\n" % n3 +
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
