# -*- coding: utf-8 -*-
# NV1 27/12/2026 – VIDEO DÀI kênh chính "Giá Điện 2.204 Xuống 2.160 Đồng, Hóa Đơn Vẫn Có Thể Tăng?" (KEY CH0201TD, lô 20261227_0103, đăng thứ Bảy 2/1/2027 12:00)
# Góc: HOÁ ĐƠN THÁNG 1/2027 (thuế GTGT điện 8% -> 10%) + điện phòng trọ. KHÔNG lặp ql_tien_dien.py (bù chéo, nhà 1.000 số, 5 đợt giảm COVID gần 17.000 tỷ).
# LỜI GIẢI (không được lộ trước Chương 4): 1) dòng thuế GTGT: 8% lên 10% từ 1/1/2027; 2) danh sách 8 người: 4 người = 1 định mức, 8 người = 2 định mức; 3) tờ giấy 3.500 đ/số: tổng thu không được vượt hoá đơn, vượt bị phạt 20–30 triệu.
# Nguồn mở 27/12/2026:
#  - CafeF 5/11/2026: bảng 6 bậc cũ 1.984/2.050/2.380/2.998/3.350/3.460; 5 bậc mới từ 1/11/2026 1.901 (0–100)/2.289 (101–200)/2.894 (201–400)/3.456 (401–700)/3.844 (từ 701); hoá đơn so sánh trước thuế;
#    "Số tiền thực tế phải thanh toán sẽ được cộng thêm thuế VAT theo mức thuế suất áp dụng tại thời điểm lập hóa đơn."
#  - VCCI 2/11/2026: 700 số giảm 77.900; 1.000 số tăng 37.300; không nên lấy hoá đơn cũ trừ 2%.
#  - Báo Văn Hoá 2/11/2026: bình quân 2.159,9037 đ/kWh chưa thuế (QĐ 2892/QĐ-BCT); 4 người thuê = 1 hộ; 1 người 1/4, 2 người 1/2, 3 người 3/4 (TT 60/2025/TT-BCT).
#  - LuatVietnam 4/12/2025: TT 60/2025/TT-BCT hiệu lực 2/12/2025; tổng tiền điện thu của người thuê không vượt hoá đơn tháng; hợp đồng trên 12 tháng + đã đăng ký tạm trú: ký trực tiếp hợp đồng mua điện; số người đổi thì chủ nhà phải báo.
#  - LuatVietnam 20/4/2026: NĐ 133/2026/NĐ-CP (6/4/2026, hiệu lực 25/5/2026), Điều 13: người cho thuê nhà thu tiền điện cao hơn quy định phạt 20–30 triệu.
#  - LuatVietnam 20/10/2025 (công văn 15881/BTC-CST 13/10/2025): điện chịu thuế GTGT 10% theo Luật hiện hành.
#  - Man (thue.man.net.vn) 4/12/2026: giảm 2% thuế GTGT (NQ 204/2025/QH15, NĐ 174/2025) hết 31/12/2026; 8% chỉ đúng với hoá đơn lập đến hết 31/12/2026; tới 4/12 chưa có văn bản gia hạn; danh sách loại trừ KHÔNG có điện.
#  - Thư Viện Pháp Luật 25/12/2026 (tóm tắt, chưa đọc bản gốc): công văn 20931/BTC-CST ngày 22/12/2026: 8% hết 31/12/2026, từ 1/1/2027 về 10%; bài KHÔNG nhắc tên điện.
#  - Tạp chí Kinh tế Tài chính 20/3/2026: công văn 1504/CT-CS, bán điện theo điểm a hoặc b khoản 2 Điều 16 NĐ 181/2025 – chỉ nói doanh nghiệp phát điện, KHÔNG nói hộ dân -> hoá đơn kỳ 12 lập trong tháng 1 là 8% hay 10%: CHƯA chốt, lời đọc nói 'tuỳ ngày chốt số, nhìn dòng thuế hoặc hỏi điện lực'.
#  - PPTV (Thái Lan) 30/11/2026: cơ quan quản lý năng lượng Thái duyệt 27/11/2026 giá 1–4/2027: nhóm hộ gia đình, cơ sở nhỏ, bơm nước nông nghiệp 3,86 baht/số, bằng kỳ hiện tại; nhóm còn lại 4,73; chưa gồm thuế GTGT.
#  - Bộ Công Thương (moit.gov.vn) 12/4/2020: giảm 10% giá điện sinh hoạt bậc 1 đến 4, tháng 4–6/2020 (hoá đơn kỳ 5, 6, 7), khoảng 2.900 tỷ đồng cho hộ sinh hoạt.
# Nguồn đã mở ở script trước, lượt này KHÔNG mở lại: Tuổi Trẻ 9/5/2025 (bình quân 2.204,06 từ 10/5/2025), Nhân Dân 1/11/2026 (áp dụng đến hết 31/3/2027) – ql_tien_dien.py; Nhân Dân 17/6/2025 (điện không thuộc nhóm loại trừ, đang 8%) – ql_xe_dien.py;
#   Dân trí, Tiền Phong 25/12/2026 (Bộ Tài chính: từ 1/1/2027 trở lại 10% theo Luật 48/2024) – ql_vat_10_2027.py.
# EM TỰ TÍNH (python, từ hai bảng giá):
#  - 850 số: cũ 2.631.500, mới 2.611.200 trước thuế; kỳ 10 x1,08 = 2.842.020; kỳ 11 x1,08 = 2.820.096 (-21.924); hoá đơn thuế 10% = 2.872.320 (+30.300 so kỳ 10; +52.224 so kỳ 11). Cô nhẩm 2% x 2.842.020 = 56.840.
#  - 150 số: 320.700 -> 304.550; 346.356 / 328.914 / 335.005 (-17.442; rồi -11.351 so kỳ 10).
#  - Điểm mà hoá đơn 10% bằng hoá đơn kỳ 10: khoảng 788 số (không tính thuế: khoảng 903 số).
#  - Bình quân gồm thuế: 2.204,07 x1,08 = 2.380,4; 2.159,9 x1,10 = 2.375,9 -> còn thấp hơn khoảng 4 đồng. 1,10/1,08 - 1 = 1,85%.
#  - Trọ 480 số, 8 người = 2 định mức: 1.069.520 trước thuế; x1,08 = 1.155.082 = 2.406 đ/số; x1,10 = 1.176.472 = 2.451 đ/số. Thu 3.500 x 480 = 1.680.000, vượt 524.918.
#    Đạt 60 số: 210.000; chia đều theo số điện: thuế 8% 144.385; thuế 10% 147.059 (-62.941).
# Cô Lành, Đạt là nhân vật minh hoạ; số điện, số người là giả định. Không dự đoán giá sau 31/3/2027.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261227_0103'
KEY = 'CH0201TD'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
TOI = 'File:Saigon at Blue Hour.jpg'
DEM = 'File:Ho Chi Minh City skyline at night 12-10-2024 1.jpg'
QUAN = 'File:Saigon Street Corner Dining (at noon).jpg'
XE = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
XE2 = 'File:Lascar Ho Chi Minh City - The capital of motorbikes (4607953274).jpg'
BKK = 'File:Bangkok_-_City_skyline_at_sunset.JPG'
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

