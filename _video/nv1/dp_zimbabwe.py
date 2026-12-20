# -*- coding: utf-8 -*-
# KHO DỰ PHÒNG 21/12/2026 – VIDEO DÀI kênh chính "Bài học tiền bạc": ZIMBABWE 2008–2009, TỜ 100 NGHÌN TỶ VÀ TIỀN MẶT CẤT KÉT (KEY DP2112ZW, lô 20261221_dp01, không hẹn giờ)
# Nguồn (đã mở trang gốc 20/12/2026; KIỂM NĂM từng bài):
#  LẦN TRƯỚC – Zimbabwe:
#  - Irish Times 9/10/2008 ("Zimbabwean inflation hits 231 million per cent"): Cục Thống kê Trung ương (CSO) công bố lạm phát năm tháng 7/2008 = 231 triệu %;
#    tháng 6/2008 = 11,2 triệu %; giá tăng trong tháng: 839,3% (6/2008), 2.600,2% (7/2008); ổ bánh mì Z$500 khi đồng tiền đổi mệnh giá 1/8/2008, nay (10/2008) ít nhất Z$7.000.
#  - Cato Institute 20/8/2013 (Steve H. Hanke, thư gửi FT.com "Inflation inferno roared away until mid-November 2008"): đỉnh 14/11/2008, lạm phát năm 89,7 sextillion %
#    ("roughly 9 followed by 22 zeros"); giá tăng gấp đôi mỗi 24,7 giờ; cao gấp khoảng 30 triệu lần số chính thức cuối cùng 231 triệu % (7/2008), sau đó Zimbabwe ngừng công bố.
#  - Cato Institute 3/6/2016 (Hanke, "Zimbabwe's hyperinflation: the correct number is 89 sextillion percent"): đỉnh tháng 11/2008 = 89,7 sextillion %, cao thứ hai lịch sử.
#  - Johns Hopkins Magazine 27/8/2009: Hanke (GS Đại học Johns Hopkins) ước tính bằng ngang giá sức mua vì Zimbabwe ngừng công bố số liệu năm 2008.
#  - RNZ 17/1/2009 ("Zimbabwe set to issue 100 trillion dollar note"): ngân hàng trung ương phát hành tờ 100 nghìn tỷ đô Zimbabwe, khoảng 33 USD ở chợ đen;
#    thêm tờ 10, 20, 50 nghìn tỷ; giá tăng gấp đôi mỗi ngày; dân xếp hàng nhiều giờ để rút số tiền vừa đủ mua một ổ bánh mì.
#  - RNZ 30/1/2009 ("Foreign currency now allowed in Zimbabwe"): quyền Bộ trưởng Tài chính trình ngân sách, cho dân dùng ngoại tệ (rand Nam Phi, đô la Mỹ, pula Botswana,
#    euro, bảng Anh...) cùng đồng đô Zimbabwe; lạm phát chính thức 231 triệu %; năm trước ngân hàng trung ương bỏ 10 số 0.
#  NAY – Việt Nam:
#  - Cục Thống kê, Thông cáo báo chí giá 2025 (Hà Nội, 05/01/2026; nso.gov.vn): CPI bình quân 2025 tăng 3,31% so 2024; lạm phát cơ bản bình quân tăng 3,21%;
#    CPI 12/2025 so 12/2024 tăng 3,48%.
# Em tự tính: 7.000/500 = 14 lần; 500 triệu / 1,0331 = 483,98 => sức mua khoảng 484 triệu, mất khoảng 16 triệu sau 1 năm (giả định giá tăng đúng 3,31%);
#   thời gian giá gấp đôi nếu giữ 3,31% mỗi năm: ln2 / ln1,0331 = 21,3 => khoảng 21 năm (phép tính, không phải dự báo);
#   lãi sổ giả định 5% trừ 3,31% => khoảng 1,7 điểm % (gần đúng).
# Ông Lực "Két Sắt" (52, chủ cửa hàng vật liệu ở Thủ Đức), vợ bà Hạnh, con Khoa "Máy Tính" (20), em trai chú Phong "Châu Phi", ông bảo vệ ở công trường là nhân vật trong truyện;
#   sổ 500 triệu, két 80 ký, sổ còn 4 tháng đến hạn, lãi 5% là giả định. Mốc truyện không gắn ngày cụ thể (tối thứ Bảy → tối thứ Hai).
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261221_dp01'
KEY = 'DP2112ZW'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HARARE = 'ov:Harare city skyline||Harare city'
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

