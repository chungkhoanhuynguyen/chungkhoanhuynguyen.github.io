# -*- coding: utf-8 -*-
# NV1 1/12/2026 00:36 – VIDEO DÀI kênh chính "70% ở nhà đất, 8% ở cổ phiếu: vì sao cần tiền lại kẹt?" (giàu nhà đất, thiếu tiền mặt)
# Lý do chọn: giao ban 30/11 top 1 toàn công ty "87% tài sản người Việt – nằm ở nhà đất" @9 +1.200 (công thức (a): % lớn tài sản cả nước + chọn 2 đường);
#   xu_huong tuần 30/11: "Tiền mặt bất ngờ lên ngôi: vàng lao dốc, BĐS đóng băng" ~206 nghìn; "Cơn ác mộng người ôm BĐS bằng tiền vay" ~98 nghìn.
#   Đề không phụ thuộc ngày (dùng được cho kho dự phòng). Không trùng 7 ngày: CH0312NB (Nhật – vay mua nhà), CH0112NH (nhà lãi 0%) là góc VAY; video này góc THANH KHOẢN.
# Nguồn (agent mở từng trang 1/12/2026):
#  - Tạp chí Kinh tế – Tài chính 19/7/2026 (VinaCapital dẫn Techcom Capital 8/2025 + Capgemini): khoảng 70% tài sản người Việt ở BĐS, khoảng 20% tiền mặt/tiền gửi, khoảng 8% cổ phiếu, khoảng 1% trái phiếu.
#  - VnEconomy 13/7/2026, 24HMoney 9/10/2026, Doanh nhân Pháp luật 11/7/2026 (khảo sát CTCK Thiên Việt – TVS 2026, 1.000 người có từ 500 triệu tiết kiệm, 5 thành phố, 29/5–16/6/2026):
#    tiết kiệm 37% + BĐS 36% + vàng 14% = 87%; nhóm thu nhập cao nhất BĐS 44%; 85% tin xoay được tiền khi khẩn cấp, chỉ 52% rút được trên 40% tài sản trong 30 ngày;
#    86% đồng ý không dồn một kênh nhưng 76% vẫn ưu tiên BĐS hoặc vàng; OneHousing: hấp thụ sơ cấp nửa đầu 2026 50–60%, cùng kỳ 2025 trên 80%.
#    LƯU Ý: số 87% của TVS là CỘNG 3 KÊNH, không phải 87% nhà đất – lời đọc nói rõ.
#  - VietnamPlus 16/10/2026 (NHNN): tiền gửi dân cư cuối 8/2026 hơn 11,43 triệu tỷ đồng.
#  - Thời báo Tài chính VN 5/11/2026 (VSDC): 14.384.902 tài khoản chứng khoán đến 31/10/2026.
#  - Tuổi Trẻ 10/12/2025 (FKI Hàn Quốc, số 2024): tài sản phi tài chính (chủ yếu BĐS) trong tài sản hộ gia đình: Hàn Quốc 64,5%, Nhật 36,4%, Mỹ 32%.
#  - Fed Z.1 11/9/2026 (quý 2/2026): hộ gia đình Mỹ BĐS 49,8 nghìn tỷ USD, cổ phiếu 74,0 nghìn tỷ USD, tổng tài sản 217,8 nghìn tỷ USD.
#  - Tiền Phong 24/1/2013 (Bộ trưởng Xây dựng giải trình): tồn kho BĐS khoảng 111.963 tỷ (báo cáo chưa đầy đủ 50 tỉnh), có dự án giảm giá tới 50%.
#  - VietNamNet 6/4/2013 + Báo Đầu tư 16/7/2013: gói 30.000 tỷ hỗ trợ nhà ở, lãi 6%/năm; "có những tháng không có nổi một hợp đồng".
# Số tự tính: Mỹ BĐS 49,8 ÷ 217,8 = 22,9% (khoảng 23%), cổ phiếu 74,0 ÷ 217,8 = 34%;
#   ví dụ GIẢ ĐỊNH nhà Cường: nhà phố 4,5 tỷ + đất quê 800 triệu + tài khoản 60 triệu = 5,36 tỷ; 60 triệu ÷ 5,36 tỷ = 1,1% (khoảng 1 đồng trên 100 đồng);
#   sổ tiết kiệm của vợ 150 triệu + 60 triệu = 210 triệu, đủ 200 triệu viện phí.
# Cường, vợ Cường, Hùng, chú Ba là nhân vật hư cấu. Không khuyên bán nhà, không hô mua bán, không dự đoán giá.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261201_0100'
KEY = 'CH0312TS'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('NHÀ MẤY TỶ', 'THIẾU 200 TRIỆU???'), cols=CR, noti=dict(gio='22:05', ngay='Thứ Năm', items=[
        ('Zalo', 'Em gái', 'Bố phải mổ, cần khoảng 200 triệu trong 10 ngày', R_),
        ('Tin tức', 'Tóm tắt theo Tạp chí Kinh tế – Tài chính', 'Khoảng 70% tài sản người Việt nằm ở bất động sản', V_)]),
      say=("Mười giờ tối, anh Cường nhận tin nhắn của em gái: bố phải mổ, viện cần khoảng hai trăm triệu trước ngày mổ, còn khoảng mười ngày nữa. "
           "Cường có một căn nhà phố và một mảnh đất ở quê, cộng lại hơn năm tỷ. Vậy mà sáng hôm sau, anh vẫn phải đi hỏi vay.")),
 dict(k='bignum', short=True, anh=HCM, cap=('10 ĐỒNG TÀI SẢN', '7 ĐỒNG LÀ NHÀ ĐẤT'), cols=CR,
      value=70, fmt='{:,.0f}', unit='%', top='TÀI SẢN NGƯỜI VIỆT NẰM Ở BẤT ĐỘNG SẢN · VINACAPITAL DẪN TECHCOM CAPITAL, TC KINH TẾ – TÀI CHÍNH 19/7/2026',
      sub='Tiền mặt, tiền gửi khoảng 20% · cổ phiếu khoảng 8%', col=R_,
      say=("Chuyện của Cường không hiếm. Cứ mười đồng tài sản của người Việt thì khoảng bảy đồng nằm ở nhà đất, theo số VinaCapital dẫn lại. "
           "Tiền mặt và tiền gửi chỉ khoảng hai đồng. "
           "Giàu nhà đất, mà lúc cần lại thiếu tiền. Vì sao? Cuối phim em gửi anh chị một phép thử bảy ngày, làm ngay được tối nay.")),
 D3('pk', ('cuong', 'dienthoai', 'worried'), None, 'TỐI THỨ NĂM · NHÀ CƯỜNG', ('"NHÀ MÌNH MẤY TỶ', 'MÀ KHÔNG CÓ 200 TRIỆU?"'),
    ("Em, Huy Nguyễn, kể chuyện anh Cường. Nhân vật hư cấu, số liệu thật. Cường bốn mươi lăm tuổi, làm thợ điện nước, vợ anh bán hàng ở chợ. "
     "Đêm ấy anh ngồi một mình ở phòng khách, mở ứng dụng ngân hàng xem trong tài khoản còn bao nhiêu.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. "Nhà mình mấy tỷ cơ mà"', V_), ('2. Tờ rao bán đất đầu ngõ', V_), ('3. Cuốn sổ trong tủ của vợ', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, câu Cường tự nói với mình: nhà mình mấy tỷ cơ mà. "
           "Hai, tờ rao bán mảnh đất quê dán ở đầu ngõ. Ba, cuốn sổ vợ anh cất trong tủ.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Hơn 5 tỷ trên giấy, 60 triệu trong tài khoản', short=True, cap=('TÀI SẢN 5,36 TỶ', 'TRONG TÀI KHOẢN 60 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='SỔ TÀI SẢN NHÀ CƯỜNG (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · giá nhà đất là giá ước', dau='VÍ DỤ', dieu=[
        ('Nhà phố đang ở', 'KHOẢNG 4,5 TỶ'), ('Đất ở quê', 'KHOẢNG 800 TRIỆU'), ('Trong tài khoản', '60 TRIỆU'), ('Cần cho bố', '200 TRIỆU')]),
      say=("Cường lấy giấy ghi lại tài sản. Em giả định: căn nhà đang ở khoảng bốn tỷ rưỡi, mảnh đất quê khoảng tám trăm triệu, trong tài khoản còn sáu mươi triệu. "
           "Cộng lại hơn năm tỷ. Cường nhìn tờ giấy rất lâu.")),
 D3('cf', ('cuong', 'noi', 'worried'), ('hung', 'noi', 'grin'), 'SÁNG THỨ SÁU · QUÁN NƯỚC', ('"NHÀ ÔNG MẤY TỶ', 'CẦM SỔ ĐỎ LÀ XONG"'),
    ("Sáng hôm sau, Cường ra quán nước gặp Hùng, hàng xóm cũ. Hùng bảo: nhà ông mấy tỷ, cầm sổ đỏ ra ngân hàng vay là xong. "
     "Cường đi hỏi thử. Ngân hàng hẹn phải thẩm định nhà, xem giấy tờ thu nhập, chưa chắc kịp trước ngày mổ.")),
 dict(k='cards', anh=HN, cap=('87% Ở 3 KÊNH', 'TIẾT KIỆM, NHÀ ĐẤT, VÀNG'), cols=CC, moc=True,
      cards=[('37%', 'Tiền gửi tiết kiệm', 'Khảo sát TVS 2026'), ('36%', 'Bất động sản', 'Nhóm thu nhập cao: 44%'), ('14%', 'Vàng', 'Ba kênh cộng lại: 87%')],
      say=("Có một khảo sát khác, năm nay, của Công ty Chứng khoán Thiên Việt. Khảo sát này chỉ hỏi một nghìn người có từ năm trăm triệu tiền tiết kiệm trở lên, ở năm thành phố lớn. "
           "Ba kênh tiết kiệm, nhà đất và vàng cộng lại chiếm tám mươi bảy phần trăm tài sản của họ. "
           "Thu nhập càng cao thì càng nặng nhà đất: nhóm thu nhập cao nhất để khoảng bốn mươi bốn phần trăm vào bất động sản.")),
 dict(k='bignum', short=True, anh=HCM, cap=('85% TIN XOAY ĐƯỢC TIỀN', 'CHỈ 52% RÚT ĐƯỢC'), cols=CR,
      value=52, fmt='{:,.0f}', unit='%', top='RÚT ĐƯỢC TRÊN 40% TÀI SẢN TRONG 30 NGÀY · KHẢO SÁT TVS 2026, DOANH NHÂN PHÁP LUẬT 11/7/2026',
      sub='Trong khi 85% tin rằng xoay được tiền mặt khi khẩn cấp', col=R_,
      say=("Và đây là cú lật. Trong khảo sát ấy, tám mươi lăm phần trăm tin rằng mình xoay được tiền khi khẩn cấp. "
           "Nhưng chỉ năm mươi hai phần trăm thật sự rút được hơn bốn mươi phần trăm tài sản trong ba mươi ngày. "
           "Nghĩa là gần một nửa số người được hỏi không rút nổi bốn mươi phần trăm tài sản trong một tháng.")),
 D3('pk', ('cuong', 'dienthoai', 'worried'), None, 'TỐI THỨ SÁU · NHÀ CƯỜNG', ('"DÁN TỜ RAO BÁN ĐẤT', 'BÁN RẺ CHÚT CHO NHANH"'),
    ("Tối ấy Cường gọi cho người quen ở quê, nhờ dán tờ rao bán mảnh đất ở đầu ngõ. "
     "Anh tính, bán rẻ đi một chút chắc sẽ có người hỏi ngay."), nguoc=True),
 # ---- Chương 2
 dict(k='noti', ch='Chương 2 – Tờ rao bán đầu ngõ', cap=('CĂN MỚI BÁN ĐƯỢC 50–60%', 'NĂM TRƯỚC HƠN 80%'), cols=CR, moc=True, noti=dict(gio='08:10', ngay='Thứ Năm tuần sau', items=[
        ('Tin tức', 'Tóm tắt theo Doanh nhân Pháp luật · 11/7/2026', 'OneHousing: nửa đầu 2026 căn hộ mới bán được 50–60%, cùng kỳ trên 80%', V_),
        ('Zalo', 'Em gái', 'Viện giục rồi anh ơi, còn 3 ngày', R_)]),
      say=("Một tuần trôi qua, chưa ai gọi. Ngay cả căn hộ mới ở thành phố cũng khó bán hơn. Theo OneHousing, nửa đầu năm nay căn hộ mới mở bán chỉ bán được năm mươi đến sáu mươi phần trăm, "
           "cùng kỳ năm trước là hơn tám mươi phần trăm. Em gái Cường nhắn: viện giục rồi anh ơi, còn ba ngày nữa là mổ.")),
 dict(k='chat', cap=('"BÁN VỘI LÀ BỊ ÉP GIÁ', 'ÔNG THIỆT TRĂM TRIỆU ĐẤY"'), cols=CC, moc=True, chat=dict(ten='Hùng', tv='Đang hoạt động', gio='08:20', mau=V_, msgs=[
        ('Hùng', 'Bán vội là bị ép giá đấy'), ('Hùng', 'Ông thiệt cả trăm triệu chứ chẳng chơi'), ('me', 'Bố tôi mổ không chờ được')]),
      say=("Hùng nhắn: bán vội là bị ép giá, ông thiệt cả trăm triệu chứ chẳng chơi. Cường trả lời rằng bố anh không chờ được.")),
 dict(k='bignum', anh=HN, cap=('TIỀN GỬI DÂN CƯ', 'HƠN 11,4 TRIỆU TỶ'), cols=CC,
      value=11.43, fmt='{:,.2f}', unit=' TRIỆU TỶ', top='TIỀN GỬI CỦA DÂN CƯ Ở NGÂN HÀNG CUỐI THÁNG 8/2026 · NHNN, VIETNAMPLUS 16/10/2026',
      sub='Con số của cả nước, không nói nhà nào có, nhà nào không', col=G_,
      say=("Thật ra người Việt không thiếu tiền gửi. Theo Ngân hàng Nhà nước, cuối tháng tám năm nay, tiền gửi của dân cư ở ngân hàng hơn mười một phẩy bốn triệu tỷ đồng. "
           "Nhưng tiền của cả nước nằm ở nhà người khác, không giúp được nhà Cường lúc này.")),
 D3('cf', ('cuong', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'QUÁN NƯỚC · MỘT TUẦN SAU', ('CƯỜNG LẮC ĐẦU', '"CÁI ĐÓ KHÔNG ĐỤNG ĐƯỢC"'),
    ("Hùng hỏi: thế cuốn sổ của vợ ông đâu? Cường lắc đầu. Sổ ấy vợ anh chắt chiu để dành cho con vào đại học, anh ngại, không muốn đụng tới."), nguoc=True),
 # ---- Chương 3
 dict(k='bars', ch='Chương 3 – Nước khác giữ tài sản thế nào', anh=HCM, cap=('HÀN QUỐC GẦN 65%', 'MỸ KHOẢNG 32%'), cols=CC, moc=True,
      top='TÀI SẢN PHI TÀI CHÍNH (CHỦ YẾU NHÀ ĐẤT) TRONG TÀI SẢN HỘ GIA ĐÌNH 2024 · FKI, TUỔI TRẺ 10/12/2025',
      bars=[('Hàn Quốc', 64.5, R_, '64,5%'), ('Nhật Bản', 36.4, V_, '36,4%'), ('Mỹ', 32, G_, '32%')],
      say=("Thử nhìn ra nước ngoài. Theo Liên đoàn Công nghiệp Hàn Quốc, năm hai nghìn không trăm hai mươi tư, tài sản phi tài chính, chủ yếu là nhà đất, "
           "chiếm gần sáu mươi lăm phần trăm tài sản hộ gia đình Hàn Quốc. Nhật khoảng ba mươi sáu phần trăm, Mỹ khoảng ba mươi hai phần trăm. "
           "Hai nguồn đo hơi khác nhau, nhưng nhà mình nghiêng về nhóm nặng nhà đất như Hàn Quốc.")),
 dict(k='cards', anh=HN, cap=('HỘ GIA ĐÌNH MỸ', 'CỔ PHIẾU NHIỀU HƠN NHÀ ĐẤT'), cols=CC, moc=True,
      cards=[('34%', 'Cổ phiếu', 'Fed, quý 2/2026 · em tự tính'), ('23%', 'Nhà đất', 'Fed, quý 2/2026 · em tự tính'), ('Ở VIỆT NAM', 'Bán cổ phiếu 2 ngày có tiền', 'Nhưng giá lên xuống mỗi ngày')],
      say=("Riêng nhà đất của người Mỹ, em tự tính từ số của Ngân hàng Trung ương Mỹ quý hai năm nay, chỉ khoảng hai mươi ba phần trăm tổng tài sản hộ gia đình, còn cổ phiếu khoảng ba mươi tư phần trăm. Con số ba mươi hai lúc nãy tính rộng hơn, gồm cả tài sản phi tài chính khác. "
           "Ở Việt Nam, cổ phiếu bán xong khoảng hai ngày làm việc là tiền về, nhưng giá thì lên xuống mỗi ngày. Kênh nào cũng có cái giá của nó.")),
 D3('cf', ('cuong', 'noi', 'worried'), ('hung', 'noi', 'grin'), 'QUÁN NƯỚC · HÙNG GỢI Ý', ('"THẾ DỒN HẾT VÀO CỔ PHIẾU', 'CHO DỄ BÁN?"'),
    ("Hùng bảo: thế thì dồn hết vào cổ phiếu như người Mỹ cho dễ bán. Cường lắc đầu. Năm hai nghìn không trăm hai mươi hai, anh đã thấy mấy người hàng xóm mất nhiều tiền vì cổ phiếu. "
     "Dễ bán không có nghĩa là bán được đúng giá người bán muốn.")),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Lần trước: năm 2013', cap=('"CHÚ RAO BÁN NHÀ', 'GẦN MỘT NĂM ĐẤY"'), cols=CC, moc=True, call=dict(ten='Chú Ba', phu='Đang gọi', mau=V_, loi=[
        'Năm 2012, 2013 chú rao bán nhà', 'Gần một năm, có tháng không ai hỏi', 'Chú bảo con cứ hỏi thêm người khác']),
      say=("Cường gọi cho chú Ba, người từng buôn nhà đất. Chú kể: khoảng năm hai nghìn không trăm mười ba, chú rao bán một căn nhà gần một năm, có tháng không ai hỏi.")),
 dict(k='giay', short=True, cap=('2013: TỒN KHO NHÀ ĐẤT', 'HƠN 110.000 TỶ'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (2013)', so='Tiền Phong 24/1/2013 · VietNamNet 6/4/2013', dau='LẦN TRƯỚC', dieu=[
        ('Tồn kho nhà đất', 'KHOẢNG 111.963 TỶ'), ('Có dự án giảm giá', 'TỚI 50%'), ('Gói hỗ trợ nhà ở', '30.000 TỶ'), ('Lãi vay gói hỗ trợ', '6%/NĂM')]),
      say=("Những con số lần trước. Đầu năm hai nghìn không trăm mười ba, cả nước ế nhà: theo Bộ Xây dựng, hàng tồn kho hơn một trăm mười nghìn tỷ đồng. "
           "Có dự án giảm giá tới năm mươi phần trăm mà vẫn ít người mua. Nhà nước phải tung gói ba mươi nghìn tỷ đồng hỗ trợ nhà ở, lãi vay chỉ sáu phần trăm. "
           "Một sàn nhà đất kể với báo chí: có những tháng không có nổi một hợp đồng.")),
 dict(k='checklist', anh=HCM, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: tiền dồn vào nhà đất', R_), ('Giống: thị trường chậm lại', R_), ('Khác: chậm, chưa đóng băng', V_), ('Khác: 14,4 triệu tài khoản CK', G_)],
      say=("So với lần trước, hai điểm giống: tiền của các gia đình vẫn dồn vào nhà đất, và thị trường chậm lại, rao nhiều mà mua ít. "
           "Hai điểm khác: thị trường bây giờ chậm chứ chưa đóng băng, và đã có hơn mười bốn triệu tài khoản chứng khoán, thêm một kênh dễ chuyển ra tiền hơn nhà đất. "
           "Khác, không có nghĩa là không thể kẹt.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('cuong', 'noi', 'worried'), 'THỨ BẢY · CÒN 2 NGÀY', ('"NHÀ EM MẤY TỶ', 'MÀ EM SAI Ở ĐÂU?"'),
    ("Cuối tuần, Cường ghé văn phòng em. Anh hỏi: nhà em mấy tỷ mà không lo nổi hai trăm triệu, em sai ở đâu? "
     "Em bảo anh không sai khi mua nhà. Chỉ cần nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('cuong', 'noi', 'worried'), 'THỨ BẢY · CÒN 2 NGÀY', ('CHI TIẾT 1', 'MẤY TỶ LÀ GIÁ TRÊN GIẤY'),
    ("Chi tiết một, câu nhà mình mấy tỷ cơ mà. Mấy tỷ ấy là giá ước trên giấy. Hơn năm tỷ tài sản, mà tiền dùng được ngay chỉ sáu mươi triệu, cứ một trăm đồng thì chưa tới hai đồng. "
     "Lúc cần tiền, thứ quyết định là bao nhiêu tiền rút ra được trong bảy ngày, không phải tổng tài sản."), nguoc=True),
 D3('vp', ('huy', 'noi', 'smile'), ('cuong', 'noi', 'worried'), 'THỨ BẢY · CÒN 2 NGÀY', ('CHI TIẾT 2', 'NHÀ ĐẤT CẦN THỜI GIAN'),
    ("Chi tiết hai, tờ rao bán ở đầu ngõ. Đến hôm ấy đã hơn một tuần, vẫn chưa ai gọi. Không phải vì đất xấu. "
     "Bán nhà đất luôn cần thời gian: tìm người mua, thương lượng giá, rồi làm giấy tờ sang tên. Muốn nhanh thì phải chịu bán rẻ.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('cuong', 'noi', 'relief'), 'THỨ BẢY · CÒN 2 NGÀY', ('CHI TIẾT 3', 'CUỐN SỔ TRONG TỦ'),
    ("Chi tiết ba, cuốn sổ trong tủ của vợ Cường. Chính nó cứu ca mổ. Sổ một trăm năm mươi triệu chưa đến hạn. "
     "Sáng thứ Bảy, vợ anh ra ngân hàng rút. Rút trước hạn thì chỉ được lãi không kỳ hạn, mất phần lãi có kỳ hạn, nhưng tiền gốc vẫn đủ và có ngay trong ngày.")),
 dict(k='chat', cap=('"RÚT SỔ ĐI ANH', 'MÌNH GỬI LẠI SAU"'), cols=CC, moc=True, chat=dict(ten='Vợ Cường', tv='Đang hoạt động', gio='19:30', mau=G_, msgs=[
        ('Vợ Cường', 'Rút sổ đi anh, bố mổ trước đã'), ('Vợ Cường', 'Con vào đại học còn ba năm'), ('me', 'Ừ, mình gửi lại dần')]),
      say=("Hôm ấy chính vợ Cường nhắn: rút sổ đi anh, bố mổ trước đã, con vào đại học còn ba năm, rồi gửi lại dần. "
           "Một trăm năm mươi triệu trong sổ cộng sáu mươi triệu trong tài khoản, đủ hai trăm triệu cho viện, còn dư mười triệu tiêu tạm.")),
 dict(k='checklist', anh=HN, cap=('LỜI GIẢI', 'KHÔNG PHẢI MAY MẮN'), cols=CC, moc=True,
      items=[('Giá trên giấy không trả viện phí', R_), ('Nhà đất cần thời gian để bán', V_), ('Sổ nhỏ cứu được việc lớn', G_)],
      say=("Ghép ba chi tiết lại: giá trên giấy không trả được viện phí, nhà đất cần thời gian để bán, "
           "và một cuốn sổ nhỏ, rút được ngay, mới là thứ cứu cả nhà lúc gấp.")),
 dict(k='cards', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO NHÀ CƯỜNG'), cols=CC, moc=True,
      cards=[('CÁCH 1', 'Quỹ dự phòng 6 tháng', 'Để ở tiền gửi kỳ hạn ngắn'), ('CÁCH 2', 'Chia nhiều sổ nhỏ', 'Cần bao nhiêu rút bấy nhiêu'), ('CÁCH 3', 'Hỏi trước hạn mức vay', 'Khi chưa cần đến')],
      say=("Cường có ba con đường. Một, tách riêng một quỹ dự phòng bằng khoảng sáu tháng chi tiêu, để ở tiền gửi kỳ hạn ngắn. "
           "Hai, chia tiền tiết kiệm thành nhiều sổ nhỏ, cần bao nhiêu rút bấy nhiêu, phần còn lại vẫn giữ lãi. "
           "Ba, hỏi trước ngân hàng xem căn nhà vay thế chấp được bao nhiêu, mất bao lâu, khi mình còn chưa cần đến.")),
 D3('pk', ('cuong', 'dienthoai', 'relief'), None, 'TỐI ẤY · NHÀ CƯỜNG', ('"MẢNH ĐẤT ĐỂ ĐÓ', 'KHÔNG BÁN VỘI"'),
    ("Cường chọn cách một và hai. Anh nhắn vợ: từ tháng sau mỗi tháng để riêng năm triệu đồng, trước là gửi lại sổ cho con, xong mới dựng quỹ dự phòng. Mảnh đất quê để đó, không bán vội. "
     "Vợ anh trả lời: được, cứ đều đặn là đủ.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', cap=('PHÉP THỬ 7 NGÀY', 'CẦN 6 THÁNG CHI TIÊU?'), cols=CC, moc=True,
      items=[('A. Lấy từ tiền gửi: có đệm', G_), ('B. Vay người thân: đệm mỏng', V_), ('C. Phải bán tài sản: đang kẹt', R_)],
      say=("Phép thử cho nhà mình. Với nhà Cường, em giả định hai trăm triệu là khoảng sáu tháng chi tiêu. Nếu nhà anh chị cần một khoản bằng sáu tháng chi tiêu trong vòng bảy ngày, anh chị lấy từ đâu? "
           "A, lấy được từ tiền gửi và tài khoản, nhà mình đã có lớp đệm. B, phải vay người thân, lớp đệm còn mỏng. "
           "C, phải bán nhà đất hay vàng, thì nhà mình đang kẹt giống Cường. Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo nhà mình.")),
 D3('pk', ('cuong', 'noi', 'relief'), None, 'TỐI NGÀY MỔ · NHÀ CƯỜNG', ('GIÀU LÀ TIỀN RÚT ĐƯỢC', 'KHÔNG PHẢI SỐ ĐỂ KỂ'),
    ("Ca mổ của bố Cường diễn ra đúng hẹn. Tối ấy Cường viết lên tờ giấy dán ở tủ lạnh: "
     "giàu là số tiền rút ra được khi cần, không phải con số để kể với người khác."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('QUỸ DỰ PHÒNG BAO NHIÊU?', 'EM TÍNH CÙNG ANH CHỊ'), cols=CC, moc=True,
      cards=[('Trên web', 'Lãi suất, tỷ giá', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Tính chưa ra?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Lãi suất tiết kiệm cập nhật mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. "
           "Nếu anh chị muốn tính quỹ dự phòng nhà mình nên bao nhiêu, cứ nhắn Zalo cho em, em tính cùng, anh chị tự quyết.")),
 dict(k='end', cap=('A, B HAY C?', 'NHÀ MÌNH LẤY TIỀN TỪ ĐÂU?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: nếu cần sáu tháng chi tiêu trong bảy ngày, nhà anh chị chọn A, lấy từ tiền gửi, B, vay người thân, hay C, phải bán tài sản?")),
]
import ql_post; S = ql_post.tach(S, max_tu=50)
for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))

TIEU = '70% Ở Nhà Đất: Vì Sao Nhà Mấy Tỷ Vẫn Thiếu 200 Triệu?'
MT = ("Mười giờ tối, bố cần mổ, viện cần 200 triệu trong tuần – nhà anh Cường có hơn 5 tỷ tài sản mà vẫn phải đi vay. Khoảng 70% tài sản người Việt nằm ở bất động sản, "
      "tiền mặt và tiền gửi khoảng 20%, cổ phiếu khoảng 8% (VinaCapital dẫn Techcom Capital). Trong một khảo sát năm 2026, 85% tin rằng xoay được tiền khi khẩn cấp, "
      "nhưng chỉ 52% rút được trên 40% tài sản trong 30 ngày. Ba chi tiết giải bài toán của nhà Cường, và một phép thử 7 ngày cho nhà mình. "
      "Cường, vợ Cường, Hùng, chú Ba là nhân vật hư cấu; số liệu là thật. Video không khuyên mua hay bán tài sản nào.\n\n"
      "Nguồn số liệu:\n"
      "• Tạp chí Kinh tế – Tài chính 19/7/2026 (VinaCapital dẫn báo cáo Techcom Capital 8/2025 và Capgemini): khoảng 70% tài sản người Việt ở BĐS, khoảng 20% tiền mặt/tiền gửi, khoảng 8% cổ phiếu, khoảng 1% trái phiếu\n"
      "• VnEconomy 13/7/2026, 24HMoney 9/10/2026 (khảo sát CTCK Thiên Việt – TVS 2026, 1.000 người có từ 500 triệu tiết kiệm, 5 thành phố): tiết kiệm 37%, BĐS 36%, vàng 14% – ba kênh cộng lại 87%\n"
      "• Doanh nhân Pháp luật 11/7/2026 (TVS 2026): nhóm thu nhập cao nhất BĐS 44%; 85% tin xoay được tiền khi khẩn cấp, 52% rút được trên 40% tài sản trong 30 ngày; OneHousing: hấp thụ căn hộ sơ cấp nửa đầu 2026 50–60%, cùng kỳ trên 80%\n"
      "• VietnamPlus 16/10/2026 (NHNN): tiền gửi dân cư cuối tháng 8/2026 hơn 11,43 triệu tỷ đồng\n"
      "• Thời báo Tài chính Việt Nam 5/11/2026 (VSDC): 14.384.902 tài khoản chứng khoán đến 31/10/2026\n"
      "• Tuổi Trẻ 10/12/2025 (FKI Hàn Quốc, số 2024): tài sản phi tài chính trong tài sản hộ gia đình – Hàn Quốc 64,5%, Nhật 36,4%, Mỹ 32%\n"
      "• Fed, Financial Accounts Z.1 11/9/2026 (quý 2/2026): hộ gia đình Mỹ – BĐS 49,8 nghìn tỷ USD, cổ phiếu 74,0 nghìn tỷ USD, tổng tài sản 217,8 nghìn tỷ USD\n"
      "• Tiền Phong 24/1/2013 (Bộ Xây dựng): tồn kho BĐS khoảng 111.963 tỷ đồng (báo cáo chưa đầy đủ), có dự án giảm giá tới 50%\n"
      "• VietNamNet 6/4/2013, Báo Đầu tư 16/7/2013: gói 30.000 tỷ hỗ trợ nhà ở, lãi 6%/năm\n"
      "• Em tự tính: Mỹ BĐS 49,8 ÷ 217,8 ≈ 23%, cổ phiếu 74,0 ÷ 217,8 ≈ 34%. Tài sản nhà Cường là ví dụ giả định: 4,5 tỷ + 800 triệu + 60 triệu = 5,36 tỷ; sổ 150 triệu + 60 triệu = 210 triệu. "
      "Số Hàn Quốc/Nhật/Mỹ (FKI) đo tài sản phi tài chính, số Việt Nam (VinaCapital) đo BĐS – hai cách đo khác nhau, chỉ so hướng.\n\n"
      "Lãi suất, tỷ giá cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính quỹ dự phòng cho nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-03', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='anh Huy duyệt trước khi hẹn',
    du_phong='Đề không phụ thuộc ngày – nếu 3/12 đã đủ thì chuyển kho dự phòng',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['tài sản người Việt', 'giàu nhà đất thiếu tiền mặt', 'quỹ dự phòng', '70% tài sản bất động sản', 'thanh khoản bất động sản', 'tiền gửi tiết kiệm', 'cơ cấu tài sản hộ gia đình', 'bất động sản 2026', 'tài chính gia đình', 'cần tiền gấp'],
    bia_hook=['TÀI SẢN 5 TỶ', 'CÓ 60 TRIỆU???'], badge='CẦN 200 TRIỆU GẤP', bia_anh=HCM,
    bia_hook_b=['70% NHÀ ĐẤT', 'CẦN TIỀN: KẸT'], badge_b='GIÀU ĐẤT, NGHÈO TIỀN',
    bia_hook_c=['85% TỰ TIN', '48% KHÔNG RÚT'], badge_c='NỔI 40% TRONG 1 THÁNG',
    reel_hook='70% Ở NHÀ ĐẤT|CẦN TIỀN LẠI KẸT???',
    fb_post=("Khoảng 70% tài sản người Việt nằm ở bất động sản, cổ phiếu chỉ khoảng 8% (VinaCapital dẫn Techcom Capital).\n"
             "👉 85% tin rằng xoay được tiền khi khẩn cấp – chỉ 52% rút được trên 40% tài sản trong 30 ngày (khảo sát TVS 2026)\n👉 Nửa đầu 2026 căn hộ mới chỉ bán được 50–60%, cùng kỳ trên 80%\n👉 Năm 2013 tồn kho nhà đất hơn 110.000 tỷ, có dự án giảm giá tới 50%\n"
             "Nếu cần 6 tháng chi tiêu trong 7 ngày, nhà anh chị lấy từ đâu?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: GIÀU NHÀ ĐẤT, THIẾU TIỀN MẶT (NV1 1/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
