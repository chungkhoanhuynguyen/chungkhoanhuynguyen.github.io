# -*- coding: utf-8 -*-
# NV1 2/1/2027 – VIDEO DÀI kênh chính "Hủy Bảo Hiểm Nhân Thọ: Đóng 60 Triệu Nhận Lại Bao Nhiêu?" (KEY CH0501HB, lô 20270103_0104, đăng thứ Ba 5/1/2027 12:00)
# LỜI GIẢI (không lộ trước Chương 4): 1) xấp ba biên lai: năm đầu bị trừ 50% phí ban đầu, năm hai 30%, năm ba 20%; 2) giấy nhớ 15/1: không phải hạn chót (luật cho thêm 60 ngày), sang năm thứ tư phí chấm dứt tụt từ 50% xuống 30%; 3) vỉ thuốc: người được bảo hiểm là anh Lộc, đang có bệnh, huỷ xong khó mua lại.
# Nguồn mở 2/1/2027 (KHÔNG nêu tên hãng trên màn/lời/MT):
#  - Báo Lào Cai 23/9/2026 (ví dụ là lời BÀI BÁO, không phải lời Hiệp hội): đóng 15 triệu/năm trong 4 năm (60 triệu) "có thể chỉ nhận lại 25-35 triệu khi huỷ", tiền bảo hiểm đang bảo vệ 500 triệu đến 1 tỷ; giảm số tiền bảo hiểm, tạm ứng thay vì huỷ (Hiệp hội Bảo hiểm VN).
#  - Bảng minh hoạ bán hàng một SP liên kết chung (AIA, tệp 27/4/2018, aia.com.vn): phí 20 triệu/năm, bảo hiểm 1 tỷ, nam 32 tuổi; phí ban đầu 90/80/30/20/1,5%; không có phí huỷ; giá trị tài khoản cuối năm 3 = 12,625 triệu (lãi cam kết), 12,855 (6%), 13,182 (8%); năm 4 = 26,948.
#    Phí rủi ro dự tính (nghìn đồng) tuổi 36: 2.642, 37: 2.721, 38: 2.804, 39: 2.889.
#  - Quy tắc SP liên kết đơn vị (Chubb Life, ban hành 8/4/2026): phí ban đầu năm 1 50%, năm 2 30%, năm 3-5 20%; phí chấm dứt trước hạn 100/100/50/30/20/0% (từ năm 6) của phí cơ bản một năm; phí quản lý 46.000 đ/tháng (2026);
#    3 năm đầu phải đóng đủ, từ năm thứ 4 đóng linh hoạt miễn tài khoản đủ trừ hằng tháng; rút bớt từ năm thứ 4, tối đa 80% giá trị hoàn lại; gia hạn 60 ngày; khôi phục trong 24 tháng nhưng phải còn đạt điều kiện thẩm định; được yêu cầu giảm mệnh giá từ năm 2.
#  - Quy tắc SP bảo vệ (Manulife, Bình An Tâm Trí): không có giá trị hoàn lại trước năm hợp đồng thứ 10; loại có giá trị hoàn lại cho tạm ứng tối đa 80%, có lãi.
#  - Văn bản hợp nhất 31/VBHN-VPQH (3/2026) Luật KDBH 08/2022 + Luật 139/2025 (hiệu lực 1/1/2026): Điều 35 (21 ngày cân nhắc), Điều 37 k2 (gia hạn 60 ngày), k3 (khôi phục trong 2 năm với HĐ dừng do không đóng phí), Điều 26-27.
#  - Thông tư 67/2023/TT-BTC (từ 2/11/2023): trần phí ban đầu SP liên kết đầu tư 50/30/20% (Điều 22 k3a, người chấm mở thuvienphapluat.vn 2/1/2027); ngân hàng không chào bán bảo hiểm liên kết đầu tư 60 ngày trước/sau giải ngân (VnEconomy 14/11/2023, Luật sư VN 13/11/2023).
#    Thông tư 96/2026/TT-BTC (từ 2/7/2026, LuatVietnam bản tiếng Anh): chỉ sửa Điều 22 k1a, k2a, k3c, KHÔNG đổi trần phí ban đầu; đổi phí phải báo bằng văn bản trước ít nhất 3 tháng.
#  - Báo Đầu tư 28/10/2026, Pháp luật VN (Doanh nhân) 29/10/2026 (Hiệp hội Bảo hiểm VN, 9 tháng 2026): 11.252.913 HĐ còn hiệu lực, giảm 2,4%; HĐ mới 1.141.841, tử kỳ 50,3%; kênh ngân hàng gần 45% phí khai thác mới; chi trả quyền lợi 55.733 tỷ, tăng 21,5%.
#  - 24HMoney dẫn Tiền Phong 12/4/2024: cuối 2022 13,92 triệu HĐ, cuối 2023 12,44 triệu, trong năm khoảng 3,39 triệu HĐ hết hiệu lực (gồm đáo hạn).
#  - CafeF 27/12/2026 (bản án phúc thẩm 4/12/2026, TAND tỉnh Vĩnh Long): đòi 863,5 triệu, được trả 196,5 triệu; tổng đã đóng hơn 2,4 tỷ, đã rút hơn 1,6 tỷ.
#  - Nhân Dân 4/8/2026: mua lại sau vài năm có thể phí cao hơn, quyền lợi bị giới hạn hoặc khó tham gia hơn; không phải trường hợp nào cũng nên duy trì.
# EM TỰ TÍNH (python), hợp đồng chị Thu là VÍ DỤ GIẢ ĐỊNH ký 15/1/2024, 20 triệu/năm x 3 = 60 triệu, bảo hiểm anh Lộc 1 tỷ, ký lúc anh 36 tuổi; ghép biểu phí SP 2026 + phí rủi ro của bảng minh hoạ; chưa tính lãi/lỗ quỹ:
#  phí ban đầu 20x(50+30+20)% = 20; phí rủi ro 2,642+2,721+2,804 = 8,167; quản lý 46.000x36 = 1,656; cộng 9,823 (gần 10); tài khoản 60-20-9,823 = 30,177;
#  huỷ trong năm 3: -50%x20 = 10 -> 20,177 (khoảng 20, bằng 34% đã đóng); sang năm 4: -30%x20 = 6 -> 24,177 (thêm 4 triệu). Năm 4 trừ 2,889 + 12 x 48.000 = 3,465 (khoảng 3,5 triệu).
#  Hạn 15/1/2027 + 60 ngày = 16/3/2027. 30/12 thứ Tư, 31/12 thứ Năm, 2/1 thứ Bảy, 3/1 Chủ nhật.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20270103_0104'
KEY = 'CH0501HB'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
DEM = 'File:Ho Chi Minh City skyline at night 12-10-2024 1.jpg'
TD = 'File:Thu Duc skyline at night 07-11-2024.jpg'
XEMAY = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
QUAN = 'File:Saigon Street Corner Dining (at noon).jpg'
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

