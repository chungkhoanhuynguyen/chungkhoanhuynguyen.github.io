# -*- coding: utf-8 -*-
# NV1 14/12/2026 01:01 – VIDEO DÀI kênh chính "Thưởng Tết 2027 cao nhất 1,843 tỷ, bình quân 8,91 triệu: người ở giữa nhận bao nhiêu?" (KEY CH1812TT, đăng 18/12/2026 07:00)
# Khác video cũ CH0512TT (5/12: Tây Ninh/Bắc Ninh/Cần Thơ, tờ giấy tủ lạnh, Tết Quý Mão 2023): video này dùng số CẢ NƯỚC của Bộ Nội vụ 2/12/2026, góc "bình quân vs người ở giữa",
#   3 tuần Tết tiêu gì, lần trước = Tết Giáp Thìn 2024 (kỷ lục 5,68 tỷ, bình quân đứng yên).
# Nguồn (đã mở bài gốc 14/12/2026):
#  - VnEconomy 2/12/2026 16:51; Tiền Phong 2/12/2026 12:46; Báo Văn hóa 2/12/2026 15:50; Báo Pháp luật VN 3/12/2026 – Thứ trưởng Bộ Nội vụ, họp báo Chính phủ thường kỳ tháng 11 (2/12/2026),
#    số SƠ BỘ 33 tỉnh, thành tính đến 1/12/2026: 63.705 DN, khoảng 5,8 triệu lao động (Tiền Phong 5,86 triệu); Tết Nguyên đán Đinh Mùi 2027: 4 triệu lao động có kế hoạch thưởng,
#    bình quân 8,91 triệu/người, tăng khoảng 4% (Văn hóa/Tiền Phong: so với 8,53 triệu năm 2026 – số Bộ dùng để so, khác số chính thức 8,69 công bố 4/2/2026 → KHÔNG tự so 8,91 với 8,69);
#    DN 100% vốn NN 9,37 triệu (bằng 99% năm trước), dân doanh 8,09 (+12%), FDI 9,36 (+2%); cao nhất 1,843 tỷ/người tại 1 DN FDI ở TP.HCM; Đà Nẵng 1,593 tỷ, Hà Nội 1,35 tỷ, Đồng Nai 900 triệu.
#    Lương bình quân 2026: 10,85 triệu/tháng (+12%). Thứ trưởng: thống kê sớm hơn mọi năm, nhiều DN chưa có kế hoạch thưởng → chưa phản ánh đầy đủ.
#    Tổng LĐLĐ hỗ trợ 2.000 vé tàu và 550 vé máy bay khứ hồi (VnEconomy 2/12/2026). Bài Bộ KHÔNG nêu mức thấp nhất cả nước, KHÔNG nêu trung vị.
#  - Thương hiệu và Công luận 5/12/2026 (Báo cáo 11156/SNV-LĐVL ngày 24/11/2026 Sở Nội vụ Đà Nẵng): Tết Nguyên đán 2027 cao nhất 1,593 tỷ (Tổng giám đốc DN FDI khách sạn, nghỉ dưỡng);
#    thấp nhất 100.000 đ (dân doanh); bình quân khối FDI hơn 7,65 triệu.
#  - Lần trước – VnEconomy 29/12/2023 (Bộ LĐTBXH, 62/63 tỉnh, 4,79 triệu LĐ): Tết Giáp Thìn 2024 bình quân 6,85 triệu, ngang Tết Quý Mão 2023; cao nhất 5,68 tỷ (quản lý cấp cao DN FDI Long An).
#    Nhân Dân 9/2/2024: xác nhận 6,85 triệu, 5,68 tỷ. Thời báo Tài chính VN 8/1/2025 (Chinhphu.vn): Tết Ất Tỵ 2025 bình quân 7,72 triệu (+13%), cao nhất 1,908 tỷ (FDI TP.HCM).
#    Thời báo Tài chính VN 4/2/2026 (Bộ Nội vụ): Tết Bính Ngọ 2026 bình quân 8,69 triệu (+13%), hơn 4,2 triệu lao động.
# Em tự tính: 1.843 / 8,91 ≈ 207 lần; 8,91 / 10,85 ≈ 0,82 tháng lương; 5,68 / 1,843 ≈ 3 lần.
#   Ví dụ giả định xưởng Quyên (50 người): 45 × 6 + 4 × 10 + 110 = 420 triệu ÷ 50 = 8,4 triệu bình quân; bỏ giám đốc 310 ÷ 49 ≈ 6,33; 45/50 = 90% dưới bình quân; người đứng giữa 6 triệu.
#   Sổ chi Tết năm ngoái (giả định): vé xe 3 + quà biếu 3 + lì xì 2 + sắm Tết 4 = 12 triệu; thưởng 6 + 2 = 8 → hụt 4 triệu, tháng Giêng ứng lương 4 triệu.
#   Kế hoạch mới (giả định): thưởng chắc 6 + 3 = 9 triệu; chi Tết trần 7,5 (vé 3 + quà 2 + lì xì 1 + sắm 1,5); để riêng 1,5 cho tháng Giêng.
# Quyên (kế toán xưởng may vùng Bình Dương cũ, nay thuộc TP.HCM từ 1/7/2025) và Tài (chồng, thợ điện), anh Lộc (chủ thầu) là nhân vật hư cấu; số nhà Quyên là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261214_0101'
KEY = 'CH1812TT'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('CAO NHẤT 1,843 TỶ MỘT NGƯỜI', 'BÌNH QUÂN 8,91 TRIỆU'), cols=CC, noti=dict(gio='21:05', ngay='Thứ Bảy 12/12', items=[
        ('Tin tức', 'Tóm tắt theo VnEconomy · 2/12/2026', 'Thưởng Tết Nguyên đán 2027 cao nhất 1,843 tỷ đồng/người, tại một doanh nghiệp vốn nước ngoài ở TP.HCM', V_),
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 2/12/2026', 'Số sơ bộ: 4 triệu lao động có kế hoạch thưởng, bình quân 8,91 triệu đồng/người', G_)]),
      say=("Thưởng Tết năm nay của anh chị gần con số nào hơn: một tỷ tám trăm bốn mươi ba triệu, hay khoảng chín triệu đồng? "
           "Tít báo mở bằng con số tiền tỷ ấy, của đúng một người, ở một doanh nghiệp vốn nước ngoài. "
           "Còn bình quân cả nước, theo số sơ bộ của Bộ Nội vụ, khoảng tám triệu chín trăm nghìn đồng một người.")),
 dict(k='bignum', short=True, anh=HCM, cap=('BÌNH QUÂN', 'CÓ PHẢI MỨC PHẦN ĐÔNG NHẬN?'), cols=CC,
      value=8.91, fmt='{:,.2f}', unit=' TRIỆU', top='THƯỞNG TẾT NGUYÊN ĐÁN 2027 BÌNH QUÂN · SỐ SƠ BỘ 33 TỈNH, THÀNH',
      sub='Bộ Nội vụ, họp báo Chính phủ 2/12/2026 · VnEconomy, Tiền Phong', col=V_,
      say=("Nhưng bình quân có phải là mức phần đông người lao động nhận không? Người đứng ở giữa hàng nhận bao nhiêu? "
           "Cuối phim có một phép thử năm phút để anh chị tự soi.")),
 D3('pk', ('trang', 'dienthoai', 'worried'), ('hung', 'noi', 'smile'), 'TỐI THỨ BẢY 12/12 · PHÒNG KHÁCH', ('KẾ TOÁN XƯỞNG MAY', 'VÀ ANH THỢ ĐIỆN'),
    ("Em, Huy Nguyễn, kể anh chị nghe chuyện chị Quyên. Quyên ba mươi tám tuổi, làm kế toán cho một xưởng may tư nhân ở vùng Bình Dương cũ, nay thuộc Thành phố Hồ Chí Minh. "
     "Chồng chị, anh Tài, là thợ điện, làm theo công trình cho một chủ thầu. Tối thứ Bảy, Tài đọc to cái tít thưởng tiền tỷ, rồi cười: năm nay chắc thưởng khá.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng cuối bảng thưởng', V_), ('2. Câu "mấy con số" của Tài', V_), ('3. Ghi chú cuối sổ chi Tết', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, dòng cuối cùng trong bảng thưởng Quyên làm ở xưởng. "
           "Hai, câu anh Tài nói về mấy con số trên báo. Ba, dòng ghi chú cuối cuốn sổ chi Tết năm ngoái.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Bảng thưởng ở xưởng may', cap=('BẢNG THƯỞNG 50 NGƯỜI', 'BÌNH QUÂN 8,4 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='BẢNG THƯỞNG TẾT XƯỞNG MAY (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · 50 người', dau='VÍ DỤ', dieu=[
        ('Công nhân, 45 người', '6 TRIỆU MỖI NGƯỜI'), ('Tổ trưởng, 4 người', '10 TRIỆU MỖI NGƯỜI'), ('Giám đốc xưởng', '110 TRIỆU'), ('Bình quân cả xưởng', '8,4 TRIỆU')]),
      say=("Thứ Hai, mười bốn tháng mười hai, Quyên lập bảng thưởng Tết cho xưởng. Em giả định bảng ấy thế này. "
           "Bốn mươi lăm công nhân, mỗi người sáu triệu. Bốn tổ trưởng, mỗi người mười triệu.")),
 dict(k='giay', cap=('DÒNG CUỐI BẢNG', 'GIÁM ĐỐC XƯỞNG'), cols=CC, giay=dict(
        tieu_de='BẢNG THƯỞNG TẾT XƯỞNG MAY (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · 50 người', dau='VÍ DỤ', dieu=[
        ('Công nhân, 45 người', '6 TRIỆU MỖI NGƯỜI'), ('Tổ trưởng, 4 người', '10 TRIỆU MỖI NGƯỜI'), ('Giám đốc xưởng', '110 TRIỆU'), ('Bình quân cả xưởng', '8,4 TRIỆU')]),
      say=("Dòng cuối cùng là giám đốc xưởng, một trăm mười triệu. Phần mềm tự tính ô bình quân: tám triệu bốn trăm nghìn đồng.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'worried'), 'TỐI THỨ HAI 14/12 · PHÒNG KHÁCH', ('"XƯỞNG EM CŨNG GẦN', 'BẰNG CẢ NƯỚC RỒI"'),
    ("Tối đó, Tài nghe chuyện bảng thưởng, vỗ đùi: tám triệu bốn trăm nghìn, vậy xưởng em cũng gần bằng cả nước rồi còn gì. "
     "Quyên không đáp, chị nhìn dòng cuối bảng."), nguoc=True),
 dict(k='noti', cap=('BỘ NỘI VỤ: 4 TRIỆU LAO ĐỘNG', 'CÓ KẾ HOẠCH THƯỞNG TẾT'), cols=CC, moc=True, noti=dict(gio='21:40', ngay='Thứ Hai 14/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Văn hóa · 2/12/2026', 'Bình quân 8,91 triệu, tăng khoảng 4% so với mốc 8,53 triệu Bộ dùng để so; số sơ bộ 33 tỉnh, thành', G_),
        ('Tin tức', 'Tóm tắt theo Báo Pháp luật VN · 3/12/2026', 'Số liệu tổng hợp từ 63.705 doanh nghiệp đã báo cáo', V_)]),
      say=("Theo Bộ Nội vụ, khoảng bốn triệu lao động đã có kế hoạch thưởng Tết Đinh Mùi, tức Tết năm hai nghìn không trăm hai mươi bảy. Mức bình quân tăng khoảng bốn phần trăm so với mốc Bộ dùng để so. "
           "Đây là số sơ bộ, tức số tạm, của ba mươi ba tỉnh, thành.")),
 dict(k='bars', anh=HN, cap=('THƯỞNG BÌNH QUÂN THEO KHỐI', 'DÂN DOANH THẤP NHẤT'), cols=CC, moc=True,
      top='THƯỞNG TẾT NGUYÊN ĐÁN 2027 BÌNH QUÂN, TRIỆU ĐỒNG · BỘ NỘI VỤ 2/12/2026, SỐ SƠ BỘ',
      bars=[('100% vốn NN', 9.37, G_, '9,37 triệu'), ('Vốn nước ngoài', 9.36, X_, '9,36 triệu'), ('Dân doanh', 8.09, R_, '8,09 triệu')],
      say=("Chia theo khối, doanh nghiệp một trăm phần trăm vốn Nhà nước và doanh nghiệp vốn nước ngoài cùng khoảng chín triệu bốn trăm nghìn đồng. "
           "Khối dân doanh, tức doanh nghiệp tư nhân trong nước như xưởng của Quyên, thấp nhất, khoảng tám triệu một trăm nghìn, dù đã tăng mười hai phần trăm.")),
 D3('cf', ('hung', 'noi', 'smile'), ('trang', 'noi', 'worried'), 'SÁNG THỨ BA 15/12 · QUÁN CÀ PHÊ', ('BÌNH QUÂN', 'LÀ CỘNG LẠI RỒI CHIA ĐỀU'),
    ("Sáng thứ Ba, ở quán cà phê đầu hẻm, Quyên giải thích cho chồng: bình quân là cộng hết tiền thưởng lại, rồi chia đều cho số người. "
     "Tài bảo vậy cứ lấy số đó mà tính Tết.")),
 # ---- Chương 2
 dict(k='noti', ch='Chương 2 – Kỷ lục nằm ở một người', cap=('ĐÀ NẴNG: CAO NHẤT GẦN 1,6 TỶ', 'THẤP NHẤT 100 NGHÌN, DÂN DOANH'), cols=CR, moc=True, noti=dict(gio='07:30', ngay='Thứ Ba 15/12', items=[
        ('Tin tức', 'Tóm tắt theo Thương hiệu và Công luận · 5/12/2026', 'Đà Nẵng: thưởng Tết Nguyên đán 2027 cao nhất 1,593 tỷ đồng, cho vị trí tổng giám đốc một doanh nghiệp vốn nước ngoài', V_),
        ('Tin tức', 'Tóm tắt theo Thương hiệu và Công luận · 5/12/2026', 'Mức thấp nhất 100.000 đồng/người, ở khối dân doanh', R_)]),
      say=("Tin Đà Nẵng còn rõ hơn. Mức cao nhất ở đó gần một tỷ sáu trăm triệu đồng, cho một tổng giám đốc khối vốn nước ngoài. "
           "Mức thấp nhất ở Đà Nẵng, trong khối dân doanh, là một trăm nghìn đồng một người.")),
 dict(k='giay', short=True, cap=('BỘ CÔNG BỐ CAO NHẤT, BÌNH QUÂN', 'CHƯA CÓ MỨC NGƯỜI Ở GIỮA'), cols=CC, moc=True, giay=dict(
        tieu_de='BỘ NỘI VỤ CÔNG BỐ GÌ? · TẾT NGUYÊN ĐÁN 2027', so='Họp báo Chính phủ 2/12/2026 · em đối chiếu VnEconomy, Báo Pháp luật VN', dau='TIN THẬT', dieu=[
        ('Mức cao nhất cả nước', 'CÓ: 1,843 TỶ'), ('Bình quân cả nước, theo khối', 'CÓ: 8,91 TRIỆU'), ('Mức thấp nhất cả nước', 'BÀI KHÔNG NÊU'), ('Mức của người đứng giữa', 'BÀI KHÔNG NÊU')]),
      say=("Không bài nào nêu mức thấp nhất cả nước. "
           "Cũng không có mức của người đứng giữa, tức người đứng chính giữa hàng nếu xếp cả bốn triệu lao động theo mức thưởng. "
           "Số ấy em không có, nên em không đoán.")),
 dict(k='chat', cap=('ANH LỘC CHỦ THẦU:', '"THƯỞNG TÍNH SAU NHA"'), cols=CR, moc=True, chat=dict(ten='Anh Lộc chủ thầu', tv='Đang hoạt động', gio='11:20', mau=R_, msgs=[
        ('me', 'Anh ơi, Tết này anh em mình có thưởng không anh?'),
        ('Anh Lộc chủ thầu', 'Công trình chưa nghiệm thu, chủ nhà chưa trả đợt cuối'),
        ('Anh Lộc chủ thầu', 'Thưởng tính sau nha em')]),
      say=("Trưa thứ Ba, Tài nhắn hỏi anh Lộc, chủ thầu anh hay theo. Anh Lộc trả lời: công trình chưa nghiệm thu, tức chủ nhà chưa kiểm và nhận bàn giao, chủ nhà chưa trả đợt cuối, thưởng tính sau nha em.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'TỐI THỨ BA 15/12 · PHÒNG KHÁCH', ('"THỢ NHƯ ANH', 'CÓ TRONG MẤY CON SỐ ĐÓ ĐÂU"'),
    ("Tối đó Tài về nhà, không còn nhắc cái tít tiền tỷ. Anh buột miệng một câu: thợ như anh thì có trong mấy con số đó đâu em. "
     "Quyên lấy cuốn sổ chi Tết năm ngoái trong ngăn kéo ra."), nguoc=True),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Ba tuần Tết tiền đi đâu', cap=('TẾT NĂM NGOÁI CHI 12 TRIỆU', 'THƯỞNG CẢ NHÀ 8 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='SỔ CHI TẾT NĂM NGOÁI CỦA QUYÊN (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · ba tuần quanh Tết', dau='VÍ DỤ', dieu=[
        ('Vé xe khách hai vợ chồng, khứ hồi', '3 TRIỆU'), ('Quà biếu hai bên nội ngoại', '3 TRIỆU'), ('Lì xì', '2 TRIỆU'), ('Sắm Tết, ăn uống', '4 TRIỆU')]),
      say=("Ba tuần quanh Tết năm ngoái, vé xe khách hai vợ chồng về quê Quảng Ngãi cả đi lẫn về ba triệu. "
           "Quà biếu hai bên ba triệu. Lì xì hai triệu. Sắm Tết, ăn uống bốn triệu. Tổng cộng mười hai triệu đồng, "
           "trong khi thưởng Tết năm ấy của cả nhà, em giả định, được tám triệu.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TỐI THỨ BA · BÊN CUỐN SỔ', ('BA TUẦN TẾT', 'TIÊU HƠN CẢ TIỀN THƯỞNG'),
    (""
     "Cộng lại, ba tuần Tết đi nhiều tiền hơn cả khoản thưởng. Ở trang cuối, có một dòng chữ nhỏ chị viết hồi tháng Giêng."), nguoc=True),
 dict(k='noti', cap=('DỰ KIẾN HỖ TRỢ', '2.000 VÉ TÀU, 550 VÉ MÁY BAY'), cols=CC, moc=True, noti=dict(gio='22:10', ngay='Thứ Ba 15/12', items=[
        ('Tin tức', 'Tóm tắt theo VnEconomy · 2/12/2026', 'Tổng Liên đoàn Lao động dự kiến hỗ trợ 2.000 vé tàu và 550 vé máy bay khứ hồi cho người lao động về quê đón Tết', G_),
        ('Tin tức', 'Tóm tắt theo VnEconomy · 2/12/2026', 'Mức hỗ trợ khoảng 1 đến 2,5 triệu đồng/người cho lao động khó khăn', V_)]),
      say=("Theo VnEconomy, Tổng Liên đoàn Lao động dự kiến hỗ trợ hai nghìn vé tàu và năm trăm năm mươi vé máy bay khứ hồi cho người lao động về quê đón Tết.")),
 # ---- Chương 4
 dict(k='giay', ch='Chương 4 – Lần trước: Tết Giáp Thìn 2024', short=True, cap=('TẾT 2024: CAO NHẤT 5,68 TỶ', 'BÌNH QUÂN ĐỨNG YÊN'), cols=CC, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (TẾT GIÁP THÌN 2024)', so='Bộ LĐTBXH, theo VnEconomy 29/12/2023 · Nhân Dân 9/2/2024', dau='LẦN TRƯỚC', dieu=[
        ('Mức cao nhất cả nước', '5,68 TỶ, DN VỐN NƯỚC NGOÀI'), ('Phạm vi số liệu', '2024: 62 TỈNH; NAY: 33 TỈNH, SƠ BỘ'), ('Bình quân cả nước', '6,85 TRIỆU'), ('So với Tết 2023', 'NGANG BẰNG')]),
      say=("Lần trước là Tết Giáp Thìn, năm hai nghìn không trăm hai mươi tư. Theo Bộ Lao động, Thương binh và Xã hội khi ấy, mức cao nhất cả nước là năm tỷ sáu trăm tám mươi triệu đồng. "
           "Người nhận là một quản lý doanh nghiệp vốn nước ngoài ở Long An. "
           "Nhưng bình quân cả nước chỉ khoảng sáu triệu tám trăm năm mươi nghìn đồng, ngang bằng Tết năm trước đó.")),
 dict(k='bars', anh=HN, cap=('BÌNH QUÂN NHÍCH TỪNG NĂM', 'KỶ LỤC LÊN XUỐNG THẤT THƯỜNG'), cols=CC, moc=True,
      top='THƯỞNG TẾT BÌNH QUÂN, TRIỆU ĐỒNG · SỐ TỔNG HỢP LẦN CUỐI MỖI NĂM · NHÂN DÂN 9/2/2024, TBTC 8/1/2025, 4/2/2026',
      bars=[('Tết 2024', 6.85, X_, '6,85 triệu'), ('Tết 2025', 7.72, V_, '7,72 triệu'), ('Tết 2026', 8.69, G_, '8,69 triệu')],
      say=("Tết Ất Tỵ, bình quân lên khoảng bảy triệu bảy trăm nghìn. "
           "Tết vừa rồi, theo số Bộ tổng hợp đầu tháng Hai, bình quân khoảng tám triệu bảy trăm nghìn. "
           "Còn mức cao nhất Tết Ất Tỵ tụt còn khoảng một tỷ chín trăm triệu. "
           "Điều này nghĩa là gì với túi tiền anh chị? Con số kỷ lục nhảy lên xuống theo một vài người, còn mức chung chỉ nhích dần, hai năm gần đây mỗi năm chưa tới một triệu.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: kỷ lục ở DN vốn ngoại', V_), ('Giống: là kế hoạch DN báo lên', V_), ('Khác: 2024 bình quân đứng yên', G_), ('Khác: kỷ lục 5,68 tỷ, nay 1,843', G_)],
      say=("So với lần trước, hai điểm giống. Mức cao nhất cả nước đều ở doanh nghiệp vốn nước ngoài. Và số Bộ công bố đều là kế hoạch doanh nghiệp báo lên, chưa phải tiền đã phát. "
           "Hai điểm khác. Tết năm hai nghìn không trăm hai mươi tư, bình quân đứng yên. Năm nay tăng khoảng bốn phần trăm, so với mốc tám triệu năm trăm ba mươi nghìn mà Bộ dùng để so. Anh chị đừng lấy số năm nay chia cho cột Tết vừa rồi trên biểu đồ, vì hai cột tổng hợp ở hai lúc khác nhau. "
           "Và kỷ lục năm ấy, năm tỷ sáu trăm tám mươi triệu, gấp khoảng ba lần kỷ lục năm nay, dù bình quân năm nay cao hơn.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHIỀU THỨ TƯ 16/12 · VĂN PHÒNG', ('"BÌNH QUÂN TÁM TRIỆU CHÍN', 'SAO NHÀ EM THẤY XA QUÁ?"'),
    ("Chiều thứ Tư, Quyên ghé văn phòng em, hỏi: bình quân cả nước gần chín triệu, sao nhà em thấy con số ấy xa quá? "
     "Em bảo chị, ta ghép lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG CUỐI BẢNG THƯỞNG', ('CHI TIẾT 1: 45 TRÊN 50 NGƯỜI', 'DƯỚI MỨC BÌNH QUÂN'),
    ("Chi tiết một, dòng cuối bảng thưởng. Bỏ dòng giám đốc một trăm mười triệu ra, bình quân xưởng chỉ còn khoảng sáu triệu ba trăm nghìn. "
     "Bốn mươi lăm trên năm mươi người, tức chín mươi phần trăm, nhận dưới mức bình quân. Người đứng giữa hàng nhận sáu triệu. "
     "Ở Đà Nẵng, một người khối vốn nước ngoài nhận gần một tỷ sáu trăm triệu, mà bình quân cả khối ấy chỉ hơn bảy triệu sáu trăm nghìn."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 2 · CÂU CỦA TÀI', ('CHI TIẾT 2: 4 TRIỆU NGƯỜI', '4 TRIỆU TRONG 5,8 TRIỆU LĐ'),
    ("Chi tiết hai, câu của anh Tài: thợ như anh có trong mấy con số đó đâu. Câu ấy có cơ sở. Số của Bộ chỉ gom từ hơn sáu mươi ba nghìn doanh nghiệp ở ba mươi ba tỉnh, thành đã báo cáo, với khoảng năm triệu tám trăm nghìn lao động. Trong đó, khoảng bốn triệu người có kế hoạch thưởng. "
     "Thứ trưởng cũng nói số được thống kê sớm, nhiều doanh nghiệp chưa có kế hoạch. "
     "Bài báo không nhắc đến thợ làm theo công trình. Nếu chủ thầu của anh Tài không nằm trong số doanh nghiệp đã báo cáo, thì khoản thưởng của anh cũng không có trong con số ấy.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 3 · GHI CHÚ CUỐI SỔ', ('CHI TIẾT 3: THƯỞNG BÌNH QUÂN', 'CHƯA TỚI MỘT THÁNG LƯƠNG'),
    ("Chi tiết ba, dòng ghi chú cuối sổ: tháng Giêng, ứng trước bốn triệu tiền lương. "
     "Theo Bộ Nội vụ, lương bình quân năm nay khoảng mười triệu tám trăm năm mươi nghìn một tháng. Em chia ra, thưởng bình quân chỉ bằng khoảng tám mươi hai phần trăm của một tháng lương. "
     "Tiêu hết khoản ấy trong ba tuần Tết, thì tháng Giêng tiền nhà, tiền điện vẫn đến đúng hẹn."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'TÍNH TẾT THEO SỐ CỦA NHÀ MÌNH'), cols=CC, moc=True,
      items=[('Bình quân bị vài người kéo lên', V_), ('Nhiều người ngoài bảng thống kê', V_), ('Thưởng chưa tới 1 tháng lương', V_)],
      say=("Ghép lại, câu trả lời cho chị Quyên: người đứng giữa cả nước nhận bao nhiêu thì chưa ai công bố, em không đoán. "
           "Ở xưởng của chị, người đứng giữa nhận sáu triệu. Và nhà chị nên tính Tết bằng con số đã chắc của chính nhà mình, không phải con số trên tít báo.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Thưởng Tết nên để làm gì?', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO KHOẢN THƯỞNG TẾT'), cols=CC, moc=True,
      cards=[('NHƯ MỌI NĂM', 'Chi Tết trước', 'Thiếu thì ứng lương'), ('ĐẶT TRẦN CHI TẾT', 'Theo số thưởng đã chắc', 'Không tính số chưa báo'), ('ĐỂ RIÊNG MỘT PHẦN', 'Cho tháng Giêng', 'Tiền nhà, điện, học phí')],
      say=("Thưởng Tết nên để làm gì? Nhà Quyên có ba con đường. Một, như mọi năm: chi Tết trước, thiếu thì ứng lương tháng sau. "
           "Hai, đặt trần chi Tết, tức mức chi tối đa, bằng đúng số thưởng đã được báo chắc chắn. "
           "Ba, để riêng một khoản cho tháng Giêng, trước khi tiêu khoản nào khác.")),
 dict(k='chat', cap=('TIN NHẮN TỐI THỨ TƯ', 'THƯỞNG 3 TRIỆU, 20 THÁNG CHẠP'), cols=CC, moc=True, chat=dict(ten='Anh Lộc chủ thầu', tv='Đang hoạt động', gio='20:15', mau=G_, msgs=[
        ('Anh Lộc chủ thầu', 'Chủ nhà trả đợt cuối rồi em'),
        ('Anh Lộc chủ thầu', 'Thưởng Tết anh em mỗi người 3 triệu, trả ngày 20 tháng Chạp'),
        ('me', 'Dạ, em cảm ơn anh')]),
      say=("Tối thứ Tư, anh Lộc nhắn lại: chủ nhà đã trả đợt cuối, thưởng Tết mỗi người ba triệu, trả ngày hai mươi tháng Chạp.")),
 dict(k='giay', cap=('CHỈ TÍNH 9 TRIỆU ĐÃ CHẮC', 'ĐỂ RIÊNG 1,5 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='KẾ HOẠCH TẾT MỚI CỦA NHÀ QUYÊN (VÍ DỤ GIẢ ĐỊNH)', so='6 triệu của Quyên + 3 triệu của Tài', dau='VÍ DỤ', dieu=[
        ('Vé xe về quê, khứ hồi', '3 TRIỆU'), ('Quà biếu hai bên', '2 TRIỆU'), ('Lì xì và sắm Tết', '2,5 TRIỆU'), ('Để riêng cho tháng Giêng', '1,5 TRIỆU')]),
      say=("Hai vợ chồng viết kế hoạch mới, chỉ tính chín triệu đã chắc. "
           "Vé xe giữ nguyên ba triệu. Quà biếu gọn lại hai triệu. Lì xì và sắm Tết hai triệu năm trăm nghìn. Còn một triệu năm trăm nghìn, Quyên để riêng trong một phong bì, ghi chữ tháng Giêng.")),
 D3('pk', ('trang', 'noi', 'smile'), ('hung', 'noi', 'relief'), 'TỐI THỨ TƯ 16/12 · PHÒNG KHÁCH', ('TẾT GỌN HƠN', 'THÁNG GIÊNG KHỎI ỨNG LƯƠNG'),
    ("Tài đọc lại, bảo Tết này gọn hơn năm ngoái. Quyên gạch dòng ghi chú cũ ở cuối sổ, viết thêm một dòng: tháng Giêng năm nay, không ứng lương. "
     "Tài cười, gấp tờ báo có cái tít tiền tỷ, bỏ vào thùng giấy vụn.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'THƯỞNG CÓ QUA NỔI 3 TUẦN TẾT?'), cols=CC, moc=True,
      items=[('A. Thưởng chắc lớn hơn chi Tết', G_), ('B. Vừa đủ, tháng Giêng chưa có', V_), ('C. Chi Tết vượt thưởng chắc', R_)],
      say=("Phép thử cho nhà mình. Anh chị cộng khoản thưởng Tết đã được báo chắc chắn của cả nhà, rồi so với số dự định chi trong ba tuần Tết năm nay. "
           "A, thưởng lớn hơn số chi Tết, còn dư để riêng cho tháng Giêng. B, vừa đủ cho Tết, nhưng tháng Giêng chưa có khoản để riêng. "
           "C, số chi Tết lớn hơn thưởng đã chắc, phải ứng lương hay vay thêm. Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo nhà mình.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN TẾT ĐINH MÙI'), cols=CC, moc=True,
      items=[('Số thưởng Tết đủ hơn của Bộ', V_), ('Phương án thưởng ở nơi làm', V_), ('Sổ chi ba tuần Tết nhà mình', V_)],
      say=("Ba điều nên theo dõi. Một, số thưởng Tết đầy đủ hơn khi Bộ Nội vụ tổng hợp thêm báo cáo. "
           "Hai, phương án thưởng Tết được thông báo tại chính nơi anh chị làm việc. "
           "Ba, cuốn sổ chi ba tuần Tết của nhà mình, để năm sau có số mà so.")),
 D3('cf', ('hung', 'noi', 'smile'), ('trang', 'noi', 'smile'), 'KẾT · QUÁN CÀ PHÊ ĐẦU HẺM', ('CON SỐ TRÊN BÁO', 'KHÔNG PHẢI PHONG BÌ NHÀ MÌNH'),
    ("Sáng thứ Năm, ông chủ quán cà phê hỏi Tài năm nay có được thưởng tiền tỷ như báo nói không. "
     "Tài cười: con số đó của một người, nhà em có chín triệu, đủ Tết, dư chút cho tháng Giêng."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'THƯỞNG CÓ QUA NỔI 3 TUẦN TẾT?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: thưởng Tết đã chắc của nhà anh chị năm nay ở mức nào? A, lớn hơn số chi Tết. B, vừa đủ cho Tết. Hay C, chi Tết vượt cả thưởng? "
           "Nhà nào chọn C, kể em nghe khoản nào nặng nhất nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Thưởng Tết 2027 Cao Nhất 1,843 Tỷ, Bình Quân 8,91 Triệu?'
MT = ("Thưởng Tết Nguyên đán Đinh Mùi 2027, số sơ bộ Bộ Nội vụ công bố tại họp báo Chính phủ ngày 2/12/2026: cao nhất 1,843 tỷ đồng/người (một doanh nghiệp FDI ở TP.HCM), khoảng 4 triệu lao động có kế hoạch thưởng, bình quân 8,91 triệu đồng/người. "
      "Chị Quyên, kế toán một xưởng may ở vùng Bình Dương cũ (nay thuộc TP.HCM), và anh Tài, thợ điện làm theo công trình: bình quân có phải mức phần đông người lao động nhận? Ba tuần Tết tiền thưởng đi đâu? "
      "Ba chi tiết, một lần trước (Tết Giáp Thìn 2024) và một phép thử 5 phút.\n\n"
      "Nguồn số liệu:\n"
      "• VnEconomy 2/12/2026; Tiền Phong 2/12/2026; Báo Văn hóa 2/12/2026; Báo Pháp luật Việt Nam 3/12/2026 (Thứ trưởng Bộ Nội vụ, họp báo Chính phủ thường kỳ tháng 11, số sơ bộ của 33 tỉnh, thành tính đến 1/12/2026): "
      "63.705 doanh nghiệp, khoảng 5,8 triệu lao động; Tết Nguyên đán 2027 có 4 triệu lao động có kế hoạch thưởng, bình quân 8,91 triệu đồng/người, tăng khoảng 4% so với năm trước theo cách so của Bộ (Báo Văn hóa, Tiền Phong: so với 8,53 triệu năm 2026; số chính thức Tết 2026 công bố 4/2/2026 là 8,69 triệu, hai số khác thời điểm tổng hợp nên video không tự so 8,91 với 8,69); "
      "DN 100% vốn Nhà nước 9,37 triệu (bằng 99% năm trước), dân doanh 8,09 triệu (+12%), FDI 9,36 triệu (+2%); cao nhất 1,843 tỷ đồng/người (DN FDI tại TP.HCM); "
      "lương bình quân năm 2026 khoảng 10,85 triệu đồng/tháng; thống kê sớm hơn mọi năm, nhiều doanh nghiệp chưa có kế hoạch thưởng; Tổng Liên đoàn Lao động hỗ trợ 2.000 vé tàu và 550 vé máy bay khứ hồi. Các bài không nêu mức thưởng thấp nhất cả nước và mức của người đứng giữa (trung vị)\n"
      "• Thương hiệu và Công luận 5/12/2026 (Báo cáo của Sở Nội vụ Đà Nẵng ngày 24/11/2026): Tết Nguyên đán 2027 ở Đà Nẵng cao nhất 1,593 tỷ đồng (tổng giám đốc một DN FDI khách sạn, nghỉ dưỡng), thấp nhất 100.000 đồng/người (dân doanh); bình quân khối FDI hơn 7,65 triệu\n"
      "• Lần trước – VnEconomy 29/12/2023 và Nhân Dân 9/2/2024 (Bộ LĐTBXH): Tết Giáp Thìn 2024 bình quân 6,85 triệu đồng/người, ngang Tết Quý Mão 2023; cao nhất 5,68 tỷ đồng (quản lý cấp cao DN FDI tại Long An)\n"
      "• Thời báo Tài chính Việt Nam 8/1/2025: Tết Ất Tỵ 2025 bình quân 7,72 triệu (+13%), cao nhất khoảng 1,9 tỷ đồng (DN FDI tại TP.HCM)\n"
      "• Thời báo Tài chính Việt Nam 4/2/2026 (Bộ Nội vụ): Tết Bính Ngọ 2026 bình quân 8,69 triệu đồng/người (+13%), hơn 4,2 triệu lao động\n"
      "• Em tự tính: 8,91 ÷ 10,85 ≈ 0,82 tháng lương (khoảng 8/10 tháng). Ví dụ giả định xưởng của Quyên: 45 công nhân × 6 triệu + 4 tổ trưởng × 10 triệu + giám đốc 110 triệu = 420 triệu ÷ 50 người = 8,4 triệu bình quân; bỏ dòng giám đốc: 310 ÷ 49 ≈ 6,3 triệu; 45/50 người (90%) dưới bình quân, người đứng giữa nhận 6 triệu. "
      "Sổ chi Tết năm ngoái (giả định): 3 + 3 + 2 + 4 = 12 triệu, thưởng cả nhà 8 triệu, tháng Giêng ứng lương 4 triệu. Kế hoạch mới (giả định): 6 + 3 = 9 triệu; 3 + 2 + 2,5 + 1,5 = 9 triệu. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Lương thưởng, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính khoản thưởng Tết nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-18', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 18/12 đã đủ thì chuyển 19/12 07:00 (đề dùng được tới trước Tết Đinh Mùi; nếu Bộ Nội vụ công bố số mới thì cập nhật số)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['thưởng Tết 2027', 'thưởng Tết Đinh Mùi', 'thưởng Tết bình quân', 'thưởng Tết cao nhất', 'Bộ Nội vụ thưởng Tết', 'thưởng Tết Đà Nẵng', 'chi tiêu Tết', 'thưởng Tết để làm gì', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['1,843 TỶ', 'CÒN ĐA SỐ?'], badge='THƯỞNG TẾT 2027 SƠ BỘ', bia_anh=HCM,
    bia_hook_b=['NGƯỜI Ở GIỮA', 'BAO NHIÊU?'], badge_b='BÌNH QUÂN HAY ĐA SỐ?',
    bia_hook_c=['1,6 TỶ', 'VÀ 100 NGHÌN'], badge_c='ĐÀ NẴNG · TẾT 2027',
    reel_hook='THƯỞNG TẾT CAO NHẤT 1,843 TỶ|NGƯỜI Ở GIỮA NHẬN BAO NHIÊU???',
    fb_post=("Thưởng Tết Nguyên đán 2027 (số sơ bộ Bộ Nội vụ, 2/12/2026): cao nhất 1,843 tỷ đồng/người, bình quân 8,91 triệu, khoảng 4 triệu lao động có kế hoạch thưởng.\n"
             "👉 Bộ chưa công bố mức thấp nhất cả nước và mức của người đứng giữa\n👉 Ở Đà Nẵng, cùng một cái Tết: cao nhất gần 1,6 tỷ, thấp nhất 100 nghìn đồng\n"
             "Thưởng Tết nhà anh chị có qua nổi 3 tuần Tết?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: THƯỞNG TẾT 2027 CAO NHẤT 1,843 TỶ, BÌNH QUÂN 8,91 TRIỆU (NV1 14/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
