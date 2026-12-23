# -*- coding: utf-8 -*-
# NV1 24/12/2026 – VIDEO DÀI kênh chính "Việt Nam vượt Thái Lan về GDP sức mua – túi tiền từng người?" (KEY CH2912PP, lô 20261224_0105, đăng thứ Ba 29/12/2026 20:00)
# Nguồn (đã mở trang gốc 24/12/2026, đọc ngày đăng):
#  - The Nation (Thái Lan) 23/12/2026, dẫn IMF World Economic Outlook 10/2026: GDP PPP năm 2026 Việt Nam ~2,06 nghìn tỷ, Thái 1,98 nghìn tỷ đô la quốc tế;
#    GDP danh nghĩa 2026 Thái ~599,12 tỷ USD, Việt Nam 542,13 tỷ; dự báo 2028 Việt Nam ~638,29 tỷ > Thái 615,66 tỷ; GDP/người danh nghĩa 2026 Thái 8.372, Việt Nam 5.259 USD;
#    dân số Việt Nam ~103 triệu, Thái ~71,6 triệu.
#  - IMF DataMapper, WEO 10/2026 (imf.org/external/datamapper, chỉ tiêu PPPGDP, PPPPC, NGDPDPC, LP – mở 24/12/2026): PPPGDP 2026 VN 2.058,905 / THA 1.983,943 tỷ; 2025 VN 1.837,5 / THA 1.879,9;
#    PPPPC 2026 VN 19.974 / THA 27.724; 2031 VN 29.070 / THA 34.877; 2030 VN 27.157; NGDPDPC 2031 VN 7.609; LP 2026 VN 103,08 / THA 71,56 triệu.
#    Lần trước: PPPGDP Trung Quốc vượt Mỹ năm 2016 (19.277 vs 18.805 tỷ; 2015 còn 17.884 vs 18.295); PPPPC TQ/Mỹ 2016 = 13.845/58.180 = 23,8%; 2026 = 31.786/95.212 = 33,4%;
#    NGDPD TQ 2031 28.554 < Mỹ 39.961 tỷ USD (danh nghĩa chưa vượt). (Báo chí thế giới năm 2014 từng đưa tin TQ vượt theo bảng IMF cũ; bảng hiện nay đã tính lại – em ghi "theo bảng IMF hiện nay".)
#  - Tuổi Trẻ News 28/4/2026: Cục Thống kê dẫn số IMF – năm 2025 GDP PPP Việt Nam ~1.885 tỷ, Thái ~1.881 tỷ USD (hơn ~4 tỷ); 2026 VN ~2.099 tỷ, Thái ~1.964 tỷ.
#  - Tuổi Trẻ 30/10/2026: IMF dự GDP/người danh nghĩa Việt Nam 2026 là 5.259 USD.
#  - VietNamNet 22/9/2026 (Bùi Trinh): dân số Việt Nam ~1,4 lần Thái Lan; GDP/người theo PPP chỉ khoảng 70–75% Thái Lan.
#  - ILOSTAT (Tổ chức Lao động Quốc tế, chỉ tiêu EAR_EMTA_SEX_CUR_NB_A "Average monthly earnings of employees", cập nhật 19/12/2026, nguồn Điều tra lao động – việc làm từng nước):
#    năm 2024 (năm gần nhất có cả hai nước): Việt Nam 355,0 USD (8.579.562 đ; 1.198 đô la PPP 2021), Thái Lan 468,0 USD (16.519 baht; 1.515 đô la PPP 2021).
#  - Dân trí 13/7/2026 (Cục Thống kê, Khảo sát mức sống dân cư 2025): thu nhập bình quân đầu người 1 tháng cả nước 6 triệu, thành thị gần 7,4 triệu, nông thôn gần 5,2 triệu đồng.
# Em tự tính (python):
#  - PPP/người 2026: 19.974/27.724 = 72,0%; Thái cao hơn 27.724/19.974 - 1 = 38,8%. Danh nghĩa/người: 5.259/8.372 = 62,8%. Dân số 103,08/71,56 = 1,44 lần.
#  - Sửa theo người chấm: PPPPC 2031 (29.070) là giá hiện hành 2031, không so thẳng với 2026. Quy về giá 2026: NGDP_RPCH VN 2027–31 = 7,5/5,9/5,9/5,7/5,7% -> x1,347; dân số 103,08->106,05 -> mỗi người x1,309 -> 19.974x1,309 = ~26.150 < 27.724.
#  - "Khoảng 11 năm": tăng thực mỗi người IMF dự 2026–31: VN 1,309^(1/5)-1 = 5,5%; THA (tăng thực x1,125, dân 71,56->71,10) 1,132^(1/5)-1 = 2,5%;
#    số năm = ln(1,388)/ln(1,0553/1,0251) = 11,3 năm (giả định giữ nguyên nhịp, không phải dự báo của IMF).
#  - Lương ILO 2024: 355/468 = 75,9% (theo tỷ giá); 1.198/1.515 = 79,1% (theo sức mua) -> "so tương đối".
# Mốc truyện: thứ Tư 23/12 (tin The Nation cùng ngày) -> thứ Năm 24/12 (quán cà phê, quầy giao dịch) -> thứ Sáu 25/12 (cơm nhà bà nội) -> thứ Bảy 26/12 (văn phòng) -> Chủ nhật 27/12. Đăng 29/12.
# Anh Tuấn, chị Hằng, anh Long, anh Chai, bà nội là nhân vật minh hoạ; bát mì, phiếu lương, tiền thưởng là chi tiết truyện, không phải số liệu.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261224_0105'
KEY = 'CH2912PP'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
BKK = 'File:Bangkok_-_City_skyline_at_sunset.JPG'
XEMAY = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
COM = 'File:White_rice_at_a_restaurant.jpg'
PHO = 'File:Pho Restaurant, Hanoi, Vietnam (8120871726).jpg'
KCN = 'File:Song Cong 1 Industrial Park 1.jpg'
YAO = 'File:2016 Bangkok, Dystrykt Samphanthawong, Ulica Yaowarat (12).jpg'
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

