# -*- coding: utf-8 -*-
# NV1 4/12/2026 01:05 – VIDEO DÀI kênh chính "Vàng giảm gần 30%, giá cả vẫn tăng 5%: sao nhà mình vẫn thấy hụt?"
# Lý do chọn: đề "VÀNG GIẢM, NHÀ HẠ – SAO TIỀN CHỢ VẪN TĂNG, NHÀ MÌNH VẪN THẤY NGHÈO?" đang có 90–215 nghìn view trên YouTube tuần này.
#   Góc: giá TÀI SẢN (vàng, nhà đất) giảm không làm túi tiền hằng ngày dễ thở hơn vì CHI TIÊU vẫn tăng; ai lợi (người cầm tiền mặt), ai thiệt (người vay mua đỉnh).
#   Không trùng 7 ngày: không phải video vàng bắt đáy (vàng chỉ 1 số), không phải nhà đất thanh khoản/thuế (nhà đất chỉ 1 số giá rao).
# Nguồn: mở trang gốc 4/12/2026 – xem MT. CPI tháng 11/2026 chưa công bố tại ngày viết (4/12) nên dùng CPI tháng 10/2026.
# Cách tính: vàng giảm từ đỉnh = (190,8 - 134,9)/190,8 = 29,3% (đỉnh 29/1/2026 theo Lao Động/Stockbiz 7/7/2026; giá bán 1/12/2026 theo Người Quan Sát 1/12/2026) -> "gần 30%".
#   Giá rao nhà đất (101 - 86)/101 = 14,9% -> "khoảng 15%" (Batdongsan, theo Znews 15/10/2026).
# Chị Thu, anh Quang, ông Tư, cậu Bình là nhân vật hư cấu; mọi số nhà Thu, nhà Bình là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH").
#   Sổ nhà Thu: chợ 5 lên 5,2 (+4%), ăn ngoài 3 lên 3,3 (+10%), học phí 3 lên 3,2 (+6,7%), điện gas nước 1,5 lên 1,6 (+6,7%); tổng 12,5 lên 13,3 triệu = +6,4%;
#   thu nhập 20 lên 20,6 triệu = +3% (+600 nghìn) so với chi +800 nghìn -> hụt thêm 200 nghìn mỗi tháng.
#   Nhà Bình: mua 3 tỷ cuối 2025, vay 1,5 tỷ, lãi giả định 9%/năm = 11,25 triệu/tháng; nếu giảm như bình quân 15% thì còn 2,55 tỷ, trên giấy hụt 450 triệu.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261204_0105'
KEY = 'CH0612GN'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('VÀNG RƠI GẦN 30% TỪ ĐỈNH', 'GIÁ CẢ VẪN TĂNG 5%'), cols=CC, noti=dict(gio='21:10', ngay='Thứ Ba 1/12', items=[
        ('Tin tức', 'Tóm tắt theo Người Quan Sát · 1/12/2026', 'Vàng miếng SJC bán ra 134,9 triệu đồng mỗi lượng sáng 1/12', V_),
        ('Tin tức', 'Cục Thống kê, theo Nhân Dân · 3/11/2026', 'Giá tiêu dùng tháng 10 cao hơn cùng kỳ 5,09%', R_)]),
      say=("Vàng rơi gần ba mươi phần trăm từ đỉnh tháng một, giá cả vẫn tăng hơn năm phần trăm, vậy sao ví tiền nhà anh chị vẫn hụt? "
           "Cuối phim, em gửi anh chị một phép thử năm phút để biết nhà mình đang dư ra hay đang hụt đi. "
           "Tối thứ Ba, chị Thu đọc hai tin liền nhau, một tin vàng, một tin giá cả.")),
 dict(k='bignum', short=True, anh=HCM, cap=('VÀNG MIẾNG RƠI GẦN 30%', 'TỪ ĐỈNH THÁNG 1/2026'), cols=CR,
      value=29, fmt='{:,.0f}', unit='%', top='VÀNG MIẾNG SJC GIẢM TỪ ĐỈNH 29/1/2026 · EM TỰ TÍNH TỪ SỐ BÁO',
      sub='Đỉnh 190,8 triệu, ngày 1/12 còn 134,9 triệu mỗi lượng', col=R_,
      say=("Em tự tính: đỉnh cuối tháng một là gần một trăm chín mươi mốt triệu đồng một lượng, nay còn khoảng một trăm ba mươi lăm triệu. Mất gần ba mươi phần trăm từ đỉnh. "
           "Nhà đất cũng hạ giá. Vậy mà tiền đi chợ chẳng nhẹ hơn chút nào.")),
 D3('pk', ('trang', 'dienthoai', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ BA · PHÒNG KHÁCH', ('CUỐN SỔ CHI TIÊU', 'GHI SUỐT 10 NĂM'),
    ("Em, Huy Nguyễn, kể chuyện chị Thu. Nhân vật hư cấu, số liệu thật. Thu bốn mươi lăm tuổi, ở nhà nội trợ, chồng là anh Quang làm thợ kỹ thuật. "
     "Mười năm nay, tối nào chị cũng ghi sổ chi tiêu. Tối nay chị lật sổ năm ngoái ra so, rồi ngồi im rất lâu.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng chữ gạch chân hai lần', V_), ('2. Tấm biển hạ giá đầu ngõ', V_), ('3. Câu của ông Tư', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, trong cuốn sổ có một dòng chị Thu gạch chân hai lần. "
           "Hai, tấm biển hạ giá treo trước căn nhà đầu ngõ. Ba, câu ông Tư hàng xóm hay nói khi uống trà.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Cuốn sổ của chị Thu', short=True, cap=('CHI 12,5 LÊN 13,3 TRIỆU', 'MỖI THÁNG TĂNG HƠN 6%'), cols=CR, moc=True, giay=dict(
        tieu_de='SỔ CHI TIÊU NHÀ THU (VÍ DỤ GIẢ ĐỊNH)', so='Tháng 11/2025 so với tháng 11/2026 · đơn vị triệu đồng', dau='VÍ DỤ', dieu=[
        ('Tiền chợ', '5 LÊN 5,2'), ('Ăn sáng, cơm trưa bên ngoài', '3 LÊN 3,3'), ('Học phí của con', '3 LÊN 3,2'), ('Điện, gas, nước', '1,5 LÊN 1,6')]),
      say=("Em giả định cuốn sổ nhà Thu thế này. Tháng mười một năm ngoái, cả nhà chi mười hai triệu rưỡi. Tháng vừa rồi, cũng chừng ấy thứ, hết mười ba triệu ba trăm nghìn. "
           "Dòng nào cũng nhích lên một chút. "
           "Mỗi tháng chi thêm tám trăm nghìn, tức tăng hơn sáu phần trăm.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'worried'), 'PHÒNG KHÁCH · ANH QUANG HỎI', ('"VÀNG GIẢM, NHÀ HẠ', 'SAO TIỀN CHỢ LẠI TĂNG?"'),
    ("Quang cười: báo nói vàng giảm, nhà hạ, đáng lẽ cái gì cũng phải rẻ đi chứ. Đó là điều nhiều người vẫn tin. "
     "Thu không cãi, lặng lẽ trỏ vào dòng chữ chị gạch chân hai lần, rồi gập sổ lại."), nguoc=True),
 dict(k='noti', cap=('GAS TĂNG HƠN 10%', 'CHỈ TRONG THÁNG 10'), cols=CR, moc=True, noti=dict(gio='07:30', ngay='Thứ Tư 2/12', items=[
        ('Tin tức', 'Theo Cục Thống kê · CPI tháng 10/2026', 'Giá gas tăng 10,35% theo giá thế giới từ 1/10/2026', R_),
        ('Tin tức', 'Theo Cục Thống kê · CPI tháng 10/2026', 'Tiền thuê nhà cao hơn cùng kỳ 4,88%', V_)]),
      say=("Sáng hôm sau, bình gas nhà chị vừa hết, Thu mở lại tin Cục Thống kê công bố đầu tháng mười một. Riêng tháng mười, giá gas tăng hơn mười phần trăm. "
           "Tiền thuê nhà thì cao hơn cùng kỳ, tức so với cùng tháng năm ngoái, gần năm phần trăm.")),
 dict(k='giay', cap=('100 NGHÌN NĂM NGOÁI', 'NAY CẦN KHOẢNG 105 NGHÌN'), cols=CC, moc=True, giay=dict(
        tieu_de='CPI LÀ GÌ? · CỤC THỐNG KÊ, THÁNG 10/2026', so='Theo Nhân Dân 3/11/2026', dau='TIN THẬT', dieu=[
        ('Giỏ hàng một nhà bình thường', 'GẠO, THỊT, ĐIỆN, HỌC PHÍ'), ('Tháng 10 so cùng kỳ', 'TĂNG 5,09%'), ('Bình quân 10 tháng', 'TĂNG 4,57%'), ('Giỏ đồ năm ngoái 100 nghìn', 'NAY KHOẢNG 105 NGHÌN')]),
      say=("Báo hay gọi là CPI, tức chỉ số giá tiêu dùng. Hiểu đơn giản: nhà nước theo dõi giá một giỏ hàng mà một gia đình bình thường hay mua, từ gạo, thịt, điện đến học phí, rồi so với cùng tháng năm ngoái. "
           "Tháng mười, giỏ hàng ấy đắt thêm hơn năm phần trăm. Giá cả cứ tăng dần như thế gọi là lạm phát, tức đồng tiền mua được ít đồ hơn trước. "
           "Với túi tiền anh chị, giỏ đồ năm ngoái hết một trăm nghìn, năm nay cần khoảng một trăm linh năm nghìn.")),
 dict(k='giay', cap=('KHÔNG CHỈ NHÀ THU', 'THỨ THIẾT YẾU VẪN TĂNG'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ THÁNG 10/2026 SO CÙNG KỲ · CỤC THỐNG KÊ', so='Thông cáo CPI tháng 10/2026', dau='TIN THẬT', dieu=[
        ('Nhà ở, điện, nước, gas', 'TĂNG 6,5%'), ('Tiền thuê nhà', 'TĂNG 4,88%'), ('Giáo dục (học phí)', 'TĂNG 2,74%'), ('Mức chung (CPI)', 'TĂNG 5,09%')]),
      say=("Đây không phải chuyện riêng nhà Thu. Tháng mười, nhóm nhà ở, điện, nước, gas cao hơn cùng kỳ sáu phẩy năm phần trăm, nhanh hơn mức chung. "
           "Giáo dục cũng tăng, vì một số trường tăng học phí năm học mới. Những khoản này tháng nào cũng phải trả, không hoãn được.")),
 # ---- Chương 2
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'SÁNG THỨ TƯ · QUÁN NƯỚC', ('"GIÁ XUỐNG, NGƯỜI CẦM', 'TIỀN MẶT MỚI CƯỜI"'),
    ("Sáng thứ Tư, Quang ra quán nước ngồi cùng ông Tư, hàng xóm đã nghỉ hưu. Nghe Quang than, ông nhấp ngụm trà rồi nói câu quen thuộc: "
     "giá xuống thì người cầm tiền mặt mới cười. Quang chưa hiểu ông định nói gì."), ch='Chương 2 – Tài sản rẻ đi, ai được lợi?'),
 dict(k='bars', anh=HCM, cap=('GIÁ RAO NHÀ ĐẤT', 'GIẢM KHOẢNG 15% TRONG 9 THÁNG'), cols=CC, moc=True,
      top='TRIỆU ĐỒNG MỖI M², GIÁ RAO BÌNH QUÂN CẢ NƯỚC · BATDONGSAN, THEO ZNEWS 15/10/2026',
      bars=[('Cuối năm 2025', 101, V_, '101 triệu'), ('Quý III/2026', 86, R_, '86 triệu')],
      say=("Nhà đất cũng rẻ đi thật. Theo Batdongsan, giá rao bán nhà đất bình quân cả nước cuối năm ngoái khoảng một trăm linh một triệu đồng một mét vuông. "
           "Quý ba còn tám mươi sáu triệu, giảm khoảng mười lăm phần trăm. Giá rao là giá người bán đưa ra, chưa chắc là giá mua bán thật.")),
 dict(k='noti', cap=('NHÀ ĐẦU NGÕ HẠ GIÁ', 'VẪN CHƯA AI HỎI'), cols=CR, moc=True, noti=dict(gio='10:15', ngay='Thứ Tư 2/12', items=[
        ('Tin tức', 'HoREA dẫn Bộ Xây dựng, theo CafeF · 18/10/2026', 'Quý III: 92.004 giao dịch nhà đất, giảm 8% so với quý II', V_),
        ('Zalo', 'Nhóm Tổ dân phố', 'Căn đầu ngõ treo biển hạ giá lần hai, vẫn chưa ai vào xem', R_)]),
      say=("Trên đường về, Quang đi ngang tấm biển hạ giá trước căn nhà đầu ngõ. Nhóm Zalo tổ dân phố bảo chủ nhà hạ giá lần hai mà vẫn chưa ai vào xem. "
           "Cả nước, quý ba có hơn chín mươi hai nghìn giao dịch nhà đất, ít hơn quý trước tám phần trăm.")),
 dict(k='call', cap=('"EM MUA CUỐI NĂM NGOÁI', 'GIỜ BÁN THÌ HỤT"'), cols=CR, moc=True, call=dict(ten='Bình (em họ)', phu='Đang gọi', mau=R_, loi=[
        'Em mua căn hộ cuối năm ngoái', 'Vay ngân hàng một nửa', 'Giờ rao bán thì hụt mấy trăm triệu']),
      say=("Chiều đó, Bình, em họ của Quang, cũng là nhân vật hư cấu, gọi điện. Cuối năm ngoái cậu vay ngân hàng một nửa để mua căn hộ, đúng lúc giá cao. "
           "Giờ cậu muốn bán cho nhẹ nợ, nhưng giá rao quanh đó đã thấp hơn lúc mua mấy trăm triệu. Cậu hỏi anh họ có quen ai đang muốn mua không.")),
 dict(k='giay', short=True, cap=('MUA 3 TỶ, TRÊN GIẤY', 'HỤT KHOẢNG 450 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='PHÉP TÍNH CỦA BÌNH (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định · lãi vay giả định 9% mỗi năm', dau='VÍ DỤ', dieu=[
        ('Mua căn hộ cuối năm 2025', '3 TỶ'), ('Vay ngân hàng', '1,5 TỶ'), ('Nếu giảm 15% như bình quân', 'CÒN KHOẢNG 2,55 TỶ'), ('Tiền lãi vẫn trả', 'HƠN 11 TRIỆU MỖI THÁNG')]),
      say=("Em giả định Bình mua căn hộ ba tỷ đồng, vay một tỷ rưỡi. Nếu căn hộ giảm giá đúng như mức bình quân cả nước thì sao? Trên giấy, Bình mất khoảng bốn trăm năm mươi triệu. Mà tiền lãi, với lãi suất em giả định chín phần trăm mỗi năm, vẫn hơn mười một triệu mỗi tháng, đều như cũ.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ TƯ · PHÒNG KHÁCH', ('"NHÀ MÌNH ĐÂU CÓ VAY', 'SAO VẪN THẤY NGHÈO?"'),
    ("Tối đó nghe chồng kể chuyện Bình, Thu hỏi: nhà mình không vay mua nhà, cũng chẳng có bao nhiêu vàng, sao vẫn thấy nghèo đi? "
     "Quang không trả lời được, lấy điện thoại ra tra số liệu thu nhập.")),
 # ---- Chương 3
 dict(k='bignum', ch='Chương 3 – Cú lật: thu nhập bình quân tăng gần 10%', anh=HN, cap=('THU NHẬP BÌNH QUÂN', 'CAO HƠN HẲN MỨC TĂNG GIÁ'), cols=CC, moc=True,
      value=9.9, fmt='{:,.1f}', unit='%', top='THU NHẬP BÌNH QUÂN LAO ĐỘNG QUÝ III/2026 SO CÙNG KỲ · CỤC THỐNG KÊ, THEO ĐẠI BIỂU NHÂN DÂN 8/10/2026',
      sub='9,2 triệu mỗi tháng, tăng gần 824 nghìn đồng', col=G_,
      say=("Con số làm Quang bất ngờ. Theo Cục Thống kê, quý ba năm nay, thu nhập bình quân của người lao động là chín triệu hai trăm nghìn đồng mỗi tháng, cao hơn cùng kỳ chín phẩy chín phần trăm. "
           "Tức là cao hơn hẳn mức tăng giá cả. Tính bình quân, người lao động đang khá lên.")),
 dict(k='chat', cap=('"CẢ NHÀ MÌNH', 'CHỈ TĂNG 3% THÔI"'), cols=CC, moc=True, chat=dict(ten='Anh Quang', tv='Đang hoạt động', gio='22:40', mau=X_, msgs=[
        ('Anh Quang', 'Báo nói thu nhập bình quân tăng gần 10%'),
        ('me', 'Thế nhà mình tăng bao nhiêu hả anh?'),
        ('Anh Quang', 'Cả nhà từ 20 triệu lên 20,6 triệu. Có 3% thôi')]),
      say=("Đêm đó Quang nhắn cho vợ ở phòng trong: báo nói thu nhập bình quân tăng gần mười phần trăm. Thu hỏi lại nhà mình tăng bao nhiêu. "
           "Em giả định thu nhập cả nhà Thu từ hai mươi triệu lên hai mươi triệu sáu trăm nghìn mỗi tháng, chỉ tăng ba phần trăm.")),
 dict(k='bars', anh=HCM, cap=('BÌNH QUÂN TĂNG 9,9%', 'NHÀ THU CHỈ TĂNG 3%'), cols=CR, moc=True,
      top='% TĂNG SO CÙNG KỲ · THU NHẬP QUÝ III, CPI THÁNG 10 · NHÀ THU LÀ VÍ DỤ GIẢ ĐỊNH',
      bars=[('Bình quân chung', 9.9, G_, '9,9%'), ('Giá cả (CPI)', 5.09, V_, '5,09%'), ('Thu nhập nhà Thu', 3, R_, '3%')],
      say=("Đặt cạnh nhau: bình quân cả nước tăng gần mười phần trăm, còn thu nhập nhà Thu chỉ tăng ba phần trăm, chậm hơn cả giá cả. "
           "Với túi tiền, chi tiêu nhà Thu tăng nhanh hơn thu nhập, mỗi tháng hụt thêm khoảng hai trăm nghìn so với năm ngoái. Con số bình quân đúng với cả nước, nhưng chưa chắc đúng với từng nhà.")),
 # ---- Chương 4
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'SÁNG THỨ NĂM · QUÁN NƯỚC', ('"CHUYỆN NÀY', 'NĂM 2023 ĐÃ CÓ RỒI"'),
    ("Sáng thứ Năm, Quang kể lại với ông Tư. Ông bảo năm hai nghìn không trăm hai mươi ba, đất xuống giá mạnh mà tiền học của cháu ông vẫn tăng."), ch='Chương 4 – Lần trước: năm 2023'),
 dict(k='giay', cap=('ĐẤT GIẢM 20 ĐẾN 30%', 'GIÁO DỤC VẪN TĂNG 7,44%'), cols=CC, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (NĂM 2023)', so='Batdongsan 8/1/2024 · Tuổi Trẻ 23/1/2024', dau='LẦN TRƯỚC', dieu=[
        ('Đất nền mua bán lại', 'GIẢM 20 ĐẾN 30%'), ('Giá cả bình quân (CPI)', 'TĂNG 3,25%'), ('Giáo dục', 'TĂNG 7,44%'), ('Nhà ở, vật liệu xây dựng', 'TĂNG 6,58%')]),
      say=("Ông Tư nói đúng. Năm ấy, theo số liệu Đất Xanh dẫn trên Batdongsan, đất nền mua bán lại giảm hai mươi đến ba mươi phần trăm. "
           "Cùng năm, theo Tuổi Trẻ, giá cả bình quân vẫn tăng hơn ba phẩy hai phần trăm, riêng giáo dục tăng hơn bảy phẩy bốn phần trăm vì học phí tăng.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: nhà đất giảm giá', V_), ('Giống: khoản thiết yếu vẫn tăng', V_), ('Khác: giá cả tăng nhanh hơn', R_), ('Khác: vàng lên đỉnh rồi rơi', R_)],
      say=("Hai điểm giống: nhà đất giảm giá, còn học phí, nhà ở vẫn tăng. "
           "Hai điểm khác. Một, giá cả lần này tăng nhanh hơn: bình quân mười tháng năm nay gần bốn phẩy sáu phần trăm, so với hơn ba phẩy hai phần trăm của cả năm hai nghìn không trăm hai mươi ba. "
           "Hai, năm ấy vàng vẫn tăng; năm nay vàng từng lên đỉnh rồi rơi gần ba mươi phần trăm từ đỉnh tháng một.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ NĂM · VĂN PHÒNG', ('"NHÀ EM SAI Ở ĐÂU', 'MÀ VẪN THẤY HỤT?"'),
    ("Chiều thứ Năm, Quang ghé văn phòng em, mang theo cuốn sổ của vợ. Anh hỏi: nhà em không vay, không mua đi bán lại, sao vẫn thấy hụt? "
     "Em bảo anh cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG GẠCH CHÂN', ('CHI TIẾT 1: ĂN BÊN NGOÀI', 'TĂNG GẦN 7%, CAO HƠN MỨC CHUNG'),
    ("Chi tiết một, dòng chị Thu gạch chân hai lần là ăn sáng, cơm trưa bên ngoài, tăng mười phần trăm. Cả nước, ăn uống ngoài gia đình tháng mười cũng cao hơn cùng kỳ gần bảy phần trăm. "
     "Giỏ hàng của từng nhà khác giỏ hàng bình quân. Thứ nhà Thu mua mỗi ngày tăng nhanh hơn, nên chị thấy đắt hơn con số trên báo."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 2 · TẤM BIỂN HẠ GIÁ', ('CHI TIẾT 2: NHÀ HẠ GIÁ', 'CHỈ LỢI CHO NGƯỜI SẮP MUA'),
    ("Chi tiết hai, tấm biển hạ giá đầu ngõ. Nhà hạ giá chỉ là tin vui với người đang định mua và có sẵn tiền. "
     "Nhà anh không định mua, nên tấm biển ấy không bớt cho anh đồng tiền chợ nào. Còn với người vay mua lúc giá cao như Bình, đó là tin buồn.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · CÂU CỦA ÔNG TƯ', ('CHI TIẾT 3: GIÀU NGHÈO', 'ĐO BẰNG TIỀN VÀO, TIỀN RA'),
    ("Chi tiết ba, câu ông Tư: giá xuống thì người cầm tiền mặt mới cười. Ông có tiền tiết kiệm, tài sản rẻ đi thì ông có lợi. "
     "Nhà anh ít tiền mặt, nên thứ quyết định dư hay hụt là thu nhập có tăng kịp chi tiêu hay không, chứ không phải giá vàng, giá nhà."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'SO THU VỚI CHI NHÀ MÌNH'), cols=CC, moc=True,
      items=[('Giỏ hàng nhà mình khác bình quân', V_), ('Nhà hạ chỉ lợi người sắp mua', V_), ('Đếm tiền vào, tiền ra mỗi tháng', V_)],
      say=("Ghép lại, câu hỏi đúng không phải là vàng, nhà đắt hay rẻ, mà là thu nhập nhà mình có tăng kịp chi tiêu nhà mình hay không.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà Thu', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ THU'), cols=CC, moc=True,
      cards=[('200 NGHÌN', 'Bớt dòng tăng nhanh nhất', 'Ăn ngoài, gas, điện'), ('3% VÀ 6,4%', 'Thêm cột thu nhập vào sổ', 'So đúng 12 tháng'), ('6 THÁNG', 'Giữ quỹ dự phòng', 'Trước khi tính tài sản')],
      say=("Nhà Thu có ba con đường. Một, tìm dòng tăng nhanh nhất trong sổ rồi bớt ở đó trước. "
           "Hai, thêm cột thu nhập cạnh cột chi, so đúng mười hai tháng. "
           "Ba, giữ một khoản dự phòng đủ sáu tháng chi tiêu, trước khi nghĩ đến chuyện vàng hay nhà đang rẻ.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'TỐI THỨ NĂM · PHÒNG KHÁCH', ('MANG CƠM ĐI LÀM', 'BỚT 200 NGHÌN MỖI THÁNG'),
    ("Tối đó, hai vợ chồng bàn: Quang sẽ mang cơm đi làm ba ngày một tuần, ước bớt khoảng hai trăm nghìn mỗi tháng, vừa bằng phần hụt. "
     "Thu kẻ thêm cột thu nhập vào sổ, ngay cạnh cột chi.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'THU CÓ TĂNG KỊP CHI?'), cols=CC, moc=True,
      items=[('A. Thu nhập tăng nhanh hơn chi', G_), ('B. Hai bên chênh dưới 2 điểm %', V_), ('C. Chi tiêu tăng nhanh hơn thu', R_)],
      say=("Phép thử cho nhà mình. Anh chị lấy thu nhập và chi tiêu tháng vừa rồi, so với cùng tháng năm ngoái, xem mỗi bên tăng bao nhiêu phần trăm. "
           "A, thu nhập tăng nhanh hơn chi tiêu từ hai điểm phần trăm trở lên, ví dụ thu nhập tăng bảy phần trăm, chi tiêu tăng năm phần trăm. Nhà mình đang dư ra. B, hai bên chênh nhau dưới hai điểm, đang giữ được. "
           "C, chi tiêu tăng nhanh hơn thu nhập từ hai điểm trở lên, như nhà Thu: thu tăng ba, chi tăng hơn sáu, chênh hơn ba điểm. Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo nhà mình.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'MỖI THÁNG'), cols=CC, moc=True,
      items=[('Giá tiêu dùng tháng 11, 12', V_), ('Giá gas, điện, học phí', V_), ('Cột thu nhập trong sổ nhà mình', V_)],
      say=("Ba điều nên theo dõi. Một, chỉ số giá tiêu dùng tháng mười một và mười hai. "
           "Hai, giá gas, điện và học phí. Ba, cột thu nhập trong chính cuốn sổ nhà mình.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('NHÀ KHÔNG CẦM TIỀN MẶT', 'THÌ ĐẾM THU, ĐẾM CHI'),
    ("Sáng thứ Bảy, ông Tư lại nói câu cũ: giá xuống thì người cầm tiền mặt mới cười. Lần này Quang cười đáp: "
     "nhà cháu không cầm nhiều tiền mặt, nên cháu đếm tiền vào, tiền ra trước đã, ông ạ."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('GIÁ CẢ, THU NHẬP', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Giá cả, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Chỉ số giá và tin vĩ mô cập nhật mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Muốn so thu với chi của nhà mình, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'THU CÓ TĂNG KỊP CHI?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: mười hai tháng qua, nhà anh chị ở mức A, thu nhập tăng nhanh hơn chi tiêu, B, hai bên chênh dưới hai điểm, hay C, chi tiêu tăng nhanh hơn?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Vàng Rơi Gần 30% Từ Đỉnh, Giá Vẫn Tăng 5%: Sao Nhà Mình Hụt?'
MT = ("Vàng miếng rơi gần 30% từ đỉnh tháng 1/2026, giá rao nhà đất giảm khoảng 15%, vậy mà giá tiêu dùng tháng 10 vẫn cao hơn cùng kỳ 5,09%. Chị Thu ghi sổ chi tiêu 10 năm, so tháng vừa rồi với năm ngoái thì thấy mỗi tháng chi thêm 800 nghìn. "
      "Tài sản rẻ đi thì ai lợi, ai thiệt? Vì sao thu nhập bình quân tăng 9,9% mà nhiều nhà vẫn thấy hụt? Ba chi tiết, một lần trước (năm 2023) và một phép thử 5 phút. "
      "Thu, Quang, ông Tư, Bình là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• Cục Thống kê, theo Nhân Dân 3/11/2026 (\"10 tháng năm 2026, CPI tăng 4,57% so với cùng kỳ\") và thông cáo CPI tháng 10/2026 trên nso.gov.vn: CPI tháng 10/2026 tăng 5,09% so cùng kỳ, bình quân 10 tháng tăng 4,57%; nhóm nhà ở, điện nước, chất đốt và VLXD tăng 6,50% so cùng kỳ (giá gas tăng 10,35% từ 1/10/2026); giá thuê nhà tăng 4,88% so cùng kỳ (tháng 10 giảm 0,22% so tháng trước); ăn uống ngoài gia đình tăng 6,91% so cùng kỳ; giáo dục tăng 2,74% so cùng kỳ (một số trường đại học, trung học dân lập, mầm non tư thục tăng học phí năm học 2026-2027)\n"
      "• Lao Động (đăng lại trên Stockbiz 7/7/2026) và Pháp Luật (Doanh nhân) 18/6/2026 dẫn WiGroup: đỉnh vàng SJC ngày 29/1/2026 khoảng 190,8 triệu đồng/lượng (giá bán); Người Quan Sát 1/12/2026: vàng miếng SJC bán ra 134,9 triệu đồng/lượng sáng 1/12/2026. Em tự tính: (190,8 - 134,9)/190,8 = 29,3%, làm tròn \"gần 30%\"\n"
      "• Znews 15/10/2026: theo Batdongsan, giá rao bán nhà đất bình quân cả nước 101 triệu/m² cuối 2025, 86 triệu/m² quý III/2026 (giảm khoảng 15%)\n"
      "• CafeF 18/10/2026: HoREA dẫn Bộ Xây dựng – quý III/2026 có 92.004 giao dịch bất động sản thành công, bằng 92% quý II\n"
      "• Đại biểu Nhân dân 8/10/2026: thu nhập bình quân lao động quý III/2026 là 9,2 triệu đồng/tháng, tăng gần 824 nghìn đồng, tức 9,9% so cùng kỳ\n"
      "• Lần trước – Batdongsan 8/1/2024 (dẫn Đất Xanh): năm 2023 giá đất nền thứ cấp (mua bán lại) giảm 20–30%; Tuổi Trẻ 23/1/2024: CPI bình quân 2023 tăng 3,25%, giáo dục tăng 7,44%, nhà ở và VLXD tăng 6,58%; SGGP 29/12/2023: chỉ số giá vàng bình quân 2023 tăng 4,16%\n"
      "• Ví dụ giả định, em tự tính: sổ nhà Thu chi 12,5 triệu (11/2025) lên 13,3 triệu (11/2026) = +6,4% (chợ 5 lên 5,2; ăn ngoài 3 lên 3,3 = +10%; học phí 3 lên 3,2; điện gas nước 1,5 lên 1,6); thu nhập cả nhà 20 lên 20,6 triệu = +3%; chi thêm 800 nghìn, thu thêm 600 nghìn, hụt thêm khoảng 200 nghìn mỗi tháng. Nhà Bình: mua 3 tỷ cuối 2025, vay 1,5 tỷ, lãi giả định 9%/năm = khoảng 11,25 triệu mỗi tháng; nếu giảm 15% như bình quân giá rao thì còn 2,55 tỷ, trên giấy hụt 450 triệu. Mốc A/B/C (chênh 2 điểm %) là mốc tự đặt để soi.\n\n"
      "Giá cả, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn so thu với chi của nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-06', gio_goi_y='20:00', gio='20:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 6/12 đã đủ thì chuyển 7/12 20:00 hoặc kho dự phòng; nếu CPI tháng 11/2026 đã công bố trước giờ đăng thì vẫn đúng vì lời nói rõ "tháng 10"',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['lạm phát', 'CPI tháng 10 2026', 'giá cả tăng', 'giá vàng giảm', 'giá nhà đất giảm', 'thu nhập bình quân 2026', 'chi tiêu gia đình', 'sổ chi tiêu', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['TÀI SẢN RẺ ĐI', 'VÍ VẪN MỎNG?'], badge='CPI THÁNG 10 TĂNG 5%', bia_anh=HCM,
    bia_hook_b=['NHÀ HẠ 15%', 'CHỢ VẪN TĂNG'], badge_b='AI LỢI, AI THIỆT?',
    bia_hook_c=['VẪN THẤY', 'HỤT TIỀN?'], badge_c='PHÉP THỬ 12 THÁNG',
    reel_hook='VÀNG GIẢM GẦN 30%|SAO TIỀN CHỢ VẪN TĂNG???',
    fb_post=("Vàng miếng rơi gần 30% từ đỉnh, giá rao nhà đất giảm khoảng 15%, nhưng giá tiêu dùng tháng 10/2026 vẫn cao hơn cùng kỳ 5,09% (Cục Thống kê).\n"
             "👉 Ăn uống ngoài gia đình tăng 6,91%, nhà ở, điện nước, gas tăng 6,5%\n👉 Thu nhập bình quân quý III tăng 9,9%, nhưng nhà anh chị thì sao?\n"
             "Thu nhập nhà mình có tăng kịp chi tiêu không?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: VÀNG GIẢM, GIÁ CẢ VẪN TĂNG (NV1 4/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
