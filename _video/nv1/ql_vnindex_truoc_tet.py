# -*- coding: utf-8 -*-
# NV1 23/12/2026 – VIDEO DÀI kênh chính "VN-Index Trước Tết: 10 Năm, 8 Lần Tăng, 2 Lần Giảm – Vì Sao?" (KEY CH2812TT, lô 20261223_0105, đăng thứ Hai 28/12/2026 20:00)
# SỐ TỰ TÍNH (em tự tính từ giá đóng cửa VN-Index): giá ngày 12/2015–11/2023 tải 23/12/2026 từ API đồ thị công khai Entrade (services.entrade.com.vn) và VNDirect (dchart-api.vndirect.com.vn);
#   Entrade thiếu 21/1–4/2/2021 nên đoạn đó lấy VNDirect; từ 12/2023 dùng data/c/VNINDEX.bin (lib.daily) – hai nguồn khớp từng phiên 12/2023–12/2025.
#   Kiểm chéo: 28/1/2021 đóng cửa 1.023,94, phiên trước 1.097,17 => −73,23 điểm, −6,67% (khớp VnExpress 28/1/2021); 13/2/2018 1.059,73 (Báo Đầu tư 13/2/2018); 19/1/2023 1.108,08 (SGGP 19/1/2023).
#   Giống 2 khác 2: 28/12/2020 -> 9/2/2021 = 43 ngày; 28/12/2026 -> phiên cuối DỰ KIẾN 3/2/2027 (khối nhà nước nghỉ từ 4/2, VTC 26/11/2026) = 37 ngày => cả hai hơn 5 tuần.
# Ngày Tết (mùng 1 tháng Giêng) tính bằng thuật toán âm lịch Việt Nam (Hồ Ngọc Đức, múi giờ +7) và đối chiếu lịch đã biết:
#   28/1/2017 · 16/2/2018 · 5/2/2019 · 25/1/2020 · 12/2/2021 · 1/2/2022 · 22/1/2023 · 10/2/2024 · 29/1/2025 · 17/2/2026 · 6/2/2027 (VTC News 26/11/2026: thứ Bảy 6/2/2027).
# Cách đo mỗi năm Y (2016–2025): từ phiên cuối cùng ≤ 28/12/Y tới phiên cuối cùng trước Tết năm Y+1 (bảng MUA bên dưới, em tự tính lại trong script).
#   Kết quả: 8 năm tăng, 2 năm giảm (Tết 2022 −1,03%; Tết 2025 −0,79%). Mạnh nhất Tết 2023 +9,10% (1.015,66 -> 1.108,08). Trung bình +3,94%.
#   Trung vị 10 mùa +4,00% (≈ trung bình), 5/10 mùa ≥ trung bình => KHÔNG nói 'trung bình bị kéo lệch'; chỉ nói từng mùa lệch xa: từ −1,03% tới +9,10%, 10 mùa là quá ít để gọi là quy luật.
#   Tiền vào phiên đầu tiên từ 15/1 tới phiên cuối trước Tết: 6 tăng, 4 giảm, trung bình +0,79%; sâu nhất Tết 2021 −6,64% (1.194,20 -> 1.114,93).
#   Có ít nhất một phiên đóng cửa thấp hơn mức ngày 28/12: 6/10 năm (Tết 2019, 2020, 2021, 2022, 2023, 2025); sâu nhất 28/1/2021 −6,18% so với 28/12/2020.
#   VN-Index cả năm 2020: 960,99 -> 1.103,87 = +14,87%; năm 2026 tính tới 22/12: 1.784,49 -> 1.619,59 = −9,24%.
#   Quy ra 30 triệu: +9,10% = +2,73 tr; −6,64% = −1,99 tr; −6,18% = −1,85 tr; trung bình +3,94% = +1,18 tr.
# Nguồn báo:
#  - VnExpress International 28/1/2021 "VN-Index sees historic losing session": VN-Index mất 73,23 điểm (6,67%) còn 1.023, phiên giảm tệ nhất kể từ khi có giao dịch năm 2001;
#    mở cửa đã mất 55 điểm sau khi có 2 ca Covid-19 lây trong cộng đồng đầu tiên sau 2 tháng, chiều giảm thêm khi công bố thêm 82 ca.
#  - VTC News 26/11/2026 08:00 "Tết Nguyên đán 2027 là ngày nào": mùng 1 Tết Đinh Mùi là thứ Bảy 6/2/2027; khối nhà nước nghỉ 7 ngày 4/2 – 10/2/2027.
# Anh Hiếu (29, nhân viên kinh doanh TP.HCM), chị Vy (chị gái, giữ tiền nhà), thưởng 30 triệu chi ngày 15/1/2027, danh sách chi Tết 12 triệu là ví dụ giả định.
# KHÔNG nói "quỹ chốt sổ / tái cơ cấu ETF" (không có nguồn) – video chỉ nói "em không có số về chuyện đó".
import os, sys, json, datetime
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261223_0105'
KEY = 'CH2812TT'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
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

# ---- số tự tính: giá đóng cửa VN-Index [năm, Tết, phiên ≤28/12, đóng cửa, phiên cuối trước Tết, đóng cửa, phiên đầu từ 15/1, đóng cửa, phiên thấp nhất trong khoảng, đóng cửa]
MUA = [
 (2016, '2017-01-28', '2016-12-28', 663.50, '2017-01-25', 697.28, '2017-01-16', 677.94, '2016-12-28', 663.50),
 (2017, '2018-02-16', '2017-12-28', 976.72, '2018-02-13', 1059.73, '2018-01-15', 1063.47, '2017-12-28', 976.72),
 (2018, '2019-02-05', '2018-12-28', 892.54, '2019-02-01', 908.67, '2019-01-15', 909.68, '2019-01-03', 878.22),
 (2019, '2020-01-25', '2019-12-27', 963.51, '2020-01-22', 991.46, '2020-01-15', 967.56, '2020-01-08', 948.98),
 (2020, '2021-02-12', '2020-12-28', 1091.33, '2021-02-09', 1114.93, '2021-01-15', 1194.20, '2021-01-28', 1023.94),
 (2021, '2022-02-01', '2021-12-28', 1494.39, '2022-01-28', 1478.96, '2022-01-17', 1452.84, '2022-01-18', 1438.94),
 (2022, '2023-01-22', '2022-12-28', 1015.66, '2023-01-19', 1108.08, '2023-01-16', 1066.68, '2022-12-30', 1007.09),
 (2023, '2024-02-10', '2023-12-28', 1128.93, '2024-02-07', 1198.53, '2024-01-15', 1154.12, '2023-12-28', 1128.93),
 (2024, '2025-01-29', '2024-12-27', 1275.14, '2025-01-24', 1265.05, '2025-01-15', 1236.18, '2025-01-14', 1229.07),
 (2025, '2026-02-17', '2025-12-26', 1729.80, '2026-02-13', 1824.09, '2026-01-15', 1864.80, '2025-12-26', 1729.80)]