TUAN = 'cuong'; HANG = 'trang'; LONG = 'thang'
S = [
 dict(k='noti', ch='Mở đầu', cap=('VIỆT NAM VƯỢT THÁI LAN', 'VỀ GDP THEO SỨC MUA'), cols=CR, noti=dict(gio='21:40', ngay='Thứ Tư 23/12', items=[
        ('Tin tức', 'Báo Thái Lan, dẫn IMF', 'Việt Nam vượt Thái Lan về GDP sức mua', V_),
        ('Tin nhắn', 'Anh Chai – Bangkok', 'Tháng 3 sang làm lại không em?', R_)]),
      say=("Anh chị có thấy túi tiền nhà mình dày hơn một nhà người Thái chưa? "
           "Tối thứ Tư, anh Tuấn, ba mươi tám tuổi, thợ điện ở Đông Anh, Hà Nội, nhận hai thông báo. "
           "Một bản tin: năm nay Việt Nam vượt Thái Lan về quy mô kinh tế tính theo sức mua. "
           "Một tin nhắn của anh Chai, cai thợ cũ ở Bangkok, nơi anh từng làm ba năm: tháng Ba sang làm lại không?")),
 D3('pk', (TUAN, 'dienthoai', 'worried'), (HANG, 'noi', 'smile'), 'TỐI THỨ TƯ · NHÀ ANH TUẤN, ĐÔNG ANH', ('"VƯỢT THÁI LAN RỒI', 'ANH CÒN SANG ĐÓ LÀM GÌ?"'),
    ("Chị Hằng, vợ anh, đọc xong thì hỏi: vượt Thái Lan rồi, anh còn sang đó làm gì? "
     "Anh Tuấn chưa trả lời được. Ba năm ở Bangkok, anh gửi tiền về đều, nhưng cũng là ba cái Tết không về.")),
 dict(k='bignum', short=True, anh=BKK, cap=('VIỆT NAM 2.059 TỶ', 'THÁI LAN 1.984 TỶ'), cols=CR,
      value=2059, fmt='{:.0f}', unit=' TỶ', top='GDP VIỆT NAM THEO SỨC MUA, NĂM 2026 · TỶ ĐÔ LA QUỐC TẾ (PPP) · IMF ƯỚC, BẢN 10/2026',
      sub='Thái Lan: 1.984 tỷ đô la quốc tế · đo bằng cách khác, con số đổi hẳn', col=G_,
      say=("Hai nghìn không trăm năm mươi chín tỷ đô la quốc tế, so với một nghìn chín trăm tám mươi tư tỷ của Thái Lan. "
           "Nhưng đây là cú lật: đo bằng cách khác, con số đổi hẳn. Cuối phim có phép thử năm phút cho nhà anh chị.")),
 dict(k='checklist', anh=BKK, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Bát mì đầu hẻm trọ Bangkok', V_), ('2. Nồi cơm bà nội nấu 7 người', V_), ('3. Tờ phiếu lương cũ trong ví', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, bát mì đầu hẻm trọ của anh Tuấn ở Bangkok. "
           "Hai, nồi cơm bà nội nấu cho bảy người. Ba, tờ phiếu lương cũ anh vẫn kẹp trong ví.")),
 # ---- Chương 1
 dict(k='text', ch='Chương 1 – Vượt Thái Lan là vượt cái gì?', anh=BKK, cap=('GDP: TỔNG GIÁ TRỊ', 'CẢ NƯỚC LÀM RA TRONG NĂM'), cols=CC,
      say=("GDP là tổng giá trị hàng hoá, dịch vụ cả nước làm ra trong một năm. Muốn so hai nước thì phải đổi về một thước chung.")),
 dict(k='giay', cap=('THƯỚC SỨC MUA (PPP)', 'NĂM 2026 · IMF THÁNG 10'), cols=CC, moc=True, giay=dict(
        tieu_de='GDP THEO SỨC MUA (PPP) · NĂM 2026', so='IMF, Triển vọng kinh tế thế giới 10/2026 · The Nation 23/12/2026 · đơn vị: đô la quốc tế (PPP)', dau='TIN THẬT', dieu=[
        ('Việt Nam', '2.059 TỶ ĐÔ LA QUỐC TẾ'), ('Thái Lan', '1.984 TỶ ĐÔ LA QUỐC TẾ'), ('Loại số', 'IMF ƯỚC, NĂM CHƯA CHỐT')]),
      say=("Thước mà bản tin dùng gọi là sức mua tương đương, viết tắt PPP: quy mọi nước về cùng một mặt bằng giá để so với nhau. Đơn vị là đô la quốc tế, một đồng đô tưởng tượng mua được cùng một rổ hàng ở mọi nước. "
           "Hai con số vừa rồi là của Quỹ Tiền tệ Quốc tế, IMF, bản tháng Mười, ước cho cả năm nay, năm chưa khép lại.")),
 dict(k='giay', cap=('SỐ ƯỚC', 'CÒN ĐƯỢC TÍNH LẠI'), cols=CC, moc=True, giay=dict(
        tieu_de='MỐC VƯỢT: SỐ ƯỚC CÒN SỬA', so='Cục Thống kê, Tuổi Trẻ 28/4/2026 · bảng IMF 10/2026 (em đối chiếu)', dau='TIN THẬT', dieu=[
        ('Cục Thống kê, tháng 4/2026', 'NĂM 2025 ĐÃ NHỈNH HƠN'), ('Bảng IMF tháng 10/2026', 'NĂM 2025 CÒN THẤP HƠN'), ('Cả hai cùng ghi', 'NĂM 2026 VIỆT NAM VƯỢT')]),
      say=("Tháng Tư, Cục Thống kê dẫn số IMF, nói năm ngoái Việt Nam đã nhỉnh hơn khoảng bốn tỷ. Bảng IMF tháng Mười tính lại, mốc vượt là năm nay. Số ước còn được sửa.")),
 D3('pk', (TUAN, 'noi', 'smile'), (HANG, 'noi', 'worried'), 'TỐI THỨ TƯ · NHÀ ANH TUẤN', ('"BÁT MÌ ĐẦU HẺM TRỌ', 'ĐẮT HƠN BÁT PHỞ Ở NHÀ"'),
    ("Anh Tuấn kể với vợ: ở đầu hẻm khu trọ Bangkok có một bà bán mì, sáng nào anh cũng ăn một bát. "
     "Quy ra tiền Việt, bát mì ấy đắt hơn hẳn bát phở đầu ngõ nhà anh, mà bát lại nhỏ hơn. Chị Hằng cười: thế rốt cuộc ai giàu hơn ai?"), nguoc=True),
 D3('cf', (LONG, 'noi', 'smile'), (TUAN, 'noi', 'worried'), 'SÁNG THỨ NĂM · QUÁN CÀ PHÊ CẠNH CÔNG TRÌNH', ('"THÁI THUA RỒI', 'SANG ĐÓ LÀM GÌ NỮA?"'),
    ("Sáng thứ Năm, ở quán cà phê cạnh công trình, anh Long, thợ cùng tổ, mở cho anh Tuấn xem video: Việt Nam chính thức vượt Thái Lan. "
     "Anh Long bảo Thái thua rồi, sang đó làm gì nữa.")),
 dict(k='noti', cap=('"VIỆT NAM CHÍNH THỨC', 'VƯỢT THÁI LAN"'), cols=CC, noti=dict(gio='07:15', ngay='Thứ Năm 24/12', items=[
        ('Video', 'Kênh tin tức', 'Việt Nam chính thức vượt Thái Lan', V_),
        ('Bình luận', 'Người xem', 'Vậy lương thợ hai nước giờ ra sao?', R_)]),
      say=("Dưới video, một bình luận hỏi đúng điều anh Tuấn đang nghĩ: vậy lương thợ hai nước giờ ra sao? Chưa ai trả lời.")),
 D3('cf', (LONG, 'noi', 'smile'), (TUAN, 'noi', 'worried'), 'SÁNG THỨ NĂM · QUÁN CÀ PHÊ CẠNH CÔNG TRÌNH', ('"VƯỢT LÀ CẢ NƯỚC', 'CÒN TIỀN CÔNG LÀ TỪNG NGƯỜI"'),
    ("Anh Tuấn bảo anh Long: cái vượt là của cả nước, còn tiền công là của từng người, chưa chắc đã giống nhau. "
     "Anh Long hỏi thế định trả lời anh Chai ra sao. Anh Tuấn chỉ bảo: để về tính đã."), nguoc=True),
 dict(k='text', anh=XEMAY, cap=('TỔNG CẢ NƯỚC', 'CHƯA PHẢI TÚI TIỀN TỪNG NHÀ'), cols=CC,
      say=("Điều này nghĩa là gì với túi tiền anh chị? Một con số đẹp, nhưng đẹp cho ai thì em xin để cuối phim.")),
 D3('nh', (HANG, 'noi', 'smile'), (TUAN, 'noi', 'worried'), 'CHIỀU THỨ NĂM · QUẦY GIAO DỊCH', ('"ANH ĐỔI MẤY TỜ BAHT', 'CÒN GIỮ TỪ HỒI Ở THÁI"'),
    ("Chiều thứ Năm, chị Hằng ra quầy giao dịch gửi tiết kiệm khoản thưởng cuối năm của chồng. "
     "Anh Tuấn mở ví, lấy mấy tờ tiền baht còn giữ từ hồi ở Thái, định hỏi đổi luôn."), nv=True),
 D3('nh', (HANG, 'noi', 'worried'), (TUAN, 'noi', 'smile'), 'CHIỀU THỨ NĂM · QUẦY GIAO DỊCH', ('TỜ PHIẾU LƯƠNG CŨ', 'RƠI RA TỪ VÍ'),
    ("Một tờ giấy gấp nhỏ rơi theo: phiếu lương tháng cuối anh làm ở Bangkok, cuối năm hai nghìn không trăm mười chín. "
     "Chị Hằng nhặt lên, hỏi sao còn giữ. Anh bảo để nhớ."), nguoc=True, nv=True),
 dict(k='giay', cap=('PHIẾU LƯƠNG CŨ', 'CỦA ANH TUẤN Ở BANGKOK'), cols=CC, moc=True, giay=dict(
        tieu_de='PHIẾU LƯƠNG THÁNG 12/2019 · CÔNG TRƯỜNG BANGKOK', so='Giấy anh Tuấn giữ trong ví', dau='GIẤY CŨ', dieu=[
        ('Thợ điện', 'ANH TUẤN'), ('Tiền công, tăng ca', 'GHI BẰNG BAHT'), ('Tiền phòng trọ', 'ĐÃ TRỪ')]),
      say=("Phiếu ghi tiền công, tiền tăng ca, trừ tiền phòng trọ, tất cả bằng baht.")),
 dict(k='chat', cap=('"BÀ NẤU NỒI CƠM', 'CHO BẢY NGƯỜI ĂN"'), cols=CC, moc=True, chat=dict(ten='Nhà nội', tv='9 thành viên', gio='20:30', mau=G_, msgs=[
        ('Bà nội', 'Tối thứ Sáu cả nhà về ăn cơm nhé'),
        ('Bà nội', 'Bà nấu nồi cơm bảy người'),
        ('me', 'Vâng, con với Hằng về sớm ạ')]),
      say=("Tối đó, bà nội nhắn vào nhóm gia đình: tối thứ Sáu cả nhà về ăn cơm, bà nấu một nồi cơm cho bảy người.")),
 dict(k='text', anh=COM, cap=('NỒI CƠM CỦA BÀ', 'BẢY NGƯỜI CÙNG ĂN'), cols=CC,
      say=("Tối thứ Sáu, bà vừa xới cơm vừa nghe con cháu bàn chuyện vượt Thái Lan.")),
 dict(k='giay', cap=('BA CÂU HỎI', 'TRƯỚC KHI TRẢ LỜI ANH CHAI'), cols=CC, moc=True, giay=dict(
        tieu_de='BA CÂU HỎI CHỊ HẰNG GHI', so='Mặt sau tờ lịch, tối thứ Sáu 25/12', dau='SỔ TAY', dieu=[
        ('Câu 1', 'VƯỢT THÁI LÀ VƯỢT CÁI GÌ?'), ('Câu 2', 'TỪNG NGƯỜI ĐÃ BẰNG CHƯA?'), ('Câu 3', 'TIỀN CÔNG THỢ THÌ SAO?')]),
      say=("Đêm đó chị Hằng ghi ba câu hỏi lên mặt sau tờ lịch. Vượt Thái là vượt cái gì? Tính từng người thì đã bằng chưa? Và tiền công của thợ thì sao? "
)),
 # ---- Chương 2
 D3('vp', ('huy', 'chitay', 'smile'), (TUAN, 'noi', 'worried'), 'SÁNG THỨ BẢY · VĂN PHÒNG', ('"VƯỢT THÁI RỒI, NHÀ EM', 'CÓ NÊN SANG ĐÓ NỮA?"'),
    ("Sáng thứ Bảy, vợ chồng anh Tuấn ghé em, mang theo ba câu hỏi. Chuyện đi hay ở, em không quyết thay ai. "
     "Em chỉ ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 2 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (TUAN, 'noi', 'worried'), 'CHI TIẾT 1 · BÁT MÌ ĐẦU HẺM TRỌ', ('CHI TIẾT 1: Ở NƠI GIÁ RẺ', 'MỘT ĐÔ MUA ĐƯỢC NHIỀU HƠN'),
    ("Chi tiết một, bát mì đầu hẻm trọ. Bát mì ở Bangkok đắt hơn bát phở ở nhà, nghĩa là cùng một tờ đô la, đổi ra tiền Việt thì mua được nhiều bát hơn. "
     "Thước sức mua đếm theo số bát phở mua được, chứ không theo tờ đô. Vì giá ở ta rẻ hơn, quy mô Việt Nam được tính to lên. "
     "Anh Tuấn gật gù: hoá ra bà bán mì đầu hẻm đã giải thích hộ IMF."), nguoc=True),
 dict(k='giay', cap=('THEO TỶ GIÁ THỊ TRƯỜNG', 'VIỆT NAM VẪN NHỎ HƠN'), cols=CR, moc=True, giay=dict(
        tieu_de='GDP DANH NGHĨA (THEO TỶ GIÁ) · NĂM 2026', so='IMF 10/2026 · The Nation 23/12/2026', dau='TIN THẬT', dieu=[
        ('Thái Lan', '599 TỶ USD'), ('Việt Nam', '542 TỶ USD'), ('IMF dự Việt Nam vượt', 'NĂM 2028')]),
      say=("Còn đổi theo tỷ giá thị trường, gọi là GDP danh nghĩa, năm nay Thái Lan vẫn lớn hơn: khoảng năm trăm chín mươi chín tỷ đô, Việt Nam năm trăm bốn mươi hai tỷ.")),
 dict(k='text', anh=PHO, cap=('SỨC MUA: SÁT KHI TIÊU Ở NHÀ', 'ĐI XA THÌ TÍNH THEO TỶ GIÁ'), cols=CC,
      say=("Điều này nghĩa là gì với túi tiền anh chị? Tiêu trong nước, thước sức mua sát đời sống hơn. Mua hàng nhập hay sang Bangkok thì tiền Việt đổi theo tỷ giá.")),
 D3('vp', ('huy', 'chitay', 'smile'), (HANG, 'noi', 'worried'), 'CHI TIẾT 2 · NỒI CƠM BẢY NGƯỜI', ('CHI TIẾT 2: NỒI TO HƠN', 'NHƯNG NHIỀU NGƯỜI ĂN HƠN'),
    ("Chi tiết hai, nồi cơm bà nội nấu cho bảy người. Nồi to chưa chắc mỗi bát đã đầy hơn, còn tuỳ bao nhiêu người ăn. "
     "Theo bảng IMF, dân Việt Nam hơn một trăm triệu người, đông gấp khoảng một phẩy bốn lần Thái Lan. "
     "Chị Hằng nhớ lại mâm cơm tối qua: bảy cái bát quanh một cái nồi."), nguoc=True),
 dict(k='bars', anh=BKK, cap=('CHIA CHO TỪNG NGƯỜI', 'VIỆT NAM VẪN THẤP HƠN'), cols=CR, moc=True,
      top='GDP BÌNH QUÂN ĐẦU NGƯỜI THEO SỨC MUA (PPP), NĂM 2026 · IMF ƯỚC, BẢN 10/2026 · ĐÔ LA QUỐC TẾ · VIỆT NAM BẰNG KHOẢNG 72%',
      bars=[('Việt Nam', 19974, R_, '19.974'), ('Thái Lan', 27724, G_, '27.724')],
      say=("Chia cho từng người, năm nay mỗi người Việt làm ra gần hai mươi nghìn đô la tính theo sức mua, mỗi người Thái khoảng hai mươi bảy nghìn bảy trăm.")),
 dict(k='giay', cap=('TỚI 2031, THEO GIÁ NĂM NAY', 'NGƯỜI VIỆT VẪN CHƯA BẰNG'), cols=CR, moc=True, giay=dict(
        tieu_de='MỖI NGƯỜI VIỆT NĂM 2031 (DỰ BÁO IMF)', so='IMF 10/2026: tăng trưởng thực và dân số dự báo · em quy về mặt bằng giá 2026', dau='EM QUY ĐỔI', dieu=[
        ('Người Thái năm 2026', '27.724'), ('Người Việt năm 2031, giá 2026', 'KHOẢNG 26.150'), ('Kết luận', 'VẪN CHƯA BẰNG')]),
      say=("Theo dự báo IMF, kể cả tới năm hai nghìn không trăm ba mươi mốt, tính theo mặt bằng giá năm nay, mỗi người Việt vẫn chưa bằng người Thái hôm nay.")),
 dict(k='bignum', anh=BKK, cap=('KHOẢNG 11 NĂM NỮA', 'MỚI BẰNG NGƯỜI THÁI'), cols=CR, moc=True,
      value=11, fmt='{:.0f}', unit=' NĂM', top='EM TỰ TÍNH, GIẢ ĐỊNH: HAI NƯỚC GIỮ NHỊP TĂNG THỰC MỖI NGƯỜI IMF DỰ BÁO 2026–2031 (VIỆT NAM 5,5%, THÁI 2,5%/NĂM)',
      sub='Phép tính giả định của em · không phải dự báo của IMF', col=R_,
      say=("Và đây là cú lật thật sự. Người Thái cũng không đứng yên. Em tự tính, giả định hai nước giữ đúng nhịp IMF dự báo tới năm hai nghìn không trăm ba mươi mốt: "
           "người Việt cần khoảng mười một năm nữa mới bằng người Thái. Đây là giả định của em, không phải dự báo của IMF.")),
 dict(k='giay', cap=('THEO TỶ GIÁ THỊ TRƯỜNG', 'KHOẢNG CÁCH CÒN XA HƠN'), cols=CR, moc=True, giay=dict(
        tieu_de='GDP BÌNH QUÂN ĐẦU NGƯỜI DANH NGHĨA (USD)', so='IMF 10/2026 · The Nation 23/12/2026 · Tuổi Trẻ 30/10/2026', dau='TIN THẬT', dieu=[
        ('Việt Nam năm 2026', '5.259 USD'), ('Thái Lan năm 2026', '8.372 USD')]),
      say=("Theo tỷ giá thị trường, khoảng cách còn xa hơn: năm nay mỗi người Việt khoảng năm nghìn hai trăm sáu mươi đô, mỗi người Thái khoảng tám nghìn bốn trăm.")),
 D3('vp', ('huy', 'chitay', 'smile'), (TUAN, 'noi', 'worried'), 'CHI TIẾT 3 · TỜ PHIẾU LƯƠNG CŨ', ('CHI TIẾT 3: LƯƠNG LÀM CÔNG', 'CÙNG MỘT BẢNG, CÙNG NĂM'),
    ("Chi tiết ba, tờ phiếu lương cũ. Phiếu của một người không so được với cả nước, nên em lấy một bảng chung. "
     "Tổ chức Lao động Quốc tế tính lương bình quân tháng của người làm công ở hai nước theo cùng một cách. Năm gần nhất có đủ cả hai là năm hai nghìn không trăm hai mươi tư."), nguoc=True),
 dict(k='bars', anh=YAO, cap=('LƯƠNG BÌNH QUÂN THÁNG 2024', 'SO TƯƠNG ĐỐI'), cols=CR, moc=True,
      top='LƯƠNG BÌNH QUÂN THÁNG CỦA NGƯỜI LÀM CÔNG, NĂM 2024 · ILO (ILOSTAT, CẬP NHẬT 12/2026) · QUY RA USD',
      bars=[('Việt Nam', 355, R_, '355 USD'), ('Thái Lan', 468, G_, '468 USD')],
      say=("Quy ra đô la, người làm công ở Việt Nam bình quân khoảng ba trăm năm mươi lăm đô một tháng, ở Thái Lan khoảng bốn trăm sáu mươi tám.")),
 dict(k='giay', cap=('TÍNH CẢ GIÁ RẺ HƠN', 'VẪN THẤP HƠN THÁI LAN'), cols=CC, moc=True, giay=dict(
        tieu_de='LƯƠNG LÀM CÔNG 2024 · HAI CÁCH QUY ĐỔI (EM TÍNH)', so='ILOSTAT, cập nhật 19/12/2026 · bình quân cả nước', dau='EM TÍNH', dieu=[
        ('Theo tỷ giá', 'VIỆT NAM BẰNG KHOẢNG 76%'), ('Theo sức mua', 'VIỆT NAM BẰNG KHOẢNG 79%'), ('Đây là bình quân', 'KHÔNG PHẢI LƯƠNG ANH TUẤN')]),
      say=("Tính theo sức mua, con số chỉ nhích lên khoảng bảy mươi chín.")),
 dict(k='giay', cap=('CON SỐ BÌNH QUÂN', 'KHÔNG PHẢI SỐ CỦA TỪNG NGƯỜI'), cols=CC, giay=dict(
        tieu_de='ĐỌC SỐ BÌNH QUÂN THẾ NÀO', so='Lưu ý của em', dau='LƯU Ý', dieu=[
        ('Có người trên, người dưới', 'Ở CẢ HAI NƯỚC'), ('ILO quy đổi theo chuẩn chung', 'CÓ THỂ KHÁC SỐ TRONG NƯỚC')]),
      say=("Đây là so tương đối, là bình quân, có người trên người dưới, không phải lương của riêng anh Tuấn.")),
 D3('vp', ('huy', 'chitay', 'smile'), (HANG, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA CHỊ HẰNG', ('VƯỢT VỀ TỔNG QUY MÔ', 'CHƯA VƯỢT VỀ TỪNG NGƯỜI'),
    ("Vậy em trả lời thẳng câu chị Hằng hỏi. Việt Nam vượt Thái Lan về tổng quy mô tính theo sức mua, điều đó là thật và đáng mừng. "
     "Nhưng tính trên từng người, cả theo sức mua lẫn theo lương làm công, người Việt vẫn thấp hơn người Thái. "
     "Nên tin vượt Thái chưa trả lời được chuyện đi hay ở của nhà anh: phần tiền công chênh lệch còn phải trừ tiền ăn ở bên đó, và những năm xa nhà.")),
 dict(k='chat', cap=('"NỒI TO CHƯA CHẮC', 'BÁT ĐÃ ĐẦY HƠN"'), cols=CC, chat=dict(ten='Nhà nội', tv='9 thành viên', gio='11:40', mau=G_, msgs=[
        ('me', 'Bà ơi, con hỏi rõ rồi ạ'),
        ('me', 'Nồi to chưa chắc bát đã đầy hơn'),
        ('Bà nội', 'Thế thì cứ tính kỹ rồi hẵng đi')]),
      say=("Ra khỏi văn phòng, chị Hằng nhắn vào nhóm nhà nội: nồi to chưa chắc bát đã đầy hơn. Bà nội trả lời: thế thì cứ tính kỹ rồi hẵng đi.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: Trung Quốc vượt Mỹ', cap=('LẦN TRƯỚC: TRUNG QUỐC', 'VƯỢT MỸ VỀ SỨC MUA'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · TRUNG QUỐC VƯỢT MỸ (PPP)', so='Bảng IMF 10/2026 · số đã được tính lại nhiều lần', dau='LẦN TRƯỚC', dieu=[
        ('Năm vượt về tổng quy mô', '2016'), ('Mỗi người TQ so với người Mỹ, 2016', 'KHOẢNG 24%'), ('Mười năm sau, năm 2026', 'KHOẢNG 33%')]),
      say=("Lần trước có chuyện y hệt. Theo bảng IMF hiện nay, năm hai nghìn không trăm mười sáu, Trung Quốc vượt Mỹ về tổng quy mô tính theo sức mua. "
           "Khi đó mỗi người Trung Quốc chỉ bằng khoảng hai mươi tư phần trăm một người Mỹ. Năm nay, mới khoảng ba mươi ba phần trăm.")),
 dict(k='text', anh=YAO, cap=('VƯỢT VỀ TỔNG', 'MƯỜI NĂM SAU VẪN CÒN XA'), cols=CC,
      say=("Điều này nghĩa là gì với túi tiền anh chị? Vượt về tổng có thể đến rất lâu trước khi túi tiền từng người bắt kịp.")),
 dict(k='checklist', anh=BKK, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: vượt về tổng sức mua', V_), ('Giống: nước sau tăng nhanh hơn', V_), ('Khác: TQ 2016 chỉ bằng 24% Mỹ', G_), ('Khác: VN dự vượt cả danh nghĩa', G_)],
      say=("Hai điểm giống: cả hai đều vượt về tổng quy mô theo sức mua, và nước đi sau đều tăng trưởng nhanh hơn. "
           "Hai điểm khác: người Trung Quốc khi đó chỉ bằng khoảng hai mươi tư phần trăm người Mỹ, người Việt nay đã bằng khoảng bảy mươi hai phần trăm người Thái. "
           "Và IMF dự Việt Nam vượt Thái cả theo tỷ giá thị trường vào năm hai nghìn không trăm hai mươi tám, còn Trung Quốc tới năm hai nghìn không trăm ba mươi mốt vẫn chưa vượt Mỹ.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường của anh Tuấn', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NGƯỜI THỢ ĐƯỢC MỜI ĐI'), cols=CC, moc=True,
      cards=[('SANG BANGKOK LÀM TIẾP', 'Tiền công cao hơn', 'Xa con, ăn ở bên đó đắt hơn'), ('Ở NHÀ LÀM THỢ ĐIỆN', 'Gần gia đình, chi tiêu rẻ', 'Phải tự nâng tay nghề'),
             ('ĐI CÓ HẠN, CÓ MỤC TIÊU', 'Đi hai năm, để dành đủ', 'Về mở tổ thợ riêng')],
      say=("Ba con đường, em không chọn thay nhà anh Tuấn. Một, sang Bangkok làm tiếp: tiền công cao hơn, nhưng xa con, ăn ở đắt hơn. "
           "Hai, ở nhà: gần gia đình, nhưng phải tự nâng tay nghề. Ba, đi có hạn: đặt trước số năm và số tiền cần để dành, đủ thì về.")),
 dict(k='chat', cap=('"EM XIN TRẢ LỜI', 'SAU TẾT ANH NHÉ"'), cols=CC, moc=True, chat=dict(ten='Anh Chai – Bangkok', tv='Đang hoạt động', gio='21:10', mau=G_, msgs=[
        ('me', 'Em cảm ơn anh đã nhớ tới em'),
        ('me', 'Em xin trả lời anh sau Tết'),
        ('Anh Chai', 'OK, anh chờ em')]),
      say=("Tối thứ Bảy, anh Tuấn nhắn anh Chai: anh xin trả lời sau Tết.")),
 dict(k='call', cap=('"TAO CHƯA ĐI ĐÂU', 'TAO ĐI TÍNH ĐÃ"'), cols=CC, moc=True, call=dict(ten='Long tổ điện', phu='Đang gọi', mau=G_, loi=[
        'Tao chưa trả lời anh Chai', 'Vợ tao đang tính từng khoản', 'Tháng Hai tao báo mày']),
      say=("Anh Long gọi hỏi chốt chưa. Anh Tuấn bảo chưa, vợ anh đang tính từng khoản, tháng Hai sẽ báo.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HN, cap=('PHÉP THỬ 5 PHÚT', 'MỖI NGƯỜI NHÀ MÌNH BAO NHIÊU?'), cols=CC, moc=True,
      items=[('A. Trên 7,4 triệu/người/tháng', G_), ('B. Từ 5,2 đến 7,4 triệu', V_), ('C. Dưới 5,2 triệu', R_)],
      say=("Phép thử cho nhà mình: cộng thu nhập một tháng của cả nhà, chia cho số người ăn chung một nồi cơm. "
           "Mốc lấy từ khảo sát mức sống năm hai nghìn không trăm hai mươi lăm của Cục Thống kê. Thành thị gần bảy phẩy bốn triệu, nông thôn gần năm phẩy hai triệu đồng mỗi người một tháng. "
           "A, trên mức thành thị. B, ở giữa. C, dưới mức nông thôn. Đây là mốc tự soi cho riêng mỗi nhà.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'CHO TÚI TIỀN TỪNG NGƯỜI'), cols=CC, moc=True,
      items=[('GDP/người theo tỷ giá, IMF', V_), ('Lương bình quân người làm công', V_), ('Giá cả tăng so với lương', V_)],
      say=("Ba điều nên theo dõi. Một, GDP bình quân đầu người theo tỷ giá, IMF cập nhật tháng Tư và tháng Mười. "
           "Hai, lương bình quân người làm công theo quý. Ba, giá cả tăng nhanh hay chậm hơn thu nhập nhà anh chị.")),
 D3('pk', (TUAN, 'noi', 'relief'), (HANG, 'noi', 'smile'), 'KẾT · CHỦ NHẬT · NHÀ ANH TUẤN', ('TỜ PHIẾU LƯƠNG CŨ', 'KẸP VÀO SỔ CHI TIÊU'),
    ("Chủ nhật, chị Hằng kẹp tờ phiếu lương cũ vào cuốn sổ chi tiêu, cạnh dòng tính thu nhập mỗi người trong nhà. "
     "Anh Tuấn bảo nước vượt Thái thì mừng, còn bát cơm của nhà thì phải tự tính."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'MỖI NGƯỜI NHÀ ANH CHỊ'), cols=CC,
      say=("Chia thu nhập cho số người ăn chung một nồi cơm, nhà anh chị ở A, B hay C? Nếu là C, phần nào trong nhà anh chị có thể tăng trước?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Việt Nam Vượt Thái Lan Sức Mua: 2.059 vs 1.984 Tỷ, Túi Tiền?'
MT = ("Việt Nam vượt Thái Lan về GDP theo sức mua (PPP): IMF (bản 10/2026) ước năm 2026 Việt Nam 2.059 tỷ, Thái Lan 1.984 tỷ đô la quốc tế (đơn vị của thước sức mua, không phải USD theo tỷ giá). Nhưng túi tiền từng người thì sao? "
      "Anh Tuấn, 38 tuổi, thợ điện ở Đông Anh, từng làm ở Bangkok 3 năm, vừa được mời sang làm lại; vợ là chị Hằng hỏi: vượt Thái rồi còn đi làm gì? "
      "Ba chi tiết, một lần trước (Trung Quốc – Mỹ) và một phép thử 5 phút. Bát mì, phiếu lương, nồi cơm là chi tiết truyện để minh hoạ.\n\n"
      "Nguồn số liệu (nên xem hết phim rồi đọc):\n"
      "• The Nation (Thái Lan) 23/12/2026 – nationthailand.com/business/economy/40074983, dẫn IMF World Economic Outlook 10/2026: các chỉ tiêu GDP năm 2026 và dự báo của Việt Nam, Thái Lan\n"
      "• IMF DataMapper – World Economic Outlook 10/2026 (imf.org): các chỉ tiêu GDP, dân số, dự báo tới 2031; số Trung Quốc – Mỹ\n"
      "• Tuổi Trẻ News 28/4/2026: Cục Thống kê dẫn số IMF về GDP PPP năm 2025 của Việt Nam và Thái Lan\n"
      "• Tuổi Trẻ 30/10/2026: IMF dự báo GDP bình quân đầu người Việt Nam năm 2026\n"
      "• VietNamNet 22/9/2026: dân số và sức mua bình quân Việt Nam so với Thái Lan\n"
      "• ILOSTAT – Tổ chức Lao động Quốc tế (cập nhật 19/12/2026): lương bình quân tháng của người làm công năm 2024\n"
      "• Dân trí 13/7/2026 – Cục Thống kê, Khảo sát mức sống dân cư 2025: thu nhập bình quân đầu người một tháng cả nước, thành thị, nông thôn\n"
      "• Em tự tính: tỷ lệ giữa các số trên; số năm để bằng nhau giả định hai nước giữ nhịp tăng thực mỗi người IMF dự báo 2026–2031 (không phải dự báo của IMF); quy số năm 2031 về mặt bằng giá 2026 theo tăng trưởng thực và dân số IMF dự báo. "
      "Số năm 2026 là số ước, năm chưa chốt; số các năm sau là dự báo. Lương ILO là bình quân cả nước, chỉ để so tương đối. Mốc A/B/C là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-29', gio_goi_y='20:00', gio='20:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Kiểm lại trước khi đăng 29/12: IMF có bản cập nhật mới (thường tháng 1 chỉ cập nhật tăng trưởng, không đổi số PPP); Cục Thống kê công bố GDP cả năm 2026 (dự kiến đầu tháng 1/2027, sau ngày đăng)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Việt Nam vượt Thái Lan', 'GDP PPP', 'GDP theo sức mua', 'Việt Nam Thái Lan', 'GDP bình quân đầu người', 'IMF 2026', 'kinh tế lớn thứ hai Đông Nam Á', 'lương Việt Nam Thái Lan', 'làm việc ở Thái Lan', 'chứng khoán Huy Nguyễn'],
    bia_hook=['GDP PPP 2026', '2.059 > 1.984'], badge='TỶ ĐÔ LA QUỐC TẾ · IMF', bia_anh=HCM,
    bia_hook_b=['VƯỢT THÁI LAN', 'TÚI TIỀN???'], badge_b='THỢ ĐIỆN TỪNG Ở THÁI',
    bia_hook_c=['VƯỢT THÁI RỒI', 'THẬT KHÔNG???'], badge_c='TỔNG HAY TỪNG NGƯỜI',
    reel_hook='VIỆT NAM VƯỢT THÁI LAN RỒI|SAO ANH THỢ ĐIỆN VẪN MUỐN SANG BANGKOK???',
    fb_post=("IMF (bản 10/2026): năm 2026 GDP theo sức mua của Việt Nam ước 2.059 tỷ đô la quốc tế, Thái Lan 1.984 tỷ – Việt Nam vượt Thái Lan. Nhưng túi tiền từng người thì sao?\n"
             "👉 Thợ điện từng làm 3 năm ở Bangkok được mời sang lại – vượt Thái rồi còn nên đi?\n👉 Bát mì, nồi cơm bảy người, tờ phiếu lương cũ – ba chi tiết nói gì?\n"
             "Ba chi tiết và một phép thử 5 phút cho túi tiền nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: VIỆT NAM VƯỢT THÁI LAN (PPP) – TÚI TIỀN TỪNG NGƯỜI (NV1 24/12/2026). %d cảnh 3D.\n" % n3 +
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