LANH = 'me'; DAT = 'quang'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('GIÁ ĐIỆN GIẢM 2%', 'NHÀ MÌNH BỚT BAO NHIÊU?'), cols=CC, noti=dict(gio='19:40', ngay='Chủ Nhật 27/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Văn Hoá · 2/11/2026', 'Giá điện bình quân từ 1/11: 2.159,9 đồng/kWh, chưa gồm thuế', G_),
        ('Tin nhắn', 'Đạt (phòng số 4)', 'Cô ơi, giá điện giảm rồi, phòng con có giảm không cô?', V_)]),
      say=("Giá điện giảm rồi, sao hóa đơn nhà anh chị chẳng nhẹ đi mấy? "
           "Cô Lành, năm mươi tám tuổi, có sáu phòng trọ ở Bình Dương cũ. Tối Chủ nhật, cậu công nhân thuê phòng tên Đạt nhắn hỏi: giá điện giảm, phòng con có giảm không cô?")),
 dict(k='bignum', short=True, anh=TOI, cap=('CÔ LÀNH NHẨM: HÓA ĐƠN BỚT', '57 NGHÌN MỘT THÁNG?'), cols=CR,
      value=57000, fmt='{:,.0f}', unit=' ĐỒNG?', top='PHÉP NHẨM CỦA CÔ LÀNH: 2% CỦA 2,84 TRIỆU', sub='Hóa đơn kỳ tháng 10 của nhà cô, ví dụ giả định 850 số', col=V_,
      say=("Cô nhẩm cho nhà mình trước: giảm hai phần trăm thì hóa đơn bớt gần năm mươi bảy nghìn. "
           "Nhưng thực tế chỉ bớt hai mươi hai nghìn. Và hóa đơn sắp tới còn có thể cao hơn cả lúc giá chưa giảm.")),
 D3('pk', (LANH, 'dienthoai', 'worried'), (DAT, 'noi', 'smile'), 'TỐI CHỦ NHẬT 27/12 · NHÀ CÔ LÀNH', ('"GIÁ GIẢM RỒI', 'PHÒNG CON CÓ GIẢM KHÔNG CÔ?"'),
    ("Đạt xuống tận nhà hỏi. Cậu làm xưởng gỗ, ở phòng số bốn một mình, tháng dùng chừng sáu mươi số điện. "
     "Cô Lành lấy xấp giấy trong ngăn tủ ra. Cô bảo: để cô xem lại đã.")),
 dict(k='checklist', anh=DEM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng kẹp giữa trên hóa đơn', V_), ('2. Tờ danh sách tám người thuê', V_), ('3. Tờ giấy dán cửa phòng Đạt', V_)],
      say=("Trong xấp giấy ấy, anh chị nhớ giúp em ba chi tiết. Một, dòng chữ nhỏ kẹp giữa hai số tiền trên hóa đơn điện. "
           "Hai, tờ danh sách tám người thuê phòng. Ba, tờ giấy dán ở cửa phòng Đạt. Cuối phim có phép thử năm phút cho nhà mình.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Giá điện giảm 2% là giảm cái gì?', cap=('GIÁ ĐIỆN BÌNH QUÂN', 'GIẢM 44 ĐỒNG MỖI SỐ'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ BÁN LẺ ĐIỆN BÌNH QUÂN, CHƯA GỒM THUẾ', so='Tuổi Trẻ 9/5/2025 · Báo Văn Hoá 2/11/2026 · Nhân Dân 1/11/2026', dau='TIN THẬT', dieu=[
        ('Từ 10/5/2025', '2.204 Đ/SỐ'), ('Từ 1/11/2026', '2.160 Đ/SỐ'), ('Áp dụng', 'ĐẾN HẾT 31/3/2027')]),
      say=("Một số điện là một ki lô oát giờ trên công tơ. Giá bình quân cả nước từ hai nghìn hai trăm linh bốn đồng, xuống khoảng hai nghìn một trăm sáu mươi đồng. "
           "Mỗi số bớt bốn mươi tư đồng, áp dụng đến hết tháng Ba năm nay.")),
 dict(k='giay', cap=('NHÀ MÌNH TRẢ THEO BẬC', 'KHÔNG TRẢ GIÁ BÌNH QUÂN'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ ĐIỆN SINH HOẠT 5 BẬC TỪ 1/11/2026', so='Đồng/số, chưa gồm thuế · CafeF 5/11/2026', dau='TIN THẬT', dieu=[
        ('Số 1 đến 100', '1.901'), ('Số 101 đến 200', '2.289'), ('Số 201 đến 400', '2.894'), ('Số 401 đến 700', '3.456'), ('Từ số 701', '3.844')]),
      say=("Nhưng nhà mình không trả giá bình quân. Nhà mình trả theo bậc, như leo cầu thang: càng dùng nhiều, số điện phía sau càng đắt. "
           "Trước có sáu bậc, nay còn năm. Bậc rẻ nhất một nghìn chín trăm linh một đồng, bậc cao nhất ba nghìn tám trăm bốn mươi bốn đồng.")),
 dict(k='text', anh=XE, cap=('BẬC CUỐI: 3.460 LÊN 3.844', 'TÍNH TỪ SỐ THỨ 701'), cols=CC,
      say=("Bậc cuối trước đây ba nghìn bốn trăm sáu mươi đồng, nay đắt thêm gần bốn trăm đồng mỗi số, tính từ số thứ bảy trăm lẻ một. "
           "Nhà dùng nhiều thì bậc trên cùng ăn bớt phần được giảm.")),
 dict(k='giay', cap=('NHÀ CÔ LÀNH 850 SỐ', 'BỚT 22 NGHÌN, KHÔNG PHẢI 57'), cols=CC, moc=True, giay=dict(
        tieu_de='ĐIỆN NHÀ CÔ LÀNH, 850 SỐ (VÍ DỤ GIẢ ĐỊNH)', so='Em tính theo bảng giá CafeF 5/11/2026 · tổng tiền phải trả', dau='EM TÍNH', dieu=[
        ('Hóa đơn kỳ tháng 10', '2.842.020 Đ'), ('Hóa đơn kỳ tháng 11', '2.820.096 Đ'), ('Bớt được', '21.924 Đ')]),
      say=("Nhà cô Lành ở riêng công tơ với dãy trọ, bốn máy lạnh, em giả định tháng nào cũng tám trăm năm mươi số. "
           "Cô bớt gần hai mươi hai nghìn, chưa bằng một nửa số cô nhẩm.")),
 dict(k='chat', cap=('NHÀ 150 SỐ Ở QUÊ', 'BỚT 17 NGHÌN'), cols=CC, moc=True, chat=dict(ten='Mẹ của Đạt', tv='Ở quê', gio='20:45', mau=G_, msgs=[
        ('me', 'Mẹ ơi, tiền điện nhà mình kỳ này sao?'), ('Mẹ', 'Vẫn 150 số. Kỳ 10 mẹ trả 346 nghìn'), ('Mẹ', 'Kỳ 11 còn 329 nghìn')]),
      say=("Đạt nhắn hỏi mẹ ở quê, nhà chỉ dùng một trăm năm mươi số. Hóa đơn từ ba trăm bốn mươi sáu nghìn xuống ba trăm hai mươi chín nghìn, bớt chừng mười bảy nghìn. "
           "Điều này nghĩa là gì với túi tiền anh chị? Nhà dùng ít được bớt khoảng năm phần trăm, còn nhà cô Lành chưa tới một phần trăm.")),
 # ---- Chương 2
 D3('nh', (LANH, 'noi', 'worried'), (DAT, 'dienthoai', 'smile'), 'SÁNG THỨ HAI 28/12 · QUẦY GIAO DỊCH', ('"IN GIÚP CÔ', 'HAI TỜ HÓA ĐƠN KỲ 11"'),
    ("Sáng thứ Hai, Đạt được nghỉ ca, chở cô Lành ra quầy giao dịch, in lại hai tờ hóa đơn kỳ tháng Mười Một: một tờ nhà cô, một tờ dãy trọ. "
     "Người ở quầy khoanh bút vào dòng chữ nhỏ kẹp giữa, rồi đưa lại cho cô."), nv=True, ch='Chương 2 – Xấp giấy của cô Lành'),
 dict(k='giay', cap=('HÓA ĐƠN DÃY TRỌ, KỲ 11', '480 SỐ, 1,155 TRIỆU ĐỒNG'), cols=CC, moc=True, giay=dict(
        tieu_de='HÓA ĐƠN DÃY TRỌ 6 PHÒNG (VÍ DỤ GIẢ ĐỊNH)', so='Kỳ tháng 11/2026 · một công tơ tổng · em tính', dau='VÍ DỤ', dieu=[
        ('Điện cả dãy', '480 SỐ'), ('Tiền điện', '1.069.520 Đ'), ('Dòng chữ nhỏ', 'ĐÃ KHOANH BÚT'), ('Tổng phải trả', '1.155.082 Đ')]),
      say=("Dãy trọ có một công tơ tổng, mỗi phòng một công tơ phụ. Cả dãy bốn trăm tám mươi số, tổng phải trả một triệu một trăm năm mươi lăm nghìn đồng. "
           "Đèn sân với máy bơm thì chạy qua công tơ nhà cô.")),
 D3('cf', (DAT, 'noi', 'smile'), (LANH, 'noi', 'worried'), 'SÁNG THỨ HAI 28/12 · QUÁN CÀ PHÊ ĐẦU HẺM', ('"TỜ DANH SÁCH NÀY', 'CÔ CÒN GIỮ À?"'),
    ("Trên đường về, hai cô cháu ghé quán cà phê đầu hẻm. Xấp giấy rơi ra một tờ danh sách tám người thuê, cô chép tay từ đầu năm. "
     "Đạt đếm thử, đủ tám tên, sáu phòng. Cô chỉ cười, cất đi.")),
 dict(k='text', anh=QUAN, cap=('SÁU PHÒNG, TÁM NGƯỜI', 'MỘT CÔNG TƠ TỔNG'), cols=CC,
      say=("Sáu phòng chung một tờ hóa đơn. Cô Lành giữ tờ ấy, còn người thuê chỉ biết con số cô báo.")),
 dict(k='giay', cap=('TỜ GIẤY DÁN CỬA PHÒNG ĐẠT', 'ĐIỆN 3.500 ĐỒNG MỘT SỐ'), cols=CC, moc=True, giay=dict(
        tieu_de='THÔNG BÁO CÁC PHÒNG (TRUYỆN MINH HOẠ)', so='Cô Lành viết tay, dán từ đầu năm 2026', dau='DÁN CỬA', dieu=[
        ('Tiền điện', '3.500 Đ/SỐ'), ('Phòng Đạt tháng 11', '60 SỐ'), ('Đạt đã trả', '210.000 Đ')]),
      say=("Về tới cửa phòng, Đạt chỉ tờ giấy cô dán từ đầu năm: điện ba nghìn năm trăm đồng một số. "
           "Tháng Mười Một, cậu trả hai trăm mười nghìn cho sáu mươi số. Cô Lành nhìn tờ giấy, im lặng.")),
 D3('cf', (LANH, 'noi', 'worried'), (DAT, 'noi', 'worried'), 'SÁNG THỨ BA 29/12 · QUÁN CÀ PHÊ ĐẦU HẺM', ('TỜ GIẤY ẤY', 'CÔ CHƯA SỬA LẦN NÀO'),
    ("Sáng hôm sau, cô nói thật với Đạt: tờ giấy ấy dán từ đầu năm, cô chưa sửa lần nào. "
     "Đạt gật đầu, rồi hỏi nhỏ: vậy lần này giá giảm, tiền giảm nằm ở đâu hả cô? Cô khuấy ly cà phê đã nguội."), nguoc=True),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Lần trước: giá điện giảm 10% năm 2020', cap=('LẦN TRƯỚC: THÁNG 4 ĐẾN 6/2020', 'GIẢM 10% CHO BẬC 1 ĐẾN 4'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC · GIẢM GIÁ ĐIỆN SINH HOẠT 2020', so='Bộ Công Thương · 12/4/2020', dau='LẦN TRƯỚC', dieu=[
        ('Mức giảm', '10% ĐƠN GIÁ'), ('Bậc được giảm', 'BẬC 1 ĐẾN BẬC 4'), ('Thời gian', '3 THÁNG'), ('Hộ sinh hoạt bớt (ước)', 'KHOẢNG 2.900 TỶ')]),
      say=("Giá điện từng giảm một lần sâu hơn nhiều. Tháng Tư năm hai nghìn không trăm hai mươi, giữa mùa dịch, Bộ Công Thương giảm mười phần trăm giá điện sinh hoạt cho bốn bậc đầu. "
           "Ba tháng ấy, các gia đình ước bớt được hai nghìn chín trăm tỷ đồng.")),
 dict(k='text', anh=XE2, cap=('NĂM 2020: GIẢM TỚI SỐ 300', 'TỪ SỐ 301 GIÁ GIỮ NGUYÊN'), cols=CC,
      say=("Khi ấy phần điện từ số ba trăm lẻ một trở lên không được giảm. "
           "Bài học cho túi tiền: giảm giá điện có ngày hết hạn, và không chia đều cho mọi số điện.")),
 dict(k='checklist', anh=HCM, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: có ngày hết hạn', V_), ('Giống: bậc cao không được lợi', V_), ('Khác: nay đổi cả bảng bậc', G_), ('Khác: nay hạ giá bình quân', G_)],
      say=("Hai điểm giống: đều có ngày hết hạn, và những bậc cao nhất đều không được lợi. "
           "Hai điểm khác: năm hai nghìn không trăm hai mươi giữ nguyên các bậc, lần này viết lại cả bảng. Lần trước giảm thẳng vào bốn bậc đầu, lần này hạ giá bình quân chung.")),
 D3('pk', (LANH, 'noi', 'worried'), (DAT, 'noi', 'worried'), 'TỐI THỨ BA 29/12 · NHÀ CÔ LÀNH', ('BA CÂU HỎI', 'SAU LƯNG TỜ HÓA ĐƠN'),
    ("Tối đó, cô Lành lật mặt sau tờ hóa đơn, ghi ba câu hỏi. Dòng chữ nhỏ kẹp giữa thì liên quan gì? "
     "Danh sách tám người thì liên quan gì? Tờ giấy dán cửa thì liên quan gì?"), nguoc=True),
 # ---- Chương 4
 D3('vp', HUY, (LANH, 'noi', 'worried'), 'CHIỀU THỨ TƯ 30/12 · VĂN PHÒNG', ('"HÓA ĐƠN TỚI', 'NHÀ CÔ CÒN GIẢM KHÔNG?"'),
    ("Chiều thứ Tư, cô Lành với Đạt mang xấp giấy tới văn phòng em. Cô hỏi thẳng: hóa đơn tới, nhà cô còn được giảm không? "
     "Em ghép ba chi tiết theo đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, (LANH, 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG KẸP GIỮA', ('CHI TIẾT 1: THUẾ TRÊN HÓA ĐƠN', '8% TRỞ LẠI 10%'),
    ("Chi tiết một, dòng kẹp giữa là thuế giá trị gia tăng, khoản thuế cộng thêm vào tiền điện. "
     "Theo luật, điện chịu thuế mười phần trăm. Mấy năm nay điện nằm trong nhóm được giảm tạm, còn tám phần trăm; đợt gần nhất tính từ giữa năm hai nghìn không trăm hai mươi lăm. "
     "Mức giảm tạm hết hạn ngày ba mươi mốt tháng Mười Hai. Từ mùng một tháng Một, thuế trở lại mười phần trăm."), nguoc=True),
 dict(k='giay', cap=('KỲ THÁNG 12: 8% HAY 10%?', 'XEM DÒNG THUẾ TRÊN HÓA ĐƠN'), cols=CC, moc=True, giay=dict(
        tieu_de='THUẾ GIÁ TRỊ GIA TĂNG TRÊN TIỀN ĐIỆN', so='CV 20931/BTC-CST 22/12/2026, theo Thư Viện Pháp Luật 25/12/2026', dau='TIN THẬT', dieu=[
        ('Đến 31/12/2026', '8%'), ('Từ 1/1/2027', '10%'), ('Kỳ vắt qua hai năm', 'HỎI ĐIỆN LỰC')]),
      say=("Ngày hai mươi hai tháng Mười Hai, Bộ Tài chính đã có công văn: từ mùng một tháng Một, nhóm được giảm tạm trở lại mười phần trăm. "
           "Riêng điện dùng tháng Mười Hai mà sang tháng Một mới ra hóa đơn, thì tùy ngày chốt số và ngày lập hóa đơn. Anh chị nhìn thẳng dòng thuế, hoặc hỏi điện lực.")),
 dict(k='bars', anh=TOI, cap=('NHÀ CÔ LÀNH: GIẢM 22 NGHÌN', 'RỒI TĂNG 52 NGHÌN'), cols=CR, moc=True,
      top='CÙNG 850 SỐ, TỔNG TIỀN ĐÃ GỒM THUẾ, NGHÌN ĐỒNG · EM TÍNH THEO BẢNG GIÁ CAFEF 5/11/2026',
      bars=[('Kỳ tháng 10', 2842.02, V_, '2.842.020 Đ'), ('Kỳ tháng 11', 2820.096, G_, '2.820.096 Đ'), ('Khi thuế 10%', 2872.32, R_, '2.872.320 Đ')],
      say=("Vẫn từng ấy số điện, khi thuế là mười phần trăm, nhà cô trả hai triệu tám trăm bảy mươi hai nghìn, "
           "cao hơn cả lúc giá chưa giảm chừng ba mươi nghìn. Vậy hóa đơn nhà cô không còn được giảm nữa.")),
 dict(k='giay', cap=('NHÀ 150 SỐ VẪN CÒN LỢI', 'MỐC ĐỔI CHIỀU: GẦN 790 SỐ'), cols=CC, moc=True, giay=dict(
        tieu_de='SO VỚI HÓA ĐƠN KỲ THÁNG 10, CÙNG SỐ ĐIỆN', so='Em tính, đã gồm thuế: trước 8%, sau 10%', dau='EM TÍNH', dieu=[
        ('Nhà 150 số', 'VẪN BỚT 11 NGHÌN'), ('Nhà 300 số', 'VẪN BỚT 19 NGHÌN'), ('Nhà 850 số', 'THÊM 30 NGHÌN'), ('Mốc đổi chiều', 'KHOẢNG 788 SỐ')]),
      say=("Còn nhà mẹ của Đạt, một trăm năm mươi số, vẫn rẻ hơn tháng Mười chừng mười một nghìn. "
           "Em tính ra mốc đổi chiều ở gần bảy trăm chín mươi số. So với tháng Mười Một thì cùng số điện, nhà nào cũng trả thêm gần hai phần trăm. Còn so với tháng Mười, dưới mốc ấy vẫn có lợi.")),
 D3('vp', HUY, (DAT, 'noi', 'smile'), 'CHI TIẾT 2 · DANH SÁCH TÁM NGƯỜI', ('CHI TIẾT 2: CỨ 4 NGƯỜI THUÊ', 'ĐƯỢC TÍNH NHƯ MỘT HỘ'),
    ("Chi tiết hai, tờ danh sách tám người. Theo thông tư của Bộ Công Thương, chủ trọ khai số người ở thì cứ bốn người được tính như một hộ. "
     "Tám người là hai hộ. Mỗi bậc giá rộng gấp đôi, nên nhiều số điện được nằm ở bậc rẻ hơn. "
     "Hóa đơn dãy trọ đang tính đúng tám người. Khai thiếu thì mất phần bậc rẻ, tiền điện có thể đắt hơn.")),
 D3('vp', HUY, (LANH, 'noi', 'worried'), 'CHI TIẾT 3 · TỜ GIẤY DÁN CỬA', ('CHI TIẾT 3: TỔNG TIỀN THU', 'KHÔNG ĐƯỢC VƯỢT HÓA ĐƠN'),
    ("Chi tiết ba, tờ giấy dán cửa. Cùng thông tư ấy quy định: tổng tiền điện chủ nhà thu của người thuê không được vượt quá hóa đơn hằng tháng. "
     "Cô thu ba nghìn năm trăm đồng một số, cả dãy là một triệu sáu trăm tám mươi nghìn. Hóa đơn chỉ một triệu một trăm năm mươi lăm nghìn. "
     "Phần vượt khoảng năm trăm hai mươi lăm nghìn đồng một tháng."), nguoc=True),
 dict(k='giay', cap=('THU TIỀN ĐIỆN CAO HƠN QUY ĐỊNH', 'PHẠT 20 ĐẾN 30 TRIỆU ĐỒNG'), cols=CR, moc=True, giay=dict(
        tieu_de='CHỦ NHÀ MUA ĐIỆN GIÁ SINH HOẠT, THU CAO HƠN', so='NĐ 133/2026/NĐ-CP, Điều 13 · LuatVietnam 20/4/2026', dau='TIN THẬT', dieu=[
        ('Mức phạt', '20 ĐẾN 30 TRIỆU ĐỒNG'), ('Hiệu lực từ', '25/5/2026'), ('Tổng tiền được thu', 'TỐI ĐA BẰNG HÓA ĐƠN')]),
      say=("Từ ngày hai mươi lăm tháng Năm năm ngoái, chủ nhà mua điện giá sinh hoạt mà thu của người thuê cao hơn quy định, có thể bị phạt hai mươi đến ba mươi triệu đồng. "
           "Cô Lành giật mình: cô thu tròn số cho dễ nhớ, chưa từng đem so với hóa đơn.")),
 D3('vp', HUY, (DAT, 'noi', 'relief'), 'TRẢ LỜI ĐẠT · PHÒNG SỐ 4', ('PHÒNG ĐẠT: 210 NGHÌN', 'CÒN KHOẢNG 147 NGHÌN'),
    ("Vậy trả lời Đạt: có giảm, và phần lớn nằm ở tờ giấy dán cửa. "
     "Lấy hóa đơn chia đều theo số điện, kể cả khi thuế đã lên. "
     "Phòng Đạt chỉ còn chừng một trăm bốn mươi bảy nghìn, bớt gần sáu mươi ba nghìn so với đang trả.")),
 dict(k='text', anh=DEM, cap=('TÍNH CẢ THUẾ, GIÁ BÌNH QUÂN', 'CHỈ CÒN THẤP HƠN 4 ĐỒNG'), cols=CR,
      say=("Còn cô Lành thắc mắc phần giảm giá đi đâu. Tính cả thuế, giá bình quân mới chỉ thấp hơn hồi tháng Mười chừng bốn đồng một số. "
           "Nghĩa là gần hết phần giảm giá quay lại qua dòng thuế.")),
 # ---- Chương 5
 dict(k='giay', ch='Chương 5 – Thái Lan và ba con đường của cô Lành', cap=('THÁI LAN, THÁNG 1 ĐẾN 4/2027', 'NHÓM HỘ NHỎ GIỮ 3,86 BAHT'), cols=CC, moc=True, giay=dict(
        tieu_de='THÁI LAN · GIÁ ĐIỆN THÁNG 1 ĐẾN 4/2027', so='Đài PPTV (Thái Lan) 30/11/2026 · chưa gồm thuế', dau='THÁI LAN', dieu=[
        ('Hộ gia đình, cơ sở nhỏ', '3,86 BAHT/SỐ'), ('So với kỳ trước', 'GIỮ NGUYÊN'), ('Nhóm khách còn lại', '4,73 BAHT/SỐ')]),
      say=("Bên Thái Lan cũng công bố giá kiểu ấy. Bốn tháng đầu năm nay, hộ gia đình và cơ sở nhỏ bên đó giữ nguyên giá gần ba phẩy chín baht một số, chưa có thuế. "
           "Bảng giá trước thuế của Việt Nam, theo thông báo, áp dụng tới hết tháng Ba. Giá công bố chưa có thuế, nên anh chị xem số cuối cùng trên hóa đơn.")),
 dict(k='cards', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO DÃY TRỌ CÔ LÀNH'), cols=CC, moc=True,
      cards=[('CHIA THEO HÓA ĐƠN', 'Tổng tiền chia tổng số điện', 'Dán hóa đơn cho phòng xem'), ('KHAI ĐỦ SỐ NGƯỜI', 'Cứ 4 người là 1 hộ', 'Người vào ra thì báo lại'), ('PHÒNG TỰ KÝ MUA ĐIỆN', 'Hợp đồng trên 12 tháng', 'Đã đăng ký tạm trú')],
      say=("Một, lấy tổng tiền chia cho tổng số điện, rồi dán hóa đơn cho các phòng cùng xem. "
           "Hai, khai đủ số người, ai dọn vào dọn ra thì báo điện lực. "
           "Ba, người thuê hợp đồng trên mười hai tháng, đã đăng ký tạm trú, có thể tự ký mua điện.")),
 D3('nh', (LANH, 'noi', 'smile'), (DAT, 'noi', 'smile'), 'SÁNG THỨ NĂM 31/12 · QUẦY GIAO DỊCH', ('"TÁM NGƯỜI', 'CÔ KIỂM LẠI CHO ĐÚNG NHÉ"'),
    ("Sáng thứ Năm, ngày làm việc cuối năm, cô Lành quay lại quầy, mang theo tờ danh sách, nhờ kiểm lại đúng tám người đang ở, và hỏi luôn ngày lập hóa đơn kỳ tới."), nv=True, nguoc=True),
 dict(k='call', cap=('"KỲ TỚI MẸ NHÌN', 'DÒNG THUẾ GIÚP CON"'), cols=CC, moc=True, call=dict(ten='Mẹ của Đạt', phu='Đang gọi', mau=G_, loi=[
        'Mẹ xem dòng thuế nhé', 'Có nhỉnh hơn kỳ 11 một chút', 'Vẫn thấp hơn kỳ 10']),
      say=("Tối cuối năm, Đạt gọi về quê, dặn mẹ kỳ tới nhìn dòng thuế: khi thuế lên, nhà dùng ít trả nhỉnh hơn tháng Mười Một, nhưng vẫn thấp hơn tháng Mười.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=TOI, cap=('PHÉP THỬ 5 PHÚT', 'SỐ ĐIỆN TRÊN HÓA ĐƠN GẦN NHẤT'), cols=CC, moc=True,
      items=[('A. Đến 700 số một tháng', G_), ('B. Từ 701 đến 900 số', V_), ('C. Trên 900 số một tháng', R_)],
      say=("Phép thử cho nhà mình: lấy hóa đơn gần nhất, tìm số điện cả tháng. "
           "Khi thuế lên lại, ai cũng trả nhỉnh hơn tháng Mười Một. Còn so với tháng Mười: A, đến bảy trăm số, vẫn thấp hơn. B, từ bảy trăm lẻ một đến chín trăm số, vùng giáp ranh, phải tính từng đồng. "
           "C, trên chín trăm số, trả cao hơn cả lúc chưa giảm giá. Ở trọ thì xem thêm: chủ nhà đang thu bao nhiêu một số.")),
 dict(k='checklist', anh=XE, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ HÓA ĐƠN THÁNG MỘT'), cols=CC, moc=True,
      items=[('Dòng thuế và ngày lập hóa đơn', V_), ('Giá điện sau 31/3/2027', V_), ('Số người đã khai ở dãy trọ', V_)],
      say=("Ba điều nên theo dõi. Một, dòng thuế và ngày lập hóa đơn. Hai, giá điện sau ngày ba mươi mốt tháng Ba, tới nay em chưa thấy ai công bố nên không đoán. "
           "Ba, số người đã khai, nếu nhà mình cho thuê hay đi thuê.")),
 D3('pk', (LANH, 'noi', 'relief'), (DAT, 'noi', 'smile'), 'KẾT · CHIỀU MÙNG 1/1 · NHÀ CÔ LÀNH', ('TỜ GIẤY CŨ ĐƯỢC GỠ', 'HÓA ĐƠN DÁN THAY VÀO'),
    ("Chiều mùng một, cô Lành gỡ tờ giấy cũ, dán tờ hóa đơn lên cửa từng phòng. "
     "Cô nhắn cả dãy: từ kỳ này, hóa đơn bao nhiêu, cô thu bấy nhiêu."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'SỐ ĐIỆN NHÀ ANH CHỊ'), cols=CC,
      say=("Hóa đơn gần nhất, nhà anh chị dùng bao nhiêu số điện? A, đến bảy trăm. B, từ bảy trăm lẻ một đến chín trăm. Hay C, trên chín trăm? "
           "Còn nếu đang ở trọ, chủ nhà thu anh chị bao nhiêu đồng một số?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Giá Điện 2.204 Xuống 2.160 Đồng, Hóa Đơn Vẫn Có Thể Tăng?'
MT = ("Giá điện bình quân từ 1/11/2026 giảm từ 2.204 xuống khoảng 2.160 đồng/kWh (chưa gồm thuế), áp dụng đến hết 31/3/2027. Vậy sao hóa đơn có nhà bớt, có nhà lại có thể tăng? "
      "Cô Lành, 58 tuổi, có 6 phòng trọ ở Bình Dương cũ, và Đạt, công nhân thuê phòng số 4, cùng mở xấp giấy điện ra tính. Ba chi tiết, một lần trước (năm 2020) và một phép thử 5 phút. "
      "Số điện, số người của nhà cô Lành, dãy trọ và nhà mẹ Đạt là ví dụ giả định để minh hoạ cách tính.\n\n"
      "Nguồn số liệu:\n"
      "• Tuổi Trẻ 9/5/2025: giá bán lẻ điện bình quân 2.204,06 đồng/kWh từ 10/5/2025; Nhân Dân 1/11/2026: mức giảm khoảng 2% áp dụng đến hết 31/3/2027\n"
      "• Báo Văn Hoá 2/11/2026: giá bình quân 2.159,9037 đồng/kWh; cách tính tiền điện cho người thuê trọ theo Thông tư 60/2025/TT-BCT\n"
      "• CafeF 5/11/2026; VCCI 2/11/2026: biểu giá sinh hoạt 6 bậc cũ, 5 bậc mới, hóa đơn so sánh theo số điện\n"
      "• LuatVietnam 4/12/2025: Thông tư 60/2025/TT-BCT (hiệu lực 2/12/2025) – người thuê nhà\n"
      "• LuatVietnam 20/4/2026: Nghị định 133/2026/NĐ-CP (hiệu lực 25/5/2026) – xử phạt trong lĩnh vực điện lực\n"
      "• LuatVietnam 20/10/2025 (công văn 15881/BTC-CST); Nhân Dân 17/6/2025; Dân trí, Tiền Phong, Thư Viện Pháp Luật 25/12/2026 (tóm tắt công văn 20931/BTC-CST ngày 22/12/2026); Man 4/12/2026: Luật 48/2024/QH15, Nghị quyết 204/2025/QH15. Các văn bản này nói theo nhóm hàng hóa, dịch vụ; phần áp vào tiền điện là em suy ra: điện chịu mức chung theo luật và không nằm trong danh sách loại trừ\n"
      "• Lần trước – Bộ Công Thương 12/4/2020: hỗ trợ giá điện tháng 4, 5, 6 năm 2020\n"
      "• Thái Lan – PPTV 30/11/2026: giá điện tháng 1–4/2027, chưa gồm thuế\n"
      "• Em tự tính: tiền điện từng bậc nhân số điện, ra tổng tiền phải trả; so cùng một số điện giữa các kỳ hóa đơn; tiền điện từng phòng chia đều theo số điện của phòng. Mốc A/B/C là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-02', gio_goi_y='12:00', gio='12:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 2/1 12:00 đã đủ thì chuyển 3/1 12:00 (kiểm lại trước khi đăng: có văn bản gia hạn giảm 2% thuế GTGT sang 2027 không – nếu có phải sửa chương 4; có đổi giá điện không)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá điện', 'tiền điện', 'giá điện giảm 2%', 'giá điện 5 bậc', 'cách tính tiền điện', 'giá điện sinh hoạt 2027', 'hóa đơn tiền điện', 'tiền điện phòng trọ', 'giá điện nhà trọ', 'chứng khoán Huy Nguyễn'],
    bia_hook=['TRƯỚC 2.204Đ', 'NAY 2.160Đ'], badge='1 SỐ ĐIỆN, BÌNH QUÂN', bia_anh=HCM,
    bia_hook_b=['ĐIỆN GIẢM 2%', 'HÓA ĐƠN TĂNG?'], badge_b='NHÀ MÌNH BAO NHIÊU SỐ?',
    bia_hook_c=['BẬC 1: 1.901Đ', 'BẬC 5: 3.844Đ'], badge_c='GIÁ ĐIỆN TỪ 1/11/2026',
    reel_hook='GIÁ ĐIỆN GIẢM 44 ĐỒNG MỖI SỐ|HÓA ĐƠN NHÀ MÌNH BỚT BAO NHIÊU???',
    fb_post=("Giá điện bình quân giảm từ 2.204 xuống khoảng 2.160 đồng một số từ 1/11/2026, nhưng hóa đơn mỗi nhà một kiểu.\n"
             "👉 Cô Lành có 6 phòng trọ, nhẩm nhà mình bớt 57 nghìn – hóa đơn chỉ bớt 22 nghìn. Vì sao?\n👉 Đạt thuê phòng số 4: giá điện giảm, phòng trọ có giảm không?\n"
             "Ba chi tiết và một phép thử 5 phút cho hóa đơn nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: GIÁ ĐIỆN 2.204 XUỐNG 2.160 ĐỒNG – HOÁ ĐƠN NHÀ CÔ LÀNH (NV1 27/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ntp = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ntp, len(S)))
    print('ảnh thật File:', sum(1 for c in S if str(c.get('anh', '')).startswith('File:')))
    from collections import defaultdict
    bc = defaultdict(int)
    for c in S:
        if c['k'] == '3d': bc[c['set']] += len(c['say'].split())
    print('bối cảnh 3D:', {k: '%.1f%%' % (100 * v / t3) for k, v in bc.items()}, '| số bối cảnh', len(bc))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
