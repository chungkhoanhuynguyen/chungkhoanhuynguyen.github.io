# -*- coding: utf-8 -*-
# NV1 20/12/2026 – VIDEO DÀI kênh chính "Giá Cà Phê Từ 87.000 Về 70.800: 10 Tấn Hụt Bao Nhiêu?" (KEY CH2112CF, lô 20261220_0101, đăng thứ Hai 21/12/2026 07:00)
# KIỂM NĂM (đề yêu cầu): bài "Mất mốc 90.000 đồng/kg, thấp nhất 21 tháng" (Báo Lâm Đồng, Tạp chí Công Thương) đăng 19/12/2025, KHÔNG phải 2026
#   (giá 19/12/2025 Đắk Lắk 89.300). Giá 12/2026 đã quanh 70.800 => đổi trục sang số kỳ hiện tại (vụ 2026-2027), KHÔNG dùng "mất mốc 90.000" làm tiêu đề.
# Nguồn (đã mở trang gốc 20/12/2026):
#  - Báo Lào Cai 18/12/2026 05:34: nhân xô Đắk Lắk 70.800 (+800), Gia Lai 70.800, Lâm Đồng 70.200, Đắk Nông cũ (Lâm Đồng mới) 71.000, bình quân 70.900 đ/kg.
#  - Báo Văn hóa 3/11/2026 05:20: bảng tham chiếu 01.11: Đắk Lắk 87.000 (02.11: 86.000); "hàng vụ mới ra nhiều" mà người mua chưa tăng gom.
#  - Báo Lâm Đồng 11/12/2026: cách tính "bán 10 tấn hụt 31 triệu" so với đầu tháng, ghi rõ không phải lỗ thật của nông dân (cùng cách so).
#  - CafeF 28/11/2026 (theo Tiền Phong): công hái khoảng 400.000 đ/người/ngày, cao hơn năm ngoái; phân bón, xăng dầu, nhân công tăng;
#    DN xuất khẩu ở Đắk Lắk (Simexco): khoảng 69.000-70.000 đ/kg nông dân vẫn duy trì sản xuất và có lãi; xuống khoảng 60.000 thì khó hơn.
#  - Thương hiệu & Công luận 7/12/2026: USDA (FAS) dự báo sản lượng VN niên vụ 2026-2027 có thể kỷ lục 33,2 triệu bao 60 kg, tăng 5%; nông dân đẩy nhanh thu hoạch.
#  - Tạp chí Công Thương 9/12/2026: Robusta xuống vùng thấp nhất 3 năm do áp lực nguồn cung từ vụ thu hoạch mới của Việt Nam.
#  - Thời báo Tài chính VN 10/12/2026: Đắk Lắk khoảng 217.700 ha cà phê, năng suất bình quân khoảng 2,96 tấn/ha.
#  - Lần trước: VOH 17/5/2019: Đắk Lắk 31.000-31.100 đ/kg; có nơi 29.000-29.500, "đáy thấp nhất trong vòng 10 năm qua".
#    VietNamNet 16/1/2019: nông dân chặt cà phê chuyển sang sầu riêng, cây ăn trái; giá thế giới thấp nhất từ quý I/2016; chi phí đầu vào, nhân công cao hơn.
#    SGGP 27/4/2019: nhân xô 31.000-31.100, người trồng không có lợi nhuận; một nông dân vay 200 triệu cho vụ sau; một cán bộ ở Cư M'gar ước 90% hộ trồng cà phê nợ ngân hàng;
#    Viện KHKT Nông Lâm nghiệp Tây Nguyên khuyên chọn cây có thị trường để trồng xen.
#  - VnExpress 27/3/2024: nhân xô Tây Nguyên 98.100, cao nhất từ trước tới nay; "sản lượng hụt 10% trong vụ mùa 2023-2024, do người trồng chuyển đổi canh tác khi giá lao dốc trước đây".
#  - Tạp chí Công Thương 5/3/2025: Đắk Lắk 135.000 đ/kg, "ngưỡng kỷ lục".
#  - Địa giới: NQ 202/2025/QH15 – từ 1/7/2025 Phú Yên nhập vào Đắk Lắk, tỉnh mới vẫn tên Đắk Lắk.
# Em tự tính: 10 tấn x 87.000 = 870 tr; x 70.800 = 708 tr; hụt 162 tr (so với ghi chép đầu vụ, hàng chưa bán => chưa phải lỗ thật);
#   (87.000-70.800)/87.000 = 18,6% (hơn 18%); 3,5 ha x 2,96 = 10,36 tấn (khoảng 10 tấn); 33,2 tr bao x 60 kg = 1,99 tr tấn; 70.800/31.000 = 2,28 lần;
#   10 tấn x 135.000 = 1,35 tỷ, chênh 642 tr so với 708 tr. Mốc phép thử A/B/C (6 và 3 tháng) tự đặt.
# Anh Thắng (48, nhà vườn Đắk Lắk, 3,5 ha), con gái Ly (24, kế toán TP.HCM), ông Tư (hàng xóm, chủ quán) là nhân vật hư cấu; số nhà anh Thắng là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261220_0101'
KEY = 'CH2112CF'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

