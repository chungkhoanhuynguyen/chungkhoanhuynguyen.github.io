# -*- coding: utf-8 -*-
# NV1 21/12/2026 – VIDEO DÀI kênh chính "Vay Tiêu Dùng Tết: Luật Trần 20%, Vay Tiền Mặt Tới 55%?" (KEY CH2412TD, lô 20261221_0304, đăng thứ Năm 24/12/2026 10:00)
# Góc: vì sao luật dân sự có trần 20%/năm mà vay tiền mặt ở công ty tài chính vẫn 45–55%/năm hợp pháp; vay 30 triệu mua điện thoại trả 12 tháng thì trả tổng bao nhiêu.
#   Khác CH0712TG (7/12, trả góp 0% qua thẻ, phí chuyển đổi, trễ một kỳ), khác "lãi vay mua nhà hết ưu đãi" và "lừa đảo cuối năm".
# Nguồn (đã mở trang gốc 20–21/12/2026, kiểm năm từng bài):
#  - Bộ luật Dân sự 2015 Điều 468: lãi suất thỏa thuận không vượt 20%/năm, "trừ trường hợp luật khác có liên quan quy định khác"
#    (Thư viện Pháp luật 7/4/2023; Báo Quốc tế qua Stockbiz 21/3/2024).
#  - Luật Các tổ chức tín dụng 2024 (32/2024/QH15) Điều 100 khoản 2: "Tổ chức tín dụng và khách hàng có quyền thỏa thuận về lãi suất, phí cấp tín dụng"
#    (Thư viện Pháp luật 10/9/2024). Điều 4 khoản 12 (văn bản luật, div.gov.vn): công ty tài chính chuyên ngành, lĩnh vực tín dụng tiêu dùng; khoản 41: TCTD phi ngân hàng.
#  - Home Credit, "Thông tin lãi suất của sản phẩm cho vay tiền mặt", áp dụng từ 21/7/2026 (homecredit.vn): khách hàng mới 45%–55%/năm; khách hiện hữu 16,22%–49,50%/năm;
#    theo dư nợ giảm dần; phí chuyển tiền 11.000đ; có khoản vay để trả phí bảo hiểm bán kèm 16,22–55%/năm. (Lời đọc không nêu tên công ty; tên ở mục nguồn.)
#  - Home Credit thông báo 7/1/2026: lãi thẻ tín dụng từ 2/2/2026 là 49,5%/năm (trước 45%).
#  - Người Quan Sát 30/1/2026: Vietcombank thẻ quốc tế hạng chuẩn 18% lên 22%/năm (công bố 20/11); BIDV hạng chuẩn 18% lên 22%/năm (10/11).
#    Báo Đầu tư 4/12/2025 cũng nêu Vietcombank 18–22%/năm, BIDV, VietinBank nhiều loại 22%.
#  - Báo Chính phủ (VCCI đăng lại 2/10/2026, hội thảo VNBA 2/10): đến cuối 8/2026 tín dụng tiêu dùng (đời sống + thẻ) toàn hệ thống khoảng 4,62 triệu tỷ đồng,
#    tăng 21,75% so cùng kỳ, 22,56% tổng dư nợ; khối công ty tài chính gần 185.000 tỷ, +13,37%, trong đó thẻ hơn 51.000 tỷ.
#  - Thị trường Tài chính Tiền tệ 18/12/2026 (báo cáo FiinRatings 12/2026): nửa đầu 2026 biên lãi thuần ngành tài chính tiêu dùng 17,2%; chi phí tín dụng 10,8% (2023: 14,2%).
#  - Báo Lâm Đồng 2/12/2026: tiền gửi trực tuyến 12–13 tháng: Vietcombank, BIDV, VietinBank 6,8%/năm; Agribank 5,4%/năm.
#  - Seoul Economic Daily 16/6/2026 (số BIS): nợ hộ gia đình Hàn Quốc 88,6% GDP cuối 2025 (đỉnh 99,1% quý 3/2021).
#  - The Nation 15/7/2026 (SCB EIC): nợ hộ gia đình Thái Lan 85,9% GDP quý 1/2026. Việt Nam: chưa có số cùng cách đo -> không đặt cạnh.
# Em tự tính (python, trả đều hằng tháng theo dư nợ giảm dần, 12 kỳ, CHƯA tính phí bảo hiểm khoản vay, phí chuyển tiền):
#   30 triệu, 45%/năm: 3,150 tr/tháng, tổng 37,80 tr, lãi 7,80 tr; 55%: 3,306 tr/tháng, tổng 39,67 tr, lãi 9,67 tr;
#   20%: 2,779 tr/tháng, tổng 33,35 tr, lãi 3,35 tr; 22%: tổng 33,69 tr; 45%/12 = 3,75%/tháng.
#   Gửi 30 triệu 12 tháng 6,8%: lãi 2,04 tr (5,4%: 1,62 tr); 7,80 / 2,04 = 3,8 lần ("gần gấp bốn").
#   Để dành 2,5 tr x 12 = 30 tr; 3,150 − 2,5 = 0,65 tr/tháng chênh.
# Khoa (23 tuổi, shipper), mẹ là cô Hạnh bán xôi, chị Thu (chị họ, nhân viên ngân hàng), anh Tâm (cùng chạy giao hàng): người trong truyện, số tiền nhà Khoa là giả định.
#   Mốc A/B/C (lãi trên hợp đồng dưới 20% / 20–40% / trên 40% mỗi năm) là mốc tự đặt để soi, không phải mốc của luật.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261221_0304'
KEY = 'CH2412TD'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
SEOUL = 'ov:Seoul skyline night||Seoul skyline'
BKK = 'ov:Bangkok skyline night||Bangkok skyline'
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

