# -*- coding: utf-8 -*-
# KHO DỰ PHÒNG 21/12/2026 – VIDEO DÀI kênh chính "Bài học tiền bạc": KHỦNG HOẢNG THẺ TÍN DỤNG HÀN QUỐC 2003 (LG CARD)
# (KEY DP2112TD, lô 20261221_dp08, KHÔNG hẹn giờ – tải riêng tư vào kho dự phòng)
# Nguồn (đã mở trang gốc 20/12/2026; KIỂM NĂM từng bài):
#  - Chang-Gyun Park, "Consumer Credit Market in Korea since the Economic Crisis", NBER East Asia Seminar on Economics tập 18 (Ito & Rose chủ biên),
#    University of Chicago Press 2/2009 (hội thảo 6/2007), nber.org/chapters/c0410.pdf:
#    số thẻ bình quân một người hoạt động kinh tế: 1 (1993), 2 (1998), đỉnh 4,6 (2002); thẻ trung gian khoảng một nửa chi tiêu tiêu dùng từ 2002 (15,5% năm 1999);
#    rút tiền mặt chiếm hơn một nửa giao dịch thẻ 2000–2002; dư nợ thẻ 13,6 nghìn tỷ won (cuối 1999) lên 50,6 nghìn tỷ won (quý III/2002), +270%;
#    trần rút tiền mặt 700.000 won bị bỏ năm 1999; tỷ lệ quá hạn nợ thẻ 10,9% cuối 2002, "khoản vay thay thế" làm số báo cáo đẹp hơn, thực tế có thể gần gấp đôi;
#    số người nợ quá hạn vượt 3 triệu, đạt 3,83 triệu quý I/2004; kế hoạch cứu LG Card do nhóm chủ nợ dẫn đầu bởi Ngân hàng Phát triển Hàn Quốc (KDB) chốt 12/2003.
#  - FRONTLINE (PBS) 24/11/2009, "South Korea: A Nation Living Off Credit": cuối 2002 có 148 triệu thẻ, khoảng 4 thẻ mỗi người; chính phủ từ 1997 trở đi bỏ trần rút tiền mặt,
#    hoàn thuế theo số tiền chi bằng thẻ, buộc cửa hàng nhận thẻ, mỗi giao dịch thẻ được dự xổ số có thưởng tiền mặt; cuối 2003 khoảng 4 triệu người vỡ nợ thẻ (không dùng số này, dùng 3,83 triệu).
#  - Korea JoongAng Daily 30/10/2003 ("Credit delinquents on the rise", Hiệp hội Ngân hàng Hàn Quốc công bố 29/10/2003): hơn 3,5 triệu người nợ quá hạn tính đến 30/9/2003, kỷ lục;
#    LG Card có khoảng 1 triệu người nợ quá hạn trong 14,6 triệu khách.
#  - The Star (Malaysia) 26/3/2004, "Record S. Korea credit delinquency" (Hiệp hội Ngân hàng Hàn Quốc): 3,83 triệu người không trả được nợ vay và nợ thẻ cuối 2/2004,
#    khoảng 1/10 người Hàn Quốc từ 15 tuổi trở lên.
#  - Reuters qua Taipei Times 25/11/2003 ("South Korea's LG Card averts liquidity crunch"): LG Card – công ty thẻ lớn nhất, 14 triệu khách – tạm ngừng ứng tiền mặt cuối tuần vì thiếu tiền;
#    chủ nợ đồng ý cho vay mới 2 nghìn tỷ won (1,68 tỷ USD) và gia hạn nợ 1 năm; cuối 8/2003 nợ quá hạn của 8 công ty thẻ 8,6 nghìn tỷ won, 11% dư nợ.
#  - Việt Nam: Thông tư 18/2024/TT-NHNN (28/6/2024) về hoạt động thẻ ngân hàng, được sửa đổi bởi Thông tư 45/2025/TT-NHNN (19/11/2025, hiệu lực 5/1/2026) –
#    văn bản hợp nhất 30/VBHN-NHNN (vbpl.moj.gov.vn): Điều 13 khoản 3: rút tiền mặt thẻ tín dụng tối đa 100 triệu đồng trong 1 tháng (tính theo BIN);
#    Điều 14: thẻ tín dụng không có tài sản bảo đảm, hạn mức tín dụng tối đa 500 triệu đồng. Luật sư Việt Nam (lsvn.vn) 8/7/2024: mức 100 triệu/tháng hiệu lực từ 1/1/2025.
# Em tự tính (python): dư nợ thẻ giả định 40 triệu, lãi giả định 30%/năm (2,5%/tháng), không quẹt thêm:
#   trả tối thiểu 5% sao kê (sàn 300 nghìn): khoảng 98 tháng (hơn 8 năm), tổng lãi khoảng 34,8 triệu;
#   trả cố định 2 triệu/tháng: khoảng 29 tháng, tổng lãi khoảng 16,1 triệu. 13,6 → 50,6 nghìn tỷ won ≈ gấp 3,7 lần.
# Tài, Ngân, anh Lâm, anh Kang trong lời kể là nhân vật kể chuyện; 4 thẻ, 40 triệu, lãi 30%, tối thiểu 5%, phí rút 4% đều là giả định. Mốc truyện "cuối năm", không ghi ngày.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + "/_video/queue/20261221_dp08"
KEY = "DP2112TD"; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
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
SEOUL = 'ov:Seoul city street night neon||Seoul skyline'
TAI = 'tai'; NGAN = 'thuyto'; LAM = 'lam'
S = [
 dict(k='noti', ch='Mở đầu', cap=('THẺ CŨ ĐẾN HẠN NGÀY 25', 'THẺ MỚI VỪA CÓ HẠN MỨC'), cols=CR, noti=dict(gio='21:30', ngay='Cuối tháng', items=[
        ('Thẻ số 1', 'Nhắc nợ', 'Sao kê đến hạn ngày 25, cần thanh toán', R_),
        ('Thẻ số 4', 'Chúc mừng', 'Thẻ đã kích hoạt, hạn mức sẵn sàng sử dụng', V_)]),
      say=("Nếu cuối tháng, tiền trả thẻ này lại rút ra từ thẻ kia, nhà anh chị đang trả nợ hay đang đẻ thêm nợ? "
           "Tài, ba mươi mốt tuổi, bạn bè gọi là Tài Săn Sale, có bốn cái thẻ tín dụng. "
           "Thẻ số một đến hạn ngày hai mươi lăm. Thẻ số bốn vừa kích hoạt.")),
 D3('nh', (TAI, 'noi', 'smile'), (NGAN, 'dienthoai', 'worried'), 'CHIỀU THỨ SÁU · NGÂN HÀNG', ('"CHỊ CHO EM RÚT 20 TRIỆU', 'TỪ THẺ MỚI"'),
    ("Chiều thứ Sáu, Tài kéo vợ ra ngân hàng: chị cho em rút hai mươi triệu tiền mặt từ thẻ mới. "
     "Cô nhân viên nhắc: rút tiền mặt từ thẻ tín dụng thường mất phí rút, và bị tính lãi ngay từ ngày rút. "
     "Ngân, vợ Tài, hỏi nhỏ: anh rút để làm gì? Tài cười: để trả thẻ cũ, em ạ."), nv=True),
 dict(k='bignum', short=True, anh=SEOUL, cap=('NĂM 2002: 4,6 THẺ MỖI NGƯỜI', 'ĐẦU 2004: 3,83 TRIỆU NGƯỜI KẸT'), cols=CR,
      value=3.83, fmt='{:.2f}', unit=' TRIỆU', top='NGƯỜI NỢ QUÁ HẠN Ở HÀN QUỐC · CUỐI THÁNG 2/2004 · LẦN TRƯỚC',
      sub='Hiệp hội Ngân hàng Hàn Quốc, theo The Star 26/3/2004 · 4,6 thẻ mỗi người đi làm năm 2002: Park, NBER 2009', col=R_,
      say=("Mẹo của Tài, cả một nước từng làm. Năm hai nghìn không trăm lẻ hai, mỗi người đi làm ở Hàn Quốc giữ bình quân bốn phẩy sáu cái thẻ tín dụng. "
           "Cuối tháng Hai năm hai nghìn không trăm lẻ bốn, theo Hiệp hội Ngân hàng Hàn Quốc, ba phẩy tám triệu người không trả được nợ vay và nợ thẻ.")),
 dict(k='checklist', anh=SEOUL, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tờ hóa đơn xổ số của anh Lâm', V_), ('2. Dòng "thanh toán tối thiểu"', V_), ('3. Ngày 25 khoanh đỏ trên lịch', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, tờ hóa đơn quẹt thẻ có số dự thưởng mà anh Lâm mang từ Seoul về. "
           "Hai, dòng thanh toán tối thiểu trên sao kê. Ba, ngày hai mươi lăm khoanh đỏ trên tờ lịch nhà Tài.")),
 # ---- Chương 1
 D3('cf', (LAM, 'noi', 'worried'), (TAI, 'noi', 'smile'), 'TỐI THỨ SÁU · QUÁN CÀ PHÊ VỈA HÈ', ('"LÂM SEOUL ƠI, BÊN ẤY', 'NGƯỜI TA CŨNG XOAY THẺ À?"'),
    ("Tối đó, ở quán cà phê vỉa hè, Tài khoe mẹo với anh Lâm, hàng xóm bốn mươi lăm tuổi, người cả phố gọi là Lâm Seoul vì từng du học ở đó. "
     "Tài hỏi: Lâm Seoul ơi, bên ấy người ta cũng xoay thẻ à? Anh Lâm rút trong ví ra một tờ hóa đơn cũ đã ngả vàng."), ch='Chương 1 – Seoul, thời thẻ phát tràn lan'),
 dict(k='giay', cap=('NĂM 1999: BỎ TRẦN RÚT TIỀN MẶT', '700.000 WON TỪ THẺ'), cols=CR, moc=True, giay=dict(
        tieu_de='HÀN QUỐC SAU KHỦNG HOẢNG 1997', so='Park, NBER East Asia Seminar, 2009 · FRONTLINE 24/11/2009 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Trần rút tiền mặt từ thẻ', 'BỎ NĂM 1999'), ('Mức trần cũ', '700.000 WON'), ('Tiền chi bằng thẻ', 'ĐƯỢC HOÀN THUẾ')]),
      say=("Anh Lâm kể. Sau khủng hoảng năm chín mươi bảy, Hàn Quốc muốn người dân chi tiêu để kéo kinh tế dậy. "
           "Theo nghiên cứu đăng ở Cục Nghiên cứu Kinh tế Quốc gia Mỹ, năm chín mươi chín, mức trần rút tiền mặt bảy trăm nghìn won từ thẻ bị bỏ. "
           "Theo phóng sự của đài PBS, tiền chi bằng thẻ còn được hoàn thuế.")),
 D3('cf', (LAM, 'noi', 'smile'), (TAI, 'noi', 'worried'), 'TỐI THỨ SÁU · QUÁN CÀ PHÊ VỈA HÈ', ('"MỖI LẦN QUẸT THẺ', 'LÀ MỘT LẦN DỰ XỔ SỐ"'),
    ("Anh Lâm chỉ vào tờ hóa đơn: hồi ấy mỗi lần quẹt thẻ là một lần được dự xổ số có thưởng tiền mặt, cửa hàng nào cũng phải nhận thẻ. "
     "Tài trợn mắt: thế thì ai chẳng quẹt? Anh Lâm gật: đúng đấy Tài Săn Sale, ai cũng quẹt, kể cả Kang, cậu sinh viên ở cùng phòng với anh.")),
 dict(k='giay', cap=('THẺ TRONG VÍ MỖI NGƯỜI ĐI LÀM', '1 NĂM 1993, 4,6 NĂM 2002'), cols=CR, moc=True, giay=dict(
        tieu_de='SỐ THẺ TÍN DỤNG BÌNH QUÂN MỘT NGƯỜI ĐI LÀM', so='Park, NBER 2009 · FRONTLINE 24/11/2009 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Năm 1993', '1 THẺ'), ('Năm 1998', '2 THẺ'), ('Năm 2002', '4,6 THẺ'), ('Tổng số thẻ cuối 2002', '148 TRIỆU THẺ')]),
      say=("Số thẻ trong ví mỗi người đi làm ở Hàn Quốc: năm một nghìn chín trăm chín mươi ba là một thẻ, năm chín mươi tám là hai thẻ. "
           "Năm hai nghìn không trăm lẻ hai là bốn phẩy sáu thẻ. Theo PBS, cuối năm ấy cả nước có một trăm bốn mươi tám triệu thẻ.")),
 dict(k='bars', anh=SEOUL, cap=('DƯ NỢ THẺ Ở HÀN QUỐC', 'TĂNG KHOẢNG 270% TRONG 3 NĂM'), cols=CR, moc=True,
      top='NGHÌN TỶ WON · DƯ NỢ THẺ TÍN DỤNG · PARK, NBER 2009 · LẦN TRƯỚC',
      bars=[('Cuối 1999', 13.6, V_, '13,6 nghìn tỷ won'), ('Quý III/2002', 50.6, R_, '50,6 nghìn tỷ won')],
      say=("Dư nợ thẻ tín dụng từ mười ba phẩy sáu nghìn tỷ won cuối năm chín mươi chín, lên năm mươi phẩy sáu nghìn tỷ won vào quý Ba năm hai nghìn không trăm lẻ hai. "
           "Tăng khoảng hai trăm bảy mươi phần trăm trong chưa đầy ba năm.")),
 dict(k='giay', cap=('HƠN MỘT NỬA GIAO DỊCH THẺ', 'LÀ RÚT TIỀN MẶT'), cols=CR, moc=True, giay=dict(
        tieu_de='THẺ DÙNG ĐỂ LÀM GÌ, 2000 ĐẾN 2002', so='Park, NBER East Asia Seminar, 2009 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Rút tiền mặt từ thẻ', 'HƠN MỘT NỬA GIAO DỊCH'), ('Mua hàng bằng thẻ', 'PHẦN CÒN LẠI')]),
      say=("Và đây là chi tiết đáng sợ nhất. Từ năm hai nghìn đến năm hai nghìn không trăm lẻ hai, hơn một nửa giao dịch thẻ ở Hàn Quốc là rút tiền mặt. "
           "Điều này nghĩa là gì với túi tiền? Thẻ không còn để mua hàng, mà thành khoản vay tiền mặt lãi cao.")),
 D3('cf', (LAM, 'noi', 'worried'), (TAI, 'noi', 'worried'), 'TỐI THỨ SÁU · QUÁN CÀ PHÊ VỈA HÈ', ('"CẬU KANG CÓ BẢY THẺ,', 'THẺ NÀY GÁNH THẺ KIA"'),
    ("Anh Lâm kể tiếp về Kang. Kang có bảy cái thẻ. Đến hạn thẻ này, Kang ra máy rút tiền mặt từ thẻ kia để trả. "
     "Tài hỏi: thế vẫn trả đúng hạn mà anh? Anh Lâm đáp: đúng hạn, nhưng mỗi tháng nợ lại to thêm một chút.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Năm 2003: trận vỡ nợ', cap=('CUỐI 2002: QUÁ HẠN 10,9%', 'CUỐI 9/2003: HƠN 3,5 TRIỆU NGƯỜI'), cols=CR, moc=True, giay=dict(
        tieu_de='NỢ THẺ HÀN QUỐC BẮT ĐẦU VỠ', so='Park, NBER 2009 · Korea JoongAng Daily 30/10/2003 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Tỷ lệ quá hạn nợ thẻ, cuối 2002', '10,9%'), ('Người nợ quá hạn, 30/9/2003', 'HƠN 3,5 TRIỆU'), ('Công bố ngày 29/10/2003', 'KỶ LỤC LÚC ĐÓ')]),
      say=("Năm hai nghìn không trăm lẻ hai, chính phủ bắt đầu siết. Cuối năm ấy, tỷ lệ quá hạn nợ thẻ đã mười phẩy chín phần trăm. "
           "Theo báo Korea JoongAng Daily, đến cuối tháng Chín năm hai nghìn không trăm lẻ ba, hơn ba phẩy năm triệu người Hàn Quốc nợ quá hạn, mức kỷ lục.")),
 dict(k='giay', cap=('LG CARD: 14 TRIỆU KHÁCH', 'TẠM NGỪNG ỨNG TIỀN MẶT'), cols=CR, moc=True, giay=dict(
        tieu_de='SEOUL, CUỐI THÁNG 11/2003', so='Reuters, theo Taipei Times 25/11/2003 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Công ty thẻ lớn nhất Hàn Quốc', '14 TRIỆU KHÁCH HÀNG'), ('Cuối tuần thiếu tiền', 'NGỪNG ỨNG TIỀN MẶT'), ('Chủ nợ cho vay mới', '2 NGHÌN TỶ WON')]),
      say=("Tháng Mười Một năm hai nghìn không trăm lẻ ba, theo hãng tin Reuters, LG Card, công ty thẻ lớn nhất Hàn Quốc với mười bốn triệu khách, cạn tiền. "
           "Cuối tuần, công ty phải tạm ngừng ứng tiền mặt. Các chủ nợ đồng ý cho vay mới hai nghìn tỷ won và gia hạn nợ một năm.")),
 dict(k='giay', cap=('THÁNG 12/2003: CHỐT CỨU LG CARD', 'CUỐI 2/2004: 3,83 TRIỆU NGƯỜI'), cols=CR, moc=True, giay=dict(
        tieu_de='SAU CƠN SỐT THẺ', so='Park, NBER 2009 · Hiệp hội Ngân hàng Hàn Quốc, theo The Star 26/3/2004 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Kế hoạch cứu LG Card', 'CHỐT THÁNG 12/2003'), ('Người nợ quá hạn, cuối 2/2004', '3,83 TRIỆU NGƯỜI'), ('Người từ 15 tuổi trở lên', 'KHOẢNG 1 TRONG 10')]),
      say=("Tháng Mười Hai, nhóm chủ nợ do Ngân hàng Phát triển Hàn Quốc dẫn đầu chốt kế hoạch cứu LG Card. "
           "Nhưng người vay thì không ai cứu kịp. Cuối tháng Hai năm sau, ba phẩy tám triệu người nợ quá hạn, cứ khoảng mười người từ mười lăm tuổi thì có một người.")),
 D3('cf', (LAM, 'noi', 'worried'), (TAI, 'noi', 'worried'), 'TỐI THỨ SÁU · QUÁN CÀ PHÊ VỈA HÈ', ('"KANG BỎ HỌC,', 'LÀM CA ĐÊM TRẢ NỢ"'),
    ("Anh Lâm nói chậm. Năm ấy, máy rút tiền không cho Kang rút nữa. Bảy cái thẻ đến hạn cùng lúc. "
     "Kang bỏ học năm cuối, làm ca đêm ở chợ cá suốt ba năm để trả nợ. Tài im lặng, cất cái thẻ số bốn vào ví.")),
 D3('pk', (NGAN, 'noi', 'worried'), (TAI, 'noi', 'smile'), 'TỐI THỨ BẢY · NHÀ TÀI', ('"NGÂN GOM ĐIỂM ƠI,', 'CỨ TRẢ TỐI THIỂU LÀ ỔN"'),
    ("Tối thứ Bảy, Ngân trải bốn tờ sao kê lên bàn. Ngân được cả nhà gọi là Ngân Gom Điểm, vì thẻ nào có điểm thưởng là đăng ký. "
     "Tài trấn an: Ngân Gom Điểm ơi, cứ trả tối thiểu là ổn, nhà mình chưa trễ ngày nào. Ngân khoanh đỏ ngày hai mươi lăm trên lịch.")),
 dict(k='giay', cap=('4 THẺ, TỔNG DƯ NỢ 40 TRIỆU', 'TỐI THIỂU THÁNG NÀY 2 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='SAO KÊ NHÀ TÀI (VÍ DỤ GIẢ ĐỊNH)', so='Tivi, điện thoại, tủ lạnh trả góp qua thẻ, đồ Tết · Lãi và mức tối thiểu là giả định', dau='GIẢ ĐỊNH', dieu=[
        ('Tổng dư nợ 4 thẻ', '40 TRIỆU'), ('Lãi giả định', '30% MỖI NĂM'), ('Trả tối thiểu, giả định 5%', '2 TRIỆU')]),
      say=("Nhà Tài, ví dụ giả định: tivi, điện thoại, tủ lạnh trả góp qua thẻ, cộng đồ Tết, tổng dư nợ bốn thẻ là bốn mươi triệu. "
           "Giả định lãi ba mươi phần trăm mỗi năm. Mức tối thiểu, giả định năm phần trăm sao kê, là hai triệu.")),
 dict(k='call', cap=('"ANH HUY ƠI, CHỒNG EM', 'RÚT THẺ NÀY TRẢ THẺ KIA"'), cols=CC, moc=True, call=dict(ten='Ngân Gom Điểm', phu='Đang gọi', mau=G_, loi=[
        'Chồng em rút thẻ mới để trả thẻ cũ', 'Anh ấy bảo cứ trả tối thiểu là ổn', 'Nhà em có bốn thẻ, nợ bốn mươi triệu']),
      say=("Sáng Chủ nhật, Ngân gọi cho em: chồng em rút tiền thẻ mới để trả thẻ cũ, còn bảo cứ trả tối thiểu là ổn. "
           "Em hẹn hai vợ chồng chiều thứ Hai, mang theo bốn tờ sao kê.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (TAI, 'noi', 'worried'), 'CHIỀU THỨ HAI · VĂN PHÒNG', ('"NHÀ EM CHƯA TRỄ', 'NGÀY NÀO MÀ ANH"'),
    ("Chiều thứ Hai, Tài nói ngay: nhà em chưa trễ ngày nào mà anh. Em bảo: đúng, nên mới cần ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'worried'), 'CHI TIẾT 1 · TỜ HÓA ĐƠN XỔ SỐ', ('CHI TIẾT 1: KHI QUẸT THẺ', 'THÀNH PHONG TRÀO'),
    ("Chi tiết một, tờ hóa đơn có số dự thưởng. Khi quẹt thẻ được thưởng, được hoàn thuế, người ta quên mất một điều: quẹt thẻ tín dụng là đang vay. "
     "Hàn Quốc bỏ trần rút tiền mặt, và chỉ ba năm sau, hơn một nửa giao dịch thẻ là rút tiền mặt."), nguoc=True),
 dict(k='giay', cap=('VIỆT NAM: RÚT TIỀN MẶT TỪ THẺ', 'TỐI ĐA 100 TRIỆU MỖI THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='QUY ĐỊNH THẺ TÍN DỤNG Ở VIỆT NAM', so='Thông tư 18/2024/TT-NHNN, sửa đổi bởi Thông tư 45/2025/TT-NHNN', dau='TIN THẬT', dieu=[
        ('Rút tiền mặt từ thẻ tín dụng', 'TỐI ĐA 100 TRIỆU MỘT THÁNG'), ('Thẻ không có tài sản bảo đảm', 'HẠN MỨC TỐI ĐA 500 TRIỆU')]),
      say=("Còn ở mình, Ngân hàng Nhà nước có Thông tư mười tám năm hai nghìn không trăm hai mươi tư, đã sửa đổi năm hai nghìn không trăm hai mươi lăm. "
           "Theo đó, rút tiền mặt từ thẻ tín dụng tối đa một trăm triệu đồng mỗi tháng. Thẻ không có tài sản bảo đảm, hạn mức tối đa năm trăm triệu. "
           "Có trần, nhưng trần là giới hạn của ngân hàng, không phải mức an toàn của nhà mình.")),
 D3('vp', ('huy', 'chitay', 'smile'), (TAI, 'noi', 'worried'), 'CHI TIẾT 2 · THANH TOÁN TỐI THIỂU', ('CHI TIẾT 2: TRẢ TỐI THIỂU', 'LÀ TRẢ CHẬM CÓ LÃI'),
    ("Chi tiết hai, dòng thanh toán tối thiểu. Trả tối thiểu thì không bị trễ hạn, nhưng phần còn lại vẫn chịu lãi. "
     "Mà mỗi tháng sao kê nhỏ đi, mức tối thiểu cũng nhỏ đi, nên khoản nợ lùi rất chậm."), nguoc=True),
 dict(k='bars', anh=HN, cap=('40 TRIỆU NỢ THẺ, KHÔNG QUẸT THÊM', 'TRẢ TỐI THIỂU HAY TRẢ CỐ ĐỊNH'), cols=CC, moc=True,
      top='TỔNG TIỀN LÃI, TRIỆU ĐỒNG · GIẢ ĐỊNH LÃI 30% MỖI NĂM, TỐI THIỂU 5% · EM TỰ TÍNH',
      bars=[('Trả tối thiểu', 34.8, R_, 'khoảng 98 tháng'), ('Cố định 2 triệu', 16.1, G_, 'khoảng 29 tháng')],
      say=("Em tự tính, với các giả định vừa nêu, và không quẹt thêm đồng nào. Trả tối thiểu mỗi tháng, phải hơn tám năm mới hết nợ, tiền lãi khoảng ba mươi lăm triệu. "
           "Giữ đều hai triệu mỗi tháng, khoảng hai mươi chín tháng là xong, tiền lãi khoảng mười sáu triệu.")),
 D3('vp', ('huy', 'chitay', 'smile'), (NGAN, 'noi', 'worried'), 'CHI TIẾT 3 · NGÀY 25 KHOANH ĐỎ', ('CHI TIẾT 3: THẺ NÀY TRẢ THẺ KIA', 'LÀ GIẤU NỢ, KHÔNG PHẢI TRẢ NỢ'),
    ("Chi tiết ba, ngày hai mươi lăm. Tài rút thẻ mới trả thẻ cũ, nên ngày ấy lúc nào cũng qua êm. "
     "Nhưng tiền rút ra mất phí, bị tính lãi ngay, rồi lại phải trả bằng một thẻ khác. Lãi chồng lên lãi."), nguoc=True),
 dict(k='giay', cap=('CHÍNH CÔNG TY THẺ HÀN QUỐC', 'CŨNG TỪNG LÀM SỐ ĐẸP NHƯ VẬY'), cols=CR, moc=True, giay=dict(
        tieu_de='"KHOẢN VAY THAY THẾ" Ở HÀN QUỐC', so='Park, NBER East Asia Seminar, 2009 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Tỷ lệ quá hạn báo cáo, cuối 2002', '10,9%'), ('Nếu tính cả khoản vay thay thế', 'CÓ THỂ GẦN GẤP ĐÔI')]),
      say=("Và đây là cú lật. Chính các công ty thẻ Hàn Quốc ngày ấy cũng làm y như Tài. "
           "Nghiên cứu của Park cho biết họ cho người đang trễ hạn vay khoản mới để trả khoản cũ, gọi là khoản vay thay thế. "
           "Nhờ vậy số quá hạn báo cáo trông đẹp hơn. Tính cả các khoản ấy, tỷ lệ thật có thể gần gấp đôi.")),
 # ---- Chương 4
 dict(k='checklist', ch='Chương 4 – Bốn quy tắc dùng thẻ', anh=HN, cap=('4 QUY TẮC DÙNG THẺ AN TOÀN', 'RÚT TỪ HÀN QUỐC 2003'), cols=CC, moc=True,
      items=[('1. Không rút tiền mặt từ thẻ', V_), ('2. Trả đủ sao kê mỗi tháng', V_), ('3. Không lấy thẻ này trả thẻ kia', V_), ('4. Mỗi người tối đa hai thẻ', G_)],
      say=("Gói lại bốn quy tắc. Một, không rút tiền mặt từ thẻ tín dụng. Hai, trả đủ sao kê, đừng coi mức tối thiểu là mức phải trả. "
           "Ba, không lấy thẻ này trả thẻ kia. Bốn, mỗi người giữ tối đa hai thẻ. Mốc hai thẻ là mốc em tự đặt.")),
 dict(k='cards', anh=HN, cap=('3 CÁCH TÀI CÓ THỂ ĐI', 'EM KHÔNG CHỌN THAY'), cols=CC, moc=True,
      cards=[('XOAY THẺ NHƯ CŨ', 'Ngày 25 qua êm', 'Phí và lãi chồng thêm'), ('TRẢ TỐI THIỂU CẢ 4 THẺ', 'Không trễ hạn', 'Hơn 8 năm mới hết nợ'), ('CẮT 2 THẺ, TRẢ CỐ ĐỊNH', 'Khoảng 29 tháng hết nợ', 'Tết này chi ít đi')],
      say=("Tài có ba cách, em không chọn thay. Một, xoay thẻ như cũ, ngày hai mươi lăm qua êm nhưng phí và lãi chồng thêm. "
           "Hai, trả tối thiểu cả bốn thẻ, không trễ hạn, nhưng hơn tám năm mới hết nợ. "
           "Ba, cắt hai thẻ, trả cố định hai triệu mỗi tháng, khoảng hai mươi chín tháng xong, đổi lại Tết này chi ít đi.")),
 dict(k='chat', cap=('"MÌNH CẮT HAI THẺ', 'TẾT NÀY SẮM ÍT THÔI"'), cols=CC, moc=True, chat=dict(ten='Ngân Gom Điểm', tv='Đang hoạt động', gio='19:45', mau=G_, msgs=[
        ('me', 'Mình cắt hai thẻ, Tết này sắm ít thôi em'),
        ('Ngân Gom Điểm', 'Điểm thưởng thì sao anh?'),
        ('me', 'Điểm không trả được lãi đâu em')]),
      say=("Tối đó, Tài nhắn vợ: mình cắt hai thẻ, Tết này sắm ít thôi em. "
           "Ngân hỏi: thế điểm thưởng thì sao anh? Tài đáp: điểm không trả được lãi đâu em.")),
 D3('nh', (TAI, 'noi', 'relief'), (NGAN, 'noi', 'smile'), 'SÁNG THỨ BA · NGÂN HÀNG', ('"CHỊ KHÓA GIÚP EM', 'THẺ SỐ BA VÀ SỐ BỐN"'),
    ("Sáng thứ Ba, hai vợ chồng quay lại ngân hàng. Tài nói: chị làm thủ tục khóa giúp em thẻ số ba và số bốn. Hai thẻ còn lại, em đăng ký trích tiền trả đủ sao kê. "
     "Ngân ghi lại ngày hai mươi lăm, lần này bằng bút xanh."), nv=True),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'TỔNG NỢ THẺ SO VỚI THU NHẬP'), cols=CC, moc=True,
      items=[('A. Dưới 30% thu nhập tháng', G_), ('B. Từ 30% đến 100%', V_), ('C. Trên một tháng thu nhập', R_)],
      say=("Phép thử cho nhà mình. Cộng dư nợ tất cả thẻ tín dụng trong nhà, kể cả phần trả góp còn lại, rồi so với thu nhập một tháng. "
           "A, dưới ba mươi phần trăm. B, từ ba mươi phần trăm đến bằng một tháng thu nhập. C, nhiều hơn một tháng thu nhập. Các mốc này em tự đặt để soi.")),
 D3('pk', (NGAN, 'noi', 'relief'), (TAI, 'noi', 'smile'), 'KẾT · TỐI CUỐI TUẦN · NHÀ TÀI', ('TỜ HÓA ĐƠN XỔ SỐ', 'DÁN LÊN CỬA TỦ LẠNH'),
    ("Cuối tuần, anh Lâm sang chơi, tặng hai vợ chồng tờ hóa đơn xổ số cũ. Ngân dán nó lên cửa tủ lạnh, ngay cạnh tờ lịch. "
     "Tài cắt đôi hai cái thẻ, bảo vợ: tờ giấy này nhắc anh, quẹt thẻ là vay."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TỔNG NỢ THẺ NHÀ MÌNH'), cols=CC,
      say=("Cộng hết dư nợ thẻ trong nhà, anh chị đang ở đâu? "
           "A, dưới ba mươi phần trăm thu nhập tháng. B, đến bằng một tháng thu nhập. Hay C, nhiều hơn thế? Và tháng này, có khoản nào nhà mình đang trả bằng một thẻ khác không?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Hàn Quốc 2003: 4,6 Thẻ Mỗi Người, 3,83 Triệu Người Kẹt Nợ?'
MT = ("Hàn Quốc sau khủng hoảng 1997: năm 1999 bỏ trần rút tiền mặt 700.000 won từ thẻ; năm 2002 mỗi người đi làm giữ bình quân 4,6 thẻ tín dụng. "
      "Cuối tháng 2/2004, 3,83 triệu người không trả được nợ vay và nợ thẻ; công ty thẻ lớn nhất LG Card phải được chủ nợ cứu cuối năm 2003. "
      "Tài Săn Sale, 31 tuổi, có bốn thẻ tín dụng và đang rút tiền thẻ mới để trả thẻ cũ; vợ là Ngân Gom Điểm; hàng xóm Lâm Seoul từng du học ở Hàn Quốc. "
      "Một tờ hóa đơn có số dự thưởng, dòng \"thanh toán tối thiểu\" và ngày 25 khoanh đỏ: Huy Nguyễn ghép ba chi tiết thành bốn quy tắc dùng thẻ an toàn, và một phép thử 5 phút. "
      "Video không gợi ý mua bán; 4 thẻ, dư nợ 40 triệu, lãi 30%/năm, tối thiểu 5% là ví dụ giả định.\n\n"
      "Nguồn số liệu:\n"
      "• Chang-Gyun Park, \"Consumer Credit Market in Korea since the Economic Crisis\", NBER East Asia Seminar on Economics tập 18 (University of Chicago Press, 2/2009): "
      "số thẻ bình quân một người đi làm 1 (1993), 2 (1998), 4,6 (2002); trần rút tiền mặt 700.000 won bỏ năm 1999; rút tiền mặt hơn một nửa giao dịch thẻ 2000–2002; "
      "dư nợ thẻ 13,6 nghìn tỷ won (cuối 1999) lên 50,6 nghìn tỷ won (quý III/2002); tỷ lệ quá hạn 10,9% cuối 2002, tính cả khoản vay thay thế có thể gần gấp đôi; "
      "3,83 triệu người nợ quá hạn quý I/2004; kế hoạch cứu LG Card do nhóm chủ nợ dẫn đầu bởi KDB chốt 12/2003\n"
      "• FRONTLINE (PBS) 24/11/2009, \"South Korea: A Nation Living Off Credit\": 148 triệu thẻ cuối 2002; hoàn thuế theo chi tiêu bằng thẻ, cửa hàng phải nhận thẻ, xổ số theo giao dịch thẻ\n"
      "• Korea JoongAng Daily 30/10/2003: hơn 3,5 triệu người nợ quá hạn tính đến 30/9/2003, mức kỷ lục (Hiệp hội Ngân hàng Hàn Quốc)\n"
      "• Reuters, theo Taipei Times 25/11/2003: LG Card (14 triệu khách) tạm ngừng ứng tiền mặt; chủ nợ cho vay mới 2 nghìn tỷ won, gia hạn nợ 1 năm\n"
      "• The Star 26/3/2004 (Hiệp hội Ngân hàng Hàn Quốc): 3,83 triệu người nợ quá hạn cuối 2/2004, khoảng 1/10 người từ 15 tuổi\n"
      "• Thông tư 18/2024/TT-NHNN, sửa đổi bởi Thông tư 45/2025/TT-NHNN (văn bản hợp nhất 30/VBHN-NHNN): rút tiền mặt thẻ tín dụng tối đa 100 triệu đồng/tháng; "
      "thẻ không có tài sản bảo đảm hạn mức tối đa 500 triệu đồng\n"
      "• Em tự tính: dư nợ 40 triệu, lãi giả định 30%/năm, không quẹt thêm – trả tối thiểu 5% (sàn 300 nghìn): khoảng 98 tháng, lãi khoảng 34,8 triệu; "
      "trả cố định 2 triệu/tháng: khoảng 29 tháng, lãi khoảng 16,1 triệu. Mốc 2 thẻ và mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Lãi suất, tỷ giá, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Bài học tiền bạc', ngay='', gio_goi_y='', gio='', nhac='lofi', can_duyet='Kho dự phòng – tải riêng tư, chưa hẹn',
    du_phong='KHO DỰ PHÒNG (không hẹn giờ). Trước khi đăng kiểm lại: hạn mức rút tiền mặt thẻ tín dụng 100 triệu/tháng và hạn mức thẻ không tài sản bảo đảm 500 triệu (Thông tư 18/2024, sửa đổi bởi Thông tư 45/2025) còn hiệu lực',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['thẻ tín dụng', 'khủng hoảng thẻ tín dụng Hàn Quốc', 'LG Card', 'rút tiền mặt thẻ tín dụng', 'trả tối thiểu', 'nợ thẻ', 'Thông tư 18/2024', 'bài học tiền bạc', 'chứng khoán Huy Nguyễn'],
    bia_hook=['CHƯA TRỄ HẠN', 'VẪN KẸT???'], badge='THẺ NÀY TRẢ THẺ KIA', bia_anh=SEOUL,
    bia_hook_b=['THẺ PHÁT', 'NHƯ TỜ RƠI'], badge_b='HÀN QUỐC, NĂM 2003',
    bia_hook_c=['TRẢ ÍT NHẤT', 'LÀ ỔN???'], badge_c='4 THẺ, NỢ 40 TRIỆU',
    reel_hook='HÀN QUỐC 2003: 4,6 THẺ MỖI NGƯỜI|3,83 TRIỆU NGƯỜI KẸT NỢ???',
    fb_post=("Hàn Quốc 2002: mỗi người đi làm giữ bình quân 4,6 thẻ tín dụng. Cuối 2/2004: 3,83 triệu người không trả được nợ vay và nợ thẻ.\n"
             "👉 Hơn một nửa giao dịch thẻ năm 2000–2002 là rút tiền mặt\n👉 Một tờ hóa đơn xổ số, dòng \"thanh toán tối thiểu\", ngày 25 khoanh đỏ – thẻ nhà mình thì sao?\n"
             "Bốn quy tắc dùng thẻ an toàn và một phép thử 5 phút.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Kho dự phòng: KHỦNG HOẢNG THẺ TÍN DỤNG HÀN QUỐC 2003 (21/12/2026). %d cảnh 3D.\n" % n3 +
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
