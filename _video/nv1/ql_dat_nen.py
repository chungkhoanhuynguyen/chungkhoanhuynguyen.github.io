# -*- coding: utf-8 -*-
# NV1 2/12/2026 00:36 – VIDEO DÀI kênh chính "8.350 nền chào bán, chỉ 116 nền có người mua: đất để không từ 2027 tốn gì?"
# Lý do chọn: xu_huong tuần tới 1/12: "3 luật mới từ 2027: thay đổi tiền, nhà, đất" ~348 nghìn view (top 1 tuần), "Tiền mặt lên ngôi... BĐS đóng băng" ~209 nghìn;
#   luật sửa 3 luật thuế (20/11/2026) + Luật Đất đai sửa đổi (21/11/2026) vừa thông qua; huong_noi_dung_2711 đề "vay tiền mua đất: trả lãi bao nhiêu, ai đang cắt lỗ".
#   Không trùng 7 ngày (CH0112DG đấu giá đất – góc khác: đấu giá/cọc; CH0312TS nhà đất thanh khoản – góc khác: tiền mặt khẩn cấp).
# Nguồn: subagent mở trang gốc 2/12/2026 – xem MT. Ý chưa xác minh KHÔNG đưa vào lời: biểu thuế đất ở 0,03/0,07/0,15%; đất ở hộ dân để trống có thuộc "đất bỏ hoang" không (lời nói rõ là CHƯA có văn bản).
# Tâm, Hạnh, ông Bảy, chú Sáu là nhân vật hư cấu; mọi số nhà Tâm là giả định (ghi trên giấy "VÍ DỤ GIẢ ĐỊNH").
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261202_0100'
KEY = 'CH0412DN'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('8.350 NỀN CHÀO BÁN', 'CHỈ 116 NỀN CÓ NGƯỜI MUA'), cols=CC, noti=dict(gio='21:10', ngay='Thứ Sáu 27/11', items=[
        ('Tin tức', 'Tóm tắt theo VnExpress · 8/11/2026', 'Quý III: 8.350 nền đất chào bán ở phía Nam, chỉ 116 nền có người mua', V_),
        ('Zalo', 'Nhóm Đất nền vùng ven', 'Lô bên cạnh hạ giá 200 triệu, vẫn chưa ai hỏi', R_)]),
      say=("Anh chị có mảnh đất nào cắm biển bán mãi mà chưa ai hỏi không? "
           "Tối thứ Sáu, anh Tâm đọc được tin: quý ba năm nay, phía Nam có tám nghìn ba trăm năm mươi nền đất chào bán, chỉ một trăm mười sáu nền có người mua. "
           "Nhóm Zalo đất nền thì báo lô bên cạnh vừa hạ giá hai trăm triệu, vẫn chưa ai gọi.")),
 dict(k='bignum', short=True, anh=HCM, cap=('CỨ 100 NỀN RAO BÁN', 'CHƯA TỚI 2 NỀN BÁN ĐƯỢC'), cols=CR,
      value=1.4, fmt='{:,.1f}', unit='%', top='TỶ LỆ ĐẤT NỀN BÁN ĐƯỢC, PHÍA NAM QUÝ III/2026 · DKRA, THEO VNEXPRESS 8/11/2026',
      sub='116 nền bán được trên 8.350 nền chào bán', col=R_,
      say=("Nghĩa là cứ một trăm nền rao bán, chưa tới hai nền bán được. Và giờ, đất để không còn có thể bị đánh thuế. "
           "Vậy mảnh đất để không đang lấy đi bao nhiêu tiền của nhà mình mỗi tháng? Cuối phim em gửi anh chị một phép thử, tự tính được trong năm phút.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'worried'), 'TỐI THỨ SÁU · PHÒNG KHÁCH', ('TẤM BIỂN CẮM 8 THÁNG', 'CHƯA AI GỌI'),
    ("Em, Huy Nguyễn, kể chuyện anh Tâm. Nhân vật hư cấu, số liệu thật. Tâm bốn mươi hai tuổi, làm kế toán, vợ là chị Hạnh dạy tiểu học. "
     "Tấm biển chính chủ cần bán gấp đã cắm trên lô đất của anh tám tháng. Hạnh hỏi: hay mình hạ thêm giá? Tâm im lặng, không trả lời.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tấm biển cắm 8 tháng', V_), ('2. Tờ thông báo thuế đất', V_), ('3. Câu của ông Bảy', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, tấm biển cần bán gấp cắm tám tháng. "
           "Hai, tờ thông báo thuế đất mỏng dính kẹp trong sổ đỏ. Ba, câu ông Bảy, bố vợ anh, hay nói.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Lô đất 1,5 tỷ và khoản vay', short=True, cap=('MUA 1,5 TỶ, VAY 600 TRIỆU', 'LÃI 5 TRIỆU MỖI THÁNG'), cols=CR, moc=True, giay=dict(
        tieu_de='SỔ TAY NHÀ TÂM (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · lãi vay giả định 10% mỗi năm', dau='VÍ DỤ', dieu=[
        ('Mua lô 100 m² năm 2021', '1,5 TỶ'), ('Trong đó vay ngân hàng', '600 TRIỆU'), ('Tiền lãi mỗi tháng', '5 TRIỆU'), ('Đang rao bán', '1,3 TỶ')]),
      say=("Em giả định sổ tay nhà Tâm thế này. Năm hai nghìn không trăm hai mươi mốt, anh mua một lô đất nền một trăm mét vuông ở vùng ven giá một tỷ rưỡi, trong đó vay ngân hàng sáu trăm triệu. "
           "Mỗi tháng anh trả khoảng năm triệu đồng tiền lãi, với lãi suất em giả định mười phần trăm mỗi năm. "
           "Giờ anh rao bán một tỷ ba trăm triệu.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'dienthoai', 'worried'), 'PHÒNG KHÁCH · HẠNH TÍNH THỬ', ('5 NĂM TRẢ LÃI', 'KHOẢNG 300 TRIỆU'),
    ("Hạnh lấy máy tính bấm thử: mỗi năm sáu mươi triệu tiền lãi, năm năm là khoảng ba trăm triệu. "
     "Chị nói khẽ: tiền lãi đã bằng hai mươi tháng lương của em. Tâm đáp rằng đất rồi sẽ lên, chỉ là chưa đến lúc."), nguoc=True),
 dict(k='noti', cap=('MUA 1,3 TỶ, CHỊU LỖ 300 TRIỆU', 'VẪN CHƯA BÁN ĐƯỢC'), cols=CR, moc=True, noti=dict(gio='22:05', ngay='Thứ Sáu 27/11', items=[
        ('Tin tức', 'Tóm tắt theo VnExpress · 8/11/2026', 'Lô đất mua năm 2019 giá 1,3 tỷ, chủ chịu lỗ 300 triệu vẫn chưa có giao dịch', R_),
        ('Tin tức', 'Khảo sát Batdongsan, theo VnExpress', 'Giao dịch đất nền quý III giảm 81% so với quý trước', V_)]),
      say=("Theo VnExpress, một chủ đất ở vùng Long An chấp nhận lỗ ba trăm triệu mà vẫn chưa bán được lô đất mua năm hai nghìn không trăm mười chín. Một khảo sát khác cho thấy giao dịch đất nền quý ba giảm tám mươi mốt phần trăm so với quý trước.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'SÁNG THỨ BẢY · QUÁN NƯỚC', ('"ĐẤT KHÔNG ĂN KHÔNG UỐNG', 'THÌ KHÔNG MẤT ĐI ĐÂU"'),
    ("Sáng thứ Bảy, Tâm ra quán nước với ông Bảy, bố vợ anh. Nghe con rể kể, ông cười: đất không ăn không uống thì không mất đi đâu, cứ để đó. "
     "Tâm gật đầu cho yên lòng, nhưng điện thoại anh vừa rung một tin về thuế mới.")),
 # ---- Chương 2
 dict(k='noti', ch='Chương 2 – Thuế mới cho đất bỏ hoang', cap=('ĐẤT BỎ HOANG: THUẾ 0,2%', 'TỪ 1/7/2027'), cols=CC, moc=True, noti=dict(gio='09:00', ngay='Thứ Bảy 28/11', items=[
        ('Tin tức', 'Tóm tắt theo Đại biểu Nhân dân · 20/11/2026', 'Đất bỏ hoang: mỗi năm nộp 0,2% theo bảng giá nhà nước, tính chung cả mảnh', V_),
        ('Tin tức', 'Tóm tắt theo Báo Lâm Đồng · 20/11/2026', 'Mức 0,2% với đất bỏ hoang có hiệu lực từ 1/7/2027', G_)]),
      say=("Tin ấy là thật. Ngày hai mươi tháng mười một, Quốc hội sửa một số luật thuế, trong đó có Luật Thuế sử dụng đất phi nông nghiệp. Đó là khoản thuế hằng năm với đất ở và các loại đất phi nông nghiệp khác. "
           "Từ ngày một tháng bảy năm sau, đất bỏ hoang, không đưa vào sử dụng, mỗi năm nộp không phẩy hai phần trăm giá trị tính theo bảng giá nhà nước. "
           "Cả mảnh đất tính chung một mức, không chia phần thuế thấp, phần thuế cao.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TRƯA THỨ BẢY · PHÒNG KHÁCH', ('"ĐẤT MÌNH ĐỂ KHÔNG', 'THẾ LÀ BỊ ĐÁNH THUẾ À?"'),
    ("Hạnh đọc xong thì hoảng: đất nhà mình để không từ năm hai nghìn không trăm hai mươi mốt, thế là bị đánh thuế à? "
     "Tâm cũng lo. Anh nghĩ đến việc hạ thêm một trăm triệu, bán cho xong trước tháng bảy năm sau.")),
 dict(k='cards', anh=HN, cap=('3 MỐC CẦN NHỚ', 'KHÔNG PHẢI TẤT CẢ TỪ 2027'), cols=CC, moc=True,
      cards=[('1/1/2027', 'Luật sửa 3 luật thuế', 'Có hiệu lực chung'), ('1/7/2027', 'Thuế 0,2% đất bỏ hoang', 'Bắt đầu áp dụng'), ('1/1/2028', 'Bảng giá đất tính thuế', 'Ổn định 3 năm')],
      say=("Nhưng anh chị nhớ giúp em ba mốc, vì không phải mọi thứ đều bắt đầu ngay. Luật có hiệu lực từ đầu năm hai nghìn không trăm hai mươi bảy, thuế đất bỏ hoang từ ngày một tháng bảy. "
           "Còn bảng giá đất mới dùng để tính thuế áp dụng từ đầu năm hai nghìn không trăm hai mươi tám. "
           "Bảng giá đất là giá nhà nước công bố cho từng con đường, dùng để tính thuế, khác với giá mua bán ngoài thị trường.")),
 dict(k='bignum', anh=HCM, cap=('ĐẤT NHÀ TÂM CÓ PHẢI', '"ĐẤT BỎ HOANG"? CHƯA CHẮC'), cols=CC,
      value=0.2, fmt='{:,.1f}', unit='%', top='THUẾ SUẤT ĐẤT BỎ HOANG · ĐỐI TƯỢNG XÁC ĐỊNH THEO PHÁP LUẬT ĐẤT ĐAI',
      sub='Chưa có văn bản nói rõ đất ở của hộ dân để trống có thuộc diện này', col=V_,
      say=("Nhưng khoan đã: luật ghi việc xác định đất bỏ hoang làm theo pháp luật về đất đai. "
           "Em chưa thấy văn bản nào nói đất ở của hộ gia đình để trống chắc chắn thuộc diện này. Chưa nên hoảng mà bán tháo, cũng chưa nên coi như không liên quan.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Tính thử: thuế ăn bao nhiêu, lãi ăn bao nhiêu', short=True, cap=('THUẾ 0,2%: 2 TRIỆU MỖI NĂM', 'LÃI VAY: 60 TRIỆU MỖI NĂM'), cols=CR, moc=True, giay=dict(
        tieu_de='PHÉP TÍNH CỦA TÂM (VÍ DỤ GIẢ ĐỊNH)', so='Giá tính thuế giả định 10 triệu/m² · lãi vay giả định 10% mỗi năm', dau='VÍ DỤ', dieu=[
        ('100 m² × 10 triệu', 'GIÁ TÍNH THUẾ 1 TỶ'), ('Nếu bị tính bỏ hoang, 0,2%', '2 TRIỆU MỖI NĂM'), ('Lãi 600 triệu vay', '60 TRIỆU MỖI NĂM'), ('Lãi so với thuế', 'GẤP 30 LẦN')]),
      say=("Em tính thử. Giả định bảng giá nơi ấy mười triệu đồng một mét vuông, một trăm mét vuông là một tỷ đồng giá tính thuế. Bảng giá nhà nước thường thấp hơn giá mua bán ngoài thị trường. "
           "Nếu đất bị xác định là bỏ hoang, không phẩy hai phần trăm của một tỷ là hai triệu đồng mỗi năm. "
           "Còn tiền lãi khoản vay sáu trăm triệu là sáu mươi triệu đồng mỗi năm, gấp ba mươi lần.")),
 dict(k='bars', anh=HCM, cap=('THUẾ 2 TRIỆU', 'LÃI VAY 60 TRIỆU'), cols=CR, moc=True,
      top='MỖI NĂM, TRIỆU ĐỒNG · VÍ DỤ GIẢ ĐỊNH, EM TỰ TÍNH',
      bars=[('Thuế 0,2%/năm', 2, V_, '2 triệu'), ('Lãi vay/năm', 60, R_, '60 triệu')],
      say=("Đặt hai con số cạnh nhau: hai triệu tiền thuế mỗi năm, và sáu mươi triệu tiền lãi mỗi năm, tức năm triệu mỗi tháng, dù đất có ai hỏi mua hay không.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'TỐI THỨ BẢY · PHÒNG KHÁCH', ('TÂM NHÌN TỜ GIẤY', 'RẤT LÂU'),
    ("Tâm nhìn tờ giấy rất lâu, không nói gì. Hạnh hỏi: thế bán đi thì có mất gì nữa không? "
     "Tâm lục ra một điều luật anh từng lướt qua, rồi đọc to cho vợ nghe.")),
 dict(k='giay', cap=('BÁN ĐẤT: THUẾ 2% GIÁ BÁN', 'LỖ VẪN NỘP'), cols=CR, moc=True, giay=dict(
        tieu_de='THUẾ KHI BÁN NHÀ ĐẤT · LUẬT THUẾ TNCN 109/2025/QH15', so='Thanh Niên 21/5/2026', dau='TIN THẬT', dieu=[
        ('Thuế khi bán', '2% GIÁ BÁN'), ('Tính trên tiền lời?', 'KHÔNG'), ('Giá hợp đồng thấp hơn bảng giá', 'TÍNH THEO BẢNG GIÁ'), ('Ví dụ bán 1,2 tỷ', 'THUẾ 24 TRIỆU')]),
      say=("Theo Luật Thuế thu nhập cá nhân, bán nhà đất thì nộp thuế hai phần trăm trên giá bán, không phải trên tiền lời. "
           "Nếu giá ghi trong hợp đồng thấp hơn bảng giá đất, thì lấy bảng giá để tính. "
           "Nghĩa là Tâm hạ giá bán một tỷ hai trăm triệu, chịu lỗ, vẫn phải nộp khoảng hai mươi tư triệu đồng thuế.")),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Lần trước: bảng giá đất năm 2024', cap=('"CHÚ RÚT HỒ SƠ', 'VÌ TIỀN TĂNG HƠN 10 LẦN"'), cols=CC, moc=True, call=dict(ten='Chú Sáu (Củ Chi)', phu='Đang gọi', mau=V_, loi=[
        'Năm ngoái chú xin lên thổ cư', 'Thông báo tiền nộp tăng hơn 10 lần', 'Chú rút hồ sơ, để đó']),
      say=("Tâm gọi chú Sáu ở Củ Chi, cũng là nhân vật hư cấu. Chú kể: đầu năm ngoái chú xin đổi đất vườn thành đất ở, phải nộp cho nhà nước một khoản gọi là tiền sử dụng đất. "
           "Thông báo tiền nộp tăng hơn mười lần so với bảng giá cũ, chú đành rút hồ sơ, để đó.")),
 dict(k='giay', short=True, cap=('91 TRIỆU THÀNH 1,1 TỶ', 'KHI BẢNG GIÁ ĐẤT ĐỔI'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (BẢNG GIÁ ĐẤT TP.HCM 31/10/2024)', so='Tuổi Trẻ 22/10/2024 · Thanh Niên 25/4/2025', dau='LẦN TRƯỚC', dieu=[
        ('Giá cao nhất, trung tâm', '162 LÊN 687 TRIỆU/M²'), ('Củ Chi: hồ sơ lên thổ cư', 'HƠN 800, GẦN 400 RÚT'), ('Một thửa 91 m²', '91 TRIỆU LÊN HƠN 1,1 TỶ')]),
      say=("Lần trước là cuối tháng mười năm hai nghìn không trăm hai mươi tư, khi Thành phố Hồ Chí Minh áp dụng bảng giá đất mới. "
           "Mức cao nhất ở trung tâm lên sáu trăm tám mươi bảy triệu đồng một mét vuông, gấp khoảng bốn lần trước. "
           "Ở Củ Chi, hơn tám trăm hồ sơ xin lên đất ở thì gần bốn trăm hồ sơ bị rút. "
           "Một thửa chín mươi mốt mét vuông, bảng giá cũ phải nộp chín mươi mốt triệu, đã nhận thông báo hơn một tỷ một trăm triệu.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: bảng giá đất sắp đổi', V_), ('Giống: phải tính lại chi phí', V_), ('Khác: còn hơn nửa năm', G_), ('Khác: giá giao dịch đang giảm', G_)],
      say=("So với lần trước, hai điểm giống: bảng giá đất lại sắp đổi, và người giữ đất phải tính lại chi phí. "
           "Hai điểm khác: lần này còn khoảng bảy tháng trước mốc thuế đất bỏ hoang, và hơn một năm trước khi bảng giá mới áp dụng. Còn giá mua bán thật thì đang giảm: một chuyên gia về giá đất nói với báo Thanh Niên là giảm hai mươi lăm đến hai mươi bảy phần trăm. "
           "Khác, không có nghĩa là không tốn tiền.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU CHỦ NHẬT · VĂN PHÒNG', ('"CÓ NÊN BÁN GẤP', 'TRƯỚC THÁNG 7/2027?"'),
    ("Chiều Chủ nhật, Tâm ghé văn phòng em. Anh hỏi: có nên hạ giá, bán gấp trước tháng bảy năm sau không? "
     "Em bảo anh khoan quyết, cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · TẤM BIỂN', ('CHI TIẾT 1: TẤM BIỂN', 'CẢ THỊ TRƯỜNG ĐANG CHẬM'),
    ("Chi tiết một, tấm biển cắm tám tháng. Khi cứ một trăm nền chào bán chưa tới hai nền có người mua, lô đất không ai gọi chưa chắc vì lô ấy xấu. "
     "Cả thị trường đang chậm. Hạ giá vì hoảng, không dựa trên giá giao dịch thật, chưa chắc đã có người mua."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 2 · TỜ THÔNG BÁO THUẾ', ('CHI TIẾT 2: TỜ THUẾ', 'THUẾ NHỎ, LÃI MỚI LỚN'),
    ("Chi tiết hai, tờ thông báo thuế đất mỏng dính kẹp trong sổ đỏ. Thuế không đáng sợ như cái tít báo: trong ví dụ của anh, kể cả khi bị tính không phẩy hai phần trăm, cũng khoảng hai triệu mỗi năm. "
     "Đặt cạnh sáu mươi triệu tiền lãi, đó mới là con số cần nhìn.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · CÂU CỦA ÔNG BẢY', ('CHI TIẾT 3: ĐẤT KHÔNG ĂN', 'NHƯNG KHOẢN VAY THÌ ĂN'),
    ("Chi tiết ba, câu của ông Bảy: đất không ăn không uống. Câu ấy đúng với người mua đất bằng tiền nhàn rỗi. "
     "Nhưng với người vay để mua, đất không ăn, còn khoản vay thì ăn đều năm triệu mỗi tháng."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'KHÔNG PHẢI THUẾ, MÀ LÀ VAY'), cols=CC, moc=True,
      items=[('Cả thị trường đang chậm', V_), ('Thuế 0,2% nhỏ hơn lãi vay', V_), ('Đất không ăn, khoản vay thì ăn', V_)],
      say=("Ghép lại, câu hỏi đúng không phải là có bị đánh thuế không, mà là mỗi tháng mảnh đất đang lấy đi bao nhiêu tiền.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà Tâm', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ TÂM'), cols=CC, moc=True,
      cards=[('100 TRIỆU', 'Trả bớt gốc vay', 'Lãi giảm 10 triệu mỗi năm'), ('1/7/2027', 'Hỏi phường, xã trước', 'Đất có thuộc diện không?'), ('2%', 'Bán theo giá thật', 'Tính đủ thuế khi bán')],
      say=("Tâm có ba con đường. Một, trả bớt gốc: mỗi trăm triệu trả bớt, lãi giảm khoảng mười triệu mỗi năm. "
           "Hai, hỏi phường, xã nơi có đất xem lô ấy có thuộc diện đất bỏ hoang không khi có hướng dẫn. "
           "Ba, nếu bán thì rao theo giá giao dịch thật, tính đủ hai phần trăm thuế.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'MỘT TUẦN SAU · PHÒNG KHÁCH', ('TRẢ BỚT 100 TRIỆU GỐC', 'LÃI GIẢM 10 TRIỆU MỖI NĂM'),
    ("Tâm chọn cách một và hai. Hai vợ chồng dùng một trăm triệu tiền tiết kiệm trả bớt gốc, tiền lãi giảm khoảng mười triệu mỗi năm. "
     "Anh lên phường hỏi về đất bỏ hoang, được dặn chờ văn bản hướng dẫn. Tấm biển cần bán gấp được thay bằng tấm biển chính chủ bán, giá rao sát giá giao dịch.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'ĐẤT NHÀ MÌNH ĂN BAO NHIÊU?'), cols=CC, moc=True,
      items=[('A. Không vay: đất chưa ăn tiền', G_), ('B. Lãi dưới 30% thu nhập', V_), ('C. Lãi trên 30% thu nhập', R_)],
      say=("Phép thử cho nhà mình. Anh chị cộng tiền lãi vay mua đất cả năm, rồi so với thu nhập cả năm của gia đình. "
           "A, không vay đồng nào, đất chưa ăn vào bữa cơm nhà mình. B, tiền lãi dưới ba mươi phần trăm thu nhập, còn gánh được, nhưng nên có kế hoạch trả bớt. "
           "C, tiền lãi trên ba mươi phần trăm thu nhập, mảnh đất đang ăn vào bữa cơm. Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo nhà mình.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'ĐẾN NĂM 2028'), cols=CC, moc=True,
      items=[('Hướng dẫn về đất bỏ hoang', V_), ('Lãi suất khoản vay nhà mình', V_), ('Bảng giá đất mới từ 1/1/2028', V_)],
      say=("Ba điều nên theo dõi. Một, văn bản hướng dẫn thế nào là đất bỏ hoang. "
           "Hai, lãi suất của chính khoản vay nhà mình mỗi kỳ điều chỉnh. Ba, bảng giá đất mới từ đầu năm hai nghìn không trăm hai mươi tám.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('ĐẤT KHÔNG ĂN', 'KHOẢN VAY THÌ CÓ'),
    ("Sáng thứ Bảy sau đó, ông Bảy lại nói câu cũ: đất không ăn không uống. Lần này Tâm cười, rót trà cho ông và đáp: "
     "đất thì không, nhưng khoản vay thì có, bố ạ. Từ nay con trả bớt nó trước."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('LÃI SUẤT, GIÁ ĐẤT', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Lãi suất, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Lãi suất và tin vĩ mô cập nhật mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Muốn tính mảnh đất nhà mình mỗi tháng tốn bao nhiêu, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'ĐẤT NHÀ MÌNH ĂN BAO NHIÊU?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: tiền lãi vay mua đất của nhà anh chị đang ở mức A, không vay, B, dưới ba mươi phần trăm thu nhập, hay C, trên ba mươi phần trăm? Nhà nào chọn A thì kể thêm mảnh đất đang để làm gì nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = '8.350 Nền Rao Bán, 116 Nền Bán Được: Đất Để Không Tốn Gì?'
MT = ("Quý III/2026, phía Nam có 8.350 nền đất chào bán, chỉ 116 nền có người mua. Anh Tâm cắm biển \"cần bán gấp\" 8 tháng chưa ai gọi, rồi đọc tin Quốc hội thông qua thuế 0,2% với đất bỏ hoang. "
      "Nên hoảng bán tháo? Em tính thử: thứ ăn tiền thật của người vay mua đất là khoản vay, không phải thuế. Ba chi tiết, một lần trước (bảng giá đất TP.HCM 2024) và một phép thử 5 phút. "
      "Tâm, Hạnh, ông Bảy, chú Sáu là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• VnExpress 8/11/2026 (\"Vì sao đất nền ngày càng khó bán\"): DKRA – quý III/2026 phía Nam 8.350 nền từ 99 dự án, tiêu thụ 116 nền (khoảng 1%); khảo sát Batdongsan – giao dịch đất nền giảm 81% so với quý trước; ví dụ lô đất Long An (cũ) mua 2019 giá 1,3 tỷ, chủ chịu lỗ 300 triệu vẫn chưa có giao dịch\n"
      "• Đại biểu Nhân dân 20/11/2026, Báo Lâm Đồng 20/11/2026: Quốc hội thông qua Luật sửa đổi, bổ sung một số điều của Luật Thuế TNDN, Luật Thuế sử dụng đất phi nông nghiệp, Luật Thuế TNCN (475/477 đại biểu tán thành), hiệu lực 1/1/2027; đất bỏ hoang, không đưa vào sử dụng hoặc chậm đưa vào sử dụng chịu thuế suất 0,2%, không áp dụng hạn mức, áp dụng từ 1/7/2027; xác định đất bỏ hoang theo pháp luật đất đai; giá đất tính thuế theo bảng giá đất ổn định 3 năm, áp dụng từ 1/1/2028\n"
      "• LuatVietnam 21/11/2026, CafeF 21/11/2026: Luật Đất đai (sửa đổi) thông qua 21/11/2026 (466/479), hiệu lực 1/7/2027; bảng giá đất và hệ số K theo luật mới từ 1/1/2028; dự án để đất bỏ hoang/chậm sử dụng nộp thêm tiền sử dụng đất thay vì bị thu hồi\n"
      "• Thanh Niên 21/5/2026: Luật Thuế TNCN 109/2025/QH15 – thuế chuyển nhượng bất động sản = giá chuyển nhượng × 2%; giá hợp đồng thấp hơn bảng giá đất thì tính theo bảng giá đất\n"
      "• Thanh Niên 29/11/2026: chuyên gia về giá đất – giá giao dịch thực tế giảm 25–27%\n"
      "• Tuổi Trẻ 22/10/2024: bảng giá đất TP.HCM hiệu lực 31/10/2024, giá cao nhất 687 triệu/m² (trước 162 triệu/m², khoảng 4 lần); Thanh Niên 25/4/2025: Củ Chi hơn 800 hồ sơ chuyển lên đất ở, gần 400 hồ sơ rút; thửa 91 m² từ 91 triệu lên hơn 1,1 tỷ tiền sử dụng đất\n"
      "• Ví dụ giả định, em tự tính: lô 100 m² mua 2021 giá 1,5 tỷ, vay 600 triệu, lãi giả định 10%/năm = 60 triệu/năm (5 triệu/tháng), 5 năm khoảng 300 triệu; giá tính thuế giả định 10 triệu/m² × 100 m² = 1 tỷ, × 0,2% = 2 triệu/năm; bán 1,2 tỷ × 2% = 24 triệu; trả bớt 100 triệu gốc giảm khoảng 10 triệu lãi/năm; lương chị Hạnh giả định khoảng 15 triệu/tháng (300 triệu lãi ≈ 20 tháng lương). Mốc A/B/C (30% thu nhập) là mốc tự đặt để soi.\n\n"
      "Lãi suất, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính mảnh đất nhà mình mỗi tháng tốn bao nhiêu: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-04', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 4/12 đã đủ thì chuyển 5/12 07:00 hoặc kho dự phòng (đề không phụ thuộc ngày tới 6/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['đất nền', 'thuế đất bỏ hoang', 'thuế 0,2% đất bỏ hoang', 'luật đất đai sửa đổi 2026', 'bảng giá đất 2028', 'hệ số K', 'thuế bán nhà đất 2%', 'vay mua đất', 'đất nền khó bán', 'chứng khoán Huy Nguyễn'],
    bia_hook=['ĐẤT ĐỂ KHÔNG', 'BỊ THUẾ 0,2%?'], badge='TỪ 1/7/2027 · LUẬT MỚI', bia_anh=HCM,
    bia_hook_b=['THUẾ: 2 TRIỆU', 'VAY: 60 TRIỆU'], badge_b='CÁI GÌ ĂN TIỀN THẬT?',
    bia_hook_c=['ĐẤT ĐỂ KHÔNG', 'NHƯNG AI ĂN?'], badge_c='NGƯỜI VAY MUA ĐẤT',
    reel_hook='8.350 NỀN CHÀO BÁN|CHỈ 116 NỀN CÓ NGƯỜI MUA???',
    fb_post=("Quý III/2026: 8.350 nền đất chào bán ở phía Nam, chỉ 116 nền có người mua (DKRA, theo VnExpress).\n"
             "👉 Đất bỏ hoang chịu thuế 0,2% từ 1/7/2027 – nhưng đất ở của hộ dân để trống có thuộc diện không, còn chờ hướng dẫn\n👉 Ví dụ lô đất vay 600 triệu: thuế khoảng 2 triệu/năm, lãi vay 60 triệu/năm\n"
             "Đất nhà anh chị đang 'ăn' bao nhiêu mỗi tháng?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: 8.350 NỀN CHÀO BÁN, 116 NỀN CÓ NGƯỜI MUA (NV1 2/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
