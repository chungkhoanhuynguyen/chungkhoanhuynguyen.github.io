# -*- coding: utf-8 -*-
# KHO DỰ PHÒNG 21/12/2026 – VIDEO DÀI kênh chính "Bài học tiền bạc": ICELAND 2008 – VAY NGOẠI TỆ LÃI THẤP (KEY DP2112IS, lô 20261221_dp03, không hẹn giờ)
# Nguồn (đã mở trang gốc 20/12/2026; KIỂM NĂM từng bài):
#  LẦN TRƯỚC – Iceland:
#  - IMF Press Release No. 08/296, 19/11/2008: duyệt Stand-By Arrangement SDR 1,4 tỷ (khoảng 2,1 tỷ USD) cho Iceland; "The three main banks, accounting for about
#    85 percent of the banking system, collapsed"; tài sản ngân hàng "almost 900 percent of GDP by end-2007"; "the króna depreciated by more than 70 percent in the
#    off-shore market"; nợ nước ngoài gộp 550% GDP.
#  - Yale Program on Financial Stability (New Bagehot), hồ sơ "Iceland: Landsbanki restructuring 2008" (trang không ghi ngày đăng): Landsbanki giao quyền cho Nhà nước 7/10/2008,
#    Glitnir 8/10, Kaupthing 9/10/2008; ba ngân hàng lớn = 85% khu vực ngân hàng; FME bảo đảm toàn bộ tiền gửi trong nước.
#  - AFP (qua BSS), "'Our mortgage doubled': The Iceland families bearing cost of crash", Reykjavik 9/9/2018: từ tháng 8 đến 11/2008 krona mất hơn 50% giá trị, lạm phát lên 18%;
#    một cặp vợ chồng vay mua nhà 40 năm gắn với franc Thụy Sĩ và yên Nhật, từng tính chịu được biến động tỷ giá 30%; "Our mortgage more than doubled ... 74 million kronur";
#    6/2010 Tòa án Tối cao phán vay gắn ngoại tệ là trái luật; báo cáo năm 2011: khoảng 70.000 người Iceland (dân số 320.000) đã ký loại vay này; ngân hàng mất khả năng thanh toán 10/2008.
#  NAY – Việt Nam:
#  - Thông tư 24/2015/TT-NHNN ngày 8/12/2015 (hiệu lực 1/1/2016), bản hợp nhất 06/VBHN-NHNN ngày 11/1/2019 (vbpl.moj.gov.vn), Điều 3: tổ chức tín dụng chỉ được xem xét cho vay
#    ngoại tệ cho các nhu cầu nhập khẩu, xuất khẩu (vốn ngắn hạn), nhập xăng dầu theo hạn mức, đầu tư ra nước ngoài; ngoài ra nhu cầu khác phải được NHNN chấp thuận từng trường hợp.
#    Không có trường hợp cá nhân vay ngoại tệ mua xe, mua nhà, tiêu dùng.
# Em tự tính: krona mất 50% giá trị => 1 đơn vị ngoại tệ tốn gấp 1/(1-0,5) = 2 lần số krona; 70.000/320.000 ≈ 21,9% (cứ khoảng 5 người có hơn 1 người); 2008 -> 2026 = 18 năm;
#   giả định xe 500 triệu đồng vay bằng yên, lãi 2% mỗi năm ≈ 10 triệu; nếu yên lên 10% so với đồng => dư nợ 550 triệu, tăng 50 triệu = tiền lãi 5 năm.
# Tài (27, chạy xe công nghệ ở TP.HCM), Cường, chú Lâm (58, từng làm nhà máy cá ở Iceland), mẹ Tài: nhân vật kể chuyện; 500 triệu, lãi 2%, yên lên 10% là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261221_dp03'
KEY = 'DP2112IS'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
RK = 'ov:Reykjavik harbor winter||Reykjavik city'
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

