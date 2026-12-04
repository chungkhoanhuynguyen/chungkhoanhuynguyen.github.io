# -*- coding: utf-8 -*-
# NV1 5/12/2026 – VIDEO DÀI kênh chính "Từ 3 Tỷ Lên 10 Tỷ: Tiệm Anh Đạt Nhẹ Thuế Thật Không?" (KEY CH1012HK, đăng 10/12/2026 10:00).
# Đề: hộ kinh doanh sau khi bỏ thuế khoán – cách tính thuế, sổ sách, hóa đơn đầu vào của MỘT tiệm (không nói thu ngân sách – khác CH0712NS).
# Nguồn (mở trang gốc 5/12/2026):
#  - Báo Văn hóa 21/11/2026: Quốc hội thông qua chiều 20/11/2026 luật sửa đổi 3 luật thuế; hộ doanh thu trên 1 tỷ đến 10 tỷ được chọn 1 trong 2 cách
#    (theo thu nhập tính thuế / theo tỷ lệ trên doanh thu); ngưỡng chọn nâng từ 3 tỷ lên 10 tỷ; áp dụng từ kỳ tính thuế 2027; giao Chính phủ quy định chi tiết.
#    Báo Pháp luật VN (Doanh nhân) 21/11/2026 cùng tin (99,98% hộ doanh thu không quá 10 tỷ; chuyên gia Vũ Thị Bình: tính theo tỷ lệ vẫn phải lưu hóa đơn đầu vào để chứng minh nguồn gốc).
#  - Báo Đầu tư, đăng lại VCCI 25/11/2026: Chủ tịch Hội Tư vấn Thuế VN – chi phí đã phát sinh mà không chứng minh được có thể không được trừ, thu nhập tính thuế cao hơn kết quả thật;
#    được chọn phương pháp "không đồng nghĩa với việc chắc chắn được giảm số thuế phải nộp".
#  - Diễn đàn Doanh nghiệp 22/11/2026: trước đây 1–3 tỷ được chọn, 3–10 tỷ bắt buộc theo thu nhập; NĐ 68/2026 (sửa bởi NĐ 141/2026): hộ dùng cách theo thu nhập phải giữ 2 năm liên tiếp,
#    chưa rõ hộ dùng cách này năm 2026 có chuyển ngay năm 2027 được không.
#  - Nhân Dân 29/4/2026 + Tạp chí Công Thương 1/5/2026: NĐ 141/2026/NĐ-CP ký 29/4/2026, thay "500 triệu" bằng "01 tỷ đồng", hiệu lực từ 1/1/2026;
#    hộ doanh thu năm trên 1 tỷ phải dùng HĐĐT có mã hoặc từ máy tính tiền. (Tuổi Trẻ 24/4/2026: QH bỏ con số 500 triệu cứng trong luật, giao Chính phủ.)
#  - Đại Đoàn Kết 20/1/2026: tỷ lệ TNCN trên phần doanh thu vượt ngưỡng: hàng hóa 0,5%, dịch vụ 2%, sản xuất/vận tải 1,5%; cách theo thu nhập 15% (đến 3 tỷ);
#    trên 3 đến 50 tỷ 17% thu nhập tính thuế; GTGT hàng hóa 1% doanh thu; chi phí được trừ phải có hóa đơn, chứng từ, khoản từ 5 triệu trả không dùng tiền mặt;
#    năm 2026 khai 2 lần: 31/7/2026 và 31/1/2027. (Ngưỡng 500 triệu trong bài đã được NĐ 141 nâng lên 1 tỷ.)
#  - Zing (Znews) 1/1/2026: chính thức bỏ thuế khoán từ 1/1/2026, hộ tự khai theo doanh thu thực.
#  - Dân trí 14/11/2025 (Cục Thuế): 3 rủi ro khi không lấy hóa đơn đầu vào: không chứng minh nguồn gốc (nguy cơ tịch thu), chi phí không được ghi nhận (truy thu, phạt), nghi trốn thuế;
#    cuối 2024 gần 2 triệu hộ nộp thuế khoán, thuế khoán bình quân 672–700 nghìn đồng/tháng.
#  - VietnamFinance, đăng lại VCCI 28/9/2026 (Bộ Tài chính): 2.696.863 hộ = 99,98% có doanh thu không quá 10 tỷ.
#    Đầu tư Tài chính (ghi nhận 1/10/2026), VCCI đăng lại 2/10/2026 (Bộ Tài chính): nhóm 3–10 tỷ chiếm 0,73%, khoảng hơn 20.000 hộ.
#  - Lần trước – Đại Đoàn Kết 25/9/2025 (Cục Thuế): từ 1/6/2025 hộ khoán doanh thu từ 1 tỷ/năm bán cho người tiêu dùng phải dùng HĐĐT từ máy tính tiền (NĐ 70/2025);
#    theo TT 40/2021 hộ khoán không bắt buộc lưu hóa đơn mua vào; khảo sát gần 1.400 hộ (Hiệp hội Ngân hàng dẫn lại): 21% tạm ngừng hoạt động.
#    Báo Lào Cai 21/7/2025 (Cục Thuế): đến 15/7/2025 có 252.635 cơ sở đăng ký HĐĐT từ máy tính tiền, gấp 2,4 lần cuối 2024.
#  - KHÔNG mở được bài VietnamFinance 24/11/2026 "Cảnh báo 3 nguy cơ nếu thiếu hóa đơn" (trang chặn) -> "3 rủi ro" lấy theo Cục Thuế (Dân trí 14/11/2025).
# Em tự tính (python) – VÍ DỤ GIẢ ĐỊNH tiệm anh Đạt: doanh thu 300 triệu/tháng = 3,6 tỷ/năm, xếp nhóm bán hàng hóa (công thay lắp tính vào giá phụ tùng; tiền công tách riêng có thể chịu tỷ lệ cao hơn);
#   khoán cũ giả định 2,5 triệu/tháng = 30 triệu/năm (gồm cả GTGT và TNCN). Chi thật 3,2 tỷ -> lãi thật 400 triệu.
#   Giả định năm 2025 tiệm cũng trên 3 tỷ -> năm 2026 thuộc nhóm tính theo thu nhập 17% (VnEconomy 13/10/2025: đề án xếp nhóm 3 khi vượt 3 tỷ 2 năm liên tiếp;
#   Thuế & Hải quan 1/12/2026: hộ vượt 3 tỷ trong năm 2026 thì từ năm sau mới chuyển). Trường hợp cụ thể hỏi cơ quan thuế.
#   Giảm 30% thuế TNCN phải nộp kỳ 2026, 2027 cho cá nhân KD doanh thu không quá 10 tỷ (Nghị quyết QH 24/8/2026, Đại Đoàn Kết 24/8/2026; chờ nghị định) -> hệ số 0,7.
#   Đủ chứng từ: (3,6-3,2) x 17% x 0,7 = 47,6 ≈ 48 triệu; GTGT 1% x 3,6 tỷ = 36 triệu (không giảm); tổng 83,6 ≈ 84 triệu = 2,8 lần khoán (gần 3 lần).
#   Thiếu chứng từ 800 triệu (chi có giấy tờ 2,4 tỷ): (3,6-2,4) x 17% x 0,7 = 142,8 ≈ 143 triệu = 35,7% lãi thật (khoảng 36%);
#   chênh 95,2 ≈ 95 triệu = 2,86 tháng lãi (400/12 = 33,3 triệu/tháng) -> gần 3 tháng. Mỗi 100 triệu chi không được trừ -> thuế thêm 17 x 0,7 = 11,9 ≈ 12 triệu.
#   2027 nếu chọn theo tỷ lệ và công thức như nhóm dưới 3 tỷ năm 2026: (3,6-1) x 0,5% x 0,7 = 9,1 ≈ 9 triệu.
#  - Ngày bài Đầu tư Tài chính "hơn 20.000 hộ": VietnamFinance ghi nhận 1/10/2026, VCCI đăng lại 2/10/2026.
# Đạt, Nhung, Phát là nhân vật hư cấu. Mốc truyện 20/11–5/12/2026 (trước ngày đăng 10/12).
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261205_0003'
KEY = 'CH1012HK'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
DAT, NHUNG, PHAT, HUY = 'hung', 'trang', 'cuong', 'huy'