KHOA = 'thang'; ME = 'xoi'; THU = 'nv'; TAM = 'tai'
S = [
 dict(k='noti', ch='Mở đầu', cap=('VAY 30 TRIỆU MUA ĐIỆN THOẠI', 'TRẢ 12 THÁNG LÀ BAO NHIÊU?'), cols=CR, noti=dict(gio='21:40', ngay='Thứ Sáu 18/12', items=[
        ('Ứng dụng vay', 'Thông báo', 'Khoản vay tiền mặt 30.000.000đ đã được duyệt sơ bộ', V_),
        ('Ứng dụng vay', 'Nhắc', 'Ký hợp đồng điện tử trước 23:59 Chủ nhật 20/12', R_)]),
      say=("Nếu Tết này anh chị vay ba mươi triệu đồng để mua một chiếc điện thoại, trả góp mười hai tháng, anh chị nghĩ tổng cộng sẽ phải trả bao nhiêu? "
           "Tối thứ Sáu, Khoa, hai mươi ba tuổi, chạy giao hàng ở Thành phố Hồ Chí Minh, người trong hẻm gọi là Khoa Còi, nhận một thông báo. "
           "Khoản vay tiền mặt ba mươi triệu đồng đã được duyệt sơ bộ, hạn ký là nửa đêm Chủ nhật.")),
 D3('pk', (KHOA, 'dienthoai', 'smile'), (ME, 'noi', 'worried'), 'TỐI THỨ SÁU · NHÀ CÔ HẠNH XÔI', ('"KHOA ƠI, ĂN CƠM', 'RỒI HẴNG BẤM ĐIỆN THOẠI"'),
    ("Màn hình chiếc điện thoại cũ của Khoa nứt một đường chéo. Cậu muốn một chiếc mới, thật mới, để Tết về quê không phải giấu trong túi. "
     "Mẹ cậu, cô Hạnh, bán xôi đầu hẻm từ năm giờ sáng, gọi: Khoa ơi, ăn cơm. Khoa úp điện thoại xuống bàn. Cậu chưa nói với mẹ chuyện vay.")),
 dict(k='bignum', short=True, anh=HCM, cap=('VAY 30 TRIỆU, LÃI 45%/NĂM', 'TRẢ TỔNG KHOẢNG 37,8 TRIỆU'), cols=CR,
      value=37.8, fmt='{:,.1f}', unit=' TRIỆU', top='VAY 30 TRIỆU · 12 THÁNG · 45%/NĂM, DƯ NỢ GIẢM DẦN (EM TỰ TÍNH, CHƯA KỂ PHÍ)',
      sub='Mức thấp nhất cho khách mới ở biểu lãi một công ty tài chính', col=R_,
      say=("Em tính với mức lãi thấp nhất dành cho khách mới trong biểu lãi công bố của một công ty tài chính lớn: bốn mươi lăm phần trăm mỗi năm. "
           "Mười hai tháng, Khoa trả tổng cộng khoảng ba mươi bảy triệu tám trăm nghìn đồng, chưa kể phí. "
           "Đây là cú lật: riêng tiền lãi gần gấp bốn tiền lãi nếu gửi ba mươi triệu ấy vào ngân hàng cùng một năm.")),
 dict(k='checklist', anh=HCM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng chữ nhỏ trên ứng dụng', V_), ('2. Màn hình nứt của máy cũ', V_), ('3. Hộp bánh thiếc của mẹ', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, dòng chữ nhỏ dưới nút ký trên ứng dụng vay. "
           "Hai, đường nứt trên màn hình chiếc điện thoại cũ. Ba, cái hộp bánh thiếc cô Hạnh cất trên nóc tủ.")),
 # ---- Chương 1
 dict(k='chat', ch='Chương 1 – Luật trần 20%, sao vay tới 45%?', cap=('"LUẬT CẤM CHO VAY', 'QUÁ 20% MÀ EM"'), cols=CC, moc=True,
      chat=dict(ten='Anh Tâm tổ giao hàng', tv='Đang hoạt động', gio='22:30', mau=G_, msgs=[
        ('me', 'Anh ơi, em vay mua máy, lãi có 4,5 thôi'),
        ('Anh Tâm tổ giao hàng', '4,5 một tháng hay một năm? Đọc lại đi'),
        ('Anh Tâm tổ giao hàng', 'Mà luật cấm cho vay quá 20% mà em')]),
      say=("Khuya, Khoa khoe với anh Tâm, người chạy cùng tổ: lãi có bốn phẩy năm thôi anh. "
           "Anh Tâm hỏi lại: bốn phẩy năm một tháng hay một năm, em đọc lại đi. Rồi anh nhắn thêm: mà luật cấm cho vay quá hai mươi phần trăm mà em.")),
 dict(k='giay', cap=('LUẬT DÂN SỰ: KHÔNG QUÁ', '20% MỖI NĂM'), cols=CC, moc=True, giay=dict(
        tieu_de='TRẦN LÃI SUẤT KHI VAY MƯỢN', so='Bộ luật Dân sự 2015, Điều 468', dau='LUẬT', dieu=[
        ('Lãi do các bên thỏa thuận', 'KHÔNG QUÁ 20%/NĂM'), ('Ngoại lệ', 'LUẬT KHÁC QUY ĐỊNH KHÁC')]),
      say=("Anh Tâm nói đúng một nửa. Bộ luật Dân sự năm hai nghìn không trăm mười lăm, Điều bốn trăm sáu mươi tám, cho các bên tự thỏa thuận lãi, nhưng không quá hai mươi phần trăm mỗi năm. "
           "Có điều, cuối câu ấy luật ghi thêm: trừ trường hợp luật khác có liên quan quy định khác.")),
 dict(k='giay', cap=('TỔ CHỨC TÍN DỤNG ĐƯỢC', 'THỎA THUẬN LÃI VỚI KHÁCH'), cols=CR, moc=True, giay=dict(
        tieu_de='LUẬT KHÁC Ở ĐÂY LÀ LUẬT NÀO', so='Luật Các tổ chức tín dụng 2024 (32/2024/QH15)', dau='LUẬT', dieu=[
        ('Điều 100 khoản 2', 'THỎA THUẬN LÃI SUẤT, PHÍ'), ('Điều 4 khoản 12', 'CÔNG TY TÀI CHÍNH'), ('Lĩnh vực của công ty ấy', 'TÍN DỤNG TIÊU DÙNG')]),
      say=("Luật khác ấy là Luật Các tổ chức tín dụng năm hai nghìn không trăm hai mươi tư. Điều một trăm cho tổ chức tín dụng và khách hàng quyền thỏa thuận về lãi suất và phí. "
           "Công ty tài chính chuyên cho vay tiêu dùng cũng là một tổ chức tín dụng. Nên trần hai mươi phần trăm của luật dân sự không chặn được khoản vay của Khoa.")),
 D3('nh', (KHOA, 'noi', 'worried'), (THU, 'chitay', 'smile'), 'SÁNG THỨ BẢY · QUẦY NGÂN HÀNG CHỊ THU', ('"BỐN MƯƠI LĂM PHẦN TRĂM', 'MỘT NĂM ĐÓ EM"'),
    ("Sáng thứ Bảy, Khoa ghé quầy ngân hàng nơi chị Thu, chị họ cậu, làm giao dịch viên. Cậu chìa điện thoại ra. "
     "Chị Thu phóng to dòng chữ nhỏ dưới nút ký, đọc chậm: lãi suất bốn mươi lăm phần trăm mỗi năm, tính trên dư nợ giảm dần. Không phải bốn phẩy năm đâu em.")),
 dict(k='giay', cap=('VAY TIỀN MẶT, KHÁCH MỚI:', 'TỪ 45% ĐẾN 55% MỖI NĂM'), cols=CR, moc=True, giay=dict(
        tieu_de='BIỂU LÃI VAY TIỀN MẶT · MỘT CÔNG TY TÀI CHÍNH', so='Công bố trên trang công ty · áp dụng từ 21/7/2026', dau='CÔNG BỐ', dieu=[
        ('Khách hàng mới', '45% ĐẾN 55%/NĂM'), ('Khách hàng hiện hữu', '16,22% ĐẾN 49,5%/NĂM'), ('Cách tính', 'DƯ NỢ GIẢM DẦN')]),
      say=("Chị Thu mở biểu lãi mà công ty ấy công bố, áp dụng từ tháng Bảy năm nay. Khách mới vay tiền mặt chịu từ bốn mươi lăm đến năm mươi lăm phần trăm mỗi năm. "
           "Khách đã từng vay ở đó thì có mức thấp hơn, từ khoảng mười sáu phần trăm. Khoa là khách mới, lại không có bảng lương.")),
 D3('nh', (KHOA, 'dienthoai', 'worried'), (THU, 'noi', 'smile'), 'SÁNG THỨ BẢY · QUẦY NGÂN HÀNG CHỊ THU', ('"VẬY QUẸT THẺ TÍN DỤNG', 'CÓ RẺ HƠN KHÔNG CHỊ?"'),
    ("Khoa hỏi: vậy quẹt thẻ tín dụng có rẻ hơn không chị? Chị Thu bảo còn tùy thẻ của ai. "
     "Thẻ thường chỉ không mất lãi khi trả đủ trong hạn. Trả thiếu là lãi tính theo năm, và mức ấy mỗi nơi một khác."), nguoc=True),
 dict(k='giay', cap=('LÃI THẺ HẠNG CHUẨN: 22%', 'CÓ THẺ TỚI 49,5%'), cols=CC, moc=True, giay=dict(
        tieu_de='LÃI THẺ TÍN DỤNG KHI KHÔNG TRẢ ĐỦ', so='Người Quan Sát 30/1/2026 · thông báo công ty tài chính 7/1/2026', dau='TIN THẬT', dieu=[
        ('Thẻ hạng chuẩn, hai ngân hàng lớn', '22%/NĂM'), ('Thẻ của một công ty tài chính', '49,5%/NĂM'), ('Trả đủ trong hạn', 'THƯỜNG KHÔNG MẤT LÃI')]),
      say=("Theo báo Người Quan Sát hồi tháng Một, thẻ hạng chuẩn ở hai ngân hàng lớn tính hai mươi hai phần trăm mỗi năm khi không trả đủ. "
           "Còn thẻ của chính công ty tài chính kia, từ tháng Hai năm nay, là bốn mươi chín phẩy năm phần trăm mỗi năm.")),
 D3('nh', (KHOA, 'noi', 'worried'), (THU, 'chitay', 'smile'), 'TRƯỚC KHI KHOA VỀ', ('"CHỊ KHÔNG CẤM EM VAY', 'CHỊ CHỈ HỎI EM ĐỌC CHƯA"'),
    ("Trước khi Khoa về, chị Thu dặn: chị không cấm em vay. Lãi cao vì người ta cho vay không cần thế chấp, nhiều người không trả. "
     "Nhưng em phải đọc đúng con số theo năm, và tính tổng tiền phải trả, chứ không nhìn mỗi số tiền góp hằng tháng.")),
 dict(k='call', cap=('"TỐI NAY CON VỀ SỚM', 'MẸ CÓ CÁI NÀY"'), cols=CC, moc=True, call=dict(ten='Mẹ', phu='Đang gọi', mau=G_, loi=[
        'Con về sớm nghe', 'Thằng Tâm nói mẹ nghe rồi', 'Mẹ có cái này cho con coi']),
      say=("Trưa đó, mẹ gọi. Cô Hạnh bảo anh Tâm ghé mua xôi, lỡ miệng kể rồi. Tối nay con về sớm, mẹ có cái này cho con coi.")),
 # ---- Chương 2
 dict(k='bignum', ch='Chương 2 – Cả nước đang vay để tiêu bao nhiêu?', anh=HCM, cap=('VAY TIÊU DÙNG CẢ NƯỚC', 'KHOẢNG 4,62 TRIỆU TỶ'), cols=CR, moc=True,
      value=4.62, fmt='{:,.2f}', unit=' TRIỆU TỶ', top='TÍN DỤNG TIÊU DÙNG TOÀN HỆ THỐNG · CUỐI THÁNG 8/2026', sub='Tăng 21,75% so cùng kỳ · Báo Chính phủ 2/10/2026', col=R_,
      say=("Khoa không vay một mình. Theo Báo Chính phủ, đến cuối tháng Tám năm nay, dư nợ cho vay tiêu dùng cả hệ thống khoảng bốn phẩy sáu triệu tỷ đồng. "
           "Con số ấy tăng gần hai mươi hai phần trăm so với cùng kỳ, và chiếm hơn hai mươi hai phần trăm tổng dư nợ của nền kinh tế.")),
 dict(k='giay', cap=('CÔNG TY TÀI CHÍNH: BIÊN LÃI', '17,2%, CHI PHÍ NỢ 10,8%'), cols=CC, moc=True, giay=dict(
        tieu_de='VÌ SAO LÃI VAY TIÊU DÙNG CAO', so='FiinRatings · Thị trường Tài chính Tiền tệ 18/12/2026', dau='TIN THẬT', dieu=[
        ('Biên lãi thuần nửa đầu 2026', '17,2%'), ('Chi phí tín dụng nửa đầu 2026', '10,8%'), ('Chi phí tín dụng năm 2023', '14,2%')]),
      say=("Vì sao lãi cao thế? Báo cáo của FiinRatings cho thấy nửa đầu năm nay, ngành tài chính tiêu dùng có biên lãi thuần mười bảy phẩy hai phần trăm. "
           "Nhưng chi phí tín dụng, tức tiền phải trích cho những khoản khó đòi, cũng tới mười phẩy tám phần trăm. Năm hai nghìn không trăm hai mươi ba còn là mười bốn phẩy hai phần trăm.")),
 dict(k='text', anh=HCM, cap=('NGƯỜI TRẢ ĐÚNG HẠN', 'GÁNH CẢ RỦI RO CHUNG'),  cols=CC,
      say=("Nói nôm na, lãi của người trả đúng hạn đang gánh cả rủi ro của những người không trả. Khoa là người chưa từng trễ hạn, nhưng cậu vẫn bị tính giá của một khách mới.")),
 dict(k='bars', anh=SEOUL, cap=('NỢ HỘ GIA ĐÌNH SO VỚI GDP', 'HÀN QUỐC VÀ THÁI LAN'), cols=CR, moc=True,
      top='NỢ HỘ GIA ĐÌNH / GDP · SEOUL ECONOMIC DAILY 16/6/2026 (SỐ BIS) · THE NATION 15/7/2026 (SCB EIC)',
      bars=[('Hàn Quốc 2021', 99.1, R_, 'đỉnh 99,1%'), ('Hàn Quốc Q4/2025', 88.6, V_, '88,6%'), ('Thái Lan Q1/2026', 85.9, V_, '85,9%')],
      say=("Nhìn ra ngoài. Theo số của Ngân hàng Thanh toán Quốc tế, cuối năm ngoái nợ của các hộ gia đình Hàn Quốc bằng tám mươi tám phẩy sáu phần trăm GDP. "
           "Đỉnh là chín mươi chín phẩy một phần trăm năm hai nghìn không trăm hai mươi mốt. Ở Thái Lan, quý một năm nay là tám mươi lăm phẩy chín phần trăm. "
           "Việt Nam chưa có số công bố cùng cách đo, nên em không đặt cạnh.")),
 D3('cf', (TAM, 'noi', 'smile'), (KHOA, 'noi', 'worried'), 'CHIỀU THỨ BẢY · QUÁN CÀ PHÊ VỈA HÈ', ('"MỖI THÁNG BA TRIỆU MỐT', 'EM CHẠY THÊM BAO NHIÊU ĐƠN?"'),
    ("Chiều thứ Bảy, hai anh em ngồi quán cà phê vỉa hè chờ đơn. Anh Tâm hỏi: mỗi tháng góp hơn ba triệu, em phải chạy thêm bao nhiêu đơn? "
     "Khoa cười: em chạy được mà anh. Rồi cậu im, vì tháng mười một vừa rồi cậu nghỉ một tuần do ngã xe.")),
 D3('cf', (TAM, 'chitay', 'smile'), (KHOA, 'dienthoai', 'worried'), 'CHIỀU THỨ BẢY · QUÁN CÀ PHÊ VỈA HÈ', ('"MÁY CŨ CÒN CHẠY ĐƯỢC', 'ỨNG DỤNG GIAO HÀNG KHÔNG?"'),
    ("Anh Tâm chỉ vào đường nứt trên màn hình: máy này còn nhận đơn được không? Khoa gật. Máy vẫn chạy, chỉ là nhìn không đẹp. "
     "Anh Tâm bảo: vậy thứ em cần là cái máy, hay cái em muốn là cái máy mới?"), nguoc=True),
 D3('pk', (ME, 'noi', 'worried'), (KHOA, 'noi', 'worried'), 'TỐI THỨ BẢY · CÁI HỘP BÁNH THIẾC', ('BẢY NĂM TRƯỚC', 'MẸ CŨNG ĐÃ KÝ MỘT LẦN'),
    ("Tối thứ Bảy, cô Hạnh bắc ghế lấy cái hộp bánh thiếc trên nóc tủ. Trong đó là một tờ hợp đồng vay tiền mặt cũ và một tập biên lai. "
     "Bảy năm trước, bố Khoa nằm viện, mẹ vay để đóng tiền. Bố không qua khỏi. Mẹ trả từng kỳ bằng tiền xôi, gần hai năm mới hết.")),
 dict(k='chat', cap=('"MAI EM HỎI ANH HUY', 'TRƯỚC KHI BẤM KÝ"'), cols=CC, moc=True, chat=dict(ten='Anh Tâm tổ giao hàng', tv='Đang hoạt động', gio='22:50', mau=G_, msgs=[
        ('me', 'Mẹ em từng vay rồi anh, em mới biết'),
        ('Anh Tâm tổ giao hàng', 'Mai Chủ nhật, em hỏi văn phòng anh Huy thử'),
        ('me', 'Dạ, hạn ký tới nửa đêm mai')]),
      say=("Khuya, Khoa nhắn anh Tâm: mẹ em từng vay rồi, giờ em mới biết. Anh Tâm bảo sáng mai ghé văn phòng em hỏi cho rõ, còn kịp trước hạn ký.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (KHOA, 'noi', 'worried'), 'SÁNG CHỦ NHẬT · VĂN PHÒNG', ('"VAY HAY KHÔNG,', 'EM TÍNH GIÚP ANH"'),
    ("Sáng Chủ nhật, Khoa chở mẹ tới văn phòng em, mang theo cái hộp bánh thiếc. Khoa hỏi: vay hay không, em tính giúp anh. "
     "Em bảo chưa vội trả lời vay hay không, mình ghép ba chi tiết theo thứ tự đã."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (KHOA, 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG CHỮ NHỎ TRÊN ỨNG DỤNG', ('CHI TIẾT 1: 45%/NĂM', 'BẰNG 3,75% MỖI THÁNG'),
    ("Chi tiết một, dòng chữ nhỏ. Bốn mươi lăm phần trăm mỗi năm, chia cho mười hai tháng, là gần ba phẩy tám phần trăm mỗi tháng. "
     "Khoa nhìn thấy số bốn phẩy năm và tưởng là lãi năm. Ai đọc vội cũng dễ nhầm như thế."), nguoc=True),
 dict(k='giay', cap=('CÙNG 30 TRIỆU, 12 THÁNG', 'TRẢ TỪ 33,3 ĐẾN 39,7 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='VAY 30 TRIỆU, TRẢ ĐỀU 12 THÁNG (EM TỰ TÍNH)', so='Dư nợ giảm dần · chưa kể phí bảo hiểm khoản vay, phí chuyển tiền', dau='EM TÍNH', dieu=[
        ('Nếu lãi 20%/năm', 'TỔNG 33,3 TRIỆU'), ('Nếu lãi 45%/năm', 'TỔNG 37,8 TRIỆU'), ('Nếu lãi 55%/năm', 'TỔNG 39,7 TRIỆU')]),
      say=("Em tính trả đều mười hai tháng. Nếu lãi đúng bằng trần hai mươi phần trăm của luật dân sự, mỗi tháng gần hai triệu tám trăm nghìn, tổng khoảng ba mươi ba triệu ba trăm nghìn. "
           "Với bốn mươi lăm phần trăm, mỗi tháng khoảng ba triệu một trăm năm mươi nghìn, tổng ba mươi bảy triệu tám trăm nghìn. "
           "Nếu bị xếp mức năm mươi lăm phần trăm, tổng gần ba mươi chín triệu bảy trăm nghìn.")),
 D3('vp', ('huy', 'chitay', 'smile'), (KHOA, 'dienthoai', 'worried'), 'CHI TIẾT 2 · ĐƯỜNG NỨT TRÊN MÀN HÌNH', ('CHI TIẾT 2: MÁY CŨ VẪN CHẠY', 'MUA NGAY HAY MUA SAU?'),
    ("Chi tiết hai, đường nứt trên màn hình. Máy cũ vẫn nhận đơn, nghĩa là chiếc máy mới không làm ra thêm đồng nào cho Khoa. "
     "Nếu mỗi tháng để dành hai triệu năm trăm nghìn, mười hai tháng là đủ ba mươi triệu. "
     "So với góp ba triệu một trăm năm mươi nghìn, mỗi tháng nhẹ hơn khoảng sáu trăm năm mươi nghìn, chỉ đổi lại là chờ thêm một năm."), nguoc=True),
 dict(k='giay', cap=('GỬI 30 TRIỆU: LÃI KHOẢNG 2', 'VAY 30 TRIỆU: LÃI 7,8 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='CÙNG 30 TRIỆU, CÙNG 12 THÁNG (EM TỰ TÍNH)', so='Lãi gửi trực tuyến 12 tháng: Báo Lâm Đồng 2/12/2026', dau='EM TÍNH', dieu=[
        ('Gửi trực tuyến, lãi 6,8%/năm', 'LÃI KHOẢNG 2 TRIỆU'), ('Vay tiền mặt, lãi 45%/năm', 'LÃI KHOẢNG 7,8 TRIỆU'), ('Chênh lệch', 'GẦN GẤP 4 LẦN')]),
      say=("Đặt hai chiều cạnh nhau. Theo Báo Lâm Đồng đầu tháng này, gửi trực tuyến mười hai tháng ở ba ngân hàng lớn được sáu phẩy tám phần trăm mỗi năm. "
           "Ba mươi triệu gửi một năm được khoảng hai triệu đồng tiền lãi. Vay ba mươi triệu ở mức bốn mươi lăm phần trăm thì trả khoảng bảy triệu tám trăm nghìn tiền lãi, gần gấp bốn.")),
 D3('vp', ('huy', 'chitay', 'smile'), (ME, 'noi', 'worried'), 'CHI TIẾT 3 · CÁI HỘP BÁNH THIẾC', ('CHI TIẾT 3: VAY LÚC CẦN', 'KHÁC VAY LÚC MUỐN'),
    ("Chi tiết ba, cái hộp bánh thiếc. Bảy năm trước, cô Hạnh vay vì bố Khoa nằm viện, không chờ được. Lúc ấy, lãi cao vẫn là cái giá đáng trả để có tiền ngay. "
     "Còn chiếc điện thoại mới thì chờ được. Cùng một tờ hợp đồng, nhưng một bên là cần, một bên là muốn."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), (KHOA, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA KHOA', ('VAY TIÊU DÙNG KHÔNG XẤU', 'XẤU LÀ KHÔNG ĐỌC SỐ NĂM'),
    ("Vậy em trả lời thẳng. Vay tiêu dùng không xấu, và mức lãi kia là hợp pháp. "
     "Điều cần làm là đọc lãi theo năm, tính tổng tiền trả, rồi tự hỏi khoản vay này giải quyết việc cần hay việc muốn. Còn ký hay không, em không chọn thay Khoa.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho ba mươi triệu', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO CHIẾC ĐIỆN THOẠI MỚI'), cols=CC, moc=True,
      cards=[('ĐỂ DÀNH 12 THÁNG', '2,5 triệu mỗi tháng', 'Mua bằng tiền của mình'), ('MÁY RẺ HƠN, VAY ÍT HƠN', 'Bớt tiền gốc', 'Bớt luôn tiền lãi'), ('VAY ĐỦ 30 TRIỆU', 'Đọc lãi theo năm', 'Tổng trả 37,8 triệu')],
      say=("Khoa có ba con đường. Một, để dành mười hai tháng, mỗi tháng hai triệu năm trăm nghìn, rồi mua bằng tiền của mình. "
           "Hai, chọn máy rẻ hơn để vay ít hơn, bớt gốc thì bớt luôn lãi. "
           "Ba, vay đủ ba mươi triệu, nhưng biết rõ tổng phải trả khoảng ba mươi bảy triệu tám trăm nghìn.")),
 dict(k='chat', cap=('"EM CHƯA BẤM KÝ', 'EM MUA MIẾNG DÁN MÀN HÌNH"'), cols=CC, moc=True, chat=dict(ten='Anh Tâm tổ giao hàng', tv='Đang hoạt động', gio='23:20', mau=G_, msgs=[
        ('me', 'Em để hạn ký trôi qua rồi anh'),
        ('Anh Tâm tổ giao hàng', 'Vậy máy cũ tính sao?'),
        ('me', 'Em mua miếng dán màn hình, để dành tiếp')]),
      say=("Tối Chủ nhật, Khoa nhắn anh Tâm: em để hạn ký trôi qua rồi. Cậu mua một miếng dán màn hình mới, và bắt đầu để dành từ tuần sau.")),
 dict(k='checklist', ch='Phép thử cho nhà anh chị', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'LÃI TRÊN HỢP ĐỒNG LÀ BAO NHIÊU?'), cols=CC, moc=True,
      items=[('A. Dưới 20% mỗi năm', G_), ('B. Từ 20% đến 40% mỗi năm', V_), ('C. Trên 40% mỗi năm', R_)],
      say=("Phép thử cho nhà anh chị. Lấy hợp đồng trả góp hay khoản vay gần nhất ra, tìm con số lãi tính theo năm. "
           "A, dưới hai mươi phần trăm mỗi năm. B, từ hai mươi đến bốn mươi phần trăm. C, trên bốn mươi phần trăm. "
           "Mốc này em tự đặt để soi, không phải mốc của luật.")),
 dict(k='checklist', anh=HCM, cap=('3 DÒNG PHẢI ĐỌC', 'TRƯỚC KHI BẤM KÝ'), cols=CC, moc=True,
      items=[('Lãi tính theo năm', V_), ('Tổng số tiền phải trả', V_), ('Phí và bảo hiểm bán kèm', V_)],
      say=("Ba dòng phải đọc trước khi bấm ký. Một, lãi tính theo năm, không phải theo tháng. Hai, tổng số tiền phải trả cả kỳ. "
           "Ba, các khoản phí và bảo hiểm bán kèm, vì có nơi còn cho vay thêm để trả phí bảo hiểm ấy.")),
 D3('cf', (KHOA, 'noi', 'relief'), (ME, 'noi', 'smile'), 'KẾT · SÁNG THỨ HAI ĐẦU HẺM', ('CHIẾC MÁY CŨ', 'VÀ MỘT TỜ GIẤY MỚI'),
    ("Sáng thứ Hai, trước giờ chạy đơn, Khoa phụ mẹ dọn hàng xôi đầu hẻm. "
     "Tối hôm trước, cậu bỏ vào hộp bánh thiếc một tờ giấy: mỗi tháng để dành hai triệu năm trăm nghìn. "
     "Cô Hạnh không nói gì, chỉ gói thêm cho con một gói xôi."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'LÃI THEO NĂM CỦA ANH CHỊ'), cols=CC,
      say=("Khoản trả góp gần nhất của anh chị đang chịu lãi bao nhiêu phần trăm mỗi năm? "
           "A, dưới hai mươi phần trăm. B, từ hai mươi đến bốn mươi. Hay C, trên bốn mươi phần trăm? Nếu ở C, anh chị sẽ trả nốt, trả sớm, hay chưa từng đọc con số ấy?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Vay Tiêu Dùng Tết: Luật Trần 20%, Vay Tiền Mặt Tới 55%?'
MT = ("Vay tiêu dùng dịp Tết: Bộ luật Dân sự giới hạn lãi thỏa thuận 20%/năm, nhưng biểu lãi công bố của một công ty tài chính lớn cho khách mới vay tiền mặt là 45–55%/năm. Vì sao vẫn hợp pháp? "
      "Vay 30 triệu mua điện thoại, trả góp 12 tháng thì tổng cộng trả bao nhiêu, so với gửi tiết kiệm cùng số tiền? "
      "Khoa, 23 tuổi, chạy giao hàng ở TP.HCM, nhận thông báo khoản vay 30 triệu được duyệt; mẹ là cô Hạnh bán xôi đầu hẻm, chị họ làm ở ngân hàng. "
      "Ba chi tiết, số liệu cả nước, so sánh Hàn Quốc – Thái Lan và một phép thử 5 phút. Số tiền nhà Khoa là ví dụ giả định; lãi suất cụ thể tùy hợp đồng từng người.\n\n"
      "Nguồn số liệu:\n"
      "• Bộ luật Dân sự 2015, Điều 468: lãi suất thỏa thuận không vượt quá 20%/năm, trừ trường hợp luật khác có liên quan quy định khác (Thư viện Pháp luật 7/4/2023; Báo Quốc tế 21/3/2024)\n"
      "• Luật Các tổ chức tín dụng 2024 (32/2024/QH15), Điều 100 khoản 2: tổ chức tín dụng và khách hàng có quyền thỏa thuận về lãi suất, phí cấp tín dụng (Thư viện Pháp luật 10/9/2024); Điều 4: công ty tài chính là tổ chức tín dụng phi ngân hàng, có công ty tài chính chuyên ngành tín dụng tiêu dùng\n"
      "• Home Credit, thông tin lãi suất sản phẩm cho vay tiền mặt, áp dụng từ 21/7/2026: khách hàng mới 45%–55%/năm, khách hàng hiện hữu 16,22%–49,50%/năm, theo dư nợ giảm dần\n"
      "• Home Credit thông báo 7/1/2026: lãi suất thẻ tín dụng từ 2/2/2026 là 49,5%/năm\n"
      "• Người Quan Sát 30/1/2026: thẻ quốc tế hạng chuẩn Vietcombank, BIDV tăng từ 18% lên 22%/năm. Báo Quốc tế 21/3/2024: thẻ tín dụng thường không tính lãi nếu thanh toán đủ đúng hạn\n"
      "• Báo Chính phủ (VCCI đăng lại 2/10/2026): đến cuối 8/2026 tín dụng tiêu dùng toàn hệ thống khoảng 4,62 triệu tỷ đồng, tăng 21,75% so cùng kỳ, chiếm 22,56% tổng dư nợ; khối công ty tài chính gần 185.000 tỷ đồng, tăng 13,37%\n"
      "• Thị trường Tài chính Tiền tệ 18/12/2026 (FiinRatings): nửa đầu 2026 ngành tài chính tiêu dùng có biên lãi thuần 17,2%, chi phí tín dụng 10,8% (năm 2023: 14,2%)\n"
      "• Báo Lâm Đồng 2/12/2026: tiền gửi trực tuyến kỳ hạn 12–13 tháng ở Vietcombank, BIDV, VietinBank 6,8%/năm; Agribank 5,4%/năm\n"
      "• Seoul Economic Daily 16/6/2026 (số liệu BIS): nợ hộ gia đình Hàn Quốc bằng 88,6% GDP cuối 2025, đỉnh 99,1% quý 3/2021\n"
      "• The Nation 15/7/2026 (SCB EIC): nợ hộ gia đình Thái Lan bằng 85,9% GDP quý 1/2026\n"
      "• Em tự tính (trả đều 12 tháng, dư nợ giảm dần, chưa kể phí bảo hiểm khoản vay và phí chuyển tiền): vay 30 triệu lãi 20%/năm trả khoảng 2,78 triệu/tháng, tổng ≈ 33,3 triệu; "
      "lãi 45%/năm ≈ 3,15 triệu/tháng, tổng ≈ 37,8 triệu (lãi ≈ 7,8 triệu); lãi 55%/năm ≈ 3,31 triệu/tháng, tổng ≈ 39,7 triệu; 45% ÷ 12 = 3,75%/tháng; "
      "gửi 30 triệu 12 tháng lãi 6,8% ≈ 2,04 triệu tiền lãi (7,8 ÷ 2,04 ≈ 3,8 lần); để dành 2,5 triệu × 12 = 30 triệu. Mốc A/B/C (20% và 40% mỗi năm) là mốc tự đặt để soi.\n\n"
      "Tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-24', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='Anh Huy duyệt (bù khung 22–25/12)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['vay tiêu dùng', 'vay tiền mặt', 'lãi suất công ty tài chính', 'trần lãi suất 20%', 'lãi thẻ tín dụng', 'trả góp điện thoại', 'vay tiêu dùng Tết', 'tín dụng tiêu dùng 2026', 'nợ hộ gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['VAY 30TR', 'TRẢ 37,8TR'], badge='12 THÁNG · EM TỰ TÍNH', bia_anh=HCM,
    bia_hook_b=['GỬI: LÃI 2TR', 'VAY: LÃI 7,8TR'], badge_b='CÙNG 30 TRIỆU, 1 NĂM',
    bia_hook_c=['SHIPPER 23T', 'KÝ KHÔNG???'], badge_c='HẠN KÝ NỬA ĐÊM',
    reel_hook='VAY 30 TRIỆU MUA MÁY|TRẢ BAO NHIÊU???',
    fb_post=("Luật dân sự giới hạn lãi 20%/năm, vậy sao vay tiền mặt ở công ty tài chính có mức 45–55%/năm vẫn hợp pháp?\n"
             "👉 Vay 30 triệu mua điện thoại, trả 12 tháng: tổng phải trả bao nhiêu (em tự tính)?\n👉 Cả nước đang vay tiêu dùng khoảng 4,62 triệu tỷ đồng (cuối 8/2026)\n"
             "Ba dòng phải đọc trước khi bấm ký.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: VAY TIÊU DÙNG TẾT, TRẦN 20%% VÀ VAY TIỀN MẶT 45–55%% (NV1 21/12/2026). %d cảnh 3D.\n" % n3 +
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
    print('phòng khách trên TỔNG chữ: %.1f%%' % (100 * bc.get('phongkhach', 0) / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