THANG = 'toanbop'; LY = 'linh'; TU = 'tu'
S = [
 dict(k='noti', ch='Mở đầu', cap=('GIÁ CÀ PHÊ ĐẮK LẮK 18/12', '70.800 ĐỒNG MỖI KÝ'), cols=CR, noti=dict(gio='06:10', ngay='Thứ Sáu 18/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Lào Cai · 18/12/2026', 'Cà phê nhân xô Đắk Lắk: 70.800 đồng/kg', R_),
        ('Lịch', 'Nhắc việc', '8:00 ra ngân hàng hỏi vay vốn mùa tưới', V_)]),
      say=("Nếu khoản thu chính nhà anh chị bỗng hụt hơn mười tám phần trăm trong chưa đầy bảy tuần, anh chị sẽ xoay thế nào? "
           "Sáu giờ sáng thứ Sáu ở Đắk Lắk, anh Thắng, bốn mươi tám tuổi, nhà vườn ba héc-ta rưỡi cà phê, đọc tin: cà phê nhân xô còn bảy mươi nghìn tám trăm đồng một ký. "
           "Nhân xô là hạt đã phơi khô, bóc vỏ, chưa phân loại. Tám giờ, anh có hẹn ra ngân hàng hỏi vay vốn cho mùa tưới.")),
 D3('cf', (TU, 'noi', 'smile'), (THANG, 'dienthoai', 'worried'), 'SÁNG THỨ SÁU · QUÁN CÀ PHÊ VỈA HÈ', ('"CẤT MƯỜI TẤN TRONG KHO', 'MÀ GIÁ CỨ TỤT CHÚ Ạ"'),
    ("Trước giờ hẹn, anh ghé quán vỉa hè của ông Tư hàng xóm, ngồi trên chiếc ghế đẽo từ gốc cà phê cũ. "
     "Bên kia đường, một hàng xe chở bao cà phê xếp dài trước cửa đại lý. Trong túi áo anh là tờ giấy tính tiền công hái vừa gỡ trên cửa tủ. "
     "Anh than: cất mười tấn trong kho mà giá cứ tụt, hay chặt bớt cho xong. Ông Tư chỉ cái ghế: năm ấy chú chặt rồi đấy. Anh Thắng nhìn cái ghế, tự hỏi: có nên chặt không?")),
 dict(k='bignum', short=True, anh=HCM, cap=('NGÀY 1/11: 87.000', 'NGÀY 18/12: 70.800'), cols=CR,
      value=70800, fmt='{:,.0f}', unit=' Đ/KG', top='CÀ PHÊ NHÂN XÔ ĐẮK LẮK · NGÀY 18/12/2026 · NGÀY 1/11/2026 LÀ 87.000 Đ/KG',
      sub='Báo Lào Cai 18/12/2026 · Báo Văn hóa 3/11/2026', col=R_,
      say=("Và đây là cú lật. Ngày mùng một tháng Mười Một, lúc anh bắt đầu hái, giá ở Đắk Lắk là tám mươi bảy nghìn. "
           "Anh ghi vào sổ: mười tấn, tám trăm bảy mươi triệu. Theo giá sáng nay, mười tấn ấy chỉ còn hơn bảy trăm triệu đồng, em tự tính. "
           "Cuối phim có phép thử năm phút cho khoản thu nhà anh chị.")),
 dict(k='checklist', anh=HCM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tờ giấy tiền công hái', V_), ('2. Hàng xe chở cà phê xếp dài', V_), ('3. Chiếc ghế gốc cà phê cũ', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, tờ giấy tính tiền công hái trong túi áo anh Thắng. "
           "Hai, hàng xe chở cà phê xếp dài trước đại lý. Ba, chiếc ghế đẽo từ gốc cà phê cũ ở quán ông Tư.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Mười tấn trong kho hụt bao nhiêu?', cap=('GIÁ NHÂN XÔ NGÀY 18/12', 'QUANH 70 NGHÌN MỖI KÝ'), cols=CC, moc=True, giay=dict(
        tieu_de='CÀ PHÊ NHÂN XÔ TÂY NGUYÊN · 18/12/2026', so='Tóm tắt theo Báo Lào Cai 18/12/2026, đồng/kg', dau='TIN THẬT', dieu=[
        ('Đắk Lắk', '70.800'), ('Gia Lai', '70.800'), ('Lâm Đồng', '70.200')]),
      say=("Bảng giá sáng thứ Sáu theo báo Lào Cai: Đắk Lắk và Gia Lai bảy mươi nghìn tám trăm, Lâm Đồng bảy mươi nghìn hai trăm. "
           "Đắk Lắk nay đã nhập thêm Phú Yên, vẫn giữ tên Đắk Lắk.")),
 dict(k='giay', cap=('10 TẤN THEO GIÁ 1/11: 870 TRIỆU', 'THEO GIÁ 18/12: 708 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='MƯỜI TẤN NHÂN XÔ CỦA ANH THẮNG (EM TỰ TÍNH)', so='Ví dụ giả định · giá Đắk Lắk ngày 1/11 và 18/12/2026', dau='EM TÍNH', dieu=[
        ('Theo giá 1/11: 87.000 Đ/KG', '870 TRIỆU'), ('Theo giá 18/12: 70.800 Đ/KG', '708 TRIỆU')]),
      say=("Em tự tính. Mười tấn nhân, theo giá đầu tháng Mười Một là tám trăm bảy mươi triệu. Theo giá sáng nay là hơn bảy trăm triệu.")),
 dict(k='giay', cap=('HỤT 162 TRIỆU, HƠN 18%', 'SO VỚI GHI CHÉP ĐẦU VỤ'), cols=CR, moc=True, giay=dict(
        tieu_de='PHẦN HỤT SO VỚI ĐẦU VỤ (EM TỰ TÍNH)', so='Hàng chưa bán, chưa phải lỗ thật', dau='EM TÍNH', dieu=[
        ('Chênh lệch mười tấn', '162 TRIỆU'), ('Mỗi ký', '16.200 Đ'), ('So với giá 1/11', 'HỤT HƠN 18%')]),
      say=("Chênh một trăm sáu mươi hai triệu đồng. Hàng còn trong kho, chưa bán, nên đây chưa phải lỗ thật, mà là phần hụt so với con số anh ghi đầu vụ. "
           "Điều này nghĩa là gì với túi tiền anh chị? Mỗi ký mất mười sáu nghìn hai trăm đồng, tức hụt hơn mười tám phần trăm giá trị kho hàng trong chưa đầy bảy tuần.")),
 D3('nh', (THANG, 'dienthoai', 'worried'), None, 'SÁNG THỨ SÁU · QUẦY TÍN DỤNG', ('"ANH TÍNH TRẢ NỢ', 'BẰNG CÀ PHÊ GIÁ NÀO?"'),
    ("Tám giờ, anh Thắng ra quầy ngân hàng, hỏi vay một trăm triệu cho mùa khô. "
     "Cô nhân viên hỏi: tiền trả nợ lấy từ đâu ạ? Anh bảo: từ mười tấn cà phê trong kho. "
     "Cô hỏi tiếp: anh tính bán giá nào? Anh mở sổ, chỉ dòng tám mươi bảy nghìn."), nv=True),
 D3('nh', (THANG, 'noi', 'worried'), None, 'SÁNG THỨ SÁU · QUẦY TÍN DỤNG', ('"ANH VỀ TÍNH LẠI', 'RỒI QUAY LẠI EM NHÉ"'),
    ("Cô nhân viên giải thích: hồ sơ vay cần kế hoạch trả nợ, ghi bán bao nhiêu tấn, tháng nào, giá giả định bao nhiêu. "
     "Giá giả định là mức anh tự đặt ra để tính, không ai bảo đảm. Cô dặn anh về tính lại theo giá hôm nay."), nguoc=True, nv=True),
 dict(k='call', cap=('"BỐ TÍNH CHẶT MỘT HÉC-TA', 'TRỒNG SẦU RIÊNG NHƯ ÔNG TƯ"'), cols=CC, moc=True, call=dict(ten='Ly', phu='Đang gọi', mau=G_, loi=[
        'Bố tính chặt một héc-ta trồng sầu riêng', 'Bố chưa chặt gì nhé', 'Tối mai con về']),
      say=("Anh gọi cho con gái là Ly, hai mươi bốn tuổi, làm kế toán ở Thành phố Hồ Chí Minh. "
           "Anh bảo đang tính chặt một héc-ta cà phê trồng sầu riêng, như ông Tư làm năm nào. "
           "Ly nói bố chưa chặt gì cả, tối mai con về.")),
 dict(k='chat', cap=('"BỐ CHỤP GỬI CON', 'BA THỨ NÀY NHÉ"'), cols=CC, moc=True, chat=dict(ten='Ly', tv='Đang hoạt động', gio='10:05', mau=G_, msgs=[
        ('Ly', 'Bố chụp gửi con tờ công hái, hàng xe, cái ghế'),
        ('me', 'Chụp rồi, cái ghế chụp làm gì con?'),
        ('Ly', 'Cứ gửi đi bố, tối mai con hỏi')]),
      say=("Lát sau, Ly nhắn bố chụp gửi ba thứ: tờ giấy công hái, hàng xe trước đại lý, và cái ghế ở quán ông Tư. Anh hỏi cái ghế chụp làm gì, Ly chỉ bảo bố cứ gửi.")),
 D3('cf', (TU, 'noi', 'smile'), (THANG, 'noi', 'worried'), 'CHIỀU THỨ SÁU · QUÁN ÔNG TƯ', ('"NĂM ẤY BA MƯƠI NGHÌN', 'CHÚ CHẶT MỘT GÓC VƯỜN"'),
    ("Chiều thứ Sáu, anh quay lại quán. Ông Tư kể: năm ấy giá chỉ khoảng ba mươi nghìn, chú chặt ba nghìn mét vuông cà phê già trồng sầu riêng, gốc to nhất đẽo thành cái ghế này. "
     "Anh Thắng hỏi đúng hay sai, ông Tư chỉ cười. Anh ghi vào sổ: tìm lại năm ấy.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Lần trước: năm 2019', cap=('THÁNG 5/2019: ĐẮK LẮK 31.000', 'GIÁ TRONG NƯỚC ĐÁY 10 NĂM'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ CÀ PHÊ NHÂN XÔ · THÁNG 5/2019', so='VOH 17/5/2019 · SGGP 27/4/2019', dau='LẦN TRƯỚC', dieu=[
        ('Đắk Lắk, ngày 17/5/2019', '31.000 ĐẾN 31.100 Đ/KG'), ('Có nơi ở Tây Nguyên', '29.000 ĐẾN 29.500 Đ/KG'), ('Báo viết, giá trong nước', 'ĐÁY THẤP NHẤT 10 NĂM')]),
      say=("Lần trước là năm hai nghìn không trăm mười chín. Giữa tháng Năm, theo VOH, cà phê nhân xô Đắk Lắk chỉ còn khoảng ba mươi mốt nghìn đồng một ký, "
           "có nơi dưới ba mươi nghìn, đáy thấp nhất mười năm. Báo Sài Gòn Giải Phóng viết người trồng không có lợi nhuận.")),
 dict(k='giay', cap=('2019: CÓ NHÀ CHẶT CÀ PHÊ', 'CHUYỂN SANG SẦU RIÊNG'), cols=CR, moc=True, giay=dict(
        tieu_de='NHÀ VƯỜN NĂM 2019', so='VietNamNet 16/1/2019 · SGGP 27/4/2019', dau='LẦN TRƯỚC', dieu=[
        ('Một số hộ ở Đắk Lắk', 'CHẶT, CHUYỂN SẦU RIÊNG'), ('Một nông dân vay cho vụ sau', '200 TRIỆU'), ('Hộ trồng nợ ngân hàng (ước)', '90% Ở MỘT HUYỆN')]),
      say=("Đầu năm ấy, VietNamNet kể nhiều nhà ở Đắk Lắk chặt cà phê, chuyển sang sầu riêng và cây ăn trái. "
           "Một nông dân kể với báo Sài Gòn Giải Phóng phải vay hai trăm triệu cho vụ sau. Một cán bộ huyện Cư M'gar ước chín mươi phần trăm hộ trồng cà phê ở đó đang nợ ngân hàng.")),
 dict(k='checklist', anh=HCM, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: giá TG đáy khoảng 3 năm', V_), ('Giống: nhà vườn đi vay vụ sau', V_), ('Khác: nay vừa rơi từ đỉnh 2025', G_), ('Khác: 2019 đáy giữa năm', R_)],
      say=("Hai điểm giống. Cả hai lần, giá thế giới đều về mức thấp nhất khoảng ba năm. Tháng này là giá Robusta, tức cà phê vối. "
           "Và nhà vườn đều đi vay cho vụ sau. "
           "Hai điểm khác. Năm ấy giá đã nằm thấp nhiều năm, còn lần này giá vừa rơi từ mức kỷ lục chưa đầy hai năm trước. Và năm ấy đáy rơi vào giữa năm, còn nay giá rơi ngay giữa mùa hái.")),
 D3('pk', (THANG, 'noi', 'worried'), (LY, 'noi', 'smile'), 'TỐI THỨ BẢY · NHÀ ANH THẮNG', ('"BÁN THÌ LỖ KHÔNG?', 'CHẶT THÌ ĐÚNG KHÔNG?"'),
    ("Tối thứ Bảy, Ly về tới nhà, bày ba tấm ảnh lên bàn. "
     "Anh Thắng hỏi ba câu: mười tấn hụt bao nhiêu, bán bây giờ thì lỗ hay không, và có nên chặt như ông Tư. "
     "Ly bảo sáng mai hai bố con đi hỏi cho ra lẽ.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (LY, 'noi', 'worried'), 'SÁNG CHỦ NHẬT · VĂN PHÒNG', ('"BÁN BÂY GIỜ THÌ LỖ', 'HAY VẪN CÒN LÃI ANH?"'),
    ("Sáng Chủ nhật, hai bố con ghé văn phòng em. Câu thứ nhất em đã tính: mười tấn hụt một trăm sáu mươi hai triệu so với con số ghi đầu vụ. "
     "Còn hai câu sau, em bảo anh chị cứ ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (THANG, 'noi', 'worried'), 'CHI TIẾT 1 · TỜ GIẤY CÔNG HÁI', ('CHI TIẾT 1: CÔNG HÁI TĂNG', 'DN: 69 ĐẾN 70 NGHÌN VẪN CÓ LÃI'),
    ("Chi tiết một, tờ giấy công hái. Theo CafeF dẫn báo Tiền Phong ngày hai mươi tám tháng Mười Một, công hái khoảng bốn trăm nghìn đồng một người một ngày, cao hơn năm ngoái, phân bón và xăng dầu cũng tăng. "
     "Nhưng một doanh nghiệp xuất khẩu ở Đắk Lắk nói mức sáu mươi chín đến bảy mươi nghìn đồng một ký vẫn giúp nông dân duy trì sản xuất và có lãi. Xuống khoảng sáu mươi nghìn thì người trồng mới khó hơn."), nguoc=True),
 dict(k='giay', cap=('DN: GIÁ NÀY VẪN CÒN LÃI', 'TỰ TÍNH GIÁ THÀNH NHÀ MÌNH'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ CÀ PHÊ VÀ CHI PHÍ · CUỐI THÁNG 11/2026', so='Tóm tắt theo CafeF 28/11/2026 (theo Tiền Phong)', dau='TIN THẬT', dieu=[
        ('Công hái mỗi người mỗi ngày', 'KHOẢNG 400.000 Đ'), ('DN: nông dân vẫn có lãi ở mức', '69.000 ĐẾN 70.000 Đ/KG'), ('DN: khó hơn nếu xuống', 'KHOẢNG 60.000 Đ/KG')]),
      say=("Giá thành là tổng chi phí làm ra một ký cà phê. Mỗi vườn một khác, nên câu của doanh nghiệp chỉ là mốc chung. "
           "Điều này nghĩa là gì với túi tiền anh chị? Với giá hôm nay, theo doanh nghiệp, nông dân vẫn còn lãi; lãi bao nhiêu thì anh Thắng phải tự cộng sổ vườn nhà mình mới biết.")),
 D3('vp', ('huy', 'chitay', 'smile'), (LY, 'noi', 'worried'), 'CHI TIẾT 2 · HÀNG XE TRƯỚC ĐẠI LÝ', ('CHI TIẾT 2: VỤ NÀY DỰ BÁO', '33,2 TRIỆU BAO, KỶ LỤC'),
    ("Chi tiết hai, hàng xe xếp dài trước đại lý. Đó là hàng vụ mới về nhiều. "
     "Theo báo Thương hiệu và Công luận ngày bảy tháng Mười Hai, cơ quan nông nghiệp Mỹ dự báo sản lượng vụ này của Việt Nam có thể lập kỷ lục. Mức dự báo là ba mươi ba phẩy hai triệu bao. "
     "Bao ở đây là bao sáu mươi ký, quy ra gần hai triệu tấn, em tự tính.")),
 dict(k='noti', cap=('HÀNG VỤ MỚI VỀ NHIỀU', 'GIÁ CHỊU SỨC ÉP'), cols=CR, moc=True, noti=dict(gio='09:20', ngay='Chủ nhật 20/12', items=[
        ('Tin tức', 'Tóm tắt theo Tạp chí Công Thương · 9/12/2026', 'Robusta thấp nhất 3 năm do nguồn cung vụ mới Việt Nam', R_),
        ('Tin tức', 'Tóm tắt theo Báo Văn hóa · 3/11/2026', 'Cảnh báo: vụ mới ra nhiều, giá chịu sức ép', V_)]),
      say=("Tạp chí Công Thương viết giá thế giới xuống thấp nhất ba năm chủ yếu vì hàng từ vụ thu hoạch mới của Việt Nam. "
           "Từ đầu tháng Mười Một, báo Văn hóa đã cảnh báo: nếu hàng vụ mới ra nhiều mà người mua chưa tăng gom, giá sẽ chịu sức ép.")),
 D3('vp', ('huy', 'chitay', 'smile'), (THANG, 'noi', 'worried'), 'CHI TIẾT 3 · CHIẾC GHẾ GỐC CÀ PHÊ', ('CHI TIẾT 3: VỤ 2023-2024', 'SẢN LƯỢNG HỤT 10%'),
    ("Chi tiết ba, chiếc ghế gốc cà phê ở quán ông Tư. Theo VnExpress cuối tháng Ba năm hai nghìn không trăm hai mươi tư, vụ cà phê vừa thu khi ấy hụt mười phần trăm sản lượng. "
     "Lý do báo nêu: người trồng chuyển đổi canh tác khi giá lao dốc trước đây. Cùng bài, giá nhân xô Tây Nguyên lên chín mươi tám nghìn một trăm đồng, cao nhất từ trước tới nay khi ấy. "
     "Báo còn nêu thêm hạn hán và chi phí vận chuyển, nên vườn bị chặt chỉ là một trong các lý do."), nguoc=True),
 dict(k='bars', anh=HCM, cap=('TỪ ĐÁY 2019 TỚI KỶ LỤC 2025', 'RỒI VỤ NÀY'), cols=CC, moc=True,
      top='CÀ PHÊ NHÂN XÔ ĐẮK LẮK, NGHÌN Đ/KG · VOH 17/5/2019 · TẠP CHÍ CÔNG THƯƠNG 5/3/2025 · BÁO LÀO CAI 18/12/2026',
      bars=[('Ngày 17/5/2019', 31, R_, '31 nghìn'), ('Ngày 5/3/2025', 135, V_, '135 nghìn'), ('Ngày 18/12/2026', 70.8, G_, '70,8 nghìn')],
      say=("Đến tháng Ba năm hai nghìn không trăm hai mươi lăm, Đắk Lắk lên ngưỡng kỷ lục một trăm ba mươi lăm nghìn đồng một ký. "
           "Ông Tư chặt vườn ở gần đáy, nên đã không có cà phê từ phần vườn ấy để bán vào những năm giá cao. "
           "Em không đoán lần này giá sẽ đi đâu.")),
 D3('vp', ('huy', 'chitay', 'smile'), (THANG, 'noi', 'relief'), 'TRẢ LỜI BA CÂU CỦA ANH THẮNG', ('HỤT 162 TRIỆU SO VỚI ĐẦU VỤ', 'CHƯA PHẢI LỖ, VẪN CÒN LÃI'),
    ("Vậy em trả lời thẳng ba câu của anh Thắng. Mười tấn hụt một trăm sáu mươi hai triệu so với con số ghi đầu vụ, nhưng chưa phải lỗ, vì hàng chưa bán. "
     "Bán bây giờ, theo mốc doanh nghiệp đưa ra, nông dân vẫn còn lãi; lãi bao nhiêu thì báo không nêu, anh phải tự cộng sổ. "
     "Còn chặt hay không, lần trước những vườn chặt ở gần đáy đã đứng ngoài đợt giá cao sau đó. Lần này ra sao, chưa ai biết, em không chọn thay anh.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho mười tấn cà phê', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO MƯỜI TẤN TRONG KHO'), cols=CC, moc=True,
      cards=[('BÁN DẦN TỪNG ĐỢT', 'Đủ tiền phân, công, nợ', 'Không dồn một giá'), ('GIỮ CHỜ GIÁ', 'Không ai biết giá sau Tết', 'Tính cả lãi vay, hao hụt'), ('TRỒNG XEN, THỬ NHỎ', 'Thay vì chặt cả vườn', 'Cây mới cần vài năm')],
      say=("Anh Thắng có ba con đường, em không chọn thay anh. Một, bán dần từng đợt, đủ tiền phân, tiền công, tiền trả nợ. "
           "Hai, giữ hàng chờ giá, nhưng không ai biết giá sau Tết, và phải cộng cả lãi vay, hao hụt. "
           "Ba, trồng xen hoặc thử chuyển vài hàng cây, thay vì chặt cả vườn. Năm hai nghìn không trăm mười chín, viện nghiên cứu nông lâm nghiệp Tây Nguyên cũng khuyên trồng xen. Cây mới thường cần vài năm mới cho thu.")),
 dict(k='chat', cap=('"EM GHI BA DÒNG', 'RỒI QUAY LẠI QUẦY"'), cols=CC, moc=True, chat=dict(ten='Quầy tín dụng', tv='Đang hoạt động', gio='11:30', mau=G_, msgs=[
        ('me', 'Thứ Ba tôi mang kế hoạch bán từng đợt ra nhé'),
        ('Quầy tín dụng', 'Dạ, anh ghi giá giả định theo giá hiện tại'),
        ('me', 'Ừ, tôi ghi bảy mươi nghìn, không ghi tám bảy nữa')]),
      say=("Gần trưa, anh Thắng nhắn quầy tín dụng: thứ Ba anh mang kế hoạch bán từng đợt ra. Lần này anh ghi bảy mươi nghìn, không ghi tám mươi bảy nghìn nữa.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'THU CHÍNH HỤT HƠN 18%?'), cols=CC, moc=True,
      items=[('A. Dự phòng trên 6 tháng chi', G_), ('B. Dự phòng từ 3 đến 6 tháng', V_), ('C. Dự phòng dưới 3 tháng', R_)],
      say=("Phép thử cho nhà mình. Anh chị giả sử khoản thu chính hụt hơn mười tám phần trăm, như giá cà phê vụ này, rồi lấy tiền dự phòng chia cho số tiền chi tiêu mỗi tháng. "
           "A, đủ trên sáu tháng. B, từ ba đến sáu tháng. C, dưới ba tháng. "
           "Mốc này em tự đặt để soi.")),
 dict(k='checklist', anh=HCM, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KHI BÁN, VAY, CHẶT'), cols=CC, moc=True,
      items=[('Giá nhân xô địa phương mỗi sáng', V_), ('Dự báo sản lượng vụ 2026-2027', V_), ('Kế hoạch trả nợ theo giá thật', V_)],
      say=("Ba điều nên theo dõi. Một, giá nhân xô ở địa phương mỗi sáng. "
           "Hai, các bản dự báo sản lượng vụ này. Ba, kế hoạch trả nợ ghi theo giá thật hôm nay, không theo giá mong muốn.")),
 D3('pk', (THANG, 'noi', 'relief'), (LY, 'noi', 'smile'), 'KẾT · NHÀ ANH THẮNG', ('CHƯA CHẶT CÂY NÀO', 'CHỈ GẠCH MỘT CON SỐ'),
    ("Tối Chủ nhật, anh Thắng gạch dòng tám mươi bảy nghìn trong sổ, ghi bảy mươi nghìn tám trăm. Anh chưa chặt cây nào. "
     "Ly dán tờ giấy công hái trở lại cửa tủ, thêm một dòng: bán từng đợt, hỏi giá mỗi sáng. Sáng mai, anh sẽ ngồi lên chiếc ghế gốc cà phê, kể cho ông Tư nghe."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'THU CHÍNH HỤT HƠN 18%'), cols=CC,
      say=("Nếu khoản thu chính nhà anh chị hụt hơn mười tám phần trăm, tiền dự phòng đủ mấy tháng? "
           "A, trên sáu tháng. B, từ ba đến sáu tháng. Hay C, dưới ba tháng? Nhà nào ở C, anh chị sẽ cắt chi, tìm thêm nguồn thu, hay giữ nguyên?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Giá Cà Phê Từ 87.000 Về 70.800: 10 Tấn Hụt Bao Nhiêu?'
MT = ("Giá cà phê nhân xô Đắk Lắk ngày 1/11/2026, lúc vào vụ hái, là 87.000 đồng/kg; sáng 18/12/2026 còn 70.800 đồng/kg. Mười tấn trong kho hụt bao nhiêu, bán lúc này lỗ hay vẫn lãi, và có nên chặt cà phê chuyển cây khác như năm 2019? "
      "Anh Thắng, 48 tuổi, nhà vườn 3,5 ha ở Đắk Lắk, cất 10 tấn nhân chờ giá và đang hỏi vay vốn mùa tưới; con gái Ly, 24 tuổi, kế toán ở TP.HCM, cùng bố tính lại. "
      "Ba chi tiết, một lần trước (năm 2019) và một phép thử 5 phút. Video không gợi ý bán, giữ hay chặt; 10 tấn của anh Thắng là ví dụ giả định (3,5 ha x năng suất bình quân tỉnh khoảng 2,96 tấn/ha). "
      "Lưu ý: tin \"giá cà phê mất mốc 90.000 đồng/kg, thấp nhất 21 tháng\" là tin ngày 19/12/2025 (năm ngoái), không phải giá hiện tại.\n\n"
      "Nguồn số liệu:\n"
      "• Báo Lào Cai 18/12/2026: cà phê nhân xô Đắk Lắk 70.800, Gia Lai 70.800, Lâm Đồng 70.200 đồng/kg\n"
      "• Báo Văn hóa 3/11/2026: giá tham chiếu ngày 1/11/2026 tại Đắk Lắk 87.000 đồng/kg; cảnh báo nếu hàng vụ mới ra nhiều mà người mua chưa tăng gom thì giá chịu sức ép\n"
      "• CafeF 28/11/2026 (theo Tiền Phong): công hái khoảng 400.000 đồng/người/ngày, cao hơn năm ngoái; phân bón, xăng dầu, nhân công tăng; doanh nghiệp xuất khẩu Simexco Đắk Lắk: khoảng 69.000–70.000 đồng/kg nông dân vẫn duy trì sản xuất và có lãi, xuống khoảng 60.000 thì khó hơn\n"
      "• Thương hiệu & Công luận 7/12/2026: USDA dự báo sản lượng cà phê Việt Nam niên vụ 2026-2027 có thể kỷ lục 33,2 triệu bao 60 kg, tăng 5%\n"
      "• Tạp chí Công Thương 9/12/2026: Robusta xuống vùng thấp nhất 3 năm do áp lực nguồn cung từ vụ thu hoạch mới của Việt Nam\n"
      "• Thời báo Tài chính Việt Nam 10/12/2026: Đắk Lắk khoảng 217.700 ha cà phê, năng suất bình quân khoảng 2,96 tấn/ha\n"
      "• Nghị quyết 202/2025/QH15: từ 1/7/2025 tỉnh Phú Yên nhập vào tỉnh Đắk Lắk, tỉnh mới giữ tên Đắk Lắk\n"
      "• Lần trước – VOH 17/5/2019: Đắk Lắk 31.000–31.100 đồng/kg, có nơi 29.000–29.500, đáy thấp nhất 10 năm. VietNamNet 16/1/2019: nông dân Đắk Lắk chặt cà phê chuyển sang sầu riêng, cây ăn trái; giá thế giới thấp nhất từ quý I/2016. "
      "SGGP 27/4/2019: người trồng không có lợi nhuận; một nông dân vay 200 triệu cho vụ sau; một cán bộ huyện Cư M'gar ước 90% hộ trồng cà phê nợ ngân hàng; Viện KHKT Nông Lâm nghiệp Tây Nguyên khuyên chọn cây có thị trường để trồng xen\n"
      "• VnExpress 27/3/2024: giá nhân xô Tây Nguyên 98.100 đồng/kg, cao nhất từ trước tới nay khi đó; sản lượng Việt Nam vụ 2023-2024 hụt 10% do người trồng chuyển đổi canh tác khi giá lao dốc trước đây (cùng các lý do hạn hán, cước vận chuyển, đầu cơ)\n"
      "• Tạp chí Công Thương 5/3/2025: Đắk Lắk 135.000 đồng/kg, ngưỡng kỷ lục\n"
      "• Em tự tính: 10 tấn × 87.000 = 870 triệu; × 70.800 = 708 triệu; chênh 162 triệu (so với ghi chép đầu vụ; hàng chưa bán nên chưa phải lỗ thật); (87.000 − 70.800) ÷ 87.000 ≈ 18,6% (hơn 18%); "
      "33,2 triệu bao × 60 kg ≈ 1,99 triệu tấn; 70.800 ÷ 31.000 ≈ 2,3 lần. Mốc A/B/C (3 và 6 tháng chi tiêu) là mốc tự đặt để soi.\n\n"
      "Giá hàng hóa, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-21', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 21/12 đã đủ thì chuyển 22/12 07:00 (kiểm lại giá nhân xô Đắk Lắk ngày đăng; lệch xa 70.800 thì sửa tiêu đề/bìa)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá cà phê', 'giá cà phê hôm nay', 'giá cà phê Đắk Lắk', 'giá cà phê tháng 12/2026', 'cà phê nhân xô', 'chặt cà phê trồng sầu riêng', 'giá cà phê 2019', 'nhà vườn cà phê', 'vay vốn nông nghiệp', 'chứng khoán Huy Nguyễn'],
    bia_hook=['ĐẦU VỤ 87.000', 'GIỜ 70.800'], badge='CÀ PHÊ NHÂN XÔ ĐẮK LẮK', bia_anh=HCM,
    bia_hook_b=['10 TẤN CÀ PHÊ', 'HỤT BAO NHIÊU?'], badge_b='SO VỚI ĐẦU VỤ 1/11',
    bia_hook_c=['CÓ NÊN CHẶT', 'NHƯ 2019???'], badge_c='NHÀ VƯỜN TÂY NGUYÊN',
    reel_hook='GIÁ CÀ PHÊ 70.800|10 TẤN HỤT BAO NHIÊU???',
    fb_post=("Giá cà phê nhân xô Đắk Lắk: 87.000 đồng/kg ngày 1/11, còn 70.800 sáng 18/12/2026 (Báo Văn hóa, Báo Lào Cai).\n"
             "👉 Mười tấn trong kho hụt bao nhiêu so với lúc vào vụ?\n👉 Năm 2019 cà phê còn khoảng 31.000 đồng/kg, nhiều vườn bị chặt – rồi sao?\n"
             "Bán, giữ hay chặt: ba chi tiết và một phép thử 5 phút.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: GIÁ CÀ PHÊ TỪ 87.000 VỀ 70.800 (NV1 20/12/2026). %d cảnh 3D.\n" % n3 +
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
