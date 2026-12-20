# -*- coding: utf-8 -*-
# NV1 20/12/2026 – VIDEO DÀI kênh chính "CÚ SẬP chạm túi tiền": LẠM PHÁT 2008 (KEY CH2112KH, lô 20261220_0104, đăng thứ Hai 21/12/2026 17:00)
# Nguồn (đã mở trang gốc 20/12/2026):
#  - VnEconomy 26/6/2008 13:13 (Tổng cục Thống kê): CPI tháng 6/2008 tăng 26,8% so với tháng 6/2007; so tháng 5 +2,14%.
#  - Báo cáo Chính phủ tình hình KT-XH tháng 6 và 6 tháng 2008 (ngày 29/6/2008, chinhphu.vn): lãi huy động phổ biến 17–17,5%/năm (NHTM nhà nước), 17,5–18% (NHTM cổ phần);
#    lương thực tháng 6/2008 tăng 59,44% so với tháng 12/2007.
#  - VnExpress 19/11/2008 09:46 "Ngân hàng chịu thua 'thượng đế'": cuối tháng 6/2008 một số NH trả "trên dưới 19% một năm", chủ yếu kỳ hạn 6–12 tháng; một khách gửi giữa tháng 7
#    500 triệu kỳ hạn 6 tháng lãi 19%; tất toán trước hạn "chỉ khoảng 3% một năm" (lãi không kỳ hạn). Trần cho vay trước đó 21%, nay 18%.
#  - VnExpress 5/5/2008 17:37: từ 29/4/2008 các NH nâng lãi huy động VND lên 12%/năm cho kỳ hạn từ 6 tháng trở lên.
#  - Tạp chí Công Thương 6/1/2009: lãi cơ bản 12% -> 14% ngày 11/6/2008, rồi hạ 13, 12, 11%; lãi huy động lúc viết (đầu 1/2009) phổ biến 10–11%/năm.
#  - VnExpress 12/1/2009 "10 sự kiện kinh tế 2008": CPI đỉnh 28,32% tháng 8; cả năm 19,89% (12/2008 so 12/2007), cao nhất hơn 10 năm; lãi cơ bản lên 14%, 3 tháng cuối năm hạ 5 lần;
#    VN-Index mở năm 921,07 điểm, cuối năm quanh 300, mất gần 70%; vàng kỷ lục 19,5 triệu đồng/lượng.
#  - VnEconomy 25/12/2008 + Báo cáo Chính phủ KT-XH năm 2008 (chinhphu.vn): CPI 12/2008 so 12/2007 +19,89%; bình quân 2008 so 2007 +22,97%; lương thực 12/2008 so 12/2007 +43,25%;
#    chỉ số giá vàng 12/2008 so 12/2007 +6,83%. CPI tháng 10, 11, 12/2008 so tháng trước: −0,19%, −0,76%, −0,68%. VOV 30/12/2008: năm 2008 giá xăng dầu giảm 10 lần.
#  - Tổng cục Thống kê (nso.gov.vn) 29/5/2009 + Báo cáo Chính phủ KT-XH 5 tháng 2009: CPI tháng 5/2009 tăng 5,58% so với tháng 5/2008.
#  - VTC News 23/3/2018: VN-Index lập đỉnh 1.170,67 điểm ngày 12/3/2007. VnExpress 30/12/2009: đáy 235,5 điểm ngày 24/2/2009.
#  - Nến tuần VN-Index 10/2006–6/2009: tải giá ngày từ API đồ thị công khai Entrade (services.entrade.com.vn) ngày 20/12/2026, gộp tuần như lib.weekly (repo data/c/VNINDEX.bin chỉ có từ 12/2023).
#  - Nay: Thị trường Tài chính Tiền tệ 3/12/2026 + Báo Pháp luật (doanhnhan) 3/12/2026 (Cục Thống kê): CPI 11/2026 −1,41% so tháng trước, +3,14% so cùng kỳ, bình quân 11 tháng +4,44%;
#    xăng −21,50% (tháng); chỉ số giá vàng so cùng kỳ −8,92%. VietnamBiz 1/12 và 18/12/2026 10:58: 4 NH quốc doanh 12 tháng TẠI QUẦY 5,4% (bảng 5,90% của Thời báo Tài chính là bảng sống 20/12 không ghi kênh – không dùng). Trực tuyến: Báo Nghệ An + Báo Lâm Đồng 2/12/2026: 3/4 NH 6,8%, Agribank 5,4%; VietnamBiz 18/12: Agribank online tối đa 6,8% => phim chỉ nói 'có nơi 6,8%'.
# Em tự tính: sổ 100 tr lãi 12% 12 tháng (5/5/2008–5/5/2009) -> 112 tr; chia 1,0558 -> 106,08 tr sức mua => lãi thật khoảng 6 tr (≈ 6,1%; xấp xỉ 12 − 5,58 = 6,42 điểm);
#   6/2008: 19 − 26,8 = −7,8 điểm; 17 − 26,8 = −9,8; lương 3 tr ÷ 1,1989 = 2,50 tr (mất khoảng 1/6 sức mua);
#   VN-Index 235,5 / 1.170,67 = 20,1% -> 100 tr theo chỉ số còn khoảng 20 tr (mất khoảng 80%); nay 5,4 − 3,14 = 2,26 điểm;
#   chuyển sổ tháng 7/2008 (giả định): mất 2 tháng lãi 12% (2 tr) chỉ còn 3% (0,5 tr) = −1,5 tr; 6 tháng 19% thay 12% = +3,5 tr; 4 tháng cuối gửi lại 10–11% thay 12% = −0,3 đến −0,7 tr => thêm chưa tới 2 tr.
# Bác Toàn (63, công nhân cơ khí về hưu, Hà Nội), cháu Vy (22), chú Thắng là nhân vật hư cấu; sổ 100 triệu gửi 5/5/2008 lãi 12%, lương 3 triệu đứng yên 12/2007–12/2008 là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261220_0104'
KEY = 'CH2112KH'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

