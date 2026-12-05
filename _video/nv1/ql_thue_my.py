# -*- coding: utf-8 -*-
# NV1 6/12/2026 (vòng 2) – VIDEO DÀI kênh chính "Thuế Mỹ từ 12,5% lên tới 35%? Lương thợ gỗ ra sao?" (KEY CH1312TM, đăng CN 13/12/2026 12:00).
# KIỂM CHỨNG tin 35%: CÓ THẬT, mới là ĐỀ XUẤT. USTR thông cáo 25/11/2026 (14 cuộc điều tra Điều 301, dư thừa công suất): Việt Nam tới 35%, "net of existing Section 301 tariffs"
#   (Mỹ sẽ tính trừ khoản 301 đang áp; cách tính cụ thể chưa công bố -> KHÔNG nói 'không cộng dồn'); có thể 20% nếu đạt thoả thuận đối ứng; Ấn Độ tới 25%; Bangladesh, Campuchia, Indonesia, Malaysia, Thái Lan tới 18%. Em đối chiếu: 35% cao nhất trong 14.
#   KHÔNG so với Trung Quốc (hàng TQ còn chịu các khoản thuế cũ riêng, không so thẳng được).
#   Báo Văn hoá 25/11/2026 23:30, VietNamNet 26/11/2026, VCCI 27/11/2026: chưa có hiệu lực; điều trần từ 25/1/2027; quyết định cuối sớm nhất 2/2027, muộn nhất 11/3/2027; có thể tính đến thuế 301, 232 đang áp;
#   ĐỀ XUẤT miễn 2.121 mặt hàng (mã HS 8 số) cho mức mới; Bộ Công Thương tham gia điều trần, đẩy nhanh đàm phán.
# Thuế ĐANG ÁP: Trung tâm WTO 27/7/2026: thuế Điều 301 (lao động cưỡng bức) từ 24/7/2026, Việt Nam 12,5%; danh sách miễn RIÊNG của khoản này bổ sung 471 nhóm (có sản phẩm gỗ); hàng chịu Mục 232 được miễn khoản 12,5%;
#   phải tra mã HTSUS. VnEconomy 27/7/2026: 45–50% kim ngạch sang Mỹ (điện tử, công nghệ cao) ngoài phạm vi; ngành gỗ không được loại trừ chung -> nói "nhiều mặt hàng".
# Thuế ngành gỗ (Mục 232): VnEconomy 3/1/2026 09:24 + Tuổi Trẻ 2/1/2026: 10% gỗ nguyên liệu, 25% hàng chế biến sâu; ghế bọc nệm, tủ bếp, tủ phòng tắm: lộ trình tăng lên 30%/50% lùi từ 1/1/2026 sang 1/1/2027
#   ("hoãn tăng", không phải hoãn áp). CafeBiz (theo VTC) 28/2/2026: tủ bếp/tủ phòng tắm tới 50%, bọc nệm khoảng 30% (VnEconomy/Tuổi Trẻ không tách). Chưa thấy tin mới (tới 6/12/2026) về mốc 1/1/2027 -> nói "em chưa thấy tin mới".
# Xuất khẩu: Thời báo Tài chính 3/12/2026: 11 tháng 2026 xuất khẩu 564,68 tỷ; sang Hoa Kỳ 179,03 tỷ (thị trường lớn nhất).
#   Tạp chí Kinh tế Tài chính (Thuế Hải quan) 27/11/2026: gỗ 10 tháng sang Mỹ gần 7,58 tỷ USD, -3%; Trung Quốc gần 2,2 tỷ, +36,6%; Nhật Bản gần 1,89 tỷ, +7,1%.
#   VnEconomy 3/12/2026, Công Thương 2/12/2026: Hoa Kỳ chiếm 50,5% xuất khẩu gỗ (em kiểm: 7,58/15,0 tỷ 10 tháng = 50,5% -> là số 10 tháng; trên màn chỉ ghi "khoảng một nửa").
#   VCCI 25/9/2026: ngành gỗ tạo việc làm cho khoảng một triệu người.
# Lần trước: VnExpress International 1/8/2025: thuế đối ứng với Việt Nam giảm từ 46% xuống 20%. SGGP 21/5/2025: Bình Dương khoảng một nửa kim ngạch gỗ; 5–8/4/2025 ở Bình Dương
#   "273 đơn hàng bị khách hàng Mỹ hủy hoặc tạm dừng, trong đó có nhiều đơn hàng ngành gỗ"; BIFA: mức cao nhất chịu được 10%; Mỹ tạm hoãn 90 ngày, áp mức 10% (phần vượt 10% hoãn).
#   Bộ NN&MT 13/1/2026: năm 2025 gỗ 17,2 tỷ; sang Mỹ 9,46 tỷ (+4,4%), chiếm 55%.
# EM TỰ TÍNH (python): 179,03/564,68 = 31,7% ("gần 32%", "khoảng ba đồng có gần một đồng"); 7,58 tỷ / 304 ngày (1–10/2026) = 24,9 triệu USD/ngày ("gần 25 triệu đô mỗi ngày").
#   Nhà Khoa (GIẢ ĐỊNH): lương hợp đồng 7,5 + tăng ca 2,5 = 10 triệu; xưởng ~70% đơn Mỹ (chị Hằng ước); Trâm lãi ~6 triệu/tháng, ~4 triệu từ khách là công nhân xưởng; Trâm định nhập 15 triệu hàng Tết.
#   Cách đo phép thử = khoản thu nhập ĐẾN TỪ XƯỞNG CÓ ĐƠN MỸ (cả lương, vì cắt người thì mất cả lương) x tỷ lệ đơn Mỹ / tổng thu nhập: (10 x 70% + 4 x 70%)/16 = 61% -> C (trên 50%). Mốc 20%/50% tự đặt.
# Anh Khoa, chị Trâm, chị Hằng là nhân vật hư cấu. Mốc truyện thứ Năm 26/11 – thứ Bảy 12/12/2026 (trước ngày đăng 13/12). Không nói giá cổ phiếu/chỉ số.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261206_0303'
KEY = 'CH1312TM'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

