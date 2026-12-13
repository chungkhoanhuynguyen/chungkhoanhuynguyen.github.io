# -*- coding: utf-8 -*-
# NV1 14/12/2026 01:05 – VIDEO DÀI kênh chính, bản dài của Short top view tuần (748 view) "15/8/1971: phim đang chiếu thì Tổng thống Mỹ lên sóng".
#   KEY CH1812NX, đăng 18/12/2026 20:00. Nhân vật: ông Lộc (70 tuổi, còn giữ tờ 1 đô cũ) và Thơ (cháu gái, nhân viên văn phòng, tính mua vàng Tết).
# Nguồn (mở trang gốc 14/12/2026; WiData không dùng):
#  - Federal Reserve History, "Nixon Ends Convertibility of U.S. Dollars to Gold and Announces Wage/Price Controls" (S. K. Ghizoni, viết 22/11/2013):
#    13–15/8/1971 Nixon và 15 cố vấn họp ở Trại David; tối 15/8/1971 phát biểu; đô la đổi ra vàng giá cố định 35 USD/ounce; "Foreign governments could no longer exchange their dollars for gold";
#    đóng băng lương, giá 90 ngày; phụ thu nhập khẩu 10%.
#  - The American Presidency Project (UCSB), "Address to the Nation Outlining a New Economic Policy", 15/8/1971: "suspend temporarily the convertibility of the dollar into gold or other reserve assets";
#    "your dollar will be worth just as much tomorrow as it is today"; freeze 90 ngày; thuế nhập khẩu thêm 10%.
#  - LBMA Alchemist số 102 (Adrian Ash, BullionVault) "50 Years On, Who Killed Gold Money?": bài nói lúc 21 giờ giờ miền Đông Mỹ 15/8/1971, thay tập phim Bonanza trên kênh NBC.
#  - Office of the Historian (Bộ Ngoại giao Mỹ), "Nixon and the End of the Bretton Woods System, 1971–1973": giá 35 USD/ounce do Quốc hội đặt; 12/1971 Hiệp định Smithsonian – đô la hạ giá;
#    2/1973 hạ giá tiếp; 3/1973 các nước châu Âu thả nổi chung → hệ thống tỷ giá cố định Bretton Woods coi như bị bỏ.
#  - Federal Reserve History, "Gold Reserve Act of 1934" (Richardson, Komai, Gou): 30/1/1934 giá 35 USD/ounce (trước đó 20,67); năm 1974 Tổng thống Ford ký luật cho phép công dân Mỹ sở hữu vàng.
#  - The American Presidency Project, Executive Order 6102 (5/4/1933): phải nộp vàng cho ngân hàng trước 1/5/1933, trừ tối đa 100 USD mỗi người; phạt tới 10.000 USD, tù tới 10 năm.
#  - BLS: bảng CPI-U lịch sử (historical-cpi-u-202101.pdf): 8/1971 = 40,8; bản tin CPI 10/12/2026: tháng 11/2026 = 336,040 (1982–84 = 100), tăng 3,7% so cùng kỳ.
#  - USAGOLD 17/4/2026 "Gold Price History: What 50 Years of Data Tells Investors": 850 USD (1/1980) → gần 250 USD (1999), mất 70% trong 19 năm; 1.920 USD (9/2011) → 1.050 USD cuối 2015, giảm 45%.
#  - Mail & Guardian (AFP) 3/1/2008: vàng phá kỷ lục 28 năm 850 USD/ounce (ngày 2/1/2008).
#  - Báo Lào Cai 12/12/2026 05:50: sáng 12/12 vàng miếng SJC mua 131,3 – bán 135,3 triệu/lượng; nhẫn tròn 9999 Hưng Thịnh Vượng (DOJI) mua 131 – bán 135 triệu/lượng.
#  - Giá vàng thế giới: data/wm.bin (cập nhật 12:55 13/12/2026, giá đóng cửa ngày hợp đồng tương lai vàng): 11/12/2026 = 3.743,7 USD/ounce; 13/12/2023 = 1.997,3;
#    đóng cửa cao nhất 5.318,4 ngày 29/1/2026 (đỉnh trong phiên theo Stockbiz là 5.594,82 – không dùng trên màn).
# Em tự tính (python):
#  - 3.743,7 / 35 = 107 lần (nói 'hơn một trăm lần'). Sửa lượt 2: dùng giá chợ London 9/8/1971 43,94 (LBMA Alchemist 102, R. M. Harvey): 100/43,94 × 31,1035 = 70,8 gram; 3.743,7/43,94 = 85 lần;
#    nay 100 USD = 0,83 gram. 1 ounce = 31,1035/3,75 = 8,3 chỉ. 2 chỉ: 26,2 × 0,7 = 18,3 triệu. Smithsonian 12/1971: giá chính thức 38 USD (Fed History).
#  - CPI 336,040 / 40,8 = 8,24 → 100 USD tháng 8/1971 ≈ 824 USD tháng 11/2026 về sức mua hàng hoá; 1 USD nay mua được khoảng 12% (1/8,24) lượng hàng của 1 USD năm 1971.
#  - Vàng 29/1/2026 → 11/12/2026 (đóng cửa): 1 − 3.743,7/5.318,4 = 29,6%. 1933→1934: 20,67 → 35 USD.
#  - Ví dụ giả định Thơ: 2 chỉ nhẫn = 0,2 lượng × 135 = 27 triệu; bán lại ngay 0,2 × 131 = 26,2 triệu → mất 0,8 triệu (khoảng 3%).
# Lộc, Thơ, mẹ Thơ là nhân vật hư cấu; tờ 1 đô, cuốn sổ là chi tiết truyện. Không ảnh/mặt Nixon (chỉ thẻ giấy "TIN CŨ 1971").
import os, sys, json, datetime
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
sys.path.insert(0, CW); import hncodec
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261214_0105'
KEY = 'CH1812NX'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
CAM = {'pk': {'from': [[1.0, 1.3, 2.6], [1.0, 0.9, -1.8], 38], 'to': [[1.0, 1.25, 2.0], [1.0, 0.9, -1.8], 33]},
       'vp': {'from': [[0.9, 1.5, 4.4], [0.3, 1.3, -1.0], 44], 'to': [[0.6, 1.45, 3.4], [0.2, 1.35, -1.2], 39]},
       'cf': {'from': [[-27.4, 1.5, 2.3], [-27.7, 0.8, 5.2], 42], 'to': [[-27.6, 1.42, 3.0], [-27.7, 0.8, 5.2], 38]}}