# ---- nến tuần VN-Index 2/10/2006 – 29/6/2009 (mới nhất cuối), [thứ Hai, mở, cao, thấp, đóng, khối lượng]
WK = [["2006-10-02",530,546,530,536,12081780],["2006-10-09",538,538,525,526,10137600],["2006-10-16",527,528,518,528,10908120],["2006-10-23",526,526,521,521,7303380],["2006-10-30",518,523,505,514,7553930],["2006-11-06",514,537,514,531,8841610],["2006-11-13",534,574,534,574,15060360],["2006-11-20",590,666,584,666,20916700],["2006-11-27",688,688,616,631,18134020],["2006-12-04",639,696,639,696,14143610],["2006-12-11",722,776,717,776,29090240],["2006-12-18",790,816,744,744,29568690],["2006-12-25",718,762,718,752,23996900],["2007-01-01",751,819,741,819,20741160],["2007-01-08",840,915,825,915,35332210],["2007-01-15",942,1024,942,1023,38030760],["2007-01-22",1044,1050,967,975,38973880],["2007-01-29",977,1075,977,1075,40258450],["2007-02-05",1091,1096,1010,1031,39268420],["2007-02-12",1041,1083,1041,1083,26725290],["2007-02-26",1121,1174,1121,1148,45802610],["2007-03-05",1165,1169,1132,1156,40873750],["2007-03-12",1179,1179,1066,1110,43302000],["2007-03-19",1152,1152,1091,1091,39968750],["2007-03-26",1085,1091,999,1071,34051530],["2007-04-02",1059,1062,1027,1034,24101440],["2007-04-09",1041,1045,1013,1013,17325670],["2007-04-16",998,1015,966,969,23957670],["2007-04-23",941,941,904,924,12169060],["2007-04-30",933,947,933,947,9897620],["2007-05-07",969,1040,969,1040,24021410],["2007-05-14",1062,1069,1039,1067,25933270],["2007-05-21",1078,1128,1074,1090,32199140],["2007-05-28",1113,1113,1077,1077,26664470],["2007-06-04",1074,1074,1039,1057,28778330],["2007-06-11",1042,1051,1034,1048,26804200],["2007-06-18",1046,1051,1031,1034,28595530],["2007-06-25",1048,1064,1021,1025,21683470],["2007-07-02",1016,1016,975,1011,24399280],["2007-07-09",1004,1033,1004,1016,21639170],["2007-07-16",1005,1005,980,981,20244050],["2007-07-23",982,984,940,940,16388930],["2007-07-30",928,932,893,893,20024330],["2007-08-06",893,942,884,936,20848210],["2007-08-13",916,923,886,888,17239170],["2007-08-20",876,905,875,905,25815110],["2007-08-27",911,911,894,908,25464330],["2007-09-03",920,939,920,934,24904840],["2007-09-10",933,933,920,930,27624090],["2007-09-17",932,965,932,959,38250450],["2007-09-24",968,1047,968,1047,60070620],["2007-10-01",1073,1108,1073,1082,70735480],["2007-10-08",1085,1111,1085,1105,61783770],["2007-10-15",1104,1107,1078,1097,59898210],["2007-10-22",1092,1103,1075,1092,52517740],["2007-10-29",1078,1079,1064,1067,56811820],["2007-11-05",1045,1055,1011,1018,57647810],["2007-11-12",1012,1015,974,998,55815270],["2007-11-19",996,999,964,976,35482000],["2007-11-26",982,999,972,972,38956270],["2007-12-03",978,993,970,975,37476900],["2007-12-10",967,968,922,922,32258400],["2007-12-17",919,949,910,935,34641160],["2007-12-24",934,935,916,927,27546720],["2007-12-31",926,926,903,903,13803940],["2008-01-07",900,900,850,861,35402330],["2008-01-14",859,862,808,847,40946640],["2008-01-21",839,839,763,776,35207050],["2008-01-28",782,860,776,860,49347040],["2008-02-11",857,857,814,816,25694950],["2008-02-18",785,786,678,687,51322100],["2008-02-25",706,715,662,663,49642580],["2008-03-03",646,646,580,640,42357960],["2008-03-10",668,669,632,644,66411880],["2008-03-17",623,624,546,546,55518100],["2008-03-24",525,525,495,513,40102790],["2008-03-31",517,533,517,533,5898280],["2008-04-07",541,552,537,539,52442120],["2008-04-14",531,540,523,537,26737560],["2008-04-21",535,535,514,516,26645500],["2008-04-28",515,524,514,522,17304600],["2008-05-05",523,524,500,500,22665460],["2008-05-12",493,493,459,460,13071960],["2008-05-19",454,456,428,428,14384050],["2008-05-26",422,422,414,414,4150740],["2008-06-02",408,408,384,384,6163750],["2008-06-09",380,380,368,373,28321480],["2008-06-16",376,389,364,366,51283810],["2008-06-23",367,393,367,393,43541680],["2008-06-30",395,441,395,440,46173780],["2008-07-07",448,457,426,457,76489940],["2008-07-14",466,493,466,483,89771730],["2008-07-21",473,473,427,429,48842500],["2008-07-28",426,451,426,447,68924190],["2008-08-04",439,447,429,444,67109410],["2008-08-11",455,489,454,489,82023740],["2008-08-18",504.14,537,498,527,126026710],["2008-08-25",545,576,531,539,129499900],["2008-09-01",553,559,547,547,64488310],["2008-09-08",528,542,475,476,118359010],["2008-09-15",470,493,417,439,91032420],["2008-09-22",460,490,453,484,96285660],["2008-09-29",477,487,448,452,65049910],["2008-10-06",437,437,379,379,73806030],["2008-10-13",378,400,371,383,67673750],["2008-10-20",377,380,345,345,58785510],["2008-10-27",329,347,314,347,74094420],["2008-11-03",349,388,344,366,93479440],["2008-11-10",368,372,335,352,66545320],["2008-11-17",347,349,315,319,56900470],["2008-11-24",323,323,304,315,54612480],["2008-12-01",313,317,299,300,44455210],["2008-12-08",292,300,284,300,43524020],["2008-12-15",308,310,293,307,52206970],["2008-12-22",314,315,299,304,44675640],["2008-12-29",306,319,306,313.34,39620660],["2009-01-05",308.77,322.59,308.25,313.4,53432630],["2009-01-12",311.24,312.65,304.01,306.12,32443480],["2009-01-19",305.89,306.38,300.02,303.21,23025050],["2009-02-02",301.12,301.29,277.06,281.63,32627810],["2009-02-09",285.55,287.83,274.21,274.51,32384580],["2009-02-16",274.86,274.91,250.54,252.57,42660040],["2009-02-23",247.04,247.64,234.66,245.74,50149650],["2009-03-02",244.23,249.69,240.96,245.7,39300470],["2009-03-09",246.99,258.42,246.52,251.44,68695820],["2009-03-16",252.68,276.81,252.45,266.62,105760990],["2009-03-23",264.86,292.9,260.16,287.41,122724130],["2009-03-30",281.44,310.3,276.6,310.3,133048810],["2009-04-06",313.7,328.5,309.8,325.1,156991520],["2009-04-13",334.43,347.8,329.3,334.1,247572970],["2009-04-20",334.1,334.1,304.5,309.9,152076790],["2009-04-27",315.6,321.6,310.4,321.6,67004840],["2009-05-04",336.3,370.7,336.3,366.2,204175920],["2009-05-11",371.3,390.2,368.1,390.2,239469840],["2009-05-18",390.4,416.9,390.4,404.6,283974740],["2009-05-25",409.5,431.4,409,411.6,247549040],["2009-06-01",418.8,479.2,418.4,478.7,248790830],["2009-06-08",489,525,489,510,330472270],["2009-06-15",506,506,455.8,475.2,288952700],["2009-06-22",462,471.4,437.5,461.4,208753910],["2009-06-29",462,466,447.7,448.3,64824660]]
def _i(d): return [r[0] for r in WK].index(d)
I0, IE = _i('2007-01-01'), len(WK) - 1                      # biểu đồ 1: 1/2007 – 6/2009
N1 = IE - I0 + 1
A0, AE = _i('2007-12-31'), _i('2008-12-29')                 # biểu đồ 2: cả năm 2008
N2 = AE - A0 + 1; OFF2 = IE - AE
CH1 = {'sym': 'VNINDEXW', 'tf': 'W', 'weeks': N1, 'end_off': 0, 'circles': [
    [_i('2007-03-12') - I0, 1170.67, 'Đóng cửa 12/3/2007: 1.170,67', 0.6]]}
