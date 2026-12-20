# -*- coding: utf-8 -*-
# NV1 21/12/2026 – VIDEO DÀI kênh chính "Lãi Vay Mua Nhà Hết Ưu Đãi 7%: Vay 2 Tỷ Trả Thêm Bao Nhiêu?" (KEY CH2312LV, lô 20261221_0202, đăng thứ Tư 23/12/2026 12:00)
# KIỂM NĂM: mọi bài dưới đây đã mở trang gốc 21/12/2026 và đọc ngày đăng; bài dnse "Một ngân hàng đưa lãi suất vay mua nhà lên gần 14%" là 1/2/2026 (một chi nhánh, cố định 24 tháng) –
#   KHÔNG dùng làm mức chung, không lên bìa. Bài cafeland "quốc doanh chạm 13,5" không mở được => KHÔNG dùng.
# Nguồn:
#  - Báo Đầu tư 8/11/2024 14:09 "Cập nhật lãi vay mua nhà tháng 11/2024": ưu đãi cố định 24 tháng ở nhóm quốc doanh 6,5% đến 7%/năm; thả nổi sau ưu đãi khi ấy khoảng 8,7–11,7%/năm.
#  - VTC News 14/10/2024: công thức thả nổi nhiều NH = lãi tham chiếu (thường lãi tiền gửi 12 tháng) + biên độ khoảng 3–3,5 điểm.
#  - Viettimes 25/10/2026: khảo sát lãi sau ưu đãi – nhóm quốc doanh khoảng 10–12%/năm; tư nhân có nơi từ 12%, có nơi tới 15%; DXS-FERI: có thể 13–16%.
#  - VnBusiness 14/12/2026 13:53 "Lãi vay mua nhà lên tới 12%, khó hạ nhiệt trong nửa đầu năm 2027": lãi ƯU ĐÃI ở nhiều NH 8,5–12%/năm; triển vọng giảm nửa đầu 2027 không khả quan;
#    SHS Research DỰ BÁO lãi huy động thực tế quanh 8,3–9%/năm đến hết quý II/2027.
#  - VTC News 9/2/2023 (khảo sát 12 NH): "thời gian hưởng lãi suất ưu đãi chỉ cố định ... trong 3 tháng đầu", từ tháng thứ tư thả nổi.
#  - Báo Pháp luật VN (Doanh nhân) 12/12/2026: Cushman & Wakefield – lãi CỐ ĐỊNH bình quân quý III/2026 khoảng 10,9%/năm; DKRA: khi thả nổi có thể 13–16%/năm (11 NH, không nêu tên).
#  - CafeF 14/12/2026 10:38: người vay kể hợp đồng ghi "cộng thêm 3,5%" so với lãi cơ sở/tham chiếu; một hộ trả 17 triệu nay 25 triệu/tháng.
#  - Lần trước: Báo Đầu tư 21/2/2023: một người vay gần 1 tỷ, lãi từ 10% cuối 8/2022 lên 14,5%/năm (biên độ 4,5%).
#    VTC News 9/2/2023: một người vay 800 triệu kể lãi lên tới 15%/năm; chuyên gia khuyên chỉ dành tối đa 40% thu nhập tháng cho nhà ở.
#    VnExpress 28/3/2024: thả nổi nhóm quốc doanh quanh 9–10%/năm, tư nhân có nơi trên 12%; thả nổi khoản vay hiện hữu hạ khoảng 2–3 điểm.
# Em tự tính (trả GỐC ĐỀU, DƯ NỢ GIẢM DẦN): vay 2.000 tr, 240 kỳ, gốc mỗi kỳ 2.000/240 = 8,33 tr.
#   Kỳ 1 (7%): 8,33 + 2.000x7%/12 = 20,0 tr. Kỳ 24 (7%): dư nợ đầu kỳ 2.000 − 23x8,33 = 1.808,3 tr -> lãi 10,55 -> trả 18,88 tr.
#   Kỳ 25 (11%): dư nợ 1.800 tr -> lãi 1.800x11%/12 = 16,5 -> trả 24,83 tr; chênh 5,95 tr (gần 6 tr). Nếu 13%: 8,33 + 19,5 = 27,83 tr (chênh 8,95).
#   Thu nhập giả định 40 tr (anh 28 + chị 12): 18,88/40 = 47%; 24,83/40 = 62%. Trả bớt 100 tr gốc ở 11%: lãi giảm 0,92 tr/tháng.
#   Đối chiếu trả ĐỀU (niên kim): 7% -> 15,51 tr/tháng; dư nợ sau 24 kỳ 1.901,4 tr; 11% còn 216 kỳ -> 20,25 tr; chênh 4,74 tr.
# Anh Minh Quân (36, kỹ sư phần mềm Hà Nội), vợ chị Hà My (giáo viên), anh Tùng (đồng nghiệp) là nhân vật hư cấu; khoản vay 2 tỷ giải ngân 20/11/2024,
#   cố định 7% 24 tháng, biên độ 3,5, lãi mới 11%, thu nhập 40 tr là giả định (nằm trong các khoảng báo nêu).
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261221_0202'
KEY = 'CH2312LV'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

