# -*- coding: utf-8 -*-
# NV1 5/12/2026 04:00 – VIDEO DÀI kênh chính "Thuốc Lá Gây Thiệt 108 Nghìn Tỷ, Thêm 2.000Đ/Bao: Ai Trả?"
# Đề: Luật Thuế tiêu thụ đặc biệt (sửa đổi) số 66/2025/QH15 – QH thông qua 14/6/2025, hiệu lực 1/1/2026; từ 1/1/2027:
#   thuốc lá điếu cộng thêm mức tuyệt đối 2.000 đ/bao (2028: 4.000; 2029: 6.000; 2030: 8.000; 2031: 10.000), vẫn giữ 75%;
#   bia 65% (2026) -> 70% (2027) -> 75 -> 80 -> 85 -> 90% (2031); nước giải khát có đường > 5g/100ml: 8% (2027), 10% (từ 2028).
# Nguồn (mở trang gốc 5/12/2026, chi tiết trong MT):
#   Tạp chí Công Thương (thông qua 14/6/2025, 448/454 ĐB tán thành; nước ngọt 8% từ 1/1/2027, 10% từ 2028; các loại không chịu thuế);
#   Đại biểu Nhân dân 15/7/2025 (hiệu lực 1/1/2026; 2.000 đ/bao/năm từ 2027, 10.000 đ/bao năm 2031; bia 65% 2026, 70% 2027, 90% 2031);
#   Tuổi Trẻ 11/7/2025 (cùng lộ trình); LuatVietnam – bản tiếng Anh Luật 66/2025/QH15 (biểu thuế từng năm 2027–2031 cho thuốc lá điếu, bia);
#   WHO Việt Nam 16/10/2024 (hơn 15 triệu người hút; thiệt hại 108 nghìn tỷ đ/năm = 1,14% GDP; thuế = 36% giá bán lẻ, WHO khuyến nghị ≥75%;
#     2010–2022 GDP/người gấp 3, giá bao bán chạy nhất chỉ tăng 55%);
#   VietnamPlus 21/11/2024 (108.000 tỷ, Hội Kinh tế Y tế VN ước tính sơ bộ 2022; gấp khoảng 5 lần số thu thuế thuốc lá; 104.300 ca tử vong/năm;
#     thuế TTĐB thuốc lá tăng 3 lần 2008–2019, "các lần tăng quá ít, chỉ giảm tiêu thụ vào năm tăng thuế, sau đó lại tăng trở lại");
#   Báo Đà Nẵng 15/12/2014 (Luật sửa đổi 2014: bia 55% 2016, 60% 2017, 65% 2018; thuốc lá 70% 2016, 75% 2019; QH khoá XIII kỳ 8 bế mạc 28/11/2014).
# EM TỰ TÍNH (giả định thuế chuyển hết vào giá bán, nguồn không nêu tỷ lệ chuyển vào giá; số thuốc lá là MỨC TỐI THIỂU – chưa cộng VAT trên phần tăng):
#   Thuốc lá 1 bao/ngày: 365 bao x 2.000 = 730.000 đ năm 2027; x 4.000 = 1.460.000 năm 2028; x 10.000 = 3.650.000 năm 2031;
#     cộng 5 năm 2027–2031: 365 x (2+4+6+8+10) nghìn = 10.950.000 đ (ít nhất 10,95 triệu) so với giá 2026.
#   Bia: thuế tính trên giá chưa có thuế TTĐB -> giá có thuế = gốc x (1+t). 1,70/1,65 = +3,03% (2027); 1,90/1,65 = +15,15% (2031).
#     Giả định lốc 6 lon 90.000 đ, mỗi tuần 1 lốc: +2.727 đ/lốc, x52 = 141.818 đ (khoảng 140 nghìn) năm 2027; 2031: +709.091 đ (hơn 700 nghìn)/năm.
#   Nước ngọt: giả định lốc 6 chai 60.000 đ/tuần, giá tăng đúng 8% trên giá bán lẻ (mức trần vì thuế tính trên giá xuất xưởng):
#     4.800 đ/tuần x 52 = 249.600 đ (khoảng 250 nghìn) năm 2027; 10% -> 312.000 đ năm 2028.
#   108.000 tỷ / hơn 15 triệu người hút = khoảng 7,2 triệu đ cho mỗi người hút mỗi năm (chỉ để hình dung; chi phí gồm cả người hút thụ động).
# Sơn, Lan, ông Bảy là nhân vật hư cấu; mọi số tiêu dùng nhà Sơn là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH"). Không nêu tên hãng thuốc lá/bia/nước ngọt.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261205_0302'
KEY = 'CH1012TL'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('THUỐC LÁ THÊM 2.000Đ MỖI BAO', 'THIỆT HẠI 108 NGHÌN TỶ MỖI NĂM'), cols=CC, noti=dict(gio='20:10', ngay='Thứ Tư 2/12', items=[
        ('Zalo', 'Đại lý tạp hoá', 'Từ 1/1/2027 thuốc lá thêm thuế 2.000đ/bao. Anh nhập trữ không?', V_),
        ('Tin tức', 'Tóm tắt theo WHO Việt Nam · 16/10/2024', 'Thuốc lá gây thiệt hại kinh tế khoảng 108 nghìn tỷ đồng mỗi năm', R_)]),
      say=("Một tuần, nhà anh chị chi bao nhiêu tiền cho bao thuốc, lốc bia và chai nước ngọt? "
           "Từ ngày một tháng một năm hai nghìn không trăm hai mươi bảy, mỗi bao thuốc lá phải chịu thêm hai nghìn đồng thuế. "
           "Trong khi đó, theo Tổ chức Y tế Thế giới, thuốc lá gây thiệt hại cho Việt Nam hơn một trăm nghìn tỷ đồng mỗi năm.")),
 dict(k='bignum', short=True, anh=HCM, cap=('THIỆT HẠI DO THUỐC LÁ', 'KHOẢNG 108 NGHÌN TỶ MỖI NĂM'), cols=CR,
      value=108000, fmt='{:,.0f}', unit=' TỶ', top='CHI PHÍ ĐIỀU TRỊ, ỐM ĐAU, TỬ VONG SỚM DO THUỐC LÁ · ƯỚC TÍNH NĂM 2022',
      sub='Chia hơn 15 triệu người hút: khoảng 7 triệu/người (em tự tính) · WHO VN 16/10/2024', col=R_,
      say=("Chia bình quân, xã hội gánh khoảng bảy triệu đồng cho mỗi người hút mỗi năm. "
           "Thuế thêm hai nghìn đồng một bao nghe thì nhỏ. Vậy cuối cùng, ai trả khoản thuế mới này? Cuối phim em gửi anh chị một phép thử, tự soi được trong năm phút.")),
 D3('pk', ('hung', 'dienthoai', 'smile'), ('trang', 'noi', 'worried'), 'TỐI THỨ TƯ · TIỆM TẠP HOÁ', ('"NHẬP TRỮ TRƯỚC 1/1', 'QUA NĂM BÁN LỜI"'),
    ("Em, Huy Nguyễn, kể chuyện anh Sơn. Nhân vật hư cấu, số liệu thật. Sơn bốn mươi hai tuổi, chủ một tiệm tạp hoá nhỏ ở Đồng Nai. "
     "Đọc tin đại lý, anh hớn hở bảo vợ: nhập trữ thuốc lá, bia, nước ngọt trước ngày một tháng một, qua năm giá lên là tiệm lời. "
     "Chị Lan không cười. Chị chỉ ra chiếc ghế nhựa trước hiên, nơi ba anh đang hút điếu thứ mấy trong ngày.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ TƯ · TRƯỚC HIÊN', ('THUẾ NÀY', 'AI TRẢ?'),
    ("Lan hỏi một câu làm Sơn khựng lại: thuế này rốt cuộc ai trả? "
     "Sơn ấp úng, chưa trả lời được."), nguoc=True),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Cuốn sổ ghi nợ của ông Bảy', V_), ('2. Tờ lịch khoanh ngày 1/1', V_), ('3. Câu "thuốc rẻ hơn cà phê"', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, cuốn sổ ghi nợ, nơi ông Bảy, ba anh Sơn, lấy thuốc mỗi ngày. "
           "Hai, tờ lịch treo tường mà Sơn khoanh đỏ ngày một tháng một. Ba, câu ông Bảy hay nói: thuốc lá còn rẻ hơn ly cà phê.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Luật mới nói gì?', cap=('LUẬT ĐÃ THÔNG QUA 14/6/2025', 'HIỆU LỰC TỪ 1/1/2026'), cols=CC, moc=True, giay=dict(
        tieu_de='LUẬT THUẾ TIÊU THỤ ĐẶC BIỆT (SỬA ĐỔI) · SỐ 66/2025/QH15', so='Tạp chí Công Thương · Đại biểu Nhân dân 15/7/2025', dau='TIN THẬT', dieu=[
        ('Quốc hội thông qua', '14/6/2025'), ('Đại biểu tán thành', '448/454'), ('Luật có hiệu lực', '1/1/2026'), ('Mức mới với thuốc lá, bia, nước ngọt', 'TỪ 1/1/2027')]),
      say=("Thuế tiêu thụ đặc biệt đánh thêm vào những món Nhà nước muốn hạn chế, như thuốc lá, rượu bia. "
           "Luật sửa đổi được Quốc hội thông qua ngày mười bốn tháng sáu năm ngoái, có hiệu lực từ đầu năm nay. "
           "Còn mức mới với thuốc lá, bia, nước ngọt thì từ ngày một tháng một năm sau.")),
 dict(k='giay', cap=('TỪ 1/1/2027', 'MỖI BAO THÊM 2.000 ĐỒNG'), cols=CR, moc=True, giay=dict(
        tieu_de='THUỐC LÁ ĐIẾU · TỪ 1/1/2027', so='Luật 66/2025/QH15 · Tuổi Trẻ 11/7/2025', dau='TIN THẬT', dieu=[
        ('Thuế suất trên giá xuất xưởng', 'GIỮ 75%'), ('Cộng thêm mức tuyệt đối', '2.000 ĐỒNG/BAO'), ('Một bao tính theo', '20 ĐIẾU')]),
      say=("Với thuốc lá điếu, mức phần trăm giữ nguyên bảy mươi lăm phần trăm, tính trên giá bán của nhà sản xuất khi chưa có thuế này. Cái mới là cộng thêm một khoản cố định trên mỗi bao hai mươi điếu: năm hai nghìn không trăm hai mươi bảy là hai nghìn đồng. Bao rẻ hay bao đắt đều cộng như nhau.")),
 D3('pk', ('hung', 'noi', 'worried'), ('cuong', 'noi', 'smile'), 'SÁNG THỨ NĂM · TIỆM TẠP HOÁ', ('ÔNG BẢY: "HAI NGHÌN THÌ', 'NHẰM NHÒ GÌ"'),
    ("Sáng thứ Năm, ông Bảy ra quầy lấy bao thuốc như mọi ngày. Ông hút đã hơn ba mươi năm, ngày một bao. "
     "Sơn ghi sổ nợ, rồi kể chuyện thuế mới. Ông Bảy xua tay: hai nghìn thì nhằm nhò gì.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Bia và nước ngọt', cap=('BIA: 65% LÊN 70%', 'NƯỚC NGỌT CÓ ĐƯỜNG: 8%'), cols=CC, moc=True, giay=dict(
        tieu_de='BIA VÀ NƯỚC GIẢI KHÁT CÓ ĐƯỜNG', so='Luật 66/2025/QH15 · Tạp chí Công Thương', dau='TIN THẬT', dieu=[
        ('Bia năm 2026', '65%'), ('Bia từ 1/1/2027', '70%'), ('Nước ngọt trên 5g đường/100ml, 2027', '8%'), ('Sữa, nước khoáng, nước ép nguyên chất', 'KHÔNG CHỊU')]),
      say=("Thuế bia năm nay là sáu mươi lăm phần trăm, sang năm lên bảy mươi phần trăm. "
           "Nước giải khát có hơn năm gam đường trong một trăm mi li lít thì lần đầu chịu thuế này, tám phần trăm. "
           "Sữa, nước khoáng, nước ép nguyên chất thì không.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ NĂM · CẠNH TỦ MÁT', ('LỐC BIA, LỐC NƯỚC NGỌT', 'NHÀ MÌNH CŨNG UỐNG'),
    ("Tối đó, Lan mở tủ mát. Nhà chị cũng là khách của chính tiệm: mỗi tuần một lốc bia sáu lon cho Sơn xem bóng đá, một lốc nước ngọt sáu chai cho cả nhà. "
     "Chị lấy cuốn tập ra tính.")),
 dict(k='giay', short=True, cap=('BIA, NƯỚC NGỌT NHÀ SƠN', 'THÊM KHOẢNG 390 NGHÌN NĂM 2027'), cols=CR, moc=True, giay=dict(
        tieu_de='LAN TÍNH THỬ (VÍ DỤ GIẢ ĐỊNH, EM TỰ TÍNH)', so='Giả định thuế chuyển hết vào giá bán', dau='VÍ DỤ', dieu=[
        ('Bia: lốc 6 lon 90 nghìn, giá tăng 3%', '+2.700Đ/LỐC'), ('Bia, 52 lốc một năm', '+140 NGHÌN'), ('Nước ngọt: lốc 60 nghìn, tăng 8%', '+4.800Đ/LỐC'), ('Nước ngọt, 52 lốc một năm', '+250 NGHÌN')]),
      say=("Em giả định lốc bia chín mươi nghìn, thuế cộng hết vào giá. "
           "Vì sao bia chỉ tăng khoảng ba phần trăm? Thuế tính trên giá gốc: giá gốc một trăm đồng, trước cộng thuế thành một trăm sáu mươi lăm, nay thành một trăm bảy mươi. Mỗi lốc thêm chừng hai nghìn bảy trăm đồng.")),
 dict(k='giay', cap=('BIA, NƯỚC NGỌT NHÀ SƠN', 'THÊM KHOẢNG 390 NGHÌN NĂM 2027'), cols=CR, moc=True, giay=dict(
        tieu_de='LAN TÍNH THỬ (VÍ DỤ GIẢ ĐỊNH, EM TỰ TÍNH)', so='Giả định thuế chuyển hết vào giá bán', dau='VÍ DỤ', dieu=[
        ('Bia: lốc 6 lon 90 nghìn, giá tăng 3%', '+2.700Đ/LỐC'), ('Bia, 52 lốc một năm', '+140 NGHÌN'), ('Nước ngọt: lốc 60 nghìn, tăng 8%', '+4.800Đ/LỐC'), ('Nước ngọt, 52 lốc một năm', '+250 NGHÌN')]),
      say=("Nước ngọt, em giả định lốc sáu mươi nghìn đồng, lấy mức trần là tăng đúng tám phần trăm, thêm bốn nghìn tám trăm đồng. "
           "Cả năm, nhà Sơn tốn thêm khoảng một trăm bốn mươi nghìn tiền bia và hai trăm năm mươi nghìn tiền nước ngọt.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'worried'), 'TỐI THỨ NĂM · PHÒNG KHÁCH', ('"CHƯA TỚI 400 NGHÌN', 'LO GÌ"'),
    ("Sơn nhìn con số, cười: chưa tới bốn trăm nghìn một năm, lo gì. "
     "Điều này nghĩa là gì với túi tiền anh chị? Với bia và nước ngọt, nếu uống vừa phải, khoản tăng năm đầu không lớn. "
     "Nhưng Lan chưa gấp cuốn tập. Chị còn một dòng chưa tính: tiền thuốc của ba."), nguoc=True),
 # ---- Chương 3
 dict(k='noti', ch='Chương 3 – Lần trước: tăng thuế 2016 đến 2019', cap=('BIA 3 BẬC, THUỐC LÁ 2 BẬC', 'MỖI LẦN CHỈ NHÍCH ÍT'), cols=CC, moc=True, noti=dict(gio='22:05', ngay='Thứ Năm 3/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Đà Nẵng · 15/12/2014', 'Luật sửa đổi 2014: bia 55% năm 2016, 60% năm 2017, 65% năm 2018', V_),
        ('Tin tức', 'Tóm tắt theo VietnamPlus · 21/11/2024', 'Thuế thuốc lá: 70% năm 2016, 75% năm 2019; mức tăng quá ít', R_)]),
      say=("Đây không phải lần đầu tăng thuế. Theo luật sửa đổi năm hai nghìn không trăm mười bốn, thuế bia lên sáu mươi lăm phần trăm vào năm hai nghìn không trăm mười tám. "
           "Thuế thuốc lá lên bảy mươi lăm phần trăm vào năm hai nghìn không trăm mười chín.")),
 dict(k='bars', anh=HN, cap=('THUẾ TRONG GIÁ BÁN LẺ: 36%', 'KHÁC VỚI MỨC 75% TRONG LUẬT'), cols=CR, moc=True,
      top='TỶ LỆ THUẾ TRONG GIÁ BÁN LẺ BAO THUỐC LÁ, % · WHO VIỆT NAM 16/10/2024',
      bars=[('Việt Nam', 36, R_, '36%'), ('Thế giới', 62, V_, '62%'), ('WHO khuyến nghị', 75, G_, 'ÍT NHẤT 75%')],
      say=("Kết quả ra sao? Theo các chuyên gia VietnamPlus dẫn, các lần tăng ấy quá ít, chỉ kéo giảm hút thuốc đúng năm tăng thuế. "
           "Có một cách đo khác. Không phải mức bảy mươi lăm phần trăm trong luật, mà là phần thuế nằm trong giá anh chị trả ở quầy. Theo báo cáo năm hai nghìn không trăm hai mươi tư của Tổ chức Y tế Thế giới, phần ấy chỉ khoảng ba mươi sáu phần trăm giá một bao thuốc ở Việt Nam. "
           "Bình quân thế giới là sáu mươi hai phần trăm, còn tổ chức này khuyến nghị ít nhất bảy mươi lăm phần trăm giá bán lẻ.")),
 dict(k='checklist', anh=HCM, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: bia tăng thêm 5 điểm %', V_), ('Giống: báo trước hơn 1 năm', V_), ('Khác: thêm tiền cố định mỗi bao', G_), ('Khác: lần đầu thuế nước ngọt', G_)],
      say=("Hai điểm giống lần trước: bia vẫn tăng năm điểm phần trăm, và luật thông qua trước hơn một năm. "
           "Hai điểm khác: thuốc lá thêm khoản cố định mỗi bao, và lần đầu nước ngọt có đường chịu thuế.")),
 # ---- Chương 4
 dict(k='chat', ch='Chương 4 – Cú lật ở tiệm tạp hoá', cap=('ĐẠI LÝ: "NHẬP 50 CÂY', 'TRƯỚC 1/1 ĐI ANH"'), cols=CR, moc=True, chat=dict(ten='Đại lý tạp hoá', tv='Đang hoạt động', gio='09:20', mau=V_, msgs=[
        ('Đại lý tạp hoá', 'Anh lấy 50 cây thuốc, 30 thùng bia trước 1/1 không?'),
        ('Đại lý tạp hoá', 'Trả trước, giá năm nay'),
        ('me', 'Để em tính lại đã')]),
      say=("Sáng thứ Sáu, đại lý nhắn tiếp: lấy năm mươi cây thuốc, ba mươi thùng bia trước ngày một tháng một, trả trước, giá năm nay. Sơn xin để tính lại đã.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TRƯA THỨ SÁU · TIỆM TẠP HOÁ', ('TIỀN VỐN NẰM TRONG KHO', 'TIỆM CẦN TIỀN QUAY VÒNG'),
    ("Lan hỏi lại: tiền đâu trả trước cả kho hàng, khi tiền nhập hàng cuối năm còn chưa đủ? "
     "Tiệm nhỏ sống nhờ tiền quay vòng. Dồn vốn vào kho chờ giá lên, là chấp nhận thiếu tiền nhập những món khác đúng mùa bán chạy."), nguoc=True),
 dict(k='giay', cap=('NGƯỜI NỘP THUẾ: NHÀ SẢN XUẤT', 'NGƯỜI TRẢ TIỀN: NGƯỜI MUA'), cols=CC, moc=True, giay=dict(
        tieu_de='AI NỘP, AI TRẢ? (EM GIẢI THÍCH)', so='Thuế tiêu thụ đặc biệt thu ở khâu sản xuất, nhập khẩu', dau='GIẢI THÍCH', dieu=[
        ('Ai nộp thuế cho Nhà nước', 'NHÀ SẢN XUẤT, NHẬP KHẨU'), ('Tiền thuế nằm ở đâu', 'TRONG GIÁ BÁN'), ('Ai trả cuối cùng', 'NGƯỜI MUA, NẾU CỘNG HẾT VÀO GIÁ')]),
      say=("Cú lật: tiệm tạp hoá không nộp thuế này. Nhà sản xuất hoặc nhập khẩu nộp, rồi tính vào giá bán. "
           "Với túi tiền anh chị, nghĩa là người trả cuối cùng là người hút, người uống.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ BẢY · QUÁN CÀ PHÊ', ('"THUỐC LÁ CÒN RẺ', 'HƠN LY CÀ PHÊ"'),
    ("Chiều thứ Bảy, Sơn chở ba ra quán cà phê đầu xóm. Ông Bảy gọi ly cà phê sữa, châm điếu thuốc, rồi nói câu quen thuộc: "
     "thuốc lá còn rẻ hơn ly cà phê, tăng chút có sao. Sơn ngồi im, nhẩm lại cuốn sổ nợ.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'SÁNG THỨ HAI · VĂN PHÒNG', ('"NHẬP TRỮ HAY KHÔNG?', 'BA EM CÓ SAO KHÔNG?"'),
    ("Sáng thứ Hai, Sơn ghé văn phòng em. Anh hỏi hai câu: có nên nhập trữ, và ba anh sẽ tốn thêm bao nhiêu. "
     "Em bảo anh nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · CUỐN SỔ NỢ', ('CHI TIẾT 1: 365 BAO MỘT NĂM', 'NĂM 2027 THÊM ÍT NHẤT 730 NGHÌN'),
    ("Chi tiết một, cuốn sổ nợ. Ngày một bao, một năm là ba trăm sáu mươi lăm bao. Nhân với hai nghìn đồng tiền thuế mới, em tính ra năm hai nghìn không trăm hai mươi bảy, ông Bảy tốn thêm ít nhất bảy trăm ba mươi nghìn đồng. "
     "Đó là khi giả định thuế cộng hết vào giá, chưa tính thuế giá trị gia tăng. Riêng ông đã gần gấp đôi tiền bia, nước ngọt của cả nhà."), nguoc=True),
 dict(k='bars', anh=HN, cap=('CHI TIẾT 2: KHÔNG CHỈ MỘT LẦN', 'MỖI NĂM CỘNG THÊM 2.000Đ'), cols=CR, moc=True,
      top='THUẾ TUYỆT ĐỐI MỖI BAO THUỐC LÁ ĐIẾU, ĐỒNG · LUẬT 66/2025/QH15',
      bars=[('Năm 2027', 2000, V_, '2.000Đ'), ('Năm 2028', 4000, R_, '4.000Đ'), ('Năm 2031', 10000, R_, '10.000Đ')],
      say=("Chi tiết hai, tờ lịch khoanh ngày một tháng một. Sơn tưởng thuế tăng một lần rồi thôi. "
           "Thật ra luật ghi cả lộ trình, mỗi năm cộng thêm hai nghìn đồng. Năm hai nghìn không trăm hai mươi tám là bốn nghìn, năm hai nghìn không trăm ba mươi mốt là mười nghìn đồng một bao. "
           "Kho hàng trữ trước ngày một tháng một chỉ né được bậc đầu tiên.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 2 · CỘNG DỒN 5 NĂM', ('2031: THÊM ÍT NHẤT 3,65 TRIỆU', '5 NĂM: ÍT NHẤT 10,95 TRIỆU'),
    ("Với ông Bảy, em tính tiếp. Năm hai nghìn không trăm ba mươi mốt, riêng tiền thuế cộng thêm đã ít nhất ba triệu sáu trăm năm mươi nghìn đồng một năm. "
     "Cộng dồn cả lộ trình, so với giá bây giờ, ông tốn thêm ít nhất mười triệu chín trăm năm mươi nghìn đồng.")),
 dict(k='giay', cap=('CHI TIẾT 3:', 'THUỐC RẺ ĐI SO VỚI MỨC SỐNG'), cols=CC, moc=True, giay=dict(
        tieu_de='VÌ SAO THUỐC LÁ "RẺ HƠN CÀ PHÊ"?', so='WHO Việt Nam 16/10/2024 · VietnamPlus 21/11/2024', dau='TIN THẬT', dieu=[
        ('GDP bình quân đầu người 2010–2022', 'GẤP 3 LẦN'), ('Giá bao bán chạy nhất cùng kỳ', 'CHỈ TĂNG 55%'), ('Thiệt hại so với thu thuế thuốc lá', 'GẤP KHOẢNG 5 LẦN')]),
      say=("Chi tiết ba, câu ông Bảy: thuốc lá còn rẻ hơn ly cà phê. GDP bình quân đầu người là giá trị làm ra tính trên mỗi người. Theo Tổ chức Y tế Thế giới, từ năm hai nghìn không trăm mười đến năm hai nghìn không trăm hai mươi hai, con số ấy tăng gấp ba. "
           "Cùng lúc ấy, giá bao thuốc bán chạy nhất chỉ tăng năm mươi lăm phần trăm. "
           "Thuốc rẻ đi so với mức làm ra của mỗi người, trong khi thiệt hại vì thuốc lá gấp khoảng năm lần số thuế thuốc lá thu được.")),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'NGƯỜI MUA TRẢ, MỖI NĂM MỘT BẬC'), cols=CC, moc=True,
      items=[('Sổ nợ: thêm ít nhất 730 nghìn', V_), ('Lịch: tăng mỗi năm tới 2031', V_), ('Thuốc rẻ đi so với mức sống', V_)],
      say=("Ghép lại, câu hỏi đúng không phải trữ bao nhiêu hàng. Câu hỏi đúng là nhà mình đang trả bao nhiêu cho những món này, và khoản ấy sẽ lớn tới đâu.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà Sơn', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ SƠN'), cols=CC, moc=True,
      cards=[('TRỮ HÀNG', 'Né được 1 bậc thuế', 'Đổi lại: kẹt vốn cuối năm'), ('BÁN ĐÚNG GIÁ', 'Giữ vốn quay vòng', 'Sửa giá khi đại lý báo'), ('TRONG NHÀ', 'Bớt thuốc, bớt nước ngọt', 'Phần tăng thành tiền để dành')],
      say=("Nhà Sơn có ba con đường. Một, trữ nhiều hàng: né một bậc thuế, đổi lại kẹt vốn. "
           "Hai, nhập vừa đủ, theo giá đại lý. Ba, trong nhà bớt thuốc, bớt nước ngọt.")),
 dict(k='call', cap=('"BA BỚT CÒN NỬA BAO', 'TỪ TẾT NÀY"'), cols=CC, moc=True, call=dict(ten='Ba (ông Bảy)', phu='Đang gọi', mau=G_, loi=[
        'Con tính cho ba nghe rồi', 'Ba bớt còn nửa bao từ Tết', 'Sổ nợ đừng ghi nữa']),
      say=("Tối hôm đó, ông Bảy gọi cho Sơn. Nghe con số hơn mười triệu, ông im một lúc, rồi nói: từ Tết này ba bớt còn nửa bao, sổ nợ đừng ghi nữa.")),
 dict(k='giay', cap=('KẾ HOẠCH MỚI NHÀ SƠN', 'NHẬP VỪA ĐỦ, KHÔNG TRỮ KHO'), cols=CC, moc=True, giay=dict(
        tieu_de='KẾ HOẠCH CUỐI NĂM CỦA TIỆM (VÍ DỤ GIẢ ĐỊNH)', so='Lan ghi lại · tiệm tạp hoá ở Đồng Nai', dau='VÍ DỤ', dieu=[
        ('Thuốc lá, bia', 'NHẬP NHƯ MỌI NĂM'), ('Bảng giá', 'SỬA KHI ĐẠI LÝ BÁO'), ('Nước ngọt nhà dùng', 'ĐỔI BỚT SANG TRÀ, NƯỚC LỌC'), ('Tiền thuốc ông Bảy bớt được', 'ĐỂ RIÊNG')]),
      say=("Hai vợ chồng viết lại kế hoạch: không trữ kho. Nước ngọt nhà dùng đổi bớt sang trà. Tiền thuốc ông Bảy bớt được, Lan để riêng một hũ.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'SÁNG THỨ BA · TIỆM TẠP HOÁ', ('TỜ LỊCH VẪN KHOANH 1/1', 'NHƯNG KHO KHÔNG ĐẦY'),
    ("Sáng thứ Ba, tờ lịch vẫn khoanh đỏ ngày một tháng một, nhưng kho không đầy, tiền vẫn quay vòng. "
     "Lan nói, Tết này lời ít hơn anh tính, bù lại ba khỏe thì cả nhà đỡ lo.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'NHÀ MÌNH TỐN THÊM BAO NHIÊU?'), cols=CC, moc=True,
      items=[('A. Thêm dưới 300 nghìn mỗi năm', G_), ('B. Thêm 300 nghìn đến 1 triệu', V_), ('C. Thêm trên 1 triệu mỗi năm', R_)],
      say=("Phép thử cho nhà mình. Anh chị đếm bao thuốc, lốc bia, lốc nước ngọt dùng trong một tuần, nhân năm mươi hai. "
           "Mỗi bao thuốc cộng hai nghìn đồng, bia cộng khoảng ba phần trăm, nước ngọt cộng tám phần trăm. "
           "A, tổng tăng thêm dưới ba trăm nghìn đồng một năm. B, từ ba trăm nghìn đến một triệu đồng. C, trên một triệu đồng. Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC VÀ SAU 1/1/2027'), cols=CC, moc=True,
      items=[('Văn bản hướng dẫn thuế nước ngọt', V_), ('Giá đại lý báo sau 1/1/2027', V_), ('Bậc tiếp theo: 4.000Đ/bao 2028', V_)],
      say=("Ba điều nên theo dõi. Một, hướng dẫn loại nước ngọt nào phải chịu thuế. "
           "Hai, giá đại lý báo sau ngày một tháng một năm sau. "
           "Ba, bậc tiếp theo từ đầu năm hai nghìn không trăm hai mươi tám: bốn nghìn đồng một bao thuốc, nước ngọt có đường lên mười phần trăm.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN CÀ PHÊ', ('THUẾ GHI TÊN NHÀ SẢN XUẤT', 'TIỀN RA TỪ TÚI NHÀ MÌNH'),
    ("Chiều thứ Tư, ông Bảy lại gọi ly cà phê sữa. Lần này ông chỉ châm một điếu, cười bảo Sơn: "
     "thuế nhà nước thu, nhưng tiền ở túi ba, nên ba bớt trước cho chắc."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('THUẾ, GIÁ CẢ, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Thuế, giá cả, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin thuế, giá cả, vĩ mô cập nhật mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Cần tính cho nhà mình, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'NHÀ MÌNH TỐN THÊM BAO NHIÊU?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: sang năm nhà anh chị tốn thêm bao nhiêu vì thuế mới? A, dưới ba trăm nghìn đồng. B, từ ba trăm nghìn đến một triệu đồng. Hay C, trên một triệu đồng? "
           "Nhà chọn C kể em nghe định bớt món nào nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Thuốc Lá Gây Thiệt 108 Nghìn Tỷ, Thêm 2.000Đ/Bao: Ai Trả?'
MT = ("Từ 1/1/2027, mỗi bao thuốc lá chịu thêm 2.000 đồng thuế tiêu thụ đặc biệt, bia lên 70%, nước ngọt có đường lần đầu chịu thuế 8%. Trong khi đó, thuốc lá gây thiệt hại khoảng 108 nghìn tỷ đồng mỗi năm. "
      "Anh Sơn, chủ tiệm tạp hoá nhỏ ở Đồng Nai, định nhập trữ hàng trước 1/1/2027 để ăn chênh; vợ anh, chị Lan, lại nhìn sang ba anh, ông Bảy, người hút thuốc nhiều năm. Ai trả khoản thuế này? Ba chi tiết, một lần trước (2016–2019) và một phép thử 5 phút. "
      "Sơn, Lan, ông Bảy là nhân vật hư cấu; số liệu là thật. Video không nói về giá cổ phiếu, không khuyến nghị mua bán.\n\n"
      "Nguồn số liệu:\n"
      "• Tạp chí Công Thương (\"Quốc hội chính thức thông qua Luật Thuế tiêu thụ đặc biệt (sửa đổi)\"): thông qua 14/6/2025, 448/454 đại biểu tán thành; nước giải khát có đường trên 5g/100ml chịu 8% từ 1/1/2027, 10% từ 2028; sữa, nước khoáng, nước uống đóng chai, nước ép rau quả nguyên chất, nước dừa nguyên chất không thuộc diện chịu thuế\n"
      "• Đại biểu Nhân dân 15/7/2025: Luật có hiệu lực từ 1/1/2026; thuốc lá điếu tăng 2.000 đồng/bao/năm từ 2027, lên 10.000 đồng/bao năm 2031; bia 65% năm 2026, 70% năm 2027, 90% năm 2031\n"
      "• Tuổi Trẻ 11/7/2025: thuốc lá giữ 75%, thêm 2.000 đồng/bao/năm từ 2027, 10.000 đồng/bao năm 2031\n"
      "• Luật 66/2025/QH15 (bản tiếng Anh, LuatVietnam): thuốc lá điếu 2.000 (2027), 4.000 (2028), 6.000 (2029), 8.000 (2030), 10.000 đồng/bao (2031); bia 70-75-80-85-90% (2027–2031); nước giải khát có đường 8% (2027), 10% (2028)\n"
      "• WHO Việt Nam 16/10/2024: hơn 15 triệu người hút thuốc; thiệt hại kinh tế 108 nghìn tỷ đồng/năm (1,14% GDP); thuế chiếm 36% giá bán lẻ, bình quân thế giới 62%, WHO khuyến nghị ít nhất 75%; 2010–2022 GDP bình quân đầu người gấp 3, giá nhãn thuốc bán chạy nhất chỉ tăng 55%\n"
      "• VietnamPlus 21/11/2024: 108.000 tỷ đồng/năm (Hội Kinh tế Y tế Việt Nam ước tính sơ bộ năm 2022), gấp khoảng 5 lần số thu thuế thuốc lá; thuế TTĐB thuốc lá tăng 3 lần giai đoạn 2008–2019 (70% năm 2016, 75% năm 2019); các lần tăng quá ít, chỉ giảm tiêu thụ vào năm tăng thuế, sau đó lại tăng trở lại\n"
      "• Lần trước – Báo Đà Nẵng 15/12/2014: Luật sửa đổi thông qua tại kỳ họp 8, Quốc hội khoá XIII (bế mạc 28/11/2014): bia 55% năm 2016, 60% năm 2017, 65% năm 2018; thuốc lá 70% năm 2016, 75% năm 2019\n"
      "• Em tự tính (giả định thuế chuyển hết vào giá bán; nguồn không nêu tỷ lệ chuyển vào giá): 1 bao/ngày = 365 bao/năm; x 2.000 = 730.000 đồng năm 2027; x 10.000 = 3.650.000 đồng năm 2031; cộng 2027–2031: 365 x (2+4+6+8+10) nghìn = 10.950.000 đồng (gần 11 triệu). Đây là mức tối thiểu: chưa cộng thuế giá trị gia tăng tính trên phần tăng thêm và phần cửa hàng cộng thêm (nếu có). Lưu ý 2 cách đo: 75% trong luật là thuế suất tính trên giá bán của nhà sản xuất chưa có thuế TTĐB; 36%/62%/75% của WHO là tỷ lệ thuế trong giá bán lẻ. "
      "Bia: thuế tính trên giá chưa có thuế TTĐB nên 1,70/1,65 = +3% (2027); giả định lốc 6 lon 90.000 đồng, 52 lốc/năm: +2.700 đồng/lốc, khoảng +140 nghìn/năm. "
      "Nước ngọt: giả định lốc 6 chai 60.000 đồng, 52 lốc/năm, tăng đúng 8% (mức trần, vì thuế tính trên giá xuất xưởng): +4.800 đồng/lốc, khoảng +250 nghìn/năm. "
      "108 nghìn tỷ chia hơn 15 triệu người hút: khoảng 7 triệu đồng/người/năm (để hình dung; chi phí gồm cả người hút thụ động). Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Thuế, giá cả, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính khoản tăng thêm cho nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-10', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 10/12 đã đủ thì chuyển 11/12 07:00 hoặc kho dự phòng (đề dùng được tới trước 1/1/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['thuế tiêu thụ đặc biệt', 'thuế thuốc lá 2027', 'thuế bia 2027', 'thuế nước ngọt có đường', 'luật thuế TTĐB sửa đổi', 'giá thuốc lá tăng', 'giá bia tăng', 'chi phí y tế thuốc lá', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['THÊM 2.000Đ', '108.000 TỶ/NĂM'], badge='THIỆT HẠI DO THUỐC LÁ', bia_anh=HCM,
    bia_hook_b=['NƯỚC NGỌT', 'CŨNG BỊ THUẾ?'], badge_b='BIA LÊN 70%',
    bia_hook_c=['1 BAO/NGÀY', 'TỐN THÊM MẤY?'], badge_c='TÍNH CHO NHÀ MÌNH',
    reel_hook='THUỐC LÁ THÊM 2.000Đ MỖI BAO|AI TRẢ TIỀN???',
    fb_post=("Từ 1/1/2027, mỗi bao thuốc lá chịu thêm 2.000 đồng thuế tiêu thụ đặc biệt (Luật 66/2025/QH15).\n"
             "👉 Bia lên 70%, nước ngọt có đường lần đầu chịu thuế 8%\n👉 Thuốc lá gây thiệt hại khoảng 108 nghìn tỷ đồng mỗi năm (WHO Việt Nam)\n"
             "Sang năm nhà anh chị tốn thêm bao nhiêu?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: THUẾ TIÊU THỤ ĐẶC BIỆT 2027 – THUỐC LÁ, BIA, NƯỚC NGỌT (NV1 5/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