CH1B = dict(CH1, circles=[[_i('2007-03-12') - I0, 1170.67, 'Đóng cửa 12/3/2007: 1.170,67', 0.3], [_i('2009-02-23') - I0, 235.5, 'Đóng cửa 24/2/2009: 235,5', 0.9]])
CH2 = {'sym': 'VNINDEXW', 'tf': 'W', 'weeks': N2, 'end_off': OFF2, 'circles': [
    [0, 921.07, 'Đầu năm 2008: 921,07', 0.6], [N2 - 1, WK[AE][4], 'Cuối 2008: quanh 300', 1.6]]}

TOAN = 'tu'; VY = 'linh'; THANG = 'thang'
S = [
 dict(k='noti', ch='Mở đầu', cap=('VIDEO "KHỦNG HOẢNG NHƯ 2008"', 'LƯƠNG THÁNG ĐẦU VỪA VỀ'), cols=CR, noti=dict(gio='21:10', ngay='Thứ Sáu 18/12', items=[
        ('Video', 'Kênh lạ', '"Khủng hoảng như 2008 sắp quay lại, rút tiền ngay"', R_),
        ('Ngân hàng', 'Biến động số dư', 'Lương tháng đầu tiên đã về tài khoản', G_)]),
      say=("Sổ tiết kiệm nhà anh chị năm nay lãi bao nhiêu, và có thắng nổi giá cả không? "
           "Tối thứ Sáu ở Hà Nội, Vy, hai mươi hai tuổi, vừa nhận tháng lương đầu tiên thì xem một video: khủng hoảng như năm hai nghìn không trăm lẻ tám sắp quay lại, rút tiền ngay. "
           "Vy định gửi tiết kiệm, giờ lại sợ.")),
 D3('pk', (TOAN, 'noi', 'worried'), (VY, 'dienthoai', 'worried'), 'SÁNG THỨ BẢY · NHÀ BÁC TOÀN', ('"NĂM ẤY LÃI MƯỜI CHÍN', 'MÀ BÁC VẪN THẤY MẤT"'),
    ("Sáng thứ Bảy, Vy sang nhà bác Toàn, sáu mươi ba tuổi, công nhân cơ khí về hưu. Vy giơ điện thoại hỏi: năm ấy bác có mất tiền không? "
     "Bác lấy ra một hộp sắt. Trong hộp có cuốn sổ tiết kiệm cũ, ngày tháng in ở trang đầu. Kẹp trong sổ là một mẩu báo cắt, và hai tờ phiếu lương. "
     "Bác bảo: năm ấy lãi ngân hàng lên mười chín phần trăm, mà bác vẫn thấy mất.")),
 dict(k='bignum', short=True, anh=HN, cap=('THÁNG 6/2008: GIÁ CẢ TĂNG 26,8%', 'LÃI CÓ NƠI 19%'), cols=CR,
      value=26.8, fmt='{:.1f}', unit='%', top='GIÁ TIÊU DÙNG THÁNG 6/2008 SO VỚI THÁNG 6/2007 · LẦN TRƯỚC',
      sub='Tổng cục Thống kê, theo VnEconomy 26/6/2008 · Lãi cuối tháng 6/2008 ở một số ngân hàng: trên dưới 19% (VnExpress 19/11/2008)', col=R_,
      say=("Và đây là cú lật. Tháng Sáu năm ấy, giá tiêu dùng tăng hai mươi sáu phẩy tám phần trăm so với đúng tháng ấy năm trước. "
           "Lãi tiết kiệm có nơi mười chín phần trăm, mà giá cả còn chạy nhanh hơn. "
           "Nhưng ai thật sự mất, ai được, phải mở hộp sắt mới biết. Cuối phim có phép thử năm phút cho nhà anh chị.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Ngày gửi in trên sổ cũ', V_), ('2. Mẩu báo cắt kẹp trong sổ', V_), ('3. Hai tờ phiếu lương cũ', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, ngày gửi in trên cuốn sổ cũ của bác Toàn. "
           "Hai, mẩu báo cắt kẹp trong sổ. Ba, hai tờ phiếu lương cũ.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Năm 2008, giá cả chạy trước', cap=('NĂM 2008: GIÁ CẢ BÌNH QUÂN', 'TĂNG 22,97%'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ TIÊU DÙNG NĂM 2008', so='Tổng cục Thống kê · VnEconomy 25/12/2008 · VnExpress 12/1/2009', dau='LẦN TRƯỚC', dieu=[
        ('Bình quân năm 2008 so với năm 2007', 'TĂNG 22,97%'), ('Tháng cao nhất, so cùng kỳ', 'THÁNG 8: 28,32%')]),
      say=("Giá cả năm ấy lên cơn sốt. Bình quân cả năm, tức lấy trung bình cả năm so với trung bình năm trước, giá tiêu dùng tăng gần hai mươi ba phần trăm. "
           "Tháng Tám tăng cao nhất, hơn hai mươi tám phần trăm so cùng kỳ.")),
 dict(k='giay', cap=('6/2008: LƯƠNG THỰC TĂNG 59,44%', 'SO VỚI THÁNG 12/2007'), cols=CR, moc=True, giay=dict(
        tieu_de='GIÁ CẢ GIỮA NĂM 2008', so='Báo cáo Chính phủ 29/6/2008 · VnExpress 12/1/2009', dau='LẦN TRƯỚC', dieu=[
        ('Lương thực tháng 6/2008 so với 12/2007', 'TĂNG 59,44%'), ('Giá vàng kỷ lục năm 2008', '19,5 TRIỆU ĐỒNG MỘT LƯỢNG')]),
      say=("Lương thực là gạo, ngô, khoai, bột mì. Chỉ sáu tháng đầu năm, nhóm này tăng gần sáu mươi phần trăm. Vàng lập kỷ lục mười chín triệu rưỡi một lượng. "
           "Điều này nghĩa là gì với túi tiền anh chị? Cứ một trăm nghìn tiền lương thực cuối năm trước thì giữa năm đã gần một trăm sáu mươi nghìn, em tự tính.")),
 dict(k='giay', cap=('GIỮA 2008: LÃI TIẾT KIỆM', 'PHỔ BIẾN 17% ĐẾN 18%'), cols=CC, moc=True, giay=dict(
        tieu_de='LÃI SUẤT GIỮA NĂM 2008', so='Báo cáo Chính phủ 29/6/2008 · VnExpress 19/11/2008 · Tạp chí Công Thương 6/1/2009', dau='LẦN TRƯỚC', dieu=[
        ('Lãi cơ bản từ 11/6/2008', '14%'), ('Lãi tiết kiệm phổ biến cuối tháng 6', '17% ĐẾN 18%'), ('Một số ngân hàng, kỳ 6 đến 12 tháng', 'TRÊN DƯỚI 19%')]),
      say=("Lãi cơ bản, mức Ngân hàng Nhà nước công bố để các nơi làm mốc, từ tháng Sáu lên mười bốn phần trăm. "
           "Cuối tháng Sáu, lãi tiết kiệm phổ biến mười bảy đến mười tám phần trăm. Một số ngân hàng trả trên dưới mười chín phần trăm, chủ yếu kỳ hạn sáu đến mười hai tháng.")),
 dict(k='noti', cap=('LÃI 19% VẪN THUA GIÁ CẢ', 'NẾU SO THÁNG 6/2008'), cols=CR, moc=True, noti=dict(gio='09:30', ngay='Thứ Bảy 19/12', items=[
        ('Ghi chú', 'Vy ghi', 'Tháng 6/2008: lãi 19%, giá cả 12 tháng tăng 26,8%', R_),
        ('Ghi chú', 'Vy ghi', 'Lãi thật = lãi sổ trừ phần giá cả tăng', V_)]),
      say=("Vy ghi lại. Lãi thật là lãi trên sổ trừ đi phần giá cả tăng. Gửi mười chín phần trăm mà giá cả mười hai tháng qua tăng hai mươi sáu phẩy tám, "
           "tức là thua gần tám điểm, em tự tính. Điểm là phần chênh giữa hai mức phần trăm.")),
 D3('nh', (TOAN, 'noi', 'smile'), (VY, 'dienthoai', 'worried'), 'TRƯA THỨ BẢY · QUẦY GIAO DỊCH', ('"HỒI BÁC MƯỜI HAI PHẦN TRĂM', 'CÒN CHÊ THẤP CƠ"'),
    ("Gần trưa, bác đưa Vy ra quầy giao dịch hỏi mở sổ. Cô nhân viên chỉ bảng lãi: kỳ hạn mười hai tháng, tại quầy năm phẩy bốn phần trăm. "
     "Bác Toàn bật cười: hồi ấy bác còn chê lãi thấp cơ. Vy hỏi: thế bây giờ thiệt hơn hồi ấy hả bác?"), nv=True),
 # ---- Chương 2
 D3('cf', (THANG, 'noi', 'worried'), (TOAN, 'noi', 'smile'), 'CHIỀU THỨ BẢY · QUÁN CÀ PHÊ VỈA HÈ', ('"CHÚ BỎ MỘT TRĂM TRIỆU', 'VÀO CỔ PHIẾU THÁNG BA"'),
    ("Chiều thứ Bảy, ở quán cà phê vỉa hè, chú Thắng, người cùng xưởng với bác Toàn ngày trước, kể cho Vy nghe. "
     "Tháng Ba năm hai nghìn không trăm lẻ bảy, cả xưởng bàn chứng khoán, chú bỏ một trăm triệu vào cổ phiếu, lúc ai cũng bảo còn lên.")),
 dict(k='hook', ch='Chương 2 – Người mua đúng đỉnh', label='VN-Index 2007 – 2009', cap=('ĐÓNG CỬA 12/3/2007: 1.170,67', 'ĐỈNH CỦA CẢ ĐỢT'), cols=CR, moc=True, chart=CH1,
      say=("Đây là VN Index, chỉ số chung sàn chứng khoán Thành phố Hồ Chí Minh. Mỗi cây nến là giá chỉ số trong một tuần. "
           "Ngày mười hai tháng Ba năm hai nghìn không trăm lẻ bảy, chỉ số đóng cửa ở hơn một nghìn một trăm bảy mươi điểm.")),
 dict(k='hook', label='VN-Index 2007 – 2009', cap=('ĐÓNG CỬA 24/2/2009: 235,5', 'ĐÁY CỦA CẢ ĐỢT'), cols=CR, moc=True, chart=CH1B,
      say=("Ngày hai mươi bốn tháng Hai năm hai nghìn không trăm lẻ chín, chỉ số đóng cửa còn hai trăm ba mươi lăm phẩy năm điểm.")),
 dict(k='hook', label='VN-Index cả năm 2008', cap=('VNEXPRESS: MẤT GẦN 70%', 'NĂM 2008: TỪ 921,07 VỀ QUANH 300'), cols=CR, moc=True, chart=CH2,
      say=("Riêng năm hai nghìn không trăm lẻ tám, chỉ số mở năm ở chín trăm hai mươi mốt điểm, cuối năm còn quanh ba trăm. "
           "Theo VnExpress, năm ấy VN Index mất gần bảy mươi phần trăm giá trị.")),
 dict(k='giay', cap=('100 TRIỆU THEO CHỈ SỐ', 'CÒN KHOẢNG 20 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='NẾU ĐI ĐÚNG THEO CHỈ SỐ (EM TỰ TÍNH)', so='Đỉnh 1.170,67 (VTC News 23/3/2018) · Đáy 235,5 (VnExpress 30/12/2009)', dau='EM TÍNH', dieu=[
        ('Bỏ vào lúc đỉnh 12/3/2007', '100 TRIỆU'), ('Giá trị lúc đáy 24/2/2009', 'KHOẢNG 20 TRIỆU'), ('Phần mất', 'KHOẢNG 80%')]),
      say=("Em tự tính. Nếu một trăm triệu đi đúng theo chỉ số, từ đỉnh xuống đáy chỉ còn khoảng hai mươi triệu, mất khoảng tám mươi phần trăm. "
           "Mỗi cổ phiếu riêng thì khác. Điều này nghĩa là gì với túi tiền anh chị? Tiền đi vay hay tiền sắp cần dùng thì không có thời gian chờ.")),
 dict(k='call', cap=('"CHÚ BÁN LÚC CÒN', 'CHƯA ĐẦY MỘT NỬA"'), cols=CC, moc=True, call=dict(ten='Chú Thắng', phu='Đang gọi', mau=G_, loi=[
        'Chú bán lúc còn chưa đầy một nửa', 'Tiền ấy định để cưới vợ cho con', 'Năm ấy cả nhà chú thắt lưng']),
      say=("Tối đó, chú Thắng gọi Vy: chú bán lúc còn chưa đầy một nửa, vì tiền ấy định lo đám cưới cho con.")),
 D3('cf', (THANG, 'noi', 'smile'), (VY, 'noi', 'worried'), 'CHIỀU THỨ BẢY · QUÁN CÀ PHÊ VỈA HÈ', ('"ÔNG TOÀN GỬI SỔ', 'CHẮC GIỮ ĐƯỢC TIỀN"'),
    ("Ở quán, chú Thắng chỉ sang bác Toàn: ông ấy gửi sổ, chắc giữ được tiền. Bác Toàn lắc đầu, bảo giá cả năm ấy ăn mất cả lãi rồi. "
     "Vy chụp lại cả ba thứ, hẹn sáng Chủ nhật mang đến văn phòng em.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'worried'), 'SÁNG CHỦ NHẬT · VĂN PHÒNG', ('"NĂM ẤY BÁC CHÁU', 'MẤT HAY ĐƯỢC?"'),
    ("Sáng Chủ nhật, Vy đến văn phòng em, hỏi hai câu: năm ấy bác Toàn mất hay được, và năm nay có giống không. "
     "Em bảo Vy ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'worried'), 'CHI TIẾT 1 · NGÀY GỬI TRÊN SỔ', ('CHI TIẾT 1: SỔ GỬI 5/5/2008', 'GIÁ CẢ 12 THÁNG ẤY TĂNG 5,58%'),
    ("Chi tiết một, ngày gửi trên sổ: đầu tháng Năm của năm hai nghìn không trăm lẻ tám, lãi mười hai phần trăm, kỳ hạn mười hai tháng. "
          "Lãi thật phải so với giá cả trong chính mười hai tháng bác gửi. Theo Tổng cục Thống kê, giá tiêu dùng tháng Năm của năm sau chỉ tăng khoảng năm phẩy sáu phần trăm so cùng kỳ."), nguoc=True),
 dict(k='giay', cap=('SỔ 100 TRIỆU CỦA BÁC TOÀN', 'LÃI THẬT KHOẢNG 6 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='SỔ 100 TRIỆU, 5/5/2008 ĐẾN 5/5/2009 (EM TỰ TÍNH)', so='Lãi 12% · Giá cả 5/2009 so 5/2008: tăng 5,58% (Tổng cục Thống kê 29/5/2009)', dau='EM TÍNH', dieu=[
        ('Gốc và lãi khi đến hạn', '112 TRIỆU'), ('Quy về sức mua lúc gửi', 'KHOẢNG 106 TRIỆU'), ('Lãi thật', 'KHOẢNG 6 TRIỆU')]),
      say=("Em tự tính. Một trăm triệu, lãi mười hai phần trăm, đến hạn được một trăm mười hai triệu. Nhưng giá cả cũng tăng, nên một trăm mười hai triệu lúc rút chỉ mua được lượng hàng như khoảng một trăm sáu triệu lúc gửi. Lãi thật khoảng sáu triệu. "
           "Bác được, vì giá cả hạ nhiệt nhanh ngay trong kỳ sổ.")),
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'relief'), 'CHI TIẾT 2 · MẨU BÁO CẮT', ('CHI TIẾT 2: RÚT TRƯỚC HẠN', 'CHỈ ĐƯỢC KHOẢNG 3%'),
    ("Chi tiết hai, mẩu báo cắt: quảng cáo lãi mười chín phần trăm, tháng Bảy năm ấy. Bác tiếc mãi vì không rút sổ gửi lại. "
     "Nhưng theo VnExpress, rút trước hạn thì chỉ được lãi không kỳ hạn, khoảng ba phần trăm. Không kỳ hạn là loại rút lúc nào cũng được, lãi thấp. "
     "Và mức mười chín phần trăm khi ấy chủ yếu kỳ hạn sáu đến mười hai tháng; sổ sáu tháng đến hạn thì phải gửi lại lúc lãi đã hạ.")),
 dict(k='giay', cap=('NẾU CHUYỂN SỔ ĐẦU THÁNG 7/2008', 'MẤT 1,5 TRIỆU, THÊM 3,5 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='GIẢ ĐỊNH CHUYỂN SỔ 5/7/2008 · BƯỚC 1 (EM TỰ TÍNH)', so='Lãi không kỳ hạn khoảng 3% · Lãi 19% kỳ 6 tháng (VnExpress 19/11/2008)', dau='EM TÍNH', dieu=[
        ('Rút trước hạn, mất lãi 2 tháng đầu', 'KHOẢNG 1,5 TRIỆU'), ('6 tháng lãi 19% thay vì 12%', 'THÊM KHOẢNG 3,5 TRIỆU')]),
      say=("Em tự tính, nếu bác chuyển sổ đầu tháng Bảy. Bước một: rút trước hạn thì mất khoảng một triệu rưỡi tiền lãi hai tháng đầu. "
           "Sáu tháng lãi mười chín thay vì mười hai thì thêm khoảng ba triệu rưỡi.")),
 dict(k='giay', cap=('4 THÁNG CUỐI LÃI THẤP HƠN', 'CỘNG LẠI: THÊM CHƯA TỚI 2 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='GIẢ ĐỊNH CHUYỂN SỔ · BƯỚC 2 (EM TỰ TÍNH)', so='Đầu 2009 lãi phổ biến 10% đến 11% (Tạp chí Công Thương 6/1/2009)', dau='EM TÍNH', dieu=[
        ('4 tháng cuối gửi lại lãi thấp hơn', 'BỚT VÀI TRĂM NGHÌN'), ('Cộng cả hai bước', 'THÊM CHƯA TỚI 2 TRIỆU')]),
      say=("Bước hai: bốn tháng cuối, sổ sáu tháng đã đến hạn, phải gửi lại lúc lãi phổ biến chỉ mười đến mười một phần trăm, bớt vài trăm nghìn. "
           "Cộng lại, thêm chưa tới hai triệu. Bác tiếc mười tám năm cho khoản ấy.")),
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'worried'), 'CHI TIẾT 3 · HAI TỜ PHIẾU LƯƠNG', ('CHI TIẾT 3: 12/2008 SO 12/2007', 'GIÁ CẢ TĂNG 19,89%'),
    ("Chi tiết ba, hai tờ phiếu lương: tháng Mười Hai năm hai nghìn không trăm lẻ bảy và tháng Mười Hai năm sau, cùng ghi ba triệu. "
     "Theo Tổng cục Thống kê, giá tiêu dùng tháng Mười Hai năm hai nghìn không trăm lẻ tám tăng mười chín phẩy tám chín phần trăm so với tháng Mười Hai năm trước. "
     "Riêng lương thực tăng hơn bốn mươi ba phần trăm."), nguoc=True),
 dict(k='giay', cap=('LƯƠNG 3 TRIỆU ĐỨNG YÊN', 'SỨC MUA CÒN KHOẢNG 2,5 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='LƯƠNG BÁC TOÀN, 12/2007 VÀ 12/2008 (EM TỰ TÍNH)', so='Giá cả 12/2008 so 12/2007: tăng 19,89% (VnEconomy 25/12/2008)', dau='EM TÍNH', dieu=[
        ('Lương trên phiếu, cả hai năm', '3 TRIỆU MỖI THÁNG'), ('Sức mua quy về cuối 2007', 'KHOẢNG 2,5 TRIỆU'), ('Phần mất', 'KHOẢNG 1/6 SỨC MUA')]),
      say=("Em tự tính. Ba triệu chỉ còn mua được như khoảng hai triệu rưỡi của một năm trước. "
           "Điều này nghĩa là gì với túi tiền anh chị? Cứ sáu đồng lương, mất một đồng sức mua. Bác Toàn mất thật, nhưng mất ở phiếu lương, không phải ở cuốn sổ.")),
 dict(k='cards', anh=HN, cap=('NĂM 2008', 'AI ĐƯỢC, AI MẤT?'), cols=CC, moc=True,
      cards=[('ĐƯỢC', 'Sổ khóa lãi giữa 2008', 'Giá cả hạ nhiệt trong kỳ'), ('MẤT ÍT', 'Lương đứng yên cả năm', 'Mất khoảng 1/6 sức mua'), ('MẤT NẶNG', 'Mua cổ phiếu đúng đỉnh', 'Chỉ số mất khoảng 80%')],
      say=("Vậy ai được, ai mất? Được: người khóa lãi giữa năm. Mất ít: người làm công, lương đứng yên. Mất nặng: người mua cổ phiếu đúng đỉnh.")),
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA VY', ('BÁC ĐƯỢC Ở SỔ, MẤT Ở LƯƠNG', 'NĂM NAY: EM KHÔNG ĐOÁN'),
    ("Em trả lời thẳng Vy. Năm ấy bác Toàn được ở cuốn sổ, khoảng sáu triệu lãi thật, và mất ở tiền lương. "
     "Năm nay có giống không thì không ai biết trước, em không đoán.")),
 # ---- Chương 4
 dict(k='giay', ch='Chương 4 – Nay khác gì năm ấy', cap=('THÁNG 11/2026: GIÁ CẢ TĂNG 3,14%', 'LÃI QUỐC DOANH TẠI QUẦY 5,4%'), cols=CC, moc=True, giay=dict(
        tieu_de='SỐ THÁNG NÀY', so='Cục Thống kê, theo Thị trường Tài chính Tiền tệ 3/12/2026 · Lãi tại quầy: VietnamBiz 18/12/2026', dau='TIN THẬT', dieu=[
        ('Giá cả tháng 11/2026 so cùng kỳ', 'TĂNG 3,14%'), ('Lãi 12 tháng tại quầy, nhóm quốc doanh, 18/12', '5,4%')]),
      say=("Số tháng này. Giá tiêu dùng tháng Mười Một tăng ba phẩy một bốn phần trăm so cùng kỳ. Bốn ngân hàng quốc doanh, nơi Nhà nước nắm phần chi phối, trả năm phẩy bốn phần trăm kỳ hạn mười hai tháng tại quầy. "
           "Lãi sổ cao hơn giá cả khoảng hai điểm, em tự tính. Nhưng đó là giá cả mười hai tháng đã qua, chưa phải mười hai tháng tới.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI NĂM 2008', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: lãi sổ cố định tới hạn', V_), ('Giống: CPI tháng giảm cuối năm', V_), ('Khác: CPI 6/08 26,8%, nay 3,14%', G_), ('Khác: vàng 12/08 lên, 11/26 giảm', R_)],
      say=("Hai điểm giống. Lãi trên sổ giữ nguyên tới ngày đến hạn. Và cuối năm đều có tháng giá tiêu dùng giảm so tháng trước: năm ấy ba tháng cuối, năm nay tháng Mười Một. "
           "Hai điểm khác. Giá cả so cùng kỳ tháng Sáu năm ấy hai mươi sáu phẩy tám phần trăm, tháng Mười Một năm nay ba phẩy một bốn. Cùng một cách so, lãi niêm yết với giá cả mười hai tháng đã qua: tháng Sáu năm ấy lãi thua, tháng này lãi hơn. "
           "Và chỉ số giá vàng tháng Mười Hai năm ấy tăng gần bảy phần trăm so cùng kỳ, còn tháng Mười Một năm nay giảm gần chín phần trăm.")),
 dict(k='cards', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO THÁNG LƯƠNG ĐẦU CỦA VY'), cols=CC, moc=True,
      cards=[('GỬI KỲ HẠN 12 THÁNG', 'Tại quầy 5,4% (18/12)', 'Trực tuyến có nơi 6,8%'), ('CHIA NHỎ NHIỀU SỔ', 'Cần tiền rút từng sổ', 'Kỳ ngắn lãi thấp hơn'), ('GIỮ QUỸ DỰ PHÒNG', 'Vài tháng chi tiêu', 'Không kỳ hạn, lãi thấp')],
      say=("Vy có ba con đường, em không chọn thay. Một, gửi mười hai tháng: tại quầy năm phẩy bốn, trên ứng dụng có nơi sáu phẩy tám, cảnh giác đường link lạ. "
           "Hai, chia vài sổ nhỏ, cần tiền thì rút từng sổ. Đổi lại kỳ ngắn lãi thấp hơn. "
           "Ba, giữ riêng khoản đủ vài tháng chi tiêu để khỏi rút sổ trước hạn.")),
 dict(k='chat', cap=('"CHÁU KHÔNG RÚT NỮA', 'CHÁU TÍNH LẠI LÃI THẬT"'), cols=CC, moc=True, chat=dict(ten='Bác Toàn', tv='Đang hoạt động', gio='11:40', mau=G_, msgs=[
        ('me', 'Bác ơi, sổ năm ấy bác được sáu triệu lãi thật'),
        ('Bác Toàn', 'Thế mà bác tiếc mười tám năm'),
        ('me', 'Cháu không rút nữa, cháu tính lại lãi thật')]),
      say=("Gần trưa Chủ nhật, Vy nhắn bác: sổ năm ấy bác được khoảng sáu triệu lãi thật. "
           "Bác nhắn lại: thế mà bác tiếc mười tám năm.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'LƯƠNG NHÀ MÌNH THẮNG GIÁ CẢ?'), cols=CC, moc=True,
      items=[('A. Lương tăng hơn 5%', G_), ('B. Lương tăng từ 2% đến 5%', V_), ('C. Dưới 2%, đứng yên, hay giảm', R_)],
      say=("Phép thử cho nhà mình. Lấy phiếu lương tháng này so với cùng tháng năm ngoái, tăng bao nhiêu phần trăm, đặt cạnh giá cả tăng khoảng ba phẩy một phần trăm. "
           "A, lương tăng hơn năm phần trăm. B, tăng từ hai đến năm phần trăm. C, dưới hai phần trăm, đứng yên hay giảm. Mốc này em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN ĐẦU 2027'), cols=CC, moc=True,
      items=[('Giá cả tháng 12/2026, đầu 2027', V_), ('Bảng lãi 12 tháng ngày gửi sổ', V_), ('Phiếu lương so cùng kỳ', V_)],
      say=("Ba điều nên theo dõi. Một, giá tiêu dùng tháng Mười Hai, Cục Thống kê công bố đầu tháng sau. "
           "Hai, bảng lãi mười hai tháng đúng ngày gửi sổ. Ba, phiếu lương nhà mình so cùng kỳ.")),
 D3('pk', (TOAN, 'noi', 'relief'), (VY, 'noi', 'smile'), 'KẾT · TỐI CHỦ NHẬT', ('SỔ KHÔNG PHẢI CHỖ MẤT', 'PHIẾU LƯƠNG MỚI LÀ CHỖ CẦN SOI'),
    ("Tối Chủ nhật, bác Toàn cất cuốn sổ cũ vào hộp sắt, đặt phiếu lương đầu tiên của Vy lên trên. "
     "Bác bảo: năm ấy bác sợ nhầm chỗ, cháu ạ. Vy gửi lại video khủng hoảng vào nhóm gia đình, kèm một dòng: tính lãi thật trước đã nhé cả nhà."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'LƯƠNG NHÀ MÌNH SO GIÁ CẢ'), cols=CC,
      say=("Lương nhà anh chị một năm qua tăng bao nhiêu, so với giá cả? "
           "A, hơn năm phần trăm. B, từ hai đến năm phần trăm. Hay C, dưới hai phần trăm? Nhà nào ở C, anh chị sẽ làm gì trước?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Lạm Phát 2008: Lãi Có Nơi 19%, Giá Cả Tăng 26,8%?'
MT = ("Lạm phát 2008 ở Việt Nam: tháng 6/2008 giá tiêu dùng tăng 26,8% so với cùng kỳ, lãi tiết kiệm có nơi lên trên dưới 19%. Năm ấy ai thật sự mất tiền, ai được? "
      "Bác Toàn, 63 tuổi, công nhân cơ khí về hưu ở Hà Nội, mở hộp sắt cũ cho cháu gái Vy, 22 tuổi vừa nhận lương tháng đầu và đang sợ video \"khủng hoảng như 2008\". "
      "Một cuốn sổ tiết kiệm 100 triệu, một mẩu báo cắt, hai tờ phiếu lương 3 triệu – và cú sập VN-Index từ 1.170,67 xuống 235,5 điểm. "
      "Ba chi tiết, giống 2 khác 2 so với số tháng 11/2026, và một phép thử 5 phút. Video không dự đoán khủng hoảng, không gợi ý mua bán; sổ 100 triệu gửi 5/5/2008 lãi 12% và lương 3 triệu là ví dụ giả định.\n\n"
      "Nguồn số liệu:\n"
      "• VnEconomy 26/6/2008 (Tổng cục Thống kê): CPI tháng 6/2008 tăng 26,8% so với tháng 6/2007\n"
      "• Báo cáo Chính phủ về tình hình KT-XH tháng 6 và 6 tháng 2008 (29/6/2008, chinhphu.vn): lãi huy động phổ biến 17–17,5%/năm (NHTM nhà nước), 17,5–18%/năm (NHTM cổ phần); lương thực tháng 6/2008 tăng 59,44% so với tháng 12/2007\n"
      "• VnExpress 19/11/2008: cuối tháng 6/2008 một số ngân hàng trả trên dưới 19%/năm, chủ yếu kỳ hạn 6–12 tháng; tất toán trước hạn chỉ hưởng lãi không kỳ hạn khoảng 3%/năm\n"
      "• VnExpress 5/5/2008: từ 29/4/2008 các ngân hàng nâng lãi huy động VND lên 12%/năm cho kỳ hạn từ 6 tháng\n"
      "• Tạp chí Công Thương 6/1/2009: lãi cơ bản lên 14% từ 11/6/2008; đầu 1/2009 lãi huy động phổ biến 10–11%/năm\n"
      "• VnExpress 12/1/2009: CPI đỉnh 28,32% tháng 8/2008; VN-Index mở năm 2008 ở 921,07 điểm, cuối năm quanh 300, mất gần 70%; vàng kỷ lục 19,5 triệu đồng/lượng\n"
      "• VnEconomy 25/12/2008 và Báo cáo Chính phủ KT-XH năm 2008: CPI 12/2008 tăng 19,89% so với 12/2007; bình quân 2008 tăng 22,97%; lương thực 12/2008 tăng 43,25% so với 12/2007; chỉ số giá vàng 12/2008 tăng 6,83% so với 12/2007; CPI tháng 10, 11, 12/2008 giảm so với tháng trước. VOV 30/12/2008: giá xăng dầu năm 2008 giảm 10 lần\n"
      "• Tổng cục Thống kê 29/5/2009: CPI tháng 5/2009 tăng 5,58% so với tháng 5/2008\n"
      "• VTC News 23/3/2018: VN-Index đỉnh 1.170,67 điểm ngày 12/3/2007. VnExpress 30/12/2009: đáy 235,5 điểm ngày 24/2/2009. Nến tuần VN-Index 2007–2009 dựng từ giá đóng cửa ngày công khai\n"
      "• Thị trường Tài chính Tiền tệ và Báo Pháp luật 3/12/2026 (Cục Thống kê): CPI tháng 11/2026 giảm 1,41% so với tháng trước, tăng 3,14% so với cùng kỳ, bình quân 11 tháng tăng 4,44%; giá xăng giảm 21,5%; chỉ số giá vàng giảm 8,92% so với cùng kỳ\n"
      "• VietnamBiz 18/12/2026: 4 ngân hàng quốc doanh kỳ hạn 12 tháng tại quầy 5,4%/năm. Báo Nghệ An và Báo Lâm Đồng 2/12/2026: gửi trực tuyến 12 tháng nhóm quốc doanh từ 5,4% đến 6,8%/năm (3/4 ngân hàng 6,8%)\n"
      "• Em tự tính: 100 triệu × 12% = 112 triệu; 112 ÷ 1,0558 ≈ 106,1 triệu sức mua → lãi thật khoảng 6 triệu; tháng 6/2008: 19 − 26,8 ≈ −7,8 điểm; "
      "lương 3 triệu ÷ 1,1989 ≈ 2,5 triệu; VN-Index 235,5 ÷ 1.170,67 ≈ 20% → 100 triệu theo chỉ số còn khoảng 20 triệu; nay 5,4 − 3,14 ≈ 2,3 điểm; "
      "giả định chuyển sổ 5/7/2008: mất khoảng 1,5 triệu lãi 2 tháng, thêm khoảng 3,5 triệu trong 6 tháng 19%, bớt vài trăm nghìn 4 tháng cuối → thêm chưa tới 2 triệu. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Lãi suất, giá cả, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-21', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Đề lịch sử – dùng được tới khi có CPI tháng 12/2026 (đầu 1/2027) thì cập nhật cảnh "nay"',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['lạm phát 2008', 'khủng hoảng 2008', 'khủng hoảng tài chính 2008 Việt Nam', 'lãi suất 2008', 'VN-Index 2008', 'lãi suất thực', 'CPI tháng 11 2026', 'gửi tiết kiệm', 'lương và lạm phát', 'chứng khoán Huy Nguyễn'],
    bia_hook=['VN-INDEX 1.170', 'CÒN 235???'], badge='CÚ SẬP 2007 ĐẾN 2009', bia_anh=HN,
    bia_hook_b=['LƯƠNG THỰC', 'TĂNG 59,44%???'], badge_b='6/2008 SO VỚI 12/2007',
    bia_hook_c=['VÀNG KỶ LỤC', '19,5 TRIỆU???'], badge_c='MỖI LƯỢNG, NĂM 2008',
    reel_hook='LẠM PHÁT 2008: LÃI 19%|SỔ TIẾT KIỆM MẤT HAY ĐƯỢC???',
    fb_post=("Lạm phát 2008: tháng 6/2008 giá tiêu dùng tăng 26,8% so với cùng kỳ (Tổng cục Thống kê), lãi tiết kiệm có nơi trên dưới 19%.\n"
             "👉 VN-Index rơi từ 1.170,67 (12/3/2007) xuống 235,5 điểm (24/2/2009)\n👉 Một sổ 100 triệu, một phiếu lương 3 triệu năm ấy – ai mất, ai được?\n"
             "Còn tháng này giá cả tăng 3,14%, lãi quốc doanh tại quầy 5,4% – giống và khác năm ấy ở đâu?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: LẠM PHÁT 2008, LÃI 19%% GIÁ CẢ 26,8%% (NV1 20/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
_pf = LO + '/px_tuan.json'
try: PX = json.load(open(_pf, encoding='utf-8'))
except Exception: PX = {}
PX['VNINDEXW'] = WK[::-1]   # engine: mới nhất trước
json.dump(PX, open(_pf, 'w', encoding='utf-8'))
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
    print('nến:', [(c['chart']['weeks'], c['chart']['end_off'], c['chart']['circles']) for c in S if c.get('chart')])
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
