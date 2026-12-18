# -*- coding: utf-8 -*-
# NV1 19/12/2026 – VIDEO DÀI kênh chính "Lãi Tiết Kiệm Cuối Năm: Chạm 10% Hay Vẫn 5,4%?" (KEY CH2012LS, lô 20261219_0101, đăng Chủ nhật 20/12/2026 07:00)
# KIỂM TRƯỚC (đề yêu cầu): báo tháng 12/2026 KHÔNG cho thấy "đua tăng lãi". Thực tế: trái chiều, nhiều nơi GIẢM sau khi hết chương trình cộng lãi 30/11; nhóm quốc doanh đi ngang 5,4% (12 tháng, tại quầy).
# Nguồn (đã mở trang gốc 19/12/2026):
#  - Thương Gia (thuonggiaonline.vn) 8/12/2026 12:23: lãi huy động tháng 12 "trái chiều"; nhiều NH kết thúc cộng lãi từ 30/11, giảm 0,1–3,1 điểm % ở kỳ hạn 6–24 tháng;
#    niêm yết cao nhất (không tính cộng lãi) 12 tháng 7%; mức 10%/năm kỳ hạn 12–13 tháng chỉ khi gửi tại quầy từ 2.000 tỷ đồng (một NH); 9% từ 500 tỷ; các mức từ 9% trở lên
#    chủ yếu có điều kiện số tiền, khách hàng mới hoặc chỉ tháng đầu.
#  - VietnamBiz 18/12/2026 10:58: nhóm quốc doanh tại quầy 18/12: 12 tháng 5,4% (cả 4), 6 tháng 3,0–3,5%; mặt bằng "đồng loạt đi ngang".
#  - Báo Nghệ An 2/12/2026: online 12 tháng quốc doanh 5,4–6,8% (VietnamBiz 17/12 ghi khác nơi nào 6,8 => chỉ nói 'có nơi'). Báo Pháp luật 13/12/2026: cao phổ biến 7,3% (12–24 th), 10% cần 2.000 tỷ.
#  - Ngôi Sao 18/12/2026 07:04: một NH vừa giảm 0,5 điểm % kỳ hạn 15–60 tháng; Sacombank chia mức theo số dư (không nêu tên trong phim).
#  - VnExpress 17/12/2025: nhóm quốc doanh lần đầu đồng loạt tăng lãi sau gần 1 năm, khoảng 0,5 điểm; 12 tháng tại quầy lên 5,2%; lý do yếu tố mùa vụ, nhu cầu giải ngân cuối năm
#    (TS Nguyễn Hữu Huân – ĐH Kinh tế TP.HCM). VietnamBiz 15/12/2025: trước đó 12 tháng quốc doanh 4,6–4,7%.
#  - Báo Đấu thầu 2/12/2026 (Phó Thống đốc NHNN, họp báo Chính phủ 2/12): đến 20/11/2026 tín dụng 21,1 triệu tỷ, tăng 13,63% so cuối 2025; huy động 20,04 triệu tỷ, tăng 13,46%;
#    cuối năm theo mùa vụ nhu cầu thanh toán, chi trả, nộp thuế tăng; NHNN hoán đổi ngoại tệ 6 tháng 2 tỷ USD (gần 50 nghìn tỷ) hỗ trợ vốn tháng cuối năm 2026 – đầu 2027.
#  - Báo Pháp luật (doanhnhan.baophapluat.vn) 22/11/2026: Chỉ thị 40/CT-TTg ngày 21/11/2026 yêu cầu NHNN chỉ đạo TCTD tiết giảm chi phí để xem xét giảm mặt bằng lãi suất CHO VAY (không nói lãi huy động).
#  - VnEconomy 3/12/2026: CPI 11/2026 so cùng kỳ +3,14%; so 12/2025 +2,94%; bình quân 11 tháng +4,44%.
#  - Lần trước: Thương Gia 6/12/2022: quốc doanh 12 tháng 7,4%; nhiều NH khác 9,1–9,95%; trên 10% thường kèm điều kiện số tiền lớn (100–500 tỷ) hoặc khuyến mại.
#    VietnamFinance 10/2/2023: đỉnh lãi huy động 11/2022, đầu 2023 giảm 0,5–2 điểm. Vietstock 10/11/2023: Vietcombank 12 tháng còn 5%, 3 NH quốc doanh còn lại 5,3%.
# Em tự tính: 500 tr x 5,2% = 26 tr/năm; x 5,4% = 27 tr; chênh 1 tr/năm = 83 nghìn/tháng; 27/12 = 2,25 tr/tháng; 2.000 tỷ / 500 tr = 4.000 lần;
#   lãi thật xấp xỉ = lãi sổ − CPI: 5,2 − 3,14 = 2,06 điểm (theo CPI 11/2026 so cùng kỳ); 5,2 − 4,44 = 0,76 (theo CPI bình quân 11 tháng);
#   so mức niêm yết 7%: 500 x 7% = 35 tr/năm (chưa kể điều kiện); 5,4 − 5,2 = 0,2 điểm.
# Chị Mai (56 tuổi, công nhân dệt về hưu, Nam Định), con trai Nam (30, kế toán ở Hà Nội), Lâm (bạn Nam) là nhân vật hư cấu; sổ 500 triệu mở 29/12/2025 lãi 5,2% là giả định khớp mức quốc doanh sau 17/12/2025.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261219_0101'
KEY = 'CH2012LS'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