LUC = 'hung'; HANH = 'thuyto'; KHOA = 'quang'; PHONG = 'cuong'
S = [
 dict(k='noti', ch='Mở đầu', cap=('NỬA TỶ TIỀN MẶT', 'SẮP NẰM TRONG KÉT SẮT'), cols=CR, noti=dict(gio='20:40', ngay='Tối thứ Bảy', items=[
        ('Đơn hàng', 'Cửa hàng két sắt', 'Két chống cháy 80 kg – giao sáng Chủ Nhật', V_),
        ('Lịch', 'Nhắc việc', 'Thứ Hai: ra ngân hàng rút hết sổ 500 triệu', R_)]),
      say=("Nếu anh chị cất năm trăm triệu tiền mặt trong két sắt ở nhà suốt mười năm, lúc mở ra, số tiền ấy còn mua được bao nhiêu? "
           "Tối thứ Bảy ở Thủ Đức, ông Lực, năm mươi hai tuổi, chủ cửa hàng vật liệu xây dựng, đặt mua một chiếc két sắt chống cháy. "
           "Ông hẹn sáng thứ Hai ra ngân hàng rút hết sổ tiết kiệm.")),
 D3('cf', (LUC, 'noi', 'smile'), (PHONG, 'noi', 'smile'), 'SÁNG CHỦ NHẬT · QUÁN CÀ PHÊ VỈA HÈ', ('"ANH LỰC KÉT SẮT ƠI,', 'CẦM THỬ TỜ NÀY XEM"'),
    ("Sáng Chủ Nhật, ở quán cà phê vỉa hè đầu hẻm, ông Lực khoe với em trai chuyện cái két. "
     "Chú Phong, người từng đi làm công trình ở miền nam châu Phi, móc ví lấy ra một tờ tiền nhàu. "
     "Chú gọi: anh Lực Két Sắt ơi, cầm thử tờ này xem, cả đời anh chưa cầm tờ nào to thế đâu.")),
 dict(k='bignum', short=True, anh=HARARE, cap=('MỘT TỜ: 100 NGHÌN TỶ', 'CHỢ ĐEN: KHOẢNG 33 ĐÔ MỸ'), cols=CR,
      value=100, fmt='{:.0f}', unit=' NGHÌN TỶ', top='MỆNH GIÁ MỘT TỜ ĐÔ LA ZIMBABWE · THÁNG 1/2009 · LẦN TRƯỚC',
      sub='RNZ 17/1/2009: tờ 100 nghìn tỷ đô Zimbabwe, khoảng 33 đô Mỹ ở chợ đen', col=R_,
      say=("Và đây là thứ đắt nhất câu chuyện. Trên tờ tiền in con số một trăm nghìn tỷ đô la Zimbabwe. "
           "Tháng Một năm hai nghìn không trăm lẻ chín, lúc mới phát hành, theo đài RNZ, cả tờ ấy chỉ đổi được khoảng ba mươi ba đô la Mỹ ở chợ đen. "
           "Vậy tiền mặt nằm im trong két của ông Lực có sao không?")),
 dict(k='checklist', anh=HCM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tờ 100 nghìn tỷ của chú Phong', V_), ('2. Ổ bánh mì 500 thành 7.000', V_), ('3. Chiếc két sắt 80 ký', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, tờ một trăm nghìn tỷ trong ví chú Phong. "
           "Hai, một ổ bánh mì giá năm trăm đô Zimbabwe, hai tháng sau thành bảy nghìn. Ba, chiếc két sắt tám mươi ký ông Lực vừa đặt mua.")),
 # ---- Chương 1
 D3('cf', (PHONG, 'noi', 'worried'), (LUC, 'noi', 'worried'), 'SÁNG CHỦ NHẬT · QUÁN CÀ PHÊ VỈA HÈ', ('"LƯƠNG NHẬN BUỔI SÁNG,', 'CHIỀU ĐÃ MUA ĐƯỢC ÍT HƠN"'),
    ("Chú Phong bắt đầu kể chuyện năm ấy. Năm hai nghìn không trăm lẻ tám, công trường của chú có một ông bảo vệ già người địa phương. "
     "Ông nhận lương buổi sáng là chạy ngay ra chợ, vì chiều về giá đã khác. "
     "Ông Lực hỏi: lương cả tháng mà tiêu hết trong một buổi sáng à? Chú Phong gật đầu, bảo chậm một buổi là thiệt."), ch='Chương 1 – Zimbabwe, năm 2008'),
 dict(k='giay', cap=('THÁNG 7/2008: LẠM PHÁT', '231 TRIỆU PHẦN TRĂM'), cols=CR, moc=True, giay=dict(
        tieu_de='ZIMBABWE, SỐ CHÍNH THỨC CUỐI CÙNG', so='Cục Thống kê Trung ương Zimbabwe, theo Irish Times 9/10/2008 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Lạm phát năm, tháng 6/2008', '11,2 TRIỆU %'), ('Lạm phát năm, tháng 7/2008', '231 TRIỆU %'), ('Giá tăng riêng trong tháng 7', '2.600,2%')]),
      say=("Con số chính thức cuối cùng do Cục Thống kê Trung ương Zimbabwe công bố đầu tháng Mười năm hai nghìn không trăm lẻ tám. "
           "Lạm phát tháng Bảy so với cùng kỳ năm trước là hai trăm ba mươi mốt triệu phần trăm. Riêng trong tháng Bảy, giá tăng hơn hai nghìn sáu trăm phần trăm.")),
 dict(k='bars', anh=HARARE, cap=('Ổ BÁNH MÌ 500 ĐÔ Z', 'HAI THÁNG SAU: ÍT NHẤT 7.000'), cols=CR, moc=True,
      top='GIÁ MỘT Ổ BÁNH MÌ · ĐÔ LA ZIMBABWE SAU KHI BỎ 10 SỐ 0 · IRISH TIMES 9/10/2008 · LẦN TRƯỚC',
      bars=[('Ngày 1/8/2008', 500, V_, '500 đô Z'), ('Tháng 10/2008', 7000, R_, 'ít nhất 7.000 đô Z')],
      say=("Ngày mùng một tháng Tám năm ấy, Zimbabwe bỏ bớt mười số không trên đồng tiền. Một ổ bánh mì khi đó giá năm trăm đô Zimbabwe. "
           "Đến tháng Mười, theo báo Irish Times, ổ bánh mì ấy bán ít nhất bảy nghìn. "
           "Điều này nghĩa là gì với túi tiền anh chị? Chỉ khoảng hai tháng, cùng một ổ bánh mì, giá đã gấp mười bốn lần.")),
 dict(k='giay', cap=('GIÁ TĂNG GẤP ĐÔI', 'SAU KHOẢNG MỘT NGÀY'), cols=CR, moc=True, giay=dict(
        tieu_de='ĐỈNH LẠM PHÁT ZIMBABWE, 14/11/2008', so='Ước tính của GS Steve Hanke, Cato Institute 20/8/2013 và 3/6/2016 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Lạm phát năm, ước tính', '89,7 NGHÌN TỶ TỶ %'), ('Viết ra thành số', 'SỐ 9 VÀ 22 SỐ 0'), ('Giá tăng gấp đôi sau', '24,7 GIỜ')]),
      say=("Sau tháng Bảy, Zimbabwe ngừng công bố lạm phát. Giáo sư Steve Hanke ở Đại học Johns Hopkins tự ước tính: đỉnh điểm rơi vào ngày mười bốn tháng Mười Một năm hai nghìn không trăm lẻ tám. "
           "Lạm phát năm khi ấy là một con số bắt đầu bằng số chín, theo sau khoảng hai mươi hai số không. "
           "Giá cả tăng gấp đôi sau mỗi hai mươi bốn phẩy bảy giờ, cao gấp khoảng ba mươi triệu lần số chính thức cuối cùng.")),
 D3('cf', (LUC, 'noi', 'smile'), (PHONG, 'noi', 'worried'), 'SÁNG CHỦ NHẬT · QUÁN CÀ PHÊ VỈA HÈ', ('"CHÂU PHI XA LẮC,', 'NHÀ MÌNH KHÁC CHỨ CHÚ"'),
    ("Ông Lực cười: chuyện châu Phi xa lắc, nhà mình khác chứ chú. Chú Phong thì không cười chút nào. "
     "Chú kể, ông bảo vệ ấy gửi tiết kiệm cả đời ở ngân hàng. Cuối năm ấy, sổ vẫn ghi đủ số, nhưng rút hết ra không đủ tiền đi xe buýt về quê.")),
 D3('cf', (KHOA, 'noi', 'worried'), (LUC, 'noi', 'smile'), 'SÁNG CHỦ NHẬT · QUÁN CÀ PHÊ VỈA HÈ', ('"BỐ ƠI, TIỀN NẰM IM', 'VẪN MẤT ĐƯỢC ĐẤY"'),
    ("Khoa, hai mươi tuổi, sinh viên năm hai, cái gì cũng bấm máy tính nên cả nhà gọi là Khoa Máy Tính, vừa tới quán. "
     "Nghe xong, Khoa bảo: bố ơi, tiền nằm im vẫn mất được đấy. "
     "Ông Lực xua tay: tiền trong két, mười năm nữa mở ra vẫn đủ từng tờ, mất đi đâu được mà lo.")),
 D3('pk', (LUC, 'noi', 'smile'), (HANH, 'noi', 'worried'), 'TỐI CHỦ NHẬT · NHÀ ÔNG LỰC', ('"HỒI ẤY TỜ NÀY', 'MUA ĐƯỢC GÌ, HẢ ANH?"'),
    ("Tối Chủ Nhật, ông Lực đặt tờ một trăm nghìn tỷ lên bàn ăn, nửa đùa nửa thật: nhà mình có tờ tiền to nhất rồi nhé. "
     "Bà Hạnh, vợ ông, lật mặt sau tờ tiền, hỏi: thế hồi ấy tờ này mua được gì, hả anh?")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Năm 2009: đồng tiền bị gạt sang bên', cap=('CÙNG ĐỢT: TỜ 10, 20', 'VÀ 50 NGHÌN TỶ'), cols=CR, moc=True, giay=dict(
        tieu_de='ZIMBABWE, GIỮA THÁNG 1/2009', so='RNZ 17/1/2009 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Tờ tiền mới phát hành', '100 NGHÌN TỶ ĐÔ Z'), ('Đổi ở chợ đen', 'KHOẢNG 33 ĐÔ MỸ'), ('Cùng đợt có thêm tờ', '10, 20, 50 NGHÌN TỶ')]),
      say=("Giữa tháng Một năm hai nghìn không trăm lẻ chín, ngân hàng trung ương Zimbabwe phát hành tờ một trăm nghìn tỷ, cùng các tờ mười, hai mươi và năm mươi nghìn tỷ. "
           "Theo đài RNZ, người dân vẫn xếp hàng nhiều giờ để rút tiền, mà số rút được chỉ vừa đủ mua một ổ bánh mì.")),
 dict(k='giay', cap=('CUỐI THÁNG 1/2009:', 'DÂN ĐƯỢC DÙNG NGOẠI TỆ'), cols=CR, moc=True, giay=dict(
        tieu_de='ZIMBABWE, CUỐI THÁNG 1/2009', so='RNZ 30/1/2009 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Được dùng trong mua bán', 'ĐÔ MỸ, RAND, PULA, EURO, BẢNG'), ('Năm trước đó', 'BỎ 10 SỐ 0'), ('Lạm phát chính thức', 'VẪN GHI 231 TRIỆU %')]),
      say=("Chỉ hai tuần sau, khi trình ngân sách trước quốc hội, quyền Bộ trưởng Tài chính Zimbabwe cho phép dân dùng ngoại tệ trong mua bán. "
           "Đó là đô la Mỹ, đồng rand Nam Phi, đồng pula Botswana, euro và bảng Anh. "
           "Tờ một trăm nghìn tỷ khi ấy mới ra đời chưa đầy một tháng.")),
 D3('nh', (LUC, 'noi', 'worried'), (HANH, 'noi', 'worried'), 'SÁNG THỨ HAI · QUẦY GIAO DỊCH', ('"SỔ CÒN 4 THÁNG', 'MỚI ĐẾN HẠN ANH Ạ"'),
    ("Sáng thứ Hai, ông Lực vẫn ra ngân hàng, bà Hạnh đi cùng. Cô nhân viên nhắc: sổ còn bốn tháng nữa mới đến hạn, rút bây giờ thì chỉ hưởng lãi không kỳ hạn, loại lãi rất thấp. "
     "Ông Lực nói: không sao em ạ, tiền về két là yên tâm nhất."), nv=True),
 D3('nh', (HANH, 'noi', 'worried'), (LUC, 'noi', 'worried'), 'SÁNG THỨ HAI · SẢNH NGÂN HÀNG', ('"ANH ĐỊNH CẤT NỬA TỶ', 'TRONG NHÀ BAO LÂU?"'),
    ("Ngồi chờ ở sảnh, bà Hạnh hỏi khẽ: anh định cất nửa tỷ trong nhà bao lâu? Ông Lực bảo: mười năm cũng được, có ai lấy đâu mà sợ. "
     "Đúng lúc ấy, Khoa gọi: bố khoan ký đã, con hẹn được anh Huy rồi, con muốn bố nghe ghép ba chi tiết.")),
 dict(k='call', cap=('"TIỀN NẰM IM', 'THÌ MẤT ĐI ĐÂU HẢ ANH?"'), cols=CC, moc=True, call=dict(ten='Khoa', phu='Đang gọi', mau=G_, loi=[
        'Bố em sắp rút nửa tỷ cất két sắt', 'Bố bảo tiền nằm im thì mất đi đâu', 'Chiều nay bố con em qua được không anh']),
      say=("Khoa gọi cho em: bố em sắp rút nửa tỷ cất két, bố bảo tiền nằm im thì mất đi đâu được. "
           "Em hẹn hai bố con ba giờ chiều.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (LUC, 'noi', 'worried'), 'CHIỀU THỨ HAI · VĂN PHÒNG', ('BA CHI TIẾT', 'GHÉP THEO ĐÚNG THỨ TỰ'),
    ("Chiều thứ Hai, hai bố con đến văn phòng em. Ông Lực hỏi thẳng: tiền nằm im trong két, không ai đụng tới, thì sao mất được? "
     "Em xin ông ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (LUC, 'noi', 'worried'), 'CHI TIẾT 1 · TỜ 100 NGHÌN TỶ', ('CHI TIẾT 1: CON SỐ IN', 'TRÊN TỜ TIỀN KHÔNG ĐỔI'),
    ("Chi tiết một, tờ một trăm nghìn tỷ. Con số in trên tờ tiền không bao giờ đổi. "
     "Cái thay đổi là lượng hàng nó mua được, người ta gọi là sức mua. "
     "Ở Zimbabwe, sức mua ấy rơi nhanh đến mức tờ tiền mệnh giá lớn nhất chỉ đổi được khoảng ba mươi ba đô."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), (KHOA, 'noi', 'worried'), 'CHI TIẾT 2 · Ổ BÁNH MÌ', ('CHI TIẾT 2: SỐ CHÍNH THỨC', 'DỪNG Ở THÁNG 7/2008'),
    ("Chi tiết hai là ổ bánh mì năm trăm đô. Trong khoảng hai tháng, giá nhảy lên ít nhất bảy nghìn, mà đó là lúc vẫn còn số chính thức. "
     "Sau tháng Bảy, Zimbabwe ngừng công bố lạm phát. Khi giá cả không còn ai đo, người giữ tiền mặt là người thiệt trước tiên.")),
 dict(k='giay', cap=('VIỆT NAM 2025: CPI', 'BÌNH QUÂN TĂNG 3,31%'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ TIÊU DÙNG VIỆT NAM NĂM 2025', so='Cục Thống kê, thông cáo báo chí ngày 5/1/2026', dau='TIN THẬT', dieu=[
        ('CPI bình quân năm 2025', 'TĂNG 3,31%'), ('Lạm phát cơ bản bình quân', 'TĂNG 3,21%'), ('CPI tháng 12/2025 so 12/2024', 'TĂNG 3,48%')]),
      say=("Còn ở mình, theo Cục Thống kê, giá tiêu dùng bình quân năm hai nghìn không trăm hai mươi lăm tăng khoảng ba phẩy ba phần trăm so với năm trước. "
           "Lạm phát cơ bản, tức đã bỏ bớt các mặt hàng lên xuống thất thường như lương thực, năng lượng, tăng khoảng ba phẩy hai phần trăm. "
           "Điều này nghĩa là gì với túi tiền anh chị? Mức tăng ấy rất xa Zimbabwe, nhưng không phải bằng không.")),
 D3('vp', ('huy', 'chitay', 'smile'), (LUC, 'noi', 'worried'), 'CHI TIẾT 3 · CHIẾC KÉT SẮT', ('CHI TIẾT 3: KÉT GIỮ ĐỦ TỜ,', 'KHÔNG GIỮ ĐƯỢC SỨC MUA'),
    ("Chi tiết ba là chiếc két sắt tám mươi ký. Nó giữ từng tờ tiền khỏi cháy, khỏi trộm, nhưng không giữ được sức mua. "
     "Em tự tính, giả định giá cả tăng đúng như bình quân năm hai nghìn không trăm hai mươi lăm. "
     "Năm trăm triệu cất một năm chỉ còn mua được lượng hàng bằng khoảng bốn trăm tám mươi tư triệu hôm nay."), nguoc=True),
 dict(k='bars', anh=HCM, cap=('MẤT KHOẢNG 16 TRIỆU', 'MÀ KHÔNG THẤY TỜ NÀO BAY'), cols=CR, moc=True,
      top='SỨC MUA CỦA 500 TRIỆU TIỀN MẶT · GIẢ ĐỊNH GIÁ TĂNG 3,31% MỖI NĂM · EM TỰ TÍNH',
      bars=[('Hôm cất vào két', 500, V_, '500 triệu'), ('Sau một năm', 484, R_, 'khoảng 484 triệu')],
      say=("Tức là sau một năm, khoảng mười sáu triệu sức mua lặng lẽ biến mất, trong khi đếm lại vẫn đủ từng tờ. "
           "Nếu giả định mức ấy giữ nguyên, em tự tính, khoảng hai mươi mốt năm thì giá cả gấp đôi. Đây là phép tính, không phải dự báo. "
           "Ở Zimbabwe lúc đỉnh điểm, chuyện gấp đôi ấy chỉ mất hai mươi bốn phẩy bảy giờ.")),
 D3('vp', ('huy', 'chitay', 'smile'), (LUC, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA ÔNG LỰC', ('VIỆT NAM KHÔNG PHẢI ZIMBABWE', 'NHƯNG TIỀN NẰM IM VẪN MÒN'),
    ("Em trả lời thẳng câu của ông Lực. Việt Nam không phải Zimbabwe, và em không đoán tương lai. "
     "Nhưng tiền nằm im thì vẫn mòn, chỉ là mòn chậm, chậm đến mức không ai nhìn thấy. "
     "Zimbabwe chỉ là bản tua nhanh của đúng chuyện ấy.")),
 # ---- Chương 4
 dict(k='checklist', ch='Chương 4 – Bài học cho tiền nhà mình', anh=HCM, cap=('4 BÀI HỌC TỪ TỜ', '100 NGHÌN TỶ'), cols=CC, moc=True,
      items=[('Tiền mặt để tiêu, không để cất', V_), ('So lãi nhận được với giá cả', V_), ('Không dồn hết vào một chỗ', V_), ('Theo dõi số CPI mỗi tháng', V_)],
      say=("Có bốn bài học em rút ra từ tờ tiền ấy. Một, tiền mặt là để tiêu và dự phòng vài tháng, không phải để cất cả chục năm. "
           "Hai, đặt tiền ở đâu thì so mức lãi nhận được với mức tăng giá. Ba, không dồn hết vào một chỗ, kể cả một cái két. "
           "Bốn, theo dõi số giá tiêu dùng Cục Thống kê công bố mỗi tháng. Nơi nào ngừng công bố con số, nơi đó càng phải cảnh giác.")),
 dict(k='giay', cap=('LÃI THỰC = LÃI SỔ', 'TRỪ MỨC TĂNG GIÁ'), cols=CC, moc=True, giay=dict(
        tieu_de='LÃI THỰC LÀ GÌ (VÍ DỤ GIẢ ĐỊNH)', so='CPI 2025: Cục Thống kê 5/1/2026 · Lãi 5% là giả định', dau='EM TÍNH', dieu=[
        ('Lãi sổ giả định, mỗi năm', '5%'), ('Giá tiêu dùng bình quân 2025', 'TĂNG 3,31%'), ('Phần còn lại, gần đúng', 'KHOẢNG 1,7 ĐIỂM %')]),
      say=("Em lấy một ví dụ giả định. Sổ lãi năm phần trăm mỗi năm, giá cả tăng khoảng ba phẩy ba phần trăm, thì sức mua tăng thêm chỉ khoảng một phẩy bảy điểm phần trăm. "
           "Người ta gọi đó là lãi thực. Tiền nằm trong két thì lãi thực là số âm.")),
 dict(k='cards', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO NỬA TỶ CỦA ÔNG LỰC'), cols=CC, moc=True,
      cards=[('GIỮ SỔ TỚI HẠN', 'Không mất lãi', '4 tháng nữa mới rút được'), ('ĐỂ NHÀ VÀI THÁNG CHI TIÊU', 'Có tiền mặt khi cần', 'Phần còn lại vẫn có lãi'),
             ('RÚT HẾT CẤT KÉT', 'Cầm tiền thấy yên tâm', 'Mất lãi, sức mua mòn dần')],
      say=("Ông Lực có ba con đường, em không chọn thay. Một, giữ sổ tới hạn, không mất lãi, bốn tháng nữa mới rút. "
           "Hai, chỉ để trong nhà đủ vài tháng chi tiêu, phần còn lại vẫn có lãi. "
           "Ba, rút hết cất két, cầm tiền thấy yên tâm, nhưng mất lãi và sức mua mòn dần.")),
 dict(k='chat', cap=('"ANH ĐỔI SANG KÉT NHỎ', 'ĐỦ VÀI THÁNG CHI TIÊU"'), cols=CC, moc=True, chat=dict(ten='Chú Phong', tv='Đang hoạt động', gio='21:10', mau=G_, msgs=[
        ('me', 'Chú ơi, anh đổi két 80 ký sang két nhỏ rồi'),
        ('Chú Phong', 'Thế tờ 100 nghìn tỷ, anh giữ hay trả em?'),
        ('me', 'Anh xin luôn, dán lên cửa két cho nhớ')]),
      say=("Tối đó, ông Lực nhắn cho em trai: anh đổi két tám mươi ký sang két nhỏ rồi. "
           "Chú Phong hỏi lại tờ một trăm nghìn tỷ thì sao. Ông Lực bảo xin luôn, để dán lên cửa két cho nhớ.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN MẶT ĐỦ CHI BAO LÂU?'), cols=CC, moc=True,
      items=[('A. Dưới 3 tháng chi tiêu', G_), ('B. Từ 3 đến 6 tháng', V_), ('C. Trên 6 tháng', R_)],
      say=("Đây là phép thử cho nhà mình. Cộng hết tiền mặt đang cất trong nhà, rồi chia cho tiền chi tiêu một tháng. "
           "A, dưới ba tháng. B, từ ba đến sáu tháng. C, trên sáu tháng. Mốc ba và sáu tháng là mốc em tự đặt để soi.")),
 D3('pk', (LUC, 'noi', 'relief'), (HANH, 'noi', 'smile'), 'KẾT · TỐI THỨ HAI · NHÀ ÔNG LỰC', ('TỜ 100 NGHÌN TỶ', 'DÁN TRÊN CỬA KÉT NHỎ'),
    ("Tối thứ Hai, ông Lực dán tờ một trăm nghìn tỷ lên cửa chiếc két nhỏ, ghi thêm một dòng bút bi: tiền nằm im cũng biết mòn. "
     "Bà Hạnh cười, bảo lần này ông Két Sắt cuối cùng cũng chịu học bài."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN MẶT ĐỦ CHI BAO LÂU'), cols=CC,
      say=("Tiền mặt nhà anh chị đang cất đủ chi tiêu bao nhiêu tháng? A, dưới ba tháng. B, từ ba đến sáu tháng. "
           "Hay C, trên sáu tháng? Nếu ở C, anh chị định để số tiền ấy nằm im bao lâu nữa?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Zimbabwe: Tờ 100 Nghìn Tỷ Đổi 33 Đô – Cất Tiền Mặt Có Sao?'
MT = ("Zimbabwe 2008–2009: tháng 1/2009 ngân hàng trung ương Zimbabwe phát hành tờ 100 nghìn tỷ đô la Zimbabwe, cả tờ chỉ đổi được khoảng 33 đô Mỹ ở chợ đen. "
      "Ông Lực, 52 tuổi, chủ cửa hàng vật liệu ở Thủ Đức, định rút hết sổ 500 triệu về cất két sắt cho chắc. Em trai ông từng làm công trình ở châu Phi, mang về một tờ tiền nhàu; con trai ông bảo: tiền nằm im vẫn mất được. "
      "Một tờ tiền, một ổ bánh mì và một chiếc két sắt: Huy Nguyễn ghép ba chi tiết, so với giá tiêu dùng Việt Nam năm 2025 bằng số chính thức, rút 4 bài học và một phép thử 5 phút. "
      "Video không dự báo giá cả, không gợi ý mua bán; sổ 500 triệu, lãi 5% là ví dụ giả định.\n\n"
      "Nguồn số liệu:\n"
      "• Irish Times 9/10/2008: Cục Thống kê Trung ương Zimbabwe công bố lạm phát năm tháng 7/2008 là 231 triệu %, tháng 6/2008 là 11,2 triệu %; giá tăng 2.600,2% riêng trong tháng 7; "
      "ổ bánh mì giá 500 đô Zimbabwe khi đổi mệnh giá ngày 1/8/2008, đến tháng 10/2008 bán ít nhất 7.000\n"
      "• Cato Institute 20/8/2013 (GS Steve H. Hanke): đỉnh lạm phát ngày 14/11/2008, 89,7 sextillion % mỗi năm (khoảng số 9 theo sau 22 số 0), giá gấp đôi sau mỗi 24,7 giờ, "
      "cao gấp khoảng 30 triệu lần số chính thức cuối cùng (231 triệu %, tháng 7/2008)\n"
      "• Cato Institute 3/6/2016 (Hanke): con số đúng là 89,7 sextillion %, đỉnh tháng 11/2008. Johns Hopkins Magazine 27/8/2009: ước tính bằng ngang giá sức mua vì Zimbabwe ngừng công bố số liệu\n"
      "• RNZ 17/1/2009: tờ 100 nghìn tỷ đô Zimbabwe, khoảng 33 đô Mỹ ở chợ đen; cùng đợt có tờ 10, 20, 50 nghìn tỷ; dân xếp hàng nhiều giờ để rút số tiền vừa đủ mua một ổ bánh mì\n"
      "• RNZ 30/1/2009: quyền Bộ trưởng Tài chính Zimbabwe trình ngân sách, cho phép dùng ngoại tệ (đô la Mỹ, rand Nam Phi, pula Botswana, euro, bảng Anh...); năm trước đó đồng tiền bị bỏ 10 số 0\n"
      "• Cục Thống kê, thông cáo báo chí giá 2025 (5/1/2026): CPI bình quân 2025 tăng 3,31% so với 2024; lạm phát cơ bản bình quân tăng 3,21%; CPI tháng 12/2025 tăng 3,48% so với 12/2024\n"
      "• Em tự tính: 7.000 ÷ 500 = 14 lần; 500 triệu ÷ 1,0331 ≈ 484 triệu → mất khoảng 16 triệu sức mua sau 1 năm (giả định giá tăng đúng 3,31%); "
      "giữ nguyên 3,31% mỗi năm thì khoảng 21 năm giá gấp đôi (phép tính, không phải dự báo); lãi giả định 5% trừ 3,31% ≈ 1,7 điểm %. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Lãi suất, tỷ giá, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Bài học tiền bạc', ngay='', gio_goi_y='', gio='', nhac='lofi', can_duyet='Kho dự phòng – tải riêng tư, chưa hẹn',
    du_phong='KHO DỰ PHÒNG (không hẹn giờ). Trước khi đăng kiểm lại: số CPI bình quân năm (nếu Cục Thống kê đã công bố số năm 2026 thì cân nhắc thay số 2025 ở cảnh CPI, cảnh két sắt và cảnh lãi thực)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Zimbabwe', 'lạm phát Zimbabwe', 'tờ 100 nghìn tỷ', 'lạm phát phi mã', 'sức mua đồng tiền', 'cất tiền mặt ở nhà', 'CPI 2025', 'lãi thực', 'bài học tiền bạc', 'chứng khoán Huy Nguyễn'],
    bia_hook=['TIỀN NẰM IM', 'VẪN MẤT???'], badge='TỜ 100 NGHÌN TỶ ĐÔ Z', bia_anh=HARARE,
    bia_hook_b=['NỬA TỶ', 'CẤT KÉT SẮT'], badge_b='CẤT KÉT CẢ CHỤC NĂM',
    bia_hook_c=['BÁNH MÌ 500', 'RỒI 7.000'], badge_c='CHỈ TRONG 2 THÁNG',
    reel_hook='TỜ 100 NGHÌN TỶ|CHỈ ĐỔI ĐƯỢC 33 ĐÔ MỸ???',
    fb_post=("Tháng 1/2009, Zimbabwe phát hành tờ 100 nghìn tỷ đô – cả tờ chỉ đổi được khoảng 33 đô Mỹ ở chợ đen (RNZ).\n"
             "👉 Đỉnh lạm phát 14/11/2008: giá cả gấp đôi sau mỗi 24,7 giờ (ước tính của GS Steve Hanke)\n👉 Một tờ tiền, một ổ bánh mì, một chiếc két sắt – tiền mặt cất ở nhà mình thì sao?\n"
             "So với giá tiêu dùng Việt Nam năm 2025 bằng số chính thức, 4 bài học và một phép thử 5 phút.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Kho dự phòng: ZIMBABWE 2008–2009, TỜ 100 NGHÌN TỶ ĐỔI 33 ĐÔ VÀ TIỀN MẶT CẤT KÉT (21/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ntp = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ntp, len(S)))
    from collections import defaultdict
    bc = defaultdict(int)
    for c in S:
        if c['k'] == '3d': bc[c['set']] += len(c['say'].split())
    print('bối cảnh 3D:', {k: '%.1f%%' % (100 * v / t3) for k, v in bc.items()}, '| số bối cảnh', len(bc))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