SET = {'pk': 'phongkhach', 'vp': 'vanphong', 'cf': 'cafevh'}
POS = {'pk': ([0.35, 0, -1.85], [1.65, 0, -1.85]), 'vp': ([-0.7, 0, 0.5], [0.9, 0, 0.7]), 'cf': ([-28.25, 0.15, 5.2], [-27.15, 0.15, 5.2])}
LOC, THO = 'tu', 'linh'   # ông Lộc: cụ ông tóc bạc (cast 'tu'); Thơ: nữ trẻ áo sơ mi (cast 'linh')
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

# ---- nến tuần vàng thế giới từ giá đóng cửa ngày (data/wm.bin, như ql_vang_batday.py) ----
_w = hncodec.load(CW + '/data/wm.bin'); _g = [x for x in _w['s'] if x[0] == 'gold'][0]
_E = datetime.date(1970, 1, 1); _D = [_E + datetime.timedelta(days=x) for x in _g[5]]; _C = _g[6]
_W = {}; _prev = None
for d, c in zip(_D, _C):
    mon = (d - datetime.timedelta(days=d.weekday())).isoformat()
    if mon not in _W: _W[mon] = [mon, _prev if _prev else c, c, c, c, 0]
    w = _W[mon]; w[2] = max(w[2], c); w[3] = min(w[3], c); w[4] = c; _prev = c
GW = [[w[0]] + [round(x, 1) for x in w[1:5]] + [0] for w in sorted(_W.values())]   # cũ -> mới
assert _D[-1].isoformat() == '2026-12-11' and _C[-1] == 3743.7, (_D[-1], _C[-1])
N1 = len(GW); G1 = GW                      # cả 3 năm có dữ liệu (12/2023 – 12/2026)
N2 = 48; G2 = GW[-N2:]                     # gần 1 năm: đỉnh tháng 1 tới nay
PK2 = max(G2, key=lambda r: r[2]); assert PK2[0] == '2026-01-26', PK2
i2 = lambda d: [r[0] for r in G2].index(d)
N3 = 16; G3 = GW[-N3:]                     # 16 tuần gần nhất: tuần đáy đóng cửa 16/11 và tuần 7/12
LW3 = min(G3, key=lambda r: r[4]); assert LW3[0] == '2026-11-16' and LW3[4] == 3515.4, LW3
i3 = lambda d: [r[0] for r in G3].index(d)

