# -*- coding: utf-8 -*-
# NV1 27/12/2026 – VIDEO DÀI kênh chính "Malaysia giàu gấp 3 Việt Nam, vì sao hơn 30 năm vẫn chưa thành nước giàu – chạm lương nhà mình ra sao" (KEY CH0201ML, lô 20261227_0101, đăng thứ Bảy 2/1/2027 07:00)
# LỜI GIẢI (không để lộ trước chương ghép): 1) vạch bút chì trên khung cửa = vạch "nước giàu" cũng dời lên mỗi năm; 2) tấm ảnh cũ của bố Farid = hai đời vẫn làm khâu lắp ráp, kiểm tra; 3) phiếu lương Farid = trong 100 đồng GDP, người làm công nhận khoảng 34 đồng nên lương không gấp 3.
# Nguồn (mở 27/12/2026):
#  - IMF DataMapper WEO 10/2026: NGDPDPC 2026 MYS 15.981,3 / VNM 5.259,4; 2024 MYS 12.624,7 / VNM 4.535,5; 1980 MYS 1.927,0 / KOR 1.744,8; 2026 KOR 43.511,9; 2031 MYS 21.320 / VNM 7.609. PPPPC 2026 MYS 47.453 / VNM 19.974. Tăng trưởng (NGDP_RPCH): MYS 1992 8,9%, 2026 5,2%; VNM 2026 8,4%.
#  - Tiền Phong 4/7/2026 (World Bank): GNI/người VN 4.490 (2024) lên 4.970 USD (2025); ngưỡng thu nhập cao trên 14.375 USD; VN mất 17 năm từ TB thấp lên TB cao.
#  - World Bank API (NY.GNP.PCAP.CD, cập nhật 16/12/2026): GNI/người MYS 1992 2.900; 2025 12.400. The Star 1/8/2026: 2025 US$12.380, còn cách ngưỡng 14.375. (The Star 28/7/2026: bộ trưởng tính theo cách khác 13.351 USD, còn thiếu 7,1% – không dùng.)
#  - World Bank OGHIST (bảng phân loại lịch sử): Malaysia lên nhóm TB cao theo số năm 1992 và ở đó tới nay; ngưỡng thu nhập cao theo số 1992: trên 8.355 USD. Hàn Quốc thu nhập cao theo số 1995, rớt lại 1998–2000, trở lại từ 2001.
#  - Fulcrum (ISEAS) 11/9/2026: Malaysia ở nhóm TB cao 30 năm; mục tiêu chạm ngưỡng vào 2020 không đạt; khoảng 44% cử nhân mới ra trường làm việc dưới trình độ (dẫn World Bank).
#  - DOSM: Khảo sát lương 2025 (21/9/2026): lương bình quân công dân Malaysia 3.803 RM (2025), 3.652 RM (2024); nhóm tay nghề cao 5.799 RM, trung bình 2.714 RM (2025). GDP theo thu nhập 2025: người lao động 33,9%, thặng dư kinh doanh 62,0%, thuế ròng 4,1%.
#  - ILOSTAT (EAR_EMTA_SEX_CUR_NB): VN 2024 8.579.562 đ = 355,0 USD/tháng. (Chuỗi ILO của Malaysia dừng ở 2020 = đúng số bình quân của khảo sát DOSM, nên so 2 bảng này là cùng kiểu đo: bình quân tháng người làm công, khảo sát.)
#  - Tỷ giá bình quân 2024 (World Bank PA.NUS.FCRF): 4,5764 RM/USD. Bank Negara Malaysia 24/12/2026: 4,134–4,159 RM/USD. USD/VND 24/12/2026: 26.060 (dữ liệu tỷ giá web).
#  - data.gov.my, giá xăng tuần từ 24/12/2026 (Bộ Tài chính Malaysia): RON95 thị trường 3,37 RM; mức trợ giá BUDI95 1,99 RM (tối đa 300 lít/tháng). paultan.org 25/9/2025 (đăng lại FAQ Bộ Tài chính Malaysia): "All Malaysian citizens with an active driving licence are eligible"; "non-citizens will be charged the non-subsidised price". VietBao.vn 24/12/2026 (liên Bộ, từ 15h 24/12): E10 RON95-III 18.630 đ/lít.
#  - MIDA 17/7/2024: 1972 nhà máy lắp ráp chip nước ngoài đầu tiên ở Penang; Malaysia chiếm 13% khâu kiểm tra và đóng gói chip toàn cầu. Entrepreneur Asia Pacific 17/8/2026: Penang muốn chuyển sang thiết kế chip, tầm nhìn 2040; hơn 45 công ty thiết kế.
#  - Cục Thống kê (thông cáo quý IV và năm 2025): lao động qua đào tạo có bằng, chứng chỉ 29,2%. Dân số, tỷ lệ 65+ (World Bank): MYS 1992 18,8 triệu, 3,6%; VNM 2025 101,6 triệu, 9,5%.
#  - Thị trường Tài chính Tiền tệ 3/12/2026 (Cục Thống kê): CPI bình quân 11 tháng 2026 +4,44%.
# Em tự tính (python): 15.981/5.259 = 3,04; sức mua 47.453/19.974 = 2,38; 12.625/4.536 = 2,78 (2024); lương 2024: 3.652/4,5764 = 798 USD; 798/355 = 2,25 lần. 1 RM = 26.060/4,1465 = 6.285 đ:
#   xăng 3,37 RM = 21.180 đ; 1,99 RM = 12.507 đ; 5.799 RM = 36,4 triệu; 2.714 RM = 17,1 triệu. GDP/người/tháng 2026: 34,7 và 11,4 triệu đ. 2.900/8.355 = 34,7%; 12.400/14.375 = 86,3%; 4.970/14.375 = 34,6%. 43.512/15.981 = 2,72.
#   Ví dụ phép thử: 15 lên 15,5 triệu = +3,3%; tổng 18 lên 20 triệu = +11,1%. 101,6/18,8 = 5,4 lần.
# Mốc truyện: thứ Hai 28/12 (tối) -> thứ Ba 29/12 (cà phê, tối) -> thứ Tư 30/12 (ngân hàng sáng, văn phòng chiều) -> thứ Năm 31/12 (kết). Đăng 2/1.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261227_0101'
KEY = 'CH0201ML'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HN = 'ov:Hanoi skyline night||Hanoi skyline'
KLN = 'ov:Kuala Lumpur skyline night||Kuala Lumpur skyline'
SEL = 'ov:Seoul skyline night||Seoul skyline'
KL = 'File:58 Kuala Lumpur sunrise city skyline with Petronas Towers and KL Tower.jpg||Kuala Lumpur skyline'
CAU = 'File:20111022 Sunrise - Penang Bridge.jpg||Penang Bridge'
CANG = 'File:Haiphong industrial park and docks in 2015 02.jpg'
PHO = 'File:Old Quarter street scene, Hanoi (9) (38441045676).jpg'
XEMAY = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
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