QUAN = 'quang'; MY = 'trang'; TUNG = 'cuong'
S = [
 dict(k='noti', ch='Mở đầu', cap=('KỲ TRẢ NỢ THỨ 25', 'TỪ GẦN 19 LÊN GẦN 25 TRIỆU'), cols=CR, noti=dict(gio='06:30', ngay='Thứ Sáu 18/12', items=[
        ('Ngân hàng', 'Thông báo khoản vay mua nhà', 'Kỳ 25 (20/12): 24.833.000 đ · lãi suất 11%/năm', R_),
        ('Ghi chú', 'Chị Hà My', 'Tháng trước mình trả 18.881.000 đ', V_)]),
      say=("Nếu khoản trả góp nhà anh chị tháng này bỗng tăng gần sáu triệu đồng, anh chị sẽ cắt khoản nào? "
           "Sáu rưỡi sáng thứ Sáu, anh Minh Quân, ba mươi sáu tuổi, kỹ sư phần mềm ở Hà Nội, đọc tin nhắn ngân hàng. "
           "Kỳ trả nợ thứ hai mươi lăm của khoản vay mua nhà: hai mươi tư triệu tám trăm ba mươi ba nghìn đồng. Tháng trước, anh chỉ trả gần mười chín triệu.")),
 D3('cf', (TUNG, 'noi', 'smile'), (QUAN, 'dienthoai', 'worried'), 'TRƯA THỨ SÁU · QUÁN CÀ PHÊ VỈA HÈ', ('"HAI NĂM ƯU ĐÃI', 'HẾT NHANH THẾ À?"'),
    ("Trưa thứ Sáu, ở quán cà phê vỉa hè, anh Quân chìa điện thoại cho anh Tùng, đồng nghiệp. "
     "Hai năm trước, vợ chồng anh vay hai tỷ, trả trong hai mươi năm. Hai mươi tư tháng đầu, lãi cố định bảy phần trăm. "
     "Tháng thứ hai mươi lăm, ưu đãi hết. Anh Tùng hỏi hợp đồng ghi lãi sau ưu đãi tính thế nào. Anh Quân chỉ nhớ một dòng chữ nhỏ chưa đọc kỹ.")),
 dict(k='bignum', short=True, anh=HN, cap=('KỲ 24: GẦN 19 TRIỆU', 'KỲ 25: GẦN 25 TRIỆU'), cols=CR,
      value=24.8, fmt='{:,.1f}', unit=' TRIỆU', top='TIỀN TRẢ KỲ 25 (GỐC + LÃI) · VAY 2 TỶ, 20 NĂM · LÃI 7% LÊN 11% · EM TỰ TÍNH, VÍ DỤ GIẢ ĐỊNH',
      sub='Trả gốc đều, lãi tính trên dư nợ giảm dần', col=R_,
      say=("Và đây là cú lật. Khoản vay không đổi, nhưng lãi từ bảy phần trăm thành mười một phần trăm, "
           "khoản trả mỗi tháng tăng gần sáu triệu đồng, em tự tính. "
           "Cuối phim có phép thử năm phút cho khoản vay nhà anh chị.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng chữ nhỏ trong hợp đồng', V_), ('2. Tờ rơi ở bảng tin chung cư', V_), ('3. Tờ giấy nhớ trên tủ lạnh', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, dòng chữ nhỏ trong hợp đồng vay mà anh Quân chưa đọc kỹ. "
           "Hai, tờ rơi dán ở bảng tin chung cư nhà anh. Ba, tờ giấy nhớ chị Hà My dán trên cửa tủ lạnh.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Tháng thứ hai mươi lăm trả thêm bao nhiêu?', cap=('VAY 2 TỶ, 20 NĂM', 'GỐC MỖI THÁNG 8,33 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='KHOẢN VAY NHÀ ANH QUÂN (VÍ DỤ GIẢ ĐỊNH)', so='Giải ngân 20/11/2024 · trả gốc đều, dư nợ giảm dần', dau='EM TÍNH', dieu=[
        ('Số tiền vay, thời hạn', '2 TỶ · 240 THÁNG'), ('Gốc trả mỗi tháng', '8,33 TRIỆU'), ('Lãi 24 tháng đầu (cố định)', '7%/NĂM')]),
      say=("Em tính theo cách trả gốc đều, lãi tính trên dư nợ giảm dần. "
           "Dư nợ là số tiền còn nợ. Hai tỷ chia hai trăm bốn mươi tháng, mỗi tháng gốc tám triệu ba trăm ba mươi ba nghìn đồng. "
           "Lãi bằng dư nợ nhân lãi suất năm, chia mười hai.")),
 dict(k='giay', cap=('KỲ 24: 18,88 TRIỆU', 'KỲ 25: 24,83 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='TIỀN TRẢ MỖI THÁNG (EM TỰ TÍNH)', so='Dư nợ sau 24 kỳ: 1,8 tỷ', dau='EM TÍNH', dieu=[
        ('Kỳ 24 · lãi 7%', '8,33 + 10,55 = 18,88 TR'), ('Kỳ 25 · lãi 11%', '8,33 + 16,50 = 24,83 TR'), ('Chênh mỗi tháng', 'GẦN 6 TRIỆU')]),
      say=("Sau hai mươi tư kỳ, còn nợ một tỷ tám trăm triệu. "
           "Kỳ hai mươi tư, lãi bảy phần trăm, tổng trả gần mười chín triệu. Kỳ hai mươi lăm, lãi mười một phần trăm, tiền lãi riêng đã mười sáu triệu rưỡi, cộng gốc là gần hai mươi lăm triệu. "
           "Điều này nghĩa là gì với túi tiền anh chị? Mỗi tháng thêm gần sáu triệu, một năm hơn bảy mươi triệu, nếu lãi giữ nguyên.")),
 dict(k='giay', cap=('THU NHẬP 2 VỢ CHỒNG 40 TRIỆU', 'TRẢ NỢ TỪ 47% LÊN 62%'), cols=CR, moc=True, giay=dict(
        tieu_de='SO VỚI THU NHẬP (VÍ DỤ GIẢ ĐỊNH)', so='Anh Quân 28 triệu · chị Hà My 12 triệu', dau='EM TÍNH', dieu=[
        ('Kỳ 24 chia thu nhập', 'KHOẢNG 47%'), ('Kỳ 25 chia thu nhập', 'KHOẢNG 62%'), ('Còn lại để sống', 'TỪ 21 XUỐNG 15 TRIỆU')]),
      say=("Anh Quân nhận khoảng hai mươi tám triệu một tháng, chị Hà My dạy cấp hai, khoảng mười hai triệu, số giả định. "
           "Phần còn lại để sống, nuôi một cháu nhỏ, từ khoảng hai mươi mốt triệu xuống khoảng mười lăm triệu. Tức là trả nợ từ khoảng bốn mươi bảy phần trăm thu nhập lên khoảng sáu mươi hai phần trăm.")),
 dict(k='noti', cap=('LÃI CỐ ĐỊNH BÌNH QUÂN', 'QUÝ III/2026: 10,9%'), cols=CC, moc=True, noti=dict(gio='12:40', ngay='Thứ Sáu 18/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Pháp luật VN · 12/12/2026', 'Lãi cố định vay mua nhà bình quân quý III khoảng 10,9%', V_)]),
      say=("Anh Tùng mở tin. Ngày mười hai tháng Mười Hai, Báo Pháp luật Việt Nam dẫn một công ty tư vấn: lãi cố định vay mua nhà bình quân quý ba khoảng mười phẩy chín phần trăm. "
           "Lưu ý, đây là lãi cố định cho khoản vay mới, chưa phải lãi thả nổi, và là vay mua nhà, không phải đất nền.")),
 D3('nh', (QUAN, 'noi', 'worried'), None, 'SÁNG THỨ BẢY · QUẦY TÍN DỤNG', ('"SAO LÃI NHÀ ANH', 'LÀ MƯỜI MỘT Ạ?"'),
    ("Sáng thứ Bảy, anh ra quầy hỏi vì sao lãi nhà anh lại là mười một phần trăm. "
     "Cô nhân viên giải thích: hết hai mươi tư tháng cố định, khoản vay chuyển sang lãi thả nổi. Thả nổi là lãi điều chỉnh theo kỳ, có thể lên, có thể xuống. "
     "Kỳ điều chỉnh của anh là ba tháng một lần."), nv=True),
 D3('nh', (QUAN, 'dienthoai', 'worried'), None, 'SÁNG THỨ BẢY · QUẦY TÍN DỤNG', ('"CÔNG THỨC NẰM SẴN', 'TRONG HỢP ĐỒNG ANH Ạ"'),
    ("Anh hỏi ai quyết con số đó. Cô bảo công thức nằm sẵn trong hợp đồng anh đã ký. "
     "Anh hỏi trả bớt nợ trước hạn được không, cô dặn anh đọc mục phí trả nợ trước hạn rồi quay lại."), nguoc=True, nv=True),
 dict(k='call', cap=('"EM CHỤP GIÚP ANH', 'TỜ RƠI Ở BẢNG TIN"'), cols=CC, moc=True, call=dict(ten='Hà My', phu='Đang gọi', mau=G_, loi=[
        'Lãi mới là mười một phần trăm em ạ', 'Em chụp giúp anh tờ rơi ở bảng tin', 'Tối nay mình ngồi tính lại']),
      say=("Anh gọi cho vợ. Chị Hà My vừa đón con về. Anh nhờ chị chụp tờ rơi quảng cáo chuyển khoản vay sang ngân hàng khác dán ở đó.")),
 dict(k='chat', cap=('"ANH MANG CẢ HỢP ĐỒNG', 'VỀ NHÉ"'), cols=CC, moc=True, chat=dict(ten='Hà My', tv='Đang hoạt động', gio='10:15', mau=G_, msgs=[
        ('Hà My', 'Em gửi ảnh tờ rơi rồi đó'),
        ('me', 'Ừ, tối anh mang cả hợp đồng về'),
        ('Hà My', 'Em sửa lại tờ giấy trên tủ lạnh')]),
      say=("Chị nhắn đã gửi ảnh, tối nay sẽ sửa tờ giấy nhớ trên tủ lạnh. Anh chưa hiểu để làm gì.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Lần trước: cuối năm 2022, đầu năm 2023', cap=('2/2023: TỪ 10% LÊN 14,5%', 'MỘT NGƯỜI VAY GẦN 1 TỶ'), cols=CC, moc=True, giay=dict(
        tieu_de='LÃI VAY MUA NHÀ · ĐẦU NĂM 2023', so='Báo Đầu tư 21/2/2023 · VTC News 9/2/2023', dau='LẦN TRƯỚC', dieu=[
        ('Một người vay gần 1 tỷ, TP.HCM', '10% LÊN 14,5%'), ('Một người vay 800 triệu, Hà Nội', 'LÃI TỚI 15%'), ('Khảo sát 12 ngân hàng, 2/2023', '4,99% ĐẾN 11,7%')]),
      say=("Lần trước là cuối năm hai nghìn không trăm hai mươi hai, đầu năm hai nghìn không trăm hai mươi ba. "
           "Báo Đầu tư kể một người vay gần một tỷ, lãi từ mười phần trăm cuối tháng Tám lên mười bốn phẩy năm phần trăm.")),
 dict(k='giay', cap=('3/2024: THẢ NỔI QUỐC DOANH', 'QUANH 9% ĐẾN 10%'), cols=CC, moc=True, giay=dict(
        tieu_de='MỘT NĂM SAU · THÁNG 3/2024', so='Tóm tắt theo VnExpress 28/3/2024', dau='LẦN TRƯỚC', dieu=[
        ('Thả nổi nhóm quốc doanh', 'QUANH 9% ĐẾN 10%'), ('Một số ngân hàng tư nhân', 'TRÊN 12%'), ('Thả nổi khoản vay cũ', 'HẠ KHOẢNG 2 ĐẾN 3 ĐIỂM')]),
      say=("Cuối tháng Ba năm hai nghìn không trăm hai mươi tư, VnExpress ghi nhận lãi thả nổi nhóm quốc doanh quanh chín phần trăm đến mười phần trăm. "
           "Vài ngân hàng tư nhân vẫn trên mười hai phần trăm. "
           "Một điểm phần trăm là cộng thêm một, như từ bảy phần trăm lên tám phần trăm. Lãi thả nổi khoản vay cũ khi ấy hạ khoảng hai đến ba điểm phần trăm.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: hết ưu đãi, lãi nhảy vọt', V_), ('Giống: quốc doanh thấp hơn TN', V_), ('Khác: 2023 có gói ưu đãi 3 tháng', G_), ('Khác: nay có DỰ BÁO tới Q2/2027', R_)],
      say=("Hai điểm giống. Cả hai lần, lãi nhảy vài điểm khi hết ưu đãi hoặc tới kỳ điều chỉnh. "
           "Và cả hai lần, lãi thả nổi nhóm quốc doanh đều thấp hơn nhiều ngân hàng tư nhân. "
           "Hai điểm khác. Đầu năm hai nghìn không trăm hai mươi ba, VTC News ghi nhận có gói ưu đãi chỉ cố định ba tháng đầu, còn anh Quân được cố định hai mươi tư tháng. "
           "Và lần này, báo dẫn một dự báo: công ty chứng khoán SHS cho rằng lãi huy động còn ở mức cao tới hết quý hai năm hai nghìn không trăm hai mươi bảy. Đó mới là dự báo.")),
 D3('pk', (QUAN, 'noi', 'worried'), (MY, 'noi', 'smile'), 'TỐI THỨ BẢY · NHÀ ANH QUÂN', ('"MÌNH CÓ PHẢI BÁN NHÀ', 'NHƯ NGƯỜI TA KHÔNG ANH?"'),
    ("Tối thứ Bảy, chị Hà My hỏi ba câu. Lãi mười một phần trăm ở đâu ra? Có chuyển ngân hàng khác được không? "
     "Và có phải bán nhà như người ta năm ấy không? Anh Quân hẹn sáng thứ Hai đi hỏi cho rõ.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (QUAN, 'noi', 'worried'), 'SÁNG THỨ HAI · VĂN PHÒNG', ('"MƯỜI MỘT PHẦN TRĂM', 'Ở ĐÂU RA HẢ ANH?"'),
    ("Sáng thứ Hai, anh Quân ghé em. Câu tháng hai mươi lăm trả thêm bao nhiêu, em đã tính: gần sáu triệu. "
     "Ba câu của chị Hà My, em ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (QUAN, 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG CHỮ NHỎ TRONG HỢP ĐỒNG', ('CHI TIẾT 1: THAM CHIẾU', 'CỘNG BIÊN ĐỘ 3,5 ĐIỂM'),
    ("Chi tiết một, dòng chữ nhỏ trong hợp đồng. Nó ghi: lãi sau ưu đãi bằng lãi tham chiếu cộng biên độ ba phẩy năm điểm phần trăm. "
     "Lãi tham chiếu là con số ngân hàng tự công bố theo từng kỳ. Biên độ là phần cộng thêm, cố định suốt khoản vay. "
     "Theo VTC News tháng Mười năm hai nghìn không trăm hai mươi tư, nhiều ngân hàng dùng biên độ khoảng ba điểm đến ba phẩy năm điểm. "
     "Với khoản vay này, tham chiếu bảy phẩy năm, cộng ba phẩy năm, ra mười một. Tham chiếu bảy phẩy năm phần trăm là số em giả định; ngân hàng anh chị có thể cao hơn, vì SHS dự báo lãi huy động thực tế quanh tám phẩy ba đến chín phần trăm."), nguoc=True),
 dict(k='giay', cap=('THẢ NỔI QUỐC DOANH 10% ĐẾN 12%', 'TƯ NHÂN CÓ NƠI TỚI 15%'), cols=CC, moc=True, giay=dict(
        tieu_de='LÃI SAU ƯU ĐÃI · KHẢO SÁT THÁNG 10/2026', so='Tóm tắt theo Viettimes 25/10/2026', dau='TIN THẬT', dieu=[
        ('Nhóm ngân hàng quốc doanh', 'KHOẢNG 10% ĐẾN 12%'), ('Một số ngân hàng tư nhân', 'TỪ 12%, CÓ NƠI 15%'), ('Đơn vị tư vấn nhận định', 'CÓ THỂ 13% ĐẾN 16%')]),
      say=("Mỗi ngân hàng tự đặt lãi tham chiếu riêng, nên cùng một biên độ, mỗi nơi ra một mức khác. "
           "Theo khảo sát Viettimes cuối tháng Mười, lãi sau ưu đãi nhóm quốc doanh khoảng mười đến mười hai phần trăm. Tư nhân có nơi tới mười lăm phần trăm. "
           "Điều này nghĩa là gì với túi tiền anh chị? Mười một phần trăm của anh Quân nằm trong khoảng nhóm quốc doanh mà Viettimes khảo sát hồi tháng Mười. Nếu là mười ba phần trăm, kỳ này phải trả gần hai mươi tám triệu, em tự tính.")),
 D3('vp', ('huy', 'chitay', 'smile'), (QUAN, 'noi', 'worried'), 'CHI TIẾT 2 · TỜ RƠI Ở BẢNG TIN', ('CHI TIẾT 2: ƯU ĐÃI MỚI', 'NAY 8,5% ĐẾN 12%'),
    ("Chi tiết hai, tờ rơi chuyển khoản vay ở bảng tin chung cư. Chuyển khoản vay là vay ngân hàng mới để trả hết nợ ngân hàng cũ. "
     "Nhưng theo VnBusiness, lãi ưu đãi ở nhiều ngân hàng nay đã tám phẩy năm đến mười hai phần trăm, không còn quanh bảy phần trăm như hai năm trước. "
     "Hết ưu đãi mới, khoản vay lại thả nổi."), nguoc=True),
 dict(k='giay', cap=('CHUYỂN KHOẢN VAY:', 'CỘNG HẾT PHÍ RỒI MỚI SO'), cols=CC, moc=True, giay=dict(
        tieu_de='TRƯỚC KHI CHUYỂN KHOẢN VAY (EM LIỆT KÊ)', so='Số cụ thể theo hợp đồng của từng nhà', dau='EM TÍNH', dieu=[
        ('Phí trả nợ trước hạn ở ngân hàng cũ', 'XEM HỢP ĐỒNG'), ('Phí thẩm định, công chứng mới', 'HỎI NGÂN HÀNG MỚI'), ('Lãi sau ưu đãi mới', 'CŨNG THẢ NỔI')]),
      say=("Muốn so đúng, anh chị cộng phí trả nợ trước hạn ở ngân hàng cũ, phí thẩm định, công chứng ở ngân hàng mới. Rồi xem lãi sau ưu đãi mới tính thế nào. "
           "Tờ rơi không trả lời câu đó, chỉ hợp đồng mới trả lời.")),
 D3('vp', ('huy', 'chitay', 'smile'), (QUAN, 'noi', 'worried'), 'CHI TIẾT 3 · TỜ GIẤY NHỚ TRÊN TỦ LẠNH', ('CHI TIẾT 3: CHUYÊN GIA KHUYÊN', 'TỐI ĐA 40% THU NHẬP'),
    ("Chi tiết ba, tờ giấy nhớ trên tủ lạnh. Đó là bảng chi tiêu tháng chị Hà My ghi tay. "
     "Theo VTC News tháng Hai năm hai nghìn không trăm hai mươi ba, chuyên gia khuyên chỉ dành tối đa bốn mươi phần trăm thu nhập tháng cho nhà ở. "
     "Lúc còn ưu đãi, nhà anh Quân đã ở khoảng bốn mươi bảy phần trăm. Từ kỳ này là sáu mươi hai phần trăm."), nguoc=True),
 dict(k='bars', anh=HN, cap=('TRẢ NỢ SO VỚI THU NHẬP', 'MỐC CHUYÊN GIA: 40%'), cols=CR, moc=True,
      top='TIỀN TRẢ NỢ CHIA THU NHẬP 40 TRIỆU · VÍ DỤ GIẢ ĐỊNH, EM TỰ TÍNH · MỐC 40%: VTC NEWS 9/2/2023',
      bars=[('Mốc chuyên gia', 40, G_, '40%'), ('Kỳ 24, lãi 7%', 47, V_, '47%'), ('Kỳ 25, lãi 11%', 62, R_, '62%')],
      say=("Đây là lý do chị Hà My sửa tờ giấy. Muốn về gần mốc ấy, nhà anh phải cắt chi, tăng thu, hoặc trả bớt gốc. "
           "Ví dụ, trả bớt một trăm triệu tiền gốc, ở lãi mười một phần trăm, tiền lãi mỗi tháng giảm khoảng chín trăm nghìn đồng, em tự tính.")),
 D3('vp', ('huy', 'chitay', 'smile'), (QUAN, 'noi', 'relief'), 'TRẢ LỜI BA CÂU CỦA CHỊ HÀ MY', ('11% = THAM CHIẾU + 3,5', 'CHƯA PHẢI BÁN NHÀ'),
    ("Vậy em trả lời thẳng ba câu. Mười một phần trăm là lãi tham chiếu cộng biên độ ba phẩy năm trong hợp đồng, ba tháng đổi một lần. "
     "Chuyển ngân hàng được, nhưng ưu đãi mới đã cao hơn hai năm trước, phải cộng hết phí rồi mới biết lời hay lỗ. "
     "Còn bán nhà thì chưa cần: nhà anh vẫn trả được, nhưng khoản trả vượt xa mốc chuyên gia, nên phải co chi tiêu. Lãi sẽ đi đâu, em không đoán.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho khoản vay hai tỷ', anh=HN, cap=('3 CON ĐƯỜNG', 'KHI HẾT ƯU ĐÃI'), cols=CC, moc=True,
      cards=[('GIỮ, TRẢ BỚT GỐC', 'Bớt 100 triệu, lãi giảm', 'khoảng 0,9 triệu/tháng'), ('XIN KÉO DÀI THỜI HẠN', 'Mỗi tháng trả nhẹ hơn', 'Tổng tiền lãi nhiều hơn'), ('CHUYỂN KHOẢN VAY', 'Ưu đãi mới 8,5% đến 12%', 'Cộng hết phí mới so')],
      say=("Anh Quân có ba con đường, em không chọn thay anh. Một, giữ khoản vay, có tiền dư thì trả bớt gốc. "
           "Hai, xin kéo dài thời hạn vay: mỗi tháng nhẹ hơn, nhưng tổng tiền lãi nhiều hơn. "
           "Ba, chuyển khoản vay sang nơi khác, với điều kiện cộng hết phí vẫn còn lợi.")),
 dict(k='chat', cap=('"MÌNH THỬ CẮT', 'BA KHOẢN TRƯỚC NHÉ"'), cols=CC, moc=True, chat=dict(ten='Hà My', tv='Đang hoạt động', gio='11:20', mau=G_, msgs=[
        ('Hà My', 'Em gạch ba khoản trên tờ giấy rồi'),
        ('me', 'Anh hỏi phí trả trước hạn chiều nay'),
        ('Hà My', 'Thứ Ba mình ngồi chốt nhé')]),
      say=("Gần trưa, chị Hà My nhắn đã gạch ba khoản chi. Anh Quân hẹn chiều hỏi phí trả nợ trước hạn, tối thứ Ba hai vợ chồng chốt.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HN, cap=('PHÉP THỬ 5 PHÚT', 'TRẢ NỢ BẰNG MẤY PHẦN THU NHẬP?'), cols=CC, moc=True,
      items=[('A. Dưới 40% thu nhập', G_), ('B. Từ 40% đến 50%', V_), ('C. Trên 50% thu nhập', R_)],
      say=("Phép thử cho nhà mình. Anh chị lấy tiền trả góp tháng đầu sau ưu đãi chia cho thu nhập cả nhà. "
           "A, dưới bốn mươi phần trăm. B, từ bốn mươi phần trăm đến năm mươi phần trăm. C, trên năm mươi phần trăm. "
           "Mốc bốn mươi phần trăm là lời khuyên chuyên gia, mốc năm mươi phần trăm em tự đặt.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC MỖI KỲ ĐIỀU CHỈNH LÃI'), cols=CC, moc=True,
      items=[('Lãi tham chiếu ngân hàng mình', V_), ('Mức ưu đãi mới để so', V_), ('Tỷ lệ trả nợ trên thu nhập', V_)],
      say=("Ba điều nên theo dõi. Một, lãi tham chiếu ngân hàng mình công bố mỗi kỳ. "
           "Hai, mức ưu đãi mới ở ngân hàng khác. Ba, tỷ lệ trả nợ trên thu nhập, mỗi khi lãi đổi.")),
 D3('pk', (QUAN, 'noi', 'relief'), (MY, 'noi', 'smile'), 'KẾT · TỐI THỨ BA · NHÀ ANH QUÂN', ('CHƯA BÁN NHÀ', 'CHỈ SỬA LẠI TỜ GIẤY'),
    ("Tối thứ Ba, anh Quân gạch dòng mười chín triệu trên tờ giấy nhớ, ghi hai mươi lăm triệu. Chị Hà My viết thêm một dòng: ba tháng nữa xem lại lãi. "
     "Tờ rơi được kẹp vào hợp đồng. Căn hộ vẫn là nhà của hai vợ chồng."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TRẢ NỢ SAU ƯU ĐÃI'), cols=CC,
      say=("Hết ưu đãi, tiền trả nợ nhà anh chị bằng mấy phần thu nhập? "
           "A, dưới bốn mươi phần trăm. B, từ bốn mươi phần trăm đến năm mươi phần trăm. Hay C, trên năm mươi phần trăm? Nhà ở C sẽ cắt chi, trả bớt gốc, hay chuyển ngân hàng?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Lãi Vay Mua Nhà Hết Ưu Đãi 7%: Vay 2 Tỷ Trả Thêm Bao Nhiêu?'
MT = ("Lãi vay mua nhà hết ưu đãi: khoản vay 2 tỷ, 20 năm, cố định 7% trong 24 tháng đầu (mức ưu đãi 24 tháng phổ biến ở nhóm ngân hàng quốc doanh tháng 11/2024), "
      "sang tháng thứ 25 chuyển lãi thả nổi 11% (nhóm quốc doanh hiện khoảng 10–12%) thì mỗi tháng trả thêm bao nhiêu, và so với thu nhập hai vợ chồng thì sao? "
      "Anh Minh Quân, 36 tuổi, kỹ sư phần mềm ở Hà Nội, và vợ là chị Hà My, giáo viên, nhận tin nhắn kỳ trả nợ thứ 25. "
      "Ba chi tiết, một lần trước (cuối 2022 – đầu 2023) và một phép thử 5 phút. Khoản vay, biên độ 3,5 điểm, lãi tham chiếu 7,5%, lãi 11% và thu nhập 40 triệu là ví dụ giả định nằm trong các khoảng báo nêu. "
      "Lưu ý: các mức dưới đây là lãi vay MUA NHÀ (không phải vay mua đất nền); lãi ưu đãi khác lãi thả nổi; mức của một ngân hàng/một chi nhánh không phải mức chung.\n\n"
      "Nguồn số liệu:\n"
      "• Báo Đầu tư 8/11/2024: lãi ưu đãi cố định 24 tháng ở nhóm ngân hàng quốc doanh khoảng 6,5–7%/năm; lãi thả nổi sau ưu đãi khi ấy khoảng 8,7–11,7%/năm\n"
      "• VTC News 14/10/2024: nhiều ngân hàng tính lãi thả nổi bằng lãi tham chiếu cộng biên độ khoảng 3–3,5 điểm phần trăm\n"
      "• Viettimes 25/10/2026: khảo sát lãi sau ưu đãi – nhóm quốc doanh khoảng 10–12%/năm; một số ngân hàng tư nhân từ 12%, có nơi tới 15%; đơn vị tư vấn nhận định có thể 13–16%\n"
      "• VnBusiness 14/12/2026: lãi ưu đãi vay mua nhà ở nhiều ngân hàng 8,5–12%/năm; triển vọng giảm lãi trong nửa đầu năm 2027 không mấy khả quan; SHS Research dự báo lãi huy động thực tế quanh 8,3–9%/năm đến hết quý II/2027 (dự báo)\n"
      "• Báo Pháp luật Việt Nam 12/12/2026: lãi cố định bình quân quý III/2026 khoảng 10,9%/năm (Cushman & Wakefield); khi thả nổi có thể 13–16%/năm (DKRA)\n"
      "• CafeF 14/12/2026: người vay kể hợp đồng ghi cộng thêm 3,5% so với lãi cơ sở/tham chiếu\n"
      "• Lần trước – Báo Đầu tư 21/2/2023: một người vay gần 1 tỷ, lãi từ 10% (cuối 8/2022) lên 14,5%/năm. VTC News 9/2/2023: một người vay 800 triệu kể lãi lên tới 15%/năm; "
      "khảo sát 12 ngân hàng 4,99–11,7%/năm, có gói chỉ cố định lãi ưu đãi trong 3 tháng đầu; chuyên gia khuyên chỉ dành tối đa 40% thu nhập tháng cho nhà ở. "
      "VnExpress 28/3/2024: lãi thả nổi nhóm quốc doanh quanh 9–10%/năm, một số ngân hàng tư nhân trên 12%; thả nổi khoản vay hiện hữu hạ khoảng 2–3 điểm\n"
      "• Em tự tính (trả gốc đều, lãi trên dư nợ giảm dần): gốc mỗi tháng 2 tỷ ÷ 240 = 8,33 triệu. Kỳ 24 (7%): 8,33 + 1.808,3 triệu × 7% ÷ 12 = 18,88 triệu. "
      "Kỳ 25 (11%): dư nợ 1,8 tỷ; 8,33 + 1.800 × 11% ÷ 12 = 24,83 triệu; chênh 5,95 triệu/tháng. Nếu 13%: 27,83 triệu. "
      "Thu nhập giả định 40 triệu: 18,88 ÷ 40 ≈ 47%; 24,83 ÷ 40 ≈ 62%. Trả bớt 100 triệu gốc ở 11%: lãi giảm khoảng 0,92 triệu/tháng. "
      "Nếu trả đều (gốc + lãi bằng nhau mỗi tháng): 7% là 15,51 triệu; sau 24 kỳ còn nợ 1,90 tỷ; 11% cho 216 tháng còn lại là 20,25 triệu (chênh 4,74 triệu). Mốc 50% trong phép thử là mốc tự đặt để soi.\n\n"
      "Lãi suất, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-23', gio_goi_y='12:00', gio='12:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 23/12 đã đủ thì chuyển 24/12 12:00 (kiểm lại khảo sát lãi thả nổi mới nhất; nếu nhóm quốc doanh ra khỏi khoảng 10–12% thì sửa tiêu đề/bìa)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['lãi vay mua nhà', 'lãi suất vay mua nhà', 'lãi suất thả nổi', 'hết ưu đãi lãi suất', 'vay mua nhà 2 tỷ', 'lãi vay mua nhà tháng 12/2026', 'biên độ lãi suất', 'chuyển khoản vay', 'trả góp mua nhà', 'chứng khoán Huy Nguyễn'],
    bia_hook=['ƯU ĐÃI 7%', 'NỔI 10-12%'], badge='QUỐC DOANH KS 10/2026', bia_anh=HN,
    bia_hook_b=['VAY 2 TỶ', 'THÁNG 25???'], badge_b='HẾT ƯU ĐÃI 24 THÁNG',
    bia_hook_c=['NĂM 2023 CÓ', 'NGƯỜI 14,5%'], badge_c='LẦN TRƯỚC LÃI THẢ NỔI',
    reel_hook='HẾT ƯU ĐÃI 7%|VAY 2 TỶ TRẢ THÊM BAO NHIÊU???',
    fb_post=("Lãi vay mua nhà hết ưu đãi: cố định 7% (mức 24 tháng ở nhóm quốc doanh, 11/2024) sang thả nổi – nhóm quốc doanh hiện khoảng 10–12% (Viettimes 25/10/2026).\n"
             "👉 Vay 2 tỷ, 20 năm: tháng thứ 25 trả thêm bao nhiêu?\n👉 Đầu 2023 có người bị nhảy lãi lên 14,5% – rồi sao?\n"
             "Ba chi tiết và một phép thử 5 phút cho khoản vay nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: LÃI VAY MUA NHÀ THÁNG 25 (NV1 21/12/2026). %d cảnh 3D.\n" % n3 +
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