S = [
 dict(k='noti', ch='Mở đầu', cap=('TỪ 3 TỶ LÊN 10 TỶ', 'ĐƯỢC CHỌN CÁCH TÍNH THUẾ'), cols=CC, noti=dict(gio='21:10', ngay='Thứ Bảy 21/11', items=[
        ('Tin tức', 'Tóm tắt theo Báo Văn hóa · 21/11/2026', 'Quốc hội thông qua: hộ kinh doanh doanh thu trên 1 tỷ đến 10 tỷ được chọn cách tính thuế, từ năm 2027', V_),
        ('Zalo', 'Nhóm chủ tiệm phụ tùng', 'Lên 10 tỷ rồi, nhẹ thuế rồi anh em ơi!', G_)]),
      say=("Năm nay tiệm nhà anh chị sẽ nộp bao nhiêu tiền thuế, đã tính thử chưa? "
           "Ngày hai mươi tháng mười một, Quốc hội thông qua luật nâng mốc doanh thu được chọn cách tính thuế của hộ kinh doanh, từ ba tỷ lên mười tỷ đồng một năm, áp dụng từ năm sau. "
           "Trong nhóm Zalo các chủ tiệm, anh Đạt thấy ai cũng bảo: vậy là nhẹ thuế rồi.")),
 dict(k='bignum', short=True, anh=HCM, cap=('LÃI THẬT 400 TRIỆU', 'THUẾ THU NHẬP CÓ THỂ 143 TRIỆU'), cols=CR,
      value=143, fmt='{:,.0f}', unit=' TRIỆU', top='THUẾ THU NHẬP NĂM 2026 CỦA TIỆM, THEO SỔ HIỆN TẠI · VÍ DỤ GIẢ ĐỊNH · EM TỰ TÍNH',
      sub='Lãi thật giả định 400 triệu · 17%, đã giảm 30%: Đại Đoàn Kết 20/1 và 24/8/2026', col=R_,
      say=("Nhưng cậu cháu học kế toán cộng sổ xong thì nói: năm nay, thuế thu nhập của tiệm có thể khoảng một trăm bốn mươi ba triệu đồng. "
           "Bằng khoảng ba mươi sáu phần trăm tiền lãi thật. Luật vừa nới, sao tiệm lại có thể mất ngần ấy? Cuối phim em gửi anh chị một phép thử năm phút.")),
 D3('pk', (DAT, 'dienthoai', 'smile'), (NHUNG, 'noi', 'worried'), 'TỐI THỨ BẢY · NHÀ SAU TIỆM', ('TIỆM SỬA XE, BÁN PHỤ TÙNG', '12 NĂM ĐÓNG KHOÁN'),
    ("Em, Huy Nguyễn, kể chuyện anh Đạt. Nhân vật hư cấu, số liệu thật. Anh Đạt mở tiệm sửa xe máy, bán phụ tùng đã mười hai năm. "
     "Vợ anh, chị Nhung, giữ sổ. Cháu anh, cậu Phát, học năm cuối ngành kế toán.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Cuốn sổ bìa xanh', V_), ('2. Xấp giấy viết tay', V_), ('3. Câu cửa miệng của anh Đạt', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, cuốn sổ bìa xanh chị Nhung ghi mỗi tối. "
           "Hai, xấp giấy viết tay trong ngăn kéo, của mối phụ tùng quen ở chợ. Ba, câu anh Đạt hay nói: mười hai năm đóng khoán, có ai hỏi hóa đơn đâu.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Mười hai năm đóng khoán', cap=('TIỆM BÁN 300 TRIỆU MỖI THÁNG', 'TRƯỚC ĐÂY ĐÓNG KHOÁN'), cols=CC, moc=True, giay=dict(
        tieu_de='TIỆM ANH ĐẠT (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính', dau='VÍ DỤ', dieu=[
        ('Doanh thu mỗi tháng', '300 TRIỆU'), ('Doanh thu cả năm', '3,6 TỶ'), ('Xếp nhóm để tính', 'CẢ TIỆM THEO NHÓM HÀNG HÓA'), ('Thuế khoán trước năm 2026', '2,5 TRIỆU MỖI THÁNG')]),
      say=("Em giả định tiệm bán khoảng ba trăm triệu đồng mỗi tháng, chủ yếu là phụ tùng, nên em tính cả tiệm theo nhóm bán hàng hóa. Tiền công dịch vụ tách riêng có thể chịu tỷ lệ cao hơn. "
           "Trước đây tiệm đóng khoán, tức là nộp một mức cơ quan thuế ấn định sẵn, em giả định hai triệu năm trăm nghìn đồng mỗi tháng.")),
 dict(k='noti', cap=('GẦN 2 TRIỆU HỘ ĐÓNG KHOÁN', 'TỪ 1/1/2026 BỎ HẲN'), cols=CR, moc=True, noti=dict(gio='06:40', ngay='Chủ nhật 22/11', items=[
        ('Tin tức', 'Tóm tắt theo Dân trí · 14/11/2025', 'Cuối năm 2024: gần 2 triệu hộ nộp thuế khoán, bình quân khoảng 672–700 nghìn đồng/tháng', V_),
        ('Tin tức', 'Tóm tắt theo Znews · 1/1/2026', 'Chính thức bỏ thuế khoán từ 1/1/2026, hộ kinh doanh tự khai theo doanh thu thực', R_)]),
      say=("Theo Cục Thuế, cuối năm hai nghìn không trăm hai mươi tư cả nước có gần hai triệu hộ nộp thuế khoán. "
           "Từ ngày một tháng một năm nay, thuế khoán bị bỏ, hộ tự khai theo doanh thu thực.")),
 D3('pk', (NHUNG, 'noi', 'smile'), (DAT, 'noi', 'smile'), 'SÁNG CHỦ NHẬT · NHÀ SAU TIỆM', ('"TIỀN BÁN RA ĐÃ CÓ', 'MÁY TÍNH TIỀN IN HÓA ĐƠN"'),
    ("Chị Nhung bảo sổ chị ghi đủ cả. "
     "Anh Đạt gật gù: tiền bán ra đã có máy tính tiền in hóa đơn từ giữa năm ngoái, có gì mà sợ."), nguoc=True),
 dict(k='giay', cap=('DƯỚI 1 TỶ KHÔNG NỘP THUẾ', 'TRÊN 3 TỶ: BẮT BUỘC 1 CÁCH'), cols=CC, moc=True, giay=dict(
        tieu_de='CÁCH TÍNH THUẾ HỘ KINH DOANH NĂM 2026', so='NĐ 141/2026, theo Nhân Dân 29/4/2026 · Diễn đàn Doanh nghiệp 22/11/2026', dau='TIN THẬT', dieu=[
        ('Doanh thu từ 1 tỷ trở xuống', 'KHÔNG NỘP THUẾ'), ('Trên 1 tỷ đến 3 tỷ', 'ĐƯỢC CHỌN 1 TRONG 2 CÁCH'), ('Trên 3 tỷ', 'TÍNH THEO THU NHẬP, 17%'), ('Trên 1 tỷ', 'BẮT BUỘC HÓA ĐƠN ĐIỆN TỬ')]),
      say=("Năm nay, doanh thu từ một tỷ đồng trở xuống không phải nộp thuế. "
           "Trên một tỷ đến ba tỷ được chọn: theo tỷ lệ trên doanh thu, hoặc theo thu nhập, tức tiền bán trừ đi tiền chi. "
           "Còn trên ba tỷ thì tính theo thu nhập. Em giả định năm ngoái tiệm anh Đạt cũng trên ba tỷ, nên năm nay thuộc nhóm này. Trường hợp cụ thể, anh chị hỏi cơ quan thuế.")),
 D3('pk', (PHAT, 'noi', 'smile'), (DAT, 'noi', 'worried'), 'TỐI CHỦ NHẬT · CẬU PHÁT VỀ', ('TIỀN BÁN TRỪ TIỀN CHI', 'PHẦN CÒN LẠI NỘP 17%'),
    ("Tối Chủ nhật, Phát về phụ tiệm, giải thích cho chú: năm nay lấy tiền bán trừ tiền chi, phần còn lại nộp mười bảy phần trăm. "
     "Anh Đạt gật gù, việc cộng sổ giao hết cho cháu.")),
 dict(k='noti', cap=('NĂM 2026 VÀ 2027', 'GIẢM 30% THUẾ THU NHẬP'), cols=CC, moc=True, noti=dict(gio='22:00', ngay='Chủ nhật 22/11', items=[
        ('Tin tức', 'Tóm tắt theo Đại Đoàn Kết · 24/8/2026', 'Quốc hội: giảm 30% thuế TNCN phải nộp từ kinh doanh cho cá nhân doanh thu không quá 10 tỷ, kỳ 2026 và 2027', G_),
        ('Tin tức', 'Tóm tắt theo Đại Đoàn Kết · 24/8/2026', 'Nội dung cụ thể chờ nghị định của Chính phủ', V_)]),
      say=("Thêm một tin vui: theo nghị quyết Quốc hội tháng tám, năm nay và năm sau, hộ có doanh thu không quá mười tỷ được giảm ba mươi phần trăm thuế thu nhập phải nộp. "
           "Chi tiết chờ nghị định, em tạm tính theo mức giảm này.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Con số của cậu Phát', cap=('LÃI THẬT 400 TRIỆU', 'THUẾ THU NHẬP KHOẢNG 48 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='PHÁT CỘNG SỔ NĂM 2026 (VÍ DỤ GIẢ ĐỊNH)', so='Em tự tính · 17%: Đại Đoàn Kết 20/1/2026 · giảm 30%: Đại Đoàn Kết 24/8/2026', dau='VÍ DỤ', dieu=[
        ('Tiền bán cả năm', '3,6 TỶ'), ('Tiền chi thật cả năm', '3,2 TỶ'), ('Lãi thật', '400 TRIỆU'), ('Thuế thu nhập, đã giảm 30%', 'KHOẢNG 48 TRIỆU')]),
      say=("Phát cộng sổ. Trừ hết tiền hàng, mặt bằng, công thợ, em giả định tiệm lãi thật khoảng bốn trăm triệu một năm. "
           "Nếu mọi khoản chi được trừ, thuế thu nhập sau giảm khoảng bốn mươi tám triệu đồng.")),
 D3('pk', (DAT, 'noi', 'worried'), (PHAT, 'noi', 'smile'), 'TỐI CHỦ NHẬT · BÀN TÍNH TIỀN', ('HAI LOẠI THUẾ KHOẢNG 84 TRIỆU', 'GẦN GẤP 3 TIỀN KHOÁN'),
    ("Còn thuế giá trị gia tăng, tức thuế tính trên mỗi món bán ra, khách trả qua giá, Phát tính khoảng ba mươi sáu triệu nữa. "
     "Cộng hai loại thuế, gần gấp ba tiền khoán cũ. Anh Đạt thở dài, nhưng chịu."), nguoc=True),
 dict(k='chat', short=True, cap=('800 TRIỆU TIỀN CHI', 'CHƯA KHỚP ĐƯỢC'), cols=CR, moc=True, chat=dict(ten='Cậu Phát', tv='Đang hoạt động', gio='23:05', mau=R_, msgs=[
        ('Cậu Phát', 'Chú ơi, có khoảng 800 triệu tiền chi cháu chưa khớp được'),
        ('Cậu Phát', 'Nếu không trừ được, thuế thu nhập khoảng 143 triệu'),
        ('me', 'Sao lại thế cháu?')]),
      say=("Gần nửa đêm, Phát nhắn cho chú: có khoảng tám trăm triệu tiền chi cháu chưa khớp được. "
           "Nếu khoản này không được trừ, thuế thu nhập lên khoảng một trăm bốn mươi ba triệu đồng.")),
 dict(k='bars', anh=HN, cap=('CÙNG MỘT TIỆM, CÙNG SỐ LÃI', 'THUẾ CHÊNH KHOẢNG 95 TRIỆU'), cols=CR, moc=True,
      top='THUẾ THU NHẬP NĂM 2026 CỦA TIỆM, ĐÃ GIẢM 30%, TRIỆU ĐỒNG · VÍ DỤ GIẢ ĐỊNH · EM TỰ TÍNH',
      bars=[('Đủ giấy tờ', 48, G_, 'khoảng 48 triệu'), ('Thiếu 800 triệu', 143, R_, 'khoảng 143 triệu')],
      say=("Điều này nghĩa là gì với túi tiền anh chị? Cùng một tiệm, cùng số lãi thật, tiền thuế có thể chênh khoảng chín mươi lăm triệu đồng, "
           "gần bằng ba tháng tiền lãi của tiệm.")),
 dict(k='noti', cap=('HỘ 3 ĐẾN 10 TỶ', 'KHOẢNG HƠN 20.000 HỘ'), cols=CC, moc=True, noti=dict(gio='07:15', ngay='Thứ Hai 23/11', items=[
        ('Tin tức', 'Tóm tắt theo Đầu tư Tài chính · VCCI đăng lại 2/10/2026', 'Bộ Tài chính: nhóm hộ doanh thu 3–10 tỷ chiếm 0,73%, khoảng hơn 20.000 hộ', V_),
        ('Tin tức', 'Tóm tắt theo VietnamFinance · 28/9/2026', '2.696.863 hộ, tức 99,98% hộ kinh doanh, có doanh thu không quá 10 tỷ đồng/năm', G_)]),
      say=("Theo Bộ Tài chính, nhóm như tiệm anh Đạt, doanh thu từ ba tỷ đến mười tỷ đồng, chỉ khoảng hơn hai mươi nghìn hộ.")),
 D3('cf', (DAT, 'noi', 'smile'), (PHAT, 'noi', 'worried'), 'SÁNG THỨ BA · QUÁN NƯỚC', ('"SANG NĂM TÍNH THEO DOANH THU', 'KHỎI LO GIẤY TỜ"'),
    ("Sáng thứ Ba, ở quán nước đầu chợ, anh Đạt bảo cháu: sang năm chuyển sang tính theo doanh thu là khỏi lo giấy tờ. "
     "Phát chỉ mở máy tính ra bấm.")),
 # ---- Chương 3
 dict(k='giay', ch='Chương 3 – Cú lật: được chọn, chưa chắc nhẹ', cap=('NẾU NĂM 2027 TÍNH THEO DOANH THU', 'THUẾ THU NHẬP KHOẢNG 9 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='PHÁT TÍNH THỬ NĂM 2027 (VÍ DỤ GIẢ ĐỊNH)', so='Tỷ lệ 0,5%: Đại Đoàn Kết 20/1/2026 · giảm 30%: Đại Đoàn Kết 24/8/2026', dau='VÍ DỤ', dieu=[
        ('Phần doanh thu trên 1 tỷ', '2,6 TỶ'), ('Tỷ lệ với bán hàng hóa', '0,5%'), ('Thuế thu nhập, đã giảm 30%', 'KHOẢNG 9 TRIỆU'), ('Công thức chi tiết', 'CHỜ CHÍNH PHỦ HƯỚNG DẪN')]),
      say=("Phát tính thử cách mới. Giả sử công thức giống cách tính hiện nay của hộ từ một tỷ đến ba tỷ đồng. Khi đó tiệm nộp không phẩy năm phần trăm trên phần doanh thu vượt một tỷ, "
           "sau khi giảm còn khoảng chín triệu đồng thuế thu nhập. Luật giao Chính phủ quy định chi tiết, nên con số thật còn chờ hướng dẫn.")),
 D3('pk', (DAT, 'noi', 'smile'), (NHUNG, 'noi', 'worried'), 'TỐI THỨ BA · NHÀ SAU TIỆM', ('"VẬY LÀ NHẸ RỒI"', '"KHOAN ĐÃ, CÒN NĂM NAY"'),
    ("Anh Đạt reo lên: vậy là nhẹ rồi. Chị Nhung lật sổ, hỏi: thế còn thuế năm nay?")),
 dict(k='giay', cap=('ĐÃ TÍNH THEO THU NHẬP', 'PHẢI GIỮ 2 NĂM LIÊN TIẾP'), cols=CR, moc=True, giay=dict(
        tieu_de='CÚ LẬT TRONG NGHỊ ĐỊNH', so='NĐ 68/2026, sửa bởi NĐ 141/2026 · theo Diễn đàn Doanh nghiệp 22/11/2026', dau='TIN THẬT', dieu=[
        ('Luật 10 tỷ áp dụng từ', 'KỲ TÍNH THUẾ NĂM 2027'), ('Hộ đã tính theo thu nhập', 'GIỮ 2 NĂM LIÊN TIẾP'), ('Chuyển ngay sang năm 2027?', 'CẦN CHỜ HƯỚNG DẪN'), ('Thuế năm 2026', 'VẪN TÍNH THEO CÁCH CŨ')]),
      say=("Cú lật thứ nhất nằm trong nghị định. Hộ đã chọn tính thuế theo thu nhập phải giữ cách đó hai năm liên tiếp. "
           "Tiệm anh Đạt năm nay đã tính theo thu nhập, nên sang năm có đổi ngay được hay không, theo các chuyên gia, vẫn phải chờ hướng dẫn.")),
 dict(k='noti', cap=('ĐƯỢC CHỌN CÁCH TÍNH', 'CHƯA CHẮC NỘP ÍT HƠN'), cols=CC, moc=True, noti=dict(gio='08:30', ngay='Thứ Tư 25/11', items=[
        ('Tin tức', 'Tóm tắt theo Báo Đầu tư · 25/11/2026', 'Chủ tịch Hội Tư vấn Thuế VN: được chọn phương pháp không đồng nghĩa chắc chắn được giảm thuế', V_),
        ('Tin tức', 'Tóm tắt theo Đại Đoàn Kết · 20/1/2026', 'Thuế năm 2026 của hộ kinh doanh: khai 2 lần, hạn 31/7/2026 và 31/1/2027', R_)]),
      say=("Cú lật thứ hai: theo Chủ tịch Hội Tư vấn Thuế Việt Nam, được chọn cách tính chưa chắc đã nộp ít hơn. "
           "Và dù sang năm chọn cách nào, thuế năm nay của tiệm vẫn phải khai xong trước ngày ba mươi mốt tháng một năm sau.")),
 D3('pk', (NHUNG, 'noi', 'worried'), (DAT, 'noi', 'worried'), 'TỐI THỨ TƯ · NHÀ SAU TIỆM', ('LUẬT MỚI MỞ CỬA NĂM SAU', 'SỔ NĂM NAY VẪN LÀ SỔ NĂM NAY'),
    ("Với túi tiền anh chị, nghĩa là luật mới chỉ mở cửa cho năm sau. Thuế năm nay vẫn tính trên sổ sách năm nay."), nguoc=True),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Lần trước: máy tính tiền năm 2025', cap=('"CHÚ NHỚ ĐỢT MÁY TÍNH TIỀN', 'GIỮA NĂM NGOÁI KHÔNG?"'), cols=CC, moc=True, call=dict(ten='Cậu Phát', phu='Đang gọi', mau=V_, loi=[
        'Chú nhớ đợt máy tính tiền năm ngoái?', 'Cả chợ nhốn nháo mấy tuần', 'Rồi tiệm mình cũng quen']),
      say=("Phát nhắc chú chuyện năm ngoái. Từ ngày một tháng sáu năm hai nghìn không trăm hai mươi lăm, hộ khoán doanh thu từ một tỷ đồng một năm phải đổi cách bán. "
           "Bán cho khách là xuất hóa đơn điện tử từ máy tính tiền.")),
 dict(k='giay', short=True, cap=('HƠN 250 NGHÌN CƠ SỞ ĐĂNG KÝ', 'GẤP 2,4 LẦN CUỐI NĂM 2024'), cols=CC, moc=True, giay=dict(
        tieu_de='MÁY TÍNH TIỀN NĂM 2025 (LẦN TRƯỚC)', so='Cục Thuế, theo Báo Lào Cai 21/7/2025 · Đại Đoàn Kết 25/9/2025', dau='LẦN TRƯỚC', dieu=[
        ('Mốc áp dụng với hộ khoán', '1/6/2025'), ('Cơ sở đăng ký đến 15/7/2025', '252.635'), ('So với cuối năm 2024', 'GẤP 2,4 LẦN'), ('Trong đó hộ kinh doanh', '110.295')]),
      say=("Theo Cục Thuế, giữa tháng bảy năm ấy đã có hơn hai trăm năm mươi nghìn cơ sở đăng ký. "
           "Gấp hai phẩy bốn lần cuối năm trước.")),
 D3('cf', (PHAT, 'noi', 'worried'), (DAT, 'noi', 'worried'), 'NHỚ LẠI · GIỮA NĂM 2025', ('KHẢO SÁT GẦN 1.400 HỘ', '21% TỪNG TẠM NGỪNG'),
    ("Nhưng đó không phải giai đoạn dễ. Một khảo sát gần một nghìn bốn trăm hộ, được Hiệp hội Ngân hàng dẫn lại, cho thấy hai mươi mốt phần trăm từng tạm ngừng hoạt động. "
     "Áp lực lớn nhất là tiền thuế, tiền phần mềm, thiết bị.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: mốc 1 tỷ chia nghĩa vụ', V_), ('Giống: hộ lo chi phí tuân thủ', V_), ('Khác: lần trước siết, nay nới', G_), ('Khác: thuế khoán đã bỏ hẳn', G_)],
      say=("Hai điểm giống lần trước: mốc một tỷ đồng vẫn chia nghĩa vụ hóa đơn, và hộ vẫn lo chi phí để làm đúng. "
           "Hai điểm khác: lần trước thêm nghĩa vụ, lần này thêm quyền chọn; và giờ khoán đã bỏ hẳn.")),
 # ---- Chương 5
 D3('vp', (HUY, 'chitay', 'smile'), (DAT, 'noi', 'worried'), 'CHIỀU THỨ NĂM · VĂN PHÒNG', ('"TÁM TRĂM TRIỆU KIA', 'Ở ĐÂU RA?"'),
    ("Chiều thứ Năm, anh Đạt ghé văn phòng em, hỏi tám trăm triệu tiền chi không khớp kia ở đâu ra, tiệm anh có giấu gì đâu. "
     "Em bảo anh cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', (HUY, 'chitay', 'smile'), (DAT, 'noi', 'worried'), 'CHI TIẾT 1 · CUỐN SỔ BÌA XANH', ('CHI TIẾT 1: CUỐN SỔ', 'GHI TIỀN CHI, KHÔNG KẸP GIẤY'),
    ("Chi tiết một, cuốn sổ bìa xanh. Chị Nhung ghi tiền bán từng dòng, nhưng tiền nhập hàng chỉ ghi một con số mỗi ngày, không kẹp giấy tờ nào. "
     "Theo Chủ tịch Hội Tư vấn Thuế, khoản chi không chứng minh được thì có thể không được trừ. "
     "Em tính, cứ một trăm triệu tiền chi không được trừ, thuế của tiệm tăng khoảng mười hai triệu, đã tính phần được giảm."), nguoc=True),
 D3('vp', (HUY, 'chitay', 'smile'), (DAT, 'noi', 'worried'), 'CHI TIẾT 2 · XẤP GIẤY VIẾT TAY', ('CHI TIẾT 2: GIẤY VIẾT TAY', 'KHÔNG PHẢI HÓA ĐƠN'),
    ("Chi tiết hai, xấp giấy viết tay. Mối phụ tùng quen ở chợ giao hàng kèm tờ giấy ghi tay số tiền, không phải hóa đơn. "
     "Phần lớn số tiền chưa khớp nằm ở đây.")),
 dict(k='giay', cap=('CỤC THUẾ LƯU Ý', '3 RỦI RO KHI THIẾU HÓA ĐƠN'), cols=CR, moc=True, giay=dict(
        tieu_de='3 RỦI RO KHI KHÔNG LẤY HÓA ĐƠN ĐẦU VÀO', so='Cục Thuế, theo Dân trí 14/11/2025 · dòng 4: Báo Pháp luật VN 21/11/2026', dau='TIN THẬT', dieu=[
        ('1. Nguồn gốc hàng hóa', 'KHÓ CHỨNG MINH, CÓ THỂ BỊ TỊCH THU'), ('2. Chi phí mua hàng', 'KHÔNG ĐƯỢC GHI NHẬN'), ('3. Khi bị kiểm tra', 'CÓ THỂ BỊ NGHI TRỐN THUẾ'), ('Tính thuế theo doanh thu', 'VẪN PHẢI LƯU HÓA ĐƠN')]),
      say=("Hóa đơn đầu vào là hóa đơn khi tiệm mua hàng về. Cục Thuế lưu ý ba rủi ro khi hộ không lấy loại hóa đơn này. Một, khó chứng minh nguồn gốc hàng, có nguy cơ bị tịch thu. "
           "Hai, chi phí mua hàng không được ghi nhận. Ba, có thể bị nghi trốn thuế. "
           "Kể cả tính theo doanh thu, vẫn phải lưu loại hóa đơn này.")),
 D3('vp', (HUY, 'chitay', 'smile'), (DAT, 'noi', 'relief'), 'CHI TIẾT 3 · CÂU CỬA MIỆNG', ('CHI TIẾT 3: "CÓ AI HỎI ĐÂU"', 'HẾT KHOÁN, HẾT MIỄN LƯU'),
    ("Chi tiết ba, câu cửa miệng: mười hai năm đóng khoán, có ai hỏi hóa đơn đâu. Câu ấy đúng với thời khoán: theo Cục Thuế, hộ khoán không bắt buộc lưu hóa đơn mua vào. "
     "Nhưng từ đầu năm nay, gần hai triệu hộ khoán ấy đã chuyển sang tự khai. Thói quen cũ còn, quy định thì đã đổi."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'THIẾU GIẤY, LÃI TÍNH THUẾ PHỒNG'), cols=CC, moc=True,
      items=[('Sổ ghi tiền chi phải kèm giấy', V_), ('Giấy viết tay không thay hóa đơn', V_), ('Hết khoán, hết miễn lưu hóa đơn', V_)],
      say=("Ghép lại, tiệm anh Đạt không giấu gì. Tiệm chỉ thiếu giấy, nên thuế bị tính trên khoản lãi lớn hơn lãi thật. "
           "Câu hỏi đúng không phải luật mới cho chọn cách nào, mà là tiền chi của tiệm đã có giấy tờ chưa.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho tiệm anh Đạt', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO TIỆM ANH ĐẠT'), cols=CC, moc=True,
      cards=[('ĐƯỜNG 1', 'Gom chứng từ thật đang có', 'Chuyển khoản, phiếu giao hàng'), ('ĐƯỜNG 2', 'Hỏi cơ quan thuế', 'Năm 2027 đổi cách được không?'), ('ĐƯỜNG 3', 'Nhập từ mối có hóa đơn', 'Giá nhập có thể cao hơn')],
      say=("Ba con đường. Một, gom chứng từ thật đang có, như chuyển khoản, phiếu giao hàng, rồi hỏi cơ quan thuế khoản nào được trừ, khoản nào không. "
           "Khoản không chứng minh được thì chấp nhận không trừ. Hai, hỏi luôn: năm sau tiệm có được đổi cách tính không. "
           "Ba, từ nay nhập từ mối có hóa đơn, dù giá có thể cao hơn.")),
 dict(k='chat', cap=('"TỪ THÁNG NÀY EM XUẤT', 'HÓA ĐƠN ĐIỆN TỬ CHO ANH"'), cols=CC, moc=True, chat=dict(ten='Mối phụ tùng ở chợ', tv='Đang hoạt động', gio='17:40', mau=G_, msgs=[
        ('me', 'Từ nay lấy hàng, em xuất hóa đơn cho anh nhé'),
        ('Mối phụ tùng ở chợ', 'Dạ được, từ tháng này em xuất hóa đơn điện tử cho anh'),
        ('Mối phụ tùng ở chợ', 'Giá có nhích chút anh nhé')]),
      say=("Chiều thứ Sáu, anh Đạt nhắn mối phụ tùng quen: từ nay lấy hàng thì xuất hóa đơn. "
           "Mối hàng đồng ý, giá có nhích một chút.")),
 dict(k='giay', cap=('CUỐN SỔ MỚI', 'MỖI KHOẢN CHI MỘT TỜ GIẤY'), cols=CC, moc=True, giay=dict(
        tieu_de='CUỐN SỔ MỚI CỦA TIỆM (VÍ DỤ)', so='Mốc 5 triệu: Đại Đoàn Kết 20/1/2026', dau='VÍ DỤ', dieu=[
        ('Tiền bán', 'THEO MÁY TÍNH TIỀN'), ('Tiền nhập hàng', 'KẸP HÓA ĐƠN TỪNG LẦN'), ('Khoản chi từ 5 triệu', 'CHUYỂN KHOẢN'), ('Đối chiếu', 'CUỐI MỖI THÁNG')]),
      say=("Phát làm lại cuốn sổ: tiền nhập hàng lần nào cũng kẹp hóa đơn. "
           "Khoản chi từ năm triệu đồng trở lên thì chuyển khoản, theo hướng dẫn về chi phí được trừ. Cuối tháng đối chiếu một lần.")),
 D3('pk', (NHUNG, 'noi', 'relief'), (DAT, 'noi', 'smile'), 'SÁNG THỨ BẢY · NHÀ SAU TIỆM', ('CUỐN SỔ DÀY HƠN', 'MỖI ĐỒNG CHI CÓ GIẤY ĐI KÈM'),
    ("Sáng thứ Bảy, cuốn sổ bìa xanh dày thêm một xấp hóa đơn. Chị Nhung bảo ghi mệt hơn, nhưng mỗi đồng chi ra đều có giấy đi kèm. "
     "Thuế năm nay bao nhiêu, nhà anh Đạt chờ cơ quan thuế trả lời khoản nào được trừ rồi mới khai.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN NHẬP HÀNG CÓ HÓA ĐƠN?'), cols=CC, moc=True,
      items=[('A. Từ 8 trên 10 đồng trở lên', G_), ('B. Từ nửa đến dưới 8 trên 10', V_), ('C. Dưới một nửa', R_)],
      say=("Phép thử cho tiệm nhà mình. Anh chị cộng tiền nhập hàng ba tháng gần nhất, rồi xem trong đó bao nhiêu có hóa đơn hoặc chứng từ. "
           "A, cứ mười đồng thì từ tám đồng trở lên có giấy tờ. B, từ một nửa đến dưới tám đồng. "
           "C, chưa tới một nửa. Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo tiệm nhà mình.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KỲ KHAI THUẾ'), cols=CC, moc=True,
      items=[('Nghị định hướng dẫn mốc 10 tỷ', V_), ('Hạn khai thuế 2026: 31/1/2027', V_), ('Quy định giữ cách tính 2 năm', V_)],
      say=("Ba điều nên theo dõi. Một, nghị định hướng dẫn mốc mười tỷ đồng. "
           "Hai, hạn khai thuế năm nay, ngày ba mươi mốt tháng một năm sau. "
           "Ba, hộ đã tính theo thu nhập năm nay có được đổi cách ngay năm sau không.")),
 D3('cf', (DAT, 'noi', 'smile'), (PHAT, 'noi', 'smile'), 'KẾT · QUÁN NƯỚC ĐẦU CHỢ', ('"KHÔNG AI HỎI HÓA ĐƠN', 'THÌ MÌNH TỰ HỎI"'),
    ("Sáng Chủ nhật, ở quán nước đầu chợ, một chủ tiệm quen lại nhắc câu cũ: mười hai năm khoán, có ai hỏi hóa đơn đâu. "
     "Anh Đạt cười, bảo giờ không ai hỏi thì tự anh phải hỏi, cho cuốn sổ của tiệm."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('THUẾ, SỔ SÁCH, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Tin thuế, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin thuế, vĩ mô mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Muốn tính thử thuế tiệm nhà mình, nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN NHẬP HÀNG CÓ HÓA ĐƠN?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: tiền nhập hàng của tiệm nhà anh chị, mấy phần có hóa đơn? A, cứ mười đồng thì tám đồng trở lên có hóa đơn. B, từ một nửa đến dưới tám đồng. Hay C, chưa tới một nửa?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Từ 3 Tỷ Lên 10 Tỷ: Tiệm Anh Đạt Nhẹ Thuế Thật Không?'
MT = ("Quốc hội vừa thông qua (20/11/2026): hộ kinh doanh doanh thu trên 1 tỷ đến 10 tỷ đồng/năm được chọn cách tính thuế từ năm 2027, thay cho mốc 3 tỷ. "
      "Anh Đạt, 12 năm sửa xe và bán phụ tùng, tưởng thế là nhẹ thuế – cho tới khi cậu cháu học kế toán cộng sổ của tiệm. "
      "Ba chi tiết, một lần trước (hóa đơn từ máy tính tiền năm 2025) và một phép thử 5 phút. "
      "Đạt, Nhung, Phát là nhân vật hư cấu; số liệu là thật, số của tiệm là ví dụ giả định.\n\n"
      "Nguồn số liệu:\n"
      "• Báo Văn hóa 21/11/2026: Quốc hội thông qua chiều 20/11/2026 luật sửa đổi các luật thuế; hộ doanh thu trên 1 tỷ đến 10 tỷ đồng được chọn tính theo thu nhập hoặc theo tỷ lệ trên doanh thu; áp dụng từ kỳ tính thuế 2027; Chính phủ quy định chi tiết\n"
      "• Diễn đàn Doanh nghiệp 22/11/2026: trước đây 1–3 tỷ được chọn, 3–10 tỷ bắt buộc theo thu nhập; theo NĐ 68/2026 (sửa bởi NĐ 141/2026) hộ tính theo thu nhập phải giữ 2 năm liên tiếp, cần hướng dẫn việc chuyển cách năm 2027\n"
      "• Báo Đầu tư 25/11/2026 (đăng lại trên VCCI): Chủ tịch Hội Tư vấn Thuế VN – chi phí không chứng minh được có thể không được trừ; được chọn phương pháp không đồng nghĩa chắc chắn giảm thuế\n"
      "• Báo Pháp luật VN 21/11/2026: chuyên gia lưu ý tính theo tỷ lệ vẫn phải lưu hóa đơn đầu vào để chứng minh nguồn gốc hàng\n"
      "• Nhân Dân 29/4/2026, Tạp chí Công Thương 1/5/2026: NĐ 141/2026/NĐ-CP – ngưỡng không chịu thuế 1 tỷ đồng/năm, hiệu lực từ 1/1/2026; hộ doanh thu trên 1 tỷ bắt buộc hóa đơn điện tử\n"
      "• Đại Đoàn Kết 20/1/2026: tỷ lệ thuế TNCN bán hàng hóa 0,5% trên phần doanh thu vượt ngưỡng; trên 3 đến 50 tỷ: 17% thu nhập tính thuế; GTGT bán hàng hóa 1% doanh thu; khoản chi từ 5 triệu phải trả không dùng tiền mặt; thuế năm 2026 khai 2 lần, hạn 31/7/2026 và 31/1/2027\n"
      "• Đại Đoàn Kết 24/8/2026: Quốc hội thông qua nghị quyết giảm 30% số thuế TNCN phải nộp từ kinh doanh của cá nhân cư trú doanh thu không quá 10 tỷ đồng/năm, kỳ tính thuế 2026 và 2027; nội dung cụ thể chờ nghị định của Chính phủ\n"
      "• VnEconomy 13/10/2025 (đề án chuyển đổi khi bỏ thuế khoán): hộ vượt 3 tỷ đồng 2 năm liên tiếp xếp vào nhóm tính theo thu nhập 17%; Tạp chí Kinh tế Tài chính (Thuế & Hải quan) 1/12/2026: hộ vượt 3 tỷ trong năm 2026 thì từ năm sau mới chuyển\n"
      "• Znews 1/1/2026: chính thức bỏ thuế khoán từ 1/1/2026\n"
      "• Dân trí 14/11/2025 (Cục Thuế): 3 rủi ro khi không lấy hóa đơn đầu vào; cuối năm 2024 gần 2 triệu hộ nộp thuế khoán, bình quân 672–700 nghìn đồng/tháng\n"
      "• Đầu tư Tài chính (VietnamFinance ghi nhận 1/10/2026, VCCI đăng lại 2/10/2026) và VietnamFinance (VCCI đăng lại 28/9/2026), số Bộ Tài chính: nhóm 3–10 tỷ chiếm 0,73%, khoảng hơn 20.000 hộ; 2.696.863 hộ (99,98%) doanh thu không quá 10 tỷ\n"
      "• Lần trước – Đại Đoàn Kết 25/9/2025 (Cục Thuế): từ 1/6/2025 hộ khoán doanh thu từ 1 tỷ/năm bán cho người tiêu dùng phải dùng hóa đơn điện tử từ máy tính tiền; hộ khoán không bắt buộc lưu hóa đơn mua vào; khảo sát gần 1.400 hộ (Hiệp hội Ngân hàng dẫn lại): 21% tạm ngừng hoạt động. Báo Lào Cai 21/7/2025 (Cục Thuế): đến 15/7/2025 có 252.635 cơ sở đăng ký, gấp 2,4 lần cuối 2024, trong đó 110.295 hộ\n"
      "• Em tự tính – ví dụ giả định tiệm anh Đạt: tiệm chủ yếu bán phụ tùng, em tính cả tiệm theo nhóm bán hàng hóa (phần tiền công dịch vụ nếu tách riêng có thể chịu tỷ lệ cao hơn); năm 2025 tiệm cũng trên 3 tỷ nên năm 2026 tính theo thu nhập 17% (theo quy định hiện hành, trường hợp cụ thể hỏi cơ quan thuế); "
      "doanh thu 300 triệu/tháng = 3,6 tỷ/năm; khoán cũ giả định 2,5 triệu/tháng = 30 triệu/năm; chi thật 3,2 tỷ, lãi thật 400 triệu; thuế thu nhập đã giảm 30% (× 0,7); "
      "đủ chứng từ: 400 triệu × 17% × 0,7 ≈ 48 triệu, cộng GTGT 1% × 3,6 tỷ = 36 triệu (không được giảm), tổng ≈ 84 triệu (gần 3 lần khoán); thiếu chứng từ 800 triệu: 1,2 tỷ × 17% × 0,7 ≈ 143 triệu (khoảng 36% lãi thật), chênh ≈ 95 triệu, gần 3 tháng lãi; "
      "mỗi 100 triệu chi không được trừ: thuế thêm khoảng 12 triệu; năm 2027 nếu chọn theo tỷ lệ và công thức như nhóm dưới 3 tỷ năm 2026: (3,6 − 1) tỷ × 0,5% × 0,7 ≈ 9 triệu (chờ Chính phủ hướng dẫn). Mốc A/B/C là mốc tự đặt để soi. Video không hướng dẫn cách khai thuế cụ thể; trường hợp từng tiệm nên hỏi cơ quan thuế quản lý.\n\n"
      "Tin thuế, vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính thử tiền thuế của tiệm nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-10', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 10/12 đã đủ thì chuyển 11/12 10:00 hoặc kho dự phòng (đề dùng được tới hạn khai thuế 31/1/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['hộ kinh doanh', 'thuế hộ kinh doanh 2026', 'bỏ thuế khoán', 'ngưỡng 10 tỷ', 'ngưỡng doanh thu 1 tỷ', 'hóa đơn đầu vào', 'hóa đơn điện tử', 'cách tính thuế hộ kinh doanh', 'sổ sách hộ kinh doanh', 'chứng khoán Huy Nguyễn'],
    bia_hook=['MỐC CŨ 3 TỶ', 'MỐC MỚI 10 TỶ'], badge='CÁCH TÍNH THUẾ MỚI', bia_anh=HCM,
    bia_hook_b=['NHẸ THUẾ', 'THẬT KHÔNG???'], badge_b='SỔ TIỆM SỬA XE',
    bia_hook_c=['BỎ THUẾ KHOÁN', 'TIỆM NỘP BAO?'], badge_c='HỘ KINH DOANH 2026',
    reel_hook='NGƯỠNG 3 TỶ LÊN 10 TỶ|TIỆM NHÀ MÌNH NHẸ THUẾ THẬT KHÔNG???',
    fb_post=("Quốc hội vừa thông qua: hộ kinh doanh doanh thu trên 1 tỷ đến 10 tỷ đồng/năm được chọn cách tính thuế từ năm 2027 (Báo Văn hóa 21/11/2026).\n"
             "👉 Năm 2026 và 2027, hộ doanh thu không quá 10 tỷ còn được giảm 30% thuế thu nhập (Nghị quyết Quốc hội 24/8/2026, chờ nghị định)\n👉 Được chọn cách tính không đồng nghĩa chắc chắn nộp ít hơn (Chủ tịch Hội Tư vấn Thuế VN)\n"
             "Tiệm nhà anh chị nhẹ thuế thật không?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: TỪ 3 TỶ LÊN 10 TỶ – HỘ KINH DOANH, HÓA ĐƠN ĐẦU VÀO (NV1 5/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
