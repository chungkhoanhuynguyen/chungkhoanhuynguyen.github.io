# -*- coding: utf-8 -*-
# NV1 4/12/2026 06:05 – VIDEO DÀI kênh chính "Online 31 tỷ USD, người bán lãi 7 đến 10 đồng/100: vì sao?"
# Lý do chọn: mùa mua sắm cuối năm/Tết trên sàn TMĐT; tin SGGP 3/12/2026 (Bộ Công Thương: Hà Nội + TPHCM chiếm khoảng 70% thị trường TMĐT).
#   Không trùng: trả góp 0% (CH0712TG), thuế đất (CH0412DN), thu ngân sách (CH0712NS). Không tên/logo sàn thật ở cảnh tiêu cực.
# Nguồn (đã mở trang gốc 4/12/2026, xem MT):
#   SGGP 3/12/2026 (Cục TMĐT, Bộ Công Thương): TMĐT bán lẻ 2025 = 31 tỷ USD (+25,5%); 2026 dự kiến khoảng 37 tỷ USD (+20-22%); chiếm 12% tổng mức bán lẻ HH & DT dịch vụ tiêu dùng;
#     khoảng 60% dân số mua sắm trực tuyến; Hà Nội + TPHCM khoảng 70% thị trường; mục tiêu 50% giá trị B2C từ địa phương ngoài HN, TPHCM (giai đoạn đến 2030);
#     đến hết 11/2026 hơn 118.000 sản phẩm vi phạm bị gỡ, hơn 31.270 gian hàng vi phạm bị ngăn chặn.
#   Tạp chí Đầu tư Tài chính, VCCI đăng lại 23/5/2026: theo nhiều chủ shop, tổng phí sàn của một cửa hàng có thể tăng từ 24,5% lên hơn 30,5% doanh thu đơn hàng (chưa tính quảng cáo,
#     tiếp thị liên kết, vận hành); tổng chi phí thực tế một số ngành hàng 40-45% doanh thu; nhiều đơn vị kinh doanh: biên lợi nhuận ròng còn khoảng 7-10%.
#   VnExpress 10/7/2026 ("Hàng hóa online đắt dần lên"): một người bán phụ kiện: quảng cáo chiếm 10-15% doanh thu.
#   Báo Đại biểu Nhân dân 24/11/2025: Nghị định 117/2025/NĐ-CP (hiệu lực 1/7/2025) – sàn có chức năng thanh toán khấu trừ, nộp thay; hàng hóa: GTGT 1% + TNCN 0,5% (cá nhân cư trú).
#   Tạp chí Kinh tế Tài chính (Thuế Hải quan) 26/11/2026, Cục Thuế: hộ kinh doanh doanh thu thực tế cả năm từ 1 tỷ đồng trở xuống không phải nộp GTGT, TNCN; thuế sàn đã khấu trừ coi là nộp thừa,
#     cuối năm lập Mẫu 01/TKN-CNKD để hoàn hoặc bù trừ, không lập hồ sơ hoàn riêng. Báo Pháp luật VN (Doanh nhân) 27/11/2026: ngưỡng 1 tỷ tính chung mọi kênh bán.
#   SGGP 22/11/2026 ("Cái giá đắt của thời trang siêu rẻ"): giá trên sàn 19.000-49.000 đồng/sản phẩm; áo dưới 100.000 đồng sau vài lần giặt có thể mất phom, sờn chỉ, phai màu;
#     nhiều sản phẩm chỉ có nhãn cỡ S, M, L; ví dụ áo giảm còn 150.000 mặc 3 lần = 50.000/lần (video nói 'áo giảm giá'), áo 600.000 mặc 60 lần = 10.000/lần.
#   Báo Lâm Đồng 23/1/2026 (Thuế cơ sở 15 TPHCM): xác nhận mức 1% + 0,5% hàng hóa theo khoản 2 Điều 5 NĐ 117/2025. Người Quan Sát 12/3/2025: từ 1/4/2025 phí cố định một sàn lớn +0,5-6%.
#   Lần trước – Tuổi Trẻ 25/7/2025 (Metric.vn): 6 tháng đầu 2025 doanh số TMĐT 202.300 tỷ đồng (+41,52%); số shop phát sinh đơn giảm hơn 80.000 so cùng kỳ; Metric gọi là giai đoạn "thanh lọc".
# Cách tính (em tự tính, python): 150.000 x 30,5% = 45.750 (phí giả định); x 1,5% = 2.250 (thuế sàn trừ); về ví 150.000 - 45.750 - 2.250 = 102.000;
#   102.000 - 72.000 (nhập) - 15.000 (quảng cáo 10%) - 3.000 (túi, tem, hàng hoàn) = 12.000 = 8% doanh thu;
#   giá 120.000: 120.000 x 68% = 81.600 - 72.000 - 12.000 - 3.000 = -5.400 (lỗ khoảng 5 nghìn); 60 triệu/tháng x 12 = 720 triệu/năm; x 1,5% = 10,8 triệu; 100% - 70% = 30%.
# Ngọc, Tùng, Vy, chú Ba, chị Duyên là nhân vật hư cấu; mọi số của shop chị Ngọc là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH").
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261204_0605'
KEY = 'CH0912SA'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('BÁN ÁO 150 NGHÌN', 'VỀ VÍ 102 NGHÌN'), cols=CR, noti=dict(gio='21:40', ngay='Chủ nhật 29/11', items=[
        ('Ví người bán', 'Đối soát tuần 23/11 - 29/11 (ví dụ)', 'Áo khoác nữ 150.000đ · Tiền về ví 102.000đ', R_),
        ('Zalo', 'Vy (em họ)', 'Chị ơi, áo kiểu này trên mạng có 49 nghìn thôi', V_)]),
      say=("Một chiếc áo khoác bán được một trăm năm mươi nghìn đồng, nhưng tiền về ví người bán chỉ còn hơn một trăm nghìn. "
           "Cùng tối ấy, cô em họ nhắn: chị ơi, áo kiểu này trên mạng có bốn mươi chín nghìn thôi.")),
 dict(k='bignum', short=True, anh=HCM, cap=('THỊ TRƯỜNG 31 TỶ ĐÔ', 'NGƯỜI BÁN CÒN MẤY ĐỒNG?'), cols=CC,
      value=31, fmt='{:,.0f}', unit=' TỶ USD', top='THƯƠNG MẠI ĐIỆN TỬ BÁN LẺ VIỆT NAM NĂM 2025',
      sub='Tăng 25,5% · Bộ Công Thương, theo SGGP 3/12/2026', col=G_,
      say=("Thương mại điện tử bán lẻ của Việt Nam năm ngoái đạt ba mươi mốt tỷ đô la Mỹ. Thị trường lớn như vậy, "
           "sao người bán nhỏ càng bán càng mỏng? Và người mua áo bốn mươi chín nghìn có thật được lợi? "
           "Cuối phim có phép thử năm phút để tự soi.")),
 D3('pk', ('trang', 'dienthoai', 'worried'), ('hung', 'noi', 'smile'), 'TỐI CHỦ NHẬT · NHÀ CHỊ NGỌC', ('ĐƠN NHIỀU HƠN', 'MÀ TIỀN VẪN MỎNG'),
    ("Em, Huy Nguyễn, kể chuyện chị Ngọc. Nhân vật hư cấu, số liệu thật. Chị Ngọc bốn mươi mốt tuổi, bán quần áo nữ trên sàn thương mại điện tử từ một căn nhà nhỏ ở Vĩnh Long. "
     "Chồng chị, anh Tùng, lo đóng gói. Cuối năm đơn về nhiều hơn, "
     "nhưng tối Chủ nhật nào chị cũng ngồi lâu trước bảng đối soát, tức bảng sàn gửi, ghi đơn đã bán và số tiền thật sự chuyển về.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng "phí" trên đối soát', V_), ('2. Dòng "thuế sàn đã trừ"', V_), ('3. Chiếc áo 49 nghìn của Vy', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, dòng phí trên bảng đối soát. "
           "Hai, dòng thuế sàn đã trừ. Ba, chiếc áo bốn mươi chín nghìn mà cô em họ khoe.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Thị trường lớn cỡ nào?', cap=('NĂM NAY DỰ KIẾN', 'KHOẢNG 37 TỶ ĐÔ'), cols=CC, moc=True, giay=dict(
        tieu_de='THƯƠNG MẠI ĐIỆN TỬ BÁN LẺ VIỆT NAM', so='Cục TMĐT, Bộ Công Thương · theo SGGP 3/12/2026', dau='TIN THẬT', dieu=[
        ('Năm 2025', '31 TỶ USD, TĂNG 25,5%'), ('Năm 2026 dự kiến', 'KHOẢNG 37 TỶ USD'), ('Tỷ trọng trong bán lẻ, dịch vụ', '12%'), ('Người mua sắm trực tuyến', 'KHOẢNG 60% DÂN SỐ')]),
      say=("Theo Cục Thương mại điện tử, Bộ Công Thương, năm nay quy mô dự kiến khoảng ba mươi bảy tỷ đô la. "
           "Cứ một trăm đồng người Việt chi cho mua hàng và dịch vụ tiêu dùng, khoảng mười hai đồng đã đi qua mạng.")),
 dict(k='noti', cap=('HÀ NỘI VÀ TP.HCM', 'CHIẾM KHOẢNG 70% THỊ TRƯỜNG'), cols=CC, moc=True, noti=dict(gio='10:55', ngay='Thứ Năm 3/12', items=[
        ('Tin tức', 'Tóm tắt theo SGGP · 3/12/2026', 'Hà Nội và TPHCM chiếm khoảng 70% thị trường thương mại điện tử', V_),
        ('Tin tức', 'Tóm tắt theo SGGP · 3/12/2026', 'Mục tiêu: 50% giá trị bán lẻ online đến từ địa phương khác', G_)]),
      say=("Theo Bộ Công Thương, Hà Nội và Thành phố Hồ Chí Minh chiếm khoảng bảy mươi phần trăm thị trường. "
           "Thị trường ấy dồn phần lớn về hai thành phố lớn, nên trong kế hoạch đến năm hai nghìn không trăm ba mươi, Bộ đặt mục tiêu kéo một nửa giá trị về các địa phương khác.")),
 dict(k='chat', short=True, cap=('"SAO CHỊ BÁN TỚI', '150 NGHÌN VẬY?"'), cols=CC, moc=True, chat=dict(ten='Vy (em họ)', tv='Đang hoạt động', gio='21:52', mau=V_, msgs=[
        ('Vy (em họ)', 'Chị ơi, áo khoác giống của chị trên sàn có 49 nghìn'),
        ('Vy (em họ)', 'Sao chị bán tới 150 nghìn vậy?'),
        ('me', 'Để chị xem lại đã em')]),
      say=("Vy, cô em họ hai mươi bốn tuổi làm văn phòng ở Thành phố Hồ Chí Minh, gửi ảnh chiếc áo khoác bốn mươi chín nghìn, hỏi: "
           "sao chị bán tới một trăm năm mươi nghìn? Vy cũng là nhân vật hư cấu.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'dienthoai', 'worried'), 'TỐI CHỦ NHẬT · PHÒNG KHÁCH', ('"HAY MÌNH GIẢM GIÁ', 'CHO BẰNG NGƯỜI TA?"'),
    ("Anh Tùng hỏi vợ: hay giảm giá cho bằng người ta? Chị Ngọc lắc đầu. "
     "Chị nhìn tổng tiền về ví mỗi tuần, nhưng chưa từng tách một trăm đồng doanh thu ra từng phần."), nguoc=True),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – 100 đồng doanh thu đi đâu?', cap=('BÁN 150 NGHÌN', 'VỀ VÍ 102 NGHÌN'), cols=CR, moc=True, giay=dict(
        tieu_de='ĐỐI SOÁT 1 CHIẾC ÁO (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định theo mức phí báo chí nêu', dau='VÍ DỤ', dieu=[
        ('Giá bán', '150.000 ĐỒNG'), ('Phí sàn (giả định 30,5%)', '45.750 ĐỒNG'), ('Thuế sàn trừ thay (1,5%)', '2.250 ĐỒNG'), ('Tiền về ví', '102.000 ĐỒNG')]),
      say=("Em dựng thử bảng đối soát chiếc áo ấy: bán một trăm năm mươi nghìn, về ví hơn một trăm nghìn. "
           "Phần chênh là phí sàn và thuế sàn trừ thay.")),
 dict(k='noti', cap=('PHÍ SÀN CÓ SHOP', 'LÊN HƠN 30% DOANH THU'), cols=CR, moc=True, noti=dict(gio='07:30', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Tóm tắt theo Đầu tư Tài chính · 23/5/2026', 'Theo nhiều chủ shop: phí sàn của một cửa hàng có thể từ 24,5% lên hơn 30,5% doanh thu', R_),
        ('Tin tức', 'Tóm tắt theo VnExpress · 10/7/2026', 'Một số ngành hàng: phí nền tảng, quảng cáo, khuyến mại tới 45% giá bán', V_)]),
      say=("Phí sàn là tiền sàn thu trên mỗi đơn: hoa hồng, phí thanh toán, phí các gói dịch vụ như mã giảm giá. Năm nay, các sàn lớn lần lượt điều chỉnh phí. "
           "Theo nhiều chủ shop, phí sàn của một cửa hàng có thể lên hơn ba mươi phần trăm doanh thu, chưa tính quảng cáo.")),
 dict(k='giay', cap=('TỪ TIỀN VỀ VÍ', 'CÒN PHẢI TRẢ NHIỀU KHOẢN'), cols=CR, moc=True, giay=dict(
        tieu_de='SAU KHI TIỀN VỀ VÍ (VÍ DỤ GIẢ ĐỊNH)', so='Em tự tính · 1 chiếc áo giá 150.000 đồng', dau='VÍ DỤ', dieu=[
        ('Tiền nhập áo', '72.000 ĐỒNG'), ('Quảng cáo (10%)', '15.000 ĐỒNG'), ('Túi, tem, hàng bị hoàn', '3.000 ĐỒNG'), ('Còn lại', '12.000 ĐỒNG = 8%')]),
      say=("Từ khoản tiền về ví, chị còn trả tiền nhập áo bảy mươi hai nghìn và tiền quảng cáo mười lăm nghìn. "
           "Rồi thêm túi, tem và những đơn bị khách trả lại.")),
 dict(k='bignum', short=True, anh=HN, cap=('TRÊN 100 ĐỒNG DOANH THU', 'CHỊ NGỌC GIỮ 8 ĐỒNG'), cols=CR,
      value=8, fmt='{:,.0f}', unit=' ĐỒNG', top='CÒN LẠI TRÊN 100 ĐỒNG DOANH THU · VÍ DỤ GIẢ ĐỊNH',
      sub='12.000 đồng trên chiếc áo 150.000 đồng · em tự tính', col=R_,
      say=("Cuối cùng còn lại mười hai nghìn đồng. Tính trên một trăm đồng doanh thu, chị Ngọc giữ được tám đồng.")),
 dict(k='noti', cap=('LÃI RÒNG CÒN KHOẢNG', '7 ĐẾN 10%'), cols=CC, moc=True, noti=dict(gio='08:10', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Tóm tắt theo Đầu tư Tài chính · 23/5/2026', 'Nhiều đơn vị kinh doanh: biên lợi nhuận ròng chỉ còn khoảng 7-10%', V_),
        ('Tin tức', 'Tóm tắt theo VnExpress · 10/7/2026', 'Một người bán: quảng cáo chiếm 10-15% doanh thu', R_)]),
      say=("Tám đồng là giả định, nhưng không xa thực tế. Nhiều đơn vị kinh doanh nói với báo rằng biên lợi nhuận ròng, tức phần lãi thật sau mọi chi phí, "
           "chỉ còn khoảng bảy phần trăm đến mười phần trăm. Điều này nghĩa là gì với túi tiền anh chị? "
           "Một chiếc áo một trăm năm mươi nghìn, người bán giữ lại chừng một ly cà phê.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('trang', 'noi', 'worried'), 'SÁNG THỨ BA · QUÁN NƯỚC CẠNH CHỢ', ('SẠP CHỢ TRẢ THEO THÁNG', 'SÀN THU THEO TỪNG ĐƠN'),
    ("Sáng thứ Ba, chị Ngọc ngồi quán nước cạnh chợ với chú Ba bán vải. Chú Ba bảo: ở chợ, chú trả tiền sạp theo tháng, bán nhiều bán ít cũng vậy. "
     "Còn trên sàn, phí đi theo từng đơn. Chú chỉ vào dòng thuế trên điện thoại, hỏi ai bắt trừ khoản này. Chị Ngọc cũng không rõ.")),
 # ---- Chương 3
 dict(k='noti', ch='Chương 3 – Cú lật: rẻ cho ai?', cap=('HƠN 118 NGHÌN SẢN PHẨM', 'VI PHẠM BỊ GỠ'), cols=CR, moc=True, noti=dict(gio='11:20', ngay='Thứ Năm 3/12', items=[
        ('Tin tức', 'Tóm tắt theo SGGP · 3/12/2026', 'Đến hết tháng 11/2026: hơn 118.000 sản phẩm vi phạm bị gỡ', R_),
        ('Tin tức', 'Tóm tắt theo SGGP · 3/12/2026', 'Hơn 31.270 gian hàng vi phạm bị ngăn chặn', R_)]),
      say=("Cú lật nằm ở phía người mua. Ai cũng nghĩ người mua luôn được lợi. Nhưng mua online cũng có rủi ro. Theo Bộ Công Thương, "
           "đến hết tháng mười một năm nay, hơn một trăm mười tám nghìn sản phẩm vi phạm đã bị gỡ. "
           "Hơn ba mươi mốt nghìn gian hàng vi phạm bị ngăn chặn.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'worried'), 'TỐI THỨ NĂM · PHÒNG KHÁCH', ('RẺ THẾ', 'AI CHỊU THIỆT?'),
    ("Anh Tùng đọc tin, quay sang hỏi vợ: rẻ vậy thì ai chịu thiệt? "
     "Chị Ngọc im lặng, mở lại tấm ảnh chiếc áo bốn mươi chín nghìn mà Vy gửi hôm Chủ nhật.")),
 dict(k='giay', cap=('SÀN TRỪ THUẾ THAY', '1,5% MỖI ĐƠN HÀNG HÓA'), cols=CC, moc=True, giay=dict(
        tieu_de='NGHỊ ĐỊNH 117/2025/NĐ-CP · HIỆU LỰC 1/7/2025', so='Báo Đại biểu Nhân dân 24/11/2025 · Báo Lâm Đồng 23/1/2026', dau='TIN THẬT', dieu=[
        ('Ai khấu trừ?', 'SÀN CÓ CHỨC NĂNG THANH TOÁN'), ('Thuế giá trị gia tăng', '1% DOANH THU'), ('Thuế thu nhập cá nhân', '0,5% DOANH THU'), ('Cộng, với hàng hóa', '1,5% MỖI ĐƠN')]),
      say=("Còn dòng thuế chú Ba hỏi thì có văn bản. Sàn có chức năng thanh toán sẽ khấu trừ, tức là trừ sẵn rồi nộp thay người bán. "
           "Theo Nghị định một trăm mười bảy, mức trừ với hàng hóa là một phẩy năm phần trăm trên doanh thu mỗi đơn. "
           "Đó là hai loại thuế hộ kinh doanh đóng tính trên doanh thu: thuế giá trị gia tăng và thuế thu nhập cá nhân.")),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Lần trước: nửa đầu năm 2025', cap=('"NĂM NGOÁI NHÓM MÌNH', 'NGHỈ MẤY NGƯỜI RỒI"'), cols=CC, moc=True, call=dict(ten='Chị Duyên (cùng nhóm bán)', phu='Đang gọi', mau=V_, loi=[
        'Năm ngoái nhóm mình nghỉ mấy người', 'Sàn đông khách mà shop nhỏ đuối', 'Ai không tính kỹ là khó trụ']),
      say=("Tối đó chị Duyên, người cùng nhóm bán hàng, gọi sang. Chị nhắc năm ngoái nhóm có mấy người nghỉ hẳn. "
           "Chị Duyên cũng là nhân vật hư cấu.")),
 dict(k='giay', short=True, cap=('DOANH SỐ TĂNG HƠN 40%', 'SHOP CÓ ĐƠN GIẢM HƠN 80 NGHÌN'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC: 6 THÁNG ĐẦU NĂM 2025', so='Metric.vn, theo Tuổi Trẻ 25/7/2025', dau='LẦN TRƯỚC', dieu=[
        ('Doanh số trên các sàn lớn', '202.300 TỶ ĐỒNG'), ('So với cùng kỳ 2024', 'TĂNG 41,52%'), ('Số shop phát sinh đơn hàng', 'GIẢM HƠN 80.000'), ('Đơn vị số liệu gọi đây là', 'GIAI ĐOẠN THANH LỌC')]),
      say=("Theo Metric, đơn vị đo dữ liệu bán hàng trực tuyến, nửa đầu năm hai nghìn không trăm hai mươi lăm, doanh số trên các sàn lớn tăng hơn bốn mươi phần trăm. "
           "Cùng lúc đó, số shop có đơn hàng giảm hơn tám mươi nghìn so với cùng kỳ. "
           "Đơn vị này gọi đó là giai đoạn thanh lọc.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: tổng doanh số vẫn tăng', V_), ('Giống: các sàn lớn tăng phí', V_), ('Khác: nay sàn trừ thuế mỗi đơn', G_), ('Khác: tăng trưởng đang chậm lại', G_)],
      say=("So với lần trước, hai điểm giống: doanh số vẫn tăng nhanh, và các sàn lớn đều tăng phí với người bán. Năm ngoái, từ ngày một tháng tư, phí cố định ở một sàn lớn tăng thêm tới sáu phần trăm tùy ngành hàng; năm nay, người bán lại kêu phí tăng. "
           "Hai điểm khác: nửa đầu năm ngoái, sàn chưa trừ thuế thay, việc này bắt đầu từ tháng bảy năm ấy. "
           "Và tăng trưởng đang chậm lại: cả năm ngoái tăng hai mươi lăm phẩy năm phần trăm, năm nay dự kiến chỉ còn khoảng hai mươi phần trăm.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHIỀU THỨ SÁU · VĂN PHÒNG', ('"HAY CHỊ GIẢM GIÁ', 'XUỐNG 120 NGHÌN?"'),
    ("Chiều thứ Sáu, chị Ngọc lên Thành phố Hồ Chí Minh lấy hàng, ghé văn phòng em, hỏi có nên giảm xuống một trăm hai mươi nghìn cho dễ bán. "
     "Em bảo chị khoan giảm, cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG PHÍ', ('CHI TIẾT 1: DÒNG PHÍ', 'GIẢM 30 NGHÌN LÀ LỖ'),
    ("Chi tiết một, dòng phí trên bảng đối soát. Phí sàn đi theo từng đơn, có shop lên hơn ba mươi đồng trên một trăm. "
     "Với các giả định cũ, nếu chị bán một trăm hai mươi nghìn, em tính ra mỗi chiếc lỗ khoảng năm nghìn đồng. Giảm giá lúc này là bán càng nhiều càng lỗ."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 2 · DÒNG THUẾ', ('CHI TIẾT 2: DÒNG THUẾ', 'CẢ NĂM TỪ 1 TỶ TRỞ XUỐNG'),
    ("Chi tiết hai, dòng thuế sàn đã trừ. Hộ kinh doanh là người buôn bán nhỏ tự đứng tên, không lập công ty, như chị Ngọc. "
     "Theo Cục Thuế, hộ kinh doanh có doanh thu thực tế cả năm từ một tỷ đồng trở xuống thì không phải nộp hai loại thuế này. "
     "Vì vậy số sàn đã trừ được coi là nộp thừa, tức đóng nhiều hơn mức phải đóng. Ngưỡng ấy tính chung mọi kênh bán, không tính riêng từng sàn. "
     "Cuối năm, chị làm tờ khai thuế năm, rồi chọn xin hoàn tiền hoặc bù trừ, tức lấy khoản thừa trừ vào thuế khác.")),
 dict(k='giay', cap=('THUẾ SÀN ĐÃ TRỪ CẢ NĂM', 'GẦN 11 TRIỆU ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='THUẾ SÀN TRỪ CỦA CHỊ NGỌC (VÍ DỤ GIẢ ĐỊNH)', so='Em tự tính · ngưỡng 1 tỷ theo Cục Thuế, TC Kinh tế Tài chính 26/11/2026', dau='VÍ DỤ', dieu=[
        ('Doanh thu mỗi tháng (giả định)', '60 TRIỆU'), ('Doanh thu cả năm', '720 TRIỆU'), ('Sàn đã trừ 1,5%', '10,8 TRIỆU'), ('Tờ khai thuế năm', 'MẪU 01/TKN-CNKD')]),
      say=("Em giả định chị Ngọc bán khoảng sáu mươi triệu mỗi tháng, cả năm chưa tới một tỷ. "
           "Số sàn đã trừ cả năm gần mười một triệu đồng. "
           "Số tiền ấy không tự quay về túi, chị phải kê khai mới có.")),
 dict(k='chat', short=True, cap=('"GIẶT 2 LẦN', 'LÀ BAI CỔ CHỊ ƠI"'), cols=CR, moc=True, chat=dict(ten='Vy (em họ)', tv='Đang hoạt động', gio='20:15', mau=R_, msgs=[
        ('Vy (em họ)', 'Chị ơi áo 49 nghìn về rồi'),
        ('Vy (em họ)', 'Giặt 2 lần là bai cổ, nhãn chỉ ghi size M'),
        ('Vy (em họ)', 'Thôi Tết này em lấy áo của chị')]),
      say=("Chi tiết ba, chiếc áo bốn mươi chín nghìn. Đúng lúc ấy, Vy nhắn cho chị Ngọc: áo về rồi, giặt hai lần là bai cổ, nhãn chỉ ghi mỗi cỡ áo. "
           "Tết này Vy lấy áo của chị.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('trang', 'noi', 'relief'), 'CHI TIẾT 3 · CHIẾC ÁO 49 NGHÌN', ('CHI TIẾT 3: TÍNH GIÁ', 'MỖI LẦN MẶC'),
    ("Báo Sài Gòn Giải Phóng dẫn lời chuyên gia: áo dưới một trăm nghìn, sau vài lần giặt có thể mất phom, sờn chỉ, phai màu. "
     "Họ gợi ý một cách tính đơn giản: lấy giá áo chia cho số lần mặc được, gọi là giá mỗi lần mặc. "
     "Áo rẻ mà mặc vài lần đã bỏ thì chưa chắc rẻ."), nguoc=True),
 dict(k='giay', cap=('GIÁ MỖI LẦN MẶC', 'MỚI LÀ GIÁ THẬT'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ MỖI LẦN MẶC · VÍ DỤ CỦA CHUYÊN GIA', so='Theo SGGP 22/11/2026', dau='TIN THẬT', dieu=[
        ('Áo giảm giá, mặc 3 lần', '50.000 ĐỒNG MỖI LẦN'), ('Áo 600.000 đồng, mặc 60 lần', '10.000 ĐỒNG MỖI LẦN'), ('Áo dưới 100.000 đồng', 'DỄ MẤT PHOM SAU VÀI LẦN GIẶT')]),
      say=("Ví dụ trong bài: một chiếc áo giảm giá chỉ mặc ba lần thì tốn năm mươi nghìn mỗi lần mặc. "
           "Một chiếc áo sáu trăm nghìn mặc được sáu mươi lần thì mỗi lần chỉ tốn mười nghìn.")),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'NHÌN 100 ĐỒNG, ĐỪNG NHÌN GIÁ'), cols=CC, moc=True,
      items=[('Phí đi theo từng đơn', V_), ('Cả năm dưới 1 tỷ: kê khai', V_), ('Người mua: giá mỗi lần mặc', V_)],
      say=("Ghép lại, người bán nên hỏi một trăm đồng bán được còn lại mấy đồng. "
           "Còn người mua nên hỏi món đồ mặc được mấy lần.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho chị Ngọc', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO CHỊ NGỌC'), cols=CC, moc=True,
      cards=[('BƯỚC 1', 'Tính lại 100 đồng', 'Phí, thuế, nhập, quảng cáo'), ('CUỐI NĂM', 'Tờ khai năm 01/TKN-CNKD', 'Nếu cả năm từ 1 tỷ trở xuống'), ('KHÁCH QUEN', 'Thêm kênh bán riêng', 'Tự lo giao hàng, tự khai thuế')],
      say=("Chị Ngọc có ba con đường. Một, tính lại từng món trên một trăm đồng doanh thu, món nào lỗ thì thôi giảm giá sâu. "
           "Hai, giữ đối soát cả năm để làm tờ khai thuế năm. "
           "Ba, bán thêm cho khách quen qua kênh riêng, không mất phí sàn, nhưng tự lo giao hàng và tự khai thuế.")),
 D3('pk', ('trang', 'dienthoai', 'smile'), ('hung', 'noi', 'smile'), 'CHỦ NHẬT 6/12 · NHÀ CHỊ NGỌC', ('GIỮ GIÁ 150 NGHÌN', 'BIẾT RÕ TỪNG ĐỒNG'),
    ("Hai hôm sau, chị Ngọc giữ giá một trăm năm mươi nghìn, bỏ bớt mấy mẫu lỗ, và dán bảng đối soát cả năm vào một tập hồ sơ riêng. "
     "Đơn không tăng vọt, nhưng lần đầu tiên chị biết rõ mỗi chiếc áo để lại cho nhà mình bao nhiêu.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'PHÍ VÀ THUẾ ĂN MẤY ĐỒNG?'), cols=CC, moc=True,
      items=[('A. Dưới 20 đồng trên 100', G_), ('B. Từ 20 đến 30 đồng', V_), ('C. Trên 30 đồng, chưa quảng cáo', R_)],
      say=("Phép thử cho nhà nào đang bán hàng trên sàn. Lấy bảng đối soát một tuần, cộng phí và thuế sàn đã trừ, rồi chia cho doanh thu. "
           "A, dưới hai mươi đồng trên mỗi một trăm đồng. B, từ hai mươi đến ba mươi đồng. "
           "C, trên ba mươi đồng, chưa tính quảng cáo. Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC MÙA TẾT'), cols=CC, moc=True,
      items=[('Thông báo đổi phí của sàn', V_), ('Hướng dẫn kê khai cuối năm', V_), ('Số liệu TMĐT cả năm 2026', V_)],
      say=("Ba điều nên theo dõi. Một, thông báo điều chỉnh phí của sàn anh chị đang bán. "
           "Hai, hướng dẫn kê khai cuối năm của cơ quan thuế. "
           "Ba, số liệu cả năm của Bộ Công Thương, xem có đạt khoảng ba mươi bảy tỷ đô la như dự kiến.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('trang', 'noi', 'smile'), 'SÁNG THỨ HAI 7/12 · QUÁN NƯỚC', ('BÁN ÍT LỜI ÍT', 'NHƯNG BIẾT RÕ TỪNG ĐỒNG'),
    ("Sáng thứ Hai, chú Ba hỏi: sao không giảm giá cho bằng người ta? Chị Ngọc cười, rót trà cho chú: "
     "con bán lời ít, nhưng giờ con biết rõ mỗi trăm đồng đi đâu, còn tiền thuế sàn trừ thì cuối năm con kê khai, chú ạ."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('TIỀN TÚI, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Tin vĩ mô chạm túi tiền', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin vĩ mô chạm túi tiền em cập nhật mỗi ngày trên web chứng khoán Huy Nguyễn chấm com. Muốn tính lại cho shop nhà mình, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'PHÍ VÀ THUẾ ĂN MẤY ĐỒNG?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: trên mỗi một trăm đồng doanh thu, phí và thuế sàn đang ăn của shop nhà anh chị mấy đồng? A, dưới hai mươi. B, từ hai mươi đến ba mươi. Hay C, trên ba mươi đồng? "
           "Nhà nào chỉ đi mua, kể em nghe món đồ rẻ nhất gần đây mặc được mấy lần nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Online 31 Tỷ USD, Người Bán Lãi 7 Đến 10 Đồng/100: Vì Sao?'
MT = ("Mùa mua sắm cuối năm: thương mại điện tử bán lẻ Việt Nam năm 2025 đạt 31 tỷ USD, nhưng nhiều người bán nói lãi ròng chỉ còn khoảng 7-10%. Chị Ngọc bán quần áo online ở Vĩnh Long: áo 150 nghìn, tiền về ví hơn 100 nghìn; cô em họ hỏi sao không bán 49 nghìn như trên mạng. "
      "100 đồng doanh thu đi đâu? Rẻ có thật là lợi cho người mua? Ba chi tiết, một lần trước (nửa đầu 2025) và một phép thử 5 phút. "
      "Ngọc, Tùng, Vy, chú Ba, chị Duyên là nhân vật hư cấu; số liệu là thật; mọi số của shop chị Ngọc là ví dụ giả định.\n\n"
      "Nguồn số liệu:\n"
      "• SGGP 3/12/2026 (Cục Thương mại điện tử, Bộ Công Thương): TMĐT bán lẻ 2025 đạt 31 tỷ USD, tăng 25,5%; 2026 dự kiến khoảng 37 tỷ USD, tăng 20-22%; chiếm 12% tổng mức bán lẻ hàng hóa và doanh thu dịch vụ tiêu dùng; khoảng 60% dân số mua sắm trực tuyến; Hà Nội và TPHCM chiếm khoảng 70% thị trường; mục tiêu 50% giá trị TMĐT B2C từ địa phương ngoài Hà Nội, TPHCM; đến hết 11/2026 hơn 118.000 sản phẩm vi phạm bị gỡ, hơn 31.270 gian hàng vi phạm bị ngăn chặn\n"
      "• Tạp chí Đầu tư Tài chính (VCCI đăng lại 23/5/2026): theo nhiều chủ shop, tổng phí sàn của một cửa hàng có thể tăng từ 24,5% lên hơn 30,5% doanh thu đơn hàng, chưa tính quảng cáo, tiếp thị liên kết, vận hành; một số ngành hàng tổng chi phí thực tế 40-45% doanh thu; nhiều đơn vị kinh doanh cho biết biên lợi nhuận ròng còn khoảng 7-10%\n"
      "• VnExpress 10/7/2026 (\"Hàng hóa online đắt dần lên\"): tổng chi phí nền tảng, quảng cáo, khuyến mại ở một số ngành hàng tới 45% giá bán; một người bán cho biết quảng cáo chiếm 10-15% doanh thu\n"
      "• Báo Đại biểu Nhân dân 24/11/2025: Nghị định 117/2025/NĐ-CP (hiệu lực 1/7/2025) – sàn có chức năng thanh toán khấu trừ, nộp thay; hàng hóa: thuế GTGT 1%, thuế TNCN 0,5% (cá nhân cư trú). Báo Lâm Đồng 23/1/2026 (Thuế cơ sở 15 TPHCM) nhắc lại mức này theo khoản 2 Điều 5 Nghị định 117/2025 – video nói \"theo Nghị định 117\"\n"
      "• Người Quan Sát 12/3/2025: từ 1/4/2025 một sàn lớn tăng phí cố định thêm 0,5-6% tùy ngành hàng với người bán (giống: các sàn lớn tăng phí)\n"
      "• Tạp chí Kinh tế Tài chính 26/11/2026 (Cục Thuế): hộ kinh doanh có doanh thu thực tế cả năm từ 1 tỷ đồng trở xuống không phải nộp thuế GTGT, TNCN; thuế sàn đã khấu trừ được coi là nộp thừa, cuối năm lập Mẫu 01/TKN-CNKD để hoàn hoặc bù trừ. Báo Pháp luật Việt Nam 27/11/2026: ngưỡng 1 tỷ đồng tính chung mọi kênh bán hàng\n"
      "• SGGP 22/11/2026 (\"Cái giá đắt của thời trang siêu rẻ\"): áo dưới 100.000 đồng sau vài lần giặt có thể mất phom, sờn chỉ, phai màu; ví dụ áo giảm còn 150.000 đồng mặc 3 lần = 50.000 đồng/lần (video chỉ nói \"áo giảm giá\"), áo 600.000 đồng mặc 60 lần = 10.000 đồng/lần\n"
      "• Lần trước – Tuổi Trẻ 25/7/2025 (Metric.vn): 6 tháng đầu 2025 doanh số TMĐT 202.300 tỷ đồng, tăng 41,52%; số shop phát sinh đơn hàng giảm hơn 80.000 so với cùng kỳ; Metric gọi đây là giai đoạn thanh lọc\n"
      "• Em tự tính (ví dụ giả định shop chị Ngọc): áo 150.000 đồng, phí sàn giả định 30,5% = 45.750 đồng, thuế sàn trừ 1,5% = 2.250 đồng, về ví 102.000 đồng; trừ nhập 72.000, quảng cáo 15.000 (10%), túi tem hàng hoàn 3.000 còn 12.000 đồng = 8 đồng trên 100 đồng doanh thu; "
      "bán 120.000 đồng: 120.000 x 68% - 72.000 - 12.000 - 3.000 = lỗ khoảng 5.400 đồng; doanh thu giả định 60 triệu/tháng = 720 triệu/năm, thuế sàn trừ 1,5% = 10,8 triệu; 100% - 70% = 30%. Mốc A/B/C (20, 30 đồng trên 100) là mốc tự đặt để soi.\n\n"
      "Tin vĩ mô chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính lại 100 đồng doanh thu của shop nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-09', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 9/12 đã đủ thì chuyển 10/12 10:00 hoặc kho dự phòng (đề dùng được trong mùa mua sắm cuối năm, tới trước Tết Đinh Mùi 2/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['thương mại điện tử', 'phí sàn thương mại điện tử', 'bán hàng online', 'thuế bán hàng online', 'Nghị định 117/2025', 'hoàn thuế hộ kinh doanh', 'ngưỡng 1 tỷ', 'mua sắm cuối năm', 'hàng kém chất lượng', 'chứng khoán Huy Nguyễn'],
    bia_hook=['PHÍ TỚI 30%', 'LÃI 7 ĐẾN 10%'], badge='MÙA SALE CUỐI NĂM', bia_anh=HCM,
    bia_hook_b=['ÁO 49 NGHÌN', 'RẺ CHO AI?'], badge_b='NGƯỜI MUA BỊ GÌ?',
    bia_hook_c=['THUẾ SÀN TRỪ', 'ĐÒI LẠI ĐƯỢC?'], badge_c='DƯỚI 1 TỶ MỖI NĂM',
    reel_hook='BÁN ÁO 150 NGHÌN|VỀ VÍ HƠN 100 NGHÌN???',
    fb_post=("Thương mại điện tử bán lẻ Việt Nam năm 2025 đạt 31 tỷ USD (Bộ Công Thương), nhưng nhiều đơn vị kinh doanh nói lãi ròng chỉ còn khoảng 7-10%.\n"
             "👉 Theo nhiều chủ shop, phí sàn của một cửa hàng có thể lên hơn 30,5% doanh thu, chưa tính quảng cáo\n👉 Sàn trừ thuế 1,5% mỗi đơn hàng hóa; hộ có doanh thu cả năm từ 1 tỷ trở xuống được hoàn hoặc bù trừ (Cục Thuế)\n"
             "Trên 100 đồng doanh thu, shop nhà anh chị còn lại mấy đồng?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: BÁN ONLINE 31 TỶ USD, NGƯỜI BÁN LÃI 7 ĐẾN 10 ĐỒNG/100 (NV1 4/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