THINH = 'hung'; VY = 'linh'; FARID = 'quang'
S = [
 dict(k='noti', ch='Mở đầu', cap=('MALAYSIA GẤP 3 VIỆT NAM', 'GDP BÌNH QUÂN ĐẦU NGƯỜI'), cols=CR, noti=dict(gio='20:15', ngay='Thứ Hai 28/12', items=[
        ('Tin nhắn', 'Farid – đồng nghiệp người Malaysia', 'Sang Malaysia làm với tôi không?', G_),
        ('Tin tức', 'Dẫn số IMF, năm 2026', 'Malaysia 15.981 USD một người, Việt Nam 5.259 USD', V_)]),
      say=("Nếu có người rủ sang một nước giàu gấp ba nước mình để làm, anh chị có đi không? "
           "Tối thứ Hai, anh Thịnh, kỹ sư một nhà máy điện tử ở Bắc Ninh, nhận đúng lời rủ ấy. Farid, đồng nghiệp người Malaysia đang công tác ở Bắc Ninh, rủ anh sang Penang, một bang công nghiệp của Malaysia.")),
 D3('pk', (THINH, 'dienthoai', 'smile'), (VY, 'noi', 'worried'), 'TỐI THỨ HAI · NHÀ ANH THỊNH', ('"GIÀU GẤP BA', 'THÌ LƯƠNG GẤP BA À?"'),
    ("Chị Vy, vợ anh, đang gấp quần áo thì dừng tay, hỏi luôn: giàu gấp ba thì lương có gấp ba không? "
     "Anh Thịnh mở miệng định gật, rồi lại thôi. Hai đứa nhỏ đang học bài trong phòng, anh nói khẽ: để mai anh gặp Farid hỏi cho rõ.")),
 dict(k='bignum', short=True, anh=KLN, cap=('GẤP 3 LẦN VIỆT NAM', 'VẪN CHƯA LÀ NƯỚC GIÀU'), cols=CR,
      value=3, fmt='{:.0f}', unit=' LẦN', top='MALAYSIA SO VỚI VIỆT NAM · GDP BÌNH QUÂN ĐẦU NGƯỜI 2026, TÍNH BẰNG USD · IMF ƯỚC, BẢN 10/2026',
      sub='Malaysia 15.981 USD · Việt Nam 5.259 USD', col=G_,
      say=("Chuyện lạ là thế này. Malaysia làm ra gấp ba lần mình trên mỗi đầu người, vậy mà hơn ba mươi năm nay, Ngân hàng Thế giới vẫn chưa xếp họ vào nhóm nước giàu. "
           "Vì sao? Và dính gì tới lương nhà mình? Cuối phim có phép thử năm phút.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Vạch bút chì trên khung cửa', V_), ('2. Tấm ảnh cũ của bố Farid', V_), ('3. Tờ phiếu lương của Farid', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, mấy vạch bút chì trên khung cửa nhà anh Thịnh. "
           "Hai, tấm ảnh cũ của bố Farid. Ba, tờ phiếu lương Farid cho xem.")),
 # ---- Chương 1
 dict(k='text', ch='Chương 1 – Malaysia hơn mình mấy lần?', anh=KL, cap=('GDP BÌNH QUÂN ĐẦU NGƯỜI', 'CẢ NƯỚC LÀM RA, CHIA ĐỀU'), cols=CC,
      say=("GDP bình quân đầu người là lấy hết những gì cả nước làm ra trong một năm, chia đều cho từng người dân.")),
 dict(k='giay', cap=('CHIA RA TỪNG THÁNG', 'CHO DỄ HÌNH DUNG'), cols=CC, moc=True, giay=dict(
        tieu_de='MỖI NGƯỜI LÀM RA BAO NHIÊU MỘT THÁNG?', so='IMF 10/2026, số ước 2026 · quy ra đồng theo tỷ giá 24/12/2026, em tự tính', dau='EM TÍNH', dieu=[
        ('Malaysia', 'KHOẢNG 34,7 TRIỆU ĐỒNG'), ('Việt Nam', 'KHOẢNG 11,4 TRIỆU ĐỒNG'), ('Chênh nhau', 'HƠN 23 TRIỆU ĐỒNG')]),
      say=("Đổi ra từng tháng: mỗi người Malaysia làm ra gần ba mươi lăm triệu đồng, mỗi người Việt hơn mười một triệu.")),
 dict(k='text', anh=PHO, cap=('TÍNH CẢ GIÁ CẢ HAI NƯỚC', 'CÒN HƠN KHOẢNG 2,4 LẦN'), cols=CC,
      say=("Bên họ nhiều thứ cũng đắt hơn. Tính cả giá cả từng nước, khoảng cách còn khoảng hai phẩy bốn lần.")),
 dict(k='giay', cap=('NHÓM NƯỚC GIÀU', 'CẢ HAI ĐỀU CHƯA TỚI'), cols=CC, moc=True, giay=dict(
        tieu_de='THU NHẬP BÌNH QUÂN ĐẦU NGƯỜI, NĂM 2025', so='World Bank · Tiền Phong 4/7/2026 · The Star 1/8/2026 · thước GNI, khác thước GDP của IMF', dau='TIN THẬT', dieu=[
        ('Nhóm thu nhập cao', 'PHẢI TRÊN 14.375 USD'), ('Malaysia', '12.400 USD'), ('Việt Nam', '4.970 USD')]),
      say=("Còn nước giàu là gì? Ngân hàng Thế giới đặt ra một mức. Tính theo năm hai nghìn không trăm hai mươi lăm, phải trên mười bốn nghìn đô một người. Malaysia mới hơn mười hai nghìn.")),
 dict(k='giay', cap=('LÚC NÃY GẦN 16.000 USD', 'SAO VẪN CHƯA QUA?'), cols=CR, moc=True, giay=dict(
        tieu_de='HAI SỐ CỦA MALAYSIA, HAI CÁCH ĐO', so='IMF 10/2026 · World Bank, số năm 2025', dau='TIN THẬT', dieu=[
        ('GDP năm 2026, IMF ước', '15.981 USD'), ('Thu nhập năm 2025, World Bank', '12.400 USD'), ('Để xếp nhóm nước', 'CHỈ DÙNG SỐ THỨ HAI')]),
      say=("Khoan, lúc nãy là gần mười sáu nghìn, sao vẫn chưa qua? Vì số đó là GDP, ước cho năm hai nghìn không trăm hai mươi sáu. "
           "Còn Ngân hàng Thế giới xét thu nhập, theo số năm trước đó, và cách quy đổi cũng khác.")),
 dict(k='giay', cap=('THÁNG 7 VỪA RỒI', 'VIỆT NAM LÊN MỘT BẬC'), cols=CC, moc=True, giay=dict(
        tieu_de='VIỆT NAM VÀO NHÓM THU NHẬP TRUNG BÌNH CAO', so='World Bank, theo Tiền Phong 4/7/2026', dau='TIN THẬT', dieu=[
        ('Bậc trước đó', 'MẤT KHOẢNG 17 NĂM'), ('Bậc mới', 'TRUNG BÌNH CAO'), ('Malaysia ở bậc này', 'HƠN 30 NĂM')]),
      say=("Tháng Bảy vừa rồi, Việt Nam được xếp lên nhóm thu nhập trung bình cao, cùng nhóm với Malaysia. Có điều họ đã ở đó hơn ba mươi năm.")),
 dict(k='text', anh=CAU, cap=('BẪY THU NHẬP TRUNG BÌNH', 'LÊN KHÚC GIỮA RỒI Ở RẤT LÂU'), cols=CC,
      say=("Người ta gọi đó là bẫy thu nhập trung bình. Nói đơn giản: một nước thoát nghèo khá nhanh, lên tới khúc giữa cầu thang, rồi ở đó rất lâu.")),
 D3('cf', (FARID, 'noi', 'smile'), (THINH, 'noi', 'smile'), 'SÁNG THỨ BA · QUÁN NƯỚC GẦN NHÀ MÁY', ('"ẢNH BỐ TÔI HỒI TRẺ', 'CHỤP Ở PENANG ĐẤY"'),
    ("Sáng thứ Ba, Farid hẹn anh Thịnh ra quán nước. Farid rút ví, khoe tấm ảnh cũ đã ố vàng: bố anh hồi trẻ, chụp ở Penang năm một nghìn chín trăm chín mươi tư. "
     "Anh Thịnh cầm tấm ảnh xem rất lâu, rồi bật cười. Farid cũng cười theo, cất ảnh vào ví, không nói gì thêm.")),
 D3('cf', (THINH, 'noi', 'worried'), (FARID, 'noi', 'smile'), 'SÁNG THỨ BA · QUÁN NƯỚC GẦN NHÀ MÁY', ('"TÔI HỎI THẬT', 'BÊN ĐÓ SỐNG THẾ NÀO?"'),
    ("Anh Thịnh hỏi thật, sống bên đó ra sao. Farid kể đường sá tốt, trường học ổn, cuối tuần đưa con ra biển. Rồi Farid im một lúc, khuấy ly cà phê, "
     "mở điện thoại tìm một tấm ảnh khác, dặn anh Thịnh cứ xem rồi tự nghĩ."), nguoc=True),
 dict(k='chat', cap=('TỜ PHIẾU LƯƠNG', 'FARID GỬI RIÊNG'), cols=CC, moc=True, chat=dict(ten='Farid – Penang', tv='Đang hoạt động', gio='09:40', mau=G_, msgs=[
        ('Farid', 'Phiếu lương tháng trước của tôi đây'),
        ('me', 'Đây là cả tháng à?'),
        ('Farid', 'Cả tháng. Anh cứ mang về bàn với vợ')]),
      say=("Farid gửi sang ảnh chụp tờ phiếu lương tháng trước. Anh Thịnh phóng to, xem lại, rồi hỏi: đây là cả tháng à? Farid bảo cứ mang về bàn với vợ.")),
 D3('pk', (VY, 'noi', 'worried'), (THINH, 'noi', 'worried'), 'TỐI THỨ BA · NHÀ ANH THỊNH', ('BÉ TÔM ĐỨNG BÊN KHUNG CỬA', 'MẶT PHỤNG PHỊU'),
    ("Tối đó, bé Tôm, con út, đứng bên khung cửa có mấy vạch bút chì, mặt phụng phịu. Chị Vy dỗ con xong, quay ra hỏi chồng xem đi hay ở. Anh chỉ bảo để tính đã.")),
 dict(k='giay', cap=('BA CÂU HỎI', 'TRƯỚC KHI TRẢ LỜI FARID'), cols=CC, giay=dict(
        tieu_de='BA CÂU CHỊ VY GHI RA GIẤY', so='Tối thứ Ba 29/12', dau='SỔ TAY', dieu=[
        ('Câu 1', 'VẠCH BÚT CHÌ THÌ LIÊN QUAN GÌ?'), ('Câu 2', 'TẤM ẢNH CŨ THÌ LIÊN QUAN GÌ?'), ('Câu 3', 'PHIẾU LƯƠNG THÌ LIÊN QUAN GÌ?')]),
      say=("Vạch bút chì thì liên quan gì? Tấm ảnh cũ thì liên quan gì? Tờ phiếu lương thì liên quan gì tới chuyện một nước giàu hay chưa giàu?")),
 D3('nh', (VY, 'noi', 'smile'), (THINH, 'noi', 'smile'), 'SÁNG THỨ TƯ · QUẦY NGÂN HÀNG', ('"CHỒNG EM ĐI XA', 'GỬI TIỀN VỀ THẾ NÀO?"'),
    ("Sáng thứ Tư, hai vợ chồng ra ngân hàng hỏi chuyện gửi tiền về. Chị nhân viên dặn hỏi rõ hai thứ: phí chuyển và tỷ giá."), nv=True),
 # ---- Chương 2
 D3('vp', ('huy', 'chitay', 'smile'), (THINH, 'noi', 'worried'), 'CHIỀU THỨ TƯ · VĂN PHÒNG', ('"GIÀU GẤP BA MÀ SAO', 'HỌ VẪN CHƯA GIÀU?"'),
    ("Chiều thứ Tư, hai vợ chồng ghé em. Đi hay ở là chuyện của nhà anh Thịnh, em không quyết thay. "
     "Em chỉ ghép ba chi tiết, theo đúng thứ tự, rồi trả lời thẳng câu chị Vy hỏi tối thứ Hai."), ch='Chương 2 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'smile'), 'CHI TIẾT 1 · VẠCH BÚT CHÌ', ('CHI TIẾT 1: CÁI VẠCH', 'CŨNG CAO LÊN'),
    ("Chi tiết một, vạch bút chì. Chị Vy kể Tôm phụng phịu vì năm nào cũng cao thêm mà vẫn chưa bằng anh Bi. Bởi anh Bi cũng lớn. "
     "Vạch nước giàu cũng vậy: Ngân hàng Thế giới chỉnh lại hằng năm, và lâu dài thì nó cao dần lên."), nguoc=True),
 dict(k='bignum', short=True, anh=KL, cap=('TỪ 35% LÊN 86%', 'CỦA VẠCH NƯỚC GIÀU'), cols=CC, moc=True,
      value=86, fmt='{:.0f}', unit='%', top='THU NHẬP NGƯỜI MALAYSIA SO VỚI VẠCH NƯỚC GIÀU, SỐ NĂM 2025 · WORLD BANK, PHẦN TRĂM EM TỰ TÍNH',
      sub='Số năm 1992: khoảng 35%', col=G_,
      say=("Năm một nghìn chín trăm chín mươi hai, thu nhập người Malaysia bằng khoảng ba mươi lăm phần trăm cái vạch. Nay khoảng tám mươi sáu phần trăm. "
           "Công bằng mà nói, họ vẫn đang tới gần, chỉ là rất lâu.")),
 D3('vp', ('huy', 'chitay', 'smile'), (THINH, 'noi', 'worried'), 'CHI TIẾT 2 · TẤM ẢNH CŨ', ('CHI TIẾT 2: HAI ĐỜI', 'VẪN MỘT KHÂU'),
    ("Chi tiết hai, tấm ảnh cũ. Anh Thịnh bật cười vì hai bố con mặc áo gần giống nhau, làm gần như một việc: lắp ráp rồi kiểm tra. Bố làm khâu ấy, ba mươi năm sau con vẫn làm khâu ấy. "
     ""), nguoc=True),
 dict(k='giay', cap=('PENANG: TỪ NĂM 1972', 'MẠNH Ở KHÂU CUỐI CỦA CHIP'), cols=CC, moc=True, giay=dict(
        tieu_de='MALAYSIA TRONG NGHỀ LÀM CHIP', so='MIDA (cơ quan đầu tư Malaysia) 17/7/2024 · Entrepreneur Asia Pacific 17/8/2026', dau='TIN THẬT', dieu=[
        ('Năm 1972', 'CÓ NHÀ MÁY LẮP RÁP CHIP ĐẦU TIÊN'), ('Kiểm tra, đóng gói chip', '13% CỦA THẾ GIỚI'), ('Đích năm 2040', 'CHUYỂN MẠNH SANG THIẾT KẾ')]),
      say=("Một người chưa nói được cả nước, nên em mở thêm số. Penang có nhà máy lắp ráp chip từ năm một nghìn chín trăm bảy mươi hai. Nay Malaysia nắm mười ba phần trăm khâu kiểm tra và đóng gói chip của thế giới. "
           "Rất giỏi, nhưng phần đáng tiền hơn, như thiết kế, thì bây giờ họ mới dồn sức.")),
 D3('vp', ('huy', 'chitay', 'smile'), (THINH, 'noi', 'smile'), 'LÀM THUÊ VÀ LÀM CHỦ', ('LÀM THUÊ KHÂU LẮP RÁP', 'KHÁC BÁN Ý TƯỞNG CỦA MÌNH'),
    ("Anh Thịnh hỏi: làm giỏi rồi mà vẫn chưa đủ sao? Em ví như thợ may gia công. May khéo đến mấy vẫn ăn tiền công. Người vẽ mẫu, giữ thương hiệu mới ăn phần dày. "
     "Muốn đi tiếp thì phải có thứ của riêng mình.")),
 dict(k='text', anh=CANG, cap=('44% CỬ NHÂN MỚI RA TRƯỜNG', 'LÀM VIỆC DƯỚI TRÌNH ĐỘ'), cols=CR,
      say=("Người trẻ cũng gặp khó. Viện ISEAS ở Singapore dẫn số của Ngân hàng Thế giới: khoảng bốn mươi bốn phần trăm cử nhân mới ra trường ở Malaysia đang làm việc dưới trình độ.")),
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'worried'), 'CHI TIẾT 3 · TỜ PHIẾU LƯƠNG', ('CHI TIẾT 3: LƯƠNG', 'CHƯA TỚI GẤP BA'),
    ("Chi tiết ba, tờ phiếu lương. Anh Thịnh hỏi đi hỏi lại vì con số thấp hơn anh tưởng. "
     "Chị Vy cũng tưởng nước làm ra gấp ba thì lương gấp ba. Em mở bảng lương bình quân của hai nước, cùng năm hai nghìn không trăm hai mươi tư."), nguoc=True),
 dict(k='bars', anh=KLN, cap=('LƯƠNG LÀM CÔNG MỘT THÁNG', 'BÌNH QUÂN NĂM 2024'), cols=CC, moc=True,
      top='LƯƠNG BÌNH QUÂN THÁNG NGƯỜI LÀM CÔNG, NĂM 2024, QUY RA USD · MALAYSIA: DOSM, CÔNG DÂN MALAYSIA · VIỆT NAM: ILO · SO TƯƠNG ĐỐI',
      bars=[('Malaysia', 798, G_, 'Khoảng 798 USD'), ('Việt Nam', 355, V_, '355 USD')],
      say=("Người làm công Malaysia bình quân gần tám trăm đô một tháng, người Việt khoảng ba trăm năm mươi lăm. Hơn hai lần một chút, trong khi GDP bình quân đầu người năm đó của họ gấp gần ba lần mình.")),
 dict(k='giay', cap=('100 ĐỒNG LÀM RA', 'NGƯỜI LÀM CÔNG NHẬN 34'), cols=CR, moc=True, giay=dict(
        tieu_de='MALAYSIA 2025: 100 ĐỒNG GDP ĐI VỀ ĐÂU?', so='Cục Thống kê Malaysia (DOSM), GDP theo thu nhập, năm 2025', dau='TIN THẬT', dieu=[
        ('Người làm công', 'KHOẢNG 34 ĐỒNG'), ('Doanh nghiệp, hộ kinh doanh', 'KHOẢNG 62 ĐỒNG'), ('Thuế trừ trợ cấp', 'KHOẢNG 4 ĐỒNG')]),
      say=("Có một lý do: GDP không phải tiền lương. Ở Malaysia, làm ra một trăm đồng, người làm công nhận khoảng ba mươi tư đồng. Phần lớn còn lại về doanh nghiệp và hộ kinh doanh. "
           "Nước giàu lên, chưa chắc phiếu lương lên theo.")),
 dict(k='bars', anh=HN, cap=('MỘT LÍT XĂNG 95', 'QUY RA TIỀN VIỆT'), cols=CR, moc=True,
      top='GIÁ BÁN LẺ · MALAYSIA: TUẦN TỪ 24/12/2026, TRỢ GIÁ CHỈ CHO CÔNG DÂN · VIỆT NAM: E10 RON95, TỪ 15H 24/12/2026 · QUY ĐỔI EM TỰ TÍNH',
      bars=[('Malaysia thường', 21180, R_, '21.180 đ'), ('Việt Nam', 18630, V_, '18.630 đ'), ('Malaysia trợ giá', 12510, G_, '12.510 đ')],
      say=("Còn món thường ngày thì sao? Lấy một lít xăng. Công dân Malaysia có bằng lái được nhà nước trợ giá, chỉ trả khoảng mười hai nghìn rưỡi. "
           "Người nước ngoài thì không được, nên anh Thịnh sang làm phải tính theo giá hơn hai mươi mốt nghìn, đắt hơn bên mình.")),
 dict(k='giay', cap=('MỐC ĐỂ SOI THƯ MỜI', 'LƯƠNG THEO TAY NGHỀ'), cols=CC, moc=True, giay=dict(
        tieu_de='LƯƠNG BÌNH QUÂN THÁNG Ở MALAYSIA, NĂM 2025', so='DOSM 21/9/2026, công dân Malaysia · quy đổi tỷ giá 24/12/2026, em tự tính', dau='TIN THẬT', dieu=[
        ('Nhóm tay nghề cao', '5.799 RINGGIT, CỠ 36 TRIỆU ĐỒNG'), ('Nhóm tay nghề vừa', '2.714 RINGGIT, CỠ 17 TRIỆU ĐỒNG')]),
      say=("Với công dân Malaysia, nhóm tay nghề cao lương bình quân khoảng ba mươi sáu triệu đồng một tháng. Nhóm tay nghề vừa chỉ khoảng mười bảy triệu. Đây là mốc để soi thư mời, chưa phải mức anh Thịnh sẽ nhận.")),
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA CHỊ VY', ('NĂM 2024: GDP GẤP GẦN 2,8', 'LƯƠNG GẤP HƠN 2'),
    ("Vậy em trả lời thẳng câu của chị Vy. Cùng năm hai nghìn không trăm hai mươi tư, nước họ làm ra gấp gần hai phẩy tám lần, lương bình quân gấp hơn hai lần, mà giá cả cũng cao hơn. "
     "Nên đừng nhân lương anh Thịnh với ba. Hãy lấy đúng con số trong thư mời, trừ tiền nhà, tiền ăn, vé về, rồi mới so với lương đang có. Chị Vy gật đầu, gạch bỏ số ba trong sổ."), nguoc=True),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: Malaysia năm 1992', cap=('LẦN TRƯỚC: MALAYSIA 1992', 'SO VỚI VẠCH: GẦN BẰNG TA NAY'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · THU NHẬP SO VỚI VẠCH NƯỚC GIÀU', so='World Bank · phần trăm em tự tính', dau='LẦN TRƯỚC', dieu=[
        ('Malaysia, số năm 1992', 'KHOẢNG 35% VẠCH'), ('Việt Nam, số năm 2025', 'KHOẢNG 35% VẠCH')]),
      say=("Lúc vừa lên nhóm trung bình cao, Malaysia đứng ở khoảng ba mươi lăm phần trăm cái vạch. Việt Nam hôm nay cũng khoảng ba mươi lăm phần trăm. Tính theo cái vạch thì gần bằng họ hơn ba mươi năm trước.")),
 dict(k='checklist', anh=HN, cap=('VIỆT NAM NAY, MALAYSIA 1992', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: vừa lên trung bình cao', V_), ('Giống: kinh tế tăng trên 8%', V_), ('Khác: ta đông dân hơn 5 lần', G_), ('Khác: ta nhiều người già hơn', R_)],
      say=("Hai điểm giống: đều vừa lên nhóm trung bình cao, và kinh tế đều tăng trên tám phần trăm, số của mình là số ước. "
           "Hai điểm khác: mình đông dân gấp hơn năm lần, chợ trong nhà đông hơn. Nhưng mình già sớm hơn: người từ sáu mươi lăm tuổi đã hơn chín phần trăm dân số, Malaysia hồi đó chưa tới bốn.")),
 dict(k='bars', anh=SEL, cap=('NĂM 1980, HÀN QUỐC', 'CÒN THUA MALAYSIA'), cols=CC, moc=True,
      top='GDP BÌNH QUÂN ĐẦU NGƯỜI NĂM 1980, TÍNH BẰNG USD · IMF, BẢN 10/2026',
      bars=[('Malaysia', 1927, G_, '1.927'), ('Hàn Quốc', 1745, R_, '1.745')],
      say=("Có ai đi qua được khúc giữa không? Có. Năm một nghìn chín trăm tám mươi, người Hàn Quốc còn làm ra ít hơn người Malaysia.")),
 dict(k='bars', anh=SEL, cap=('NĂM 2026, HÀN QUỐC', 'GẤP GẦN 3 LẦN MALAYSIA'), cols=CC, moc=True,
      top='GDP BÌNH QUÂN ĐẦU NGƯỜI NĂM 2026, TÍNH BẰNG USD · IMF ƯỚC, BẢN 10/2026',
      bars=[('Hàn Quốc', 43512, G_, '43.512'), ('Malaysia', 15981, V_, '15.981')],
      say=("Nay thì gấp gần ba lần. Báo Tiền Phong nhắc bài học của Hàn Quốc, Singapore: chìa khoá là sáng tạo và giáo dục, không chỉ là tăng cho nhanh.")),
 dict(k='text', anh=XEMAY, cap=('CHỈ 29,2% LAO ĐỘNG VIỆT', 'CÓ BẰNG, CHỨNG CHỈ NGHỀ'), cols=CR,
      say=("Điều này nghĩa là gì với túi tiền anh chị? Ở Việt Nam, năm hai nghìn không trăm hai mươi lăm, chưa tới ba mươi phần trăm người lao động có bằng cấp, chứng chỉ. Việt Nam có kẹt lại hay không thì chưa ai biết. "
           "Nhưng lương mỗi nhà lên nhờ nghề hay nhờ thêm giờ, thì soi được ngay tối nay.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường của anh Thịnh', anh=KLN, cap=('3 CON ĐƯỜNG', 'KHI ĐƯỢC RỦ ĐI XA'), cols=CC, moc=True,
      cards=[('SANG PENANG', 'Lương có thể cao hơn', 'Xa vợ con, thêm tiền nhà'), ('Ở LẠI, HỌC LÊN KHÂU KHÓ', 'Gần nhà, nghề dày lên', 'Lương chưa tăng ngay'),
             ('ĐI CÓ HẠN 2 NĂM', 'Học nghề rồi mang về', 'Phải rõ việc, rõ hợp đồng')],
      say=("Ba con đường, em không chọn thay. Một, sang Penang, lương có thể cao hơn nhưng xa vợ con. Hai, ở lại, học lên khâu khó hơn, lương chưa tăng ngay. "
           "Ba, đi có hạn, chừng hai năm, nhưng phải rõ mình được làm khâu gì.")),
 dict(k='call', cap=('ANH THỊNH HỎI FARID', 'MỘT CÂU VỀ CÔNG VIỆC'), cols=CC, moc=True, call=dict(ten='Farid – Penang', phu='Đang gọi', mau=G_, loi=[
        'Tôi sang thì làm khâu nào?', 'Kiểm tra, giống việc bây giờ', 'Có suất nào học thiết kế không?']),
      say=("Tối đó anh Thịnh gọi Farid, không hỏi lương trước, mà hỏi sang đó thì làm khâu nào. Farid đáp: kiểm tra, giống việc bây giờ. Anh hỏi tiếp, có suất nào học thiết kế không.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HN, cap=('PHÉP THỬ 5 PHÚT', 'LƯƠNG TĂNG NHỜ ĐÂU?'), cols=CC, moc=True,
      items=[('A. Lương gốc tăng trên 4,4%', G_), ('B. Có tăng, nhưng dưới 4,4%', V_), ('C. Lương gốc đứng yên, giảm', R_)],
      say=("Phép thử cho nhà mình: lấy lương tháng Mười hai vừa rồi, so với tháng Mười hai năm hai nghìn không trăm hai mươi lăm. Bỏ tiền tăng ca và thưởng ra, chỉ giữ lương gốc. "
           "A, lương gốc tăng trên bốn phẩy bốn phần trăm, tức nhanh hơn mức tăng giá bình quân mười một tháng năm hai nghìn không trăm hai mươi sáu. B, có tăng nhưng chậm hơn giá cả. C, đứng yên hoặc giảm.")),
 dict(k='giay', cap=('VÍ DỤ MỘT NGƯỜI THỢ', 'TỔNG TĂNG, GỐC GẦN NHƯ CŨ'), cols=CC, giay=dict(
        tieu_de='BỎ TIỀN TĂNG CA RA, CÒN LẠI BAO NHIÊU?', so='Ví dụ giả định · Cục Thống kê: giá tiêu dùng bình quân 11 tháng 2026 tăng 4,44% · mốc tự soi', dau='EM TÍNH', dieu=[
        ('Tổng nhận', '18 LÊN 20 TRIỆU, TĂNG 11%'), ('Lương gốc', '15 LÊN 15,5 TRIỆU, TĂNG 3,3%'), ('Kết quả', 'NHÓM B')]),
      say=("Ví dụ một người thợ, tổng nhận từ mười tám lên hai mươi triệu. Nhưng bỏ tăng ca ra, lương gốc chỉ từ mười lăm triệu lên mười lăm triệu rưỡi. Vậy là nhóm B: tiền thêm chủ yếu nhờ thêm giờ.")),
 dict(k='checklist', anh=KLN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRONG NĂM 2027'), cols=CC, moc=True,
      items=[('Số lương cả năm 2026', V_), ('Tỷ giá đồng và ringgit', V_), ('Bảng World Bank tháng 7/2027', V_)],
      say=("Ba điều nên theo dõi. Một, số lương cả năm vừa rồi, khi Cục Thống kê công bố. Hai, tỷ giá ringgit, nếu nhà có người làm bên đó. "
           "Ba, bảng xếp hạng tháng Bảy của Ngân hàng Thế giới, xem Malaysia đã qua vạch chưa.")),
 dict(k='chat', cap=('TIN NHẮN CUỐI NĂM', 'CỦA FARID'), cols=CC, chat=dict(ten='Farid – Penang', tv='Đang hoạt động', gio='17:20', mau=G_, msgs=[
        ('Farid', 'Có lớp thiết kế 6 tháng, tôi hỏi giúp'),
        ('me', 'Vậy tôi chờ tin anh')]),
      say=("Chiều thứ Năm, ngày cuối năm, Farid nhắn có lớp thiết kế sáu tháng, hứa hỏi giúp. Anh Thịnh nhắn lại, chờ tin.")),
 D3('cf', (THINH, 'noi', 'relief'), (VY, 'noi', 'smile'), 'KẾT · CHIỀU 31/12 · QUÁN NƯỚC GẦN NHÀ MÁY', ('CHƯA CHỐT ĐI HAY Ở', 'NHƯNG BIẾT PHẢI HỎI GÌ'),
    ("Chiều cuối năm, hai vợ chồng ngồi lại quán nước cũ. Chưa chốt đi hay ở, nhưng đã biết phải hỏi gì: làm khâu nào, học được gì, còn lại bao nhiêu. Chị Vy cười: về kẻ cho Tôm một vạch mới, dặn con so với chính mình năm ngoái thôi."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'LƯƠNG TĂNG NHỜ NGHỀ HAY GIỜ?'), cols=CC,
      say=("Bỏ tăng ca và thưởng ra, lương gốc nhà anh chị ở A, B hay C? Và nếu được rủ sang Malaysia, anh chị sẽ hỏi câu gì đầu tiên?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Malaysia: GDP 15.981 USD/Người, Việt 5.259 – Lương Gấp Mấy?'
MT = ("Malaysia và Việt Nam: IMF (bản 10/2026) ước GDP bình quân đầu người năm 2026 của Malaysia là 15.981 USD, Việt Nam 5.259 USD, gấp khoảng 3 lần. Vậy vì sao hơn 30 năm qua Malaysia vẫn chưa được World Bank xếp vào nhóm nước thu nhập cao, và chuyện bẫy thu nhập trung bình dính gì tới lương nhà mình? "
      "Anh Thịnh, kỹ sư nhà máy điện tử ở Bắc Ninh, được Farid, đồng nghiệp người Malaysia, rủ sang Penang làm. Chị Vy, vợ anh, hỏi một câu làm cả nhà phải ngồi tính lại. "
      "Ba chi tiết, một lần trước (Malaysia năm 1992) và một phép thử 5 phút cho lương nhà mình.\n\n"
      "Nguồn số liệu (nên xem hết phim rồi đọc):\n"
      "• IMF DataMapper, Triển vọng kinh tế thế giới 10/2026: GDP bình quân đầu người (USD và sức mua), tăng trưởng – Malaysia, Việt Nam, Hàn Quốc\n"
      "• Tiền Phong 4/7/2026; The Star (Malaysia) 1/8/2026; dữ liệu và bảng phân loại lịch sử của World Bank: thu nhập bình quân đầu người (GNI) và các nhóm nước\n"
      "• Cục Thống kê Malaysia (DOSM): khảo sát lương 2025, công bố 21/9/2026; GDP theo thu nhập năm 2025\n"
      "• ILOSTAT, số Việt Nam năm 2024; Cục Thống kê, thông cáo lao động quý IV và năm 2025\n"
      "• MIDA 17/7/2024; Entrepreneur Asia Pacific 17/8/2026; Fulcrum (ISEAS, Singapore) 11/9/2026: kinh tế Malaysia và Penang\n"
      "• data.gov.my, tuần từ 24/12/2026; VietBao.vn 24/12/2026 (liên Bộ, từ 15h 24/12): giá xăng bán lẻ; paultan.org 25/9/2025 (hỏi đáp của Bộ Tài chính Malaysia): ai được trợ giá\n"
      "• Ngân hàng trung ương Malaysia 24/12/2026: tỷ giá ringgit\n"
      "• Thị trường Tài chính Tiền tệ 3/12/2026 – Cục Thống kê: CPI bình quân 11 tháng 2026 tăng 4,44%\n"
      "• Em tự tính: các tỷ lệ và quy đổi 1 ringgit = khoảng 6.285 đồng (26.060 đồng/USD chia 4,1465 ringgit/USD, ngày 24/12/2026); số năm 2024 quy đổi theo tỷ giá bình quân năm 2024. "
      "Số năm 2026 là số ước. GDP (IMF) và GNI (World Bank) là hai thước khác nhau. Bảng của Malaysia chỉ tính công dân Malaysia, hai nước khảo sát riêng: chỉ để so tương đối. Mốc A/B/C là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-02', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Kiểm lại trước khi đăng 2/1: giá xăng Việt Nam kỳ 31/12 và Malaysia tuần 31/12 (trên màn đã ghi ngày 24/12)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Malaysia và Việt Nam', 'bẫy thu nhập trung bình', 'GDP bình quân đầu người', 'Malaysia', 'thu nhập trung bình cao', 'World Bank Việt Nam', 'IMF 2026', 'lương Malaysia', 'Penang', 'chứng khoán Huy Nguyễn'],
    bia_hook=['MALAYSIA GẤP 3', 'VẪN CHƯA GIÀU?'], badge='GDP/NGƯỜI 2026 · IMF', bia_anh=KLN,
    bia_hook_b=['BẪY THU NHẬP', 'HƠN 30 NĂM???'], badge_b='KỸ SƯ ĐƯỢC RỦ ĐI',
    bia_hook_c=['15.981 / 5.259', 'ĐI HAY Ở???'], badge_c='GDP/NGƯỜI, USD · 2026',
    reel_hook='GDP/NGƯỜI MALAYSIA GẤP 3 VIỆT NAM|SAO VẪN CHƯA LÀ NƯỚC GIÀU???',
    fb_post=("IMF (bản 10/2026): năm 2026 GDP bình quân đầu người Malaysia ước 15.981 USD, Việt Nam 5.259 USD. Gấp 3 lần, mà hơn 30 năm nay Malaysia vẫn chưa vào nhóm nước thu nhập cao. Vì sao?\n"
             "👉 Kỹ sư Bắc Ninh được bạn rủ sang Penang làm, vợ hỏi: giàu gấp ba thì lương có gấp ba không?\n👉 Vạch bút chì trên khung cửa, tấm ảnh cũ, tờ phiếu lương – ba chi tiết nói gì?\n"
             "Kèm một phép thử 5 phút cho lương nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: MALAYSIA GẤP 3 VIỆT NAM – BẪY THU NHẬP TRUNG BÌNH VÀ LƯƠNG NHÀ MÌNH (NV1 27/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ntp = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ntp, len(S)))
    print('ảnh thật File:', sum(1 for c in S if str(c.get('anh', '')).startswith('File:') and c['k'] == 'text'))
    from collections import defaultdict
    bc = defaultdict(int)
    for c in S:
        if c['k'] == '3d': bc[c['set']] += len(c['say'].split())
    print('bối cảnh 3D:', {k: '%.1f%%' % (100 * v / t3) for k, v in bc.items()}, '| số bối cảnh', len(bc))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