_D = {r[0]: r[4] / 100 for r in lib.daily('VNINDEX')}
for m in MUA:   # kiểm chéo với data repo (từ 12/2023)
    for d, v in ((m[2], m[3]), (m[4], m[5]), (m[6], m[7]), (m[8], m[9])):
        if d in _D: assert abs(_D[d] - v) < 0.02, (d, v, _D[d])
    assert datetime.date.fromisoformat(m[4]) < datetime.date.fromisoformat(m[1]) <= datetime.date.fromisoformat(m[4]) + datetime.timedelta(days=12)
R = [(m[5] / m[3] - 1) * 100 for m in MUA]; R15 = [(m[5] / m[7] - 1) * 100 for m in MUA]; DD = [(m[9] / m[3] - 1) * 100 for m in MUA]
TANG = sum(r > 0 for r in R); TB = sum(R) / 10; TB8 = sum(sorted(R)[:-2]) / 8; TOP2 = sum(sorted(R)[-2:]) / sum(R) * 100
T15 = sum(r > 0 for r in R15); TB15 = sum(R15) / 10; NDD = sum(d < 0 for d in DD)
assert (TANG, round(TB, 2), round(TB8, 2), T15, round(TB15, 2), NDD) == (8, 3.94, 2.72, 6, 0.79, 6), (TANG, TB, TB8, T15, TB15, NDD)
assert round(min(R15), 2) == -6.64 and round(min(DD), 2) == -6.18 and round(max(R), 2) == 9.10
assert datetime.date(2026, 12, 28).weekday() == 0 and datetime.date(2020, 12, 28).weekday() == 0 and datetime.date(2026, 12, 23).weekday() == 2

# ---- nến tuần (thứ Hai, mở, cao, thấp, đóng, khối lượng) – gộp từ giá ngày như lib.weekly
W21 = [["2020-11-30", 1011.82, 1025.17, 988.71, 1021.49, 2494701410], ["2020-12-07", 1024.34, 1045.96, 1022.14, 1045.96, 2509752550], ["2020-12-14", 1048.97, 1068.56, 1048.97, 1067.46, 2878741960], ["2020-12-21", 1071.62, 1094.09, 1046.89, 1084.42, 3377967200], ["2020-12-28", 1094.37, 1108.83, 1083.9, 1103.87, 2402661280], ["2021-01-04", 1113.77, 1176.33, 1113.59, 1167.69, 3627965900], ["2021-01-11", 1176.47, 1200.82, 1175.0, 1194.2, 3690446600], ["2021-01-18", 1198.79, 1200.85, 1098.05, 1166.78, 3819882000], ["2021-01-25", 1164.2, 1172.18, 998.33, 1056.61, 3596569400], ["2021-02-01", 1062.13, 1126.91, 1029.36, 1126.91, 2709384300], ["2021-02-08", 1127.06, 1127.06, 1075.1, 1114.93, 1125569600], ["2021-02-15", 1127.46, 1178.18, 1127.46, 1173.5, 1643587800], ["2021-02-22", 1173.57, 1185.58, 1148.88, 1168.47, 2736714600], ["2021-03-01", 1176.93, 1196.16, 1155.6, 1168.69, 2908766200]]
W23 = [["2022-11-28", 979.68, 1080.01, 979.48, 1080.01, 5209513346], ["2022-12-05", 1090.97, 1099.45, 1034.92, 1051.81, 4897661002], ["2022-12-12", 1059.55, 1065.16, 1026.3, 1052.48, 3669406830], ["2022-12-19", 1053.91, 1065.59, 1005.43, 1020.34, 3466353307], ["2022-12-26", 1019.66, 1021.96, 983.67, 1007.09, 2182694854], ["2023-01-02", 1011.39, 1065.58, 1011.38, 1051.44, 2196941413], ["2023-01-09", 1058.28, 1066.39, 1045.75, 1060.17, 2178962195], ["2023-01-16", 1062.27, 1111.72, 1057.87, 1108.08, 2133622468], ["2023-01-23", 1114.15, 1124.3, 1111.41, 1117.1, 571796047], ["2023-01-30", 1117.66, 1118.46, 1070.46, 1077.15, 3478828707], ["2023-02-06", 1072.53, 1092.12, 1054.08, 1055.3, 2280406291], ["2023-02-13", 1050.99, 1062.25, 1031.7, 1059.31, 2276691437], ["2023-02-20", 1059.74, 1095.1, 1030.58, 1039.56, 3087505252], ["2023-02-27", 1029.55, 1043.8, 1013.37, 1024.77, 2053180065]]
W25 = [["2024-11-25", 1229.39, 1250.92, 1229.02, 1250.46, 21218032], ["2024-12-02", 1255.73, 1276.1, 1238.49, 1270.14, 28110065], ["2024-12-09", 1271.46, 1277.69, 1260.48, 1262.57, 24692388], ["2024-12-16", 1264.03, 1267.1, 1249.39, 1257.5, 23853127], ["2024-12-23", 1262.45, 1283.09, 1253.78, 1275.14, 27218399], ["2024-12-30", 1273.75, 1274.15, 1254.59, 1254.59, 17364400], ["2025-01-06", 1254.79, 1260.37, 1230.48, 1230.48, 21534013], ["2025-01-13", 1226.66, 1249.11, 1220.87, 1249.11, 19076864], ["2025-01-20", 1250.03, 1265.38, 1242.53, 1265.05, 21273575], ["2025-02-03", 1259.09, 1279.35, 1249.78, 1275.2, 27100978], ["2025-02-10", 1272.27, 1280.6, 1263.11, 1276.08, 28396232], ["2025-02-17", 1277.12, 1296.75, 1272.19, 1296.75, 34880917], ["2025-02-24", 1298.39, 1309.97, 1294.69, 1305.36, 39446879]]
def _w(L, d): return [r[0] for r in L].index(d)
CH23 = {'sym': 'VNITET23W', 'tf': 'W', 'weeks': len(W23), 'end_off': 0, 'circles': [
    [_w(W23, '2022-12-26'), 1015.66, '28/12/2022: 1.015,66', 0.6], [_w(W23, '2023-01-16'), 1108.08, '19/1/2023, trước Tết: 1.108,08', 1.6]]}
