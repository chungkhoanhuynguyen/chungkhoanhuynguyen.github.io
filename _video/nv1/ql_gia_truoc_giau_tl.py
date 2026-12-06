# -*- coding: utf-8 -*-
# NV1 6/12/2026 06:04 – VIDEO DÀI kênh chính KEY CH1412TL, đăng 14/12/2026 17:00. Đề "GIÀ TRƯỚC KHI GIÀU": Thái Lan đã già, VN già nhanh, lương hưu bà Xuân.
# (File cũ ql_gia_truoc_giau.py là video 2/12 CH0212GG – KHÔNG ghi đè; video này tránh lặp số của video ấy: 2034 chỉ nhắc 1 lần, không dùng 2,7/16,1 triệu, 6,2 triệu, Nhật 40.000 USD.)
# Nguồn (mở trang gốc 6/12/2026):
#  VOV 8/7/2026: Thái Lan – người trên 60 tuổi dự kiến hơn 20% dân số từ năm 2025, có thể 30% năm 2035. Nhân Dân 5/9/2026: giữa 2026 khoảng 21,6% từ 60 tuổi;
#    trợ cấp tuổi già 600 baht/tháng (60–69 tuổi), tối đa 1.000 baht (từ 90 tuổi).
#  SGGP 20/2/2024 (dẫn Nikkei Asia, The Economist, IMF): Thái Lan 16% dân số từ 65 tuổi; GDP bình quân đầu người 7.000 USD năm 2021;
#    "Khi Nhật Bản có tỷ lệ người già tương tự, nước này giàu hơn Thái Lan ngày nay khoảng 5 lần."; Nhật chuyển 1970–1994 (24 năm).
#  Báo Văn hóa 24/12/2024 (Yonhap): Hàn Quốc 20% từ 65 tuổi (23/12/2024) = siêu già; 15% năm 2019; ngưỡng xã hội già 14%.
#  Korea Times 2/6/2020 (Ngân hàng Trung ương Hàn Quốc): GNI bình quân đầu người 2019 = 32.115 USD (thu nhập quốc dân – cách đo khác GDP, ghi rõ, không chia tỷ lệ với Thái).
#  Thanh Niên 10/12/2025 (UNFPA, WB, Cục Thống kê): đến 27/9/2025 VN có 16,5 triệu người từ 60 tuổi, 16% dân số; chỉ khoảng 1/4 người cao tuổi có lương hưu hoặc trợ cấp;
#    thu nhập bình quân đầu người khoảng 4.900 USD năm 2025; từ 7% lên 14% (65+) VN dự kiến khoảng 25 năm, tương đương Nhật, Thái Lan.
#  Tuổi Trẻ 27/1/2026 (Cục Thống kê + UNFPA, dự báo 2024–2074): VN bước vào dân số già từ 2034, khi người từ 65 tuổi đạt 14%.
#  VOV 3/7/2026: hơn 3,5 triệu người hưởng lương hưu, trợ cấp BHXH hằng tháng; tăng 8% từ 1/7/2026 (Nghị định 162/2026).
#  Nation Thailand 28/9/2025: gần một nửa người cao tuổi Thái không có tiết kiệm, gần một nửa mang nợ cá nhân/gia đình;
#    nguồn thu nhập chính của người cao tuổi: con cái 35,7%, đi làm 33,9%, trợ cấp nhà nước 13,3%.
#  Japan Times 23/6/2019: báo cáo nhóm chuyên gia của Cơ quan Dịch vụ Tài chính Nhật – cặp vợ chồng nghỉ hưu (chồng trên 65, vợ trên 60, không đi làm)
#    chi bình quân 263.718 yên, thu 209.198 yên, hụt khoảng 55.000 yên/tháng; 30 năm cần tới 20 triệu yên.
#  CafeF 18/11/2026 (BLLĐ 2019, NĐ 135/2020): tuổi nghỉ hưu nữ từ 2021 là 55 tuổi 4 tháng, mỗi năm +4 tháng, 2027 là 57 tuổi 4 tháng, đủ 60 tuổi năm 2035;
#    nam 2027 là 61 tuổi 9 tháng. Nghỉ sớm tối đa 5 tuổi chỉ với suy giảm khả năng lao động/nghề nặng nhọc… (bà Xuân giả định KHÔNG thuộc diện này).
#  SGGP 5/7/2025 (Luật BHXH 2024): lương hưu nữ = 45% bình quân tiền lương làm căn cứ đóng BHXH ứng 15 năm, thêm mỗi năm 2%, tối đa 75% (30 năm).
#  LuatVietnam (NĐ 293/2025): lương tối thiểu vùng I 5.310.000 đ từ 1/1/2026. Giáo dục VN 3/11/2026 (NĐ 399/2026): vùng I 5.700.000 đ từ 1/1/2027.
# EM TỰ TÍNH (VÍ DỤ GIẢ ĐỊNH, theo công thức luật hiện hành, chưa tính điều chỉnh lương hưu sau này):
#  bà Xuân sinh 2/1971, đóng BHXH tròn 22 năm đến 12/2026; tuổi nghỉ hưu nữ năm 2028 = 55t4th + 7×4 tháng = 57 tuổi 8 tháng -> đủ tuổi khoảng 10/2028 (còn 22 tháng);
#  đóng tiếp tới đó: 23 năm 10 tháng; KHÔNG dùng quy tắc làm tròn tháng lẻ (chưa xác nhận theo NĐ 158/2025) -> nói 'ít nhất' 23 năm = 61%. Nghỉ cuối 12/2026: tròn 22 năm (bắt đầu 1/2005) = 59%.
#  Bình quân lương đóng sau điều chỉnh giả định 6 triệu: 61%×6 = 3,66 triệu; 59%×6 = 3,54. GDP/người VN 2025 = 5.026 USD (VnExpress 5/1/2026). Yên: VCB bán 167,33 (4/12/2026, MoMo).
#  Chi tiêu giả định 5 triệu (trọ 1,6 + ăn 2,4 + điện nước 0,6 + thuốc 0,4): hụt 5 − 3,66 = 1,34 (khoảng 1,3). Nghỉ cuối tháng: 22 tháng × 5 = 110 triệu. 55.000×167,33 = 9,2 triệu; 20 triệu yên = 3,35 tỷ.
# Bà Xuân, Mỹ, anh Tài (tổ trưởng), chị Hai (đồng nghiệp cũ) là nhân vật hư cấu; mọi số nhà bà Xuân là giả định. Không tư vấn pháp lý cá nhân: khuyên tra VssID/hỏi cơ quan BHXH.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261206_0604'
KEY = 'CH1412TL'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('THÁI LAN: 21,6% NGƯỜI TỪ 60', 'VIỆT NAM: 16% (9/2025)'), cols=CR, noti=dict(gio='21:10', ngay='Thứ Sáu 4/12', items=[
        ('Tin tức', 'Tóm tắt theo Nhân Dân · 5/9/2026', 'Thái Lan: khoảng 21,6% dân số từ 60 tuổi trở lên (giữa năm 2026)', R_),
        ('Tin tức', 'Tóm tắt theo Thanh Niên · 10/12/2025', 'Việt Nam: 16,5 triệu người từ 60 tuổi, chiếm 16% dân số (27/9/2025)', V_)]),
      say=("Đến tuổi về hưu, mỗi tháng bố mẹ anh chị sẽ sống bằng khoản tiền nào? "
           "Ở Thái Lan, giữa năm nay, cứ năm người dân thì đã có hơn một người từ sáu mươi tuổi trở lên. Ở nước mình, con số ấy là mười sáu phần trăm, và đang tăng nhanh.")),
 dict(k='bignum', short=True, anh=HCM, cap=('THÁI LAN ĐÃ GIÀ', 'KHI CHƯA GIÀU'), cols=CR,
      value=7000, fmt='{:,.0f}', unit=' USD', top='GDP BÌNH QUÂN ĐẦU NGƯỜI THÁI LAN NĂM 2021',
      sub='Thái Lan 16% dân số từ 65 tuổi · SGGP 20/2/2024, dẫn Nikkei Asia', col=R_,
      say=("Cú lật nằm ở túi tiền. Thái Lan đã thành xã hội già khi mỗi người dân mới làm ra khoảng bảy nghìn đô một năm. "
           "Khi Nhật Bản già đến mức ấy, người Nhật giàu hơn khoảng năm lần. Người ta gọi đó là già trước khi giàu.")),
 D3('pk', ('trang', 'dienthoai', 'worried'), ('cuong', 'noi', 'smile'), 'TỐI THỨ SÁU · PHÒNG TRỌ', ('BÀ XUÂN 55 TUỔI', '22 NĂM ĐÓNG BẢO HIỂM'),
    ("Em, Huy Nguyễn, kể chuyện bà Xuân. Nhân vật hư cấu, số liệu thật. Bà Xuân năm mươi lăm tuổi, công nhân may ở khu Bình Dương cũ, nay thuộc Thành phố Hồ Chí Minh, đã đóng bảo hiểm xã hội tròn hai mươi hai năm. "
     "Con gái bà là Mỹ, hai mươi tám tuổi, làm văn phòng ở Thành phố Hồ Chí Minh. Tối thứ Sáu, anh Tài tổ trưởng ghé phòng trọ đưa phiếu lương, đúng lúc Mỹ gọi về.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Bữa tiễn chị Hai năm 2019', V_), ('2. Hai dòng trên phiếu lương', V_), ('3. Câu "con gửi mẹ" của Mỹ', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, bữa tiễn chị Hai cùng tổ về hưu năm hai nghìn không trăm mười chín. "
           "Hai, hai dòng tiền lương trên tờ phiếu. Ba, câu con gửi mẹ của Mỹ.")),
 # ---- Chương 1
 dict(k='call', ch='Chương 1 – Lời đề nghị của Mỹ', cap=('"MẸ NGHỈ ĐI', 'CON GỬI MẸ MỖI THÁNG"'), cols=CC, moc=True, call=dict(ten='Mỹ (con gái)', phu='Đang gọi', mau=V_, loi=[
        'Mẹ đóng bảo hiểm 22 năm rồi', 'Cuối tháng này mẹ nghỉ đi', 'Con gửi mẹ mỗi tháng']),
      say=("Mỹ nói, mẹ đóng bảo hiểm hai mươi hai năm rồi, cuối tháng này mẹ nghỉ đi, về ăn Tết cho khỏe, tiền thì con gửi mẹ mỗi tháng. Bà Xuân cười, bảo để mẹ tính đã.")),
 dict(k='giay', cap=('PHIẾU LƯƠNG THÁNG 11', 'HAI DÒNG LƯƠNG KHÁC NHAU'), cols=CC, moc=True, giay=dict(
        tieu_de='PHIẾU LƯƠNG THÁNG 11 CỦA BÀ XUÂN (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính', dau='VÍ DỤ', dieu=[
        ('Thực nhận, có tăng ca', '8,5 TRIỆU'), ('Lương đóng bảo hiểm xã hội', '6,2 TRIỆU'), ('Số năm đã đóng', '22 NĂM'), ('Năm sinh', '1971')]),
      say=("Em giả định tờ phiếu lương thế này. Thực nhận, có cả tăng ca, tám triệu rưỡi. "
           "Ngay bên dưới là dòng lương đóng bảo hiểm xã hội, sáu triệu hai trăm nghìn đồng. Bà Xuân gấp tờ phiếu bỏ vào ví, như mọi tháng.")),
 D3('pk', ('cuong', 'noi', 'smile'), ('trang', 'noi', 'smile'), 'TỐI THỨ SÁU · PHÒNG TRỌ', ('"CHỊ HAI NGHỈ HƯU', 'NĂM 55 TUỔI ĐÓ"'),
    ("Anh Tài hỏi bà định nghỉ thật à. Bà Xuân kể chuyện chị Hai cùng tổ, năm hai nghìn không trăm mười chín về hưu đúng năm mươi lăm tuổi, cả tổ góp tiền làm bữa tiễn. "
     "Năm nay bà cũng năm mươi lăm. Anh Tài gãi đầu, bảo chuyện đó anh không rành."), nguoc=True),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Thái Lan đã già', cap=('THÁI LAN: 16% TỪ 65 TUỔI', 'NGƯỠNG XÃ HỘI GIÀ LÀ 14%'), cols=CR, moc=True, giay=dict(
        tieu_de='THÁI LAN ĐI TRƯỚC MỘT BƯỚC', so='SGGP 20/2/2024 · Báo Văn hóa 24/12/2024', dau='TIN THẬT', dieu=[
        ('Người từ 65 tuổi ở Thái Lan', '16% DÂN SỐ'), ('Ngưỡng gọi là xã hội già', 'TỪ 14%'), ('GDP mỗi người Thái, năm 2021', 'KHOẢNG 7.000 USD'), ('Nhật lúc già tương tự', 'GIÀU HƠN KHOẢNG 5 LẦN')]),
      say=("Xã hội già là khi người từ sáu mươi lăm tuổi chiếm từ mười bốn phần trăm dân số trở lên. Theo báo Sài Gòn Giải Phóng, Thái Lan đã ở mức mười sáu phần trăm. "
           "Lưu ý, số này tính từ sáu mươi lăm tuổi, khác số mười sáu phần trăm của Việt Nam tính từ sáu mươi.")),
 dict(k='cards', anh=HN, cap=('CÙNG MỨC GIÀ', 'TÚI TIỀN RẤT KHÁC'), cols=CC, moc=True,
      cards=[('NHẬT BẢN', 'Giàu hơn Thái khoảng 5 lần', 'Lúc già tương tự · SGGP'), ('NGHĨA LÀ', 'Già trước khi giàu', 'Ít tiền lo tuổi già'), ('THÁI LAN', '16% dân số từ 65 tuổi', 'GDP 7.000 USD/người, 2021')],
      say=("Nhật, lúc già như Thái Lan hôm nay, giàu hơn Thái khoảng năm lần. Cùng mức già, túi tiền rất khác.")),
 dict(k='giay', cap=('VIỆT NAM: 16,5 TRIỆU', 'NGƯỜI TỪ 60 TUỔI'), cols=CR, moc=True, giay=dict(
        tieu_de='VIỆT NAM ĐANG GIÀ NHANH', so='Thanh Niên 10/12/2025 · Tuổi Trẻ 27/1/2026 · VnExpress 5/1/2026', dau='TIN THẬT', dieu=[
        ('Người từ 60 tuổi (27/9/2025)', '16,5 TRIỆU'), ('Tỷ lệ trong dân số', '16%'), ('GDP mỗi người năm 2025', '5.026 USD'), ('Thành dân số già (dự báo)', 'TỪ NĂM 2034')]),
      say=("Còn nước mình? Cuối tháng chín năm ngoái, Việt Nam có mười sáu triệu rưỡi người từ sáu mươi tuổi. "
           "Theo dự báo của Cục Thống kê, từ năm hai nghìn không trăm ba mươi tư nước ta thành dân số già. "
           "Mỗi người dân nước mình năm ngoái làm ra khoảng năm nghìn đô, vẫn thấp hơn Thái Lan năm hai nghìn không trăm hai mươi mốt.")),
 dict(k='bignum', short=True, anh=HN, cap=('CỨ 4 NGƯỜI CAO TUỔI', 'KHOẢNG 1 CÓ LƯƠNG HƯU, TRỢ CẤP'), cols=CR,
      value=25, fmt='{:,.0f}', unit='%', top='NGƯỜI CAO TUỔI CÓ LƯƠNG HƯU HOẶC TRỢ CẤP · VIỆT NAM',
      sub='Khoảng 1/4 · Thanh Niên 10/12/2025', col=R_,
      say=("Đây là chỗ chạm túi tiền. Theo báo Thanh Niên, cứ bốn người cao tuổi thì chỉ khoảng một người có lương hưu hoặc trợ cấp bảo hiểm xã hội hằng tháng. "
           "Một số người rất già có thêm trợ cấp xã hội nhỏ. Phần đông còn lại sống bằng đi làm, tiền để dành, tiền con cái.")),
 dict(k='noti', cap=('HƠN 3,5 TRIỆU NGƯỜI', 'NHẬN LƯƠNG HƯU, TRỢ CẤP'), cols=CC, moc=True, noti=dict(gio='06:40', ngay='Thứ Bảy 5/12', items=[
        ('Tin tức', 'Tóm tắt theo VOV · 3/7/2026', 'Hơn 3,5 triệu người hưởng lương hưu, trợ cấp BHXH hằng tháng được tăng 8% từ 1/7/2026', G_)]),
      say=("Sáng thứ Bảy, Mỹ gửi mẹ mẩu tin: hơn ba triệu rưỡi người nhận lương hưu, trợ cấp bảo hiểm xã hội hằng tháng được tăng tám phần trăm từ tháng bảy. "
           "Điều này nghĩa là gì với túi tiền anh chị? Ai đóng đủ thì có khoản đều đặn, ai không đóng thì tự lo.")),
 dict(k='chat', short=True, cap=('"CON TÍNH RỒI', 'MẸ CỨ YÊN TÂM"'), cols=CC, moc=True, chat=dict(ten='Mỹ', tv='Đang hoạt động', gio='07:05', mau=V_, msgs=[
        ('Mỹ', 'Mẹ đóng đủ rồi, nghỉ là có lương hưu'),
        ('Mỹ', 'Con tính rồi, mẹ cứ yên tâm'),
        ('me', 'Để mẹ hỏi thêm đã con')]),
      say=("Mỹ nhắn thêm: mẹ đóng đủ rồi, nghỉ là có lương hưu. Bà Xuân trả lời, để mẹ hỏi thêm đã.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: Thái Lan, Nhật Bản', cap=('NGƯỜI GIÀ THÁI LAN', 'GẦN NỬA KHÔNG CÓ TIẾT KIỆM'), cols=CR, moc=True, giay=dict(
        tieu_de='NGƯỜI CAO TUỔI THÁI LAN SỐNG RA SAO', so='Nation Thailand 28/9/2025 · Nhân Dân 5/9/2026', dau='LẦN TRƯỚC', dieu=[
        ('Không có tiền tiết kiệm', 'GẦN MỘT NỬA'), ('Đang mang nợ', 'GẦN MỘT NỬA'), ('Trợ cấp tuổi già, 60–69 tuổi', '600 BAHT MỖI THÁNG'), ('Mức trợ cấp cao nhất', '1.000 BAHT')]),
      say=("Lần trước, nhìn sang Thái Lan. Báo Nation cho biết gần một nửa người cao tuổi nước này không có tiền tiết kiệm, gần một nửa đang mang nợ. "
           "Trợ cấp tuổi già cho người sáu mươi đến sáu mươi chín tuổi chỉ sáu trăm bạt mỗi tháng, theo báo Nhân Dân.")),
 dict(k='bignum', short=True, anh=HCM, cap=('NHẬT 2019: VỢ CHỒNG VỀ HƯU', 'HỤT 55.000 YÊN MỖI THÁNG'), cols=CR,
      value=20, fmt='{:,.0f}', unit=' TRIỆU YÊN', top='SỐ TIỀN CẶP VỢ CHỒNG NHẬT CẦN TỰ CÓ CHO 30 NĂM HƯU',
      sub='Japan Times 23/6/2019 · em quy đổi: giá bán yên VCB 167,33đ ngày 4/12/2026 (MoMo tổng hợp)', col=R_,
      say=("Nước giàu cũng không yên. Năm hai nghìn không trăm mười chín, nhóm chuyên gia của Cơ quan Dịch vụ Tài chính Nhật Bản đưa ra một phép tính. Vợ chồng về hưu, không đi làm, tiêu nhiều hơn thu khoảng năm mươi lăm nghìn yên mỗi tháng. "
           "Theo tỷ giá đầu tháng mười hai, là hơn chín triệu đồng. Sống ba mươi năm như thế, họ cần có hai mươi triệu yên, hơn ba tỷ ba trăm triệu đồng.")),
 dict(k='checklist', anh=HN, cap=('VIỆT NAM SO VỚI THÁI LAN', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: già nhanh, 20 đến 25 năm', V_), ('Giống: đa số già không lương hưu', V_), ('Khác: GDP mỗi người ta thấp hơn', R_), ('Khác: ta còn vài năm trước 2034', G_)],
      say=("So với Thái Lan, có hai điểm giống. Thứ nhất, già rất nhanh: từ lúc bắt đầu già hóa đến lúc thành xã hội già, cả hai nước đều chỉ mất khoảng hai mươi đến hai mươi lăm năm, theo báo Thanh Niên. Thứ hai, phần đông người già không có lương hưu. "
           "Hai điểm khác. GDP mỗi người của ta năm ngoái vẫn thấp hơn Thái Lan năm hai nghìn không trăm hai mươi mốt. Nhưng ta chưa thành xã hội già, còn vài năm chuẩn bị.")),
 D3('cf', ('cuong', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'TRƯA CHỦ NHẬT · QUÁN NƯỚC', ('"NGHỈ HƯU BÂY GIỜ', 'TÍNH SAO HẢ ANH?"'),
    ("Trưa Chủ nhật, bà Xuân rủ anh Tài ra quán nước đầu khu trọ. Bà hỏi, nghỉ hưu bây giờ thì được bao nhiêu tiền mỗi tháng. "
     "Anh Tài lắc đầu, bảo phải hỏi người biết tính, rồi đưa bà số điện thoại của em.")),
 # ---- Chương 4
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHIỀU THỨ BA · VĂN PHÒNG', ('"CUỐI THÁNG NÀY TÔI NGHỈ', 'ĐƯỢC KHÔNG CẬU?"'),
    ("Chiều thứ Ba, bà Xuân tới văn phòng em, mang theo tờ phiếu lương. Bà hỏi: cuối tháng này bà nghỉ được không, con gái bảo nghỉ là có lương hưu. "
     "Em mời bà ngồi, rồi cùng nhìn lại ba chi tiết, đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHI TIẾT 1 · BỮA TIỄN CHỊ HAI', ('CHI TIẾT 1: TUỔI HƯU NỮ', 'MỖI NĂM THÊM 4 THÁNG'),
    ("Chi tiết một, bữa tiễn chị Hai. Năm hai nghìn không trăm mười chín, lao động nữ về hưu ở năm mươi lăm tuổi. "
     "Từ năm hai nghìn không trăm hai mươi mốt, tuổi nghỉ hưu nữ tăng thêm bốn tháng mỗi năm. Năm sau là năm mươi bảy tuổi bốn tháng, đến năm hai nghìn không trăm ba mươi lăm là đủ sáu mươi tuổi. "
     "Bà Xuân sinh tháng hai năm một nghìn chín trăm bảy mươi mốt. Em tính bà đủ tuổi vào khoảng tháng mười năm hai nghìn không trăm hai mươi tám, lúc năm mươi bảy tuổi tám tháng. Nghỉ cuối tháng này là quá sớm."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHI TIẾT 2 · HAI DÒNG LƯƠNG', ('CHI TIẾT 2: LƯƠNG HƯU TÍNH THEO', 'LƯƠNG ĐÓNG BẢO HIỂM'),
    ("Chi tiết hai, hai dòng lương. Lương hưu không tính theo tám triệu rưỡi thực nhận, mà theo lương đóng bảo hiểm, bình quân cả quá trình. "
     "Theo luật hiện hành, lao động nữ đóng mười lăm năm được bốn mươi lăm phần trăm mức bình quân ấy. Thêm mỗi năm đóng được thêm hai phần trăm, cao nhất bảy mươi lăm phần trăm.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 3 · CÂU "CON GỬI MẸ"', ('CHI TIẾT 3: NGƯỜI GIÀ THÁI LAN', 'NGUỒN SỐNG SỐ 1 LÀ CON: 35,7%'),
    ("Chi tiết ba, câu con gửi mẹ. Theo báo Nation, trong các nguồn sống chính của người cao tuổi Thái Lan, con cái đứng đầu với ba mươi lăm phẩy bảy phần trăm, trợ cấp nhà nước chỉ mười ba phẩy ba phần trăm. "
     "Mỹ thương mẹ là thật. Nhưng khi Mỹ tới tuổi mẹ bây giờ, trong một nước đã già, ai gửi cho Mỹ?"), nguoc=True),
 dict(k='giay', short=True, cap=('LƯƠNG HƯU DỰ KIẾN', 'HƠN 3,6 TRIỆU MỖI THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='LƯƠNG HƯU DỰ KIẾN CỦA BÀ XUÂN (SỐ ƯỚC, EM TỰ TÍNH)', so='Công thức Luật BHXH 2024 · bình quân lương đóng giả định 6 triệu', dau='SỐ ƯỚC', dieu=[
        ('Làm tiếp tới 10/2028: hơn 23 năm', 'TỪ 61% = 3,66 TRIỆU'), ('Nghỉ cuối tháng này: 22 năm', '59% = 3,54 TRIỆU'), ('Nghỉ cuối tháng: chờ tới tuổi', 'KHOẢNG 22 THÁNG'), ('Chi tiêu một tháng (giả định)', '5 TRIỆU')]),
      say=("Giờ em ghép lại và ước tính. Em giả định bình quân lương đóng bảo hiểm sau điều chỉnh, tức lương các năm cũ được nhà nước quy lại theo giá hôm nay, khoảng sáu triệu đồng. "
           "Làm tiếp tới tháng mười năm hai nghìn không trăm hai mươi tám, bà có hơn hai mươi ba năm đóng, được ít nhất sáu mươi mốt phần trăm. Tức hơn ba triệu sáu trăm nghìn đồng mỗi tháng. "
           "Nghỉ cuối tháng này, bà có tròn hai mươi hai năm, được năm mươi chín phần trăm, hơn ba triệu rưỡi, và phải chờ khoảng hai mươi hai tháng mới tới tuổi nhận.")),
 dict(k='bignum', short=True, anh=HCM, cap=('NGHỈ CUỐI THÁNG: 22 THÁNG', 'CẦN KHOẢNG 110 TRIỆU ĐỂ SỐNG'), cols=CR,
      value=110, fmt='{:,.0f}', unit=' TRIỆU', top='TIỀN SỐNG 22 THÁNG CHỜ ĐỦ TUỔI NẾU NGHỈ CUỐI THÁNG NÀY · EM TỰ TÍNH',
      sub='22 tháng x 5 triệu chi tiêu giả định · số ước', col=R_,
      say=("Em giả định bà tiêu khoảng năm triệu mỗi tháng, cả tiền trọ, tiền chợ và thuốc. Nghỉ cuối tháng này thì khoảng hai mươi hai tháng chờ tới tuổi cần khoảng một trăm mười triệu đồng. "
           "Khi đã có lương hưu, mỗi tháng vẫn hụt, nhiều nhất khoảng một triệu ba trăm nghìn đồng. Đó là già trước khi giàu, trong một căn phòng trọ.")),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường cho bà Xuân', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO BÀ XUÂN'), cols=CC, moc=True,
      cards=[('LÀM TIẾP', 'Tới 10/2028, đủ tuổi', 'Thêm năm đóng, thêm tỷ lệ'), ('NGHỈ CUỐI THÁNG', 'Chờ 22 tháng mới có lương', 'Tỷ lệ dừng ở 22 năm'), ('CÙNG LO', 'Mỹ góp phần hụt mỗi tháng', 'Mỹ cũng để dành cho Mỹ')],
      say=("Bà Xuân có ba con đường. Một, làm tiếp tới khi đủ tuổi, xin chuyển việc nhẹ hơn, thêm năm đóng là thêm tỷ lệ hưởng. "
           "Hai, nghỉ cuối tháng này, sống hai mươi hai tháng nhờ tiền để dành và tiền con. "
           "Ba, hai mẹ con cùng lo: Mỹ góp phần hụt, đồng thời để riêng một khoản cho tuổi già của chính Mỹ.")),
 dict(k='chat', cap=('"MẸ LÀM TIẾP', 'CON ĐỂ DÀNH CHO CẢ HAI"'), cols=CC, moc=True, chat=dict(ten='Mỹ', tv='Đang hoạt động', gio='21:20', mau=G_, msgs=[
        ('me', 'Mẹ hỏi rồi, mẹ làm tiếp tới tuổi'),
        ('Mỹ', 'Vậy con gửi mẹ phần hụt sau này'),
        ('Mỹ', 'Con mở thêm sổ để dành cho con')]),
      say=("Tối thứ Tư, bà Xuân nhắn Mỹ: mẹ hỏi rồi, mẹ làm tiếp tới tuổi. Mỹ đáp, con sẽ gửi mẹ phần hụt, và mở thêm một sổ để dành cho riêng con.")),
 D3('pk', ('trang', 'noi', 'smile'), ('cuong', 'noi', 'smile'), 'TỐI THỨ NĂM · PHÒNG TRỌ', ('CHƯA NGHỈ ĐƯỢC', 'NHƯNG ĐÃ BIẾT SỐ'),
    ("Tối thứ Năm, anh Tài lại ghé. Bà Xuân nhờ anh hỏi phòng nhân sự xem có chỗ nào ở khâu kiểm hàng, đỡ phải ngồi máy cả ngày. "
     "Bà bảo, chưa nghỉ được thì thôi, nhưng giờ bà biết mình sẽ có bao nhiêu, và còn bao lâu.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'LƯƠNG HƯU ĐỦ MẤY PHẦN CHI TIÊU?'), cols=CC, moc=True,
      items=[('A. Đủ cả chi tiêu tháng', G_), ('B. Từ một nửa tới chưa đủ', V_), ('C. Dưới một nửa, hoặc chưa có', R_)],
      say=("Phép thử cho nhà mình. Anh chị mở ứng dụng bảo hiểm xã hội VssID, xem số năm đã đóng và lương đóng của bố mẹ hoặc của mình. "
           "Ước lương hưu theo công thức vừa rồi, so với chi tiêu một tháng. A, đủ cả chi tiêu tháng. B, từ một nửa tới chưa đủ. "
           "C, dưới một nửa, hoặc chưa có lương hưu. Đây là mốc em tự đặt để soi.")),
 dict(k='giay', cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ 1/1/2027'), cols=CC, moc=True, giay=dict(
        tieu_de='3 ĐIỀU NÊN THEO DÕI', so='CafeF 18/11/2026 · Giáo dục Việt Nam 3/11/2026', dau='TIN THẬT', dieu=[
        ('Tuổi hưu nữ năm 2027', '57 TUỔI 4 THÁNG'), ('Lương tối thiểu vùng I, 2027', '5,7 TRIỆU'), ('Số năm đóng của bố mẹ', 'TRA VSSID')]),
      say=("Ba điều nên theo dõi. Một, từ đầu năm sau, tuổi nghỉ hưu nữ là năm mươi bảy tuổi bốn tháng. "
           "Hai, lương tối thiểu vùng một lên năm triệu bảy trăm nghìn đồng từ ngày một tháng một, và lương đóng bảo hiểm không được thấp hơn mức này. "
           "Ba, số năm đã đóng của bố mẹ trên ứng dụng bảo hiểm xã hội VssID.")),
 D3('cf', ('trang', 'noi', 'smile'), ('cuong', 'noi', 'smile'), 'KẾT · CHỦ NHẬT 13/12', ('GIÀ TRƯỚC KHI GIÀU', 'THÌ TÍNH TRƯỚC KHI GIÀ'),
    ("Chủ nhật, bà Xuân lại ra quán nước với anh Tài. Bà bảo, chị Hai ngày xưa nghỉ năm mươi lăm, bà thì phải tới gần năm mươi tám. "
     "Già trước khi giàu là chuyện cả nước, nhưng tính trước khi già là chuyện nhà mình."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('LƯƠNG HƯU, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Lương hưu, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin lương hưu, vĩ mô em cập nhật mỗi ngày trên web chứng khoán Huy Nguyễn chấm com. Cần ước lương hưu cho bố mẹ, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'LƯƠNG HƯU ĐỦ SỐNG KHÔNG?'), cols=CC,
      say=("Bình luận một chữ: lương hưu của bố mẹ, hoặc của anh chị sau này, ở mức nào? A, đủ cả chi tiêu tháng. B, từ một nửa tới chưa đủ. Hay C, dưới một nửa, hoặc chưa có? "
           "Nhà nào chọn C thì kể em nghe định lo phần hụt thế nào nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Thái Lan 21,6% Người Từ 60, Già Trước Khi Giàu: Mẹ Mình Sao?'
MT = ("Thái Lan: khoảng 21,6% dân số từ 60 tuổi (giữa 2026). Việt Nam: 16% (9/2025). Thái Lan đã thành xã hội già khi GDP mỗi người mới khoảng 7.000 USD – già trước khi giàu. "
      "Bà Xuân, 55 tuổi, công nhân may ở khu Bình Dương cũ (nay thuộc TP.HCM), đóng BHXH 22 năm; con gái Mỹ bảo mẹ nghỉ đi, con gửi tiền. Nghỉ được chưa, lương hưu bao nhiêu, đủ sống không? "
      "Ba chi tiết, một lần trước (Thái Lan, Nhật Bản) và một phép thử 5 phút. Bà Xuân, Mỹ, anh Tài, chị Hai là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• Nhân Dân 5/9/2026: Thái Lan – khoảng 21,6% dân số từ 60 tuổi trở lên tính đến giữa năm 2026; trợ cấp tuổi già 600 baht/tháng (60–69 tuổi), cao nhất 1.000 baht (từ 90 tuổi)\n"
      "• VnExpress 5/1/2026 (Cục Thống kê): GDP bình quân đầu người năm 2025 là 5.026 USD\n"
      "• Tỷ giá: giá bán yên của một ngân hàng thương mại lớn (Vietcombank) 167,33 đồng/yên ngày 4/12/2026 (bảng tổng hợp tỷ giá MoMo) – em quy đổi 55.000 yên ≈ 9,2 triệu đồng; 20 triệu yên ≈ 3,35 tỷ đồng\n"
      "• Thanh Niên 10/12/2025 (dẫn UNFPA, World Bank, Cục Thống kê): đến 27/9/2025 Việt Nam có 16,5 triệu người từ 60 tuổi, 16% dân số; chỉ khoảng 1/4 người cao tuổi có lương hưu hoặc trợ cấp; thu nhập bình quân đầu người khoảng 4.900 USD năm 2025; Việt Nam dự kiến mất khoảng 25 năm để tỷ lệ người từ 65 tuổi tăng từ 7% lên 14%, tương đương Nhật Bản, Thái Lan\n"
      "• SGGP 20/2/2024 (dẫn Nikkei Asia, The Economist, IMF): Thái Lan 16% dân số từ 65 tuổi; GDP bình quân đầu người 7.000 USD năm 2021; khi Nhật Bản có tỷ lệ người già tương tự, Nhật giàu hơn Thái Lan ngày nay khoảng 5 lần\n"
      "• Báo Văn hóa 24/12/2024 (dẫn Yonhap): ngưỡng xã hội già là trên 14% dân số từ 65 tuổi; Hàn Quốc 15% năm 2019, 20% (siêu già) tháng 12/2024\n"
            "• Tuổi Trẻ 27/1/2026 (dự báo dân số 2024–2074 của Cục Thống kê và UNFPA): Việt Nam bước vào thời kỳ dân số già từ năm 2034, khi người từ 65 tuổi đạt 14%\n"
      "• VOV 3/7/2026: hơn 3,5 triệu người hưởng lương hưu, trợ cấp BHXH hằng tháng, tăng 8% từ 1/7/2026 (Nghị định 162/2026/NĐ-CP)\n"
      "• Nation Thailand 28/9/2025: gần một nửa người cao tuổi Thái Lan không có tiết kiệm, gần một nửa mang nợ; nguồn thu nhập chính: con cái 35,7%, đi làm 33,9%, trợ cấp nhà nước 13,3%\n"
            "• Japan Times 23/6/2019: báo cáo nhóm chuyên gia của Cơ quan Dịch vụ Tài chính Nhật – cặp vợ chồng về hưu không đi làm hụt khoảng 55.000 yên/tháng, 30 năm cần tới 20 triệu yên\n"
      "• CafeF 18/11/2026 (Bộ luật Lao động 2019, Nghị định 135/2020): tuổi nghỉ hưu nữ từ 2021 là 55 tuổi 4 tháng, mỗi năm thêm 4 tháng; năm 2027 nữ 57 tuổi 4 tháng, nam 61 tuổi 9 tháng; nữ đủ 60 tuổi năm 2035\n"
      "• SGGP 5/7/2025 (Luật BHXH 2024): lương hưu lao động nữ = 45% bình quân tiền lương làm căn cứ đóng BHXH ứng với 15 năm, thêm mỗi năm 2%, tối đa 75%\n"
      "• Giáo dục Việt Nam 3/11/2026 (Nghị định 399/2026/NĐ-CP): lương tối thiểu vùng I từ 1/1/2027 là 5.700.000 đồng/tháng (hiện hành 5.310.000 đồng)\n"
      "• Em tự tính – SỐ ƯỚC, ví dụ giả định theo công thức luật hiện hành: bà Xuân sinh 2/1971, tuổi hưu nữ năm 2028 = 55 tuổi 4 tháng + 7 × 4 tháng = 57 tuổi 8 tháng, đủ tuổi khoảng 10/2028 (còn 22 tháng); "
      "làm tiếp: 23 năm 10 tháng, chỉ tính phần tròn 23 năm (chưa cộng tháng lẻ) → ít nhất 45% + 8 × 2% = 61%; nghỉ cuối tháng 12/2026: tròn 22 năm → 59%. Bình quân lương đóng BHXH đã điều chỉnh giả định 6 triệu: 61% × 6 = 3,66 triệu; 59% × 6 = 3,54 triệu. "
      "Chi tiêu giả định 5 triệu/tháng → hụt khoảng 1,3 triệu (5 − 3,66 = 1,34); nghỉ cuối tháng này: chờ khoảng 22 tháng (1/2027–10/2028) × 5 triệu = 110 triệu. Chưa tính điều chỉnh lương hưu sau này. Mốc A/B/C là mốc tự đặt để soi. "
      "Số thật của từng người tra trên VssID hoặc hỏi cơ quan BHXH.\n\n"
      "Lương hưu, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn ước lương hưu cho bố mẹ: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-14', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Đề dùng được tới hết 2026 (trước khi tuổi hưu 2027 có hiệu lực thì vẫn đúng mốc "năm sau")',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['già trước khi giàu', 'dân số già', 'Thái Lan già hóa', 'lương hưu 2027', 'tuổi nghỉ hưu 2027', 'cách tính lương hưu', 'lương hưu công nhân', 'BHXH 22 năm', 'người cao tuổi', 'chứng khoán Huy Nguyễn'],
    bia_hook=['7.000 ĐÔ', 'NHẬT GẤP 5 LẦN'], badge='THÁI LAN ĐÃ GIÀ', bia_anh=HCM,
    bia_hook_b=['ĐÓNG 22 NĂM', 'NGHỈ HƯU CHƯA?'], badge_b='LƯƠNG HƯU ĐỦ SỐNG?',
    bia_hook_c=['MẸ NGHỈ ĐI', 'CON GỬI TIỀN?'], badge_c='THẬT KHÔNG???',
    reel_hook='THÁI LAN 21,6% NGƯỜI TỪ 60|GIÀ TRƯỚC KHI GIÀU???',
    fb_post=("Thái Lan: khoảng 21,6% dân số từ 60 tuổi (Nhân Dân). Việt Nam (9/2025): 16%, 16,5 triệu người (Thanh Niên).\n"
             "👉 Thái Lan đã thành xã hội già khi GDP mỗi người mới khoảng 7.000 USD – Nhật lúc già tương tự giàu hơn khoảng 5 lần\n👉 Ở Việt Nam, chỉ khoảng 1/4 người cao tuổi có lương hưu hoặc trợ cấp\n"
             "Lương hưu của bố mẹ anh chị đủ mấy phần chi tiêu?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: GIÀ TRƯỚC KHI GIÀU – THÁI LAN 21,6%% NGƯỜI TỪ 60 (NV1 6/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    nd = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, nd, len(S)))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