THU = 'thuong'; LOC = 'toanbop'; HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('BA NĂM, 60 TRIỆU ĐỒNG', 'NAY MUỐN HUỶ'), cols=CC, noti=dict(gio='19:40', ngay='Thứ Tư 30/12', items=[
        ('Nhắc đóng phí', 'Ví dụ minh hoạ', 'Kỳ phí 20.000.000 đồng, đến hạn 15/1/2027', V_),
        ('Tin nhắn', 'Mẹ chồng', 'Mái nhà dột quá con ơi, thợ báo 20 triệu', G_)]),
      say=("Nhà anh chị có hợp đồng bảo hiểm nhân thọ nào đóng được mấy năm, rồi muốn hủy không? "
           "Chị Thu, ba mươi sáu tuổi, kế toán ở Bình Dương cũ, nay thuộc Thành phố Hồ Chí Minh, đã đóng ba năm, tổng cộng sáu mươi triệu.")),
 dict(k='bignum', short=True, anh=TD, cap=('CHỊ THU HỎI TỔNG ĐÀI', 'HUỶ THÌ NHẬN LẠI?'), cols=CR,
      value=20, fmt='{:,.0f}', unit=' TRIỆU ĐỒNG', top='ĐÃ ĐÓNG 60 TRIỆU, HUỶ NHẬN KHOẢNG', sub='Ví dụ: loại gắn đầu tư, đóng 3 năm', col=R_,
      say=("Chị gọi tổng đài hỏi: giờ hủy thì nhận lại bao nhiêu? Đầu dây báo: khoảng hai mươi triệu. "
           "Chị vẫn định ký. Cho tới khi một vật nhỏ trong nhà làm chị buông bút.")),
 D3('pk', (THU, 'dienthoai', 'worried'), (LOC, 'noi', 'worried'), 'TỐI THỨ TƯ 30/12 · NHÀ CHỊ THU', ('"SÁU CHỤC TRIỆU', 'MÀ CÒN HAI CHỤC?"'),
    ("Anh Lộc, chồng chị, ngồi lặng đi: đóng sáu mươi triệu mà về có hai mươi triệu thôi hả em? "
     "Mái nhà mẹ ở quê đang dột, thợ báo đúng hai mươi triệu, phải xong trước Tết.")),
 dict(k='checklist', anh=XEMAY, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Xấp ba tờ biên lai', V_), ('2. Giấy nhớ ghi 15/1', V_), ('3. Vỉ thuốc của anh Lộc', V_)],
      say=("Trong nhà chị Thu, anh chị nhớ giúp em ba chi tiết. Một, xấp ba tờ biên lai. Hai, tờ giấy nhớ màu vàng ghi mười lăm tháng Một. "
           "Ba, vỉ thuốc trong túi áo anh Lộc. Cuối phim có phép thử năm phút cho hợp đồng nhà mình.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Đóng 60 triệu, huỷ nhận lại mấy?', cap=('CÙNG ĐÓNG 60 TRIỆU', 'NHẬN LẠI RẤT KHÁC NHAU'), cols=CC, moc=True, giay=dict(
        tieu_de='ĐÃ ĐÓNG 60 TRIỆU, HUỶ THÌ NHẬN LẠI', so='Báo Lào Cai 23/9/2026 · bảng minh hoạ một sản phẩm, 2018', dau='CÓ NGUỒN', dieu=[
        ('15 triệu x 4 năm', '25 ĐẾN 35 TRIỆU'), ('20 triệu x 3 năm', '12,6 ĐẾN 13,2 TRIỆU')]),
      say=("Hai mươi triệu có phải chuyện lạ không? Báo Lào Cai tháng Chín nêu ví dụ: đóng mười lăm triệu một năm, suốt bốn năm, hủy có thể chỉ nhận hai mươi lăm đến ba mươi lăm triệu. "
           "Em mở bảng minh họa của một sản phẩm cũ hơn: cũng sáu mươi triệu, đóng ba năm, tài khoản chỉ còn chừng mười ba triệu.")),
 dict(k='giay', cap=('CÙNG 60 TRIỆU, KHÁC NHAU', 'TUỲ LOẠI, TUỲ NĂM'), cols=CC, moc=True, giay=dict(
        tieu_de='HUỶ THÌ NHẬN LẠI, GOM VÀO MỘT CHỖ', so='Báo Lào Cai 23/9/2026 · tài liệu sản phẩm công khai · em tính', dau='GOM LẠI', dieu=[
        ('Báo nêu, đóng 4 năm', '25 ĐẾN 35 TRIỆU'), ('Chị Thu, đóng 3 năm', 'KHOẢNG 20 TRIỆU, VÍ DỤ'), ('Một loại bảo vệ', '0 ĐỒNG TRƯỚC NĂM THỨ 10')]),
      say=("Có loại chuyên về bảo vệ còn ghi rõ: trước năm thứ mười, hủy thì không nhận lại đồng nào. "
           "Gom lại nhé: con số phụ thuộc loại hợp đồng và năm đóng. Báo nêu hai mươi lăm đến ba mươi lăm triệu, ví dụ chị Thu ra khoảng hai mươi triệu, có loại bằng không.")),
 dict(k='giay', cap=('GIÁ TRỊ HOÀN LẠI LÀ GÌ?', 'TIỀN CÒN LẠI KHI HUỶ'), cols=CC, moc=True, giay=dict(
        tieu_de='HAI THỨ HAY BỊ HIỂU LẦM LÀ MỘT', so='Em giải thích', dau='DỄ HIỂU', dieu=[
        ('Gửi tiết kiệm', 'GIỮ TIỀN, LẤY LÃI'), ('Bảo hiểm nhân thọ', 'MUA SỰ BẢO VỆ'), ('Giá trị hoàn lại', 'PHẦN CÒN KHI HUỶ')]),
      say=("Số tiền nhận về khi hủy gọi là giá trị hoàn lại. Nó không phải tiền gốc như sổ tiết kiệm. "
           "Bảo hiểm là mua sự bảo vệ: lỡ người trụ cột có chuyện, cả nhà có một khoản lớn. Ba năm qua chị Thu đã dùng sự bảo vệ ấy rồi, chỉ là may mắn không phải cần đến.")),
 dict(k='noti', cap=('TIN 27/12/2026: RA TOÀ', 'ĐÒI 863, NHẬN 196 TRIỆU'), cols=CR, moc=True, noti=dict(gio='15:28', ngay='Chủ nhật 27/12', items=[
        ('Tin tức', 'Tóm tắt theo CafeF · 27/12/2026', 'Khách kiện đòi 863,5 triệu, toà xác định tự nguyện ký, được trả 196,5 triệu', V_),
        ('Tin tức', 'Cùng bài', 'Trước đó khách đã đóng hơn 2,4 tỷ và rút ra hơn 1,6 tỷ', X_)]),
      say=("Chuyện này từng ra tòa. Một khách ở Vĩnh Long nói mình được tư vấn là lãi cao hơn tiết kiệm, rồi kiện đòi lại hơn tám trăm sáu mươi triệu, phần khách tính là chưa rút. "
           "Tòa xác định khách đã tự nguyện ký, nên công ty chỉ phải trả theo giá trị hoàn lại, chừng một trăm chín mươi sáu triệu.")),
 # ---- Chương 2
 D3('cf', (THU, 'noi', 'worried'), (LOC, 'noi', 'smile'), 'CHIỀU THỨ TƯ 30/12 · QUÁN CẠNH NHÀ MÁY', ('VỈ THUỐC ANH LỘC', 'CẤT VỘI VÀO TÚI ÁO'),
    ("Quay lại buổi chiều thứ Tư ấy. Tan ca, hai vợ chồng ghé quán nước cạnh nhà máy. Anh Lộc lấy vỉ thuốc trong túi áo ra, uống một viên, rồi cất vội. "
     "Chị hỏi thuốc gì. Anh cười: để tối anh nói. Rồi tối về, anh quên luôn."), ch='Chương 2 – Hai ngày cuối năm của chị Thu'),
 dict(k='giay', cap=('XẤP BA TỜ BIÊN LAI', 'CHỊ THU KẸP CHUNG MỘT XẤP'), cols=CC, moc=True, giay=dict(
        tieu_de='BIÊN LAI ĐÓNG PHÍ (VÍ DỤ MINH HOẠ)', so='Chị Thu cất trong ngăn bàn', dau='BIÊN LAI', dieu=[
        ('Tháng 1/2024', '20 TRIỆU'), ('Tháng 1/2025', '20 TRIỆU'), ('Tháng 1/2026', '20 TRIỆU')]),
      say=("Ba tờ biên lai kẹp chung, tờ nào cũng hai mươi triệu. Chị cộng đi cộng lại vẫn ra sáu mươi.")),
 D3('pk', (THU, 'noi', 'worried'), (LOC, 'noi', 'worried'), 'KHUYA THỨ TƯ 30/12 · NHÀ CHỊ THU', ('GIẤY NHỚ VÀNG GHI 15/1', 'CHỊ KHOANH HAI VÒNG ĐỎ'),
    ("Trên cửa tủ lạnh, chị dán tờ giấy nhớ vàng ghi mười lăm tháng Một, khoanh hai vòng đỏ. "
           "Chị đang để dành đúng hai mươi triệu. Đóng phí, hay lợp lại mái nhà cho mẹ? Anh Lộc im lặng."), nguoc=True),
 D3('nh', (THU, 'noi', 'worried'), None, 'SÁNG THỨ NĂM 31/12 · QUẦY GIAO DỊCH', ('"EM MUỐN HUỶ', 'HỢP ĐỒNG NÀY"'),
    ("Sáng thứ Năm, chị ra đúng quầy ngày trước đã mua, xin tờ đơn hủy. Người ở quầy lật trang đầu hợp đồng, dừng lại một lúc, rồi hỏi: chị đã đọc kỹ trang này chưa? "
     "Chị hơi lạ: giấy tờ em giữ kỹ lắm mà."), nv=True),
 D3('nh', (THU, 'dienthoai', 'worried'), None, 'SÁNG THỨ NĂM 31/12 · TRƯỚC QUẦY', ('CHỈ CÒN MỘT CHỮ KÝ', 'THÌ CHUÔNG REO'),
    ("Chị cầm bút lên. Đúng lúc ấy điện thoại reo. Anh Lộc gọi, nói nhỏ mấy câu. "
     "Chị nghe xong, gấp tờ đơn lại, xin phép về suy nghĩ thêm."), nguoc=True, nv=True),
 dict(k='giay', cap=('MỚI KÝ HỢP ĐỒNG?', 'CÓ 21 NGÀY ĐỂ ĐỔI Ý'), cols=CC, moc=True, giay=dict(
        tieu_de='LUẬT KINH DOANH BẢO HIỂM, ĐIỀU 35', so='Văn bản hợp nhất 3/2026, đang hiệu lực', dau='LUẬT', dieu=[
        ('Ai được', 'HỢP ĐỒNG TRÊN 1 NĂM'), ('Bao lâu', '21 NGÀY TỪ KHI NHẬN'), ('Nhận lại', 'PHÍ ĐÃ ĐÓNG, TRỪ CHI PHÍ')]),
      say=("Em nhắc anh chị nào mới ký. Luật cho hai mươi mốt ngày, tính từ lúc nhận hợp đồng, để đổi ý. "
           "Trong hạn ấy, công ty trả lại phí đã đóng, chỉ trừ chi phí hợp lý nếu có. Luật sửa đổi áp dụng từ đầu năm hai nghìn không trăm hai mươi sáu vẫn giữ quyền này.")),
 # ---- Chương 3
 dict(k='bars', ch='Chương 3 – Lần trước: năm 2023, hàng triệu hợp đồng dừng', anh=DEM, cap=('LẦN TRƯỚC: NĂM 2023', 'HỢP ĐỒNG BỚT ĐI NHANH'), cols=CR, moc=True,
      top='SỐ HỢP ĐỒNG NHÂN THỌ CÒN HIỆU LỰC, TRIỆU HỢP ĐỒNG · 24HMONEY 12/4/2024, BÁO ĐẦU TƯ 28/10/2026',
      bars=[('Cuối 2022', 13.92, V_, '13,92 triệu'), ('Cuối 2023', 12.44, R_, '12,44 triệu'), ('Cuối 9/2026', 11.25, R_, '11,25 triệu')],
      say=("Chị Thu không phải người đầu tiên muốn dừng. Riêng năm hai nghìn không trăm hai mươi ba, khoảng ba phẩy bốn triệu hợp đồng hết hiệu lực, tính cả hợp đồng đáo hạn. "
           "Tới cuối tháng Chín vừa rồi, cả nước còn hơn mười một triệu hợp đồng.")),
 dict(k='giay', cap=('NÓI CHO CÔNG BẰNG', '9 THÁNG CHI TRẢ 55.733 TỶ'), cols=CC, moc=True, giay=dict(
        tieu_de='BẢO HIỂM NHÂN THỌ, 9 THÁNG NĂM 2026', so='Hiệp hội Bảo hiểm VN, theo Báo Đầu tư 28/10/2026', dau='SỐ THẬT', dieu=[
        ('Chi trả quyền lợi', '55.733 TỶ ĐỒNG'), ('So với cùng kỳ', 'TĂNG 21,5%'), ('Hợp đồng ký mới', 'HƠN 1,1 TRIỆU')]),
      say=("Nhưng nói cho công bằng, chín tháng năm ngoái, các công ty đã chi trả quyền lợi cho khách gần năm mươi sáu nghìn tỷ đồng, và vẫn có hơn một triệu hợp đồng ký mới. "
           "Bỏ hay giữ, phải nhìn đúng nhà mình.")),
 dict(k='checklist', anh=HCM, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: hợp đồng vẫn bớt đi', V_), ('Giống: vẫn có 21 ngày đổi ý', V_), ('Khác: cấm mời kèm lúc vay vốn', G_), ('Khác: thêm luật sửa đổi từ 2026', G_)],
      say=("Hai điểm giống: số hợp đồng vẫn bớt đi, và người mới mua vẫn có hai mươi mốt ngày để đổi ý. Hai điểm khác: từ cuối năm hai nghìn không trăm hai mươi ba, "
           "ngân hàng không được mời mua bảo hiểm gắn đầu tư trong sáu mươi ngày trước và sau khi giải ngân khoản vay. "
           "Và từ đầu năm hai nghìn không trăm hai mươi sáu đã có luật sửa đổi.")),
 D3('cf', (LOC, 'noi', 'worried'), (THU, 'noi', 'worried'), 'SÁNG THỨ BẢY 2/1/2027 · QUÁN QUEN', ('BA CÂU HỎI', 'TRÊN TỜ ĐƠN CHƯA KÝ'),
    ("Sáng thứ Bảy, hai vợ chồng ngồi lại quán quen, lật mặt sau tờ đơn chưa ký, ghi ba câu hỏi. "
     "Ba tờ biên lai thì liên quan gì? Ngày mười lăm tháng Một thì liên quan gì? Vỉ thuốc thì liên quan gì?"), nguoc=True),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Huy Nguyễn ghép ba chi tiết', cap=('SÁNG THỨ BẢY 2/1', 'CHỊ THU GỌI VIDEO'), cols=CC, moc=True, call=dict(ten='Chị Thu', phu='Gọi video', mau=G_, loi=[
        'Em xem giúp chị hợp đồng này', '40 triệu của chị đi đâu?', 'Giờ huỷ hay giữ hả em?']),
      say=("Rồi chị gọi video cho em, giơ hợp đồng lên trước máy. Chị hỏi: bốn mươi triệu đi đâu, và giờ nên hủy hay giữ?")),
 D3('vp', HUY, None, 'GỌI VIDEO · CHI TIẾT 1 · BA TỜ BIÊN LAI', ('CHI TIẾT 1: NĂM ĐẦU', 'BỊ TRỪ TRƯỚC 50%'),
    ("Chi tiết một, ba tờ biên lai. Cùng hai mươi triệu, nhưng ba tờ không giống nhau. Loại gắn đầu tư, tức là có phần phí đem góp vào quỹ, có phí ban đầu, trừ ngay trước khi tiền vào tài khoản. "
     "Năm đầu trừ tới năm mươi phần trăm, rồi ba mươi, rồi hai mươi. Cộng ba năm, mất hai mươi triệu. Đó là mức cao nhất thông tư cho phép, với loại gắn đầu tư. Có nơi thu thấp hơn.")),
 dict(k='giay', cap=('60 TRIỆU ĐI ĐÂU?', 'CÒN KHOẢNG 20 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='VÍ DỤ NHÀ CHỊ THU, HUỶ TRONG NĂM THỨ BA', so='EM TÍNH, GHÉP 2 BIỂU PHÍ, CHƯA TÍNH LÃI LỖ QUỸ', dau='GIẢ ĐỊNH', dieu=[
        ('Phí ban đầu 3 năm', '20 TRIỆU'), ('Mua bảo vệ, quản lý', 'GẦN 10 TRIỆU'), ('Phí chấm dứt sớm', '10 TRIỆU'), ('Nhận về', 'KHOẢNG 20 TRIỆU')]),
      say=("Gần mười triệu nữa là tiền mua sự bảo vệ một tỷ đồng suốt ba năm, cùng phí quản lý. Mười triệu cuối là phí chấm dứt sớm, chỉ bị trừ khi hủy. "
           "Em giả sử hợp đồng của chị như vậy, ghép từ biểu phí của hai sản phẩm công khai, chưa tính quỹ lãi hay lỗ. Còn lại khoảng hai mươi triệu.")),
 D3('vp', HUY, None, 'GỌI VIDEO · CHI TIẾT 2 · NGÀY 15/1', ('CHI TIẾT 2: 15/1 CHƯA PHẢI', 'HẠN CHÓT, CÒN 60 NGÀY'),
    ("Chi tiết hai, ngày mười lăm tháng Một. Đó chưa phải hạn chót. Luật cho thêm sáu mươi ngày để đóng phí. Theo quy tắc sản phẩm em đang xem, trong lúc gia hạn hợp đồng vẫn có hiệu lực. "
     "Hơn nữa, qua ngày đó, hợp đồng của chị bước sang năm thứ tư, và theo biểu phí em đang dùng, phí chấm dứt sớm giảm từ năm mươi xuống ba mươi phần trăm phí một năm."), nguoc=True),
 dict(k='bars', anh=TD, cap=('VÍ DỤ CHỊ THU: SAU 15/1', 'PHÍ CHẤM DỨT BỚT 4 TRIỆU'), cols=CC, moc=True,
      top='PHÍ CHẤM DỨT: NĂM THỨ BA 50%, NĂM THỨ TƯ 30% PHÍ MỘT NĂM · EM TÍNH, GHÉP 2 BIỂU PHÍ, CHƯA TÍNH LÃI LỖ QUỸ',
      bars=[('Huỷ trước 15/1', 20, R_, 'khoảng 20 triệu'), ('Huỷ sau 15/1', 24, G_, 'khoảng 24 triệu')],
      say=("Trước ngày ấy phí chấm dứt là mười triệu, sau ngày ấy còn sáu triệu, chênh bốn triệu, nếu quỹ không lên xuống. "
           "Đó là biểu phí em đang dùng. Sản phẩm khác có phí chấm dứt khác, có loại không thu, anh chị hỏi đúng ngày của mình.")),
 D3('vp', HUY, None, 'GỌI VIDEO · CHI TIẾT 3 · VỈ THUỐC', ('CHI TIẾT 3: NGƯỜI ĐƯỢC BẢO VỆ', 'LÀ ANH LỘC, 1 TỶ ĐỒNG'),
    ("Chi tiết ba, vỉ thuốc. Chị đứng tên mua, nhưng trang đầu ghi người được bảo hiểm là anh Lộc, một tỷ đồng. "
     "Anh vừa khám ra huyết áp cao, giấu vợ vì sợ vợ lo. Hợp đồng này ký lúc anh còn khỏe.")),
 dict(k='giay', cap=('ĐANG CÓ BỆNH MÀ HUỶ', 'MUA LẠI CÓ THỂ KHÓ'), cols=CR, moc=True, giay=dict(
        tieu_de='HUỶ RỒI MUA LẠI: ĐIỀU GÌ CÓ THỂ XẢY RA?', so='Nhân Dân 4/8/2026 · Báo Lào Cai 23/9/2026', dau='CÂN NHẮC', dieu=[
        ('Mức phí', 'CÓ THỂ CAO HƠN'), ('Quyền lợi', 'CÓ THỂ BỊ GIỚI HẠN'), ('Trường hợp xấu', 'KHÔNG ĐƯỢC NHẬN')]),
      say=("Hủy xong mà muốn mua lại, anh phải khai bệnh thật. Khi đó phí có thể cao hơn, quyền lợi bị bớt, hoặc không được nhận. "
           "Một tỷ đồng ấy chỉ trả khi có chuyện theo hợp đồng, còn hai mươi triệu là tiền cầm ngay. Hai thứ khác nhau, nhà mình phải tự cân.")),
 D3('vp', (HUY[0], 'noi', 'smile'), None, 'GỌI VIDEO · TRẢ LỜI CHỊ THU', ('EM KHÔNG QUYẾT THAY', 'CHỊ HỎI THÊM 2 ĐIỀU'),
    ("Hủy hay giữ, em không quyết thay. Nếu nhà không còn ai cần khoản bảo vệ ấy, hoặc đã có lớp khác, hoặc phí quá sức, thì dừng là hợp lý. "
     "Còn nếu chỉ kẹt tiền trước mắt, chị hỏi thêm một câu: ngoài hủy, hợp đồng này còn đường nào?"), nguoc=True),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ngoài huỷ còn đường nào?', anh=XEMAY, cap=('3 CON ĐƯỜNG', 'NGOÀI CHUYỆN HUỶ'), cols=CC, moc=True,
      cards=[('HẠ MỨC BẢO HIỂM', 'Phí nhẹ bớt', 'Tiền bảo vệ cũng giảm'), ('NGƯNG ĐÓNG TẠM', 'Tuỳ loại, từ năm thứ 4', 'Tài khoản vẫn bị trừ'), ('LẤY BỚT TIỀN RA', 'Có nơi tối đa 80%', 'Hoặc tạm ứng, có tính lãi')],
      say=("Một, hạ mức bảo hiểm, phí nhẹ đi, tiền bảo vệ cũng ít đi. Hai, tạm ngưng đóng. Có loại từ năm thứ tư cho đóng linh hoạt, miễn là tài khoản còn tiền để trừ hằng tháng. "
           "Ba, lấy bớt tiền ra: có loại cho rút, có loại cho tạm ứng tới tám mươi phần trăm giá trị hoàn lại, nhưng tạm ứng thì tính lãi như đi vay.")),
 dict(k='giay', cap=('LỠ ĐỂ HỢP ĐỒNG DỪNG?', 'CÒN 2 NĂM ĐỂ KHÔI PHỤC'), cols=CC, moc=True, giay=dict(
        tieu_de='KHÔI PHỤC HIỆU LỰC, ĐIỀU 37', so='Luật Kinh doanh bảo hiểm, đang hiệu lực · quy tắc một sản phẩm 2026', dau='LUẬT', dieu=[
        ('Áp dụng khi', 'DỪNG VÌ KHÔNG ĐÓNG PHÍ'), ('Thời hạn', '2 NĂM, HAI BÊN ĐỒNG Ý'), ('Phải đóng', 'PHÍ CÒN THIẾU'), ('Sức khoẻ', 'CÓ NƠI XÉT LẠI')]),
      say=("Lỡ quên đóng khiến hợp đồng dừng, luật cho hai bên thỏa thuận khôi phục trong hai năm, chị đóng bù phần thiếu. "
           "Nhưng công ty có thể xét lại sức khỏe. Còn ký đơn hủy và nhận tiền rồi, thì đừng trông vào cửa này.")),
 dict(k='chat', cap=('HỎI CÔNG TY BẢO HIỂM', 'XIN TRẢ LỜI BẰNG CHỮ'), cols=CC, moc=True, chat=dict(ten='Chăm sóc khách hàng', tv='Ví dụ minh hoạ', gio='14:15', mau=X_, msgs=[
        ('Chị Thu', 'Sang năm thứ tư, chị ngưng đóng phí năm nay được không?'), ('Nhân viên', 'Được, khi tài khoản còn đủ tiền trừ hằng tháng'), ('Chị Thu', 'Gửi giúp chị bảng tính qua thư nhé')]),
      say=("Chị Thu nhắn hỏi công ty. Hợp đồng của chị đúng là loại cho ngưng đóng từ năm thứ tư. "
           "Không hủy thì chưa mất phí chấm dứt, nên tài khoản còn khoảng ba mươi triệu, năm thứ tư bị trừ chừng ba triệu rưỡi. Chị xin trả lời bằng thư.")),
 D3('cf', (THU, 'noi', 'relief'), (LOC, 'noi', 'smile'), 'CHIỀU THỨ BẢY 2/1 · QUÁN QUEN', ('20 TRIỆU ĐỂ DÀNH ĐÓNG PHÍ', 'THÀNH MÁI NHÀ CHO MẸ'),
    ("Vậy là hai mươi triệu để dành đóng phí năm nay, nhà chị tính đem lợp mái cho mẹ. Hợp đồng vẫn chạy. "
           "Cái giá là tài khoản mòn dần, ngưng lâu quá thì hết tiền trừ, và mất luôn sự bảo vệ. Đó là cách nhà chị Thu. Nhà khác tính xong thấy nên hủy thì cũng đúng.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'NHẬN LẠI SO VỚI ĐÃ ĐÓNG'), cols=CC, moc=True,
      items=[('A. Từ 80% trở lên', G_), ('B. Từ 50% đến dưới 80%', V_), ('C. Dưới 50%', R_), ('Loại chỉ bảo vệ: bỏ qua', X_)],
      say=("Phép thử cho nhà mình: gọi công ty hỏi giá trị hoàn lại tới ngày gọi, rồi chia cho tổng tiền đã đóng. "
           "A, từ tám mươi phần trăm trở lên, chuyện tiền đã nhẹ, chỉ còn hỏi nhà mình có cần bảo vệ nữa không. B, từ năm mươi đến dưới tám mươi, hỏi xem ngày nào phí chấm dứt giảm nấc. "
           "C, dưới năm mươi, như chị Thu, hỏi thêm ba con đường kia để so, rồi mới quyết. Riêng loại chỉ lo bảo vệ thường không có tiền hoàn lại, nên bỏ qua phép thử này, chỉ hỏi nhà mình còn cần không.")),
 dict(k='checklist', anh=QUAN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRONG HỢP ĐỒNG NHÀ MÌNH'), cols=CC, moc=True,
      items=[('Tên người được bảo hiểm', V_), ('Ngày sang năm hợp đồng mới', V_), ('Thư báo đổi phí, trước 3 tháng', V_)],
      say=("Ba điều nên theo dõi. Một, tên người được bảo hiểm ở trang đầu. Hai, ngày hợp đồng sang năm mới, vì các bậc phí đổi theo ngày ấy. "
           "Ba, thư báo đổi phí: với loại gắn đầu tư, công ty phải báo bằng văn bản trước ít nhất ba tháng.")),
 D3('pk', (THU, 'noi', 'relief'), (LOC, 'noi', 'smile'), 'KẾT · TỐI CHỦ NHẬT 3/1 · NHÀ CHỊ THU', ('VỈ THUỐC ĐẶT TRÊN BÀN', 'KHÔNG GIẤU NỮA'),
    ("Tối Chủ nhật, vỉ thuốc nằm trên bàn ăn, cạnh ly nước. Chị Thu gỡ tờ giấy nhớ vàng, viết lại: mai đưa anh đi khám. Tờ đơn hủy chị chưa ký, cũng chưa vứt, kẹp chung với hợp đồng, tháng Một năm sau tính lại. "
     "Anh Lộc cười: lần này hai vợ chồng tính cùng nhau."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'HỢP ĐỒNG NHÀ ANH CHỊ'), cols=CC,
      say=("Đem giá trị hoàn lại chia cho số đã đóng, hợp đồng nhà anh chị rơi vào A, từ tám mươi phần trăm trở lên, B, từ năm mươi đến dưới tám mươi, hay C, dưới năm mươi? "
           "Và trang đầu hợp đồng ấy đang ghi tên ai?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Hủy Bảo Hiểm Nhân Thọ: Đóng 60 Triệu Nhận Lại Bao Nhiêu?'
MT = ("Đóng bảo hiểm nhân thọ mấy năm rồi muốn hủy giữa chừng thì nhận lại bao nhiêu, và ngoài hủy còn đường nào khác? "
      "Chị Thu, 36 tuổi, kế toán ở Bình Dương cũ (nay thuộc TP.HCM), cùng chồng là anh Lộc tính lại hợp đồng đã đóng 60 triệu đồng qua ba chi tiết trong nhà. Có lần trước (năm 2023) và một phép thử 5 phút. "
      "Bảo hiểm là mua sự bảo vệ, không phải gửi tiết kiệm; video không khuyên hủy hay giữ. Hợp đồng của chị Thu là ví dụ để minh họa cách tính, mỗi hợp đồng có biểu phí riêng, anh chị xem đúng hợp đồng của mình.\n\n"
      "Nguồn số liệu:\n"
      "• Báo Lào Cai 23/9/2026: ví dụ của bài báo, đóng 15 triệu đồng/năm trong 4 năm, hủy có thể nhận 25–35 triệu; giải pháp thay vì hủy theo Hiệp hội Bảo hiểm Việt Nam\n"
      "• Nhân Dân 4/8/2026: những điều cần cân nhắc khi chấm dứt hợp đồng trước hạn\n"
      "• Bảng minh họa và quy tắc sản phẩm công khai của ba công ty bảo hiểm (bản 2018, bản 4/2026 và một sản phẩm bảo vệ): biểu phí, giá trị tài khoản, điều kiện rút, tạm ứng, khôi phục\n"
      "• Luật Kinh doanh bảo hiểm, văn bản hợp nhất 31/VBHN-VPQH (3/2026, gồm Luật sửa đổi 139/2025/QH15 hiệu lực 1/1/2026): Điều 35, Điều 37\n"
      "• Thông tư 67/2023/TT-BTC (VnEconomy 14/11/2023, Luật sư Việt Nam 13/11/2023); Thông tư 96/2026/TT-BTC hiệu lực 2/7/2026 (LuatVietnam)\n"
      "• Báo Đầu tư 28/10/2026, Pháp luật Việt Nam 29/10/2026 (số liệu Hiệp hội Bảo hiểm Việt Nam, 9 tháng 2026): số hợp đồng, chi trả quyền lợi và hợp đồng ký mới\n"
      "• Lần trước – 24HMoney dẫn Tiền Phong 12/4/2024: số hợp đồng còn hiệu lực cuối 2022, cuối 2023; hợp đồng hết hiệu lực trong năm gồm cả đáo hạn\n"
      "• CafeF 27/12/2026: bản án phúc thẩm ngày 4/12/2026 ở Vĩnh Long\n"
      "• Em tự tính: lấy tổng phí đã đóng trừ lần lượt từng khoản trong biểu phí công khai, chưa gồm lãi lỗ của quỹ, chưa gồm phí tăng thêm vì sức khỏe hay nghề nghiệp; số trên màn đã làm tròn. Mốc A/B/C là mốc tự soi.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-05', gio_goi_y='12:00', gio='12:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Đề không gắn tin nóng, dùng được trong quý I/2027 (kiểm lại nếu có văn bản mới sửa Thông tư 67/2023)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['hủy bảo hiểm nhân thọ', 'giá trị hoàn lại', 'hủy hợp đồng bảo hiểm', 'bảo hiểm nhân thọ', 'bảo hiểm nhân thọ 2027', '21 ngày cân nhắc', 'đáo hạn bảo hiểm nhân thọ', 'khôi phục hợp đồng bảo hiểm', 'tài chính gia đình', 'chứng khoán Huy Nguyễn'],
    bia_hook=['ĐÓNG 60 TRIỆU', 'VỀ MẤY TRIỆU?'], badge='HUỶ GIỮA CHỪNG', bia_anh=HCM,
    bia_hook_b=['ĐÓNG MẤY NĂM', 'HUỶ HAY GIỮ?'], badge_b='BẢO HIỂM NHÂN THỌ',
    bia_hook_c=['KÝ ĐƠN HUỶ?', 'XEM 3 CHỖ NÀY'], badge_c='BẢO HIỂM NHÂN THỌ',
    reel_hook='HUỶ BẢO HIỂM NHÂN THỌ GIỮA CHỪNG|NHẬN LẠI BAO NHIÊU???',
    fb_post=("Đóng bảo hiểm nhân thọ 15 triệu một năm, bốn năm là 60 triệu, hủy giữa chừng có thể chỉ nhận lại 25–35 triệu (ví dụ của Báo Lào Cai 23/9/2026, mỗi hợp đồng một khác).\n"
             "👉 Số tiền còn lại đi đâu?\n👉 Kẹt tiền trước Tết, ngoài hủy còn đường nào khác?\n"
             "Ba chi tiết trong nhà chị Thu và một phép thử 5 phút cho hợp đồng nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: HUỶ BẢO HIỂM NHÂN THỌ, ĐÓNG 60 TRIỆU NHẬN LẠI BAO NHIÊU – NHÀ CHỊ THU (NV1 2/1/2027). %d cảnh 3D.\n" % n3 +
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