CH25 = {'sym': 'VNITET25W', 'tf': 'W', 'weeks': len(W25), 'end_off': 0, 'circles': [
    [_w(W25, '2024-12-23'), 1275.14, '27/12/2024: 1.275,14', 0.6], [_w(W25, '2025-01-20'), 1265.05, '24/1/2025, trước Tết: 1.265,05', 1.6]]}
CH21 = {'sym': 'VNITET21W', 'tf': 'W', 'weeks': len(W21), 'end_off': 0, 'circles': [
    [_w(W21, '2020-12-28'), 1091.33, '28/12/2020: 1.091,33', 0.6], [_w(W21, '2021-01-25'), 1023.94, '28/1/2021: 1.023,94, giảm 6,67%', 1.6],
    [_w(W21, '2021-02-08'), 1114.93, '9/2/2021, trước Tết: 1.114,93', 2.6]]}

HIEU = 'cuong'; VY = 'linh'
F_HOSE = 'File:Sở GDCK TPHCM (HOSE).JPG'; F_XE = 'File:Lascar Ho Chi Minh City - The capital of motorbikes (4607953274).jpg'
F_BLUE = 'File:Saigon at Blue Hour.jpg'; F_DEM = 'File:Ho Chi Minh City skyline at night 12-10-2024 1.jpg'
F_AN = 'File:Saigon Street Corner Dining (at noon).jpg'; F_TD = 'File:Thu Duc skyline at night 07-11-2024.jpg'; F_SK = 'File:Ho Chi Minh City Skyline.jpg'
S = [
 dict(k='noti', ch='Mở đầu', cap=('THƯỞNG TẾT 30 TRIỆU', 'CHI NGÀY 15/1'), cols=CC, noti=dict(gio='18:05', ngay='Thứ Tư 23/12', items=[
        ('Email', 'Phòng nhân sự', 'Thưởng Tết: 30.000.000 đ · chi ngày 15/1/2027', G_),
        ('Video', 'Kênh lạ', '"Trước Tết mùa nào chứng khoán cũng tăng"', V_)]),
      say=("Thưởng Tết năm nay về, anh chị định để số tiền ấy ở đâu? "
           "Chiều thứ Tư, anh Hiếu, hai mươi chín tuổi, nhân viên kinh doanh ở Thành phố Hồ Chí Minh, nhận email công ty: thưởng Tết ba mươi triệu đồng, chi ngày mười lăm tháng Một. "
           "Anh vừa mở tài khoản chứng khoán được hai tuần. Tối đó, anh xem một video: trước Tết, mùa nào chứng khoán cũng tăng.")),
 D3('cf', (HIEU, 'dienthoai', 'smile'), (VY, 'noi', 'worried'), 'TRƯA THỨ NĂM · QUÁN CÀ PHÊ VỈA HÈ', ('"MÙA NÀO CŨNG TĂNG', 'THẬT KHÔNG EM?"'),
    ("Trưa thứ Năm, ở quán cà phê vỉa hè gần công ty, anh Hiếu kể với chị Vy, chị gái anh, người giữ tiền chung của cả nhà. "
     "Anh định chuyển hết ba mươi triệu vào tài khoản ngay ngày nhận thưởng, để đón sóng trước Tết. Sóng là một đợt giá lên liền mấy tuần; đón sóng là mua trước khi giá lên. "
     "Chị Vy chỉ hỏi: ai đã đếm xem mùa nào cũng tăng thật chưa?")),
 dict(k='hook', label='VN-Index trước Tết 2023', cap=('TRƯỚC TẾT 2023: +9,1%', 'MẠNH NHẤT TRONG 10 NĂM'), cols=CC, moc=True, chart=CH23, anh2=HCM,
      say=("Em đã đếm lại các mùa trước Tết bằng giá đóng cửa, tức giá chốt cuối mỗi ngày giao dịch. "
           "Tám mùa tăng, hai mùa giảm. Mùa tăng mạnh nhất em để trên màn hình.")),
 dict(k='text', anh=F_HOSE, cap=('8 LẦN TĂNG, 2 LẦN GIẢM', 'ĐO CÁCH KHÁC THÌ SAO?'), cols=CR, moc=True,
      say=("Và đây là cú lật. Tám lần tăng nghe như chắc ăn, nhưng em đo thêm vài cách khác, con số đổi hẳn. "
           "Cuối phim có phép thử năm phút về mức lỗ anh chị chịu được.")),
 dict(k='checklist', anh=HCM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Ngày chi thưởng trên email', V_), ('2. Chữ nhỏ ở góc video', V_), ('3. Tờ giấy chị Vy dán tủ lạnh', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, ngày chi thưởng ghi trong email công ty. "
           "Hai, một dòng chữ nhỏ ở góc video mà anh Hiếu đã xem. Ba, tờ giấy chị Vy dán trên cửa tủ lạnh.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Mười mùa trước Tết, em đếm lại', cap=('TỪ PHIÊN GẦN 28/12', 'TỚI PHIÊN CUỐI TRƯỚC TẾT'), cols=CC, moc=True, giay=dict(
        tieu_de='CÁCH EM ĐO (EM TỰ TÍNH)', so='Giá đóng cửa VN-Index · 10 mùa: Tết 2017 – Tết 2026', dau='EM TÍNH', dieu=[
        ('Điểm đầu', 'PHIÊN CUỐI, TRƯỚC HOẶC ĐÚNG 28/12'), ('Điểm cuối', 'PHIÊN CUỐI TRƯỚC MÙNG 1 TẾT'), ('Ngày Tết', 'THEO ÂM LỊCH TỪNG NĂM')]),
      say=("VN-Index là chỉ số chung của sàn Thành phố Hồ Chí Minh, như nhiệt kế đo cả chợ. Phiên là một ngày giao dịch. "
           "Em đo từ phiên gần cuối tháng Mười Hai tới phiên cuối cùng trước Tết, ngày Tết tính theo âm lịch từng năm.")),
 dict(k='giay', cap=('NGÀY TẾT 10 NĂM', 'SỚM NHẤT 25/1, MUỘN NHẤT 17/2'), cols=CC, moc=True, giay=dict(
        tieu_de='MÙNG 1 TẾT TỪNG NĂM', so='Em tính theo âm lịch Việt Nam · Tết 2027: VTC News 26/11/2026', dau='EM TÍNH', dieu=[
        ('2017 · 2018 · 2019', '28/1 · 16/2 · 5/2'), ('2020 · 2021 · 2022', '25/1 · 12/2 · 1/2'), ('2023 · 2024 · 2025 · 2026', '22/1 · 10/2 · 29/1 · 17/2')]),
      say=("Tết mỗi năm rơi một ngày khác, em ghi đủ trên màn hình. Tết sắp tới, theo VTC News, là thứ Bảy, sáu tháng Hai.")),
 dict(k='giay', cap=('MẠNH NHẤT: TĂNG 9,1%', 'YẾU NHẤT: GIẢM 1%'), cols=CC, moc=True, giay=dict(
        tieu_de='10 MÙA TRƯỚC TẾT (EM TỰ TÍNH)', so='Từ phiên gần 28/12 tới phiên cuối trước Tết', dau='EM TÍNH', dieu=[
        ('Số mùa tăng / giảm', '8 TĂNG · 2 GIẢM'), ('Mạnh nhất: trước Tết 2023', 'TĂNG 9,10%'), ('Hai mùa giảm: Tết 2022, 2025', 'GIẢM 1,03% VÀ 0,79%')]),
      say=("Mùa mạnh nhất tăng hơn chín phần trăm. Hai mùa giảm đều giảm nhẹ, khoảng một phần trăm trở xuống.")),
 dict(k='hook', label='VN-Index trước Tết 2025', cap=('27/12/2024: 1.275,14', 'TRƯỚC TẾT 2025: 1.265,05'), cols=CR, moc=True, chart=CH25, anh2=HCM,
      say=("Đây là một trong hai mùa giảm, Tết đầu năm nay. Ai vào cuối tháng Mười Hai, tới phiên cuối trước Tết vẫn lỗ nhẹ; hai mức điểm ghi trên màn hình. "
           "Mỗi cây nến là một tuần: thân nến từ giá mở tới giá đóng, râu là mức cao nhất và thấp nhất trong tuần.")),
 dict(k='noti', cap=('"8 TĂNG, 2 GIẢM', 'VẪN NGHIÊNG VỀ TĂNG"'), cols=CC, moc=True, noti=dict(gio='21:30', ngay='Thứ Sáu 25/12', items=[
        ('Ghi chú', 'Anh Hiếu', 'Đếm lại 10 mùa: 8 tăng, 2 giảm, vẫn nghiêng về tăng', V_)]),
      say=("Tối thứ Sáu, anh Hiếu xem lại bảng em đếm, rồi ghi vào điện thoại: tám tăng, hai giảm, vẫn nghiêng về tăng. "
           "Anh chưa biết, với chính túi tiền của anh, bảng số ấy còn kể một chuyện khác.")),
 dict(k='giay', cap=('TRUNG BÌNH 10 MÙA', 'GẦN 4% (EM TỰ TÍNH)'), cols=CC, moc=True, giay=dict(
        tieu_de='QUY RA 30 TRIỆU (EM TỰ TÍNH)', so='Chưa trừ phí, thuế · không phải dự đoán', dau='EM TÍNH', dieu=[
        ('Trung bình 10 mùa: 3,94%', 'KHOẢNG 1,2 TRIỆU'), ('Như mùa mạnh nhất: 9,10%', 'KHOẢNG 2,7 TRIỆU'), ('Như mùa Tết 2022', 'MẤT KHOẢNG 300 NGHÌN')]),
      say=("Cộng mười mùa chia đều, trung bình mỗi mùa tăng gần bốn phần trăm. "
           "Điều này nghĩa là gì với túi tiền anh chị? Ba mươi triệu, nếu đúng mức trung bình, thêm khoảng một triệu hai trăm nghìn đồng. "
           "Nghe hấp dẫn. Nhưng mùa tới anh Hiếu đâu có mua đúng con số trung bình.")),
 dict(k='noti', cap=('"QUỸ CHỐT SỔ"?', 'EM KHÔNG CÓ SỐ, EM KHÔNG NÓI'), cols=CC, moc=True, noti=dict(gio='22:10', ngay='Thứ Năm 24/12', items=[
        ('Bình luận', 'Dưới video anh Hiếu xem', '"Sóng cuối năm là do quỹ chốt sổ"', V_)]),
      say=("Dưới video kia, có người bình luận: sóng cuối năm là do các quỹ chốt sổ. Em không có số liệu công bố về chuyện đó, nên em không nói, chỉ nói điều giá đóng cửa đã ghi lại.")),
 D3('nh', (VY, 'noi', 'smile'), (HIEU, 'dienthoai', 'worried'), 'SÁNG THỨ BẢY · QUẦY GIAO DỊCH', ('"BÁN RA THÌ BAO LÂU', 'TIỀN VỀ HẢ CHỊ?"'),
    ("Sáng thứ Bảy, chị Vy ra ngân hàng tái tục sổ tiết kiệm chung của nhà, tức gửi tiếp một kỳ hạn mới. Anh Hiếu đi cùng. "
     "Anh hỏi cô nhân viên: bán chứng khoán thì bao lâu tiền về? "
     "Cô bảo tiền bán không về ngay trong ngày, phải chờ vài ngày làm việc, anh hỏi kỹ bên công ty chứng khoán."), nv=True),
 D3('nh', (VY, 'noi', 'worried'), (HIEU, 'noi', 'worried'), 'SÁNG THỨ BẢY · QUẦY GIAO DỊCH', ('"DỊP TẾT SÀN', 'CŨNG NGHỈ ĐẤY EM"'),
    ("Chị Vy nhắc thêm: dịp Tết, sàn chứng khoán cũng nghỉ giao dịch nhiều ngày, ai cần tiền giữa chừng thì phải tính trước. "
     "Anh Hiếu im lặng. Anh chưa từng nghĩ tới chuyện rút tiền ra."), nguoc=True, nv=True),
 dict(k='chat', cap=('"EM ĐỌC DÒNG CHỮ NHỎ', 'Ở GÓC VIDEO CHƯA?"'), cols=CC, moc=True, chat=dict(ten='Chị Vy', tv='Đang hoạt động', gio='11:40', mau=G_, msgs=[
        ('Chị Vy', 'Cái video hôm trước em gửi chị xem lại rồi'),
        ('Chị Vy', 'Em đọc dòng chữ nhỏ ở góc chưa?'),
        ('me', 'Dòng nào chị?')]),
      say=("Gần trưa, chị Vy nhắn: chị đã xem cái video, em đọc dòng chữ nhỏ ở góc màn hình chưa?")),
 dict(k='text', anh=F_BLUE, cap=('TRONG MƯỜI MÙA ẤY', 'CÓ MỘT MÙA ĐÁNG NHỚ'), cols=CC, moc=True,
      say=("Trong mười mùa ấy, có một mùa đáng nhớ hơn cả.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Lần trước: trước Tết năm 2021', cap=('28/1/2021: MẤT 73,23 ĐIỂM', 'GIẢM 6,67% TRONG MỘT PHIÊN'), cols=CR, moc=True, giay=dict(
        tieu_de='TIN CŨ · 28/1/2021', so='Tóm tắt theo VnExpress International 28/1/2021', dau='LẦN TRƯỚC', dieu=[
        ('VN-Index mất trong một phiên', '73,23 ĐIỂM, 6,67%'), ('Đóng cửa', 'QUANH 1.023 ĐIỂM'), ('Lý do báo nêu', 'COVID-19 TRỞ LẠI CỘNG ĐỒNG')]),
      say=("Lần trước là mùa trước Tết năm hai nghìn không trăm hai mươi mốt. Ngày hai mươi tám tháng Một năm ấy, hai tuần trước Tết, VN-Index mất bảy mươi ba phẩy hai điểm trong một phiên. "
           "VnExpress gọi đó là phiên giảm tệ nhất từ trước tới khi đó. Lý do báo nêu: dịch Covid quay lại lây trong cộng đồng.")),
 dict(k='hook', label='VN-Index trước Tết 2021', cap=('28/1/2021: TỤT CÒN 1.023,94', 'TRƯỚC TẾT: LÊN LẠI 1.114,93'), cols=CR, moc=True, chart=CH21, anh2=HCM,
      say=("Cây nến tuần cuối tháng Một ấy có râu dưới rất dài, tức trong tuần có lúc chỉ số tụt rất sâu rồi mới kéo lên. "
           "Tới phiên cuối trước Tết, chỉ số đã lên lại. Tính cả mùa, vẫn tăng khoảng hai phần trăm.")),
 dict(k='checklist', anh=HCM, cap=('TẾT 2021 VÀ TẾT 2027', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: Tết rơi vào tháng Hai', V_), ('Giống: 28/12 tới Tết hơn 5 tuần', V_), ('Khác: năm 2020 tăng, 2026 giảm', G_), ('Khác: 1/2021 có dịch bùng lại', R_)],
      say=("Hai điểm giống: cả hai lần Tết đều rơi vào tháng Hai, và từ cuối tháng Mười Hai tới phiên cuối trước Tết đều hơn năm tuần; năm nay là theo lịch nghỉ dự kiến. "
           "Hai điểm khác. Năm hai nghìn không trăm hai mươi, VN-Index tăng khoảng mười lăm phần trăm; năm nay, tới ngày hai mươi hai tháng Mười Hai, giảm hơn chín phần trăm. "
           "Và tháng Một năm ấy có dịch bùng lại.")),
 dict(k='call', cap=('"TỐI NAY VỀ SỚM', 'CHỊ CÓ BA CÂU"'), cols=CC, moc=True, call=dict(ten='Chị Vy', phu='Đang gọi', mau=G_, loi=[
        'Chị vừa viết thêm lên tờ giấy', 'Tối nay em về sớm nhé', 'Chị có ba câu muốn hỏi']),
      say=("Chiều thứ Bảy, chị Vy viết thêm mấy dòng lên tờ giấy trên tủ lạnh, rồi gọi em trai về sớm.")),
 D3('pk', (VY, 'noi', 'worried'), (HIEU, 'noi', 'worried'), 'TỐI THỨ BẢY · NHÀ CHỊ VY', ('"EM TRẢ LỜI CHỊ', 'BA CÂU THÔI"'),
    ("Tối thứ Bảy, chị Vy hỏi ba câu. Một, tiền về giữa tháng Một thì còn kịp sóng không? "
     "Hai, mùa nào cũng tăng có thật không? Ba, sát Tết nhà cần tiền thì sao? Anh Hiếu hẹn sáng Chủ nhật đi hỏi cho rõ.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (HIEU, 'noi', 'worried'), 'SÁNG CHỦ NHẬT · VĂN PHÒNG', ('"MÙA NÀO CŨNG TĂNG', 'SAO CHỊ EM KHÔNG TIN?"'),
    ("Sáng Chủ nhật, anh Hiếu ghé em. Câu tám lần tăng, hai lần giảm, em đã đếm. "
     "Ba câu của chị Vy, em ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 dict(k='chat', cap=('"HỎI XONG', 'NHỚ KỂ CHỊ NGHE"'), cols=CC, moc=True, chat=dict(ten='Chị Vy', tv='Đang hoạt động', gio='09:05', mau=G_, msgs=[
        ('Chị Vy', 'Ba câu của chị em hỏi chưa?'),
        ('me', 'Em đang ngồi với anh Huy'),
        ('Chị Vy', 'Hỏi xong nhớ kể chị nghe')]),
      say=("Chín giờ sáng, chị Vy nhắn hỏi em trai đã hỏi ba câu chưa. Anh Hiếu trả lời đang ngồi với em, hỏi xong sẽ kể chị nghe.")),
 D3('vp', ('huy', 'chitay', 'smile'), (HIEU, 'noi', 'worried'), 'CHI TIẾT 1 · NGÀY CHI THƯỞNG TRÊN EMAIL', ('CHI TIẾT 1: TIỀN VÀO TỪ 15/1', '6 NĂM TĂNG, 4 NĂM GIẢM'),
    ("Chi tiết một, ngày chi thưởng trên email: mười lăm tháng Một, muộn hơn cuối tháng Mười Hai gần ba tuần. "
     "Em đo lại mười năm, từ phiên đầu tiên kể từ ngày mười lăm tháng Một tới phiên cuối trước Tết. "
     "Sáu năm tăng, bốn năm giảm. Trung bình chỉ tăng chưa tới một phần trăm, em tự tính."), nguoc=True),
 dict(k='bars', anh=HCM, cap=('TIỀN VÀO 15/1 TỚI TRƯỚC TẾT', 'NĂM XẤU NHẤT: TẾT 2021'), cols=CR, moc=True,
      top='VN-INDEX TỪ PHIÊN ĐẦU TIÊN KỂ TỪ 15/1 TỚI PHIÊN CUỐI TRƯỚC TẾT · EM TỰ TÍNH TỪ GIÁ ĐÓNG CỬA',
      bars=[('TB 10 năm', 0.79, V_, 'TĂNG 0,79%'), ('Tết 2026', -2.18, R_, 'GIẢM 2,18%'), ('Tết 2021', -6.64, R_, 'GIẢM 6,64%')],
      say=("Năm xấu nhất chính là mùa Tết năm hai nghìn không trăm hai mươi mốt em vừa kể: vào ngày mười lăm tháng Một, tới trước Tết mất gần sáu phẩy sáu phần trăm. "
           "Với ba mươi triệu, là gần hai triệu đồng. Tết vừa rồi cũng giảm khoảng hai phần trăm.")),
 D3('vp', ('huy', 'chitay', 'smile'), (HIEU, 'noi', 'worried'), 'CHI TIẾT 2 · CHỮ NHỎ Ở GÓC VIDEO', ('CHI TIẾT 2: CHỮ "TRUNG BÌNH"', 'MỖI MÙA LỆCH RẤT XA'),
    ("Chi tiết hai, dòng chữ nhỏ ở góc video: tính trung bình. Trung bình là cộng tất cả rồi chia đều, nên nó che mất từng mùa riêng lẻ. "
     "Trung bình gần bốn phần trăm, nhưng từng mùa lệch rất xa, từ giảm khoảng một phần trăm tới tăng hơn chín phần trăm. "
     "Mười mùa là quá ít để gọi là quy luật."), nguoc=True),
 dict(k='giay', cap=('TỪ GIẢM 1% TỚI TĂNG 9,1%', 'MỖI MÙA LỆCH RẤT XA'), cols=CC, moc=True, giay=dict(
        tieu_de='MỨC TĂNG GIẢM TỪNG MÙA (EM TỰ TÍNH)', so='Từ phiên gần 28/12 tới phiên cuối trước Tết', dau='EM TÍNH', dieu=[
        ('Mạnh nhất: Tết 2023', 'TĂNG 9,10%'), ('Trung bình 10 mùa', 'TĂNG 3,94%'), ('Yếu nhất: Tết 2022', 'GIẢM 1,03%')]),
      say=("Điều này nghĩa là gì với túi tiền anh chị? Với ba mươi triệu, mùa tốt nhất thêm khoảng hai triệu bảy trăm nghìn, mùa xấu nhất mất khoảng ba trăm nghìn. "
           "Con số trung bình không cho biết mùa tới rơi vào đâu.")),
 D3('vp', ('huy', 'chitay', 'smile'), (HIEU, 'noi', 'worried'), 'CHI TIẾT 3 · TỜ GIẤY TRÊN TỦ LẠNH', ('CHI TIẾT 3: 12 TRIỆU CHI TẾT', '6/10 NĂM CÓ LÚC DƯỚI MỨC ĐẦU'),
    ("Chi tiết ba, tờ giấy trên tủ lạnh: danh sách chi Tết chị Vy ghi tay, quà biếu ông bà, lì xì, sửa mái hiên, mười hai triệu, lấy từ thưởng của anh Hiếu. "
     "Tức là có mười hai triệu phải rút ra trước Tết. "
     "Em đếm lại: sáu trong mười năm, có ít nhất một phiên chỉ số đóng cửa thấp hơn mức ngày hai mươi tám tháng Mười Hai."), nguoc=True),
 dict(k='giay', cap=('LÚC THẤP NHẤT GIỮA CHỪNG', 'SO VỚI MỨC NGÀY 28/12'), cols=CR, moc=True, giay=dict(
        tieu_de='PHIÊN THẤP NHẤT TRONG MÙA (EM TỰ TÍNH)', so='Giá đóng cửa VN-Index so với phiên gần 28/12', dau='EM TÍNH', dieu=[
        ('Mùa Tết 2025', 'GIẢM 3,61%'), ('Mùa Tết 2022', 'GIẢM 3,71%'), ('Mùa Tết 2021 (28/1/2021)', 'GIẢM 6,18%')]),
      say=("Sâu nhất là ngày hai mươi tám tháng Một năm hai nghìn không trăm hai mươi mốt, thấp hơn mức hai mươi tám tháng Mười Hai khoảng sáu phẩy hai phần trăm. "
           "Ai phải rút tiền đúng lúc ấy để tiêu Tết, phải bán ở mức lỗ, dù cuối mùa chỉ số vẫn lên lại.")),
 D3('vp', ('huy', 'chitay', 'smile'), (HIEU, 'noi', 'relief'), 'TRẢ LỜI BA CÂU CỦA CHỊ VY', ('TIỀN 15/1: SÓNG ĐÃ CHẠY', 'TIỀN TIÊU TẾT: ĐỂ RIÊNG'),
    ("Vậy em trả lời thẳng ba câu. Tiền về ngày mười lăm tháng Một thì mười năm chỉ có sáu năm còn tăng, trung bình chưa tới một phần trăm. "
     "Mùa nào cũng tăng là không đúng: tám trên mười, và mỗi mùa lệch rất xa. "
     "Còn tiền phải tiêu Tết, để trong chứng khoán thì có thể phải bán đúng lúc thấp. Tết sắp tới thế nào, em không đoán.")),
 dict(k='text', anh=F_DEM, cap=('CÁC LẦN TRƯỚC ĐÃ XẢY RA', 'KHÔNG PHẢI LỜI ĐOÁN'), cols=CC, moc=True,
      say=("Tất cả số em vừa đọc là chuyện các lần trước đã xảy ra. Mười mùa là quá ít để gọi là quy luật; em không gợi ý mua hay bán từ hôm nay.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho ba mươi triệu', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO TIỀN THƯỞNG TẾT'), cols=CC, moc=True,
      cards=[('ĐỂ YÊN TỚI SAU TẾT', 'Gửi kỳ hạn ngắn', 'Qua Tết mới tính'), ('TÁCH HAI PHẦN', '12 triệu tiêu Tết để riêng', 'Phần còn lại mới đầu tư'), ('BỎ CẢ 30 TRIỆU', 'Vào ngay ngày 15/1', 'Có thể phải bán lúc thấp')],
      say=("Ba con đường, em không chọn thay anh Hiếu. Một, để yên cả khoản thưởng, qua Tết mới tính. "
           "Hai, mười hai triệu tiêu Tết để riêng, phần còn lại mới tính chuyện đầu tư. Ba, bỏ cả ba mươi triệu vào ngay, chấp nhận có thể phải bán lúc thấp.")),
 dict(k='text', anh=F_TD, cap=('MỘT KHOẢN TIỀN', 'HAI CÔNG VIỆC KHÁC NHAU'), cols=CC, moc=True,
      say=("Một khoản thưởng đang phải làm hai việc: lo Tết cho cả nhà, và thử sức với chứng khoán.")),
 dict(k='chat', cap=('"TỜ GIẤY TRÊN TỦ LẠNH', 'CHỊ ĐỂ NGUYÊN NHÉ"'), cols=CC, moc=True, chat=dict(ten='Chị Vy', tv='Đang hoạt động', gio='11:20', mau=G_, msgs=[
        ('me', 'Em tính lại rồi chị ạ'),
        ('Chị Vy', 'Tờ giấy chị để nguyên nhé'),
        ('me', 'Tối nay em về mình ngồi chốt')]),
      say=("Gần trưa Chủ nhật, anh Hiếu nhắn chị: em tính lại rồi. Chị Vy dặn tờ giấy trên tủ lạnh để nguyên, tối hai chị em ngồi chốt.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'SỤT 10% TRƯỚC TẾT THÌ SAO?'), cols=CC, moc=True,
      items=[('A. Để yên, 1 năm nữa mới cần', G_), ('B. Khó chịu, phải bớt chi Tết', V_), ('C. Phải bán để có tiền tiêu', R_)],
      say=("Phép thử cho nhà mình. Giả sử số tiền định bỏ vào chứng khoán sụt mười phần trăm ngay trước Tết, mốc em tự đặt, không phải dự đoán. "
           "A, vẫn để yên, vì một năm nữa mới cần. B, khó chịu, phải bớt chi Tết. C, phải bán ra để có tiền tiêu Tết.")),
 dict(k='checklist', anh=HCM, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KHI CHUYỂN TIỀN THƯỞNG'), cols=CC, moc=True,
      items=[('Danh sách chi Tết cần bao nhiêu', V_), ('Mức lỗ chịu được, tính ra tiền', V_), ('Lịch nghỉ giao dịch dịp Tết', V_)],
      say=("Ba điều nên theo dõi. Một, danh sách chi Tết cần bao nhiêu, cần ngày nào. "
           "Hai, mức lỗ chịu được, tính ra tiền chứ không ra phần trăm. Ba, lịch nghỉ giao dịch dịp Tết.")),
 dict(k='text', anh=F_SK, cap=('TỐI CHỦ NHẬT', 'HAI CHỊ EM NGỒI CHỐT'), cols=CC, moc=True,
      say=("Tối Chủ nhật, thành phố đã treo đèn đón năm mới.")),
 D3('pk', (HIEU, 'noi', 'relief'), (VY, 'noi', 'smile'), 'KẾT · TỐI CHỦ NHẬT · NHÀ CHỊ VY', ('12 TRIỆU ĐỂ TIÊU TẾT', 'PHẦN CÒN LẠI TỰ SOI PHÉP THỬ'),
    ("Anh Hiếu viết thêm một dòng lên tờ giấy trên tủ lạnh: mười hai triệu tiền Tết, không đụng vào. "
     "Phần còn lại, anh nói sẽ tự làm phép thử trước, rồi mới quyết. Chị Vy gật đầu, gỡ cái nam châm, kẹp tờ giấy chặt hơn."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'NẾU SỤT 10% TRƯỚC TẾT'), cols=CC,
      say=("Nếu số tiền anh chị định bỏ vào sụt mười phần trăm ngay trước Tết, anh chị ở đâu? "
           "A, vẫn để yên. B, khó chịu, bớt chi Tết. Hay C, phải bán ra để có tiền tiêu Tết?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'VN-Index Trước Tết: 10 Năm 8 Lần Tăng, 2 Lần Giảm – Có Chắc?'
MT = ("VN-Index trước Tết: em đếm lại 10 mùa gần nhất (Tết 2017 – Tết 2026), đo từ phiên gần ngày 28/12 tới phiên cuối cùng trước mùng 1 Tết: 8 lần tăng, 2 lần giảm. "
      "Vậy \"mùa nào cũng tăng\" có thật không, tiền thưởng Tết về giữa tháng Một thì sao, và nếu sát Tết cần rút tiền thì sao? "
      "Anh Hiếu, 29 tuổi, nhân viên kinh doanh ở TP.HCM, mới mở tài khoản chứng khoán, định đem 30 triệu thưởng Tết vào tài khoản; chị Vy, chị gái anh, giữ tiền chung của nhà. "
      "Ba chi tiết, một lần trước (trước Tết 2021) và một phép thử 5 phút về mức lỗ chịu được. Anh Hiếu, chị Vy, khoản thưởng 30 triệu chi ngày 15/1 và các khoản chi trong nhà là ví dụ giả định. "
      "Video chỉ kể các lần trước đã xảy ra gì; không dự đoán Tết 2027, không khuyên mua hay bán.\n\n"
      "Nguồn số liệu:\n"
      "• Em tự tính từ giá đóng cửa VN-Index: giá ngày 12/2015 – 11/2023 lấy từ API đồ thị công khai Entrade và VNDirect (đoạn 21/1 – 4/2/2021 Entrade thiếu, dùng VNDirect), "
      "từ 12/2023 dùng dữ liệu giá của kênh; hai nguồn khớp nhau ở các phiên trùng. Mỗi năm: từ phiên cuối cùng trước hoặc đúng 28/12 tới phiên cuối cùng trước mùng 1 Tết năm sau.\n"
      "• Ngày mùng 1 Tết em tính theo âm lịch Việt Nam: 28/1/2017, 16/2/2018, 5/2/2019, 25/1/2020, 12/2/2021, 1/2/2022, 22/1/2023, 10/2/2024, 29/1/2025, 17/2/2026. "
      "VTC News 26/11/2026: mùng 1 Tết Đinh Mùi là thứ Bảy 6/2/2027.\n"
      "• Kết quả (em tự tính): Tết 2017 +5,09% · Tết 2018 +8,50% · Tết 2019 +1,81% · Tết 2020 +2,90% · Tết 2021 +2,16% · Tết 2022 −1,03% · Tết 2023 +9,10% (1.015,66 lên 1.108,08) · "
      "Tết 2024 +6,17% · Tết 2025 −0,79% (1.275,14 xuống 1.265,05) · Tết 2026 +5,45%. Trung bình 10 mùa +3,94%; trung vị khoảng +4,00%. Mười mùa là quá ít để gọi là quy luật.\n"
      "• Các phép đo khác trong phim (tiền vào từ giữa tháng Một; phiên thấp nhất giữa mùa so với ngày 28/12) em tự tính cùng nguồn giá, cùng cách lấy giá đóng cửa.\n"
      "• Lần trước – VnExpress International 28/1/2021: VN-Index mất 73,23 điểm (6,67%) trong một phiên, phiên giảm tệ nhất từ trước tới khi đó, sau khi Covid-19 quay lại lây trong cộng đồng.\n"
      "• Đối chiếu giá đóng cửa với báo: Báo Đầu tư 13/2/2018 (VN-Index 1.059,73 phiên cuối trước Tết 2018); SGGP 19/1/2023 (1.108,08 phiên cuối trước Tết 2023); VnExpress 28/1/2021 (quanh 1.023).\n"
      "• VN-Index cả năm 2020: từ 960,99 lên 1.103,87 (+14,87%); năm 2026 tính tới 22/12: từ 1.784,49 xuống 1.619,59 (−9,24%) – em tự tính.\n"
      "• Quy ra 30 triệu (em tự tính, chưa trừ phí, thuế): +3,94% ≈ 1,18 triệu; +9,10% ≈ 2,73 triệu. Mốc 10% trong phép thử là mốc tự đặt để soi.\n\n"
      "Tin vĩ mô, chứng khoán cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-28', gio_goi_y='20:00', gio='20:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 28/12 đã đủ thì chuyển 29/12 20:00 (số 10 mùa là số lịch sử, không đổi; câu "năm nay tới 22/12 giảm hơn 9%" giữ nguyên vì ghi rõ ngày)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['VN-Index trước Tết', 'chứng khoán trước Tết', 'sóng trước Tết', 'chứng khoán Tết 2027', 'thưởng Tết đầu tư chứng khoán', 'VN-Index 10 năm', 'sóng cuối năm', 'Santa rally Việt Nam', 'mới mở tài khoản chứng khoán', 'chứng khoán Huy Nguyễn'],
    bia_hook=['8 MÙA TĂNG', '2 MÙA GIẢM???'], badge='10 MÙA TRƯỚC TẾT', bia_anh=HCM,
    bia_hook_b=['THƯỞNG TẾT', 'ĐỂ ĐÂU???'], badge_b='VN-INDEX TẾT 2017-2026',
    bia_hook_c=['28/1/2021', 'MẤT 6,67%???'], badge_c='MỘT PHIÊN TRƯỚC TẾT',
    reel_hook='VN-INDEX TRƯỚC TẾT|8 LẦN TĂNG, 2 LẦN GIẢM???',
    fb_post=("VN-Index trước Tết: em đếm lại 10 mùa (Tết 2017 – Tết 2026), từ phiên gần 28/12 tới phiên cuối trước Tết – 8 lần tăng, 2 lần giảm (em tự tính từ giá đóng cửa).\n"
             "👉 \"Mùa nào cũng tăng\" – thật không?\n👉 Thưởng Tết về giữa tháng Một thì sao?\n👉 28/1/2021: một phiên mất 6,67% (VnExpress)\n"
             "Ba chi tiết và một phép thử 5 phút về mức lỗ chịu được.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: VN-INDEX TRƯỚC TẾT 10 NĂM (NV1 23/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
_pf = LO + '/px_tuan.json'
try: PX = json.load(open(_pf, encoding='utf-8'))
except Exception: PX = {}
PX['VNITET21W'] = W21[::-1]; PX['VNITET23W'] = W23[::-1]; PX['VNITET25W'] = W25[::-1]   # engine: mới nhất trước; tên riêng để không đè VNINDEXW của video khác trong lô
json.dump(PX, open(_pf, 'w', encoding='utf-8'))
if __name__ == '__main__':
    print('MÙA: tăng %d/10, TB %.2f%%, bỏ 2 mạnh nhất %.2f%%, 2 mạnh nhất chiếm %.1f%% | từ 15/1: tăng %d, TB %.2f%%, min %.2f%% | có phiên dưới mức 28/12: %d, sâu nhất %.2f%%' % (
        TANG, TB, TB8, TOP2, T15, TB15, min(R15), NDD, min(DD)))
    print('từng mùa:', ['%d %+.2f' % (m[0] + 1, r) for m, r in zip(MUA, R)])
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ntp = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ntp, len(S)))
    from collections import defaultdict
    bc = defaultdict(int)
    for c in S:
        if c['k'] == '3d': bc[c['set']] += len(c['say'].split())
    print('bối cảnh 3D:', {k: '%.1f%%' % (100 * v / t3) for k, v in bc.items()}, '| số bối cảnh', len(bc))
    print('nến:', [(c['chart']['sym'], c['chart']['weeks'], c['chart']['circles']) for c in S if c.get('chart')])
    print('ảnh thật:', sum(1 for c in S if str(c.get('anh', '')).startswith('File:')))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