KHOA = ('hung', 'noi', 'worried'); KHOA_S = ('hung', 'noi', 'smile'); KHOA_DT = ('hung', 'dienthoai', 'worried')
TRAM = ('trang', 'noi', 'worried'); TRAM_S = ('trang', 'noi', 'smile'); HUY = ('huy', 'chitay', 'smile')
S = [
 dict(k='noti', ch='Mở đầu', cap=('NHIỀU MÓN ĐANG CHỊU THÊM 12,5%', 'MỸ ĐỀ XUẤT TRẦN TỚI 35%'), cols=CR, noti=dict(gio='06:10', ngay='Thứ Năm 26/11', items=[
        ('Tin tức', 'Tóm tắt theo Báo Văn hóa · 25/11/2026', 'Mỹ đề xuất thuế bổ sung tối đa 35% với hàng Việt Nam; có thể giảm còn 20% nếu đạt hiệp định', R_),
        ('Zalo', 'Chị Hằng (tổ trưởng)', 'Tháng 12 tăng ca tới 8 giờ tối, chạy đơn tủ bếp khách Mỹ nha', G_)]),
      say=("Nếu tháng sau xưởng cắt tăng ca, thu nhập nhà anh chị hụt bao nhiêu? "
           "Nhiều mặt hàng Việt sang Mỹ đang chịu thêm mười hai phẩy năm phần trăm thuế. Sáng thứ Năm, ở cổng xưởng đồ gỗ, anh Khoa đọc tin Mỹ đề xuất mức trần tới ba mươi lăm phần trăm. "
           "Cùng lúc, chị Hằng tổ trưởng nhắn: tháng mười hai tăng ca tới tám giờ tối, chạy đơn tủ bếp cho khách Mỹ.")),
 dict(k='bignum', short=True, anh=HCM, cap=('35% LÀ MỨC TRẦN ĐỀ XUẤT', 'SẼ TÍNH TRỪ KHOẢN ĐANG ÁP'), cols=CR,
      value=35, fmt='{:.0f}', unit='%', top='MỨC TRẦN MỸ ĐỀ XUẤT · SẼ TÍNH TRỪ KHOẢN CÙNG LOẠI ĐANG ÁP, CÁCH TÍNH CHƯA CÔNG BỐ',
      sub='Thông cáo USTR 25/11/2026 · đang áp 12,5% từ 24/7/2026 (Trung tâm WTO 27/7/2026)', col=R_,
      say=("Ba mươi lăm phần trăm là mức trần. Mỹ cho biết sẽ tính trừ khoản cùng loại đang áp, cách tính cụ thể chưa công bố. "
           "Còn nhà Khoa có chuyện gấp hơn: mười lăm triệu tiền hàng Tết vợ anh định nhập. Cuối phim có phép thử năm phút.")),
 D3('pk', KHOA, TRAM, 'TỐI THỨ NĂM · PHÒNG TRỌ NHÀ ANH KHOA', ('ANH KHOA, 36 TUỔI', 'THỢ XƯỞNG ĐỒ GỖ'),
    ("Em, Huy Nguyễn, kể chuyện anh Khoa. Nhân vật hư cấu, số liệu thật. Khoa ba mươi sáu tuổi, làm ở một xưởng đóng giường và tủ bếp ở Bình Dương cũ, nay thuộc Thành phố Hồ Chí Minh. "
     "Vợ anh là chị Trâm, bán tạp hoá ngay cạnh khu trọ.")),
 D3('pk', TRAM, KHOA, 'TỐI THỨ NĂM · PHÒNG TRỌ NHÀ ANH KHOA', ('"NHẬP 15 TRIỆU HÀNG TẾT', 'LỠ XƯỞNG CẮT NGƯỜI THÌ SAO?"'),
    ("Trâm hỏi ngay: em tính nhập mười lăm triệu hàng Tết, lỡ xưởng anh cắt người thì ai trả nợ cho em? Khoa nói chị Hằng còn kêu tăng ca, chắc chưa sao. Giọng anh không chắc lắm."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Tờ thông báo ở bảng tin xưởng', V_), ('2. Con tem trên thùng giường gỗ', V_), ('3. Cuốn sổ ghi nợ ở tiệm Trâm', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, tờ thông báo tăng ca chị Hằng dán ở bảng tin xưởng. "
           "Hai, con tem trên thùng giường gỗ Khoa đóng mỗi ngày. Ba, cuốn sổ ghi nợ trên quầy tạp hoá của Trâm.")),
 # ---- Chương 1
 dict(k='giay', ch='Chương 1 – Thu nhập nhà anh Khoa', cap=('PHIẾU LƯƠNG THÁNG 11', 'TĂNG CA CHIẾM 2,5 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='PHIẾU LƯƠNG THÁNG 11 CỦA KHOA (VÍ DỤ GIẢ ĐỊNH)', so='Số giả định để minh hoạ · em tự tính', dau='VÍ DỤ', dieu=[
        ('Lương theo hợp đồng', '7,5 TRIỆU'), ('Tiền tăng ca', '2,5 TRIỆU'), ('Tổng nhận', '10 TRIỆU'), ('Tăng ca chiếm', 'KHOẢNG 25%')]),
      say=("Khoa lấy phiếu lương tháng mười một ra coi. Lương theo hợp đồng bảy triệu năm trăm nghìn đồng, tiền tăng ca hai triệu năm trăm nghìn, tổng cộng mười triệu. "
           "Đơn chậm thì tăng ca mất trước. Chậm sâu, xưởng có thể cắt người, khi ấy mất cả lương.")),
 dict(k='call', cap=('"ĐƠN MỸ CỠ 70%', 'XƯỞNG MÌNH SỐNG NHỜ NÓ"'), cols=CC, moc=True, call=dict(ten='Chị Hằng (tổ trưởng)', phu='Đang gọi', mau=G_, loi=[
        'Đơn Mỹ cỡ 70% xưởng mình', 'Đơn tháng 12 chốt từ trước rồi', 'Sang năm thì chị chưa biết']),
      say=("Khoa gọi chị Hằng. Chị ước đơn đi Mỹ chiếm cỡ bảy mươi phần trăm việc của xưởng. Đơn tháng mười hai chốt rồi, sang năm chị chưa biết.")),
 D3('cf', KHOA, TRAM, 'SÁNG THỨ SÁU · TIỆM TẠP HOÁ CỦA TRÂM', ('TIỆM LÃI KHOẢNG 6 TRIỆU', '4 TRIỆU NHỜ CÔNG NHÂN XƯỞNG'),
    ("Sáng thứ Sáu, Trâm lật cuốn sổ ghi nợ. Tiệm lãi khoảng sáu triệu mỗi tháng, chừng bốn triệu nhờ công nhân xưởng, nhiều người mua chịu, lãnh lương mới trả. Cả dãy trọ ăn lương xưởng.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Tin 35%: thật hay đồn?', cap=('KIỂM CHỨNG: TIN CÓ THẬT', 'NHƯNG MỚI LÀ ĐỀ XUẤT'), cols=CC, moc=True, giay=dict(
        tieu_de='MỸ ĐỀ XUẤT THUẾ VỚI HÀNG VIỆT NAM', so='Thông cáo USTR 25/11/2026 · Báo Văn hóa 25/11, VietNamNet 26/11/2026', dau='TIN THẬT', dieu=[
        ('Ai đề xuất', 'ĐẠI DIỆN THƯƠNG MẠI MỸ'), ('Ngày công bố', 'TỐI 25/11/2026 (GIỜ VN)'), ('Mức trần với Việt Nam', 'TỚI 35%, TRỪ KHOẢN ĐANG ÁP'), ('Nếu đạt hiệp định', 'CÓ THỂ CÒN 20%')]),
      say=("Nhiều video nói Mỹ đã áp thuế ba mươi lăm phần trăm. Em kiểm lại. Văn phòng Đại diện Thương mại Mỹ, cơ quan lo đàm phán thương mại, công bố tối hai mươi lăm tháng mười một giờ Việt Nam. "
           "Nếu hai nước đạt hiệp định thương mại, mức này có thể còn hai mươi phần trăm.")),
 dict(k='noti', cap=('VIỆT NAM TỚI 35%', 'CAO NHẤT TRONG 14 NỀN KINH TẾ'), cols=CR, moc=True, noti=dict(gio='21:15', ngay='Thứ Bảy 28/11', items=[
        ('Tra cứu', 'Khoa lưu · Thông cáo USTR 25/11/2026', 'Ấn Độ: tới 25%; có thể 17% nếu đạt thoả thuận', V_),
        ('Tra cứu', 'Khoa lưu · Thông cáo USTR 25/11/2026', 'Thái Lan, Malaysia, Indonesia, Campuchia: tới 18%', V_)]),
      say=("Em đối chiếu cả mười bốn nền kinh tế trong đề xuất lần này, mức trần của Việt Nam cao nhất, nhiều nước Đông Nam Á tới mười tám phần trăm. "
           "Mỗi nước còn chịu thuế cũ khác nhau, nên em không so thẳng. Lý do Mỹ nêu là dư thừa công suất.")),
 dict(k='giay', cap=('CHƯA CÓ HIỆU LỰC', 'QUYẾT ĐỊNH SỚM NHẤT 2/2027'), cols=CC, moc=True, giay=dict(
        tieu_de='TRẠNG THÁI: MỚI LÀ ĐỀ XUẤT', so='VCCI 27/11/2026 · VietNamNet 26/11/2026', dau='TIN THẬT', dieu=[
        ('Hiệu lực', 'CHƯA ÁP DỤNG'), ('Điều trần công khai', 'TỪ 25/1/2027'), ('Quyết định cuối', 'THÁNG 2 ĐẾN 11/3/2027'), ('Việt Nam', 'THAM GIA ĐIỀU TRẦN, ĐÀM PHÁN')]),
      say=("Trạng thái: mới là đề xuất, chưa có hiệu lực. Điều trần, tức buổi các bên phản biện trước khi Mỹ quyết, bắt đầu từ hai mươi lăm tháng một năm sau. "
           "Quyết định cuối sớm nhất tháng hai, muộn nhất mười một tháng ba. Bộ Công Thương sẽ tham gia điều trần và đẩy nhanh đàm phán.")),
 dict(k='giay', cap=('ĐANG ÁP TỪ 24/7/2026', 'NHIỀU MẶT HÀNG THÊM 12,5%'), cols=CR, moc=True, giay=dict(
        tieu_de='HÀNG VIỆT SANG MỸ ĐANG CHỊU GÌ?', so='Trung tâm WTO 27/7/2026 · VnEconomy 27/7/2026', dau='TIN THẬT', dieu=[
        ('Từ ngày', '24/7/2026'), ('Mức với Việt Nam', 'THÊM 12,5%'), ('Ngoài phạm vi', '45–50% KIM NGẠCH, CHỦ YẾU ĐIỆN TỬ'), ('Ngành gỗ', 'KHÔNG ĐƯỢC LOẠI TRỪ CHUNG')]),
      say=("Thứ đang áp thật đến từ một cuộc điều tra khác. Từ hai mươi bốn tháng bảy, nhiều mặt hàng Việt sang Mỹ chịu thêm mười hai phẩy năm phần trăm, lý do Mỹ nêu là lao động cưỡng bức. "
           "Gần một nửa kim ngạch, chủ yếu đồ điện tử, nằm ngoài khoản này. Còn ngành gỗ nhìn chung không được loại trừ.")),
 D3('pk', TRAM, KHOA_DT, 'TỐI THỨ BẢY · PHÒNG TRỌ', ('"VẬY LÀ CHƯA ÁP', 'MÀ CŨNG CHƯA YÊN"'),
    ("Trâm thở ra: vậy là chưa áp, em nhập hàng Tết được rồi. Khoa vẫn nhìn điện thoại: chưa áp, nhưng chưa yên.")),
 # ---- Chương 3
 dict(k='bignum', ch='Chương 3 – Bao nhiêu tiền đang đi Mỹ?', anh=HCM, cap=('11 THÁNG: 179 TỶ USD SANG MỸ', 'GẦN 32% TỔNG XUẤT KHẨU'), cols=CC, moc=True,
      value=179.03, fmt='{:.2f}', unit=' TỶ USD', top='XUẤT KHẨU SANG HOA KỲ 11 THÁNG 2026 · THỊ TRƯỜNG LỚN NHẤT',
      sub='Thời báo Tài chính 3/12/2026 · tỷ trọng em tự tính 179,03/564,68', col=V_,
      say=("Tối thứ Năm tuần sau, Khoa đọc số mới. Mười một tháng năm nay, hàng Việt bán sang Mỹ hơn một trăm bảy mươi chín tỷ đô. "
           "Em tự tính, cứ khoảng ba đồng xuất khẩu thì gần một đồng đi Mỹ.")),
 dict(k='giay', cap=('GỖ SANG MỸ 10 THÁNG', 'GẦN 7,58 TỶ USD'), cols=CC, moc=True, giay=dict(
        tieu_de='GỖ VÀ SẢN PHẨM GỖ SANG MỸ · 10 THÁNG 2026', so='Tạp chí Kinh tế Tài chính 27/11/2026 · VnEconomy 3/12/2026 · em tự tính', dau='TIN THẬT', dieu=[
        ('Sang Mỹ', 'GẦN 7,58 TỶ USD'), ('Mỹ trong ngành gỗ', 'GẦN MỘT NỬA'), ('Quy ra mỗi ngày', 'GẦN 25 TRIỆU USD')]),
      say=("Ngành của Khoa, mười tháng đầu năm, gỗ và sản phẩm gỗ sang Mỹ gần bảy phẩy sáu tỷ đô, gần một nửa cả ngành. "
           "Em tự chia ra, mỗi ngày gần hai mươi lăm triệu đô đồ gỗ đi Mỹ. Nghĩa là gì với túi tiền anh chị? Với Khoa, xưởng bảy mươi phần trăm đơn là Mỹ, nên trong mười triệu lương, cỡ bảy triệu dựa vào những container ấy.")),
 dict(k='bars', anh=HCM, cap=('10 THÁNG: GỖ SANG MỸ GIẢM 3%', 'SANG TRUNG QUỐC TĂNG 36,6%'), cols=CR, moc=True,
      top='% THAY ĐỔI XUẤT KHẨU GỖ 10 THÁNG 2026 SO CÙNG KỲ · TẠP CHÍ KINH TẾ TÀI CHÍNH 27/11/2026',
      bars=[('Sang Mỹ', -3, R_, 'giảm 3%'), ('Sang Nhật Bản', 7.1, V_, 'tăng 7,1%'), ('Sang Trung Quốc', 36.6, G_, 'tăng 36,6%')],
      say=("Và đây là điều Khoa không ngờ. Mười tháng, phần gỗ bán sang Mỹ lại giảm ba phần trăm so với cùng kỳ, trong khi sang Trung Quốc tăng hơn ba mươi sáu phần trăm. "
           "Tức là trước cả tin ba mươi lăm phần trăm, đơn Mỹ của ngành gỗ đã chậm lại.")),
 D3('pk', KHOA, TRAM, 'TỐI THỨ NĂM 3/12 · PHÒNG TRỌ', ('"GỖ ĐI MỸ ĐANG CHẬM', 'MÀ XƯỞNG VẪN TĂNG CA?"'),
    ("Khoa đưa điện thoại cho Trâm: gỗ đi Mỹ đang chậm mà xưởng anh vẫn tăng ca. Trâm nói: thì người ta chạy hàng trước Tết. "
     "Rồi chị gấp tờ giấy ghi tiền hàng lại, chưa dám gọi mối.")),
 # ---- Chương 4
 dict(k='call', ch='Chương 4 – Lần trước: tháng 4 năm 2025', cap=('"NĂM NGOÁI NGHE 46%', 'CẢ TỔ HẾT HỒN"'), cols=CC, moc=True, call=dict(ten='Chị Hằng (tổ trưởng)', phu='Đang gọi', mau=V_, loi=[
        'Em nhớ tháng 4 năm ngoái không?', 'Nghe 46% cả tổ hết hồn', 'Mấy tuần liền không ai dám nghỉ']),
      say=("Thứ Bảy, chị Hằng gọi, nhắc tháng tư năm ngoái: nghe Mỹ công bố thuế bốn mươi sáu phần trăm, cả tổ hết hồn, không ai dám xin nghỉ.")),
 dict(k='giay', cap=('BÌNH DƯƠNG, 3 NGÀY SAU TIN', '273 ĐƠN BỊ HỦY, TẠM DỪNG'), cols=CR, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC: BÌNH DƯƠNG, THÁNG 4/2025', so='SGGP 21/5/2025', dau='LẦN TRƯỚC', dieu=[
        ('Bình Dương', 'KHOẢNG NỬA KIM NGẠCH GỖ'), ('5 đến 8/4/2025, ở Bình Dương', '273 ĐƠN HỦY HOẶC TẠM DỪNG'), ('Hiệp hội gỗ địa phương', 'CHỊU NỔI CAO NHẤT 10%'), ('Sau đó', 'HOÃN 90 NGÀY PHẦN TRÊN 10%')]),
      say=("Bình Dương làm ra khoảng một nửa kim ngạch gỗ cả nước. Chỉ ba ngày sau tin thuế, riêng ở Bình Dương, hai trăm bảy mươi ba đơn hàng bị khách Mỹ hủy hoặc tạm dừng, nhiều đơn là đồ gỗ. "
           "Hiệp hội gỗ ở đây ước ngành chịu nổi cao nhất khoảng mười phần trăm. Sau đó Mỹ hoãn chín mươi ngày phần thuế cao hơn, giữ mức mười phần trăm.")),
 dict(k='bars', anh=HCM, cap=('CÔNG BỐ 46%', 'CHỐT LẠI 20%'), cols=CC, moc=True,
      top='THUẾ ĐỐI ỨNG CỦA MỸ VỚI HÀNG VIỆT NAM NĂM 2025 · VNEXPRESS 1/8/2025',
      bars=[('Công bố 4/2025', 46, R_, '46%'), ('Chốt 8/2025', 20, V_, '20%')],
      say=("Sau đàm phán, đầu tháng tám, Bộ Công Thương thông báo mức thuế giảm từ bốn mươi sáu xuống hai mươi phần trăm.")),
 dict(k='giay', short=True, cap=('NĂM 2025 GỖ SANG MỸ', 'VẪN TĂNG 4,4%'), cols=CC, moc=True, giay=dict(
        tieu_de='KẾT QUẢ CẢ NĂM 2025', so='Bộ Nông nghiệp và Môi trường 13/1/2026', dau='LẦN TRƯỚC', dieu=[
        ('Gỗ cả năm 2025', '17,2 TỶ USD'), ('Sang Mỹ', '9,46 TỶ, TĂNG 4,4%'), ('Mỹ chiếm', '55%')]),
      say=("Cả năm hai nghìn không trăm hai mươi lăm, gỗ sang Mỹ vẫn tăng bốn phẩy bốn phần trăm. Nhưng những tuần hoảng loạn đầu, người thợ nếm trước.")),
 dict(k='checklist', anh=HCM, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: mức đầu cao, còn đàm phán', V_), ('Giống: gỗ dựa vào khách Mỹ', V_), ('Khác: lần này điều trần trước', G_), ('Khác: đã sẵn thuế 12,5% đang áp', R_)],
      say=("So với lần trước, hai điểm giống. Mức công bố ban đầu cao, kèm cửa đàm phán. Và ngành gỗ vẫn dựa vào khách Mỹ, khoảng một nửa kim ngạch. "
           "Hai điểm khác. Lần trước Mỹ công bố mức thuế rồi mới hoãn để đàm phán, lần này có điều trần công khai trước khi quyết. "
           "Và lần trước hàng Việt chưa chịu khoản thuế thêm chung nào, lần này nhiều món đã sẵn mười hai phẩy năm phần trăm.")),
 # ---- Chương 5
 D3('vp', HUY, KHOA, 'CHIỀU THỨ HAI · VĂN PHÒNG', ('"XƯỞNG EM CÓ SAO', 'KHÔNG ANH?"'),
    ("Chiều thứ Hai, Khoa ghé văn phòng em hỏi: xưởng em có sao không anh? Em không đoán Mỹ chốt mức nào, nhưng cứ ghép ba chi tiết."), ch='Chương 5 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', HUY, KHOA, 'CHI TIẾT 1 · TỜ THÔNG BÁO', ('CHI TIẾT 1: ĐƠN TỦ BẾP', 'THUẾ NGÀNH RIÊNG 25%'),
    ("Chi tiết một, tờ thông báo ghi tăng ca để chạy đơn tủ bếp khách Mỹ. Một số đồ gỗ như tủ bếp, ghế bọc nệm đang chịu thuế ngành riêng của Mỹ, hai mươi lăm phần trăm. "
     "Hàng đã chịu khoản này thì được miễn khoản mười hai phẩy năm phần trăm, nên với tủ bếp, chuyện đáng lo là mức hai mươi lăm phần trăm và mốc một tháng một."), nguoc=True),
 D3('vp', HUY, ('hung', 'noi', 'relief'), 'CHI TIẾT 1 · MỐC GẦN HƠN', ('TỪ 1/1/2027: TỦ BẾP CÓ THỂ 50%', 'GHẾ BỌC NỆM CÓ THỂ 30%'),
    ("Với tủ bếp, mốc gần hơn không phải tháng ba. Hồi đầu năm, Mỹ đã lùi kế hoạch tăng thuế nhóm hàng này sang ngày một tháng một năm hai nghìn không trăm hai mươi bảy. Theo kế hoạch ấy, tủ bếp có thể lên năm mươi phần trăm, ghế bọc nệm ba mươi phần trăm. "
     "Hoãn tăng, chứ không phải bỏ. Tới ngày sáu tháng mười hai, em chưa thấy tin mới về mốc ấy. Mốc một tháng một đó là điều Khoa nên hỏi chị Hằng.")),
 D3('vp', HUY, KHOA, 'CHI TIẾT 2 · CON TEM TRÊN THÙNG', ('CHI TIẾT 2: CON TEM MÃ HÀNG', 'THUẾ TÍNH THEO TỪNG MÃ'),
    ("Chi tiết hai, con tem trên thùng giường gỗ. Trên tem có mã hàng. Thuế Mỹ không tính theo tên ngành, mà theo từng mã hàng. "
     "Giường gỗ không nằm trong nhóm tủ bếp, ghế bọc nệm em vừa kể, nên phải tra mã."), nguoc=True),
 D3('vp', HUY, ('hung', 'noi', 'relief'), 'CHI TIẾT 2 · HAI DANH SÁCH MIỄN', ('ĐỀ XUẤT MỚI: MIỄN 2.121 MÃ', 'KHOẢN 12,5%: DANH SÁCH RIÊNG'),
    ("Có hai danh sách miễn khác nhau. Khoản đang áp có danh sách riêng, trong đó có nhóm sản phẩm gỗ. "
     "Với mức trần mới, Mỹ đang đề xuất miễn hai nghìn một trăm hai mươi mốt mã hàng, chưa chốt. Khoa nên hỏi mã giường nằm ở danh sách nào.")),
 D3('vp', HUY, KHOA, 'CHI TIẾT 3 · CUỐN SỔ GHI NỢ', ('CHI TIẾT 3: CUỐN SỔ GHI NỢ', 'NGÀNH GỖ: KHOẢNG 1 TRIỆU NGƯỜI'),
    ("Chi tiết ba, cuốn sổ ghi nợ ở tiệm Trâm. Khách mua chịu là công nhân, trả nợ bằng lương xưởng. Theo VCCI, ngành gỗ tạo việc làm cho khoảng một triệu người. "
     "Đơn Mỹ chậm thì không chỉ phiếu lương của Khoa mỏng đi, mà phần hàng Tết Trâm bán chịu cũng dễ thành nợ khó đòi."), nguoc=True),
 dict(k='checklist', anh=HCM, cap=('LỜI GIẢI', 'HỎI ĐÚNG MÃ, ĐO ĐÚNG PHẦN DÍNH'), cols=CC, moc=True,
      items=[('Tủ bếp: hỏi mốc 1/1/2027', V_), ('Giường: tra mã, xem danh sách', V_), ('Tiền tạp hoá cũng dính đơn Mỹ', V_)],
      say=("Ghép lại, câu hỏi đúng không phải thuế cuối cùng bao nhiêu, mà là phần nào trong thu nhập nhà mình thật sự dính vào đơn hàng Mỹ, và mốc nào gần nhất.")),
 # ---- Chương 6
 dict(k='cards', ch='Chương 6 – Ba con đường cho nhà anh Khoa', anh=HCM, cap=('3 CON ĐƯỜNG', 'CHO 15 TRIỆU HÀNG TẾT'), cols=CC, moc=True,
      cards=[('NHẬP ĐỦ 15 TRIỆU', 'Bán chịu như mọi năm', 'Đơn chậm là kẹt nợ'), ('NHẬP HAI ĐỢT', 'Đợt sau tùy tin tháng 1', 'Có thể thiếu hàng'), ('KHÔNG BÁN CHỊU', 'Chỉ bán tiền mặt', 'Mất khách quen')],
      say=("Ba con đường cho mười lăm triệu hàng Tết. Một, nhập đủ, bán chịu như mọi năm, đơn chậm là kẹt nợ. "
           "Hai, nhập hai đợt, có thể thiếu hàng. Ba, không bán chịu, dễ mất khách quen. Em không chọn thay.")),
 dict(k='chat', cap=('"CHỊ ƠI, MÃ HÀNG GIƯỜNG', 'CÓ ĐƯỢC MIỄN KHÔNG?"'), cols=CC, moc=True, chat=dict(ten='Chị Hằng (tổ trưởng)', tv='Đang hoạt động', gio='20:45', mau=G_, msgs=[
        ('me', 'Chị ơi, mã hàng giường xưởng mình có trong danh sách miễn không?'),
        ('me', 'Đơn tủ bếp sau 1/1 còn chạy không chị? Tháng 1 có tăng ca chị báo em'),
        ('Chị Hằng (tổ trưởng)', 'Để chị hỏi phòng xuất nhập khẩu rồi báo em')]),
      say=("Tối thứ Năm, Khoa nhắn chị Hằng: mã hàng giường của xưởng có trong danh sách miễn không chị? Đơn tủ bếp sau mùng một tháng một còn chạy không? "
           "Chị Hằng trả lời: để chị hỏi phòng xuất nhập khẩu rồi báo em.")),
 dict(k='giay', cap=('KẾ HOẠCH CỦA NHÀ KHOA', 'NHẬP HÀNG TẾT HAI ĐỢT'), cols=CC, moc=True, giay=dict(
        tieu_de='KẾ HOẠCH ĐẾN THÁNG 3/2027 (VÍ DỤ GIẢ ĐỊNH)', so='Không phải tư vấn đầu tư · em tự tính', dau='VÍ DỤ', dieu=[
        ('Hàng Tết', 'ĐỢT 1 8 TRIỆU, ĐỢT 2 TÙY TIN'), ('Sổ ghi nợ', 'KHÔNG CHO NỢ QUÁ 1 THÁNG'), ('Tiền tăng ca', 'GỬI RIÊNG, KHÔNG ĐỤNG'), ('Mốc xem lại', '1/1 VÀ SAU QUYẾT ĐỊNH CỦA MỸ')]),
      say=("Hai vợ chồng chọn nhập đợt đầu tám triệu, đợt sau tùy tin đầu tháng một. Sổ ghi nợ không cho ai nợ quá một tháng. Tiền tăng ca gửi riêng.")),
 D3('pk', TRAM_S, KHOA_S, 'TỐI THỨ NĂM · PHÒNG TRỌ', ('CHƯA BIẾT MỸ CHỐT BAO NHIÊU', 'NHƯNG BIẾT NHÀ MÌNH DÍNH BAO'),
    ("Trâm cười: chưa biết Mỹ chốt bao nhiêu, nhưng giờ biết nhà mình dính vào đó bao nhiêu rồi.")),
 dict(k='giay', ch='Phép thử cho nhà mình', cap=('THU NHẬP NHÀ MÌNH', 'DÍNH ĐƠN MỸ BAO NHIÊU %?'), cols=CC, moc=True, giay=dict(
        tieu_de='PHÉP THỬ 5 PHÚT: BA BƯỚC', so='Tỷ lệ đơn Mỹ: hỏi tổ trưởng hoặc phòng nhân sự', dau='VÍ DỤ', dieu=[
        ('Bước 1', 'CỘNG MỌI KHOẢN THU NHẬP'), ('Bước 2', 'KHOẢN NÀO TỪ XƯỞNG CÓ ĐƠN MỸ'), ('Bước 3', 'NHÂN TỶ LỆ ĐƠN MỸ, CHIA TỔNG')]),
      say=("Phép thử cho nhà anh chị. Cộng mọi khoản thu nhập. Lấy các khoản đến từ xưởng có đơn Mỹ, cả lương, vì cắt người là mất cả lương, và tiền bán hàng cho công nhân xưởng ấy. Nhân tỷ lệ đơn Mỹ, chia cho tổng.")),
 dict(k='checklist', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'THU NHẬP DÍNH ĐƠN MỸ?'), cols=CC, moc=True,
      items=[('A. Dưới 20%', G_), ('B. Từ 20% đến 50%', V_), ('C. Trên 50%', R_)],
      say=("A, dưới hai mươi phần trăm. B, từ hai mươi đến năm mươi phần trăm. C, trên năm mươi phần trăm. Mốc em tự đặt để soi. "
           "Nhà Khoa, với số giả định, khoảng sáu mươi phần trăm, tức C. Nhà ở nhóm C có thể tham khảo cách Trâm: nhập hàng hai đợt, không cho nợ dài.")),
 dict(k='checklist', anh=HCM, cap=('3 ĐIỀU NÊN THEO DÕI', 'ĐẾN THÁNG 3/2027'), cols=CC, moc=True,
      items=[('Mốc thuế tủ bếp 1/1/2027', V_), ('Điều trần từ 25/1/2027', V_), ('Số gỗ sang Mỹ mỗi tháng', V_)],
      say=("Ba điều nên theo dõi. Một, mốc thuế tủ bếp ngày một tháng một. Hai, buổi điều trần từ hai mươi lăm tháng một. Ba, số gỗ sang Mỹ mỗi tháng.")),
 D3('cf', KHOA_S, TRAM_S, 'KẾT · TIỆM TẠP HOÁ CỦA TRÂM', ('THUẾ BAO NHIÊU, MỸ CHỐT', 'TIỀN NHÀ MÌNH, MÌNH TÍNH'),
    ("Sáng thứ Bảy, Khoa ghé tiệm trước giờ vào ca. Trâm vừa nhận đợt hàng Tết đầu tiên, khép cuốn sổ ghi nợ, nói nhỏ: thuế bao nhiêu thì Mỹ chốt, còn tiền nhà mình thì nhà mình tính."), ch='Kết'),
 dict(k='cards', anh=HCM, cap=('THUẾ MỸ, XUẤT KHẨU, VĨ MÔ', 'EM CẬP NHẬT MỖI NGÀY'), cols=CC, moc=True,
      cards=[('Trên web', 'Thuế Mỹ, xuất khẩu, vĩ mô', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Cần tính cùng?', 'Zalo 0365.188.286', 'Em tính cùng anh chị')],
      say=("Tin thuế Mỹ, em cập nhật mỗi ngày trên web chứng khoán Huy Nguyễn chấm com. Cần tính thử, anh chị nhắn Zalo cho em.")),
 dict(k='end', cap=('A, B HAY C?', 'THU NHẬP DÍNH ĐƠN MỸ BAO %?'), cols=CC,
      say=("Thu nhập nhà anh chị đang dính vào đơn hàng Mỹ bao nhiêu phần trăm? A, dưới hai mươi phần trăm. B, từ hai mươi đến năm mươi phần trăm. Hay C, trên năm mươi phần trăm? "
           "Nhà nào ở C, anh chị kể em nghe nhà anh chị làm ngành gì nhé.")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Mỹ Đề Xuất Thuế Tới 35%, Đơn Tủ Bếp Còn Tăng Ca?'
MT = ("Nhiều mặt hàng Việt Nam sang Mỹ đang chịu thêm 12,5% thuế (từ 24/7/2026), và tối 25/11/2026 Mỹ đề xuất mức trần tới 35% – Mỹ cho biết sẽ tính trừ khoản cùng loại đang áp, cách tính cụ thể chưa công bố. Riêng một số đồ gỗ như tủ bếp, ghế bọc nệm đang chịu thuế ngành riêng 25% (Mục 232), kế hoạch tăng lùi tới 1/1/2027. Tin có thật, nhưng mới là ĐỀ XUẤT, chưa có hiệu lực: điều trần từ 25/1/2027, quyết định cuối sớm nhất tháng 2, muộn nhất 11/3/2027. "
      "Anh Khoa, 36 tuổi, thợ xưởng giường và tủ bếp ở Bình Dương cũ; vợ là chị Trâm bán tạp hoá cạnh khu trọ, định nhập 15 triệu hàng Tết; tổ trưởng chị Hằng vẫn thông báo tăng ca tháng 12. Thu nhập nhà Khoa dính vào đơn hàng Mỹ bao nhiêu? Ba chi tiết, một lần trước (tháng 4/2025) và một phép thử 5 phút. "
      "Anh Khoa, chị Trâm, chị Hằng là nhân vật hư cấu; số liệu là thật. Phiếu lương, thu nhập tiệm, tỷ lệ đơn Mỹ của xưởng là ví dụ giả định. Video không dự đoán mức thuế cuối cùng, không khuyến nghị mua bán.\n\n"
      "Nguồn số liệu:\n"
      "• USTR (Văn phòng Đại diện Thương mại Mỹ), thông cáo 25/11/2026 (14 cuộc điều tra Điều 301 về dư thừa công suất): Việt Nam tới 35%, tính trừ các khoản thuế Điều 301 đang áp (net of existing Section 301 tariffs); có thể 20% nếu đạt thoả thuận thương mại đối ứng; Ấn Độ tới 25%; Bangladesh, Campuchia, Indonesia, Malaysia, Thái Lan tới 18%. Em đối chiếu: 35% là mức trần cao nhất trong 14 nền kinh tế của đề xuất này (mỗi nước còn chịu các khoản thuế cũ khác nhau nên không so thẳng)\n"
      "• Báo Văn hóa 25/11/2026, VietNamNet 26/11/2026, VCCI 27/11/2026: mới là đề xuất, chưa có hiệu lực; điều trần từ 25/1/2027; quyết định cuối sớm nhất 2/2027, muộn nhất 11/3/2027; có thể giảm còn 20% nếu đạt hiệp định; đề xuất miễn 2.121 mặt hàng (mã HS 8 số) cho mức mới; Bộ Công Thương tham gia điều trần, đẩy nhanh đàm phán\n"
      "• Trung tâm WTO (VCCI) 27/7/2026, VnEconomy 27/7/2026: thuế Điều 301 (lao động cưỡng bức) từ 24/7/2026, Việt Nam 12,5%; 45–50% kim ngạch sang Mỹ (chủ yếu điện tử, công nghệ cao) ngoài phạm vi; danh sách miễn riêng của khoản này bổ sung 471 nhóm (có sản phẩm gỗ); hàng chịu thuế Mục 232 được miễn khoản này; ngành gỗ không được loại trừ chung\n"
      "• VnEconomy 3/1/2026, Tuổi Trẻ 2/1/2026: thuế Mục 232 với gỗ – 10% gỗ nguyên liệu, 25% hàng chế biến sâu; kế hoạch tăng (30%, 50%) với ghế bọc nệm, tủ bếp, tủ phòng tắm lùi từ 1/1/2026 sang 1/1/2027 (hoãn tăng, không phải hoãn áp); CafeBiz (theo VTC) 28/2/2026: lộ trình cũ ‘thuế tủ bếp, bàn trang điểm có thể lên tới 50%, còn đồ nội thất bọc nệm khoảng 30%’. Tới 6/12/2026 em chưa thấy tin mới về mốc này\n"
      "• Thời báo Tài chính Việt Nam 3/12/2026: 11 tháng 2026 xuất khẩu 564,68 tỷ USD; sang Hoa Kỳ 179,03 tỷ USD (thị trường lớn nhất)\n"
      "• Tạp chí Kinh tế Tài chính 27/11/2026: 10 tháng 2026 gỗ và sản phẩm gỗ sang Mỹ gần 7,58 tỷ USD, giảm 3%; sang Trung Quốc gần 2,2 tỷ USD, tăng 36,6%; Nhật Bản gần 1,89 tỷ USD, tăng 7,1%. VnEconomy 3/12/2026: Hoa Kỳ chiếm 50,5% xuất khẩu gỗ (khoảng một nửa)\n"
      "• VCCI 25/9/2026: ngành gỗ tạo việc làm cho khoảng một triệu người\n"
      "• Lần trước – VnExpress 1/8/2025: thuế đối ứng của Mỹ với Việt Nam giảm từ 46% xuống 20%; SGGP 21/5/2025: Bình Dương chiếm khoảng một nửa kim ngạch gỗ; từ 5–8/4/2025, riêng Bình Dương có 273 đơn hàng bị khách Mỹ hủy hoặc tạm dừng, nhiều đơn ngành gỗ; Hiệp hội Chế biến gỗ Bình Dương ước mức thuế cao nhất ngành chịu được là 10%; Mỹ tạm hoãn 90 ngày phần thuế cao hơn, áp 10%; Bộ NN&MT 13/1/2026: năm 2025 gỗ 17,2 tỷ USD, sang Mỹ 9,46 tỷ USD (+4,4%), chiếm 55%\n"
      "• Em tự tính: 179,03/564,68 ≈ 31,7% (gần 32%); 7,58 tỷ USD / 304 ngày (1–10/2026) ≈ 25 triệu USD mỗi ngày. Nhà Khoa (giả định): lương 7,5 triệu + tăng ca 2,5 triệu = 10 triệu; xưởng khoảng 70% đơn Mỹ; Trâm lãi khoảng 6 triệu, khoảng 4 triệu từ khách là công nhân xưởng → (10 x 70% + 4 x 70%)/16 ≈ 61%, nhóm C. Tính cả lương vì nếu cắt người thì mất cả lương. Mốc A/B/C (20%, 50%) là mốc tự đặt để soi.\n\n"
      "Thuế Mỹ, xuất khẩu, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Muốn tính thử thu nhập nhà mình: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-13', gio_goi_y='12:00', gio='12:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Dùng được tới trước 1/1/2027 (mốc thuế tủ bếp) và quyết định cuối của Mỹ; có tin mới phải sửa cảnh trạng thái',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['thuế Mỹ 35%', 'Mỹ đề xuất thuế Việt Nam', 'thuế 12,5% hàng Việt', 'Điều 301', 'thuế gỗ Mục 232', 'xuất khẩu sang Mỹ 2026', 'xuất khẩu gỗ 2026', 'công nhân đồ gỗ', 'tăng ca', 'chứng khoán Huy Nguyễn'],
    bia_hook=['35% HAY 20%?', 'MỸ CHƯA CHỐT'], badge='THUẾ MỸ VỚI HÀNG VIỆT', bia_anh=HCM,
    bia_hook_b=['10 THÁNG GỖ', 'ĐI MỸ GIẢM 3%'], badge_b='XUẤT KHẨU GỖ SANG MỸ',
    bia_hook_c=['179 TỶ USD', 'NHÀ MÌNH DÍNH?'], badge_c='XUẤT SANG MỸ 11 THÁNG',
    reel_hook='MỸ ĐỀ XUẤT TỚI 35%|ĐƠN TỦ BẾP CÒN TĂNG CA???',
    fb_post=("Mỹ đề xuất thuế trần tới 35% với hàng Việt Nam (USTR 25/11/2026) – tin có thật nhưng mới là đề xuất; Mỹ sẽ tính trừ khoản 12,5% cùng loại đang áp, cách tính chưa công bố: điều trần từ 25/1/2027, quyết định cuối chậm nhất 11/3/2027.\n"
             "👉 11 tháng 2026 xuất khẩu sang Mỹ 179 tỷ USD\n👉 10 tháng, gỗ sang Mỹ gần 7,58 tỷ USD, giảm 3%\n"
             "Thu nhập nhà anh chị đang dính vào đơn hàng Mỹ bao nhiêu phần trăm?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: THUẾ MỸ 12,5%% LÊN TỚI 35%%? – THỢ GỖ (NV1 6/12/2026). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%%' % (100 * t3 / tong, n3, 100 * tp / tong))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
