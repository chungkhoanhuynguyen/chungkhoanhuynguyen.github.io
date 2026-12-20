# -*- coding: utf-8 -*-
# KHO DỰ PHÒNG 21/12/2026 – VIDEO DÀI kênh chính "Bài học tiền bạc": HÀN QUỐC 1997–1998 – ĐỒNG WON RƠI, GÓI CỨU TRỢ, PHONG TRÀO GÓP VÀNG
# (KEY DP2112HQ, lô 20261221_dp02, KHÔNG hẹn giờ – tải riêng tư vào kho dự phòng)
# Nguồn (đã mở trang gốc 20/12/2026; KIỂM NĂM từng bài):
#  - OECD qua FRED (St. Louis Fed), chuỗi CCUSMA02KRA618N "US Dollar Exchange Rate: Average of Daily Rates, Korea":
#    bình quân năm 1995 = 771,40; 1996 = 804,42; 1997 = 950,51; 1998 = 1.400,48; 1999 = 1.186,71 won/USD.
#  - The Korea Herald 13/9/2023 (cập nhật 16/4/2025), "From 'miracle to debacle': Painful 'IMF days' of 1997-1998":
#    won chạm đáy lịch sử 1.995 won/USD (bối cảnh số báo 24/12/1997), giá bán ra vượt 2.000; dự trữ ngoại hối từ khoảng 30 tỷ USD còn khoảng 4 tỷ USD tới 12/1997;
#    thỏa thuận quỹ cứu trợ 55 tỷ USD (21 tỷ IMF, 14 tỷ World Bank + ADB, 20 tỷ các chính phủ); khoản vay dự phòng cuối 6 tỷ trả xong 23/8/2001, trước hạn;
#    phong trào góp vàng 1–4/1998: 227 tấn, khoảng 2 tỷ USD, 3,51 triệu người tham gia;
#    số người thất nghiệp từ 452.000 (10/1997) lên 1.378.000 (1998); tỷ lệ thất nghiệp 2,6% (1997) lên 6,8% (1998).
#  - Seoul Shinmun 24/12/1997 (bài 19971224001002): tỷ giá thị trường đóng cửa ngày 23/12/1997 ở 1.962 won/USD; vượt 1.900 chỉ ~10 phút sau mở cửa.
#  - The Korea Times 13/12/2026 (Jeffrey Miller, "1997, the year the bottom fell out"): trước đó khoảng 800 won/USD; won bắt đầu mất giá từ đầu 10/1997 (hồi ức, chỉ dùng làm bối cảnh).
#  - IMF Press Release No. 97/55 ngày 4/12/1997: IMF duyệt khoản vay dự phòng 3 năm SDR 15,5 tỷ (khoảng 21 tỷ USD), 5,56 tỷ giải ngân ngay; World Bank tới 10 tỷ,
#    ADB tới 4 tỷ, 12 nước bổ sung trên 20 tỷ; doanh nghiệp và tổ chức tài chính dựa nhiều vào nợ ngắn hạn; số chaebol vay nợ cao phá sản năm 1997 chưa từng có.
#  - Wikipedia "Gold-collecting campaign" (dẫn Yonhap 30/12/1997 và các nghiên cứu Hàn Quốc): KBS phát động 5/1/1998 – 30/4/1998; vàng được xuất khẩu,
#    người mang vàng đến được trả lại bằng tiền won theo giá vàng và tỷ giá. (Nguồn thứ cấp, chỉ dùng cho ý "trả lại bằng won"; số chính lấy Korea Herald.)
# Em tự tính: lương giả định 800.000 won/tháng: 800.000/804,42 ≈ 994,5 USD (bình quân 1996); 800.000/1.995 ≈ 401 USD (mức đáy) → còn khoảng 40%;
#   1.995/804,42 ≈ 2,48 lần; vàng khoảng 2 tỷ USD / khoản IMF 21 tỷ ≈ 9,5% → "khoảng mười phần trăm";
#   nhà Quang (giả định): vay 500 triệu kỳ hạn 12 tháng, tiệm thu hồi vốn khoảng 3 năm; chi tiêu nhà 20 triệu/tháng → quỹ 6 tháng 120 triệu.
# Quang, Linh, bà Sáu, chú Tư và người Hàn trong lời kể là nhân vật kể chuyện; mọi con số của nhà Quang là giả định. Mốc truyện: "một tối thứ Bảy", không ghi ngày.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + "/_video/queue/20261221_dp02"
KEY = "DP2112HQ"; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
SEOUL = 'ov:Seoul skyline winter||Seoul skyline'
QUANG = 'quang'; LINH = 'linh'; TU = 'hung'; SAU = 'me'
S = [
 dict(k='noti', ch='Mở đầu', cap=('QUANG TRÀ SỮA ĐỊNH VAY', '500 TRIỆU MỞ TIỆM'), cols=CR, noti=dict(gio='20:40', ngay='Thứ Bảy', items=[
        ('Ngân hàng', 'Hồ sơ vay', 'Khoản vay 500 triệu, kỳ hạn 12 tháng: chờ ký', V_),
        ('Mẹ', 'Tin nhắn', 'Hộp vàng của mẹ, con cứ cầm đi mà thế chấp', R_)]),
      say=("Nếu anh chị vay một khoản lớn để mở tiệm, đúng ngày phải trả thì ngân hàng không cho vay tiếp, nhà mình trụ được mấy tháng? "
           "Tối thứ Bảy, Quang, ba mươi hai tuổi, cả xóm gọi là Quang Trà Sữa, nhận tin hồ sơ vay năm trăm triệu sắp được ký. "
           "Cùng lúc, mẹ Quang nhắn: hộp vàng của mẹ, con cứ cầm đi mà thế chấp.")),
 D3('cf', (QUANG, 'dienthoai', 'smile'), (TU, 'noi', 'worried'), 'TỐI THỨ BẢY · QUÁN CÀ PHÊ ĐẦU NGÕ', ('"CHÚ TƯ KIM CHI ƠI,', 'CHÁU SẮP LÀM CHỦ RỒI"'),
    ("Ở quán cà phê đầu ngõ, Quang khoe với chú Tư: chú Tư Kim Chi ơi, cháu sắp làm chủ rồi. "
     "Chú Tư, năm mươi lăm tuổi, từng đi làm ở Hàn Quốc những năm chín mươi, không cười. "
     "Chú rút trong ví ra một tờ tiền giấy Hàn Quốc cũ, đặt lên bàn, rồi hỏi: vay mấy năm?")),
 dict(k='bignum', short=True, anh=SEOUL, cap=('NĂM 1996: KHOẢNG 804 WON', 'CUỐI 1997: CÓ LÚC 1.995 WON'), cols=CR,
      value=1995, fmt='{:,.0f}', unit=' WON', top='1 ĐÔ LA MỸ ĐỔI RA WON · ĐÁY CUỐI NĂM 1997 · LẦN TRƯỚC',
      sub='Korea Herald 13/9/2023 · Bình quân năm 1996: 804,42 won (OECD, qua FRED)', col=R_,
      say=("Và đây là lý do chú Tư không cười. Năm một nghìn chín trăm chín mươi sáu, bình quân một đô la Mỹ đổi được khoảng tám trăm lẻ bốn won. "
           "Cuối năm sau, theo báo Korea Herald, có lúc một đô đổi tới một nghìn chín trăm chín mươi lăm won. "
           "Tờ tiền trên bàn, lương chú Tư, và cả cái xưởng chú làm, đều đi theo con số ấy.")),
 dict(k='checklist', anh=SEOUL, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tờ 10.000 won chú Tư giữ', V_), ('2. Chiếc nhẫn của bà chủ trọ', V_), ('3. Chữ "12 tháng" trên hồ sơ', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, tờ mười nghìn won chú Tư giữ suốt gần ba mươi năm. "
           "Hai, chiếc nhẫn cưới của bà chủ nhà trọ ở Hàn Quốc. Ba, chữ mười hai tháng in trên hồ sơ vay của Quang.")),
 # ---- Chương 1
 D3('cf', (TU, 'noi', 'worried'), (QUANG, 'noi', 'smile'), 'TỐI THỨ BẢY · QUÁN CÀ PHÊ ĐẦU NGÕ', ('"XƯỞNG CHÚ LÀM ĐƠN HÀNG', 'NHIỀU LẮM, VẪN ĐÓNG CỬA"'),
    ("Chú Tư kể. Năm chín mươi sáu, chú sang một xưởng ép nhựa ở ngoại ô Seoul. Đơn hàng nhiều, làm thêm đến tối mịt. "
     "Quang hỏi: đơn nhiều thế thì sao lại đóng cửa hả chú? Chú Tư gõ ngón tay lên tờ tiền: vì cái này, Quang Trà Sữa ạ."), ch='Chương 1 – Mùa đông 1997 ở Hàn Quốc'),
 dict(k='giay', cap=('TRƯỚC KHỦNG HOẢNG', 'ĐỒNG WON GIỮ KHÁ ỔN'), cols=CC, moc=True, giay=dict(
        tieu_de='TỶ GIÁ WON BÌNH QUÂN NĂM (WON MỘT ĐÔ)', so='OECD, chuỗi số qua FRED, Fed St. Louis · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Năm 1995', '771 WON'), ('Năm 1996', '804 WON'), ('Năm 1997', '951 WON'), ('Năm 1998', '1.400 WON')]),
      say=("Theo số liệu của Tổ chức Hợp tác và Phát triển Kinh tế, năm chín mươi lăm bình quân bảy trăm bảy mươi mốt won một đô, năm chín mươi sáu là tám trăm lẻ bốn won. "
           "Nhích chậm, ai cũng quen.")),
 dict(k='giay', cap=('KHO ĐÔ LA CẠN DẦN', 'CÒN KHOẢNG 4 TỶ ĐÔ'), cols=CR, moc=True, giay=dict(
        tieu_de='DỰ TRỮ NGOẠI HỐI HÀN QUỐC, NĂM 1997', so='The Korea Herald 13/9/2023 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Trước khủng hoảng', 'KHOẢNG 30 TỶ ĐÔ'), ('Tới tháng 12/1997', 'KHOẢNG 4 TỶ ĐÔ')]),
      say=("Vì sao won rơi? Doanh nghiệp và ngân hàng Hàn Quốc vay rất nhiều đô la, phần lớn là nợ ngắn hạn, cứ vài tháng lại phải vay mới để trả cũ. "
           "Cuối năm chín mươi bảy, chủ nợ nước ngoài không cho gia hạn nữa. Theo Korea Herald, kho dự trữ ngoại hối từ khoảng ba mươi tỷ đô chỉ còn khoảng bốn tỷ đô.")),
 D3('cf', (QUANG, 'noi', 'worried'), (TU, 'noi', 'worried'), 'TỐI THỨ BẢY · QUÁN CÀ PHÊ ĐẦU NGÕ', ('"ÔNG CHỦ VAY ĐÔ', 'MÀ BÁN HÀNG LẤY WON"'),
    ("Ông chủ xưởng vay đô để mua máy, mà bán hàng thì thu tiền won. Won rơi, mỗi đô nợ tính ra won từ khoảng tám trăm won thành gần hai nghìn won. "
     "Quang hỏi: thế ông ấy không vay lại được à chú? Chú Tư lắc đầu: ngân hàng cũng đang hết tiền, cháu ạ.")),
 dict(k='giay', cap=('NGÀY 23/12/1997', 'ĐÓNG CỬA Ở 1.962 WON'), cols=CR, moc=True, giay=dict(
        tieu_de='SEOUL, NGÀY 23/12/1997', so='Seoul Shinmun 24/12/1997 · Korea Herald 13/9/2023 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Mười phút sau mở cửa', 'VƯỢT 1.900 WON'), ('Giá đóng cửa ngày 23/12', '1.962 WON'), ('Đáy lịch sử được nhắc lại', '1.995 WON')]),
      say=("Ngày hai mươi ba tháng Mười Hai năm chín mươi bảy, theo báo Seoul Shinmun, mới mười phút sau giờ mở cửa, tỷ giá đã vượt một nghìn chín trăm won. "
           "Phiên ấy đóng cửa ở một nghìn chín trăm sáu mươi hai won.")),
 dict(k='giay', cap=('IMF CHO VAY KHOẢNG 21 TỶ ĐÔ', 'GÓI QUỐC TẾ KHOẢNG 55 TỶ'), cols=CR, moc=True, giay=dict(
        tieu_de='GÓI CỨU TRỢ HÀN QUỐC, THÁNG 12/1997', so='IMF, Thông cáo 97/55 ngày 4/12/1997 · Korea Herald 13/9/2023 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('IMF duyệt ngày 4/12/1997', 'KHOẢNG 21 TỶ ĐÔ'), ('Ngân hàng Thế giới và ADB', 'KHOẢNG 14 TỶ ĐÔ'), ('Các chính phủ khác', 'KHOẢNG 20 TỶ ĐÔ')]),
      say=("Ngày bốn tháng Mười Hai năm ấy, Quỹ Tiền tệ Quốc tế duyệt khoản vay khoảng hai mươi mốt tỷ đô cho Hàn Quốc. "
           "Cộng với Ngân hàng Thế giới, Ngân hàng Phát triển Châu Á và các chính phủ khác, gói cứu trợ khoảng năm mươi lăm tỷ đô.")),
 dict(k='bars', anh=SEOUL, cap=('LƯƠNG 800.000 WON ĐỔI RA ĐÔ', 'TỪ KHOẢNG 995 CÒN KHOẢNG 401'), cols=CR, moc=True,
      top='ĐÔ LA MỸ · LƯƠNG GIẢ ĐỊNH 800.000 WON MỖI THÁNG · EM TỰ TÍNH · LẦN TRƯỚC',
      bars=[('Bình quân 1996', 995, V_, 'khoảng 995 đô'), ('Đáy cuối 1997', 401, R_, 'khoảng 401 đô')],
      say=("Em tự tính, với mức lương giả định tám trăm nghìn won một tháng. Theo tỷ giá bình quân năm chín mươi sáu, đổi được khoảng chín trăm chín mươi lăm đô. "
           "Theo mức đáy cuối năm chín mươi bảy, chỉ còn khoảng bốn trăm lẻ một đô. "
           "Điều này nghĩa là gì với túi tiền? Người lao động gửi tiền về nhà, cùng một tháng lương, gia đình nhận chưa được một nửa.")),
 D3('cf', (TU, 'noi', 'worried'), (QUANG, 'noi', 'worried'), 'TỐI THỨ BẢY · QUÁN CÀ PHÊ ĐẦU NGÕ', ('"MƯỜI NGHÌN WON NÀY', 'LÀ LƯƠNG NGÀY CUỐI"'),
    ("Chú Tư nói nhỏ. Tờ mười nghìn won này là tiền công ngày cuối cùng. Tháng Giêng năm chín mươi tám, xưởng dán giấy đóng cửa. "
     "Anh Park, tổ trưởng của chú, có hai con nhỏ, ngồi ở bậc cửa xưởng đến tối. Quang hỏi: thế anh ấy làm gì sống hả chú?")),
 dict(k='giay', cap=('NGƯỜI THẤT NGHIỆP', 'TĂNG GẦN GẤP BA'), cols=CR, moc=True, giay=dict(
        tieu_de='THẤT NGHIỆP Ở HÀN QUỐC', so='The Korea Herald 13/9/2023 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Tháng 10/1997', '452 NGHÌN NGƯỜI'), ('Năm 1998', '1,378 TRIỆU NGƯỜI'), ('Tỷ lệ thất nghiệp', '2,6% LÊN 6,8%')]),
      say=("Anh Park không phải trường hợp riêng. Theo Korea Herald, số người thất nghiệp từ bốn trăm năm mươi hai nghìn người vào tháng Mười năm chín mươi bảy. "
           "Năm sau, con số ấy là một triệu ba trăm bảy mươi tám nghìn người. Tỷ lệ thất nghiệp từ hai phẩy sáu phần trăm lên sáu phẩy tám phần trăm.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Hàng người mang vàng', cap=('3,51 TRIỆU NGƯỜI', 'MANG RA 227 TẤN VÀNG'), cols=CC, moc=True, giay=dict(
        tieu_de='PHONG TRÀO GÓP VÀNG, THÁNG 1 ĐẾN 4/1998', so='The Korea Herald 13/9/2023 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Số người tham gia', '3,51 TRIỆU NGƯỜI'), ('Lượng vàng gom được', '227 TẤN'), ('Giá trị', 'KHOẢNG 2 TỶ ĐÔ')]),
      say=("Từ tháng Một đến tháng Tư năm chín mươi tám, khoảng ba phẩy năm triệu người Hàn Quốc xếp hàng mang vàng ra ngân hàng. "
           "Theo Korea Herald, gom được hai trăm hai mươi bảy tấn vàng, trị giá khoảng hai tỷ đô. Vàng được xuất khẩu để lấy đô la về cho đất nước.")),
 D3('cf', (TU, 'noi', 'relief'), (QUANG, 'noi', 'worried'), 'TỐI THỨ BẢY · QUÁN CÀ PHÊ ĐẦU NGÕ', ('"BÀ CHỦ TRỌ THÁO NHẪN CƯỚI', 'BỌC VÀO KHĂN TAY"'),
    ("Chú Tư kể. Bà chủ nhà trọ, góa chồng, tháo chiếc nhẫn cưới bọc vào khăn tay, dắt chú ra ngân hàng xếp hàng từ sáng. "
     "Chú hỏi: bà tiếc không? Bà bảo: nhẫn thì làm lại được, nước mà mất chỗ dựa thì con cháu khổ.")),
 dict(k='checklist', anh=SEOUL, cap=('GÓP VÀNG CỨU ĐƯỢC BAO NHIÊU?', 'EM TỰ TÍNH'), cols=CC, moc=True,
      items=[('Vàng gom được: khoảng 2 tỷ đô', V_), ('Khoản IMF: khoảng 21 tỷ đô', V_), ('Tỷ lệ: khoảng 10%', R_)],
      say=("Em tự tính: khoảng hai tỷ đô tiền vàng chỉ bằng khoảng mười phần trăm khoản Quỹ Tiền tệ Quốc tế cho vay. "
           "Nhiều người mang vàng đến còn được trả lại bằng tiền won theo giá. "
           "Vàng không tự trả hết nợ. Thứ nó mang lại là niềm tin: cả nước chịu cùng gánh.")),
 D3('pk', (SAU, 'noi', 'smile'), (QUANG, 'noi', 'worried'), 'TỐI CHỦ NHẬT · NHÀ BÀ SÁU', ('"MẸ GOM ĐƯỢC NĂM CÂY,', 'CON CẦM MÀ LÀM VỐN"'),
    ("Tối Chủ nhật, bà Sáu, mẹ Quang, đặt hộp vàng lên bàn: mẹ gom được năm cây, con cầm mà làm vốn. "
     "Quang nhìn hộp vàng, nhớ chiếc nhẫn bà chủ trọ. Linh, vợ Quang, kéo tay chồng: anh, để em hỏi thêm cho chắc đã.")),
 D3('nh', (QUANG, 'noi', 'smile'), (LINH, 'dienthoai', 'worried'), 'SÁNG THỨ HAI · QUẦY TÍN DỤNG', ('"KỲ HẠN 12 THÁNG,', 'ĐẾN HẠN XÉT LẠI HỒ SƠ"'),
    ("Sáng thứ Hai ở quầy tín dụng, cô nhân viên nói rõ: khoản này kỳ hạn mười hai tháng, đến hạn trả gốc hoặc xét lại hồ sơ. "
     "Linh, cả nhà gọi là Linh Sổ Tay vì cái gì cũng ghi, hỏi: tiệm trà sữa mấy năm mới hoàn vốn hả anh? Quang đáp: chắc ba năm."), nv=True),
 dict(k='call', cap=('"ANH HUY ƠI, MƯỜI HAI THÁNG', 'MÀ BA NĂM MỚI HOÀN VỐN"'), cols=CC, moc=True, call=dict(ten='Linh Sổ Tay', phu='Đang gọi', mau=G_, loi=[
        'Chồng em định vay 500 triệu, kỳ hạn 12 tháng', 'Tiệm chắc 3 năm mới hoàn vốn', 'Mẹ còn định đưa cả hộp vàng']),
      say=("Trưa đó, Linh gọi cho em: chồng em định vay năm trăm triệu, kỳ hạn mười hai tháng, mà tiệm chắc ba năm mới hoàn vốn. "
           "Mẹ còn định đưa cả hộp vàng. Em hẹn hai vợ chồng chiều thứ Ba, mang theo hồ sơ vay.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (QUANG, 'noi', 'worried'), 'CHIỀU THỨ BA · VĂN PHÒNG', ('"XƯỞNG CỦA CHÚ TƯ', 'CÓ LIÊN QUAN GÌ ĐẾN EM?"'),
    ("Chiều thứ Ba, Quang hỏi em: xưởng của chú Tư ở Hàn Quốc ba mươi năm trước thì liên quan gì đến tiệm trà sữa của em? "
     "Em bảo: ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (QUANG, 'noi', 'worried'), 'CHI TIẾT 1 · TỜ 10.000 WON', ('CHI TIẾT 1: VAY MỘT ĐỒNG,', 'KIẾM TIỀN BẰNG ĐỒNG KHÁC'),
    ("Chi tiết một, tờ mười nghìn won. Xưởng của chú Tư thu tiền bằng won nhưng vay bằng đô. "
     "Khi won rơi, doanh thu giữ nguyên mà nợ phình to. Bài học thứ nhất: thu nhập bằng đồng tiền nào, nên vay bằng đồng tiền ấy."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), (LINH, 'noi', 'worried'), 'CHI TIẾT 3 · CHỮ "12 THÁNG"', ('CHI TIẾT 3: VAY 12 THÁNG', 'CHO VIỆC 3 NĂM'),
    ("Em nhảy sang chi tiết ba, vì nó giống Hàn Quốc nhất. Thông cáo của Quỹ Tiền tệ Quốc tế ngày bốn tháng Mười Hai năm chín mươi bảy viết: doanh nghiệp và tổ chức tài chính Hàn Quốc dựa quá nhiều vào nợ ngắn hạn. "
     "Vay ngắn để làm việc dài, cứ đến hạn lại phải xin vay tiếp. Ngày chủ nợ lắc đầu là ngày sập."), nguoc=True),
 dict(k='cards', anh=SEOUL, cap=('CÙNG MỘT CẤU TRÚC', 'HAI QUY MÔ KHÁC NHAU'), cols=CR, moc=True,
      cards=[('XƯỞNG CỦA CHÚ TƯ, 1997', 'Vay đô ngắn hạn', 'Thu tiền won, vài năm hoàn vốn'), ('TIỆM CỦA QUANG (GIẢ ĐỊNH)', 'Vay 12 tháng', 'Khoảng 3 năm mới hoàn vốn')],
      say=("Xưởng chú Tư vay ngắn hạn, vài năm mới thu hồi vốn máy móc. "
           "Tiệm của Quang, giả định vay mười hai tháng, ba năm mới hoàn vốn. "
           "Đến tháng thứ mười hai, nếu ngân hàng xét lại và không cho vay tiếp, Quang phải tìm năm trăm triệu trong khi tiệm, nếu hoàn vốn đều, mới thu về khoảng ba mươi ba phần trăm vốn. Con số này em tự tính.")),
 D3('vp', ('huy', 'chitay', 'smile'), (QUANG, 'noi', 'worried'), 'CHI TIẾT 2 · CHIẾC NHẪN', ('CHI TIẾT 2: VÀNG LÀ', 'CHỖ DỰA CUỐI CÙNG'),
    ("Chi tiết hai, chiếc nhẫn cưới. Người Hàn Quốc mang vàng ra khi đất nước đã cạn đô la. Vàng là chỗ dựa cuối cùng, không phải vốn để mở đầu. "
     "Quang định đem cả năm cây của mẹ thế chấp ngay từ ngày đầu. Nếu tiệm trục trặc, nhà mình hết chỗ dựa trước cả khi biết mình sai ở đâu."), nguoc=True),
 dict(k='giay', cap=('NHÀ QUANG: CHI 20 TRIỆU/THÁNG', 'QUỸ 6 THÁNG = 120 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='QUỸ DỰ PHÒNG NHÀ QUANG (GIẢ ĐỊNH, EM TỰ TÍNH)', so='Mốc 6 tháng là mốc em tự đặt · Thất nghiệp Hàn Quốc 1998: Korea Herald', dau='EM TÍNH', dieu=[
        ('Chi tiêu cả nhà mỗi tháng', '20 TRIỆU'), ('Quỹ dự phòng 6 tháng', '120 TRIỆU'), ('Hiện nhà Quang có riêng', 'GẦN NHƯ CHƯA CÓ')]),
      say=("Bài học thứ ba là quỹ dự phòng. Ở Hàn Quốc năm chín mươi tám, tỷ lệ thất nghiệp tăng hơn gấp đôi chỉ trong một năm. "
           "Em tự tính, giả định nhà Quang chi hai mươi triệu một tháng, quỹ sáu tháng là một trăm hai mươi triệu. Mốc sáu tháng em tự đặt.")),
 D3('vp', ('huy', 'chitay', 'smile'), (LINH, 'noi', 'relief'), 'BÀI HỌC THỨ TƯ · ĐOÀN KẾT', ('CẢ NHÀ CÙNG BIẾT', 'KHOẢN NỢ LÀ BAO NHIÊU'),
    ("Bài học thứ tư là đoàn kết, nhưng đoàn kết đúng cách. Người Hàn Quốc cùng chịu gánh vì ai cũng biết đất nước đang nợ bao nhiêu. "
     "Ở nhà mình cũng vậy: mẹ, vợ, chồng cùng ngồi xem tờ hồ sơ vay, cùng biết ngày đến hạn. Linh gật đầu, ghi vào sổ."), nguoc=True),
 # ---- Chương 4
 dict(k='checklist', ch='Chương 4 – Bốn bài học cho nhà mình', anh=HN, cap=('4 BÀI HỌC TỪ HÀN QUỐC 1997', 'CHO KHOẢN VAY NHÀ MÌNH'), cols=CC, moc=True,
      items=[('1. Thu bằng gì, vay bằng nấy', V_), ('2. Kỳ hạn vay dài hơn hoàn vốn', V_), ('3. Quỹ dự phòng trước khi vay', V_), ('4. Cả nhà cùng biết khoản nợ', G_)],
      say=("Gói lại bốn bài học: vay bằng đồng tiền mình thu, kỳ hạn vay dài hơn thời gian hoàn vốn, có quỹ dự phòng trước khi ký, và cả nhà cùng biết khoản nợ.")),
 dict(k='cards', anh=HN, cap=('3 CÁCH QUANG CÓ THỂ ĐI', 'EM KHÔNG CHỌN THAY'), cols=CC, moc=True,
      cards=[('KÝ NGAY NHƯ CŨ', 'Mở tiệm sớm', 'Vay ngắn, hết chỗ dựa'), ('HỎI KỲ HẠN DÀI HƠN', 'Khớp thời gian hoàn vốn', 'Phải chờ thêm hồ sơ'), ('LÀM NHỎ TRƯỚC', 'Vay ít, giữ vàng của mẹ', 'Tiệm nhỏ, lời chậm hơn')],
      say=("Quang có ba cách, em không chọn thay. Một, ký ngay như cũ, mở tiệm sớm nhưng vay ngắn và hết chỗ dựa. "
           "Hai, hỏi ngân hàng kỳ hạn dài hơn, khớp với thời gian hoàn vốn, chấp nhận chờ thêm. "
           "Ba, làm tiệm nhỏ trước, vay ít, để mẹ giữ hộp vàng.")),
 dict(k='chat', cap=('"MẸ CẤT HỘP VÀNG ĐI', 'CON TÍNH LẠI ĐÃ"'), cols=CC, moc=True, chat=dict(ten='Mẹ', tv='Đang hoạt động', gio='21:10', mau=G_, msgs=[
        ('me', 'Mẹ cất hộp vàng đi, con tính lại kỳ hạn đã'),
        ('Mẹ', 'Ừ, con cứ thong thả, đừng vội'),
        ('me', 'Con để riêng tiền quỹ trước rồi mới vay')]),
      say=("Tối thứ Ba, Quang nhắn mẹ: mẹ cất hộp vàng đi, con tính lại kỳ hạn đã. "
           "Bà Sáu nhắn lại: ừ, con cứ thong thả, đừng vội.")),
 D3('nh', (LINH, 'noi', 'smile'), (QUANG, 'noi', 'relief'), 'TUẦN SAU · QUẦY TÍN DỤNG', ('"CHO EM HỎI KỲ HẠN', 'BA NĂM THÌ CẦN GÌ?"'),
    ("Tuần sau, hai vợ chồng quay lại quầy. Quang hỏi: cho em hỏi kỳ hạn ba năm thì cần thêm giấy tờ gì? "
     "Linh mở sổ, ghi từng dòng cô nhân viên dặn."), nv=True),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'MẤT THU NHẬP CHÍNH TỪ MAI'), cols=CC, moc=True,
      items=[('A. Trụ dưới 3 tháng', R_), ('B. Trụ từ 3 đến 6 tháng', V_), ('C. Trụ trên 6 tháng', G_)],
      say=("Phép thử cho nhà mình. Giả sử từ mai, thu nhập chính của nhà anh chị dừng lại. Lấy tiền quỹ chia cho chi tiêu và tiền trả nợ mỗi tháng. "
           "A, trụ dưới ba tháng. B, từ ba đến sáu tháng. C, trên sáu tháng. Các mốc này em tự đặt để soi.")),
 D3('pk', (SAU, 'noi', 'relief'), (TU, 'noi', 'smile'), 'KẾT · TỐI CHỦ NHẬT · NHÀ BÀ SÁU', ('TỜ 10.000 WON', 'KẸP VÀO HỒ SƠ VAY'),
    ("Chủ nhật sau, chú Tư sang nhà bà Sáu, đưa Quang tờ mười nghìn won: cháu kẹp vào hồ sơ vay, mỗi lần muốn ký vội thì nhìn nó. "
     "Bà Sáu cất hộp vàng vào tủ. Ở Seoul ngày ấy, người ta mang vàng ra khi đã cùng đường. Nhà này, vàng vẫn nằm yên."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'NẾU MẤT THU NHẬP TỪ MAI'), cols=CC,
      say=("Nếu từ mai mất thu nhập chính, quỹ của nhà anh chị trụ được bao lâu? "
           "A, dưới ba tháng. B, từ ba đến sáu tháng. Hay C, trên sáu tháng?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Hàn Quốc 1997: 1 Đô 804 Won Thành 1.995 – Vay Ngắn Có Sao?'
MT = ("Hàn Quốc 1997: năm 1996 bình quân 1 đô đổi khoảng 804 won; cuối năm 1997 có lúc 1 đô đổi tới 1.995 won. Tháng 12/1997 IMF duyệt khoản vay khoảng 21 tỷ đô; đầu 1998 khoảng 3,51 triệu người Hàn Quốc mang 227 tấn vàng ra ngân hàng. "
      "Quang Trà Sữa, 32 tuổi, định vay 500 triệu kỳ hạn 12 tháng để mở tiệm và đem hộp vàng của mẹ thế chấp. Chú Tư Kim Chi từng làm ở một xưởng gần Seoul năm 1997 đặt lên bàn một tờ 10.000 won. "
      "Một tờ tiền cũ, một chiếc nhẫn cưới và chữ \"12 tháng\" trên hồ sơ: Huy Nguyễn ghép ba chi tiết thành bốn bài học cho khoản vay nhà mình, và một phép thử 5 phút. "
      "Video không dự báo tỷ giá, không gợi ý mua bán; khoản vay 500 triệu, lương 800.000 won, chi tiêu 20 triệu/tháng là ví dụ giả định.\n\n"
      "Nguồn số liệu:\n"
      "• OECD (qua FRED, Fed St. Louis), tỷ giá won bình quân năm: 1995 = 771,40; 1996 = 804,42; 1997 = 950,51; 1998 = 1.400,48 won/USD\n"
      "• The Korea Herald 13/9/2023 \"From 'miracle to debacle': Painful 'IMF days' of 1997-1998\": đáy 1.995 won/USD; dự trữ ngoại hối từ khoảng 30 tỷ còn khoảng 4 tỷ USD tới 12/1997; "
      "quỹ cứu trợ 55 tỷ USD (21 tỷ IMF, 14 tỷ World Bank và ADB, 20 tỷ các chính phủ); phong trào góp vàng 1–4/1998: 3,51 triệu người, 227 tấn, khoảng 2 tỷ USD; "
      "thất nghiệp 452 nghìn người (10/1997) lên 1,378 triệu (1998), tỷ lệ 2,6% lên 6,8%; khoản vay cuối trả xong 23/8/2001\n"
      "• Seoul Shinmun 24/12/1997: tỷ giá ngày 23/12/1997 đóng cửa ở 1.962 won/USD, vượt 1.900 won khoảng 10 phút sau mở cửa\n"
      "• IMF, Thông cáo báo chí 97/55 ngày 4/12/1997: khoản vay dự phòng 3 năm SDR 15,5 tỷ (khoảng 21 tỷ USD); World Bank tới 10 tỷ, ADB tới 4 tỷ, 12 nước trên 20 tỷ; "
      "doanh nghiệp và tổ chức tài chính dựa nhiều vào nợ ngắn hạn\n"
      "• Wikipedia \"Gold-collecting campaign\" (dẫn Yonhap 30/12/1997): vàng được xuất khẩu, người mang vàng đến được trả lại bằng tiền won theo giá\n"
      "• Em tự tính: 800.000 ÷ 804,42 ≈ 995 USD; 800.000 ÷ 1.995 ≈ 401 USD; khoảng 2 tỷ USD vàng ÷ 21 tỷ USD khoản IMF ≈ 10%; "
      "quỹ dự phòng giả định 20 triệu × 6 tháng = 120 triệu. Mốc 6 tháng và mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Lãi suất, tỷ giá, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Bài học tiền bạc', ngay='', gio_goi_y='', gio='', nhac='lofi', can_duyet='Kho dự phòng – tải riêng tư, chưa hẹn',
    du_phong='KHO DỰ PHÒNG (không hẹn giờ). Trước khi đăng kiểm lại: không có số Việt Nam thay đổi theo thời gian (chỉ số lịch sử Hàn Quốc và số giả định)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Hàn Quốc 1997', 'khủng hoảng tài chính châu Á', 'phong trào góp vàng', 'đồng won', 'IMF 1997', 'nợ ngắn hạn', 'vay mở tiệm', 'quỹ dự phòng', 'bài học tiền bạc', 'chứng khoán Huy Nguyễn'],
    bia_hook=['ĐƠN HÀNG ĐẦY', 'VẪN SẬP???'], badge='HÀN QUỐC, CUỐI 1997', bia_anh=SEOUL,
    bia_hook_b=['227 TẤN VÀNG', 'VẪN CHƯA ĐỦ'], badge_b='3,51 TRIỆU NGƯỜI GÓP',
    bia_hook_c=['VAY 12 THÁNG', 'MỞ TIỆM???'], badge_c='CHÚ TƯ KHÔNG CƯỜI',
    reel_hook='HÀN QUỐC 1997: 1 ĐÔ 804 WON|RỒI 1.995 WON – XƯỞNG ĐÓNG CỬA???',
    fb_post=("Hàn Quốc 1997: năm 1996 bình quân 1 đô đổi khoảng 804 won; cuối 1997 có lúc 1.995 won (Korea Herald).\n"
             "👉 Đầu 1998, khoảng 3,51 triệu người mang 227 tấn vàng ra ngân hàng\n👉 Một tờ 10.000 won, một chiếc nhẫn cưới, chữ \"12 tháng\" trên hồ sơ vay – nhà mình học được gì?\n"
             "Bốn bài học cho khoản vay gia đình và một phép thử 5 phút.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Kho dự phòng: HÀN QUỐC 1997, ĐỒNG WON RƠI VÀ PHONG TRÀO GÓP VÀNG (21/12/2026). %d cảnh 3D.\n" % n3 +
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
