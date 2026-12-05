# -*- coding: utf-8 -*-
# NV1 5/12/2026 06:03 – VIDEO DÀI kênh chính: chung cư Hà Nội giảm giá mà người mua vẫn "đứng hình" (vợ chồng trẻ thuê trọ, vay mua).
# Nguồn (mở trang gốc 5/12/2026):
#   CafeF 31/10/2026 (bài Hà Nội Mới "Chung cư giảm giá, người mua vẫn dè dặt"): Batdongsan.com.vn – chỉ số giá RAO BÁN chung cư THỨ CẤP Hà Nội giảm 15% từ đầu năm đến tháng 9/2026,
#     sơ cấp cùng kỳ giảm 9%; khảo sát môi giới: 36% khách trì hoãn để quan sát, 25% mặc cả chờ giảm (chỉ phản ánh ý kiến môi giới); CBRE: thứ cấp khoảng 60 triệu/m2,
#     -5% quý, -8% năm, lần đầu giảm theo năm; ví dụ căn 70 m2 x 60 triệu = khoảng 4,2 tỷ; lãi thả nổi một số ngân hàng 13–15%/năm.
#   Thời báo Tài chính Việt Nam 16/10/2026 (CBRE, quý III/2026): sơ cấp toàn TP 86 triệu/m2 (-9% quý, -6% năm); NỘI ĐÔ 102 triệu/m2 (-6% quý, -3% năm);
#     giá chào trên diện tích thông thủy, chưa VAT, phí bảo trì, chiết khấu; hơn 3.900 căn bán được quý III, -33% quý, -66% năm, thấp nhất từ quý I/2024;
#     nguồn cung mới khoảng 6.200 căn, -28% quý, -40% năm; một số chủ đầu tư có gói lãi cố định tối đa 5 năm; Savills: nguồn cung sơ cấp hạng C giảm bình quân 27%/năm từ 2022.
#   Người Quan Sát 13/10/2026 (Avison Young): hơn 3.200 căn mới quý III, chỉ khoảng 31% nguồn hàng được hấp thụ, tức bán được (cùng kỳ 2025: 70–80%); hơn 80% căn mới là cao cấp, hạng sang;
#     một số chủ nhà hết thời gian ân hạn nợ gốc phải chấp nhận giảm giá 8–12% (nguyên văn, mở lại 5/12).
#   24hMoney 28/10/2026 "Giá nhà giảm, túi tiền vẫn theo không kịp": dẫn CBRE nội đô 102 triệu/m2 (đối chiếu), ví dụ người thu nhập 25 triệu trả góp gần 90% thu nhập.
#   Cục Thống kê (nso.gov.vn, thông cáo 3/10/2026): thu nhập bình quân lao động quý III/2026 9,2 triệu/tháng; 9 tháng 2026 khu vực thành thị 10,7 triệu/tháng.
#   Doanh nhân – Pháp luật Việt Nam 8/8/2026: chỉ số giá nhà/thu nhập Việt Nam 23,5, trung bình toàn cầu 11,2 (theo báo cáo UN-Habitat World Cities 2026 bài dẫn).
#   CafeF 31/8/2026 (Tiền Phong): ngưỡng lành mạnh ở các nước phát triển thường dưới 4 lần, Singapore khoảng 4–5 lần.
#   Đại Đoàn Kết 1/10/2026: Bộ Xây dựng – lãi vay BĐS phổ biến 12–14%/năm, thả nổi sau ưu đãi 13–15%, có nơi 15–16% (đối chiếu, không đọc).
#   Lần trước – Báo Đầu tư 10/4/2013 (CBRE quý I/2013): giá chào thứ cấp Hà Nội giảm khoảng 15–20% so cùng kỳ; một số dự án sơ cấp giảm tới 50% so giá chào ban đầu;
#     VietTimes 10/10/2024: lãi suất huy động đỉnh 16% (giai đoạn lạm phát cuối 2010–2012); riêng năm 2012 Hà Nội tồn 20.500 căn chung cư.
#   Bài doanhnhan.baophapluat "nguồn cung Q3 giảm 40%": không mở được -> dùng số -40% của CBRE qua Thời báo Tài chính.
# Em tự tính: 70 x 102 = 7.140 triệu (khoảng 7,14 tỷ); thu nhập giả định 2 người x 10,7 = 21,4 triệu/tháng = 256,8 triệu/năm; 7.140 / 256,8 = 27,8 năm;
#   70 x 60 = 4.200 triệu; vay 70% = 2.940 triệu, 25 năm, lãi 13% trả đều -> 33,2 triệu/tháng = 155% thu nhập (lãi 10% -> 26,7 triệu = 125%);
#   40% thu nhập = 8,56 triệu/tháng, lãi 13%, 25 năm -> khoản vay tối đa khoảng 759 triệu (làm tròn 760 triệu); 4.200 / 256,8 = 16,4 năm.
# Hưng, Thảo, con nhỏ, mẹ Thảo, anh trưởng phòng là nhân vật hư cấu; thu nhập, vốn tự có nhà Hưng là giả định. Không nêu tên dự án, chủ đầu tư, ngân hàng.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261205_0603'
KEY = 'CH1112CC'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('CĂN HỘ BÁN LẠI GIẢM 15%', 'TỪ ĐẦU NĂM ĐẾN THÁNG 9'), cols=CR, noti=dict(gio='21:10', ngay='Thứ Bảy 28/11', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 31/10/2026', 'Giá rao bán căn hộ bán lại ở Hà Nội giảm 15% từ đầu năm đến tháng 9', R_),
        ('Tin tức', 'Tóm tắt theo Thời báo Tài chính · 16/10/2026', 'Căn hộ mới nội đô Hà Nội: giá chào trung bình 102 triệu đồng/m²', V_)]),
      say=("Nhà anh chị phải để dành bao nhiêu năm mới mua nổi một căn chung cư ở Hà Nội? "
           "Tối thứ Bảy, Hưng đọc tin: giá rao bán căn hộ bán lại ở Hà Nội đã giảm mười lăm phần trăm từ đầu năm đến tháng Chín. "
           "Anh mừng được đúng một phút, rồi đọc dòng tiếp theo. Căn hộ mới bán lần đầu ở nội đô vẫn hơn một trăm triệu đồng một mét vuông.")),
 dict(k='bignum', short=True, anh=HN, cap=('CĂN 70 M² NỘI ĐÔ', 'GẦN 28 NĂM THU NHẬP'), cols=CR,
      value=27.8, fmt='{:.1f}', unit=' NĂM', top='CĂN MỚI 70 M² NỘI ĐÔ SO VỚI THU NHẬP 2 NGƯỜI · EM TỰ TÍNH',
      sub='70 m² x 102 triệu (CBRE quý III/2026) chia 2 x 10,7 triệu x 12 tháng (Cục Thống kê, thành thị 9 tháng 2026)', col=R_,
      say=("Một căn bảy mươi mét vuông ở mức giá ấy là hơn bảy tỷ đồng, chưa gồm thuế và phí. "
           "Một cặp vợ chồng, mỗi người nhận đúng mức thu nhập bình quân ở thành thị, phải để dành gần hai mươi tám năm, không tiêu đồng nào, mới đủ. "
           "Giá đã giảm, vậy vì sao người mua vẫn đứng hình? Cuối phim có phép thử năm phút.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'worried'), 'TỐI THỨ BẢY · PHÒNG TRỌ CẦU GIẤY', ('BỐN NĂM THUÊ TRỌ', 'CHỜ GIÁ GIẢM'),
    ("Em, Huy Nguyễn, kể chuyện vợ chồng Hưng và Thảo. Nhân vật hư cấu, số liệu thật. Hưng ba mươi mốt tuổi, Thảo hai mươi chín tuổi. "
     "Hai vợ chồng thuê một phòng trọ ở Cầu Giấy, con đầu lòng mới hơn một tuổi. "
     "Bốn năm nay họ chờ đúng một tin: giá chung cư giảm. Giờ tin ấy đến rồi, mà Hưng vẫn chưa dám gọi cho ai. "
     "Trên bàn là tờ bảng giá Thảo cầm về từ một buổi mở bán, dòng cuối có mấy chữ nhỏ chị chưa đọc kỹ.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng chữ nhỏ cuối bảng giá', V_), ('2. Tờ rơi lãi vay gấp làm đôi', V_), ('3. Tin rao anh trưởng phòng gửi', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần. Một, dòng chữ nhỏ cuối bảng giá. "
           "Hai, tờ rơi lãi vay gấp làm đôi. Ba, tin rao bán căn hộ cũ.")),
 # ---- Chương 1
 dict(k='noti', ch='Chương 1 – Giá giảm thật, nhưng giảm ở đâu?', cap=('GIÁ CHÀO CĂN BÁN LẠI', 'KHOẢNG 60 TRIỆU MỖI M²'), cols=CC, moc=True, noti=dict(gio='07:30', ngay='Chủ nhật 29/11', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 31/10/2026', 'CBRE: giá chào căn hộ thứ cấp Hà Nội khoảng 60 triệu/m², giảm 8% so với cùng kỳ', G_),
        ('Tin tức', 'Tóm tắt theo CafeF · 31/10/2026', 'Lần đầu giảm theo năm sau một thời gian dài tăng mạnh', V_)]),
      say=("Căn hộ bán lại là căn đã có người mua rồi đem bán tiếp, người trong nghề gọi là thứ cấp. Căn mới bán lần đầu gọi là sơ cấp. "
           "Giá chào là giá người bán đưa ra, chưa phải giá chốt. Giá chào căn bán lại khoảng sáu mươi triệu đồng một mét vuông. "
           "Đo theo cách khác, so với cùng thời điểm năm ngoái, người trong nghề gọi là cùng kỳ, thì thấp hơn tám phần trăm.")),
 dict(k='bars', anh=HN, cap=('CĂN MỚI NỘI ĐÔ VẪN', 'ĐẮT GẦN GẤP ĐÔI CĂN BÁN LẠI'), cols=CR, moc=True,
      top='GIÁ CHÀO TRUNG BÌNH, TRIỆU ĐỒNG/M² · CBRE QUÝ III/2026 · THỜI BÁO TÀI CHÍNH 16/10, CAFEF 31/10',
      bars=[('Căn bán lại', 60, G_, '60 triệu'), ('Căn mới toàn TP', 86, V_, '86 triệu'), ('Căn mới nội đô', 102, R_, '102 triệu')],
      say=("Căn mới mở bán ở nội đô vẫn hơn một trăm triệu mỗi mét vuông. "
           "Căn mới nội đô chỉ thấp hơn năm ngoái ba phần trăm, giảm chậm hơn nhiều so với căn bán lại. "
           "Điều này nghĩa là gì với túi tiền anh chị? Muốn ở căn mới trong phố, tin giảm giá gần như chưa chạm tới.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'CHỦ NHẬT · PHÒNG TRỌ', ('"GIẢM RỒI MÀ', 'SAO VẪN XA THẾ?"'),
    ("Thảo đặt điện thoại xuống, hỏi chồng: giảm rồi mà sao vẫn xa thế anh? "
     "Hưng lấy giấy bút ra, bảo vợ thôi đọc tin, cộng thử tiền nhà mình xem sao. "
     "Khoản nào cũng đều đặn, chỉ có khoản để dành là lúc có lúc không. "
     "Lúc rút ví lấy tiền, Hưng thấy tờ rơi lãi vay ở buổi mở bán, anh gấp làm đôi rồi nhét lại vào ví."), nguoc=True),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Tờ giấy hai mươi tám năm', cap=('2 NGƯỜI 21,4 TRIỆU MỖI THÁNG', 'CĂN 70 M² HƠN 7 TỶ'), cols=CR, moc=True, giay=dict(
        tieu_de='TIỀN NHÀ HƯNG – THẢO (VÍ DỤ GIẢ ĐỊNH)', so='Thu nhập theo mức bình quân thành thị · giá CBRE quý III/2026', dau='VÍ DỤ', dieu=[
        ('Thu nhập Hưng + Thảo', '21,4 TRIỆU MỖI THÁNG'), ('Một năm', 'KHOẢNG 257 TRIỆU'), ('Căn 70 m² nội đô', 'KHOẢNG 7,14 TỶ'), ('Để dành 100%', 'GẦN 28 NĂM')]),
      say=("Em giả định mỗi người nhận đúng mức bình quân của lao động thành thị chín tháng đầu năm. Cả nhà được hai mươi mốt triệu bốn trăm nghìn mỗi tháng. "
           "Căn bảy mươi mét vuông nội đô hơn bảy tỷ, tức gần hai mươi tám năm thu nhập. "
           "Bình quân là mức trung bình, nhiều người nhận ít hơn. Đây là mức thành thị cả nước, ở Hà Nội thường cao hơn, nên con số thật có thể ngắn hơn đôi chút.")),
 dict(k='giay', short=True, cap=('CĂN BÁN LẠI 70 M²', 'VẪN HƠN 16 NĂM THU NHẬP'), cols=CC, moc=True, giay=dict(
        tieu_de='NẾU MUA CĂN BÁN LẠI (VÍ DỤ GIẢ ĐỊNH)', so='Giá CBRE quý III/2026, theo CafeF 31/10/2026 · em tự tính', dau='VÍ DỤ', dieu=[
        ('Căn 70 m² giá 60 triệu/m²', 'KHOẢNG 4,2 TỶ'), ('So với thu nhập cả nhà', 'KHOẢNG 16 NĂM'), ('Thuế, phí, sửa sang', 'CHƯA TÍNH')]),
      say=("Căn bán lại bảy mươi mét vuông khoảng bốn tỷ hai trăm triệu, vẫn hơn mười sáu năm thu nhập.")),
 dict(k='bars', anh=HCM, cap=('GIÁ NHÀ TRÊN THU NHẬP', 'VIỆT NAM GẤP ĐÔI THẾ GIỚI'), cols=CR, moc=True,
      top='CHỈ SỐ GIÁ NHÀ TRÊN THU NHẬP · UN-HABITAT, THEO DOANH NHÂN – PHÁP LUẬT 8/8/2026 · CAFEF 31/8/2026',
      bars=[('Nước phát triển', 4, G_, 'thường dưới 4'), ('Trung bình TG', 11.2, V_, '11,2'), ('Việt Nam', 23.5, R_, '23,5')],
      say=("Chỉ số giá nhà trên thu nhập cho biết căn nhà bằng bao nhiêu năm thu nhập. "
           "Theo số Liên Hợp Quốc báo trong nước dẫn lại, Việt Nam khoảng hai mươi ba phẩy năm, trung bình thế giới mười một phẩy hai. "
           "Ở các nước phát triển, mức lành mạnh thường dưới bốn. Cách đo khác nhau, chỉ để hình dung.")),
 # ---- Chương 3
 dict(k='noti', ch='Chương 3 – Cú lật: giá giảm mà người mua lùi lại', cap=('CĂN HỘ MỚI BÁN ĐƯỢC', 'GIẢM 66% SO VỚI CÙNG KỲ'), cols=CR, moc=True, noti=dict(gio='20:40', ngay='Thứ Tư 2/12', items=[
        ('Tin tức', 'Tóm tắt theo Thời báo Tài chính · 16/10/2026', 'Quý III: hơn 3.900 căn hộ mới bán được, giảm 66% so với cùng kỳ', R_),
        ('Tin tức', 'Tóm tắt theo Thời báo Tài chính · 16/10/2026', 'Thấp nhất kể từ quý I/2024', V_)]),
      say=("Ai cũng nghĩ giá giảm thì người mua sẽ ùa vào. "
           "Thực tế quý ba, Hà Nội chỉ bán được hơn ba nghìn chín trăm căn hộ mới, giảm sáu mươi sáu phần trăm so với cùng kỳ..")),
 dict(k='noti', cap=('CỨ 100 CĂN CHÀO BÁN', 'CHỈ KHOẢNG 31 CĂN CÓ NGƯỜI MUA'), cols=CR, moc=True, noti=dict(gio='20:45', ngay='Thứ Tư 2/12', items=[
        ('Tin tức', 'Tóm tắt theo Người Quan Sát · 13/10/2026', 'Quý III: chỉ khoảng 31% số căn chào bán bán được, cùng kỳ năm trước 70–80%', R_),
        ('Tin tức', 'Tóm tắt theo Người Quan Sát · 13/10/2026', 'Hơn 80% căn mới thuộc phân khúc cao cấp và hạng sang', V_)]),
      say=("Theo một đơn vị nghiên cứu khác, cứ một trăm căn đang chào bán thì chỉ khoảng ba mươi mốt căn có người mua. Cùng kỳ năm ngoái là bảy mươi đến tám mươi căn.")),
 dict(k='checklist', anh=HN, cap=('NGƯỜI MUA ĐANG LÀM GÌ?', 'THEO KHẢO SÁT BÊN BÁN'), cols=CC, moc=True,
      items=[('36%: hoãn lại để quan sát', V_), ('18%: sẵn sàng quyết', G_)],
      say=("Hỏi những người làm nghề bán nhà, ba mươi sáu phần trăm khách đang hoãn lại để quan sát, chỉ mười tám phần trăm sẵn sàng quyết. Đây là ý kiến bên bán, không phải mọi người mua.")),
 dict(k='giay', cap=('TRẢ GÓP KHOẢNG 33 TRIỆU', 'GẤP RƯỠI THU NHẬP CẢ NHÀ'), cols=CR, moc=True, giay=dict(
        tieu_de='NẾU VAY MUA CĂN BÁN LẠI (VÍ DỤ GIẢ ĐỊNH)', so='Lãi sau ưu đãi (giả định), 25 năm, trả đều · em tự tính', dau='VÍ DỤ', dieu=[
        ('Giá căn 70 m²', 'KHOẢNG 4,2 TỶ'), ('Có sẵn 30%', 'KHOẢNG 1,26 TỶ'), ('Vay 70%, 25 năm', 'KHOẢNG 2,94 TỶ'), ('Trả mỗi tháng', 'KHOẢNG 33 TRIỆU, 155%')]),
      say=("Hưng thử tính trả góp căn bán lại. Kể cả nhà anh có sẵn hơn một tỷ hai trăm triệu, tức ba mươi phần trăm giá căn, phần còn lại vẫn phải vay. "
           "Khoản vay trả đều trong nhiều năm, tính theo lãi sau ưu đãi. Đó là lãi thả nổi, tức lãi thay đổi theo thị trường. "
           "Lấy mức thấp hiện nay, mỗi tháng phải trả hơn ba mươi ba triệu đồng. "
           "Tức là tiền góp lớn hơn cả lương hai vợ chồng.")),
 D3('pk', ('hung', 'noi', 'worried'), ('trang', 'noi', 'worried'), 'TỐI THỨ TƯ · PHÒNG TRỌ', ('GIÁ GIẢM 15%', 'VẪN KHÔNG VỚI TỚI'),
    ("Hưng buông bút. Bốn năm chờ giá giảm, giờ giá giảm thật, mà con số trả góp vẫn vượt cả thu nhập. "
     "Thảo khẽ nói: hay là thôi, cứ thuê mãi vậy. Hưng nhìn sang chiếc nôi của con."), nguoc=True),
 D3('pk', ('trang', 'dienthoai', 'smile'), ('hung', 'noi', 'worried'), 'TỐI THỨ TƯ · CUỘC GỌI VỀ QUÊ', ('"MUA NHÀ LÀ VIỆC LỚN', 'ĐỪNG ĐỂ NỢ ĐÈ CON NHÉ"'),
    ("Thảo gọi về cho mẹ. Mẹ nghe xong chỉ dặn: mua nhà là việc lớn, nhưng đừng để nợ đè lên đầu, con ạ. "
     "Hưng quyết: không mua theo tin giảm giá, mà phải tính cho ra nhà mình gánh được bao nhiêu.")),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Lần trước: Hà Nội 2011 – 2013', cap=('"HỒI 2012 ANH CŨNG', 'CHỜ GIÁ GIẢM ĐẤY"'), cols=CC, moc=True, call=dict(ten='Anh trưởng phòng', phu='Đang gọi', mau=G_, loi=[
        'Hồi 2012 giá chung cư cũng giảm', 'Anh chờ mãi, đến khi mua thì vay vừa sức', 'Chờ lâu nhưng không ôm nợ quá tay']),
      say=("Tối hôm sau, anh trưởng phòng của Hưng gọi điện, kể hồi hơn mười năm trước giá chung cư Hà Nội cũng giảm, anh cũng chờ. "
           "Trước khi cúp máy, anh gửi cho Hưng một tin rao bán căn hộ cũ, dặn đọc kỹ. Anh trưởng phòng là nhân vật hư cấu, số liệu năm ấy là thật.")),
 dict(k='giay', short=True, cap=('2013: CĂN BÁN LẠI GIẢM', '15 ĐẾN 20% SO VỚI CÙNG KỲ'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (HÀ NỘI 2011 – 2013)', so='Báo Đầu tư 10/4/2013 (CBRE) · VietTimes 10/10/2024', dau='LẦN TRƯỚC', dieu=[
        ('Lãi huy động lúc đỉnh', '16%'), ('Hà Nội tồn năm 2012', '20.500 CĂN'), ('Giá chào bán lại, quý I/2013', 'GIẢM 15–20%'), ('Một số dự án mới', 'GIẢM TỚI 50%')]),
      say=("Giai đoạn lạm phát cao đến năm hai nghìn không trăm mười hai, lãi suất tiền gửi có lúc lên mười sáu phần trăm. Năm ấy Hà Nội tồn hai mươi nghìn năm trăm căn chung cư..")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: căn bán lại giảm trước', V_), ('Giống: người mua đứng ngoài chờ', V_), ('Khác: 2013 giảm 15–20%, nay 8%', G_), ('Khác: căn mới chào bán ít 40%', R_)],
      say=("Hai điểm giống. Cả hai lần, căn bán lại giảm giá trước, và người mua đứng ngoài chờ giảm thêm. "
           "Hai điểm khác. Cùng một thước đo so với cùng kỳ, đầu năm hai nghìn không trăm mười ba giá chào căn bán lại giảm mười lăm đến hai mươi phần trăm, năm nay mới giảm tám phần trăm. "
           "Và năm ấy thừa hàng, còn căn mới chào bán quý ba năm nay ít hơn cùng kỳ bốn mươi phần trăm.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ SÁU · VĂN PHÒNG', ('"GIÁ GIẢM RỒI', 'EM NÊN XUỐNG TIỀN CHƯA?"'),
    ("Chiều thứ Sáu, Hưng ghé văn phòng em, hỏi thẳng: giá giảm rồi, giờ có nên xuống tiền chưa? "
     "Em không trả lời câu ấy. Em bảo anh nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG CHỮ NHỎ', ('CHI TIẾT 1: GIÁ CHÀO THÔNG THỦY', 'CHƯA THUẾ, CHƯA PHÍ BẢO TRÌ'),
    ("Chi tiết một, dòng chữ nhỏ cuối bảng giá. Các mức giá chào trong báo cáo quý ba ấy, kể cả mức nội đô, đều tính trên diện tích thông thủy. "
     "Đó là phần sàn lọt lòng tường anh chị thực sự dùng. Giá chào ấy chưa gồm thuế giá trị gia tăng, phí bảo trì, cũng chưa trừ chiết khấu. "
     "Số tiền thật phải trả không phải con số trên tiêu đề tin."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 2 · TỜ RƠI LÃI VAY', ('CHI TIẾT 2: CỐ ĐỊNH TỐI ĐA 5 NĂM', 'SAU ĐÓ THẢ NỔI 13 ĐẾN 15%'),
    ("Chi tiết hai, tờ rơi lãi vay Hưng gấp làm đôi. Một số chủ đầu tư có gói lãi cố định, nhưng chỉ giữ cố định trong tối đa sáu mươi tháng đầu. "
     "Hết thời gian ấy, khoản vay chuyển sang lãi thả nổi, hiện ở một số ngân hàng mười ba đến mười lăm phần trăm. "
     "Hai mươi lăm năm trả góp thì phần lớn thời gian nằm sau tờ rơi ấy.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · TIN RAO BÁN', ('CHI TIẾT 3: CHẤP NHẬN GIẢM 8–12%', 'KHI HẾT ÂN HẠN NỢ GỐC'),
    ("Chi tiết ba, tin rao anh trưởng phòng gửi. Theo một đơn vị nghiên cứu, một số chủ nhà đã hết thời gian ân hạn nợ gốc phải chấp nhận giảm giá từ tám phần trăm đến mười hai phần trăm. "
     "Ân hạn nợ gốc là mấy năm đầu chưa phải trả gốc. Hết ân hạn, tiền góp mỗi tháng tăng lên, nhiều người khó gánh. "
     "Đó là cái bẫy Hưng sẽ gặp nếu chỉ nhìn lãi ưu đãi."), nguoc=True),
 dict(k='checklist', anh=HN, cap=('LỜI GIẢI', 'TÍNH TIỀN GÓP, ĐỪNG NHÌN GIÁ'), cols=CC, moc=True,
      items=[('Giá chào chưa phải giá trả', V_), ('Lãi ưu đãi có ngày hết', V_), ('Hết ân hạn, tiền góp tăng', V_)],
      say=("Ghép lại, câu hỏi đúng không phải giá giảm bao nhiêu, mà là hết ưu đãi rồi, tiền góp bằng bao nhiêu phần thu nhập.")),
 # ---- Chương 6
 dict(k='giay', ch='Chương 6 – Nhà Hưng vay được bao nhiêu?', cap=('GÓP 40% THU NHẬP', 'CHỈ VAY ĐƯỢC KHOẢNG 760 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='HẠN MỨC TỰ ĐẶT CỦA NHÀ HƯNG (VÍ DỤ GIẢ ĐỊNH)', so='Lãi 13% theo năm, 25 năm, trả đều · em tự tính', dau='VÍ DỤ', dieu=[
        ('Thu nhập cả nhà', '21,4 TRIỆU MỖI THÁNG'), ('Góp tối đa 40%', 'KHOẢNG 8,6 TRIỆU'), ('Vay được khoảng', '760 TRIỆU')]),
      say=("Em tính ngược cho nhà Hưng. Giả sử chỉ dành bốn mươi phần trăm thu nhập để trả góp, khoảng tám triệu sáu trăm nghìn mỗi tháng.")),
 dict(k='giay', cap=('VAY 760 TRIỆU + TIỀN CÓ SẴN', 'NHẮM CĂN KHOẢNG 2 TỶ'), cols=CC, moc=True, giay=dict(
        tieu_de='CĂN NHÀ VỪA SỨC NHÀ HƯNG (VÍ DỤ GIẢ ĐỊNH)', so='Lãi 13%/năm, 25 năm · tiền có sẵn giả định 1,26 tỷ · em tự tính', dau='VÍ DỤ', dieu=[
        ('Vay vừa sức', 'KHOẢNG 760 TRIỆU'), ('Tiền có sẵn (giả định)', 'KHOẢNG 1,26 TỶ'), ('Căn nhắm tới', 'KHOẢNG 2 TỶ')]),
      say=("Với lãi sau ưu đãi ở mức thấp hiện nay, khoản vay vừa sức chỉ khoảng bảy trăm sáu mươi triệu đồng. "
           "Nếu nhà Hưng gom được khoảng một tỷ hai trăm triệu, cộng khoản vay thì nhắm được căn khoảng hai tỷ. Mức ấy thường là căn nhỏ, cũ hơn hoặc xa trung tâm hơn, chưa phải căn mới nội đô.")),
 dict(k='cards', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO NHÀ HƯNG – THẢO'), cols=CC, moc=True,
      cards=[('THUÊ TIẾP, TÍCH LŨY', 'Giữ tiền thuê vừa sức', 'Tăng phần vốn tự có'), ('NHỎ HƠN, XA HƠN', 'Căn ít phòng hơn', 'Hoặc xa trung tâm hơn'), ('VAY VỪA SỨC', 'Góp dưới 40% thu nhập', 'Tính theo lãi thả nổi')],
      say=("Nhà Hưng có ba con đường. Một, thuê tiếp và tích lũy cho vốn tự có lớn lên. "
           "Hai, chọn căn nhỏ hơn hoặc xa trung tâm hơn. "
           "Ba, nếu vay thì vay vừa sức. Đường nào cũng có đánh đổi.")),
 dict(k='chat', cap=('"MÌNH CHƯA MUA ĐƯỢC NỘI ĐÔ', 'NHƯNG BIẾT CẦN BAO NHIÊU"'), cols=CC, moc=True, chat=dict(ten='Thảo', tv='Đang hoạt động', gio='18:05', mau=G_, msgs=[
        ('me', 'Anh tính xong rồi, vay vừa sức khoảng 760 triệu'),
        ('Thảo', 'Vậy năm nay chưa mua, cứ để dành tiếp anh nhé'),
        ('Thảo', 'Tối nay em lập sổ, mỗi tháng gửi riêng một khoản')]),
      say=("Thảo trả lời: vậy năm nay chưa mua. Thảo sẽ lập sổ, mỗi tháng gửi riêng một khoản.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'TỐI THỨ SÁU · PHÒNG TRỌ', ('CHƯA CÓ NHÀ', 'NHƯNG ĐÃ CÓ CON SỐ'),
    ("Tối thứ Sáu, phòng trọ vẫn chật như cũ. Nhưng lần đầu tiên sau bốn năm, Hưng và Thảo biết chính xác nhà mình gánh được bao nhiêu. "
     "Họ thôi đọc tin giá giảm mỗi tối, mà nhìn vào cuốn sổ.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN GÓP BẰNG BAO NHIÊU % LƯƠNG?'), cols=CC, moc=True,
      items=[('A. Dưới 30% thu nhập', G_), ('B. Từ 30% đến 50%', V_), ('C. Trên 50% thu nhập', R_)],
      say=("Phép thử cho nhà mình. Anh chị lấy căn đang nhắm, tính tiền góp mỗi tháng theo lãi thả nổi, rồi so với thu nhập cả nhà. "
           "A, dưới ba mươi phần trăm. B, từ ba mươi đến năm mươi phần trăm. C, trên năm mươi phần trăm. "
           "Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KHI XUỐNG TIỀN'), cols=CC, moc=True,
      items=[('Lãi vay thả nổi', V_), ('Số căn mới bán được mỗi quý', V_), ('Nguồn cung căn giá vừa phải', V_)],
      say=("Ba điều nên theo dõi. Một, lãi vay thả nổi, mức anh chị trả lâu nhất. "
           "Hai, số căn hộ mới bán được mỗi quý. Ba, nguồn căn giá vừa phải.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('MUA NHÀ KHÔNG PHẢI ĐUA', 'VỚI TIN GIẢM GIÁ'),
    ("Sáng thứ Bảy, anh trưởng phòng hỏi Hưng chốt căn nào chưa. Hưng cười, kể lại câu mẹ Thảo dặn: đừng để nợ đè lên đầu. "
     "Năm nay anh chưa mua, nhưng đã biết nhà mình đang đứng ở đâu."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('GIÁ NHÀ, LÃI VAY, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Giá nhà, lãi vay, vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin vĩ mô mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Cần tính tiền góp, anh chị nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN GÓP BẰNG BAO NHIÊU % LƯƠNG?'), cols=CC,
      say=("Tiền góp căn nhà anh chị đang nhắm, tính theo lãi thả nổi, ở mức nào? A, dưới ba mươi phần trăm thu nhập. B, từ ba mươi đến năm mươi. Hay C, trên năm mươi phần trăm? "
           "Nếu ở C, anh chị sẽ thuê tiếp để tích lũy, chọn căn nhỏ hơn, hay vay ít lại?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Căn Bán Lại Giảm 15%, Căn Mới Nội Đô 102 Triệu/m²: Mua Nổi?'
MT = ("Chung cư Hà Nội đã giảm giá: giá rao bán căn hộ thứ cấp giảm 15% từ đầu năm đến tháng 9/2026, nhưng căn hộ sơ cấp nội đô vẫn trung bình 102 triệu đồng/m² (quý III/2026). "
      "Vợ chồng Hưng – Thảo thuê trọ ở Cầu Giấy, có một con nhỏ, chờ bốn năm cho tin giá giảm. Vì sao giá giảm mà người mua vẫn đứng ngoài? Căn 70 m² bằng bao nhiêu năm thu nhập, tiền trả góp bằng bao nhiêu phần lương? "
      "Ba chi tiết, một lần trước (Hà Nội 2011–2013) và một phép thử 5 phút. "
      "Hưng, Thảo, mẹ Thảo, anh trưởng phòng là nhân vật hư cấu; số liệu là thật. Video không khuyến nghị mua hay chờ, không đánh giá dự án, chủ đầu tư hay ngân hàng nào.\n\n"
      "Nguồn số liệu:\n"
      "• CafeF 31/10/2026 (bài Hà Nội Mới): Batdongsan.com.vn – chỉ số giá rao bán chung cư thứ cấp Hà Nội giảm 15% từ đầu năm đến tháng 9/2026; khảo sát môi giới: 36% khách trì hoãn để quan sát, 25% mặc cả chờ giảm, 21% còn cân nhắc, 18% sẵn sàng quyết (chỉ phản ánh ý kiến môi giới); CBRE: giá chào thứ cấp khoảng 60 triệu đồng/m², giảm 8% so với cùng kỳ, lần đầu giảm theo năm; lãi thả nổi tại một số ngân hàng 13–15%/năm\n"
      "• Thời báo Tài chính Việt Nam 16/10/2026 (CBRE, quý III/2026): giá chào sơ cấp toàn Hà Nội 86 triệu đồng/m², nội đô 102 triệu đồng/m² (giảm 3% so với cùng kỳ), tính trên diện tích thông thủy, chưa gồm VAT, phí bảo trì, chiết khấu; hơn 3.900 căn hộ mới bán được, giảm 66% so với cùng kỳ, thấp nhất từ quý I/2024; nguồn cung mới khoảng 6.200 căn, giảm 40% so với cùng kỳ; một số chủ đầu tư có gói lãi cố định tối đa 5 năm; Savills: nguồn cung sơ cấp hạng C giảm bình quân 27%/năm từ 2022\n"
      "• Người Quan Sát 13/10/2026 (Avison Young, quý III/2026): chỉ khoảng 31% nguồn hàng được hấp thụ, tức bán được (cùng kỳ 2025: 70–80%); hơn 80% căn mới thuộc phân khúc cao cấp, hạng sang; một số chủ nhà hết thời gian ân hạn nợ gốc phải chấp nhận giảm giá 8–12%\n"
      "• 24hMoney 28/10/2026 \"Giá nhà giảm, túi tiền vẫn theo không kịp\": đối chiếu số CBRE nội đô 102 triệu đồng/m²\n"
      "• Cục Thống kê, thông cáo 3/10/2026: thu nhập bình quân lao động khu vực thành thị 9 tháng 2026 là 10,7 triệu đồng/tháng (cả nước quý III/2026: 9,2 triệu)\n"
      "• Doanh nhân – Pháp luật Việt Nam 8/8/2026: chỉ số giá nhà trên thu nhập Việt Nam 23,5, trung bình toàn cầu 11,2 (theo báo cáo UN-Habitat bài dẫn)\n"
      "• CafeF 31/8/2026 (Tiền Phong): ngưỡng lành mạnh ở các nước phát triển thường dưới 4 lần, Singapore khoảng 4–5 lần\n"
      "• Lần trước – Báo Đầu tư 10/4/2013 (CBRE quý I/2013): giá chào thứ cấp Hà Nội giảm khoảng 15–20% so với cùng kỳ; một số dự án sơ cấp giảm tới 50% so với giá chào ban đầu; VietTimes 10/10/2024: lãi suất huy động đỉnh 16% giai đoạn lạm phát cuối 2010–2012, riêng năm 2012 Hà Nội tồn 20.500 căn chung cư\n"
      "• Em tự tính: căn 70 m² x 102 triệu = khoảng 7,14 tỷ; thu nhập giả định 2 người x 10,7 triệu = 21,4 triệu/tháng = 256,8 triệu/năm; 7,14 tỷ ÷ 256,8 triệu ≈ 27,8 năm (giả định để dành toàn bộ). "
      "Căn 70 m² x 60 triệu = 4,2 tỷ ≈ 16,4 năm; vay 70% = 2,94 tỷ, 25 năm, lãi 13%/năm trả đều ≈ 33,2 triệu/tháng ≈ 155% thu nhập; "
      "góp 40% thu nhập (8,56 triệu/tháng), lãi 13%, 25 năm ≈ vay tối đa 760 triệu; cộng tiền có sẵn giả định 1,26 tỷ (30% căn 4,2 tỷ) ≈ căn khoảng 2 tỷ. Chỉ số quốc tế đo theo cách khác, chỉ để hình dung. Mốc A/B/C (30%, 50% thu nhập) là mốc tự đặt để soi.\n\n"
      "Giá nhà, lãi vay, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính tiền trả góp cho nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-11', gio_goi_y='12:00', gio='12:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 11/12 đã đủ thì chuyển 12/12 12:00 hoặc kho dự phòng',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['giá chung cư Hà Nội', 'chung cư Hà Nội giảm giá', 'giá căn hộ 2026', 'mua nhà trả góp', 'vợ chồng trẻ mua nhà', 'lãi vay mua nhà', 'giá nhà so với thu nhập', 'bất động sản Hà Nội', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['CŨ GIẢM 15%', 'MỚI VẪN 102TR'], badge='CHUNG CƯ HÀ NỘI', bia_anh=HN,
    bia_hook_b=['70 M² NỘI ĐÔ', 'MẤY NĂM LƯƠNG?'], badge_b='VỢ CHỒNG TRẺ THUÊ TRỌ',
    bia_hook_c=['GIÁ GIẢM RỒI', 'MUA NỔI KHÔNG?'], badge_c='TIỀN GÓP BAO NHIÊU?',
    reel_hook='CĂN BÁN LẠI GIẢM 15%|CĂN MỚI NỘI ĐÔ VẪN 102 TRIỆU/M²???',
    fb_post=("Chung cư Hà Nội: giá rao bán căn hộ thứ cấp giảm 15% từ đầu năm đến tháng 9/2026 (Batdongsan.com.vn, theo CafeF), nhưng căn hộ sơ cấp nội đô vẫn trung bình 102 triệu đồng/m² (CBRE quý III/2026).\n"
             "👉 Quý III chỉ hơn 3.900 căn hộ mới bán được, giảm 66% so với cùng kỳ\n👉 Căn 70 m² nội đô bằng gần 28 năm thu nhập của hai vợ chồng ở mức bình quân thành thị (em tự tính)\n"
             "Tiền góp căn nhà anh chị đang nhắm bằng bao nhiêu phần trăm thu nhập?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: CHUNG CƯ HÀ NỘI GIẢM GIÁ MÀ NGƯỜI MUA VẪN ĐỨNG HÌNH (NV1 5/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
