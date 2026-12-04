# -*- coding: utf-8 -*-
# NV1 4/12/2026 – VIDEO DÀI kênh chính "Xuất 48 Tỷ Đô, Nhập 26,6 Tỷ: Thợ May Còn Lại Bao Nhiêu?" (KEY CH0812DM, đăng 8/12/2026 17:00)
# Đề: dệt may 2026 ước xuất 48 tỷ USD (VITAS họp báo 30/11/2026; đề giao dẫn Báo Cần Thơ 3/12 – không tìm được bài đó để mở, dùng bài gốc TBTC/VCCI/Việt Báo/Mekong ASEAN cùng số). Góc: phần ở lại VN sau khi trả nguyên liệu nhập, lương/tăng ca thợ may, đơn hàng, đối thủ Bangladesh.
# Tránh trùng: CH0512TT (thưởng Tết – chỉ nhắc 1 câu), CH0612TQ (hàng TQ rẻ – không dùng), CH0112MM (Mỹ mua gì – chỉ 1 số thị phần). Không nêu tên DN thật ở cảnh tiêu cực.
# Nguồn (mở trang gốc 4/12/2026):
#  - Thời báo Tài chính VN 30/11/2026 (Chủ tịch VITAS, họp báo 30/11): cả năm ước 48 tỷ USD; 10 tháng 39,84; nhập NPL ước 26,6; xuất siêu khoảng 21,4; Mỹ: VN số 1, thị phần 22,6%; EU từ thứ 6 lên thứ 4.
#    Cùng số: VCCI (Báo Đầu tư) 1/12/2026, Việt Báo 30/11/2026 (mục tiêu 2027 "phụ thuộc nhiều vào kết quả đàm phán thuế quan với phía Mỹ").
#    Tăng trưởng 2026: TBTC ghi 5%, VCCI/Mekong ASEAN ghi 3,9% -> KHÔNG dùng % tăng.
#  - Mekong ASEAN 30/11/2026 (VITAS): thị phần Mỹ 22,6%, gần gấp đôi Trung Quốc 11,9%.
#  - VietnamPlus 1/8/2026: ngành tạo việc làm cho hơn 3,3 triệu lao động; có DN số đơn 6 tháng đầu tăng hơn 20% nhưng doanh thu đơn hoàn thành gần như đi ngang.
#  - VCCI 8/7/2026 (lời bài báo): lương bình quân ngành dệt may năm 2025 11,7 triệu đồng/tháng.
#  - Tạp chí Công Thương (NĐ 293/2025/NĐ-CP): lương tối thiểu vùng I từ 1/1/2026 là 5,31 triệu đồng/tháng.
#  - Đại biểu Nhân dân 26/11/2026: Bangladesh tăng 36% lương tối thiểu ngành may, bậc thấp nhất 17.000 taka (136 USD)/tháng, áp dụng 1/12/2026, trả từ 1/2027.
#  - Thị trường Tài chính Tiền tệ 1/12/2026: tỷ giá trung tâm 25.685 đồng/USD.
#  - Báo Hà Tĩnh 13/2/2026: Tết Bính Ngọ, một xí nghiệp may thưởng 1 tháng lương + quà 500 nghìn; một công ty may dự kiến 6 triệu đồng/người (không nêu tên).
#  - Lần trước: Nhân Dân 23/11/2023 (VITAS): xuất khẩu 2023 ước 40,3 tỷ USD, giảm 9,2%; Mỹ hơn 11 tỷ USD. Báo Đầu tư 30/6/2023 (Tổng cục Thống kê): quý II/2023 lao động dệt may giảm 142.500 người so với quý trước do đơn hàng giảm.
#    Dawn (AFP) 8/11/2023: Bangladesh nâng lương tối thiểu ngành may lên 12.500 taka (113 USD), tăng 56,25%.
# Em tự tính (python): 26,6/48 = 55,4% (GỘP CẢ NGÀNH, không phải trên từng chiếc áo; VITAS: tỷ lệ giá trị gia tăng 50,5%, TBTC 30/11); 48 - 26,6 = 21,4 (khớp xuất siêu VITAS); 21,4/48 = 44,6%;
#   21,4 tỷ USD / 3,3 triệu lao động = 6.485 USD/người/năm x 25.685 / 12 = 13,9 triệu đồng/tháng (gần 14 triệu, CHỈ ĐỂ HÌNH DUNG, không phải lương);
#   lương tối thiểu vùng I 5,31 triệu / 25.685 = 207 USD (hơn 200 đô); 48 / 40,3 = 1,19.
# Hạnh, Toàn, chú Ba, bé Na, tổ trưởng là nhân vật hư cấu; phiếu lương và quỹ tăng ca là VÍ DỤ GIẢ ĐỊNH. Mốc truyện 30/11–7/12/2026 (trước ngày đăng 8/12).
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261204_0602'
KEY = 'CH0812DM'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('XUẤT KHẨU 48 TỶ ĐÔ', 'MÀ TỔ CHỊ BỚT TĂNG CA'), cols=CC, noti=dict(gio='22:05', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Tóm tắt theo Thời báo Tài chính VN · 30/11/2026', 'Xuất khẩu dệt may năm 2026 ước đạt 48 tỷ USD', V_),
        ('Zalo', 'Nhóm Tổ chuyền 5', 'Từ tháng 12 tổ mình bớt tăng ca nhé mọi người', R_)]),
      say=("Bốn mươi tám tỷ đô la. Đó là số tiền hàng dệt may Việt Nam ước bán ra nước ngoài năm nay. "
           "Chị Hạnh đọc tin ấy lúc mười giờ tối, vừa tan ca. Cùng lúc, nhóm Zalo của tổ chuyền báo: từ tháng mười hai, tổ mình bớt tăng ca.")),
 dict(k='bignum', short=True, anh=HCM, cap=('CẢ NGÀNH: CỨ 10 ĐÔ XUẤT KHẨU', 'NHẬP HƠN 5 ĐÔ NGUYÊN LIỆU'), cols=CR,
      value=26.6, fmt='{:,.1f}', unit=' TỶ USD', top='NGUYÊN PHỤ LIỆU DỆT MAY NHẬP KHẨU, ƯỚC CẢ NĂM 2026',
      sub='VITAS, theo Thời báo Tài chính VN 30/11/2026 · 26,6 chia 48: em tự tính', col=R_,
      say=("Nhưng có một con số ít người đọc tới. Cả năm, ngành này ước phải nhập khoảng hai mươi sáu phẩy sáu tỷ đô vải, sợi, bông và phụ liệu, tức những thứ như cúc áo, khóa kéo, chỉ may. "
           "Em tính gộp cả ngành: cứ mười đô xuất khẩu, phải nhập hơn năm đô nguyên phụ liệu. "
           "Vậy phần ở lại đến tay người thợ may được mấy? Cuối phim có một phép thử năm phút cho nhà có người làm hàng xuất khẩu.")),
 D3('pk', ('trang', 'dienthoai', 'worried'), ('hung', 'noi', 'smile'), 'TỐI THỨ HAI · PHÒNG KHÁCH', ('19 NĂM NGỒI CHUYỀN MAY', 'LẦN ĐẦU HỎI: TIỀN ĐI ĐÂU?'),
    ("Em, Huy Nguyễn, kể chuyện chị Hạnh. Nhân vật hư cấu, số liệu thật. Hạnh bốn mươi mốt tuổi, mười chín năm ngồi chuyền may áo khoác ở một khu công nghiệp phía Nam. "
     "Chồng chị, anh Toàn, làm thợ hồ. Con gái lớn, bé Na, sang năm thi đại học. Toàn đọc tin qua vai vợ, cười hỏi: bán áo giỏi thế, sao lại bớt tăng ca?")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Cuộn vải in chữ nước ngoài', V_), ('2. Phiếu lương tháng 11', V_), ('3. Câu của chú Ba', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, những cuộn vải trong kho xưởng chị Hạnh, cuộn nào cũng in chữ nước ngoài. "
           "Hai, tờ phiếu lương tháng mười một của chị. Ba, câu chú Ba hàng xóm hay nói mỗi lần nghe tin đơn hàng.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Bốn mươi tám tỷ đô đi đâu?', cap=('XUẤT 48 TỶ, NHẬP 26,6 TỶ', 'CHÊNH LỆCH 21,4 TỶ ĐÔ'), cols=CC, moc=True, giay=dict(
        tieu_de='DỆT MAY VIỆT NAM NĂM 2026 (ƯỚC TÍNH)', so='VITAS, họp báo 30/11/2026 · Thời báo Tài chính VN', dau='TIN THẬT', dieu=[
        ('Xuất khẩu cả năm', '48 TỶ USD'), ('Nhập nguyên phụ liệu', '26,6 TỶ USD'), ('Xuất siêu', 'KHOẢNG 21,4 TỶ USD'), ('Nguồn', 'VITAS, CẢ NGÀNH')]),
      say=("Số này do Hiệp hội Dệt may Việt Nam, gọi tắt là VITAS, công bố hôm ba mươi tháng mười một. "
           "Xuất khẩu ước bốn mươi tám tỷ đô, trừ tiền nhập nguyên phụ liệu, còn lại khoảng hai mươi mốt phẩy bốn tỷ đô. "
           "Xuất siêu nghĩa là bán ra nhiều hơn mua vào. Phần chênh lệch này chưa phải tiền ở lại hết trong nước, vì lợi nhuận của doanh nghiệp vốn nước ngoài có thể chuyển ra.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'SÁNG THỨ BA · TRƯỚC GIỜ VÀO CA', ('HÀNG BÁN ĐƯỢC NHIỀU', 'SAO TĂNG CA LẠI ÍT?'),
    ("Sáng hôm sau, Hạnh dắt xe ra cổng, vẫn chưa trả lời được câu của chồng. "
     "Chị chỉ nhớ hôm trước ra kho lấy hàng, những cuộn vải xếp cao tới trần, cuộn nào cũng in chữ nước ngoài."), nguoc=True),
 dict(k='giay', cap=('CHIA ĐỀU 21,4 TỶ ĐÔ', 'GẦN 14 TRIỆU MỖI NGƯỜI/THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='PHẦN Ở LẠI, CHIA ĐỀU ĐỂ HÌNH DUNG (EM TỰ TÍNH)', so='VITAS 30/11/2026 · VietnamPlus 1/8/2026 · đổi theo tỷ giá Nhà nước công bố 1/12/2026', dau='EM TÍNH', dieu=[
        ('Lao động trong ngành', 'HƠN 3,3 TRIỆU'), ('Mỗi người, mỗi tháng', 'GẦN 14 TRIỆU ĐỒNG'), ('Đây có phải lương?', 'KHÔNG, CHỈ ĐỂ HÌNH DUNG')]),
      say=("Em chia thử phần chênh lệch ấy cho hơn ba phẩy ba triệu lao động trong ngành, đổi ra tiền Việt: mỗi người gần mười bốn triệu đồng mỗi tháng. Chỉ để hình dung. "
           "Đây chưa phải tiền lương. Từ số này còn phải trả điện, thuê xưởng, máy móc, lãi vay, vận chuyển, rồi lợi nhuận của chủ.")),
 dict(k='giay', cap=('PHIẾU LƯƠNG THÁNG 11', 'GẦN 1/4 LÀ TIỀN TĂNG CA'), cols=CR, moc=True, giay=dict(
        tieu_de='PHIẾU LƯƠNG THÁNG 11 CỦA HẠNH (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · tổng 10,5 triệu', dau='VÍ DỤ', dieu=[
        ('Lương cơ bản', '5,8 TRIỆU'), ('Tiền sản phẩm vượt định mức', '2,2 TRIỆU'), ('Tiền tăng ca', '2,5 TRIỆU'), ('Tổng thực lĩnh', '10,5 TRIỆU')]),
      say=("Thứ Năm, xưởng phát phiếu lương tháng mười một. Em giả định phiếu của Hạnh tổng cộng mười triệu rưỡi. "
           "Trong đó hai triệu rưỡi là tiền tăng ca, phần còn lại là lương cơ bản và tiền vượt định mức. "
           "Định mức là số sản phẩm xưởng giao mỗi ngày, may được nhiều hơn thì được trả thêm. "
           "Hạnh gấp tờ phiếu cất vào ví, chưa dám tính tháng sau.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ NĂM · PHÒNG KHÁCH', ('TIỀN HỌC ÔN THI CỦA NA', 'TRÔNG VÀO TIỀN TĂNG CA'),
    ("Tối đó hai vợ chồng ngồi tính. Tiền học thêm ôn thi của bé Na lâu nay vẫn lấy từ tiền tăng ca của mẹ. "
     "Toàn bảo công trình bên anh cũng sắp nghỉ Tết sớm. Không ai nói ra, nhưng cả hai cùng nghĩ tới tháng Giêng.")),
 # ---- Chương 2
 dict(k='chat', ch='Chương 2 – Đơn nhiều hơn, sao tiền không nhiều hơn?', cap=('ĐƠN THÁNG GIÊNG', 'MỚI CHỐT MỘT NỬA'), cols=CR, moc=True, chat=dict(ten='Tổ trưởng chuyền 5', tv='Đang hoạt động', gio='20:40', mau=R_, msgs=[
        ('Tổ trưởng chuyền 5', 'Đơn tháng Giêng mới chốt một nửa'),
        ('Tổ trưởng chuyền 5', 'Khách chia đơn nhỏ, giao gấp, mã nào cũng ít'),
        ('me', 'Dạ, vậy tổ mình có phải nghỉ ngày nào không chị?')]),
      say=("Tổ trưởng trả lời tin nhắn của Hạnh: đơn tháng Giêng mới chốt một nửa. Khách chia đơn nhỏ, giao gấp, mỗi mã hàng chỉ vài nghìn chiếc. "
           "Hạnh hỏi tiếp chuyện tổ có phải nghỉ ngày nào. Tin nhắn hiện đã xem, rồi im.")),
 dict(k='giay', cap=('SỐ ĐƠN TĂNG HƠN 20%', 'DOANH THU GẦN NHƯ ĐI NGANG'), cols=CC, moc=True, giay=dict(
        tieu_de='ĐƠN HÀNG DỆT MAY NĂM 2026 NÓI GÌ?', so='VietnamPlus 1/8/2026', dau='TIN THẬT', dieu=[
        ('Số đơn 6 tháng đầu (một DN)', 'TĂNG HƠN 20%'), ('Doanh thu đơn hoàn thành', 'GẦN NHƯ ĐI NGANG'), ('Nghĩa là', 'NHIỀU MÃ HÀNG, ÍT TIỀN THÊM')]),
      say=("Chuyện này không riêng tổ chị Hạnh. Giữa năm, VietnamPlus ghi lại: có doanh nghiệp số đơn hàng sáu tháng đầu năm tăng hơn hai mươi phần trăm, "
           "nhưng doanh thu từ đơn đã làm xong gần như đứng yên. Nghĩa là làm nhiều mã hàng hơn mà tiền thu về không nhiều hơn.")),
 dict(k='noti', cap=('ÁO MAY MẶC VÀO MỸ', 'VIỆT NAM ĐỨNG ĐẦU, 22,6%'), cols=CC, moc=True, noti=dict(gio='12:10', ngay='Thứ Sáu 4/12', items=[
        ('Tin tức', 'Tóm tắt theo Mekong ASEAN · 30/11/2026', 'Hàng may mặc Việt Nam chiếm 22,6% thị phần tại Mỹ, gần gấp đôi Trung Quốc (11,9%)', G_),
        ('Tin tức', 'Tóm tắt theo Thời báo Tài chính VN · 30/11/2026', 'Tại EU, hàng Việt Nam lên vị trí thứ 4', V_)]),
      say=("Mà hàng Việt vẫn bán tốt. Ở Mỹ, hàng may mặc Việt Nam chiếm hai mươi hai phẩy sáu phần trăm thị phần, đứng đầu, gần gấp đôi Trung Quốc. "
           "Thị phần là phần hàng của mình trong tổng số hàng cùng loại mà cả thị trường mua.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'TỐI THỨ SÁU · QUÁN NƯỚC', ('"ĐƠN XUỐNG THÌ CẮT TĂNG CA', 'TRƯỚC, RỒI MỚI TỚI NGƯỜI"'),
    ("Tối thứ Sáu, Toàn ra quán nước đầu hẻm. Chú Ba hàng xóm, nguyên tổ trưởng chuyền may, nghe chuyện thì đặt ly trà xuống, nói chậm: "
     "đơn hàng xuống thì người ta cắt tăng ca trước, rồi mới tới người.")),
 dict(k='noti', cap=('ĐỐI THỦ BANGLADESH', 'TĂNG LƯƠNG MAY 36%'), cols=CC, moc=True, noti=dict(gio='21:30', ngay='Thứ Sáu 4/12', items=[
        ('Tin tức', 'Tóm tắt theo Đại biểu Nhân dân · 26/11/2026', 'Bangladesh tăng 36% lương tối thiểu ngành may, lên 17.000 taka (136 USD) mỗi tháng', V_),
        ('Tin tức', 'Tóm tắt theo Việt Báo · 30/11/2026', 'VITAS: mục tiêu năm sau phụ thuộc nhiều vào đàm phán thuế quan với Mỹ', R_)]),
      say=("Về nhà, Toàn đọc thêm một tin. Bangladesh, đối thủ của Việt Nam ở hàng may mặc, vừa tăng lương tối thiểu ngành may ba mươi sáu phần trăm. "
           "Bậc thấp nhất lên khoảng một trăm ba mươi sáu đô mỗi tháng. Lương tối thiểu là mức thấp nhất luật cho phép trả.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'worried'), 'TỐI THỨ SÁU · PHÒNG KHÁCH', ('LƯƠNG BÊN ĐÓ TĂNG', 'SAO TỔ MÌNH LẠI BỚT GIỜ?'),
    ("Toàn đưa điện thoại cho vợ: bên đó tăng lương, đáng lẽ khách phải chuyển đơn sang mình chứ? "
     "Hạnh lắc đầu. Chị chỉ biết tháng sau tiền tăng ca ít đi, còn tiền học của con thì vẫn thế."), nguoc=True),
 # ---- Chương 3
 dict(k='call', ch='Chương 3 – Lần trước: năm 2023', cap=('"NĂM ĐÓ CHUYỀN CHÚ', 'HẾT TĂNG CA TỪ THÁNG BA"'), cols=CC, moc=True, call=dict(ten='Chú Ba (hàng xóm)', phu='Đang gọi', mau=V_, loi=[
        'Năm 2023 chuyền chú hết tăng ca', 'Rồi chuyền bên cạnh giải tán', 'Chú về hưu sớm từ đó']),
      say=("Sáng thứ Bảy, chú Ba gọi sang, kể chuyện năm hai nghìn không trăm hai mươi ba. Năm ấy chuyền của chú hết tăng ca từ tháng ba, rồi chuyền bên cạnh giải tán. "
           "Chú Ba cũng là nhân vật hư cấu, nhưng những con số năm ấy thì có thật.")),
 dict(k='giay', short=True, cap=('NĂM 2023: XUẤT KHẨU', 'GIẢM 9,2%'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC: DỆT MAY NĂM 2023', so='VITAS, theo Nhân Dân 23/11/2023', dau='LẦN TRƯỚC', dieu=[
        ('Xuất khẩu cả năm (ước)', '40,3 TỶ USD'), ('So với năm 2022', 'GIẢM 9,2%'), ('Thị trường Mỹ', 'HƠN 11 TỶ USD'), ('Đơn hàng', 'GIẢM')]),
      say=("Theo VITAS, năm hai nghìn không trăm hai mươi ba, dệt may xuất khẩu ước bốn mươi phẩy ba tỷ đô, giảm chín phẩy hai phần trăm, vì đơn hàng giảm.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: Mỹ là khách lớn nhất', V_), ('Giống: Bangladesh tăng lương may', V_), ('Khác: năm 2023 xuất khẩu giảm', G_), ('Khác: nay chờ đàm phán thuế Mỹ', R_)],
      say=("So với lần trước, hai điểm giống. Mỹ vẫn là khách hàng lớn nhất. Và cuối năm hai nghìn không trăm hai mươi ba, Bangladesh cũng tăng lương tối thiểu ngành may, lên khoảng một trăm mười ba đô. "
           "Hai điểm khác. Năm ấy xuất khẩu giảm, năm nay ước cao hơn năm ấy gần tám tỷ đô. "
           "Và năm nay có thêm một ẩn số mà năm ấy không có: kết quả đàm phán thuế quan với Mỹ, tức mức thuế Mỹ thu trên hàng nhập từ Việt Nam.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TRƯA THỨ BẢY · PHÒNG KHÁCH', ('CÂU HỎI', 'VẪN CÒN ĐÓ'),
    ("Hạnh tắt máy, ngồi lâu bên bàn. Cuộn vải, tờ phiếu lương, câu của chú Ba, chị chưa ghép được ba chuyện ấy lại với nhau. "
     "Chiều đó, chị tìm đến văn phòng em."), nguoc=True),
 # ---- Chương 4
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHIỀU THỨ BẢY · VĂN PHÒNG', ('"XUẤT 48 TỶ ĐÔ', 'SAO TỔ EM BỚT GIỜ?"'),
    ("Hạnh hỏi thẳng: nước mình bán được bốn mươi tám tỷ đô, sao tổ em lại bớt giờ làm? "
     "Em bảo: câu trả lời nằm ngay trong ba chi tiết, ghép theo đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHI TIẾT 1 · CUỘN VẢI', ('CHI TIẾT 1: CUỘN VẢI NHẬP', 'GỘP CẢ NGÀNH, NHẬP HƠN NỬA'),
    ("Chi tiết một, những cuộn vải in chữ nước ngoài. Gộp cả ngành, tiền nhập nguyên liệu bằng hơn nửa tiền xuất khẩu. "
     "Nhưng VITAS tính theo cách khác: khoảng một nửa giá trị hàng dệt may vẫn tạo ra trong nước. Phần ấy chia cho xưởng, chủ, ngân hàng, nhà cung cấp trong nước, và người thợ."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHI TIẾT 2 · PHIẾU LƯƠNG', ('CHI TIẾT 2: PHIẾU LƯƠNG', 'SÀN LƯƠNG VÙNG I: 5,31 TRIỆU'),
    ("Chi tiết hai, tờ phiếu lương. Em giả định xưởng chị ở vùng một, nơi lương tối thiểu là năm triệu ba trăm mười nghìn đồng, và lương cơ bản của chị chỉ nhỉnh hơn mức ấy. "
     "Gần một nửa phiếu lương là tiền sản phẩm và tăng ca, tức là thu nhập của chị đi theo số giờ máy chạy, chứ không đi theo con số xuất khẩu cả nước.")),
 dict(k='bars', anh=HCM, cap=('KHÁC CÁCH ĐO', 'CHỈ ĐỂ HÌNH DUNG'), cols=CR, moc=True,
      top='TRIỆU ĐỒNG MỖI THÁNG · KHÁC CÁCH ĐO, CHỈ ĐỂ HÌNH DUNG · EM TỰ TÍNH (CỘT 1)',
      bars=[('Chia đều/người', 13.9, V_, 'gần 14'), ('Lương BQ dệt may', 11.7, R_, '11,7 (2025)'), ('Tối thiểu vùng I', 5.31, X_, '5,31')],
      say=("Theo một bài trên trang VCCI tháng bảy, lương bình quân ngành dệt may năm hai nghìn không trăm hai mươi lăm khoảng mười một phẩy bảy triệu đồng mỗi tháng. "
           "Hai số đo khác nhau, đặt cạnh chỉ để hình dung. Phần chia đều còn phải trả điện, thuê xưởng, máy móc, lãi vay, lợi nhuận, chứ không phải lương.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 3 · CÂU CỦA CHÚ BA', ('CHI TIẾT 3: CẮT TĂNG CA TRƯỚC', 'QUÝ 2/2023 GIẢM 142.500 NGƯỜI'),
    ("Chi tiết ba, câu chú Ba: đơn xuống thì cắt tăng ca trước, rồi tới người. Lần trước đúng như thế. "
     "Theo Tổng cục Thống kê, riêng quý hai năm ấy, lao động ngành dệt may giảm một trăm bốn mươi hai nghìn năm trăm người so với quý trước, vì đơn hàng giảm."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'TIỀN CÔNG ĐI THEO GIỜ MÁY CHẠY'), cols=CC, moc=True,
      items=[('Cả ngành nhập nhiều nguyên liệu', V_), ('Lương nhà mình đi theo giờ làm', V_), ('Đơn xuống: tăng ca đi trước', V_)],
      say=("Ghép lại, câu hỏi đúng không phải là cả nước xuất khẩu bao nhiêu. Câu hỏi đúng là trong lương nhà mình, bao nhiêu là phần chắc chắn. "
           "Và nếu tăng ca dừng, phần ấy có đủ chi tiêu một tháng hay chưa.")),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường cho nhà Hạnh', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ HẠNH'), cols=CC, moc=True,
      cards=[('CHI THEO', 'Lương cơ bản', 'Không trông tăng ca'), ('TĂNG CA', 'Vào quỹ dự phòng', 'Đủ 3 tháng chi tiêu'), ('TAY NGHỀ', 'Học thêm khâu khó', 'Hỏi công đoàn, tổ trưởng')],
      say=("Nhà Hạnh có ba con đường. Một, lập ngân sách chi tiêu theo lương cơ bản và tiền sản phẩm, coi tiền tăng ca là khoản thêm, không phải khoản chắc. "
           "Hai, tháng nào có tăng ca thì để riêng phần ấy vào quỹ dự phòng, tức khoản tiền chỉ dùng khi mất thu nhập, đến khi đủ ba tháng chi tiêu. "
           "Ba, hỏi công đoàn hoặc tổ trưởng về lớp học thêm những khâu khó, để tay nghề không chỉ gắn với một mã hàng.")),
 dict(k='chat', cap=('"MẸ ƠI, HỌC ÔN THI', 'CON XIN ĐỔI SANG HỌC NHÓM"'), cols=CC, moc=True, chat=dict(ten='Bé Na', tv='Đang hoạt động', gio='19:15', mau=G_, msgs=[
        ('Bé Na', 'Mẹ ơi con nghe bố kể chuyện tăng ca rồi'),
        ('Bé Na', 'Con xin đổi sang lớp học nhóm, rẻ hơn một nửa'),
        ('me', 'Để mẹ tính, con cứ học cho tốt đã')]),
      say=("Tối Chủ nhật, bé Na nhắn cho mẹ: con nghe bố kể chuyện tăng ca rồi, con xin đổi sang lớp học nhóm, rẻ hơn một nửa. "
           "Hạnh đọc ba lần mới trả lời: để mẹ tính.")),
 dict(k='giay', cap=('KẾ HOẠCH MỚI', 'TĂNG CA VÀO QUỸ RIÊNG'), cols=CC, moc=True, giay=dict(
        tieu_de='KẾ HOẠCH TIỀN NHÀ HẠNH (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính', dau='VÍ DỤ', dieu=[
        ('Chi tiêu tháng tính theo', 'LƯƠNG CƠ BẢN + SẢN PHẨM'), ('Tiền tăng ca nếu có', 'VÀO QUỸ DỰ PHÒNG'), ('Học thêm của Na', 'GIỮ, TÌM LỚP RẺ HƠN'), ('Tháng Giêng', 'HỎI LỊCH ĐƠN TỪ GIỮA THÁNG 12')]),
      say=("Hai vợ chồng viết lại kế hoạch. Chi tiêu tháng tính theo lương cơ bản cộng tiền sản phẩm của Hạnh và tiền công của Toàn. "
           "Tháng nào còn tăng ca thì bỏ hết vào quỹ dự phòng. "
           "Giữa tháng mười hai, Hạnh sẽ hỏi lịch đơn tháng Giêng.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'TỐI CHỦ NHẬT · PHÒNG KHÁCH', ('ÍT TĂNG CA HƠN', 'NHƯNG KHÔNG CÒN BẤT NGỜ'),
    ("Tờ kế hoạch dán lên tủ. Số tiền không nhiều hơn, nhưng lần đầu tiên trong mười chín năm, Hạnh biết rõ phần nào trong lương của mình là chắc chắn. "
     "Toàn nói: bốn mươi tám tỷ đô là của cả nước, còn nhà mình cứ lo cho phần của nhà mình.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'NẾU TĂNG CA DỪNG 3 THÁNG?'), cols=CC, moc=True,
      items=[('A. Lương cơ bản đủ chi, có quỹ', G_), ('B. Thiếu, nhưng có quỹ 3 tháng', V_), ('C. Thiếu, chưa có quỹ dự phòng', R_)],
      say=("Phép thử cho nhà có người làm hàng xuất khẩu. Anh chị lấy phiếu lương ba tháng gần nhất, gạch hết dòng tăng ca, rồi so phần còn lại với chi tiêu một tháng của cả nhà. "
           "A, phần còn lại vẫn đủ chi, và đã có quỹ dự phòng. B, phần còn lại không đủ, nhưng quỹ dự phòng chống được ba tháng. "
           "C, không đủ, mà chưa có quỹ dự phòng. Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo nhà mình.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN TẾT'), cols=CC, moc=True,
      items=[('Kết quả đàm phán thuế với Mỹ', V_), ('Số xuất khẩu cả năm chính thức', V_), ('Lịch đơn tháng Giêng ở xưởng', V_)],
      say=("Ba điều nên theo dõi. Một, kết quả đàm phán thuế quan giữa Việt Nam và Mỹ, vì VITAS nói mục tiêu năm sau phụ thuộc nhiều vào đó. "
           "Hai, số xuất khẩu dệt may cả năm chính thức của cơ quan hải quan, xem có đúng mức bốn mươi tám tỷ đã ước. "
           "Ba, lịch đơn hàng tháng Giêng ở chính xưởng của anh chị.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('ĐƠN HÀNG LÊN XUỐNG', 'QUỸ NHÀ MÌNH ĐỨNG YÊN'),
    ("Sáng thứ Hai, chú Ba lại nói câu cũ: đơn xuống thì cắt tăng ca trước. Lần này Toàn cười, rót trà cho chú: "
     "nhà con giờ chi theo lương cơ bản rồi chú ạ, tăng ca có thì để dành, không có thì thôi."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('XUẤT KHẨU, LƯƠNG, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Xuất khẩu, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin xuất khẩu và vĩ mô mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Muốn tính quỹ dự phòng, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'NẾU TĂNG CA DỪNG 3 THÁNG?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: nếu tăng ca dừng ba tháng, nhà anh chị ở mức nào? A, lương cơ bản vẫn đủ chi. B, không đủ nhưng có quỹ ba tháng. Hay C, chưa có quỹ? "
           "Nhà nào chọn C thì kể em nghe định để dành từ khoản nào nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Xuất 48 Tỷ Đô, Nhập 26,6 Tỷ: Thợ May Còn Lại Bao Nhiêu?'
MT = ("Dệt may Việt Nam năm 2026 ước xuất khẩu 48 tỷ USD, nhưng phải nhập khoảng 26,6 tỷ USD vải, sợi, bông, phụ liệu. Chị Hạnh, 19 năm ngồi chuyền may, đọc tin xuất khẩu 48 tỷ USD đúng hôm tổ chuyền báo bớt tăng ca. "
      "Phần ở lại Việt Nam là bao nhiêu, đến tay người thợ được mấy, vì sao đơn nhiều hơn mà tiền không nhiều hơn? Ba chi tiết, một lần trước (năm 2023) và một phép thử 5 phút cho nhà có người làm hàng xuất khẩu. "
      "Hạnh, Toàn, bé Na, chú Ba, tổ trưởng là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• Thời báo Tài chính Việt Nam 30/11/2026 (Chủ tịch VITAS, họp báo 30/11): xuất khẩu dệt may 2026 ước 48 tỷ USD; 10 tháng 39,84 tỷ USD; nhập nguyên phụ liệu ước 26,6 tỷ USD; xuất siêu khoảng 21,4 tỷ USD; tỷ lệ giá trị gia tăng 50,5%; hàng may mặc Việt Nam số 1 tại Mỹ, thị phần 22,6%; EU từ vị trí thứ 6 lên thứ 4. Cùng số: Báo Đầu tư (VCCI) 1/12/2026, Việt Báo 30/11/2026\n"
      "• Mekong ASEAN 30/11/2026 (VITAS): thị phần may mặc tại Mỹ 22,6%, gần gấp đôi Trung Quốc 11,9%\n"
      "• Việt Báo 30/11/2026: mục tiêu năm sau phụ thuộc nhiều vào kết quả đàm phán thuế quan với phía Mỹ\n"
      "• VietnamPlus 1/8/2026: ngành dệt may tạo việc làm cho hơn 3,3 triệu lao động; có doanh nghiệp số đơn hàng 6 tháng đầu năm tăng hơn 20% nhưng doanh thu đơn hoàn thành gần như đi ngang\n"
      "• VCCI 8/7/2026: lương bình quân ngành dệt may năm 2025 khoảng 11,7 triệu đồng/tháng\n"
      "• Tạp chí Công Thương (Nghị định 293/2025/NĐ-CP): lương tối thiểu vùng I từ 1/1/2026 là 5,31 triệu đồng/tháng\n"
      "• Đại biểu Nhân dân 26/11/2026: Bangladesh tăng 36% lương tối thiểu ngành may, bậc thấp nhất 17.000 taka (136 USD)/tháng, áp dụng từ 1/12/2026\n"
      "• Thị trường Tài chính Tiền tệ 1/12/2026: tỷ giá trung tâm 25.685 đồng/USD\n"
      "• Lần trước – Nhân Dân 23/11/2023 (VITAS): xuất khẩu dệt may 2023 ước 40,3 tỷ USD, giảm 9,2%, đơn hàng giảm; Mỹ hơn 11 tỷ USD. Báo Đầu tư 30/6/2023 (Tổng cục Thống kê): quý II/2023 lao động dệt may giảm 142.500 người so với quý trước do đơn hàng giảm. Dawn (AFP) 8/11/2023: Bangladesh nâng lương tối thiểu ngành may lên 12.500 taka (113 USD)\n"
      "• Em tự tính: 26,6 ÷ 48 = 55,4% (gộp cả ngành: cứ 10 đô xuất khẩu, nhập hơn 5,5 đô nguyên phụ liệu; VITAS tính tỷ lệ giá trị gia tăng khoảng 50,5%, theo Thời báo Tài chính VN 30/11/2026); 21,4 tỷ USD ÷ 3,3 triệu lao động × 25.685 ÷ 12 ≈ 13,9 triệu đồng/người/tháng (chỉ để hình dung, KHÔNG phải lương; khác cách đo với lương bình quân); 48 − 40,3 = 7,7 (gần 8 tỷ USD). "
      "Ví dụ giả định nhà Hạnh: phiếu lương 10,5 triệu (cơ bản 5,8 + sản phẩm 2,2 + tăng ca 2,5). Mốc A/B/C (quỹ 3 tháng chi tiêu) là mốc tự đặt để soi.\n\n"
      "Xuất khẩu, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính quỹ dự phòng cho nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-08', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 8/12 đã đủ thì chuyển 9/12 17:00 hoặc kho dự phòng (dùng được tới khi có số xuất khẩu cả năm chính thức, đầu 1/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['xuất khẩu dệt may 2026', 'dệt may 48 tỷ USD', 'VITAS', 'nguyên phụ liệu dệt may', 'lương công nhân may', 'tăng ca', 'đơn hàng dệt may', 'Bangladesh dệt may', 'quỹ dự phòng', 'chứng khoán Huy Nguyễn'],
    bia_hook=['CẢ NGÀNH 10 ĐÔ', 'NHẬP HƠN 5 ĐÔ'], badge='CẢ NGÀNH DỆT MAY 2026', bia_anh=HCM,
    bia_hook_b=['HÀNG BÁN ĐƯỢC', 'BỚT TĂNG CA?'], badge_b='CHUYỆN CHỊ THỢ MAY',
    bia_hook_c=['THỢ MAY', 'CÒN BAO NHIÊU?'], badge_c='LƯƠNG DỆT MAY 11,7TR',
    reel_hook='XUẤT KHẨU DỆT MAY 48 TỶ ĐÔ|26,6 TỶ QUAY RA NHẬP NGUYÊN LIỆU???',
    fb_post=("Dệt may 2026 ước xuất khẩu 48 tỷ USD, nhưng phải nhập khoảng 26,6 tỷ USD nguyên phụ liệu (VITAS, 30/11/2026).\n"
             "👉 Cả ngành: cứ 10 đô xuất khẩu, nhập hơn 5 đô nguyên phụ liệu\n👉 Có doanh nghiệp số đơn tăng hơn 20% mà doanh thu gần như đi ngang\n"
             "Nếu tăng ca dừng 3 tháng, nhà anh chị trụ được không?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: XUẤT 48 TỶ ĐÔ DỆT MAY, NHẬP 26,6 TỶ NGUYÊN LIỆU (NV1 4/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