TAI = 'tai'; CUONG = 'cuong'; LAM = 'lam'; ME = 'me'
S = [
 dict(k='noti', ch='Mở đầu', cap=('"VAY BẰNG YÊN, LÃI CÓ 2%"', 'THỨ BẢY LÀ KÝ'), cols=CR, noti=dict(gio='21:40', ngay='Thứ Năm', items=[
        ('Zalo', 'Cường Lãi Mềm', '"Vay tính bằng yên Nhật, lãi có 2% thôi"', V_),
        ('Lịch', 'Nhắc việc', 'Thứ Bảy: ký giấy vay mua xe', R_)]),
      say=("Nếu một khoản vay lãi chỉ hai phần trăm mỗi năm, mà sau một mùa thu số nợ tăng gần gấp đôi, anh chị có dám ký không? "
           "Tối thứ Năm ở Sài Gòn, Tài, hai mươi bảy tuổi, chạy xe công nghệ, nhận tin nhắn: vay tính bằng yên Nhật, lãi có hai phần trăm thôi, thứ Bảy ký là có xe.")),
 D3('cf', (CUONG, 'noi', 'smile'), (TAI, 'noi', 'smile'), 'TỐI THỨ NĂM · CÀ PHÊ VỈA HÈ', ('"LÃI HAI PHẦN TRĂM', 'RẺ HƠN VAY TIỀN ĐỒNG NHIỀU"'),
    ("Ở quán cà phê vỉa hè, Cường đẩy tờ giấy sang. Bạn bè gọi Cường là Cường Lãi Mềm, vì lúc nào cũng biết chỗ vay lãi thấp. "
     "Cường bảo: ông anh họ bên Nhật cho vay, tính bằng yên, trả góp. Tài hỏi: rẻ thế thật à anh? "
     "Cường cười: rẻ hơn vay tiền đồng nhiều, Tài Bốn Bánh ơi, ký đi là có xe chạy Tết.")),
 dict(k='bignum', short=True, anh=RK, cap=('ICELAND 2008: KRONA MẤT', 'HƠN 50% TRONG 3 THÁNG'), cols=CR,
      value=50, fmt='{:.0f}', unit='%', top='ĐỒNG KRONA ICELAND MẤT GIÁ · THÁNG 8 ĐẾN 11/2008 · LẦN TRƯỚC',
      sub='AFP, Reykjavik 9/9/2018: "the value of the krona tumbled by more than 50 percent"', col=R_,
      say=("Và đây là chuyện có thật. Năm hai nghìn không trăm lẻ tám ở Iceland, một đảo quốc gần Bắc Cực, rất nhiều gia đình cũng vay gắn với yên Nhật và franc Thụy Sĩ, vì lãi thấp. "
           "Theo hãng tin AFP, chỉ từ tháng Tám đến tháng Mười Một năm ấy, đồng krona của họ mất hơn năm mươi phần trăm giá trị. "
           "Khoản lãi rẻ của Tài có giống vậy không, phải xem ba thứ.")),
 dict(k='checklist', anh=HCM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Chữ JPY nhỏ ở góc tờ giấy', V_), ('2. Lương Tài nhận bằng tiền đồng', V_), ('3. Chìa khóa xe cũ của chú Lâm', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, ba chữ J P Y in nhỏ ở góc tờ giấy vay. "
           "Hai, tiền Tài kiếm mỗi ngày là tiền đồng, mỗi cuốc xe một ít. Ba, chiếc chìa khóa xe cũ mà chú Lâm giữ suốt mười tám năm.")),
 # ---- Chương 1
 D3('cf', (LAM, 'noi', 'worried'), (TAI, 'noi', 'smile'), 'TỐI THỨ NĂM · CÀ PHÊ VỈA HÈ', ('"VAY BẰNG YÊN', 'CÒN LƯƠNG CHÁU BẰNG GÌ?"'),
    ("Cường về rồi, chú Lâm bàn bên kéo ghế sang. Chú năm mươi tám tuổi, cả xóm gọi là Lâm Băng Đảo, vì từng làm nhà máy cá ở Iceland gần năm mùa đông. "
     "Chú hỏi: vay bằng yên, còn lương cháu trả bằng gì? Tài đáp: bằng tiền đồng chứ chú. "
     "Chú Lâm im lặng, rồi lấy trong ví ra một chiếc chìa khóa xe cũ: chú giữ cái này từ năm hai nghìn không trăm lẻ tám."), ch='Chương 1 – Iceland, tháng 10/2008'),
 dict(k='giay', cap=('NGÂN HÀNG ICELAND CUỐI 2007', 'TÀI SẢN GẦN 9 LẦN GDP'), cols=CR, moc=True, giay=dict(
        tieu_de='HỆ THỐNG NGÂN HÀNG ICELAND, CUỐI NĂM 2007', so='IMF, Press Release 08/296 ngày 19/11/2008 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Tài sản ngân hàng so với GDP', 'GẦN 900%'), ('Ba ngân hàng lớn nhất chiếm', 'KHOẢNG 85% HỆ THỐNG')]),
      say=("Chú Lâm kể, hồi ấy ngân hàng Iceland lớn đến mức khó tin. Theo Quỹ Tiền tệ Quốc tế, cuối năm hai nghìn không trăm lẻ bảy, tài sản các ngân hàng gần bằng chín lần GDP. "
           "GDP là tổng giá trị hàng hóa dịch vụ cả nước làm ra trong năm. Ba ngân hàng lớn nhất chiếm khoảng tám mươi lăm phần trăm cả hệ thống.")),
 dict(k='giay', cap=('THÁNG 10/2008: BA NGÂN HÀNG', 'SẬP TRONG BA NGÀY'), cols=CR, moc=True, giay=dict(
        tieu_de='ICELAND, THÁNG 10/2008', so='Yale Program on Financial Stability · IMF 19/11/2008 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Landsbanki về tay Nhà nước', '7/10/2008'), ('Glitnir', '8/10/2008'), ('Kaupthing', '9/10/2008')]),
      say=("Rồi tháng Mười năm hai nghìn không trăm lẻ tám, chỉ trong ba ngày, cả ba sụp. Landsbanki về tay Nhà nước ngày mùng bảy, Glitnir ngày mùng tám, Kaupthing ngày mùng chín. "
           "Chính quyền tuyên bố bảo đảm toàn bộ tiền gửi trong nước. Tháng Mười Một, Quỹ Tiền tệ Quốc tế duyệt cho Iceland gói vay khoảng hai phẩy một tỷ đô.")),
 D3('cf', (TAI, 'noi', 'worried'), (LAM, 'noi', 'worried'), 'TỐI THỨ NĂM · CÀ PHÊ VỈA HÈ', ('"CHÚ KHÔNG MẤT TIỀN GỬI', 'CHÚ MẤT Ở KHOẢN VAY"'),
    ("Tài hỏi: ngân hàng sập thì liên quan gì đến xe của chú? Chú Lâm đáp: tiền gửi chú ít, không mất. Cái chú mất là ở khoản vay. "
     "Năm hai nghìn không trăm lẻ sáu, chú vay mua chiếc xe cũ để đi ca đêm ở nhà máy cá. "
     "Người ở ngân hàng gợi ý vay gắn với yên và franc, lãi thấp hơn hẳn vay bằng krona. Chú nghĩ: lãi thấp thì ký thôi."), nguoc=True),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Khi đồng krona rơi', cap=('KRONA MẤT HƠN 50%', 'LẠM PHÁT LÊN 18%'), cols=CR, moc=True, giay=dict(
        tieu_de='ICELAND, THÁNG 8 ĐẾN THÁNG 11/2008', so='AFP 9/9/2018 · IMF 19/11/2008 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Giá trị đồng krona', 'MẤT HƠN 50%'), ('Lạm phát', 'LÊN 18%'), ('Krona trên thị trường nước ngoài', 'MẤT HƠN 70%')]),
      say=("Theo AFP, từ tháng Tám đến tháng Mười Một năm ấy, krona mất hơn năm mươi phần trăm giá trị, lạm phát vọt lên mười tám phần trăm. "
           "Trên thị trường nước ngoài, theo Quỹ Tiền tệ Quốc tế, krona còn mất hơn bảy mươi phần trăm.")),
 dict(k='bars', anh=RK, cap=('CÙNG MỘT KHOẢN VAY YÊN', 'TÍNH RA KRONA GẤP ĐÔI'), cols=CR, moc=True,
      top='DƯ NỢ TÍNH RA KRONA · CÙNG MỘT KHOẢN VAY GẮN YÊN · EM TỰ TÍNH, KRONA MẤT 50% · LẦN TRƯỚC',
      bars=[('Trước khi rơi', 100, V_, '100'), ('Krona mất 50%', 200, R_, '200')],
      say=("Em tự tính. Krona mất một nửa giá trị, thì mỗi đồng yên phải trả bằng gấp đôi số krona trước đó. "
           "Điều này nghĩa là gì với túi tiền anh chị? Chú Lâm chưa trễ kỳ nào, mà dư nợ tính ra krona tăng gần gấp đôi. Lương chú vẫn trả bằng krona, không tăng theo.")),
 D3('nh', (LAM, 'noi', 'worried'), None, 'HỒI ỨC CUỐI 2008 · QUẦY NGÂN HÀNG', ('"CHÚ CHƯA TRỄ KỲ NÀO', 'SAO NỢ LẠI TĂNG?"'),
    ("Chú Lâm nhớ lần ra quầy cuối năm ấy. Chú hỏi: chú chưa trễ kỳ nào, sao nợ lại tăng? "
     "Cô nhân viên chỉ lên bảng tỷ giá: khoản vay gắn với yên và franc, krona rơi thì dư nợ tăng theo. "
     "Tháng sau, chú bán xe, vẫn không đủ trả hết nợ."), nv=True),
 dict(k='giay', cap=('MỘT GIA ĐÌNH ICELAND', 'NỢ MUA NHÀ TĂNG HƠN GẤP ĐÔI'), cols=CR, moc=True, giay=dict(
        tieu_de='MỘT CẶP VỢ CHỒNG Ở ICELAND, AFP KỂ LẠI', so='AFP, Reykjavik 9/9/2018 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Khoản vay mua nhà 40 năm gắn với', 'FRANC THỤY SĨ VÀ YÊN'), ('Mức lệch tỷ giá họ tính chịu được', '30%'), ('Dư nợ sau cú rơi', 'HƠN GẤP ĐÔI, 74 TRIỆU KRONA')]),
      say=("Chuyện ấy không chỉ xảy ra với chú Lâm. Năm hai nghìn không trăm mười tám, AFP gặp một cặp vợ chồng ở Iceland. Khoản vay mua nhà bốn mươi năm của họ gắn với franc Thụy Sĩ và yên Nhật. "
           "Họ từng tính chịu được tỷ giá lệch ba mươi phần trăm. Rồi khoản vay tăng hơn gấp đôi, lên bảy mươi tư triệu krona. Mười năm sau, họ vẫn sống trong nỗi lo mất nhà.")),
 dict(k='giay', cap=('70.000 NGƯỜI ĐÃ KÝ', 'TRÊN 320.000 DÂN'), cols=CR, moc=True, giay=dict(
        tieu_de='VAY GẮN NGOẠI TỆ Ở ICELAND', so='AFP 9/9/2018 (dẫn báo cáo năm 2011) · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Số người đã ký loại vay này', 'KHOẢNG 70.000'), ('Dân số khi ấy', 'KHOẢNG 320.000'), ('Tòa án Tối cao phán trái luật', 'THÁNG 6/2010')]),
      say=("Theo một báo cáo năm hai nghìn không trăm mười một mà AFP dẫn, khoảng bảy mươi nghìn người Iceland đã ký loại vay này, trên dân số khoảng ba trăm hai mươi nghìn. "
           "Em tự tính, cứ khoảng năm người dân thì có hơn một người. Tháng Sáu năm hai nghìn không trăm mười, Tòa án Tối cao Iceland phán vay gắn ngoại tệ là trái luật. "
           "Nhưng phán quyết đến sau gần hai năm, khi nhiều nhà đã bán xe, bán nhà.")),
 D3('pk', (ME, 'noi', 'worried'), (TAI, 'noi', 'worried'), 'TỐI THỨ SÁU · NHÀ TÀI', ('"MẸ KHÔNG BIẾT YÊN VỚI ĐÔ', 'MẸ CHỈ BIẾT CON KIẾM TIỀN ĐỒNG"'),
    ("Tối thứ Sáu, Tài về kể với mẹ. Mẹ hỏi: thế con định ký không? Tài gãi đầu: anh Cường bảo lãi thấp, không vay thì phí. "
     "Mẹ lấy cuốn sổ ghi tiền chợ ra: mẹ không biết yên với đô, mẹ chỉ biết con kiếm tiền đồng.")),
 D3('nh', (TAI, 'noi', 'worried'), None, 'SÁNG THỨ BẢY · QUẦY GIAO DỊCH', ('"NGÂN HÀNG KHÔNG CHO CÁ NHÂN', 'VAY NGOẠI TỆ MUA XE"'),
    ("Sáng thứ Bảy, trước giờ hẹn ký, Tài ghé ngân hàng gần nhà: em muốn vay bằng yên hoặc đô để mua xe cho lãi thấp. "
     "Chị nhân viên lắc đầu: ngân hàng không cho cá nhân vay ngoại tệ để mua xe đâu em, chỉ vay bằng tiền đồng thôi. Tài cầm tờ giấy của Cường, bắt đầu thấy lạ."), nv=True),
 dict(k='call', cap=('"ANH ƠI, EM CÓ NÊN', 'KÝ TỜ GIẤY NÀY KHÔNG?"'), cols=CC, moc=True, call=dict(ten='Tài', phu='Đang gọi', mau=G_, loi=[
        'Em định vay bằng yên để mua xe', 'Ngân hàng bảo không cho vay ngoại tệ', 'Chiều nay em qua anh được không?']),
      say=("Trưa đó, Tài gọi cho em: anh ơi, em định vay bằng yên để mua xe, ngân hàng lại bảo không cho vay ngoại tệ, em có nên ký không? "
           "Em hẹn Tài chiều qua văn phòng, mang theo tờ giấy, rủ cả chú Lâm.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (TAI, 'noi', 'worried'), 'CHIỀU THỨ BẢY · VĂN PHÒNG', ('"LÃI HAI PHẦN TRĂM', 'SAO LẠI ĐẮT HẢ ANH?"'),
    ("Chiều thứ Bảy, Tài và chú Lâm đến văn phòng em. Tài hỏi ngay: lãi hai phần trăm, sao lại đắt hả anh? "
     "Em bảo Tài: mình ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (TAI, 'noi', 'worried'), 'CHI TIẾT 1 · CHỮ JPY', ('CHI TIẾT 1: NỢ TÍNH BẰNG YÊN', 'ĐI THEO TỶ GIÁ MỖI NGÀY'),
    ("Chi tiết một, ba chữ J P Y ở góc tờ giấy, tức đồng yên Nhật. Nghĩa là khoản nợ của Tài không đứng yên bằng tiền đồng, mà đi theo tỷ giá yên mỗi ngày. "
     "Lãi hai phần trăm là phần ai cũng nhìn thấy. Phần không ai ghi ra là tỷ giá."), nguoc=True),
 dict(k='giay', cap=('GIẢ ĐỊNH: XE 500 TRIỆU', 'VAY HẾT BẰNG YÊN, LÃI 2%'), cols=CC, moc=True, giay=dict(
        tieu_de='KHOẢN VAY MUA XE CỦA TÀI (GIẢ ĐỊNH)', so='Số giả định để soi, em không đoán tỷ giá', dau='EM TÍNH', dieu=[
        ('Khoản vay quy ra tiền đồng', '500 TRIỆU'), ('Lãi giả định mỗi năm', '2%, KHOẢNG 10 TRIỆU'), ('Nếu yên lên 10% so với đồng', 'DƯ NỢ THÀNH 550 TRIỆU')]),
      say=("Em tự tính với số giả định, em không đoán tỷ giá. Xe năm trăm triệu đồng, vay hết bằng yên, lãi hai phần trăm mỗi năm là khoảng mười triệu. "
           "Nhưng nếu đồng yên lên mười phần trăm so với tiền đồng, dư nợ thành năm trăm năm mươi triệu. Riêng tỷ giá đã cộng thêm năm mươi triệu, gấp năm lần tiền lãi một năm.")),
 D3('vp', ('huy', 'chitay', 'smile'), (TAI, 'noi', 'worried'), 'CHI TIẾT 2 · LƯƠNG TIỀN ĐỒNG', ('CHI TIẾT 2: KIẾM MỘT ĐỒNG', 'TRẢ NỢ BẰNG ĐỒNG KHÁC'),
    ("Chi tiết hai, tiền Tài kiếm là tiền đồng, mỗi cuốc xe một ít. Chú Lâm năm ấy cũng thế: nhận lương krona, trả nợ theo yên và franc. "
     "Khi hai đồng tiền tách nhau ra, phần lệch ấy rơi vào người đi vay. Tài hỏi: vậy nếu yên rẻ đi thì em lời à? "
     "Em đáp: có thể, nhưng đó là đặt cược vào tỷ giá, không phải mua xe nữa."), nguoc=True),
 dict(k='giay', cap=('Ở VIỆT NAM: CÁ NHÂN VAY', 'NGOẠI TỆ MUA XE KHÔNG CÓ'), cols=CC, moc=True, giay=dict(
        tieu_de='CHO VAY BẰNG NGOẠI TỆ Ở VIỆT NAM', so='Thông tư 24/2015/TT-NHNN, Điều 3 (bản hợp nhất 06/VBHN-NHNN ngày 11/1/2019)', dau='TIN THẬT', dieu=[
        ('Nhu cầu được xem xét cho vay', 'NHẬP KHẨU, XUẤT KHẨU, ĐẦU TƯ RA NGOÀI'), ('Cá nhân vay mua xe, mua nhà', 'KHÔNG CÓ TRONG DANH SÁCH')]),
      say=("Còn ở mình, có Thông tư hai mươi tư năm hai nghìn không trăm mười lăm của Ngân hàng Nhà nước. Theo đó, ngân hàng chỉ được xem xét cho vay ngoại tệ cho vài nhu cầu như nhập khẩu, xuất khẩu, đầu tư ra nước ngoài. "
           "Cá nhân vay mua xe, mua nhà không có trong danh sách. "
           "Vậy một lời mời vay bằng đô, bằng yên để mua xe, không đến từ quầy ngân hàng, là lúc phải dừng lại hỏi kỹ.")),
 D3('vp', ('huy', 'chitay', 'smile'), (LAM, 'noi', 'worried'), 'CHI TIẾT 3 · CHIẾC CHÌA KHÓA', ('CHI TIẾT 3: CHIẾC XE MUA', 'BẰNG KHOẢN VAY LÃI RẺ NHẤT'),
    ("Chi tiết ba, chiếc chìa khóa chú Lâm giữ suốt mười tám năm. Chiếc xe ấy chú mua bằng khoản vay lãi rẻ nhất mà chú từng có. "
     "Rồi chú phải bán nó, mà vẫn chưa trả hết nợ. Chú Lâm nói với Tài: chú giữ cái chìa để nhớ, lãi thấp chưa chắc là rẻ."), nguoc=True),
 # ---- Chương 4
 dict(k='checklist', ch='Chương 4 – Bài học cho túi tiền', anh=HCM, cap=('4 ĐIỀU TRƯỚC KHI KÝ', 'MỘT KHOẢN VAY LÃI THẤP'), cols=CC, moc=True,
      items=[('1. Vay bằng tiền mình kiếm được', G_), ('2. Lãi thấp chưa chắc rẻ', G_), ('3. Tỷ giá lệch 10% thì sao?', G_), ('4. Ai cho vay, có được phép?', G_)],
      say=("Bốn điều trước khi ký một khoản vay lãi thấp. Một, vay bằng chính đồng tiền mình kiếm được. "
           "Hai, lãi thấp chưa chắc rẻ, vì chi phí thật gồm cả lãi lẫn tỷ giá. "
           "Ba, tự hỏi: nếu tỷ giá lệch mười phần trăm thì nợ thành bao nhiêu, nhà mình có trả nổi không. "
           "Bốn, hỏi rõ ai cho vay, có được phép không, giấy ghi đồng tiền gì.")),
 dict(k='cards', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO CHIẾC XE CỦA TÀI'), cols=CC, moc=True,
      cards=[('KÝ GIẤY VAY BẰNG YÊN', 'Lãi thấp nhất', 'Nợ đi theo tỷ giá yên'), ('VAY TIỀN ĐỒNG Ở NGÂN HÀNG', 'Lãi cao hơn', 'Không lệch theo tỷ giá'), ('GOM THÊM MỘT NĂM', 'Không nợ thêm', 'Chưa có xe ngay')],
      say=("Tài có ba con đường, em không chọn thay. Một, ký giấy vay bằng yên, lãi thấp nhất, nhưng nợ đi theo tỷ giá. "
           "Hai, vay tiền đồng ở ngân hàng, lãi cao hơn, nhưng nợ không lệch theo tỷ giá. Ba, gom thêm một năm, mua xe nhỏ hơn, chưa có xe ngay.")),
 dict(k='chat', cap=('"EM KIẾM TIỀN ĐỒNG', 'EM VAY TIỀN ĐỒNG THÔI"'), cols=CC, moc=True, chat=dict(ten='Cường Lãi Mềm', tv='Đang hoạt động', gio='18:20', mau=G_, msgs=[
        ('me', 'Anh Cường ơi, em chưa ký giấy vay yên đâu'),
        ('Cường Lãi Mềm', 'Lãi rẻ thế mà chê à?'),
        ('me', 'Em kiếm tiền đồng, em vay tiền đồng thôi anh')]),
      say=("Tối đó, Tài nhắn Cường: em chưa ký giấy vay yên đâu. Cường hỏi lại: lãi rẻ thế mà chê à? "
           "Tài trả lời: em kiếm tiền đồng, em vay tiền đồng thôi anh.")),
 D3('cf', (CUONG, 'noi', 'worried'), (TAI, 'noi', 'relief'), 'SÁNG CHỦ NHẬT · CÀ PHÊ VỈA HÈ', ('"ANH CŨNG CHƯA TỪNG', 'TÍNH ĐẾN TỶ GIÁ"'),
    ("Sáng Chủ nhật, Cường ra quán, ngồi đọc lại tờ giấy. Cường bảo: anh cũng chưa từng tính đến tỷ giá, anh chỉ nhìn chữ hai phần trăm. "
     "Cường gập tờ giấy lại, cất vào túi.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'NỢ VÀ LƯƠNG CÙNG ĐỒNG TIỀN?'), cols=CC, moc=True,
      items=[('A. Nợ và lương cùng tiền đồng', G_), ('B. Nợ và lương cùng ngoại tệ', V_), ('C. Nợ ngoại tệ, lương tiền đồng', R_)],
      say=("Phép thử cho nhà mình. Lấy khoản nợ lớn nhất ra, xem nó tính bằng đồng tiền nào, rồi so với đồng tiền nhà mình kiếm được. "
           "A, nợ và thu nhập cùng tiền đồng. B, nợ và thu nhập cùng một ngoại tệ. C, nợ ngoại tệ mà thu nhập tiền đồng.")),
 D3('pk', (ME, 'noi', 'relief'), (TAI, 'noi', 'smile'), 'KẾT · TỐI CHỦ NHẬT · NHÀ TÀI', ('CHIẾC CHÌA KHÓA CŨ', 'TREO CẠNH CUỐN SỔ CỦA MẸ'),
    ("Tối Chủ nhật, chú Lâm sang nhà, tặng Tài chiếc chìa khóa cũ. Tài treo nó cạnh cuốn sổ chợ của mẹ. "
     "Mẹ hỏi chìa khóa xe nào. Tài cười: xe của một bài học, mẹ ạ."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'NỢ TÍNH BẰNG ĐỒNG TIỀN NÀO?'), cols=CC,
      say=("Khoản nợ lớn nhất nhà anh chị đang tính bằng đồng tiền nào, có cùng đồng tiền anh chị kiếm được không? "
           "A, cùng tiền đồng. B, cùng một ngoại tệ. Hay C, nợ ngoại tệ mà thu nhập tiền đồng? Nếu là C, anh chị sẽ hỏi người cho vay câu gì trước khi ký?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Iceland 2008: Krona Mất Hơn 50%, Nợ Vay Yên Gấp 2 – Lãi Rẻ?'
MT = ("Iceland 2008: tháng 10/2008 ba ngân hàng lớn Landsbanki, Glitnir, Kaupthing lần lượt sụp trong ba ngày. Từ tháng 8 đến 11/2008, đồng krona mất hơn 50% giá trị; nhiều gia đình vay gắn với yên Nhật, franc Thụy Sĩ vì lãi thấp thấy dư nợ tính ra krona tăng gần gấp đôi. "
      "Tài, 27 tuổi, chạy xe công nghệ ở Sài Gòn, được rủ vay mua xe tính bằng yên, lãi chỉ 2%. Chú Lâm, người từng làm nhà máy cá ở Iceland, kể lại chuyện năm ấy. "
      "Ba chữ nhỏ trên tờ giấy, đồng tiền Tài kiếm mỗi ngày và một chiếc chìa khóa xe cũ: Huy Nguyễn ghép ba chi tiết, rút 4 điều trước khi ký một khoản vay lãi thấp, và một phép thử 5 phút. "
      "Video không dự đoán tỷ giá, không gợi ý mua bán; xe 500 triệu, lãi 2%, yên lên 10% là ví dụ giả định.\n\n"
      "Nguồn số liệu:\n"
      "• IMF, Press Release No. 08/296 (19/11/2008): duyệt gói Stand-By khoảng 2,1 tỷ USD cho Iceland; ba ngân hàng chính chiếm khoảng 85% hệ thống đã sụp; tài sản ngân hàng gần 900% GDP cuối 2007; krona mất hơn 70% trên thị trường nước ngoài\n"
      "• Yale Program on Financial Stability (hồ sơ Iceland: Landsbanki restructuring 2008): Landsbanki về tay Nhà nước 7/10/2008, Glitnir 8/10, Kaupthing 9/10/2008; bảo đảm toàn bộ tiền gửi trong nước\n"
      "• AFP, Reykjavik 9/9/2018 (\"Our mortgage doubled\"): krona mất hơn 50% giá trị từ tháng 8 đến 11/2008, lạm phát lên 18%; một gia đình vay mua nhà 40 năm gắn franc Thụy Sĩ và yên, từng tính chịu được biến động 30%, khoản vay tăng hơn gấp đôi lên 74 triệu krona; "
      "tháng 6/2010 Tòa án Tối cao phán vay gắn ngoại tệ là trái luật; báo cáo năm 2011: khoảng 70.000 người (dân số 320.000) đã ký loại vay này\n"
      "• Thông tư 24/2015/TT-NHNN ngày 8/12/2015 (bản hợp nhất 06/VBHN-NHNN ngày 11/1/2019), Điều 3: các nhu cầu được xem xét cho vay bằng ngoại tệ (nhập khẩu, xuất khẩu, nhập xăng dầu theo hạn mức, đầu tư ra nước ngoài)\n"
      "• Em tự tính: krona mất 50% → mỗi đồng ngoại tệ tốn gấp 2 lần số krona; 70.000 ÷ 320.000 ≈ 22%; giả định 500 triệu × 2% ≈ 10 triệu lãi mỗi năm; yên lên 10% → dư nợ 550 triệu, tăng 50 triệu, bằng tiền lãi 5 năm. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Lãi suất, tỷ giá, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Bài học tiền bạc', ngay='', gio_goi_y='', gio='', nhac='lofi', can_duyet='Kho dự phòng – tải riêng tư, chưa hẹn',
    du_phong='KHO DỰ PHÒNG (không hẹn giờ). Trước khi đăng kiểm lại: Thông tư 24/2015/TT-NHNN về cho vay ngoại tệ còn hiệu lực và chưa bị thay (cảnh "Ở Việt Nam: cá nhân vay ngoại tệ mua xe")',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Iceland 2008', 'khủng hoảng Iceland', 'vay ngoại tệ', 'vay bằng yên', 'rủi ro tỷ giá', 'đồng krona', 'lãi thấp có rẻ không', 'vay mua xe', 'bài học tiền bạc', 'chứng khoán Huy Nguyễn'],
    bia_hook=['ĐANG TRẢ ĐỀU', 'NỢ VẪN X2???'], badge='ICELAND, 10/2008', bia_anh=RK,
    bia_hook_b=['3 NGÂN HÀNG', 'SẬP 3 NGÀY'], badge_b='TÀI SẢN 9 LẦN GDP',
    bia_hook_c=['VAY BẰNG YÊN', 'LƯƠNG ĐỒNG?'], badge_c='LÃI THẤP CÓ RẺ?',
    reel_hook='ICELAND 2008: KRONA MẤT HƠN 50%|NỢ VAY YÊN GẦN GẤP ĐÔI???',
    fb_post=("Iceland 2008: ba ngân hàng lớn sụp trong ba ngày (7–9/10/2008). Từ tháng 8 đến 11/2008, đồng krona mất hơn 50% giá trị (AFP).\n"
             "👉 Nhiều gia đình vay gắn yên Nhật, franc Thụy Sĩ vì lãi thấp – dư nợ tính ra krona tăng gần gấp đôi\n👉 Một chàng trai Sài Gòn được rủ vay mua xe bằng yên, lãi chỉ 2% – có nên ký?\n"
             "4 điều trước khi ký một khoản vay lãi thấp, và một phép thử 5 phút.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Kho dự phòng: ICELAND 2008, VAY NGOẠI TỆ LÃI THẤP, KRONA MẤT HƠN 50%% (21/12/2026). %d cảnh 3D.\n" % n3 +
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