MAI = 'thuyto'; NAM = 'quang'; LAM = 'lam'
S = [
 dict(k='noti', ch='Mở đầu', cap=('VIDEO RAO "LÃI CHẠM 10%"', 'SỔ 500 TRIỆU SẮP ĐÁO HẠN'), cols=CR, noti=dict(gio='07:40', ngay='Thứ Sáu 18/12', items=[
        ('Video', 'Kênh lạ', '"Lãi suất ngân hàng chạm 10%, gửi ngay kẻo lỡ"', R_),
        ('Lịch', 'Nhắc việc', 'Thứ Ba 29/12: sổ tiết kiệm 500 triệu đáo hạn', V_)]),
      say=("Sổ tiết kiệm nhà anh chị đáo hạn cuối năm nay, lãi mới thật ra tăng được bao nhiêu? "
           "Sáng thứ Sáu ở Nam Định, chị Mai, năm mươi sáu tuổi, công nhân dệt về hưu, xem một video: lãi suất ngân hàng chạm mười phần trăm, gửi ngay kẻo lỡ. "
           "Thứ Ba tuần sau, sổ năm trăm triệu của chị đáo hạn. Đáo hạn là ngày sổ hết kỳ, được rút hoặc gửi tiếp.")),
 D3('nh', (MAI, 'dienthoai', 'worried'), None, 'SÁNG THỨ SÁU · QUẦY GIAO DỊCH', ('"VIDEO BẢO MƯỜI PHẦN TRĂM', 'SAO BẢNG GHI KHÁC HẢ CHÁU?"'),
    ("Chị Mai ra quầy ngân hàng gần nhà, nơi chị gửi sổ năm ngoái, hỏi trước cho chắc. Chị mở cuốn sổ cũ, ngày in ở góc trên, rồi giơ điện thoại đang dừng ở video, góc dưới có một dấu sao nhỏ. "
     "Một tờ hóa đơn đi chợ kẹp trong sổ rơi ra, chị nhặt lên. "
     "Cô nhân viên chỉ bảng lãi: kỳ hạn mười hai tháng, năm phẩy bốn phần trăm. Chị hỏi: video bảo mười phần trăm, sao bảng ghi khác hả cháu?"), nv=True),
 dict(k='bignum', short=True, anh=HN, cap=('QUỐC DOANH, 12 THÁNG, TẠI QUẦY', 'NGÀY 18/12: 5,4%'), cols=CR,
      value=5.4, fmt='{:.1f}', unit='%', top='LÃI TIẾT KIỆM 12 THÁNG TẠI QUẦY · NHÓM NGÂN HÀNG QUỐC DOANH · 18/12/2026',
      sub='Tại quầy: VietnamBiz 18/12/2026 · Gửi trực tuyến: có nơi 6,8% (Báo Nghệ An 2/12/2026)', col=V_,
      say=("Và đây là cú lật. Nhóm quốc doanh là bốn ngân hàng lớn do Nhà nước nắm phần chi phối. Niêm yết là mức ghi công khai trên bảng. "
           "Tại quầy, cả bốn ngân hàng quốc doanh cùng năm phẩy bốn phần trăm. Gửi trên ứng dụng thì có nơi trả sáu phẩy tám phần trăm. "
           "Còn mười phần trăm thì không nằm trên bảng nào ở đây. Cuối phim có phép thử năm phút cho sổ nhà anh chị.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Ngày in trên sổ cũ chị Mai', V_), ('2. Dấu sao nhỏ dưới chữ 10%', V_), ('3. Tờ hóa đơn chợ kẹp trong sổ', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, ngày in trên cuốn sổ cũ của chị Mai. "
           "Hai, dấu sao nhỏ ở góc video mười phần trăm. Ba, tờ hóa đơn đi chợ kẹp trong sổ.")),
 # ---- Chương 1
 dict(k='chat', ch='Chương 1 – Lãi cuối năm đang tăng hay giảm?', cap=('"QUẦY GHI 5,4 CON Ạ', 'MÀ VIDEO BẢO 10"'), cols=CC, moc=True, chat=dict(ten='Nam', tv='Đang hoạt động', gio='09:30', mau=G_, msgs=[
        ('me', 'Quầy ghi 5,4 con ạ, mà video bảo 10'),
        ('Nam', 'Mẹ chưa ký gì nhé, trưa con tra'),
        ('me', 'Ừ, còn mười ngày nữa mới đến hạn')]),
      say=("Chị nhắn cho con trai là Nam, ba mươi tuổi, làm kế toán ở Hà Nội: quầy ghi năm phẩy bốn, mà video bảo mười. "
           "Nam dặn mẹ chưa ký gì, trưa anh tra.")),
 dict(k='giay', cap=('THÁNG 12/2026: TRÁI CHIỀU', 'NHIỀU NƠI VỪA GIẢM LÃI'), cols=CR, moc=True, giay=dict(
        tieu_de='LÃI TIẾT KIỆM ĐẦU THÁNG 12/2026', so='Tóm tắt theo Thương Gia 8/12/2026 · Báo Pháp luật 13/12/2026', dau='TIN THẬT', dieu=[
        ('Xu hướng tháng 12', 'TRÁI CHIỀU'), ('Hết chương trình cộng lãi từ 30/11', 'NHIỀU NƠI GIẢM LÃI'), ('Mức cao phổ biến, 12 đến 24 tháng', '7% ĐẾN 7,3%')]),
      say=("Trưa thứ Sáu, Nam mở báo. Theo báo Thương Gia ngày tám tháng Mười Hai, lãi tiết kiệm tháng này đi trái chiều. "
           "Nhiều ngân hàng hết chương trình cộng lãi từ ba mươi tháng Mười Một, tức khoản thưởng thêm lãi trong đợt khuyến mại, rồi hạ lãi xuống. "
           "Mức cao nhất phổ biến chỉ khoảng bảy phần trăm, không tính chương trình riêng.")),
 dict(k='noti', cap=('NGÀY 18/12', 'NHÓM QUỐC DOANH ĐI NGANG'), cols=CC, moc=True, noti=dict(gio='12:15', ngay='Thứ Sáu 18/12', items=[
        ('Tin tức', 'Tóm tắt theo VietnamBiz · 18/12/2026', 'Lãi nhóm ngân hàng quốc doanh đồng loạt đi ngang', V_),
        ('Tin tức', 'Tóm tắt theo Ngôi Sao · 18/12/2026', 'Một ngân hàng vừa giảm 0,5 điểm % kỳ hạn dài', R_)]),
      say=("Tin cùng ngày còn nói nhóm quốc doanh đi ngang, có nơi vừa giảm thêm ở kỳ hạn dài. "
           "Điều này nghĩa là gì với túi tiền anh chị? Cuối năm nay, chữ đua tăng lãi không đúng với phần lớn bảng lãi. Chỉ có vài nơi chạy chương trình riêng.")),
 D3('cf', (LAM, 'noi', 'smile'), (NAM, 'dienthoai', 'worried'), 'TRƯA THỨ SÁU · QUÁN CÀ PHÊ VỈA HÈ', ('"CUỐI NĂM NGÂN HÀNG', 'KHÔNG CẦN TIỀN À?"'),
    ("Ở quán cà phê vỉa hè gần cơ quan, Nam ngồi với Lâm, người học cùng lớp đại học, nay làm ở phòng nguồn vốn một ngân hàng. Nam hỏi: cuối năm ngân hàng không cần tiền à, sao không ai tăng lãi? "
     "Lâm cười: cần chứ, cuối năm người ta vay để nhập hàng, trả lương, nộp thuế. Nhưng muốn biết có thiếu tiền hay không thì phải nhìn hai con số, chứ không nhìn video.")),
 dict(k='giay', cap=('ĐẾN 20/11/2026', 'CHO VAY TĂNG NHỈNH HƠN TIỀN GỬI'), cols=CC, moc=True, giay=dict(
        tieu_de='TÍN DỤNG VÀ HUY ĐỘNG ĐẾN 20/11/2026', so='So với cuối 2025 · NHNN, theo Báo Đấu thầu 2/12/2026', dau='TIN THẬT', dieu=[
        ('Tín dụng (tiền cho vay)', 'TĂNG 13,63%'), ('Huy động (tiền nhận gửi, vay)', 'TĂNG 13,46%')]),
      say=("Lâm đưa bảng. Tín dụng là tiền ngân hàng cho vay, huy động là tiền ngân hàng nhận gửi và vay của người dân, doanh nghiệp. "
           "Phó Thống đốc Ngân hàng Nhà nước đưa số tính đến hai mươi tháng Mười Một. So với cuối năm ngoái, tín dụng tăng gần mười ba phẩy sáu phần trăm, huy động tăng gần mười ba phẩy năm phần trăm. "
           "Cho vay chạy nhanh hơn tiền gửi, nhưng chỉ nhỉnh hơn một chút.")),
 dict(k='noti', cap=('CUỐI NĂM CẦN VỐN', 'NHNN HỖ TRỢ THÊM VỐN'), cols=CC, moc=True, noti=dict(gio='12:40', ngay='Thứ Sáu 18/12', items=[
        ('Tin tức', 'Tóm tắt theo Báo Đấu thầu · 2/12/2026', 'NHNN hoán đổi ngoại tệ 2 tỷ USD hỗ trợ vốn tháng cuối năm', G_),
        ('Tin tức', 'Tóm tắt theo Báo Pháp luật · 22/11/2026', 'Chỉ thị 40: xem xét giảm mặt bằng lãi suất cho vay', V_)]),
      say=("Cũng theo báo, cuối năm nhu cầu thanh toán, chi trả tăng theo mùa, và Ngân hàng Nhà nước đã hỗ trợ thêm cho các ngân hàng khoảng năm mươi nghìn tỷ đồng vốn cho tháng cuối năm. "
           "Thêm nữa, Chỉ thị của Thủ tướng yêu cầu ngân hàng tiết giảm chi phí để xem xét giảm lãi cho vay. "
           "Em không suy ra lãi gửi sẽ đi đâu. Em chỉ ghi: tin tháng này không có chữ đua tăng.")),
 D3('cf', (LAM, 'noi', 'smile'), (NAM, 'noi', 'worried'), 'TRƯA THỨ SÁU · QUÁN CÀ PHÊ VỈA HÈ', ('"CÓ NĂM CUỐI NĂM', 'LÃI LÊN GẦN MƯỜI THẬT"'),
    ("Lâm kể thêm: có năm cuối năm lãi lên gần mười phần trăm thật. "
     "Nam ghi vào điện thoại: tìm lại năm ấy. Rồi anh mua vé xe, tối về Nam Định xem tận tay cuốn sổ của mẹ.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Lần trước: cuối năm 2022', cap=('CUỐI 2022: NƠI KHÁC 9% ĐẾN 9,95%', 'QUỐC DOANH 7,4%'), cols=CC, moc=True, giay=dict(
        tieu_de='LÃI 12 THÁNG · ĐẦU THÁNG 12/2022', so='Thương Gia 6/12/2022 · VietnamFinance 10/2/2023', dau='LẦN TRƯỚC', dieu=[
        ('Nhóm quốc doanh, 12 tháng', '7,4%'), ('Nhiều ngân hàng khác, 12 tháng', 'TỪ 9% ĐẾN 9,95%'), ('Đỉnh lãi (VietnamFinance)', 'THÁNG 11/2022')]),
      say=("Lần trước là cuối năm hai nghìn không trăm hai mươi hai. Theo báo Thương Gia đầu tháng Mười Hai năm ấy, nhóm quốc doanh trả bảy phẩy bốn phần trăm. "
           "Nhiều ngân hàng khác trả từ chín đến gần mười phần trăm.")),
 dict(k='bars', anh=HN, cap=('NĂM SAU LÃI XUỐNG NHANH', 'QUỐC DOANH, KỲ HẠN 12 THÁNG'), cols=CR, moc=True,
      top='LÃI 12 THÁNG TẠI QUẦY, %/NĂM · NHÓM QUỐC DOANH · THƯƠNG GIA 6/12/2022 · VIETSTOCK 10/11/2023 · VIETNAMBIZ 18/12/2026',
      bars=[('Tháng 12/2022', 7.4, R_, '7,4%'), ('Tháng 11/2023', 5.15, V_, 'từ 5% đến 5,3%'), ('Ngày 18/12/2026', 5.4, G_, '5,4%')],
      say=("Rồi năm sau, lãi giảm nhanh. Gần cuối năm ấy, nhóm quốc doanh chỉ còn từ năm đến năm phẩy ba phần trăm. "
           "Ai cuối năm trước đã gửi dài thì giữ được mức cao, còn ai chờ thì gặp mức thấp hơn.")),
 dict(k='call', cap=('"HỒI ẤY CÔ HÀNG XÓM', 'GỬI ĐƯỢC CHÍN PHẦN TRĂM"'), cols=CC, moc=True, call=dict(ten='Mẹ', phu='Đang gọi', mau=G_, loi=[
        'Hồi ấy cô hàng xóm gửi được chín phần trăm', 'Năm sau tái tục thì tụt hẳn', 'Mẹ sợ lỡ mất đợt lãi cao']),
      say=("Trên xe về, Nam gọi mẹ. Chị Mai nhớ hồi ấy cô hàng xóm gửi được chín phần trăm, năm sau đến hạn gửi tiếp thì lãi tụt hẳn. "
           "Chị bảo: mẹ sợ lỡ mất đợt lãi cao như thế.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: 4 nhà QD cùng một mức', V_), ('Giống: có nơi rao từ 10% trở lên', V_), ('Khác: QD 7,4% (2022), 5,4% nay', G_), ('Khác: nay nhiều nơi vừa giảm', R_)],
      say=("Hai điểm giống. Cả hai lần, bốn ngân hàng quốc doanh đều niêm yết cùng một mức cho kỳ hạn một năm. Và cuối năm đều có nơi rao từ mười phần trăm trở lên. "
           "Hai điểm khác. Mức chung của nhóm quốc doanh khi ấy là bảy phẩy bốn, nay tại quầy là năm phẩy bốn. "
           "Và năm ấy lãi vừa leo lên đỉnh, còn tháng này nhiều nơi vừa hạ lãi.")),
 D3('pk', (MAI, 'noi', 'worried'), (NAM, 'noi', 'smile'), 'TỐI THỨ SÁU · NHÀ CHỊ MAI', ('"SỔ NÀY MẸ GỬI', 'ĐÚNG HÔM NÀO?"'),
    ("Tối thứ Sáu, Nam về đến nhà. Chị Mai bày cuốn sổ, cái điện thoại và tờ hóa đơn chợ lên bàn, than tiền chợ tháng này lại nhích. "
     "Nam lật cuốn sổ, nhìn kỹ ngày in, rồi hỏi: sổ này mẹ gửi đúng hôm nào? "
     "Chị Mai chỉ nhớ là gần Tết dương lịch. Nam chụp lại cả ba thứ, hẹn sáng mai đưa mẹ đi hỏi.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (MAI, 'noi', 'worried'), 'SÁNG THỨ BẢY · VĂN PHÒNG', ('"LÃI TĂNG THẬT BAO NHIÊU', 'MẸ ĐƯỢC THÊM MẤY ĐỒNG?"'),
    ("Sáng thứ Bảy, hai mẹ con ghé văn phòng em. Chị Mai hỏi ba câu: lãi tăng thật bao nhiêu, mỗi tháng chị được thêm mấy đồng, và có đuổi kịp giá chợ không. "
     "Em bảo chị cứ ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (MAI, 'noi', 'worried'), 'CHI TIẾT 1 · NGÀY IN TRÊN SỔ', ('CHI TIẾT 1: SỔ MỞ 29/12/2025', 'LÃI CŨ ĐÃ LÀ 5,2%'),
    ("Chi tiết một, ngày in trên sổ: cuối tháng Mười Hai năm ngoái, lãi tại quầy năm phẩy hai phần trăm. "
     "Theo VnExpress, ít hôm trước đó nhóm quốc doanh vừa đồng loạt tăng lãi tại quầy lên đúng mức ấy. "
     "Nên lãi tại quầy hôm nay chỉ cao hơn sổ cũ không phẩy hai điểm phần trăm. Điểm phần trăm là phần chênh giữa hai mức lãi, ở đây cứ một trăm triệu thì mỗi năm thêm hai trăm nghìn đồng."), nguoc=True),
 dict(k='giay', cap=('THÊM KHOẢNG 1 TRIỆU MỘT NĂM', 'TỨC KHOẢNG 83 NGHÌN MỖI THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='SỔ 500 TRIỆU CỦA CHỊ MAI (EM TỰ TÍNH)', so='Lãi cũ 5,2% · lãi tại quầy 18/12/2026: 5,4%', dau='EM TÍNH', dieu=[
        ('Lãi một năm theo sổ cũ, 5,2%', '26 TRIỆU'), ('Lãi một năm nếu 5,4%', '27 TRIỆU'), ('Chênh lệch', 'KHOẢNG 83 NGHÌN MỖI THÁNG')]),
      say=("Em tự tính. Sổ năm trăm triệu, lãi năm phẩy hai phần trăm thì cả năm được hai mươi sáu triệu. Lãi năm phẩy bốn phần trăm thì được hai mươi bảy triệu. "
           "Thêm một triệu một năm, chia ra khoảng tám mươi ba nghìn mỗi tháng.")),
 D3('vp', ('huy', 'chitay', 'smile'), (MAI, 'noi', 'relief'), 'CHI TIẾT 2 · DẤU SAO NHỎ', ('CHI TIẾT 2: 10% Ở MỘT NƠI', 'CHO KHOẢN GỬI TỪ 2.000 TỶ'),
    ("Chi tiết hai, dấu sao nhỏ ở góc video. Em phóng to: áp dụng cho khoản gửi từ hai nghìn tỷ đồng. "
     "Theo báo Thương Gia ngày tám tháng Mười Hai, một ngân hàng trả mười phần trăm cho kỳ hạn mười hai đến mười ba tháng, nhưng chỉ khi gửi tại quầy từ hai nghìn tỷ trở lên. "
     "Hai nghìn tỷ gấp bốn nghìn lần cuốn sổ của chị, em tự tính.")),
 dict(k='giay', cap=('MỨC TỪ 9% TRỞ LÊN', 'PHẦN LỚN KÈM ĐIỀU KIỆN'), cols=CR, moc=True, giay=dict(
        tieu_de='CHỮ NHỎ DƯỚI CÁC MỨC LÃI CAO · THÁNG 12/2026', so='Tóm tắt theo Thương Gia 8/12/2026', dau='TIN THẬT', dieu=[
        ('Mức 10%, kỳ hạn 12 đến 13 tháng', 'GỬI TẠI QUẦY TỪ 2.000 TỶ'), ('Một chương trình cộng lãi', 'CHỈ CHO KHÁCH HÀNG MỚI'), ('Một chương trình nhân đôi lãi', 'CHỈ TÍNH THÁNG ĐẦU')]),
      say=("Theo báo, các mức từ chín phần trăm trở lên phần lớn cũng có chữ nhỏ. Có nơi chỉ cho khách hàng mới. "
           "Có nơi nhân đôi lãi, nhưng chỉ trong tháng đầu, sau đó về mức thường.")),
 D3('vp', ('huy', 'chitay', 'smile'), (MAI, 'noi', 'worried'), 'CHI TIẾT 3 · TỜ HÓA ĐƠN CHỢ', ('CHI TIẾT 3: GIÁ CẢ 11/2026', 'TĂNG 3,14% SO VỚI CÙNG KỲ'),
    ("Chi tiết ba, tờ hóa đơn đi chợ. So cùng kỳ là so với đúng tháng ấy năm ngoái. Theo Cục Thống kê, giá tiêu dùng tháng Mười Một tăng khoảng ba phẩy một phần trăm so cùng kỳ. "
     "Lãi thật là lãi sổ trừ đi phần giá cả tăng. Tạm lấy mức ấy, sổ của chị một năm qua lãi thật còn khoảng hai điểm, em tự tính. "
     "Số chốt cả năm phải chờ giá tiêu dùng tháng Mười Hai."), nguoc=True),
 dict(k='cards', anh=HCM, cap=('LÃI THẬT CỦA SỔ CŨ', 'TÙY THƯỚC ĐO GIÁ CẢ'), cols=CC, moc=True,
      cards=[('KHOẢNG 2 ĐIỂM', 'Lãi 5,2% trừ CPI 11/2026', 'so cùng kỳ: tăng 3,14%'), ('CHƯA TỚI 1 ĐIỂM', 'Lãi 5,2% trừ CPI bình quân', '11 tháng 2026: tăng 4,44%')],
      say=("Nhưng em nói rõ thước đo. Bình quân mười một tháng là lấy trung bình từ tháng Một đến tháng Mười Một. Tính theo cách ấy, giá tăng khoảng bốn phẩy bốn phần trăm, và lãi thật chưa tới một điểm. "
           "Điều này nghĩa là gì với túi tiền anh chị? Tiền gửi vẫn hơn giá cả, nhưng phần hơn mỏng.")),
 D3('vp', ('huy', 'chitay', 'smile'), (MAI, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA CHỊ MAI', ('SỔ MỚI HƠN SỔ CŨ 0,2 ĐIỂM', 'MỨC 10% KHÔNG DÀNH CHO SỔ NÀY'),
    ("Vậy em trả lời thẳng ba câu của chị Mai. Gửi tại quầy, lãi trên sổ mới cao hơn sổ cũ không phẩy hai điểm, không phải lên gấp đôi. "
     "Mỗi tháng thêm khoảng tám mươi ba nghìn đồng. "
     "Và lãi vẫn nhỉnh hơn giá tiêu dùng chung, nhưng chỉ một chút. Mức mười phần trăm có thật, chỉ là không dành cho cuốn sổ năm trăm triệu.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho sổ của chị Mai', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO SỔ 500 TRIỆU'), cols=CC, moc=True,
      cards=[('GỬI TIẾP NHÓM QUEN', 'Tại quầy 5,4%', 'Trên ứng dụng có nơi 6,8%'), ('SO NƠI KHÁC', 'Cao phổ biến 7% đến 7,3%', 'Đọc kỹ điều kiện, kênh gửi'), ('CHIA NHỎ KỲ HẠN', 'Cần tiền rút từng phần', 'Kỳ ngắn lãi thấp hơn')],
      say=("Chị Mai có ba con đường, em không chọn thay chị. Một, gửi tiếp nhóm quen: tại quầy năm phẩy bốn, trên ứng dụng có nơi sáu phẩy tám, nhưng phải tự thao tác trên điện thoại và cảnh giác đường link lạ. "
           "Hai, so với nơi khác, mức cao phổ biến ghi trên thẻ, nhưng đọc kỹ điều kiện, kênh gửi, số dư tối thiểu. "
           "Ba, chia sổ thành vài phần, cần tiền thì rút từng phần, đổi lại kỳ ngắn lãi thấp hơn.")),
 dict(k='chat', cap=('"TÔI GHI BA DÒNG', 'TRƯỚC KHI KÝ"'), cols=CC, moc=True, chat=dict(ten='Cô Hoa – hàng xóm', tv='Đang hoạt động', gio='11:20', mau=G_, msgs=[
        ('me', 'Tôi ghi ba dòng: ngày sổ, dấu sao, giá chợ'),
        ('Cô Hoa – hàng xóm', 'Hôm đáo hạn cho tôi đi cùng với'),
        ('me', 'Ừ, thằng Nam nó cũng xin nghỉ đi cùng')]),
      say=("Gần trưa thứ Bảy, trên đường về, chị Mai nhắn cô Hoa hàng xóm rằng chị đã ghi ba dòng: ngày sổ, dấu sao, giá chợ. "
           "Chị nhắn lại: ừ, thằng Nam nó cũng xin nghỉ đi cùng.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'LÃI THẬT SỔ NHÀ MÌNH?'), cols=CC, moc=True,
      items=[('A. Hơn giá cả trên 3 điểm', G_), ('B. Hơn giá cả từ 1 đến 3 điểm', V_), ('C. Hơn dưới 1 điểm, hoặc thua', R_)],
      say=("Phép thử cho nhà mình. Anh chị lấy lãi suất ghi trên sổ, trừ đi mức tăng giá tiêu dùng tháng Mười Một so với cùng kỳ, khoảng ba phẩy một phần trăm. "
           "A, sổ hơn giá cả trên ba điểm. B, hơn từ một đến ba điểm. C, hơn dưới một điểm, hoặc thua giá cả. "
           "Mốc này em tự đặt để soi.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC NGÀY ĐÁO HẠN'), cols=CC, moc=True,
      items=[('Bảng lãi 12 tháng ngày đáo hạn', V_), ('Chữ nhỏ dưới mọi mức lãi cao', V_), ('Giá tiêu dùng tháng 12, đầu 2027', V_)],
      say=("Ba điều nên theo dõi. Một, bảng lãi mười hai tháng đúng ngày sổ đến hạn. "
           "Hai, dòng chữ nhỏ dưới mọi mức lãi cao. Ba, giá tiêu dùng tháng Mười Hai, Cục Thống kê thường công bố đầu tháng sau.")),
 D3('pk', (MAI, 'noi', 'relief'), (NAM, 'noi', 'smile'), 'KẾT · NHÀ CHỊ MAI', ('MỨC 10% LÀ CỦA NGƯỜI KHÁC', 'SỔ CỦA MÌNH THÌ MÌNH BIẾT RỒI'),
    ("Trưa thứ Bảy, chị Mai kẹp tờ hóa đơn chợ trở lại vào sổ. Chị bảo: mười phần trăm là của người có hai nghìn tỷ, còn sổ của mẹ thì giờ mẹ biết rồi. "
     "Nam cười, gửi lại video ấy vào nhóm gia đình, kèm một dòng: xem dấu sao trước đã nhé cả nhà."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'LÃI THẬT SỔ NHÀ MÌNH'), cols=CC,
      say=("Lãi sổ tiết kiệm nhà anh chị, trừ giá cả tăng, còn hơn bao nhiêu? "
           "A, trên ba điểm. B, từ một đến ba điểm. Hay C, dưới một điểm? Nhà nào ở C, anh chị sẽ so lại bảng lãi, chia nhỏ sổ, hay giữ nguyên?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Lãi Tiết Kiệm Cuối Năm: Rao 10%, Sổ 500 Triệu Được Mấy?'
MT = ("Lãi tiết kiệm cuối năm 2026 có đang \"đua tăng\" như nhiều video nói? Em mở báo tháng 12/2026: lãi đi trái chiều, nhiều ngân hàng vừa giảm sau khi hết chương trình cộng lãi 30/11; "
      "nhóm ngân hàng quốc doanh niêm yết 5,4% kỳ hạn 12 tháng tại quầy (18/12/2026), gửi trực tuyến có nơi 6,8%. Mức 10% có thật – nhưng là của ai? "
      "Chị Mai, 56 tuổi, công nhân dệt về hưu ở Nam Định, có sổ 500 triệu đáo hạn 29/12, cùng con trai Nam, kế toán ở Hà Nội, tính xem lãi mới tăng thật bao nhiêu, thêm mấy đồng mỗi tháng và lãi thật sau khi trừ giá cả. "
      "Ba chi tiết, một lần trước (cuối năm 2022) và một phép thử 5 phút. Video không gợi ý gửi hay rút ở nơi nào; sổ 500 triệu mở 29/12/2025 với lãi tại quầy 5,2% là ví dụ giả định. Lãi thật tạm tính theo CPI tháng 11; số chốt cả năm chờ CPI tháng 12.\n\n"
      "Nguồn số liệu:\n"
      "• Thương Gia 8/12/2026: lãi huy động tháng 12 trái chiều; nhiều ngân hàng kết thúc chương trình cộng lãi từ 30/11 và giảm 0,1–3,1 điểm % ở kỳ hạn 6–24 tháng; mức niêm yết cao nhất kỳ hạn 12 tháng (không tính cộng lãi) 7%/năm; "
      "mức 10%/năm kỳ hạn 12–13 tháng chỉ áp dụng khi gửi tại quầy từ 2.000 tỷ đồng; các mức từ 9% trở lên chủ yếu kèm điều kiện số tiền, khách hàng mới hoặc chỉ tháng đầu\n"
      "• VietnamBiz 18/12/2026: nhóm 4 ngân hàng quốc doanh niêm yết kỳ hạn 12 tháng tại quầy 5,4%/năm, mặt bằng đồng loạt đi ngang\n"
      "• Báo Nghệ An 2/12/2026: lãi gửi trực tuyến kỳ hạn 12 tháng nhóm quốc doanh từ 5,4% đến 6,8%/năm (phim chỉ nói \"có nơi 6,8%\" vì các báo ghi khác nhau về nơi nào)\n"
      "• Báo Pháp luật 13/12/2026: mức niêm yết cao nhất phổ biến 7,3%/năm cho kỳ hạn 12–24 tháng; mức 10% kỳ hạn 12–13 tháng cho khoản gửi tại quầy từ 2.000 tỷ đồng\n"
      "• Ngôi Sao 18/12/2026: một ngân hàng vừa giảm 0,5 điểm % ở kỳ hạn 15–60 tháng\n"
      "• VnExpress 17/12/2025: nhóm quốc doanh đồng loạt tăng lãi khoảng 0,5 điểm, kỳ hạn 12 tháng tại quầy lên 5,2%/năm (yếu tố mùa vụ, nhu cầu giải ngân cuối năm)\n"
      "• Báo Đấu thầu 2/12/2026 (Phó Thống đốc Ngân hàng Nhà nước): đến 20/11/2026 tín dụng tăng 13,63%, huy động tăng 13,46% so với cuối 2025; cuối năm nhu cầu thanh toán, chi trả, nộp thuế tăng theo mùa vụ; NHNN hoán đổi ngoại tệ 6 tháng 2 tỷ USD (gần 50 nghìn tỷ đồng) hỗ trợ vốn tháng cuối năm\n"
      "• Báo Pháp luật 22/11/2026: Chỉ thị 40/CT-TTg ngày 21/11/2026 yêu cầu tiết giảm chi phí để xem xét giảm mặt bằng lãi suất cho vay\n"
      "• VnEconomy 3/12/2026 (Cục Thống kê): CPI tháng 11/2026 tăng 3,14% so với cùng kỳ; bình quân 11 tháng tăng 4,44%\n"
      "• Lần trước – Thương Gia 6/12/2022: nhóm quốc doanh kỳ hạn 12 tháng 7,4%; nhiều ngân hàng khác 9–9,95%. VietnamFinance 10/2/2023: đỉnh lãi huy động tháng 11/2022, đầu 2023 giảm 0,5–2 điểm. Vietstock 10/11/2023: nhóm quốc doanh kỳ hạn 12 tháng còn 5–5,3%\n"
      "• Em tự tính: 500 triệu × 5,2% = 26 triệu/năm; × 5,4% = 27 triệu/năm; chênh 1 triệu/năm ≈ 83 nghìn/tháng; 27 triệu ÷ 12 ≈ 2,25 triệu/tháng; 2.000 tỷ ÷ 500 triệu = 4.000 lần; "
      "lãi thật xấp xỉ = lãi sổ trừ mức tăng giá: 5,2 − 3,14 ≈ 2 điểm (CPI 11/2026 so cùng kỳ), 5,2 − 4,44 ≈ 0,8 điểm (CPI bình quân 11 tháng). Mốc A/B/C (1 và 3 điểm) là mốc tự đặt để soi.\n\n"
      "Lãi suất, giá cả, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-20', gio_goi_y='07:00', gio='07:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Nếu 20/12 đã đủ thì chuyển 21/12 07:00 (đề dùng được tới khi có bảng lãi mới hoặc CPI tháng 12)',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['lãi tiết kiệm cuối năm', 'lãi suất tiết kiệm', 'lãi suất ngân hàng tháng 12/2026', 'lãi suất 10%', 'lãi suất 12 tháng', 'gửi tiết kiệm 500 triệu', 'đáo hạn sổ tiết kiệm', 'lãi suất thực', 'CPI tháng 11 2026', 'chứng khoán Huy Nguyễn'],
    bia_hook=['VIDEO RAO 10%', 'SỔ 500TR ĐƯỢC?'], badge='LÃI CUỐI NĂM 2026', bia_anh=HN,
    bia_hook_b=['SỔ 500 TRIỆU', 'THÊM MẤY ĐỒNG?'], badge_b='ĐÁO HẠN CUỐI NĂM',
    bia_hook_c=['LÃI THẬT CÒN', 'BAO NHIÊU???'], badge_c='TRỪ GIÁ CẢ 11/2026',
    reel_hook='VIDEO RAO LÃI 10%|SỔ 500 TRIỆU ĐƯỢC MẤY???',
    fb_post=("Lãi tiết kiệm cuối năm 2026: video rao \"chạm 10%\", nhưng ngày 18/12 nhóm ngân hàng quốc doanh vẫn niêm yết 5,4% kỳ hạn 12 tháng tại quầy (VietnamBiz).\n"
             "👉 Tháng 12, lãi đi trái chiều, nhiều nơi vừa giảm sau khi hết cộng lãi 30/11 (Thương Gia 8/12)\n👉 Mức 10% có thật – nhưng là của ai?\n"
             "Sổ 500 triệu đáo hạn cuối năm, lãi thật sau khi trừ giá cả còn bao nhiêu?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: LÃI TIẾT KIỆM CUỐI NĂM 10%% HAY 5,4%% (NV1 19/12/2026). %d cảnh 3D.\n" % n3 +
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