S = [
 # ---------------- MỞ ĐẦU ----------------
 dict(k='noti', ch='Mở đầu', cap=('TẾT NÀY MUA VÀNG?', 'NĂM 1971 GIÁ 35 USD'), cols=CC, noti=dict(gio='20:40', ngay='Chủ nhật 13/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Lào Cai · 12/12/2026', 'Sáng 12/12: vàng miếng SJC mua vào 131,3, bán ra 135,3 triệu đồng/lượng', V_),
        ('Zalo', 'Nhóm phòng hành chính', 'Tết này ai mua vàng lấy lộc thì rủ nhau đi chung nhé!', X_)]),
      say=("Tết này anh chị định bỏ hai mươi bảy triệu mua hai chỉ vàng? Quay lại bán ngay, anh chị chỉ nhận về hai mươi sáu triệu hai trăm nghìn. "
           "Tối Chủ nhật, nghe cháu gái là Thơ tính xong, ông Lộc buông một câu. "
           "Năm ông mười lăm tuổi, nước Mỹ còn chốt giá vàng chính thức ba mươi lăm đô la một ounce, mà một ounce là hơn tám chỉ vàng.")),
 dict(k='bignum', short=True, anh=HCM, cap=('1971: MỸ CHỐT 35 USD', 'NAY: 3.743,7 USD MỘT OUNCE'), cols=CR,
      value=3743.7, fmt='{:,.1f}', unit=' USD', top='VÀNG THẾ GIỚI (HĐ TƯƠNG LAI) · ĐÓNG CỬA 11/12/2026',
      sub='1971: giá chốt chính thức · 8/1971 giá chợ London khoảng 44 USD (LBMA)', col=V_,
      say=("Thứ Sáu vừa rồi, một ounce vàng thế giới đóng cửa gần ba nghìn bảy trăm năm mươi đô la. "
           "Một tối Chủ nhật năm bảy mốt, phim đang chiếu trên tivi Mỹ thì Tổng thống lên sóng, và đồng đô la thôi gắn với vàng. "
           "Cuối phim có một phép thử năm phút cho anh chị.")),
 D3('pk', (LOC, 'noi', 'smile'), (THO, 'dienthoai', 'worried'), 'TỐI CHỦ NHẬT · PHÒNG KHÁCH NHÀ ÔNG LỘC', ('TỜ 1 ĐÔ CŨ', 'KẸP TRONG CUỐN SỔ'),
    ("Em, Huy Nguyễn, kể chuyện nhà ông Lộc. Ông bảy mươi tuổi, về hưu ở Thành phố Hồ Chí Minh. Thơ là cháu gái ông, hai mươi bảy tuổi, nhân viên văn phòng, đang tính lấy tiền thưởng Tết mua hai chỉ vàng. "
     "Ông Lộc lấy trong tủ ra một cuốn sổ cũ. Giữa hai trang giấy ố vàng có kẹp một tờ một đô la, góc ghi bằng bút mực: năm bảy mốt. "
     "Ông bảo đó là quà của một người bà con. Rồi ông nói câu quen thuộc: vàng thì không bao giờ mất, cháu ạ.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tờ 1 đô kẹp trong cuốn sổ', V_), ('2. Hai chữ "tạm thời"', V_), ('3. Câu cửa miệng của ông Lộc', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, tờ một đô la kẹp trong cuốn sổ. "
           "Hai, hai chữ tạm thời. Ba, câu cửa miệng của ông Lộc về vàng.")),
 # ---------------- CHƯƠNG 1 ----------------
 dict(k='giay', ch='Chương 1 – Tối Chủ nhật năm 1971', cap=('PHIM ĐANG CHIẾU', 'TỔNG THỐNG LÊN SÓNG'), cols=CR, moc=True, giay=dict(
        tieu_de='TIN CŨ 1971 · TỐI CHỦ NHẬT 15/8/1971', so='LBMA Alchemist số 102 · Federal Reserve History', dau='TIN CŨ 1971', dieu=[
        ('Giờ lên sóng (giờ miền Đông Mỹ)', '21 GIỜ'), ('Chương trình bị thay', 'PHIM BONANZA, KÊNH NBC'), ('Họp kín trước đó ở Trại David', '13 ĐẾN 15/8, 15 CỐ VẤN'), ('Bài nói có tên', 'CHÍNH SÁCH KINH TẾ MỚI')]),
      say=("Thơ tra điện thoại. Chín giờ tối Chủ nhật mười lăm tháng tám năm ấy, giờ miền Đông nước Mỹ, đúng giờ chiếu bộ phim cao bồi Bonanza, Tổng thống Nixon lên sóng truyền hình.")),
 dict(k='giay', cap=('3 QUYẾT ĐỊNH', 'TRONG MỘT BÀI NÓI'), cols=CR, moc=True, giay=dict(
        tieu_de='TIN CŨ 1971 · BÀI NÓI 15/8/1971', so='Federal Reserve History · American Presidency Project', dau='TIN CŨ 1971', dieu=[
        ('Đổi đô la ra vàng', 'TẠM NGỪNG'), ('Giá cả và tiền lương', 'ĐÓNG BĂNG 90 NGÀY'), ('Hàng nhập vào Mỹ', 'THÊM THUẾ 10%'), ('Giá chốt chính thức / giá chợ London 9/8', '35 / 43,94 USD')]),
      say=("Ông đưa ra ba quyết định. Một, ngừng cho đổi đô la ra vàng. Hai, đóng băng giá cả và tiền lương chín mươi ngày. Ba, đánh thêm mười phần trăm thuế lên hàng nhập khẩu. "
           "Còn ba mươi lăm đô chỉ là giá chốt: trên chợ vàng London ngày chín tháng tám, giá đã gần bốn mươi bốn đô.")),
 D3('pk', (THO, 'noi', 'worried'), (LOC, 'noi', 'smile'), 'PHÒNG KHÁCH · THƠ HỎI ÔNG', ('"ÔNG CẦM TỜ NÀY RA', 'ĐỔI VÀNG ĐƯỢC KHÔNG?"'),
    ("Thơ hỏi: vậy trước tối đó, ông cầm tờ một đô ra ngân hàng Mỹ là đổi được vàng hả ông? "
     "Ông Lộc gãi đầu. Ông bảo hồi trẻ ông cũng tưởng vậy, cả đời chưa ai cãi ông câu đó. Thơ lại cúi xuống điện thoại."), nguoc=True),
 dict(k='giay', cap=('TỪ 1933 DÂN MỸ', 'KHÔNG ĐƯỢC ĐỔI'), cols=CR, moc=True, giay=dict(
        tieu_de='AI ĐƯỢC ĐỔI ĐÔ LA RA VÀNG?', so='Federal Reserve History (bài 1971 và bài Luật Dự trữ vàng 1934)', dau='SỰ THẬT', dieu=[
        ('Từ 1933 tới 15/8/1971 được đổi', 'CHÍNH PHỦ NƯỚC NGOÀI'), ('Dân Mỹ giữ vàng thỏi, đồng vàng', 'BỊ CẤM TỪ 1933 (TRỪ TRANG SỨC)'), ('Năm được giữ vàng trở lại', '1974')]),
      say=("Cú lật đầu tiên: theo trang lịch sử của Cục Dự trữ Liên bang Mỹ, từ năm ba mươi ba người được đổi đô la lấy vàng chỉ còn là chính phủ nước ngoài. "
           "Dân Mỹ bị cấm giữ vàng thỏi và đồng vàng, trừ trang sức và đồ sưu tầm, tới năm bảy mươi tư. Tờ một đô năm bảy mốt trong cuốn sổ không đổi được ra vàng.")),
 dict(k='chat', cap=('"NGÀY MAI VẪN', 'ĐÁNG GIÁ NHƯ HÔM NAY"'), cols=CC, moc=True, chat=dict(ten='Ghi chú của Thơ', tv='Lưu lúc 21:05', gio='21:05', mau=X_, msgs=[
        ('me', 'Nixon 15/8/1971: "suspend temporarily" – tạm ngừng'),
        ('me', '"Đồng đô la của anh chị ngày mai vẫn đáng giá như hôm nay"'),
        ('me', 'Hỏi ông: tờ 1 đô của ông giờ mua được gì?')]),
      say=("Thơ ghi lại hai câu: tạm ngừng đổi đô la ra vàng, và đô la ngày mai vẫn đáng giá như hôm nay. "
           "Rồi cô tự hỏi: tờ một đô của ông giờ mua được gì?")),
 # ---------------- CHƯƠNG 2 ----------------
 dict(k='bars', ch='Chương 2 – Ba mươi lăm đô và ba nghìn bảy trăm đô', anh=HCM, cap=('VÀNG THẾ GIỚI 3 NĂM QUA', 'GẦN GẤP ĐÔI'), cols=CC, moc=True,
      top='VÀNG THẾ GIỚI (HĐ TƯƠNG LAI), USD MỘT OUNCE, GIÁ ĐÓNG CỬA · DỮ LIỆU WEB',
      bars=[('13/12/2023', 1997.3, V_, '1.997,3 USD'), ('11/12/2026', 3743.7, G_, '3.743,7 USD')],
      say=("Ba năm qua, giá vàng thế giới gần gấp đôi, từ khoảng hai nghìn lên gần ba nghìn bảy trăm năm mươi đô la một ounce.")),
 dict(k='giay', cap=('TỜ 100 ĐÔ MUA ĐƯỢC', 'BAO NHIÊU GRAM VÀNG?'), cols=CR, moc=True, giay=dict(
        tieu_de='TỜ 100 USD ĐỔI RA VÀNG', so='LBMA Alchemist 102 · dữ liệu web · em tự tính · 1 ounce = 31,1 gram', dau='EM TỰ TÍNH', dieu=[
        ('8/1971 GIÁ CHỢ 43,94 USD', 'KHOẢNG 70,8 GRAM'), ('11/12/2026, giá 3.743,7 USD', 'KHOẢNG 0,83 GRAM'), ('Cùng tờ 100 đô, nay mua được', 'GIẢM HƠN 80 LẦN')]),
      say=("Thơ bấm máy tính. Theo giá chợ London tháng tám năm ấy, tờ một trăm đô mua được khoảng bảy mươi gram vàng. "
           "Hôm nay chưa tới một gram. Lượng vàng mua được giảm hơn tám mươi lần.")),
 D3('pk', (THO, 'noi', 'smile'), (LOC, 'noi', 'smile'), 'PHÒNG KHÁCH · 21 GIỜ 20', ('"VẬY CỨ MUA VÀNG', 'LÀ CHẮC ĂN HẢ ÔNG?"'),
    ("Thơ tròn mắt: vậy cứ mua vàng là chắc ăn hả ông? Ông Lộc gật gù, nhắc lại câu cửa miệng. "
     "Thơ mở ứng dụng ghi chú, gõ số tiền cô định chi cho hai chỉ vàng Tết, rồi đọc cho ông nghe từng dòng.")),
 dict(k='giay', cap=('GIÁ TIỆM MUA VÀO PHẢI LÊN', 'KHOẢNG 3% MỚI HÒA VỐN'), cols=CR, moc=True, giay=dict(
        tieu_de='KẾ HOẠCH CỦA THƠ (VÍ DỤ GIẢ ĐỊNH)', so='Nhẫn tròn 9999 một thương hiệu lớn, sáng 12/12/2026 – Báo Lào Cai · em tự tính', dau='VÍ DỤ', dieu=[
        ('Tiệm bán ra (1 lượng = 10 chỉ)', '135 TRIỆU/LƯỢNG'), ('Tiệm mua vào', '131 TRIỆU/LƯỢNG'), ('Thơ trả cho 2 chỉ', '27 TRIỆU'), ('Bán lại ngay, nhận về', '26,2 TRIỆU')]),
      say=("Bảng giá sáng mười hai tháng mười hai: nhẫn tròn một thương hiệu lớn bán ra một trăm ba mươi lăm triệu đồng mỗi lượng, mua vào một trăm ba mươi mốt triệu. "
           "Với túi tiền anh chị: giá tiệm mua vào phải lên khoảng ba phần trăm thì hai chỉ của Thơ mới hòa vốn.")),
 # ---------------- CHƯƠNG 3 ----------------
 dict(k='giay', ch='Chương 3 – Lần trước: năm 1933', cap=('LẦN TRƯỚC: NĂM 1933', 'DÂN MỸ PHẢI NỘP VÀNG'), cols=CR, moc=True, giay=dict(
        tieu_de='TIN CŨ 1933 · LỆNH 6102 (5/4/1933)', so='American Presidency Project · Federal Reserve History', dau='LẦN TRƯỚC', dieu=[
        ('Hạn nộp vàng cho ngân hàng', 'TRƯỚC 1/5/1933'), ('Được giữ lại tối đa mỗi người', '100 USD'), ('Giá đổi khi nộp', '20,67 USD MỘT OUNCE'), ('Tháng 1/1934 nâng giá lên', '35 USD MỘT OUNCE')]),
      say=("Ông Lộc kể lần trước còn ghê hơn. Năm một nghìn chín trăm ba mươi ba, Tổng thống Roosevelt buộc dân Mỹ nộp vàng cho ngân hàng, giá hai mươi đô la sáu mươi bảy xu một ounce. "
           "Tháng một năm sau, giá được nâng lên ba mươi lăm đô.")),
 dict(k='call', cap=('"HỒI ĐÓ MẸ CỨ NGHĨ', 'GIỮ TIỀN LÀ YÊN"'), cols=CC, moc=True, call=dict(ten='Mẹ', phu='Đang gọi', mau=V_, loi=[
        'Tết mua vàng cho chắc con ạ', 'Hồi trẻ mẹ để tiền trong tủ, mấy năm mất giá hết']),
      say=("Mẹ Thơ gọi, dặn Tết này mua vàng cho chắc, vì hồi trẻ mẹ để tiền mặt trong tủ, mấy năm sau mua được ít hẳn.")),
 dict(k='checklist', anh=HN, cap=('NĂM 1933 VÀ NĂM 1971', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: Tổng thống tự ra lệnh', V_), ('Giống: vài tháng sau đô hạ giá', V_), ('Khác: 1933 dân phải nộp vàng', G_), ('Khác: 1971 đóng băng lương, giá', G_)],
      say=("Giống nhau: Tổng thống tự ra lệnh, và vài tháng sau đô la hạ giá so với vàng. Năm ba mươi tư lên ba mươi lăm đô. Năm bảy mốt, bốn tháng sau giá chính thức nâng lên ba mươi tám đô. "
           "Khác nhau: năm một nghìn chín trăm ba mươi ba, dân phải nộp vàng. Năm bảy mốt, không ai phải nộp, nhưng lương và giá bị đóng băng chín mươi ngày.")),
 D3('pk', (THO, 'noi', 'worried'), (LOC, 'noi', 'worried'), 'PHÒNG KHÁCH · 22 GIỜ', ('MUA HAY CHỜ?', 'THƠ CHƯA QUYẾT ĐƯỢC'),
    ("Thơ úp điện thoại xuống bàn. Tiền giấy thì mất giá, còn vàng thì từng có lúc bị bắt nộp. Cô hỏi ông: vậy rốt cuộc cháu nên giữ cái gì? "
     "Ông Lộc im lặng một lúc, rồi bảo mai cháu ghé hỏi cậu Huy, cái cậu hay nói chuyện tiền trên mạng ấy."), nguoc=True),
 # ---------------- CHƯƠNG 4 ----------------
 D3('vp', ('huy', 'chitay', 'smile'), (THO, 'noi', 'worried'), 'CHIỀU THỨ HAI 14/12 · VĂN PHÒNG', ('"TIỀN THƯỞNG TẾT', 'CHÁU NÊN GIỮ CÁI GÌ?"'),
    ("Chiều thứ Hai, Thơ ghé văn phòng em, mang theo tờ một đô ông cho mượn. Cô hỏi: tiền thưởng Tết, em nên giữ bằng cái gì? "
     "Em không trả lời là mua hay không. Em chỉ xin cô nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (THO, 'noi', 'worried'), 'CHI TIẾT 1 · TỜ 1 ĐÔ', ('CHI TIẾT 1: TỜ 1 ĐÔ', 'VẪN LÀ 1 ĐÔ, MUA ÍT HƠN'),
    ("Chi tiết một, tờ một đô kẹp trong cuốn sổ. Tổng thống hứa ngày mai đồng đô la vẫn đáng giá như hôm nay, và đúng là ngày mai nó vẫn thế. "
     "Nhưng năm mươi lăm năm là chuyện khác. Em mở cho Thơ xem bảng giá của chính nước Mỹ."), nguoc=True),
 dict(k='giay', cap=('100 USD THÁNG 8/1971', 'BẰNG KHOẢNG 824 USD NAY'), cols=CR, moc=True, giay=dict(
        tieu_de='SỨC MUA ĐỒNG ĐÔ LA Ở MỸ · CHỈ SỐ GIÁ TIÊU DÙNG', so='BLS: bảng CPI-U lịch sử · bản tin CPI 10/12/2026 · em tự tính', dau='BLS', dieu=[
        ('CPI tháng 8/1971', '40,8'), ('CPI tháng 11/2026', '336,040'), ('Giá cả tăng (em tính)', 'KHOẢNG 8,2 LẦN'), ('1 đô nay mua được so với 1971', 'KHOẢNG 12%')]),
      say=("Cục Thống kê Lao động Mỹ đo giá một giỏ hàng hóa, gọi là chỉ số giá tiêu dùng. Từ tháng tám năm bảy mốt tới tháng mười một năm nay, giá cả ở Mỹ tăng khoảng tám phẩy hai lần. "
           "Một trăm đô năm ấy bằng khoảng tám trăm hai mươi bốn đô bây giờ. Tờ một đô của ông Lộc chỉ còn mua được khoảng mười hai phần trăm lượng hàng ngày xưa. Điều này nghĩa là gì với anh chị: tiền đồng để két cũng mòn như thế, chỉ khác tốc độ.")),
 D3('vp', ('huy', 'chitay', 'smile'), (THO, 'noi', 'worried'), 'CHI TIẾT 2 · HAI CHỮ "TẠM THỜI"', ('CHI TIẾT 2: "TẠM THỜI"', 'ĐÃ 55 NĂM CHƯA MỞ LẠI'),
    ("Mẹ Thơ nói đúng: tiền nằm im thì mòn dần. Còn chi tiết hai, hai chữ tạm thời. Bài nói năm ấy chỉ tạm ngừng việc đổi đô la ra vàng. Cửa sổ ấy chưa bao giờ mở lại, tới nay đã năm mươi lăm năm. "
     "Theo Văn phòng Sử học Bộ Ngoại giao Mỹ, tới tháng ba năm một nghìn chín trăm bảy mươi ba, cả hệ thống tỷ giá cố định coi như bị bỏ. Tỷ giá cố định tức là các nước giữ tiền mình ở một mức cố định so với đô la. "
     "Luật chơi của đồng tiền có thể đổi sau một tối Chủ nhật, và chữ tạm có khi thành vĩnh viễn.")),
 D3('vp', ('huy', 'chitay', 'smile'), (THO, 'noi', 'worried'), 'CHI TIẾT 3 · CÂU CỬA MIỆNG', ('CHI TIẾT 3: CÂU CỦA ÔNG LỘC', 'ĐÚNG MỘT NỬA'),
    ("Chi tiết ba, câu cửa miệng của ông Lộc: vàng thì không bao giờ mất. Nhìn từ năm bảy mốt tới hôm nay thì đúng. "
     "Nhưng có những đoạn rất dài nó sai. Em mở lại đoạn giữa biểu đồ lúc nãy."), nguoc=True),
 dict(k='hook', cap=('TỪ ĐỈNH THÁNG 1/2026', 'GIÁ ĐÓNG CỬA MẤT 29,6%'), cols=CR, moc=True,
      label='Vàng thế giới USD/ounce – nến tuần, 48 tuần gần nhất · 2026: EM TÍNH TỪ GIÁ ĐÓNG CỬA HĐ TƯƠNG LAI',
      top='2026: EM TÍNH TỪ GIÁ ĐÓNG CỬA HĐ TƯƠNG LAI',
      chart=dict(sym='VANGW', weeks=N2, mas=[(10, (255, 196, 0))],
                 circles=[[i2(PK2[0]), PK2[2], '29/1/2026: đóng cửa 5.318,4 USD', 2.0], [N2 - 1, G2[-1][4], '11/12/2026: 3.743,7 USD', 5.0]]),
      say=("Vòng thứ nhất: ngày hai mươi chín tháng một năm nay, giá đóng cửa lên năm nghìn ba trăm mười tám đô la một ounce. "
           "Vòng thứ hai: thứ Sáu vừa rồi. Em tự tính, mất hai mươi chín phẩy sáu phần trăm. "
           "Với hai chỉ của Thơ: nếu giá tiệm mua vào cũng giảm ba mươi phần trăm, hai mươi bảy triệu chỉ còn bán được hơn mười tám triệu.")),
 dict(k='hook', cap=('16 TUẦN GẦN NHẤT', 'LÊN XUỐNG KHÔNG BÁO TRƯỚC'), cols=CR, moc=True,
      label='Vàng thế giới USD/ounce – nến tuần, 16 tuần gần nhất · giá đóng cửa HĐ tương lai',
      chart=dict(sym='VANGW', weeks=N3, mas=[(5, (255, 196, 0))],
                 circles=[[i3(LW3[0]), LW3[4], 'Tuần 16/11: đóng cửa 3.515,4 USD', 2.0], [N3 - 1, G3[-1][4], '11/12/2026: 3.743,7 USD', 5.0]]),
      say=("Phóng gần, mười sáu tuần qua: tuần giữa tháng mười một, giá đóng cửa chỉ ba nghìn năm trăm mười lăm đô. Ba tuần sau lên lại gần ba nghìn bảy trăm năm mươi. "
           "Người mua vàng Tết không biết mình đứng ở đỉnh sóng hay chân sóng.")),
 dict(k='bars', anh=HN, cap=('VÀNG CŨNG CÓ NHỮNG NĂM DÀI', 'ĐI XUỐNG'), cols=CR, moc=True, top='VÀNG THẾ GIỚI MẤT TỪ ĐỈNH · USAGOLD 17/4/2026 · DỮ LIỆU WEB',
      bars=[('1980 đến 1999', 70, R_, 'Mất 70%, 19 năm'), ('2011 đến 2015', 45, V_, 'Mất 45%'), ('Năm 2026', 29.6, X_, 'Đã mất 29,6%')],
      say=("Tháng một năm một nghìn chín trăm tám mươi, vàng lên tám trăm năm mươi đô la. Năm một nghìn chín trăm chín mươi chín còn gần hai trăm năm mươi, mất bảy mươi phần trăm. "
           "Theo hãng tin AFP, hai mươi tám năm sau mới vượt lại đỉnh ấy. Từ năm hai nghìn không trăm mười một tới năm hai nghìn không trăm mười lăm, vàng cũng mất bốn mươi lăm phần trăm.")),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'KHÔNG CÓ THỨ GÌ CHẮC MÃI'), cols=CC, moc=True,
      items=[('Tiền nằm im thì mòn dần', V_), ('Luật chơi đổi sau một tối', V_), ('Vàng có lúc bắt chờ cả chục năm', V_)],
      say=("Ghép lại: tiền nằm im thì mòn. Luật chơi có thể đổi sau một tối. Vàng giữ giá trị qua nửa thế kỷ, nhưng có lúc bắt người mua đỉnh chờ cả chục năm. "
           "Câu hỏi đúng của Thơ: nếu giá đi xuống, số tiền này cô có chờ được không?")),
 # ---------------- CHƯƠNG 5 ----------------
 dict(k='cards', ch='Chương 5 – Ba con đường cho tiền thưởng của Thơ', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO TIỀN THƯỞNG CỦA THƠ'), cols=CC, moc=True,
      cards=[('DỒN HẾT VÀO VÀNG', 'Mua ngay 2 chỉ', 'Chịu chênh mua bán'), ('CHIA NHỎ', 'Mua một ít làm lộc', 'Phần còn lại để dự phòng'), ('CHƯA MUA', 'Gửi tiết kiệm có kỳ hạn', 'Chấp nhận lỡ nếu vàng lên')],
      say=("Thơ có ba con đường. Một, dồn hết tiền thưởng mua hai chỉ. Hai, mua một ít lấy lộc, phần còn lại để dành phòng thân. "
           "Ba, chưa mua, gửi tiết kiệm có kỳ hạn, chấp nhận lỡ nếu vàng lên. Ba cách để Thơ tự cân, không phải lời khuyên.")),
 dict(k='chat', cap=('TIN NHẮN TỐI THỨ HAI', '"CHÁU CHIA ĐÔI"'), cols=CC, moc=True, chat=dict(ten='Ông Lộc', tv='Đang hoạt động', gio='21:15', mau=G_, msgs=[
        ('me', 'Cháu mua 1 chỉ lấy lộc thôi ông ạ'),
        ('me', 'Còn lại cháu để dành, đủ 3 tháng lương'),
        ('Ông Lộc', 'Ừ. Tờ 1 đô ông giữ để nhớ, không phải để giàu')]),
      say=("Tối thứ Hai, Thơ nhắn ông: cô chỉ mua một chỉ lấy lộc, còn lại để dành đủ ba tháng lương. "
           "Ông Lộc nhắn lại: tờ một đô ông giữ để nhớ, chứ không phải để giàu.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'VÀNG GIẢM 30%, CÓ PHẢI BÁN?'), cols=CC, moc=True,
      items=[('A. Vàng dưới 20% tiền để dành', G_), ('B. Từ 20% tới 50%', V_), ('C. Trên 50%, hoặc tiền vay', R_)],
      say=("Phép thử cho nhà mình. Cộng số vàng đang có và định mua, theo giá tiệm mua vào, chia cho tổng tiền để dành cả nhà. "
           "A, dưới hai mươi phần trăm: giá có xuống ba mươi phần trăm vẫn ngủ được. B, từ hai mươi tới năm mươi phần trăm: cần thêm tiền mặt dự phòng. "
           "C, trên năm mươi phần trăm, hoặc mua bằng tiền vay. Mốc này em tự đặt để soi.")),
 dict(k='noti', cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KHI MUA VÀNG TẾT'), cols=CC, moc=True, noti=dict(gio='21:30', ngay='Thứ Hai 14/12', items=[
        ('Nhắc việc', 'Thơ tự đặt', '1. Chênh giá mua vào, bán ra ở tiệm', V_),
        ('Nhắc việc', 'Thơ tự đặt', '2. Giá vàng thế giới và đồng đô la', V_),
        ('Nhắc việc', 'Thơ tự đặt', '3. Lạm phát Mỹ hằng tháng (BLS)', V_)]),
      say=("Ba điều nên theo dõi, cũng là ba lời nhắc Thơ tự đặt: chênh giá mua vào, bán ra ở tiệm; giá vàng thế giới và đồng đô la; số lạm phát Mỹ hằng tháng. "
           "Giá vàng thế giới em cập nhật hằng ngày trên web chứng khoán Huy Nguyễn chấm com.")),
 D3('pk', (LOC, 'noi', 'smile'), (THO, 'noi', 'relief'), 'KẾT · TỐI THỨ BA · PHÒNG KHÁCH', ('TỜ 1 ĐÔ VỀ LẠI CUỐN SỔ', 'KÈM MỘT TỜ GIẤY MỚI'),
    ("Tối thứ Ba, Thơ trả tờ một đô cho ông. Ông kẹp nó lại vào cuốn sổ. Lần này Thơ kẹp thêm một mẩu giấy: năm bảy mốt, một trăm đô mua khoảng bảy mươi gram vàng theo giá chợ. "
     "Bên dưới cô ghi: năm tám mươi mua đỉnh, chờ hai mươi tám năm. Ông Lộc đọc, cười, rồi sửa câu cửa miệng: vàng không mất, nhưng có lúc bắt mình chờ rất lâu."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'VÀNG CHIẾM BAO NHIÊU?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: vàng chiếm bao nhiêu trong tiền để dành nhà anh chị, A, B hay C? "
           "Nhà nào còn giữ tiền cũ như ông Lộc, kể em nghe nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Giá Vàng: Mỹ Chốt 35 USD Năm 1971, Nay 3.744: Đô La Còn Gì?'
MT = ("Tối Chủ nhật 15/8/1971, phim cao bồi Bonanza đang đến giờ chiếu thì Tổng thống Mỹ lên sóng: tạm ngừng đổi đô la ra vàng. Năm ấy một ounce vàng có giá chính thức 35 USD; "
      "ngày 11/12/2026 giá đóng cửa hợp đồng tương lai là 3.743,7 USD (giá chợ London tháng 8/1971 đã khoảng 44 USD). Ông Lộc, 70 tuổi, còn giữ một tờ 1 đô cũ; cháu gái Thơ đang tính lấy tiền thưởng mua vàng Tết. "
      "Ba chi tiết, một lần trước (năm 1933) và một phép thử 5 phút.\n\n"
      "Nguồn số liệu:\n"
      "• Federal Reserve History, \"Nixon Ends Convertibility of U.S. Dollars to Gold and Announces Wage/Price Controls\" (viết 22/11/2013): 13–15/8/1971 Nixon và 15 cố vấn họp ở Trại David; tối 15/8/1971 phát biểu; "
      "đô la đổi ra vàng ở giá cố định 35 USD/ounce, sau đó chính phủ nước ngoài không còn đổi được; đóng băng lương, giá 90 ngày; phụ thu nhập khẩu 10%\n"
      "• The American Presidency Project (UCSB), bài nói 15/8/1971 \"The Challenge of Peace\": \"suspend temporarily the convertibility of the dollar into gold\"; \"your dollar will be worth just as much tomorrow as it is today\"\n"
      "• LBMA Alchemist số 102 (Adrian Ash): bài nói lúc 21 giờ giờ miền Đông Mỹ, thay tập phim Bonanza trên kênh NBC. LBMA Alchemist số 102 (Rachel M Harvey) \"15 August 1971 and the London gold market\": giá chợ London 42,47 USD cuối 7/1971, 43,94 USD ngày 9/8/1971\n"
      "• Federal Reserve History \"The Smithsonian Agreement\": 12/1971 giá vàng chính thức nâng lên 38 USD/ounce (đô la hạ giá khoảng 8,5% so với vàng)\n"
      "• Office of the Historian, Bộ Ngoại giao Mỹ, \"Nixon and the End of the Bretton Woods System, 1971–1973\": 12/1971 đô la hạ giá (Smithsonian), 2/1973 hạ giá tiếp, 3/1973 hệ thống tỷ giá cố định coi như bị bỏ\n"
      "• Lần trước: Lệnh hành pháp 6102 ngày 5/4/1933 (American Presidency Project): nộp vàng trước 1/5/1933, mỗi người giữ tối đa 100 USD; Federal Reserve History \"Gold Reserve Act of 1934\": "
      "giá 20,67 USD/ounce nâng lên 35 USD (30/1/1934); năm 1974 công dân Mỹ được sở hữu vàng trở lại\n"
      "• BLS (Cục Thống kê Lao động Mỹ): CPI-U tháng 8/1971 = 40,8 (bảng CPI-U lịch sử); tháng 11/2026 = 336,040, tăng 3,7% so cùng kỳ (bản tin 10/12/2026)\n"
      "• USAGOLD 17/4/2026: vàng 850 USD (1/1980) còn gần 250 USD (1999), mất 70% trong 19 năm; 1.920 USD (9/2011) còn 1.050 USD cuối 2015, giảm 45%. Mail & Guardian (AFP) 3/1/2008: vàng vượt kỷ lục 28 năm 850 USD\n"
      "• Báo Lào Cai 12/12/2026: sáng 12/12 vàng miếng SJC mua 131,3 – bán 135,3 triệu/lượng; nhẫn tròn 9999 Hưng Thịnh Vượng (DOJI) mua 131 – bán 135 triệu/lượng\n"
      "• Giá vàng thế giới và biểu đồ: giá đóng cửa ngày hợp đồng tương lai vàng, dữ liệu chungkhoanhuynguyen.com cập nhật 13/12/2026: 11/12/2026 = 3.743,7 USD/ounce; 13/12/2023 = 1.997,3; "
      "đóng cửa cao nhất 5.318,4 USD ngày 29/1/2026 (thấp hơn đỉnh trong phiên). Nến tuần dựng từ giá đóng cửa ngày. 35 USD năm 1971 là giá chính thức, không phải giá chợ London\n"
      "• Em tự tính: 3.743,7 ÷ 35 ≈ 107 lần; 100 USD theo giá chợ 9/8/1971 = 100 ÷ 43,94 × 31,1035 ≈ 70,8 gram vàng, nay 100 ÷ 3.743,7 × 31,1035 ≈ 0,83 gram (3.743,7 ÷ 43,94 ≈ 85 lần); 1 ounce = 31,1035 gram ≈ 8,3 chỉ; 2 chỉ bán lại 26,2 triệu × 0,7 ≈ 18,3 triệu nếu giá mua vào giảm 30%; CPI 336,040 ÷ 40,8 ≈ 8,24 → 100 USD tháng 8/1971 ≈ 824 USD nay, "
      "1 USD nay mua được khoảng 12% lượng hàng năm 1971; 1 − 3.743,7 ÷ 5.318,4 ≈ 29,6%. Ví dụ giả định Thơ: 2 chỉ × 13,5 triệu = 27 triệu, bán lại ngay 2 × 13,1 = 26,2 triệu (mất 0,8 triệu, khoảng 3%). "
      "Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Giá vàng thế giới, đô la cập nhật hằng ngày: https://chungkhoanhuynguyen.com/the-gioi-hang-hoa.html\n"
      "Muốn tính phần vàng vừa sức cho nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-18', gio_goi_y='20:00', gio='20:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Bản dài của Short top view tuần (748 view) "15/8/1971: phim đang chiếu thì Tổng thống Mỹ lên sóng"; dùng được tới trước Tết Đinh Mùi',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá vàng', 'giá vàng thế giới', 'Nixon 1971', 'cú sốc Nixon', 'Bretton Woods', 'đô la mất giá', 'bản vị vàng', 'mua vàng Tết', 'lạm phát Mỹ', 'lịch sử giá vàng', 'chứng khoán Huy Nguyễn'],
    bia_hook=['TỜ 1 ĐÔ CŨ', 'CÒN MUA GÌ?'], badge='TIN CŨ 15/8/1971', bia_anh=HCM,
    bia_hook_b=['CHỐT 35 USD', 'NAY 3.744 USD'], badge_b='USD MỘT OUNCE VÀNG',
    bia_hook_c=['ĐANG XEM PHIM', 'CẮT NGANG???'], badge_c='TỐI CHỦ NHẬT 15/8/1971',
    reel_hook='PHIM ĐANG CHIẾU|TỔNG THỐNG MỸ LÊN SÓNG???',
    fb_post=("Tối Chủ nhật 15/8/1971, phim đang chiếu thì Tổng thống Mỹ lên sóng: tạm ngừng đổi đô la ra vàng.\n"
             "👉 Năm 1971: 1 ounce vàng giá chính thức 35 USD – ngày 11/12/2026 đóng cửa 3.743,7 USD\n👉 Nhưng vàng cũng từng mất 70% (1980–1999) và 28 năm mới vượt lại đỉnh\n"
             "Tết này mua vàng: vàng chiếm bao nhiêu phần tiền để dành nhà anh chị?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: GIÁ VÀNG 35 USD NĂM 1971, NAY 3.744 USD (NV1 14/12/2026). %d cảnh 3D + 2 nến tuần vàng có chú thích.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'VANGW': GW[::-1]}, open(LO + '/px_tuan.json', 'w'), ensure_ascii=False)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ndt = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ndt, len(S)))
    print('nến', N1, G1[0], G1[-1], '| N2', PK2, G2[-1])
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
