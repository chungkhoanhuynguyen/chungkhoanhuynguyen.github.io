# -*- coding: utf-8 -*-
# NV1 4/12/2026 – VIDEO DÀI kênh chính "Rơi gần 58 điểm 1 phiên, nợ vay mua cổ phiếu 457.500 tỷ: ai đang bị gọi nộp tiền trong đêm?"
# Lý do chọn (sửa 4/12 theo chấm chéo: hạn nộp 30/11, "gấp 2,5 lần quý I/2022" không phải "đỉnh"): phiên 26/11/2026 VN-Index giảm 57,77 điểm (3,42%) – phiên giảm sâu gần nhất, báo nêu lý do: Mỹ (USTR) đề xuất áp thêm thuế tối đa 35% với VN;
#   cùng lúc dư nợ vay ký quỹ (margin) cuối Q3/2026 kỷ lục 457.500 tỷ (FiinTrade), gấp 2,5 lần Q1/2022 (SGI Capital; nguồn không ghi 'đỉnh'). Chủ đề NỖI SỢ / TIỀN TRONG TÚI.
#   Không trùng 7 ngày (vàng, tỷ giá, lãi tiết kiệm, đất nền thuế, nhà đất...). Khác nong_margin_1611 (tin nóng hệ thống margin): video này kể 1 tài khoản, cơ chế gọi nộp tiền, phép thử tỷ lệ vay.
# Nguồn (mở trang gốc 4/12/2026):
#  - VnExpress 26/11/2026 "Chứng khoán giảm gần 58 điểm": giảm gần 58 điểm (hơn 3,4%), đóng cửa gần 1.630; 273 mã HoSE giảm (gần 79%); xuất hiện sau thông tin VN bị Mỹ đề xuất áp thêm thuế tối đa 35%.
#  - VTC News 26/11/2026: 1.629,68 điểm, −57,77 (−3,42%); USTR đề xuất thuế bổ sung tối đa 35%, có thể còn 20% nếu có thỏa thuận; Bộ Công Thương: mới là đề xuất, chưa hiệu lực.
#  - SGGP 26/11/2026: chuyên gia một công ty chứng khoán: áp lực bán giải chấp (margin call) gia tăng.
#  - VietnamFinance 25/10/2026 + Báo PLVN (Doanh nhân) 25/10/2026: margin 78 CTCK cuối Q3/2026 hơn 457.500 tỷ (FiinTrade), +14,1% so cuối 2025, mức cao nhất lịch sử;
#    GTGD bình quân Q3 khoảng 14.800 tỷ/phiên, thấp hơn 63,6% so đỉnh Q3/2025; margin/free-float 14,2% (đỉnh 2022: 8,8%).
#  - VietTimes 13/11/2026 + Báo PLVN (Doanh nhân) 11/11/2026: SGI Capital – gấp 2,5 lần Q1/2022; tiền mặt NĐT giảm 15% còn 71.500 tỷ; lãi NĐT trả khoảng 13.000 tỷ/quý.
#  - Người Quan Sát 16/11/2022: đỉnh 1.524 điểm (4/4/2022), giảm 612 điểm, hơn 40% sau 7 tháng; đóng cửa 911,9 điểm 15/11/2022; gần 400 mã giảm sàn phiên 15/11; vòng xoáy giải chấp tháng 10;
#    dư nợ margin cuối Q3/2022 165.000 tỷ (Fiinpro). VnEconomy 15/11/2022: 911,90 điểm, bán giải chấp diễn ra trên diện rộng.
#  - Brief ghi "khoảng 1.528" – báo nguồn ghi 1.524 (đóng cửa 4/4/2022) → dùng 1.524.
# Tự tính: 457.500/71.500 ≈ 6,4 lần; 13.000 tỷ/91 ngày ≈ 143 tỷ/ngày; 13.000/3 ≈ 4.300 tỷ/tháng.
# Phong, Lan, ông Tư, anh Quân là nhân vật hư cấu; mọi số tài khoản Phong là giả định (giấy ghi "VÍ DỤ GIẢ ĐỊNH"):
#   vốn 400tr + vay 400tr = 800tr; lãi giả định 12%/năm → 48tr/năm = 4tr/tháng; trước 26/11 danh mục còn 640tr (−20%), 26/11 cổ phiếu Phong −5% → 608tr; phần của Phong 208tr = 34,2% < mức duy trì giả định 35%;
#   ngưỡng bị gọi: vay 50% → giá trị ≤ 400/0,65 = 615,4 → giảm 23,1%; vay 30% (240/800) → 240/0,65 = 369,2 → giảm 53,8%;
#   giảm 40% như 2022: không vay 400→240 (mất 40%); vay 50% 800→480, trả nợ 400 còn 80 (mất 80% tiền túi). Mốc A/B/C (0 / dưới 30% / trên 30%) là mốc tự đặt.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261204_0102'
KEY = 'CH0512CK'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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
 dict(k='noti', ch='Mở đầu', cap=('RƠI GẦN 58 ĐIỂM 1 PHIÊN', 'NỢ VAY 457.500 TỶ'), cols=CR, noti=dict(gio='21:40', ngay='Thứ Năm 26/11', items=[
        ('Công ty chứng khoán', 'Thông báo tài khoản', 'Tỷ lệ ký quỹ dưới mức duy trì. Đề nghị nộp thêm tiền hoặc bán bớt trước 14h ngày 30/11', R_),
        ('Tin tức', 'Tóm tắt theo VnExpress · 26/11/2026', 'VN-Index giảm gần 58 điểm, đóng cửa gần 1.630 điểm', V_)]),
      say=("Anh chị có vay mua cổ phiếu không? Chứng khoán vừa rơi gần năm mươi tám điểm một phiên, tức hơn ba phần trăm, nợ vay kỷ lục hơn bốn trăm năm mươi bảy nghìn tỷ. Cuối phim em gửi anh chị một phép thử năm phút, để biết tài khoản nhà mình có thể bị gọi nộp tiền không. "
           "Gần mười giờ tối hôm ấy, điện thoại anh Phong hiện tin nhắn: đề nghị nộp thêm tiền, hoặc bán bớt cổ phiếu, trước hai giờ chiều thứ Hai tuần sau.")),
 dict(k='bignum', short=True, anh=HCM, cap=('NỢ VAY MUA CỔ PHIẾU', 'GẤP 2,5 LẦN QUÝ I/2022'), cols=CR,
      value=457500, fmt='{:,.0f}', unit=' TỶ ĐỒNG', top='DƯ NỢ VAY KÝ QUỸ TẠI 78 CÔNG TY CHỨNG KHOÁN, CUỐI QUÝ III/2026 · FIINTRADE, THEO VIETNAMFINANCE 25/10/2026',
      sub='Gấp 2,5 lần quý I/2022 (SGI Capital, theo VietTimes 13/11/2026)', col=R_,
      say=("Vay ký quỹ, hay margin, nói gọn là vay công ty chứng khoán để mua thêm cổ phiếu, lấy chính cổ phiếu đó làm vật cầm cố. Giá giảm sâu thì phải nộp thêm tiền, không nộp thì bị bán. "
           "Cuối quý ba, tổng tiền vay kiểu này gấp hai phẩy năm lần quý một năm hai nghìn không trăm hai mươi hai.")),
 D3('pk', ('hung', 'dienthoai', 'worried'), ('trang', 'noi', 'worried'), 'TỐI THỨ NĂM · PHÒNG KHÁCH', ('TIN NHẮN GẦN 10 GIỜ TỐI', 'PHONG ĐỌC 3 LẦN'),
    ("Em, Huy Nguyễn, kể chuyện anh Phong. Nhân vật hư cấu, số liệu thị trường là thật. Phong bốn mươi bốn tuổi, vợ là chị Lan làm kế toán. "
     "Anh đọc tin nhắn ba lần. Lan hỏi: chứng khoán giảm thì chờ nó lên, sao lại bắt nộp tiền? Phong không trả lời.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tin nhắn gần 10 giờ tối', V_), ('2. Tờ giấy dán trên màn hình', V_), ('3. Câu của ông Tư', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, tin nhắn đến gần mười giờ tối. "
           "Hai, tờ giấy nhỏ Phong dán cạnh màn hình máy tính. Ba, câu ông Tư, bố vợ anh, hay nói mỗi khi chứng khoán giảm.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Tài khoản 800 triệu, một nửa là tiền vay', short=True, cap=('TIỀN MÌNH 400 TRIỆU', 'VAY THÊM 400 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='TÀI KHOẢN CỦA PHONG (VÍ DỤ GIẢ ĐỊNH)', so='Em giả định để tính · lãi vay giả định 12% mỗi năm', dau='VÍ DỤ', dieu=[
        ('Tiền của Phong', '400 TRIỆU'), ('Vay công ty chứng khoán', '400 TRIỆU'), ('Tổng cổ phiếu đã mua', '800 TRIỆU'), ('Tiền lãi vay', '4 TRIỆU MỖI THÁNG')]),
      say=("Em giả định tài khoản của Phong thế này. Anh có bốn trăm triệu tiền tích góp, vay thêm công ty chứng khoán bốn trăm triệu nữa, mua tổng cộng tám trăm triệu cổ phiếu. "
           "Lãi vay em giả định mười hai phần trăm mỗi năm, tức khoảng bốn triệu đồng mỗi tháng, trả đều dù cổ phiếu lên hay xuống.")),
 dict(k='chat', cap=('"GIẢM LÀ CƠ HỘI', 'VAY THÊM MÀ MUA"'), cols=CR, moc=True, chat=dict(ten='Nhóm Zalo Cổ phiếu', tv='128 thành viên', gio='12:15', mau=V_, msgs=[
        ('Thành viên', 'Thị trường giảm là cơ hội đó anh em'),
        ('Thành viên', 'Vay hết sức mua, lên lại là lãi gấp đôi'),
        ('me', 'Em vay bằng tiền mình rồi, chắc đủ')]),
      say=("Mấy tháng trước, trong nhóm Zalo cổ phiếu, có người bảo thị trường giảm là cơ hội, cứ vay hết sức mà mua. "
           "Phong nhắn rằng anh đã vay bằng đúng số tiền của mình, chắc thế là đủ.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'SÁNG THỨ NĂM · QUÁN NƯỚC', ('"CHỨNG KHOÁN GIẢM RỒI LÊN', 'CỨ GIỮ LÀ VỀ BỜ"'),
    ("Sáng hôm ấy, Phong ra quán nước với ông Tư, bố vợ anh. Ông mua cổ phiếu bằng tiền nhàn rỗi, chưa từng vay. "
     "Ông cười: chứng khoán giảm rồi lại lên, cứ giữ là về bờ. Rất nhiều người tin như vậy.")),
 dict(k='noti', cap=('GIẢM 57,77 ĐIỂM, MẤT 3,42%', 'GẦN 8 TRÊN 10 MÃ GIẢM'), cols=CR, moc=True, noti=dict(gio='15:10', ngay='Thứ Năm 26/11', items=[
        ('Tin tức', 'Tóm tắt theo VTC News · 26/11/2026', 'VN-Index còn 1.629,68 điểm, giảm 57,77 điểm, tương đương 3,42%', R_),
        ('Tin tức', 'Tóm tắt theo VnExpress · 26/11/2026', 'Giảm sau thông tin Mỹ đề xuất áp thêm thuế tối đa 35% với Việt Nam', V_)]),
      say=("Chiều thứ Năm hai mươi sáu tháng mười một, VN-Index giảm gần năm mươi tám điểm, tức hơn ba phẩy bốn phần trăm. Đó là chỉ số chung của sàn chứng khoán Thành phố Hồ Chí Minh. "
           "Báo VnExpress viết cú giảm xuất hiện sau thông tin Mỹ đề xuất áp thêm thuế tối đa ba mươi lăm phần trăm với hàng Việt Nam. Bộ Công Thương cho biết đây mới là đề xuất, chưa có hiệu lực.")),
 # ---- Chương 2
 dict(k='bars', ch='Chương 2 – Vì sao một phiên lại gọi nộp tiền', anh=HCM, cap=('800 TRIỆU CÒN 608 TRIỆU', 'TIỀN CỦA PHONG CÒN 208'), cols=CR, moc=True,
      top='GIÁ TRỊ CỔ PHIẾU CỦA PHONG, TRIỆU ĐỒNG · VÍ DỤ GIẢ ĐỊNH',
      bars=[('Lúc mua', 800, G_, '800 triệu'), ('Sáng 26/11', 640, V_, '640 triệu'), ('Chiều 26/11', 608, R_, '608 triệu')],
      say=("Em giả định tiếp. Từ lúc mua, cổ phiếu của Phong đã giảm hai mươi phần trăm, còn sáu trăm bốn mươi triệu. Chiều hôm ấy, cổ phiếu của anh giảm thêm năm phần trăm, tài khoản còn hơn sáu trăm triệu. "
           "Khoản nợ thì vẫn đứng yên bốn trăm triệu, nên phần tiền thật sự của Phong chỉ còn hai trăm lẻ tám triệu.")),
 dict(k='giay', cap=('TIỀN MÌNH CHỈ CÒN 34%', 'DƯỚI MỨC 35%: BỊ GỌI'), cols=CR, moc=True, giay=dict(
        tieu_de='CÁCH TÍNH TỶ LỆ KÝ QUỸ (VÍ DỤ GIẢ ĐỊNH)', so='Mức duy trì 35% là em giả định · mỗi nơi một mức', dau='VÍ DỤ', dieu=[
        ('Tiền của Phong còn', '208 TRIỆU'), ('Chia cho tổng tài khoản', '608 TRIỆU'), ('Tỷ lệ ký quỹ', 'KHOẢNG 34%'), ('Mức duy trì giả định', '35%')]),
      say=("Tỷ lệ ký quỹ là phần tiền của chính mình trên tổng tài khoản. Em giả định công ty yêu cầu tối thiểu ba mươi lăm phần trăm. "
           "Lấy phần tiền của Phong chia cho tổng tài khoản, chỉ còn khoảng ba mươi tư phần trăm, thấp hơn mức ấy. Thế là tin nhắn được gửi đi.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'dienthoai', 'worried'), 'TỐI THỨ NĂM · PHÒNG KHÁCH', ('"KHÔNG NỘP THÌ SAO', 'HẢ ANH?"'),
    ("Lan đọc tờ giấy rồi hỏi: không nộp thì sao? Phong đáp khẽ: đầu tuần sau, nếu vẫn thiếu, công ty chứng khoán sẽ tự bán bớt cổ phiếu của anh để thu nợ, gọi là bán giải chấp. "
     "Bán theo giá lúc đó, anh không được chọn."), nguoc=True),
 dict(k='call', cap=('"NĂM 2022 ANH CŨNG', 'NHẬN TIN NHẮN Y HỆT"'), cols=CC, moc=True, call=dict(ten='Anh Quân', phu='Đang gọi', mau=V_, loi=[
        'Năm 2022 anh cũng nhận tin y hệt', 'Anh không có tiền nộp, bị bán liền mấy phiên', 'Chuyện dài lắm, mai anh kể']),
      say=("Phong gọi anh Quân, người quen cũ, cũng là nhân vật hư cấu. Quân kể năm hai nghìn không trăm hai mươi hai anh nhận tin nhắn y hệt. "
           "Anh không có tiền nộp, bị bán liền mấy phiên. Rồi Quân thở dài, bảo chuyện dài lắm, mai sẽ kể.")),
 # ---- Chương 3
 dict(k='bignum', ch='Chương 3 – Không phải chuyện riêng nhà Phong', anh=HCM, cap=('CỨ 1 ĐỒNG TIỀN MẶT CHỜ MUA', 'CÓ HƠN 6 ĐỒNG ĐANG ĐI VAY'), cols=CR, moc=True,
      value=6.4, fmt='{:,.1f}', unit=' LẦN', top='NỢ VAY KÝ QUỸ 457.500 TỶ ÷ TIỀN MẶT NHÀ ĐẦU TƯ 71.500 TỶ · EM TỰ TÍNH',
      sub='Hai số khác thời điểm, em chia để hình dung (VietTimes 13/11/2026)', col=R_,
      say=("Nhà Phong không phải trường hợp riêng. Theo SGI Capital, một công ty quản lý quỹ, tiền mặt nhà đầu tư để sẵn trong tài khoản chỉ còn khoảng bảy mươi mốt nghìn rưỡi tỷ đồng. "
           "Hai số khác thời điểm, em chỉ chia để hình dung: cứ một đồng tiền mặt đang chờ mua, có hơn sáu đồng đang là tiền vay.")),
 dict(k='noti', cap=('"ÁP LỰC BÁN GIẢI CHẤP', 'GIA TĂNG"'), cols=CR, moc=True, noti=dict(gio='16:05', ngay='Thứ Năm 26/11', items=[
        ('Tin tức', 'Tóm tắt theo Sài Gòn Giải Phóng · 26/11/2026', 'Chuyên gia một công ty chứng khoán: áp lực bán giải chấp gia tăng', R_),
        ('Tin tức', 'Tóm tắt theo VnEconomy · 15/11/2022', 'Năm 2022: bán giải chấp diễn ra trên diện rộng', V_)]),
      say=("Chiều hôm ấy, báo Sài Gòn Giải Phóng dẫn lời chuyên gia một công ty chứng khoán: áp lực bán giải chấp đang gia tăng. "
           "Nhiều người cùng bị bán một lúc, giá càng giảm, kéo thêm người khác xuống dưới mức duy trì. Đó là giải chấp dây chuyền.")),
 dict(k='giay', short=True, cap=('LÃI VAY: 13.000 TỶ MỖI QUÝ', 'KHOẢNG 143 TỶ MỖI NGÀY'), cols=CR, moc=True, giay=dict(
        tieu_de='TIỀN LÃI NHÀ ĐẦU TƯ TRẢ CHO KHOẢN VAY', so='Báo PLVN (Doanh nhân) 11/11/2026 · em tự chia', dau='TIN THẬT', dieu=[
        ('Lãi trả mỗi quý', 'KHOẢNG 13.000 TỶ'), ('Chia 3 tháng', 'KHOẢNG 4.300 TỶ'), ('Chia 91 ngày', 'KHOẢNG 143 TỶ'), ('Phần của Phong (giả định)', '4 TRIỆU MỖI THÁNG')]),
      say=("Còn một con số ít ai để ý. Theo báo Pháp luật Việt Nam, nhà đầu tư trả khoảng mười ba nghìn tỷ đồng tiền lãi vay mỗi quý. Em chia ra, khoảng một trăm bốn mươi ba tỷ đồng mỗi ngày, kể cả ngày thị trường giảm. "
           "Điều này nghĩa là gì với túi tiền anh chị? Người vay trả lãi chắc chắn, còn tiền lời thì chưa chắc.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'worried'), 'SÁNG THỨ SÁU · QUÁN NƯỚC', ('"BỐ CHƯA BAO GIỜ', 'NHẬN TIN NHẮN ĐÓ"'),
    ("Sáng thứ Sáu, Phong kể với ông Tư. Ông ngạc nhiên: bố chưa bao giờ nhận tin nhắn nào như thế. "
     "Cùng một phiên giảm, sao chỉ Phong bị gọi?")),
 # ---- Chương 4
 dict(k='giay', ch='Chương 4 – Lần trước: năm 2022', short=True, cap=('1.524 XUỐNG 911,9 ĐIỂM', 'MẤT HƠN 40% TRONG 7 THÁNG'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC (NĂM 2022)', so='Người Quan Sát 16/11/2022 · VnEconomy 15/11/2022', dau='LẦN TRƯỚC', dieu=[
        ('Đỉnh 4/4/2022', '1.524 ĐIỂM'), ('Đóng cửa 15/11/2022', '911,9 ĐIỂM'), ('Riêng phiên 15/11', 'GẦN 400 MÃ GIẢM SÀN'), ('Nợ vay ký quỹ cuối quý III/2022', '165.000 TỶ')]),
      say=("Lần trước là năm hai nghìn không trăm hai mươi hai. VN-Index từ đỉnh một nghìn năm trăm hai mươi tư điểm đầu tháng tư, xuống gần chín trăm mười hai điểm giữa tháng mười một. Tức là mất hơn bốn mươi phần trăm trong bảy tháng. "
           "Riêng phiên mười lăm tháng mười một, gần bốn trăm mã giảm sàn, tức giảm hết mức cho phép trong ngày. Báo chí khi ấy gọi là vòng xoáy giải chấp.")),
 dict(k='giay', short=True, cap=('CÙNG GIẢM 40%', 'KHÔNG VAY MẤT 40%, VAY MẤT 80%'), cols=CR, moc=True, giay=dict(
        tieu_de='NẾU CỔ PHIẾU GIẢM 40% NHƯ 2022 (VÍ DỤ GIẢ ĐỊNH)', so='Em tự tính · chưa kể lãi vay', dau='VÍ DỤ', dieu=[
        ('Không vay: 400 còn 240 triệu', 'MẤT 40% TIỀN TÚI'), ('Vay 400: 800 còn 480 triệu', 'TRẢ NỢ 400 TRIỆU'), ('Tiền của mình còn lại', '80 TRIỆU'), ('Tức là', 'MẤT 80% TIỀN TÚI')]),
      say=("Em tính thử, nếu cổ phiếu giảm bốn mươi phần trăm như lần trước. Ông Tư không vay, mất bốn mươi phần trăm. "
           "Phong có vay, trả nợ xong chỉ còn tám mươi triệu. Cùng một mức giảm, Phong mất tám mươi phần trăm tiền túi.")),
 D3('pk', ('trang', 'noi', 'worried'), ('hung', 'noi', 'worried'), 'TRƯA THỨ SÁU · PHÒNG KHÁCH', ('"VAY GẤP ĐÔI', 'THÌ MẤT CŨNG GẤP ĐÔI"'),
    ("Lan nói chậm: vay gấp đôi thì lời gấp đôi, nhưng mất cũng gấp đôi. "
     "Phong gật đầu.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: nợ vay lập kỷ lục', V_), ('Giống: có phiên giảm sâu', V_), ('Khác: nợ gấp 2,5 lần quý I/2022', R_), ('Khác: chỉ số vẫn trên đỉnh 2022', R_)],
      say=("So với lần trước, hai điểm giống: nợ vay mua cổ phiếu lập kỷ lục, và đã có phiên giảm sâu. "
           "Hai điểm khác: lần này nợ vay gấp hai phẩy năm lần quý một năm hai nghìn không trăm hai mươi hai. Và dù rơi gần năm mươi tám điểm, chỉ số vẫn quanh một nghìn sáu trăm ba mươi điểm, cao hơn cả đỉnh năm hai nghìn không trăm hai mươi hai. "
           "Khác, không có nghĩa là sẽ lặp lại, cũng không có nghĩa là an toàn.")),
 # ---- Chương 5
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHIỀU THỨ SÁU · VĂN PHÒNG', ('"EM ƠI, ANH NỘP TIỀN', 'HAY ĐỂ HỌ BÁN?"'),
    ("Chiều thứ Sáu, Phong ghé văn phòng em. Anh hỏi: nộp tiền hay để họ bán? "
     "Em bảo anh khoan quyết, cứ nhìn lại ba chi tiết, theo đúng thứ tự."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 1 · TIN NHẮN BUỔI TỐI', ('CHI TIẾT 1: TIN NHẮN', 'KHÔNG DO MỘT PHIÊN'),
    ("Chi tiết một, tin nhắn gần mười giờ tối. Nó không đến vì một phiên giảm năm mươi tám điểm. "
     "Nó đến vì cổ phiếu của anh đã lặng lẽ giảm hai mươi phần trăm từ trước, phiên ấy chỉ là giọt nước cuối cùng."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'worried'), 'CHI TIẾT 2 · TỜ GIẤY', ('CHI TIẾT 2: "VAY BẰNG VỐN"', 'GIẢM 23% LÀ BỊ GỌI'),
    ("Chi tiết hai, tờ giấy Phong dán cạnh màn hình, ghi: vay bằng vốn mình là an toàn. "
     "Vay bằng vốn nghĩa là tiền vay chiếm một nửa tài khoản. Với mức duy trì em giả định, cổ phiếu chỉ cần giảm khoảng hai mươi ba phần trăm là điện thoại reo.")),
 dict(k='bars', anh=HCM, cap=('VAY CÀNG NHIỀU', 'CÀNG SỚM BỊ GỌI NỘP TIỀN'), cols=CC, moc=True,
      top='CỔ PHIẾU GIẢM BAO NHIÊU % THÌ BỊ GỌI · GIẢ ĐỊNH MỨC DUY TRÌ 35%, EM TỰ TÍNH',
      bars=[('Vay 50%', 23, R_, '23%'), ('Năm 2022 giảm', 40, V_, '40%'), ('Vay 30%', 54, G_, '54%')],
      say=("Đặt cạnh nhau cho dễ thấy. Vay một nửa tài khoản, giảm hai mươi ba phần trăm là bị gọi. Vay ba mươi phần trăm, phải giảm khoảng năm mươi tư phần trăm mới bị gọi. "
           "Năm hai nghìn không trăm hai mươi hai, chỉ số giảm hơn bốn mươi phần trăm, nằm giữa hai mốc ấy.")),
 D3('vp', ('huy', 'chitay', 'smile'), ('hung', 'noi', 'relief'), 'CHI TIẾT 3 · CÂU CỦA ÔNG TƯ', ('CHI TIẾT 3: "GIỮ LÀ VỀ BỜ"', 'PHẢI CÒN CỔ PHIẾU ĐỂ GIỮ'),
    ("Chi tiết ba, câu của ông Tư: cứ giữ là về bờ. Câu ấy có thể đúng với người không vay. "
     "Hôm sau anh Quân mới kể hết: năm ấy anh bị bán sạch, lúc giá lên lại thì không còn cổ phiếu nào. Muốn chờ về bờ, trước hết phải còn cổ phiếu để giữ."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'KHÔNG PHẢI 58 ĐIỂM, LÀ TIỀN VAY'), cols=CC, moc=True,
      items=[('Tin nhắn do giảm âm thầm trước', V_), ('Vay bằng vốn: giảm 23% bị gọi', V_), ('Về bờ: phải còn cổ phiếu', V_)],
      say=("Ghép lại, thứ gọi Phong lúc gần mười giờ tối không phải năm mươi tám điểm, mà là tỷ lệ tiền vay trong tài khoản của anh.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho Phong', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO TÀI KHOẢN CỦA PHONG'), cols=CC, moc=True,
      cards=[('1. Nộp thêm', 'Lấy tiền tiết kiệm', 'Giữ cổ phiếu, nợ vẫn còn'), ('2. Tự bán bớt', 'Trả bớt nợ vay', 'Tự chọn lúc bán'), ('3. Để bị bán', 'Công ty tự bán thu nợ', 'Không chọn được giá')],
      say=("Phong có ba con đường. Một, nộp thêm tiền: giữ được cổ phiếu, nhưng khoản nợ và tiền lãi vẫn còn. "
           "Hai, tự bán bớt để trả bớt nợ: chấp nhận khoản lỗ, nhưng anh được chọn lúc bán. Ba, không làm gì, để công ty bán giải chấp theo giá lúc đó.")),
 D3('pk', ('hung', 'noi', 'smile'), ('trang', 'noi', 'relief'), 'SÁNG THỨ HAI · PHÒNG KHÁCH', ('TỜ GIẤY MỚI:', '"TIỀN VAY DƯỚI 30%"'),
    ("Hai vợ chồng quyết không động vào khoản tiết kiệm dành cho con đi học. Sáng thứ Hai, trước hạn, Phong tự bán bớt cổ phiếu, trả bớt nợ, chấp nhận khoản lỗ đã có. "
     "Anh gỡ tờ giấy cũ, dán tờ mới: tiền vay dưới ba mươi phần trăm tài khoản.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN VAY CHIẾM BAO NHIÊU?'), cols=CC, moc=True,
      items=[('A. Không vay: không bị gọi', G_), ('B. Vay dưới 30% tài khoản', V_), ('C. Vay trên 30% tài khoản', R_)],
      say=("Phép thử cho nhà mình. Anh chị lấy số tiền đang vay chia cho tổng giá trị tài khoản. "
           "A, không vay đồng nào, sẽ không có tin nhắn gọi nộp tiền. B, tiền vay dưới ba mươi phần trăm, còn khoảng đệm khá dày. "
           "C, tiền vay trên ba mươi phần trăm, một đợt giảm như năm hai nghìn không trăm hai mươi hai có thể gọi đến điện thoại anh chị. Đây là mốc em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TỪ NAY ĐẾN ĐẦU NĂM SAU'), cols=CC, moc=True,
      items=[('Đề xuất thuế của Mỹ', V_), ('Nợ vay ký quỹ quý IV/2026', V_), ('Mức duy trì nơi mình vay', V_)],
      say=("Ba điều nên theo dõi. Một, đề xuất thuế của Mỹ với hàng Việt Nam. "
           "Hai, số nợ vay ký quỹ quý bốn, công bố sau báo cáo tài chính các công ty chứng khoán. Ba, mức duy trì và lãi suất ở chính nơi anh chị vay.")),
 D3('cf', ('cuong', 'noi', 'smile'), ('hung', 'noi', 'smile'), 'KẾT · QUÁN NƯỚC', ('GIỮ LÀ VỀ BỜ', 'NẾU CÒN THUYỀN'),
    ("Sáng thứ Bảy tuần sau, ông Tư lại nói câu cũ: chứng khoán giảm rồi lại lên, cứ giữ là về bờ. Lần này Phong rót trà cho ông và đáp: "
     "đúng bố ạ, nhưng phải còn thuyền thì mới về được bờ. Từ nay con không để tiền vay lái thuyền nữa."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('CHỨNG KHOÁN, LÃI SUẤT', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Chỉ số, tin vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin vĩ mô cập nhật mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com. Muốn tính tài khoản nhà mình giảm bao nhiêu thì bị gọi, cứ nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN VAY CHIẾM BAO NHIÊU?'), cols=CC,
      say=("Bình luận một chữ thôi nhé: tài khoản chứng khoán nhà anh chị đang ở mức A, không vay, B, tiền vay dưới ba mươi phần trăm, hay C, trên ba mươi phần trăm? Ai từng nhận tin nhắn ấy, kể giúp em đã chọn con đường nào nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Rơi Gần 58 Điểm, Nợ Vay 457.500 Tỷ: Ai Bị Gọi Nộp Tiền?'
MT = ("Phiên 26/11/2026, VN-Index giảm gần 58 điểm, đúng lúc nợ vay ký quỹ (margin) lập kỷ lục 457.500 tỷ đồng, gấp 2,5 lần quý I/2022. Gần 10 giờ tối hôm ấy, anh Phong nhận tin nhắn: nộp thêm tiền hoặc bán bớt cổ phiếu. "
      "Vì sao cùng một phiên giảm, bố vợ anh không vay thì bình thản, còn anh bị gọi? Ba chi tiết, một lần trước (năm 2022, VN-Index từ 1.524 xuống 911,9 điểm) và một phép thử 5 phút: tiền vay chiếm bao nhiêu tài khoản nhà mình. "
      "Phong, Lan, ông Tư, anh Quân là nhân vật hư cấu; số liệu thị trường là thật.\n\n"
      "Nguồn số liệu:\n"
      "• VnExpress 26/11/2026 (\"Chứng khoán giảm gần 58 điểm\"): VN-Index giảm gần 58 điểm (hơn 3,4%), đóng cửa gần 1.630 điểm; 273 mã trên HoSE giảm (gần 79%); diễn biến xuất hiện sau thông tin Việt Nam bị Mỹ đề xuất áp thêm thuế tối đa 35%\n"
      "• VTC News 26/11/2026: VN-Index đóng cửa 1.629,68 điểm, giảm 57,77 điểm (3,42%); USTR đề xuất thuế bổ sung tối đa 35% với Việt Nam, có thể còn 20% nếu đạt thỏa thuận; Bộ Công Thương: mới là đề xuất, chưa có hiệu lực\n"
      "• Sài Gòn Giải Phóng 26/11/2026: chuyên gia một công ty chứng khoán – áp lực bán giải chấp (margin call) gia tăng\n"
      "• VietnamFinance 25/10/2026, Báo Pháp luật Việt Nam (Doanh nhân) 25/10/2026: dư nợ cho vay ký quỹ tại 78 công ty chứng khoán cuối quý III/2026 hơn 457.500 tỷ đồng (FiinTrade), cao nhất lịch sử, tăng 14,1% so cuối 2025; giá trị giao dịch bình quân quý III khoảng 14.800 tỷ/phiên, thấp hơn 63,6% so đỉnh quý III/2025\n"
      "• VietTimes 13/11/2026, Báo Pháp luật Việt Nam (Doanh nhân) 11/11/2026: SGI Capital (dữ liệu FiinTrade) – dư nợ margin gấp 2,5 lần quý I/2022; tiền mặt nhà đầu tư giảm 15%, còn khoảng 71.500 tỷ đồng; lãi nhà đầu tư trả khoảng 13.000 tỷ đồng mỗi quý\n"
      "• Người Quan Sát 16/11/2022: VN-Index từ mức cao lịch sử 1.524 điểm (4/4/2022) giảm 612 điểm, hơn 40% sau 7 tháng, đóng cửa 911,9 điểm ngày 15/11/2022; gần 400 mã giảm sàn phiên 15/11; dư nợ cho vay ký quỹ cuối quý III/2022 khoảng 165.000 tỷ đồng (Fiinpro). VnEconomy 15/11/2022: bán giải chấp diễn ra trên diện rộng\n"
      "• Em tự tính: 457.500 ÷ 71.500 ≈ 6,4 lần; 13.000 tỷ ÷ 3 tháng ≈ 4.300 tỷ mỗi tháng; ÷ 91 ngày ≈ 143 tỷ mỗi ngày\n"
      "• Ví dụ giả định: tài khoản Phong 400 triệu tiền mình + 400 triệu vay = 800 triệu cổ phiếu; lãi giả định 12%/năm = 48 triệu/năm (4 triệu mỗi tháng); cổ phiếu giảm 20% còn 640 triệu, phiên 26/11 giảm thêm 5% còn 608 triệu; tiền của Phong 608 − 400 = 208 triệu, 208 ÷ 608 ≈ 34% dưới mức duy trì giả định 35%. "
      "Ngưỡng bị gọi (mức duy trì 35%): vay 50% tài khoản → giá trị còn 400 ÷ 0,65 ≈ 615 triệu, tức giảm khoảng 23%; vay 30% (240/800) → 240 ÷ 0,65 ≈ 369 triệu, giảm khoảng 54%. "
      "Nếu giảm 40%: không vay 400 → 240 triệu (mất 40%); vay 50% 800 → 480 triệu, trả nợ 400 còn 80 triệu (mất 80% tiền túi), chưa kể lãi. Mức duy trì thực tế mỗi công ty chứng khoán khác nhau. Mốc A/B/C (không vay / dưới 30% / trên 30%) là mốc em tự đặt để soi.\n\n"
      "Chỉ số, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính tài khoản nhà mình giảm bao nhiêu thì bị gọi nộp tiền: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-05', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 5/12 đã đủ thì chuyển 6/12 17:00 hoặc kho dự phòng (đề còn dùng được tới khi có số margin quý IV/2026, khoảng cuối 1/2027)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['margin', 'vay ký quỹ', 'dư nợ margin kỷ lục', 'margin 457.500 tỷ', 'VN-Index giảm 58 điểm', 'bán giải chấp', 'call margin là gì', 'tỷ lệ ký quỹ', 'chứng khoán 2022', 'chứng khoán Huy Nguyễn'],
    bia_hook=['ĐANG VAY', 'MUA CỔ PHIẾU?'], badge='457.500 TỶ ĐANG ĐI VAY', bia_anh=HCM,
    bia_hook_b=['KHÔNG VAY: 40%', 'CÓ VAY: 80%'], badge_b='MẤT BAO NHIÊU TIỀN TÚI',
    bia_hook_c=['GẦN 10 GIỜ TỐI', 'GỌI NỘP TIỀN'], badge_c='NGƯỜI VAY MUA CỔ PHIẾU',
    reel_hook='RƠI GẦN 58 ĐIỂM 1 PHIÊN|NỢ VAY 457.500 TỶ???',
    fb_post=("Phiên 26/11/2026: VN-Index giảm gần 58 điểm, đúng lúc nợ vay ký quỹ (margin) kỷ lục 457.500 tỷ đồng, gấp 2,5 lần quý I/2022.\n"
             "👉 Vay bằng đúng tiền mình: ví dụ chỉ cần cổ phiếu giảm khoảng 23% là bị gọi nộp tiền\n👉 Cùng giảm 40% như 2022: không vay mất 40%, vay một nửa mất 80% tiền túi\n"
             "Tiền vay đang chiếm bao nhiêu tài khoản nhà anh chị?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: RƠI GẦN 58 ĐIỂM, NỢ VAY 457.500 TỶ (NV1 4/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
