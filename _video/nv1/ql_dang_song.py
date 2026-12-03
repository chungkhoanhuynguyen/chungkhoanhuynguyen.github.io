# -*- coding: utf-8 -*-
# NV1 4/12/2026 04:03 – VIDEO DÀI kênh chính "Việt Nam đáng sống – nhưng chưa giàu đã tiêu như nước giàu?" (góc CHI TIÊU/GIÁ CẢ, không phải GDP; tránh trùng CH0212TL).
# Lý do chọn: QL giao đề (xu hướng YouTube tuần: "Việt Nam vượt châu Âu lọt top đáng sống" 58 nghìn view, "Vàng giảm, nhà hạ, sao vẫn nghèo" 91 nghìn).
# Nguồn (mở trang gốc 4/12/2026, xem MT):
#   Cục Thống kê – Thông cáo lao động việc làm quý III/2026 (nso.gov.vn 3/10/2026): thu nhập bình quân lao động quý III/2026 9,2 triệu đồng/tháng, +823,8 nghìn (+9,9%) so cùng kỳ.
#   Việt Nam News 18/9/2025 + trang InterNations Expat Insider 2025 (Personal Finance): 46 điểm đến; VN hạng 1 tài chính cá nhân năm thứ 5, hạng 5 chung; 89% hài lòng chi phí; 87% nói thu nhập đủ/dư sống thoải mái.
#   Vietcetera 16/11/2026: bảng 2026 (31 điểm đến) VN không đủ 50 người trả lời nên không được xếp -> lời đọc nói 'bảng gần nhất có Việt Nam'. KHÔNG dùng HSBC 88.096 USD (số 2017).
#   VietnamPlus 10/9/2026: giá công bố iPhone 18 Pro 256 GB 38,999 triệu đồng (Apple VN); VnExpress International 18/9/2026: cao hơn đời trước khoảng 4 triệu (11%).
#   VietnamPlus 13/9/2026: gần 300.000 đơn đặt cọc (mỗi đơn 1 triệu) trong chưa đầy một ngày.
#   VnEconomy 3/9/2026 (lương, giờ làm từ ILO): số ngày làm việc (8 giờ) để mua iPhone 17 Pro 256 GB: Việt Nam 99, Thái Lan 61, Malaysia 45, Đức 5, Mỹ 4.
#   Doanh nhân – Pháp luật VN 8/8/2026 (UN-Habitat, báo cáo Thành phố thế giới 2026): giá nhà/thu nhập Việt Nam 23,5 lần, bình quân thế giới 11,2.
#   Tiền Phong 2/11/2026 (Savills): căn hộ sơ cấp Hà Nội quý III/2026 bình quân 107 triệu đồng/m².
#   Lần trước – Reuters qua Malay Mail 23/9/2013: Thái Lan "xe hơi đầu tiên" hoàn thuế tới 100.000 baht, khoảng 1,2 triệu người đăng ký, hơn 100.000 người vỡ nợ, nợ hộ gia đình gần 80% GDP, xe Nhật quý 2/2013 doanh số giảm bình quân 30%;
#     The Nation 17/4/2026 (SCB EIC): nợ hộ gia đình Thái Lan cuối 2025 là 86,7% GDP, khoảng 16,44 nghìn tỷ baht; vay tiêu dùng cá nhân khoảng 12,72 nghìn tỷ baht.
# Cách tính (em tự tính, python): 38,99 / 9,2 = 4,24 tháng thu nhập bình quân; 99 / 5 = gần 20 lần; 23,5 / 11,2 = 2,1 lần; 100.000 baht khoảng 3.200 USD theo Reuters (không quy VND vì chưa có nguồn tỷ giá 2012);
#   nhà Long (giả định): lương 10 + 9 = 19 triệu/tháng; trả góp 38,99 triệu / 12 tháng (giả định 0% lãi) = 3,25 triệu; thuê nhà 7 triệu; (3,25 + 7) / 19 = 54%; căn 60 m² × 107 triệu = 6,42 tỷ; 6,42 tỷ / (19 triệu × 12) = 28,2 năm.
# Long, Vy, Khoa, bác Thành là nhân vật hư cấu; mọi số nhà Long là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH"). Không nêu tên hãng điện thoại, nhà bán lẻ trong lời.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261204_0403'
KEY = 'CH0712DS'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('RẺ NHẤT 46 ĐIỂM ĐẾN (2025)', 'NHƯNG ĐIỆN THOẠI 39 TRIỆU'), cols=CC, noti=dict(gio='21:05', ngay='Chủ nhật 29/11', items=[
        ('Khoa gửi link', 'Bài đã lưu · Việt Nam News 18/9/2025', 'InterNations 2025: người nước ngoài chấm Việt Nam đứng đầu 46 điểm đến về tài chính cá nhân, năm thứ 5 liên tiếp', G_),
        ('Tin nhắn', 'Thông báo trả góp', 'Kỳ 3/12: 3.250.000 đ, hạn 5/12', R_)]),
      say=("Trong khảo sát năm hai nghìn không trăm hai mươi lăm của InterNations, người nước ngoài ở bốn mươi sáu điểm đến chấm điểm nơi họ sống. Việt Nam đứng đầu về chi phí và tài chính cá nhân, năm thứ năm liên tiếp. "
           "Tối ấy, điện thoại Vy hiện tin nhắc trả góp kỳ thứ ba của chính chiếc máy đó: ba triệu hai trăm năm mươi nghìn đồng. "
           "Sống ở nơi người nước ngoài khen rẻ, sao cuối tháng vẫn không còn đồng nào?")),
 dict(k='bignum', short=True, anh=HN, cap=('MỘT CHIẾC ĐIỆN THOẠI', 'HƠN 4 THÁNG THU NHẬP'), cols=CR,
      value=4.2, fmt='{:.1f}', unit=' THÁNG', top='GIÁ ĐIỆN THOẠI CAO CẤP MỚI SO VỚI THU NHẬP BÌNH QUÂN THÁNG · EM TỰ TÍNH',
      sub='38,99 triệu chia 9,2 triệu · VietnamPlus 10/9/2026, Cục Thống kê 3/10/2026', col=R_,
      say=("Em tính thử: điện thoại cao cấp mới của một hãng Mỹ giá gần ba mươi chín triệu đồng, bằng hơn bốn tháng thu nhập bình quân của người lao động Việt Nam. "
           "Vậy ta rẻ thật hay đắt thật? Cuối phim em gửi anh chị một phép thử năm phút để tự soi.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'smile'), 'TỐI CHỦ NHẬT · CĂN HỘ THUÊ', ('THUÊ CĂN HỘ, TRẢ GÓP MÁY', 'CUỐI THÁNG HẾT SẠCH'),
    ("Em, Huy Nguyễn, kể chuyện anh Long. Nhân vật hư cấu, số liệu thật. Long hai mươi chín tuổi, nhân viên kỹ thuật, vợ là Vy, nhân viên văn phòng ở Hà Nội. "
     "Hai vợ chồng thuê một căn hộ một phòng ngủ. Trên gương phòng tắm, Vy dán một mẩu giấy: mua nhà năm hai nghìn không trăm ba mươi mốt. "
     "Lương không thấp, vậy mà tháng nào cũng hết sạch trước ngày lương về.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Câu "về nước sướng, rẻ"', V_), ('2. Tờ hợp đồng trả góp', V_), ('3. Dòng chữ trên gương', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần. Một, câu Khoa ở nước ngoài nói qua điện thoại: về nước sướng, cái gì cũng rẻ. "
           "Hai, tờ hợp đồng trả góp kẹp trong ngăn kéo. Ba, dòng chữ Vy dán trên gương phòng tắm.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Bảng chi tiêu của nhà Long', cap=('LƯƠNG 19 TRIỆU', 'NHÀ VÀ TRẢ GÓP ĂN HƠN NỬA'), cols=CR, moc=True, giay=dict(
        tieu_de='CHI TIÊU MỘT THÁNG NHÀ LONG (VÍ DỤ GIẢ ĐỊNH)', so='Lương Long 10 triệu + Vy 9 triệu = 19 triệu', dau='VÍ DỤ', dieu=[
        ('Thuê căn hộ một phòng ngủ', '7 TRIỆU'), ('Trả góp điện thoại, 12 kỳ', '3,25 TRIỆU'), ('Ăn uống, đi lại, điện nước', '8,75 TRIỆU'), ('Tiết kiệm', '0 ĐỒNG')]),
      say=("Em giả định bảng chi tiêu nhà Long thế này. Lương anh mười triệu, lương Vy chín triệu, cộng lại mười chín triệu mỗi tháng. "
           "Tiền thuê căn hộ bảy triệu. Trả góp chiếc điện thoại mới ba triệu hai trăm năm mươi nghìn, chia đều mười hai kỳ. "
           "Còn lại cho ăn uống, xăng xe, điện nước. Tiết kiệm: con số không.")),
 D3('pk', ('trang', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'THÁNG CHÍN · NGÀY ĐẶT CỌC', ('"MÁY CŨ CHẬM RỒI', 'TRẢ GÓP KHÔNG LÃI MÀ"'),
    ("Chiếc máy ấy Vy đặt cọc từ tối mở bán, giữa tháng chín. Máy cũ vẫn chạy, chỉ hơi chậm. "
     "Vy bảo trả góp không lãi, chưa kể phí chuyển đổi nếu có, mỗi tháng chưa tới ba triệu rưỡi. Long gật đầu cho vui lòng vợ."), nguoc=True),
 dict(k='noti', cap=('GẦN 300.000 ĐƠN CỌC', 'TRONG CHƯA ĐẦY 1 NGÀY'), cols=CC, moc=True, noti=dict(gio='20:10', ngay='Thứ Sáu 18/9', items=[
        ('Tin tức', 'Tóm tắt theo VietnamPlus · 13/9/2026', 'Gần 300.000 đơn đặt cọc điện thoại cao cấp mới, mỗi đơn 1 triệu đồng, chưa đầy một ngày', V_),
        ('Tin tức', 'Tóm tắt theo VnExpress · 18/9/2026', 'Giá bản Pro tăng khoảng 4 triệu, tức 11% so với đời trước', R_)]),
      say=("Vy không phải người duy nhất. Theo VietnamPlus, chưa đầy một ngày mở đặt trước, các cửa hàng ghi nhận gần ba trăm nghìn đơn đặt cọc, mỗi đơn một triệu đồng. "
           "Giá bản cao cấp năm nay còn tăng khoảng bốn triệu so với đời trước.")),
 dict(k='call', cap=('"VỀ NƯỚC SƯỚNG', 'CÁI GÌ CŨNG RẺ"'), cols=CC, moc=True, call=dict(ten='Khoa (bạn ở Đức)', phu='Cuộc gọi video', mau=G_, loi=[
        'Tết này tao về ăn cho đã', 'Về nước sướng, cái gì cũng rẻ', 'Ơ, Vy đổi máy mới à?']),
      say=("Đúng lúc đó Khoa gọi video từ Đức. Khoa học cùng đại học với Long, làm kỹ sư bên ấy sáu năm. "
           "Khoa bảo Tết này về ăn cho đã, về nước sướng, cái gì cũng rẻ. Rồi Khoa nheo mắt: ơ, Vy đổi máy mới à? Bên này Khoa vẫn xài máy ba năm.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'SAU CUỘC GỌI', ('NGƯỜI LƯƠNG CHÂU ÂU', 'XÀI MÁY CŨ'),
    ("Cúp máy. Người làm ở châu Âu xài máy ba năm, người làm ở Hà Nội vừa đổi máy mới. Long nghĩ mãi: rẻ với ai, đắt với ai?")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Rẻ thật: rẻ ở đâu?', cap=('RẺ NHẤT 46 ĐIỂM ĐẾN (2025)', '(THEO NGƯỜI NƯỚC NGOÀI)'), cols=CC, moc=True, giay=dict(
        tieu_de='VIỆT NAM TRONG KHẢO SÁT EXPAT INSIDER 2025 (INTERNATIONS)', so='Việt Nam News 18/9/2025', dau='TIN THẬT', dieu=[
        ('Số điểm đến được xếp', '46'), ('Tài chính cá nhân, chi phí', 'HẠNG 1, NĂM THỨ 5'), ('Xếp hạng chung cho người nước ngoài', 'HẠNG 5'), ('Hài lòng với chi phí sinh hoạt', '89%')]),
      say=("Phần rẻ là có thật. InterNations là một mạng lưới người nước ngoài, mỗi năm hỏi chính họ về nơi đang sống. "
           "Trong bảng gần nhất có Việt Nam, người nước ngoài chấm Việt Nam đứng đầu về tài chính cá nhân, năm thứ năm liên tiếp. "
           "Gần chín mươi phần trăm người được hỏi hài lòng với chi phí sinh hoạt.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'SÁNG THỨ HAI · QUÁN PHỞ ĐẦU NGÕ', ('BÁT PHỞ, CỐC TRÀ ĐÁ', 'RẺ VÌ CÔNG LAO ĐỘNG RẺ'),
    ("Sáng thứ Hai, Long ăn sáng ở quán phở đầu ngõ. Bác Thành chủ quán, cũng là nhân vật hư cấu, vừa chan nước dùng vừa nói: "
     "bát phở rẻ vì công người làm rẻ. Thứ gì làm bằng sức người ở đây thì rẻ.")),
 dict(k='noti', cap=('87% NGƯỜI NƯỚC NGOÀI NÓI', 'THU NHẬP ĐỦ SỐNG THOẢI MÁI'), cols=CR, moc=True, noti=dict(gio='07:40', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Tóm tắt theo Việt Nam News · 18/9/2025', 'InterNations: 87% người nước ngoài ở Việt Nam nói thu nhập đủ hoặc dư để sống thoải mái', V_),
        ('Tin tức', 'Theo Cục Thống kê · 3/10/2026', 'Thu nhập bình quân lao động quý III/2026: 9,2 triệu đồng/tháng', R_)]),
      say=("Nhưng khảo sát ấy hỏi người nước ngoài. Cũng trong khảo sát đó, tám mươi bảy phần trăm người được hỏi nói thu nhập của họ đủ hoặc dư để sống thoải mái. "
           "Còn theo Cục Thống kê, thu nhập bình quân của người lao động Việt Nam quý ba năm nay là chín triệu hai trăm nghìn đồng mỗi tháng.")),
 D3('cf', ('hung', 'noi', 'worried'), ('cuong', 'noi', 'smile'), 'QUÁN PHỞ · LONG NGHĨ LẠI', ('RẺ THẬT', 'NHƯNG RẺ VỚI AI?'),
    ("Điều này nghĩa là gì với túi tiền anh chị? Long nhìn bát phở. Phở rẻ thật. "
     "Nhưng câu hỏi tối qua vẫn còn đó: rẻ với ai? Long chưa trả lời được."), nguoc=True),
 # ---- Chương 3
 dict(k='bars', ch='Chương 3 – Cú lật: đắt thật, đắt ở đâu?', anh=HCM, cap=('MUA 1 ĐIỆN THOẠI CAO CẤP', 'VIỆT NAM 99 NGÀY, ĐỨC 5 NGÀY'), cols=CR, moc=True,
      top='SỐ NGÀY LÀM VIỆC 8 GIỜ ĐỂ MUA ĐIỆN THOẠI CAO CẤP ĐỜI TRƯỚC · VNECONOMY 3/9/2026 (LƯƠNG THEO ILO)',
      bars=[('Việt Nam', 99, R_, '99 ngày'), ('Thái Lan', 61, V_, '61 ngày'), ('Đức', 5, G_, '5 ngày')],
      say=("Giờ là cú lật. Theo bảng tính VnEconomy đầu tháng chín, dùng số liệu lương của Tổ chức Lao động Quốc tế. "
           "Bảng này tính cho máy đời trước, theo cách khác phép tính đầu phim của em. Một người Việt Nam cần chín mươi chín ngày công để mua máy. Người Thái Lan cần sáu mươi mốt ngày. Còn ở Đức, nơi Khoa làm việc, chỉ năm ngày.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ HAI · CĂN HỘ', ('CÙNG MỘT CHIẾC MÁY', 'GIÁ GẦN NHƯ NHAU KHẮP NƠI'),
    ("Chiếc điện thoại là hàng nhập, giá gần như nhau ở mọi nước. Lương thì không. Cùng một chiếc máy, người Đức trả bằng một tuần làm việc, còn người Việt trả bằng gần năm tháng công.")),
 dict(k='giay', cap=('CĂN HỘ HÀ NỘI', '107 TRIỆU MỖI MÉT VUÔNG'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ CĂN HỘ BÁN MỚI · HÀ NỘI QUÝ III/2026', so='Savills, theo Tiền Phong 2/11/2026', dau='TIN THẬT', dieu=[
        ('Giá bán mới từ chủ đầu tư', '107 TRIỆU/M²'), ('Căn 60 m² (em tự tính)', 'KHOẢNG 6,4 TỶ'), ('Lương nhà Long một năm (ví dụ)', '228 TRIỆU'), ('Số năm lương (em tự tính)', 'HƠN 28 NĂM')]),
      say=("Món đắt thứ hai là nhà. Theo Savills, căn hộ bán mới từ chủ đầu tư ở Hà Nội quý ba bình quân hơn một trăm triệu đồng một mét vuông. "
           "Một căn sáu mươi mét vuông khoảng sáu tỷ bốn trăm triệu.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'CĂN HỘ THUÊ · LONG BẤM MÁY TÍNH', ('HƠN 28 NĂM LƯƠNG', 'KHÔNG TIÊU GÌ'),
    ("Long bấm máy tính. Với lương giả định nhà Long, mười chín triệu mỗi tháng, phải hơn hai mươi tám năm không tiêu gì mới đủ.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'CĂN HỘ THUÊ · NHÌN LẠI', ('VY NHÌN MẨU GIẤY', 'TRÊN GƯƠNG'),
    ("Vy đặt điện thoại xuống, vào phòng tắm, đứng nhìn mẩu giấy trên gương rất lâu. Chị không nói gì."), nguoc=True),
 # ---- Chương 4
 dict(k='chat', ch='Chương 4 – Lần trước: Thái Lan và chiếc xe đầu tiên', cap=('"BÊN THÁI NGƯỜI TA', 'TỪNG ĐỔ XÔ MUA XE"'), cols=CC, moc=True, chat=dict(ten='Khoa (bạn ở Đức)', tv='Đang hoạt động', gio='22:30', mau=G_, msgs=[
        ('Khoa (bạn ở Đức)', 'Đồng nghiệp người Thái kể nước họ từng như vậy'),
        ('Khoa (bạn ở Đức)', 'Nhà nước hoàn thuế, cả triệu người lần đầu mua xe'),
        ('me', 'Rồi sao?'), ('Khoa (bạn ở Đức)', 'Mua thì dễ, trả mới khó')]),
      say=("Khoa nhắn thêm: một đồng nghiệp người Thái kể, nước họ từng có chuyện giống hệt. Nhà nước hoàn thuế, cả triệu người lần đầu mua xe hơi. Mua thì dễ, trả mới khó. "
           "Câu chuyện Thái Lan này thì có thật.")),
 dict(k='giay', short=True, cap=('1,2 TRIỆU NGƯỜI ĐĂNG KÝ', 'HƠN 100 NGHÌN NGƯỜI VỠ NỢ'), cols=CR, moc=True, giay=dict(
        tieu_de='CHƯƠNG TRÌNH "XE ĐẦU TIÊN" THÁI LAN 2011–2012', so='Reuters, qua Malay Mail 23/9/2013', dau='LẦN TRƯỚC', dieu=[
        ('Hoàn thuế người mua xe lần đầu', '100.000 BAHT, KHOẢNG 3.200 USD'), ('Số người đăng ký', 'KHOẢNG 1,2 TRIỆU'), ('Người vỡ nợ trả góp', 'HƠN 100.000'), ('Nợ hộ gia đình năm 2013', 'GẦN 80% GDP')]),
      say=("Theo Reuters, từ năm hai nghìn không trăm mười một đến hết năm sau đó, Thái Lan hoàn thuế cho người mua xe hơi lần đầu. Mức hoàn tới một trăm nghìn baht, khoảng ba nghìn hai trăm đô la Mỹ. "
           "Khoảng một triệu hai trăm nghìn người đăng ký. Đến năm hai nghìn không trăm mười ba, hơn một trăm nghìn người không trả nổi tiền góp. "
           "Nợ hộ gia đình năm ấy lên gần tám mươi phần trăm GDP, tức tổng giá trị cả nước làm ra trong một năm.")),
 dict(k='noti', cap=('THÁI LAN HÔM NAY: NỢ HỘ', 'GIA ĐÌNH 86,7% GDP'), cols=CR, moc=True, noti=dict(gio='06:50', ngay='Thứ Ba 1/12', items=[
        ('Tin tức', 'Tóm tắt theo The Nation · 17/4/2026', 'SCB EIC: nợ hộ gia đình Thái Lan cuối 2025 là 86,7% GDP, khoảng 16,44 nghìn tỷ baht', R_),
        ('Tin tức', 'Tóm tắt theo The Nation · 17/4/2026', 'Vay tiêu dùng cá nhân khoảng 12,72 nghìn tỷ baht', V_)]),
      say=("Hơn mười năm sau, theo SCB EIC của Thái, nợ hộ gia đình Thái Lan cuối năm hai nghìn không trăm hai mươi lăm là tám mươi sáu phẩy bảy phần trăm GDP. "
           "Phần lớn trong đó là vay tiêu dùng cá nhân. Hai số này từ hai nguồn khác nhau, em đặt cạnh để anh chị thấy khoản nợ ấy chưa nhỏ đi.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI THÁI LAN', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: trả góp món lớn sớm', V_), ('Giống: hàng trăm nghìn đổ xô', V_), ('Khác: VN không hoàn thuế', G_), ('Khác: khoản nợ nhỏ hơn nhiều', G_)],
      say=("So với Thái Lan, hai điểm giống. Mua món đắt bằng trả góp khi thu nhập chưa cao. Và hàng trăm nghìn người đổ xô mua cùng một lúc. "
           "Hai điểm khác: ở ta không có chính sách hoàn thuế nào thúc người ta mua điện thoại. "
           "Và một chiếc điện thoại nhỏ hơn rất nhiều so với một chiếc xe hơi.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ TƯ · VĂN PHÒNG', ('"NGƯỜI TA KHEN RẺ', 'SAO NHÀ EM HẾT TIỀN?"'),
    ("Chiều thứ Tư, Long ghé văn phòng em, hỏi sao sống ở nơi người nước ngoài khen rẻ mà nhà anh tháng nào cũng hết tiền. "
     "Em bảo anh nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · CÂU CỦA KHOA', ('CHI TIẾT 1: "CÁI GÌ CŨNG RẺ"', 'RẺ VỚI LƯƠNG NƯỚC NGOÀI'),
    ("Chi tiết một, câu của Khoa: về nước cái gì cũng rẻ. Câu ấy đúng với người cầm lương nước ngoài: tám mươi bảy phần trăm họ nói thu nhập đủ sống thoải mái. "
     "Bảng ấy là cảm nhận của người cầm lương nước ngoài, không phải bảng lương của anh."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 2 · HỢP ĐỒNG TRẢ GÓP', ('CHI TIẾT 2: TRẢ GÓP', 'MÓN NHẬP TÍNH GIÁ THẾ GIỚI'),
    ("Chi tiết hai, tờ hợp đồng trả góp. Món hàng nhập được bán theo giá thế giới. Người Đức cần năm ngày công, người Việt cần chín mươi chín ngày, gấp gần hai mươi lần. "
     "Trả góp không lãi chỉ chia nhỏ con số ấy, không làm nó rẻ đi.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · DÒNG CHỮ TRÊN GƯƠNG', ('CHI TIẾT 3: "MUA NHÀ 2031"', 'GIÁ NHÀ = 23,5 NĂM THU NHẬP HỘ'),
    ("Chi tiết ba, dòng chữ Vy dán trên gương: mua nhà năm hai nghìn không trăm ba mươi mốt. Theo UN-Habitat, cơ quan nhà ở của Liên Hợp Quốc, giá nhà ở Việt Nam bằng hai mươi ba năm rưỡi thu nhập của một hộ gia đình, "
     "gấp đôi mức bình quân thế giới. Mỗi đồng tiêu sang hôm nay là một đồng lùi xa căn nhà."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'RẺ MÓN NHỎ, ĐẮT MÓN LỚN'), cols=CC, moc=True,
      items=[('"Rẻ" là rẻ với lương ngoại', V_), ('Đồ nhập tính theo giá thế giới', V_), ('Nhà gấp đôi bình quân thế giới', V_)],
      say=("Ghép lại: Việt Nam đáng sống thật, rẻ thật ở những món nhỏ làm bằng sức người. "
           "Nhưng nhà Long tiêu theo kiểu nước giàu ở đúng những món đắt nhất so với lương, và tiền chảy đi ở đó.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà Long', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ LONG'), cols=CC, moc=True,
      cards=[('MÓN NHẬP', 'Giữ máy cũ thêm 1, 2 năm', 'Đổi khi hỏng, không theo đời'), ('TRẢ GÓP', 'Xong khoản cũ mới mở mới', 'Không chồng hai khoản'), ('ĐẦU THÁNG', 'Trích tiết kiệm trước', 'Tiêu phần còn lại')],
      say=("Nhà Long có ba con đường. Một, đồ nhập đắt tiền thì dùng đến khi hỏng, không đổi theo đời máy mới. "
           "Hai, khoản trả góp cũ chưa xong thì chưa mở khoản mới. "
           "Ba, đầu tháng trích một khoản tiết kiệm trước, dù nhỏ, rồi mới tiêu phần còn lại.")),
 dict(k='giay', cap=('BẢNG CHI TIÊU MỚI', 'TIẾT KIỆM 2 TRIỆU ĐẦU THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='BẢNG CHI TIÊU MỚI CỦA NHÀ LONG (VÍ DỤ GIẢ ĐỊNH)', so='Vẫn 19 triệu mỗi tháng', dau='VÍ DỤ', dieu=[
        ('Tiết kiệm, trích ngay khi lương về', '2 TRIỆU'), ('Trả góp điện thoại, còn 9 kỳ', '3,25 TRIỆU'), ('Ăn ngoài, mua sắm', 'GIẢM 2 TRIỆU'), ('Mua sắm trả góp mới', 'KHÔNG MỞ')]),
      say=("Hai vợ chồng viết lại bảng chi tiêu. Lương về, trích ngay hai triệu tiết kiệm. Trả góp còn chín kỳ, trả đều. "
           "Ăn ngoài và mua sắm giảm hai triệu. Và trước khi trả xong, không mở thêm khoản trả góp nào.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'TỐI THỨ BẢY · CĂN HỘ', ('DÒNG TIẾT KIỆM', 'KHÔNG CÒN LÀ SỐ KHÔNG'),
    ("Tối thứ Bảy, Vy gỡ dòng chữ trên gương xuống, viết lại: mỗi tháng hai triệu trước đã. "
     "Long bảo căn nhà vẫn còn xa, nhưng ít ra dòng tiết kiệm không còn là số không.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'TIÊU NHƯ NƯỚC NÀO?'), cols=CC, moc=True,
      items=[('A. Trả góp dưới 10% thu nhập', G_), ('B. Từ 10% đến 30%', V_), ('C. Trên 30%, hoặc chồng khoản', R_)],
      say=("Phép thử cho nhà mình. Anh chị cộng các khoản trả góp mỗi tháng: điện thoại, xe, đồ điện máy, thẻ tín dụng. Rồi chia cho thu nhập cả nhà. "
           "A, dưới mười phần trăm. B, từ mười đến ba mươi phần trăm. C, trên ba mươi phần trăm, hoặc khoản cũ chưa xong đã mở khoản mới. "
           "Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo nhà mình.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN TẾT'), cols=CC, moc=True,
      items=[('Thu nhập lao động quý IV', V_), ('Giá căn hộ quý IV, năm 2026', V_), ('Giá đồ nhập khi tỷ giá đổi', V_)],
      say=("Ba điều nên theo dõi. Một, thu nhập bình quân lao động quý bốn, Cục Thống kê công bố đầu năm sau. So xem lương nhà anh chị tăng nhanh hay chậm hơn. "
           "Hai, báo cáo giá căn hộ quý bốn của các đơn vị nghiên cứu thị trường. "
           "Ba, giá đồ nhập khẩu khi tỷ giá thay đổi.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN PHỞ ĐẦU NGÕ', ('TIÊU NHƯ NƯỚC RẺ', 'Ở NHỮNG MÓN ĐẮT'),
    ("Sáng Chủ nhật, Long lại ngồi quán bác Thành. Khoa nhắn Tết về sẽ mời đi ăn. "
     "Long cười, nhắn lại: về thì ăn phở với tao, món này nước mình rẻ thật, còn mấy món đắt thì tao tiêu như nước rẻ."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('GIÁ CẢ, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Giá cả, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin giá cả và vĩ mô cập nhật mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Muốn soi bảng chi tiêu, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'NHÀ MÌNH TIÊU NHƯ NƯỚC NÀO?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: trả góp nhà anh chị ở mức nào so với thu nhập? A, dưới mười phần trăm. B, từ mười đến ba mươi phần trăm. Hay C, trên ba mươi phần trăm, hoặc đang chồng khoản? "
           "Nhà nào chọn C thì kể em nghe khoản nào đang nặng nhất nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = '4 Tháng Lương 1 Điện Thoại, Sao Người Nước Ngoài Khen VN Rẻ?'
MT = ("Người nước ngoài chấm Việt Nam đứng đầu 46 điểm đến về tài chính cá nhân (InterNations, năm thứ 5 liên tiếp), nhưng một chiếc điện thoại cao cấp mới gần 39 triệu đồng bằng hơn 4 tháng thu nhập bình quân. "
      "Long và Vy thuê căn hộ, trả góp điện thoại, cuối tháng không còn đồng nào; người bạn ở Đức gọi về khen cái gì cũng rẻ. Rẻ với ai, đắt với ai? "
      "Ba chi tiết, một lần trước (Thái Lan, chương trình xe đầu tiên 2011–2012) và một phép thử 5 phút. Long, Vy, Khoa, bác Thành là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• Cục Thống kê, Thông cáo báo chí tình hình lao động việc làm quý III và 9 tháng 2026 (nso.gov.vn 3/10/2026): thu nhập bình quân lao động quý III/2026 là 9,2 triệu đồng/tháng, tăng 823,8 nghìn đồng (9,9%) so cùng kỳ\n"
      "• Việt Nam News 18/9/2025 (InterNations, Expat Insider 2025): 46 điểm đến; Việt Nam hạng 1 chỉ số Tài chính cá nhân năm thứ 5 liên tiếp, hạng 5 chung; 89% người nước ngoài hài lòng với chi phí sinh hoạt; 87% nói thu nhập đủ hoặc dư để sống thoải mái. Báo đưa tin lại 2/2026 (VOH 26/2/2026). Theo Vietcetera 16/11/2026, bảng 2026 không xếp Việt Nam vì chưa đủ 50 người trả lời\n"
      "• VietnamPlus 10/9/2026: giá công bố iPhone 18 Pro 256 GB 38,999 triệu đồng; VnExpress International 18/9/2026: tăng khoảng 4 triệu (11%) so với giá ra mắt iPhone 17 Pro\n"
      "• VietnamPlus 13/9/2026: gần 300.000 đơn đặt cọc (phổ biến 1 triệu đồng/đơn) trong chưa đầy một ngày mở đặt trước\n"
      "• VnEconomy 3/9/2026: số ngày làm việc (8 giờ, lương trung bình theo dữ liệu ILO) để mua iPhone 17 Pro 256 GB – Việt Nam 99, Thái Lan 61, Malaysia 45, Đức 5, Mỹ 4\n"
      "• Doanh nhân – Pháp luật Việt Nam 8/8/2026 (UN-Habitat, báo cáo Thành phố thế giới 2026): tỷ lệ giá nhà/thu nhập Việt Nam 23,5, bình quân toàn cầu 11,2\n"
      "• Tiền Phong 2/11/2026 (Savills): giá căn hộ sơ cấp Hà Nội quý III/2026 bình quân 107 triệu đồng/m²\n"
      "• Lần trước – Reuters (Malay Mail đăng lại 23/9/2013): Thái Lan hoàn thuế tới 100.000 baht cho người mua xe lần đầu, khoảng 1,2 triệu người đăng ký, hơn 100.000 người vỡ nợ, doanh số các hãng xe Nhật quý 2/2013 giảm bình quân 30%, nợ hộ gia đình gần 80% GDP; "
      "The Nation 17/4/2026 (SCB EIC): nợ hộ gia đình Thái Lan cuối 2025 là 86,7% GDP (khoảng 16,44 nghìn tỷ baht), trong đó vay tiêu dùng cá nhân khoảng 12,72 nghìn tỷ baht; Reuters: hoàn thuế tới 100.000 baht (khoảng 3.200 USD) (hai nguồn khác nhau, chỉ đặt cạnh tham khảo)\n"
      "• Em tự tính: 38,99 ÷ 9,2 ≈ 4,2 tháng thu nhập bình quân; 99 ÷ 5 ≈ 20 lần (bảng 99 ngày là máy đời trước, lương theo ILO – cách tính khác phép chia 4,2 tháng); 23,5 ÷ 11,2 ≈ 2,1 lần. "
      "Ví dụ giả định nhà Long: lương 10 + 9 = 19 triệu/tháng; thuê nhà 7 triệu; trả góp 38,99 triệu chia 12 kỳ (giả định 0% lãi, chưa tính phí chuyển đổi nếu có) ≈ 3,25 triệu; căn 60 m² × 107 triệu ≈ 6,42 tỷ ÷ (19 triệu × 12) ≈ 28,2 năm. Mốc A/B/C (10%, 30% thu nhập) là mốc tự đặt để soi.\n\n"
      "Giá cả, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn soi bảng chi tiêu nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-07', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 7/12 đã đủ thì chuyển 8/12 17:00 hoặc kho dự phòng (đề dùng được tới hết mùa mua sắm cuối năm, trước Tết Đinh Mùi)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Việt Nam đáng sống', 'chi phí sinh hoạt rẻ nhất thế giới', 'trả góp điện thoại', 'giá nhà so với thu nhập', 'thu nhập bình quân 2026', 'chưa giàu đã tiêu', 'Thái Lan nợ hộ gia đình', 'tài chính gia đình', 'chi tiêu vợ chồng trẻ', 'chứng khoán Huy Nguyễn'],
    bia_hook=['VN: 99 NGÀY', 'ĐỨC: 5 NGÀY'], badge='MỘT CHIẾC ĐIỆN THOẠI', bia_anh=HN,
    bia_hook_b=['RẺ NHẤT', 'VỚI AI?'], badge_b='RẺ VỚI AI?',
    bia_hook_c=['CHƯA GIÀU', 'ĐÃ TIÊU SANG?'], badge_c='CÚ LẬT CHI TIÊU',
    reel_hook='NGƯỜI NƯỚC NGOÀI KHEN RẺ NHẤT|MÀ 99 NGÀY LƯƠNG MỚI ĐỦ 1 ĐIỆN THOẠI???',
    fb_post=("Người nước ngoài chấm Việt Nam đứng đầu 46 điểm đến về tài chính cá nhân, năm thứ 5 liên tiếp (InterNations, Expat Insider 2025).\n"
             "👉 Nhưng mua 1 điện thoại cao cấp: người Việt cần 99 ngày công, người Đức 5 ngày (VnEconomy, lương theo ILO)\n👉 Giá nhà ở Việt Nam bằng 23,5 lần thu nhập, gấp đôi bình quân thế giới (UN-Habitat)\n"
             "Nhà anh chị đang tiêu như nước rẻ hay nước giàu?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: VIỆT NAM ĐÁNG SỐNG – CHƯA GIÀU ĐÃ TIÊU NHƯ NƯỚC GIÀU? (NV1 4/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
