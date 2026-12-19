# -*- coding: utf-8 -*-
# NV1 20/12/2026 – VIDEO DÀI kênh chính "Thuế hàng Mỹ 0%, hàng Việt 20%..." (KEY CH2112TM, lô 20261220_0102, đăng thứ Hai 21/12/2026 10:00). KHÁC CH1312TM (13/12: đề xuất 35%, đơn tủ bếp).
# TRẠNG THÁI (kiểm 20/12/2026): 14/12/2026 chiều giờ Mỹ (rạng sáng 15/12 giờ VN), bên lề Hội nghị G20 ở Miami, TBT-CTN Tô Lâm và TT Trump ký TUYÊN BỐ CHUNG kết thúc đàm phán ART
#   (TTXVN qua Báo Hải Phòng 15/12/2026 06:45; Dân trí 16/12/2026 06:30). CHƯA ký hiệp định, CHƯA hiệu lực, chưa có ngày; hai bên làm thủ tục trong nước để ký và có hiệu lực (KPMG 14/12/2026; Thompson Hine 18/12/2026).
#   Cam kết VN (fact sheet Nhà Trắng 14/12, theo KPMG/Thompson Hine): "eliminate tariffs on substantially all U.S. industrial and agricultural exports" – có nêu sữa, một số loại xe, thiết bị y tế, hoá chất.
#   BBW 14/12/2026 10:24: ông Greer (Fox News 13/12) nói VN đưa thuế hàng công nghiệp Mỹ về 0%, miễn gần như toàn bộ nông sản; danh sách 0%, quy tắc xuất xứ chưa công bố.
# MỸ ÁP HÀNG VIỆT: VnEconomy 25/7/2026 09:15: thêm 12,5% (Mục 301 lao động cưỡng bức) từ 24/7/2026, miễn một số nhóm (hàng chịu Mục 232, một số nguyên liệu, nông sản thiếu hụt).
#   VietnamPlus 26/11/2026 06:43: USTR đề xuất tối đa 35% (Mục 301 dư thừa công suất); "có thể điều chỉnh giảm còn 20% nếu đạt Hiệp định"; có thể tính đến thuế 301, 232 hiện hành; mới là đề xuất,
#   chưa hiệu lực; điều trần từ 25/1/2027; quyết định cuối sớm nhất 2/2027, muộn nhất 11/3/2027. Atlas Institute 18/12/2026: mức 20% sau thỏa thuận chưa được xác nhận; 46% (4/2025) -> 20% (8/2025);
#   VnEconomy 21/2/2026 21:55: 20/2/2026 Tòa án Tối cao Mỹ bác thuế đối ứng theo IEEPA. Tuổi Trẻ 28/10/2025: 20% với VN theo Sắc lệnh 14257 (thuế đối ứng). VietnamPlus 15/12/2026 11:40: TT Bộ Công Thương: còn phê chuẩn.
# THUẾ VN ĐANG ÁP HÀNG MỸ: Nghị định 73/2025/NĐ-CP từ 31/3/2025 (Báo Đầu tư 31/3/2025; Dân trí, VnEconomy 1/4/2025): đùi gà đông lạnh 20%->15%; táo tươi 8%->5%; cherry 10%->5%; ô tô mã 8703.23.63/.57 64%->50%,
#   8703.24.51 45%->32% (thuế MFN, áp cho hàng Mỹ). Tra lại 20/12: chưa thấy văn bản thay (LuatVietnam ẩn trạng thái) -> nói "theo Nghị định 73". Kiểm 20/12: chưa có tin ký HĐ.
# GIÁ: Tiền Phong 17/12/2026 13:42: đùi gà góc tư Mỹ bán lẻ 39.000 đ/kg (một cửa hàng), loại lớn 51.000, đùi tỏi 56.000; "ngay cả khi chưa được hưởng thuế 0%"; 10 tháng nhập 793.500 tấn thịt, 2,4 tỷ USD;
#   thịt Mỹ 11,6% lượng nhập, Mỹ đứng thứ hai sau Ấn Độ.
# XE: VietnamNet 21/6/2025: xe nhập Mỹ ít, chủ yếu dòng cao cấp; nếu thuế về 0 giá có thể giảm tối đa khoảng 20% (chuyên gia); thuế TTĐB, VAT vẫn áp.
# LẦN TRƯỚC: Thanh Niên 31/3/2018: ATIGA xe ASEAN đủ tỷ lệ nội khối 30% -> 0% từ 2018; đại lý dự tính giá giảm khoảng 23%; mẫu xe 7 chỗ lô 0% giảm 178–188 triệu (15–16%); NĐ 116/2017 + TT 03/2018 thêm chi phí kiểm tra,
#   lưu bãi; khan hàng, bán kèm phụ kiện. VnExpress 18/10/2018: khách "vỡ mộng" giảm giá ô tô 2018.
# EM TỰ TÍNH (python): bỏ thuế t trên giá tại cảng => giá vốn giảm t/(1+t): 15% -> 13,0%; 30% -> 23,1% (khớp 23% năm 2018); 50% -> 33,3%; 32% -> 24,2%.
#   TTĐB tính trên (giá tại cảng + thuế NK), VAT tính trên giá đã có TTĐB => các tầng sau giảm cùng tỷ lệ; chi phí vận chuyển, đại lý, bảo hành không giảm => giá lăn bánh giảm ít hơn.
#   Anh Khoa (GIẢ ĐỊNH): lô 10 tấn đùi gà, giá tại cảng 30.000 đ/kg -> thuế 15% = 4.500 đ/kg -> 45 triệu cả lô; giá vốn 34.500 -> 30.000 (giảm 13%). Nhà ăn 4 kg/tháng -> tối đa 18.000 đ/tháng nếu giảm đủ.
#   Phép thử: phần chi tiêu tháng cho hàng ghi xuất xứ Mỹ / tổng chi; mốc 2% và 10% tự đặt. Nhà Khoa ví dụ: 12 triệu/tháng, hàng Mỹ ~400 nghìn = 3,3% -> B.
# Anh Khoa (39, chủ đại lý thực phẩm đông lạnh, Hải Phòng), chị Hằng (giáo viên), anh Vinh (làm giao nhận ở cảng) là nhân vật hư cấu. Mốc truyện thứ Ba 15/12 – Chủ nhật 20/12/2026 (trước ngày đăng 21/12).
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261220_0102'
KEY = 'CH2112TM'; CC = (WHITE, GOLD); CR = (WHITE, RED)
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

KHOA = 'cuong'; HANG = 'trang'; VINH = 'hung'
S = [
 dict(k='noti', ch='Mở đầu', cap=('"HÀNG MỸ VỀ 0%"', 'NHÓM CHỢ: "ĐÙI GÀ SẮP RẺ"'), cols=CR, noti=dict(gio='06:50', ngay='Thứ Ba 15/12', items=[
        ('Tin tức', 'Ảnh chụp chị Hằng gửi', 'Tuyên bố chung... thương mại đối ứng Việt Nam – Hoa Kỳ', V_),
        ('Nhóm chợ', 'Chị em khu phố', '"Đùi gà Mỹ sắp rẻ một nửa!"', R_),
        ('Tin nhắn', 'Vinh – bạn hàng', '"Ký rồi nhé, Mỹ giữ 20% với hàng Việt"', X_)]),
      say=("Đùi gà, hộp sữa nhập từ Mỹ trong bữa cơm nhà anh chị, nếu thuế về không, sẽ rẻ đi bao nhiêu? "
           "Sáng thứ Ba ở Hải Phòng, chị Hằng, giáo viên, chụp cái tít tin gửi chồng, kèm dòng chị gõ: Việt Nam cam kết bỏ thuế gần hết hàng Mỹ. "
           "Nhóm chị em khu phố rộn lên: đùi gà Mỹ sắp rẻ một nửa. Còn anh Vinh, người quen làm ăn của chồng chị, nhắn: ký rồi nhé, Mỹ giữ hai mươi phần trăm với hàng Việt.")),
 D3('pk', (KHOA, 'dienthoai', 'worried'), (HANG, 'noi', 'smile'), 'SÁNG THỨ BA · NHÀ ANH KHOA', ('"KHO ANH ĐANG ĐẦY', 'ĐÙI GÀ MỸ ĐẤY EM"'),
    ("Chồng chị là anh Khoa, ba mươi chín tuổi, chủ một đại lý thực phẩm đông lạnh. Anh vừa nhập một lô đùi gà Mỹ cho Tết, tờ khai hải quan còn kẹp trong cặp, dòng thuế ghi mười lăm phần trăm. "
     "Chị Hằng mừng. Anh Khoa thì không.")),
 dict(k='bignum', short=True, anh=HN, cap=('ĐÙI GÀ GÓC TƯ MỸ', 'BÁN LẺ 39.000 ĐỒNG MỘT KÝ'), cols=CR,
      value=39, fmt='{:.0f}', unit=' NGHÌN/KG', top='ĐÙI GÀ GÓC TƯ MỸ · GIÁ BÁN LẺ MỘT CỬA HÀNG · KHẢO SÁT CỦA TIỀN PHONG 17/12/2026',
      sub='Tiền Phong 17/12/2026 · giá niêm yết một kênh bán lẻ trực tuyến', col=V_,
      say=("Và đây là cú lật. Người lo nhất khi hàng Mỹ rẻ đi lại là người đang bán hàng Mỹ, kho đầy hàng nhập theo thuế cũ. "
           "Theo khảo sát báo Tiền Phong đăng thứ Năm tuần này, đùi gà góc tư Mỹ ở một cửa hàng có giá ba mươi chín nghìn đồng một ký. "
           "Nếu rẻ thêm, kho anh Khoa sẽ ra sao? Cuối phim có phép thử năm phút cho nhà anh chị.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Dòng thuế trên tờ khai lô gà', V_), ('2. Ba chữ đầu tít tin chị Hằng', V_), ('3. Con số trong tin anh Vinh', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, dòng thuế trên tờ khai lô đùi gà. "
           "Hai, ba chữ đầu của cái tít tin chị Hằng chụp. Ba, con số trong tin nhắn của anh Vinh.")),
 # ---- Chương 1
 dict(k='chat', ch='Chương 1 – Hàng Mỹ về 0% là thế nào?', cap=('"XE MỸ CŨNG SẮP RẺ', 'MÌNH ĐỔI XE ANH NHỈ?"'), cols=CC, moc=True, chat=dict(ten='Hằng', tv='Đang hoạt động', gio='07:15', mau=G_, msgs=[
        ('Hằng', 'Trên mạng bảo xe Mỹ sắp rẻ, đổi xe anh nhỉ?'),
        ('me', 'Khoan đã em, kho anh đang mười tấn đùi gà'),
        ('Hằng', 'Thế anh có định vay nhập thêm lô nữa không?')]),
      say=("Chị Hằng nhắn tiếp: trên mạng nói xe Mỹ cũng sắp rẻ, hay nhà đổi xe? "
           "Anh Khoa đáp: khoan đã, kho đang có mười tấn đùi gà. Chị hỏi: thế anh còn định vay nhập thêm lô nữa không?")),
 dict(k='giay', cap=('VIỆT NAM CAM KẾT', 'BỎ THUẾ GẦN HẾT HÀNG MỸ'), cols=CC, moc=True, giay=dict(
        tieu_de='CAM KẾT CỦA VIỆT NAM VỚI HÀNG MỸ', so='Nhà Trắng 14/12 (qua KPMG) · BBW 14/12 · TTXVN 15/12/2026', dau='TIN THẬT', dieu=[
        ('Hàng công nghiệp Mỹ', 'BỎ THUẾ GẦN NHƯ TOÀN BỘ'), ('Nông sản Mỹ', 'BỎ THUẾ GẦN NHƯ TOÀN BỘ'), ('Có nêu tên', 'SỮA, MỘT SỐ LOẠI XE'), ('Danh sách từng mặt hàng', 'CHƯA CÔNG BỐ')]),
      say=("Thuế nhập khẩu là khoản người nhập hàng nộp khi hàng qua cửa khẩu, tính trên giá hàng tại cảng. "
           "Theo bản tóm tắt của Nhà Trắng ngày mười bốn tháng Mười Hai, Việt Nam sẽ bỏ thuế với gần như toàn bộ hàng công nghiệp và nông sản Mỹ. Có nêu tên sữa và một số loại xe. "
           "Còn danh sách từng mặt hàng thì chưa công bố.")),
 D3('nh', (KHOA, 'noi', 'worried'), None, 'SÁNG THỨ TƯ · QUẦY TÍN DỤNG', ('"NẾU THÁNG SAU THUẾ VỀ 0', 'LÔ NÀY CỦA ANH Ế MẤT"'),
    ("Sáng thứ Tư, anh Khoa ra ngân hàng hỏi vay ba trăm triệu vốn lưu động, tức tiền quay vòng để nhập hàng. "
     "Cô nhân viên hỏi phương án bán Tết. Anh ngập ngừng: nếu tháng sau thuế về không, hàng người khác nhập sau rẻ hơn, lô của anh ế mất. "
     ""), nv=True),
 dict(k='noti', cap=('MỸ ĐỨNG THỨ HAI', 'VỀ LƯỢNG THỊT NHẬP KHẨU'), cols=CC, moc=True, noti=dict(gio='14:10', ngay='Thứ Năm 17/12', items=[
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 17/12/2026', '10 tháng nhập khoảng 793.500 tấn thịt, 2,4 tỷ USD', V_),
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 17/12/2026', 'Thịt Mỹ chiếm 11,6% lượng nhập, thứ hai sau Ấn Độ', X_)]),
      say=("Chiều thứ Năm, anh Khoa đọc báo Tiền Phong. Mười tháng đầu năm, cả nước nhập gần tám trăm nghìn tấn thịt. "
           "Thịt Mỹ chiếm gần mười hai phần trăm lượng nhập, đứng thứ hai sau Ấn Độ. "
           "Điều này nghĩa là gì với túi tiền anh chị? Thịt Mỹ đã có mặt trên nhiều mâm cơm, thuế đổi là nhiều nhà thấy.")),
 D3('cf', (VINH, 'noi', 'smile'), (KHOA, 'dienthoai', 'worried'), 'CHIỀU THỨ NĂM · QUÁN CÀ PHÊ VỈA HÈ', ('"HÀNG MÌNH SANG MỸ CHỊU 20%', 'HÀNG MỸ VÀO MÌNH VỀ 0, THIỆT"'),
    ("Chiều ấy, anh Khoa ngồi quán cà phê vỉa hè gần cảng với anh Vinh, người làm giao nhận hàng xuất nhập khẩu. "
     "Anh Vinh nói chắc nịch: hàng Việt sang Mỹ chịu hai mươi phần trăm, hàng Mỹ vào đây về không, thế là thiệt. "
     "Anh Khoa không cãi, chỉ hỏi đùi gà Mỹ về không thì kho của anh ra sao.")),
 dict(k='giay', cap=('ĐÙI GÀ MỸ BÁN LẺ', 'TỪ 39.000 ĐẾN 56.000 ĐỒNG/KG'), cols=CC, moc=True, giay=dict(
        tieu_de='GIÁ BÁN LẺ THỊT GÀ MỸ · MỘT SỐ CỬA HÀNG', so='Khảo sát của Tiền Phong 17/12/2026', dau='TIN THẬT', dieu=[
        ('Đùi gà góc tư Mỹ', '39.000 ĐỒNG/KG'), ('Đùi gà Mỹ loại lớn', '51.000 ĐỒNG/KG'), ('Đùi tỏi gà Mỹ', '56.000 ĐỒNG/KG')]),
      say=("Bảng giá trên báo: đùi gà góc tư Mỹ ba mươi chín nghìn đồng một ký, loại lớn năm mươi mốt nghìn, đùi tỏi năm mươi sáu nghìn.")),
 D3('cf', (VINH, 'chitay', 'smile'), (KHOA, 'noi', 'worried'), 'CHIỀU THỨ NĂM · QUÁN CÀ PHÊ VỈA HÈ', ('"NĂM 2018 XE THÁI VỀ 0%', 'CÓ RẺ ĐƯỢC NHƯ BÁO ĐÂU"'),
    ("Nghe chuyện chị Hằng muốn đổi xe Mỹ, anh Vinh cười: năm hai nghìn không trăm mười tám, xe nhập từ Thái cũng về không phần trăm, có rẻ như báo nói đâu. "
     "")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Lần trước: xe nhập ASEAN năm 2018', cap=('NĂM 2018: THUẾ XE ASEAN 30% VỀ 0', 'ĐẠI LÝ DỰ TÍNH GIẢM 23%'), cols=CC, moc=True, giay=dict(
        tieu_de='Ô TÔ NHẬP TỪ ASEAN · ĐẦU NĂM 2018', so='Thanh Niên 31/3/2018 · VnExpress 18/10/2018', dau='LẦN TRƯỚC', dieu=[
        ('Thuế nhập khẩu (đủ điều kiện)', 'TỪ 30% VỀ 0%'), ('Đại lý dự tính giá giảm', 'KHOẢNG 23%'), ('Một mẫu 7 chỗ, lô thuế 0%', 'GIẢM 15% ĐẾN 16%')]),
      say=("Lần trước là năm hai nghìn không trăm mười tám. Xe nhập từ các nước Đông Nam Á, đủ điều kiện xuất xứ, được giảm thuế nhập khẩu từ ba mươi phần trăm về không. "
           "Theo báo Thanh Niên cuối tháng Ba năm ấy, đại lý dự tính giá giảm khoảng hai mươi ba phần trăm. Nhưng một mẫu xe bảy chỗ chỉ giảm khoảng mười lăm đến mười sáu phần trăm.")),
 dict(k='bars', anh=HN, cap=('DỰ TÍNH VÀ THỰC TẾ', 'NĂM 2018, MỘT MẪU XE 7 CHỖ'), cols=CR, moc=True,
      top='MỨC GIẢM GIÁ XE KHI THUẾ NHẬP KHẨU 30% VỀ 0% · THANH NIÊN 31/3/2018',
      bars=[('Đại lý dự tính', 23, V_, 'khoảng 23%'), ('Thực tế một mẫu', 15.5, R_, 'từ 15% đến 16%')],
      say=("Vì sao hụt? Báo năm ấy kể: quy định mới về kiểm tra xe nhập bắt từng lô phải chờ kiểm, tốn thêm tiền lưu bãi. "
           "Thuế về không, nhưng khoản khác chen vào.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: thuế nhập khẩu về 0%', V_), ('Giống: thuế TTĐB, VAT vẫn giữ', V_), ('Khác: nay thêm cả nông sản', G_), ('Khác: nay đổi lại thuế Mỹ', R_)],
      say=("Hai điểm giống. Cả hai lần đều là thuế nhập khẩu về không. Và cả hai lần, thuế tiêu thụ đặc biệt, tức thuế đánh thêm vào hàng như ô tô, cùng thuế giá trị gia tăng vẫn giữ nguyên. "
           "Hai điểm khác. Năm ấy chỉ có xe, nay thêm nông sản, máy móc. Và năm ấy không kèm điều kiện đổi lại, nay đi cùng mức thuế Mỹ đặt với hàng Việt.")),
 dict(k='giay', cap=('XE NHẬP MỸ: THUẾ 50% VỀ 0', 'GIÁ TRÊN GIẤY GIẢM TỐI ĐA 33%'), cols=CR, moc=True, giay=dict(
        tieu_de='NẾU THUẾ XE NHẬP MỸ VỀ 0% (EM TỰ TÍNH)', so='Thuế theo Nghị định 73/2025 · cách tính: em tự tính', dau='EM TÍNH', dieu=[
        ('Thuế một số dòng xe, từ 31/3/2025', '50% HOẶC 32%'), ('Bỏ thuế 50%: giá trên giấy giảm', 'TỐI ĐA KHOẢNG 33%'), ('Bỏ thuế 32%: giá trên giấy giảm', 'TỐI ĐA KHOẢNG 24%')]),
      say=("Còn xe nhập Mỹ bây giờ. Theo Nghị định bảy mươi ba, từ cuối tháng Ba năm ngoái, một số dòng xe chịu thuế năm mươi hoặc ba mươi hai phần trăm. "
           "Em tự tính: thuế tiêu thụ đặc biệt và thuế giá trị gia tăng đều tính trên giá đã cộng thuế nhập khẩu. Nên bỏ thuế năm mươi phần trăm, giá trên giấy giảm tối đa khoảng ba mươi ba phần trăm. "
           "Nhưng phí vận chuyển, bảo hành, lãi đại lý không giảm.")),
 D3('pk', (HANG, 'noi', 'worried'), (KHOA, 'noi', 'smile'), 'TỐI THỨ BẢY · NHÀ ANH KHOA', ('"VẬY KHO CÓ LỖ KHÔNG', 'CÒN LÔ NỮA CÓ NHẬP KHÔNG?"'),
    ("Tối thứ Bảy, anh Khoa bày lên bàn tờ khai, ảnh chụp tít tin và tin nhắn anh Vinh. "
     "Chị Hằng hỏi thẳng: kho có lỗ không, lô nữa có nhập không, còn xe thì chờ hay thôi? "
     "Anh Khoa hẹn sáng mai đi hỏi cho rõ.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (KHOA, 'noi', 'worried'), 'SÁNG CHỦ NHẬT · VĂN PHÒNG', ('"KHO CÓ RỚT GIÁ NGAY KHÔNG,', 'HÀNG VIỆT SANG MỸ CHỊU MẤY?"'),
    ("Sáng Chủ nhật, anh Khoa ghé văn phòng em, hỏi ba câu: kho có rớt giá ngay không, nhà mua đùi gà rẻ được bao nhiêu, và đổi lại hàng Việt sang Mỹ chịu bao nhiêu. "
     "Em bảo anh cứ ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (KHOA, 'noi', 'worried'), 'CHI TIẾT 1 · DÒNG THUẾ TRÊN TỜ KHAI', ('CHI TIẾT 1: THUẾ ĐÙI GÀ 15%', 'TÍNH TRÊN GIÁ TẠI CẢNG'),
    ("Chi tiết một, dòng thuế trên tờ khai: mười lăm phần trăm. "
     "Theo Nghị định bảy mươi ba, từ cuối tháng Ba năm ngoái, thuế đùi gà đông lạnh đã giảm từ hai mươi xuống mười lăm phần trăm. "
     "Thuế tính trên giá tại cảng, không trên giá bán lẻ."), nguoc=True),
 dict(k='giay', cap=('GIẢ ĐỊNH: 30.000 Đ/KG TẠI CẢNG', 'THUẾ 15%: 4.500 ĐỒNG MỘT KÝ'), cols=CC, moc=True, giay=dict(
        tieu_de='LÔ ĐÙI GÀ CỦA ANH KHOA (GIẢ ĐỊNH, EM TỰ TÍNH)', so='Giá tại cảng giả định 30.000 đ/kg · thuế 15%', dau='EM TÍNH', dieu=[
        ('Thuế mỗi ký', '4.500 ĐỒNG'), ('Giá vốn mỗi ký: có thuế, bỏ thuế', '34.500 VÀ 30.000'), ('Cả lô 10 tấn, tiền thuế', '45 TRIỆU ĐỒNG')]),
      say=("Em tự tính với giá giả định. Giá tại cảng giả định ba mươi nghìn một ký, thuế mười lăm phần trăm là bốn nghìn năm trăm đồng.")),
 dict(k='giay', cap=('BỎ THUẾ: GIÁ VỐN GIẢM 13%', 'LÔ 10 TẤN: THUẾ 45 TRIỆU'), cols=CC, moc=True, giay=dict(
        tieu_de='LÔ ĐÙI GÀ CỦA ANH KHOA (GIẢ ĐỊNH, EM TỰ TÍNH)', so='Giá tại cảng giả định 30.000 đ/kg · thuế 15%', dau='EM TÍNH', dieu=[
        ('Thuế mỗi ký', '4.500 ĐỒNG'), ('Giá vốn mỗi ký: có thuế, bỏ thuế', '34.500 VÀ 30.000'), ('Cả lô 10 tấn, tiền thuế', '45 TRIỆU ĐỒNG')]),
      say=("Bỏ thuế, giá vốn giảm khoảng mười ba phần trăm. Cả lô mười tấn, tiền thuế bốn mươi lăm triệu.")),
 dict(k='giay', cap=('NHÀ ĂN 4 KÝ MỖI THÁNG', 'RẺ KHOẢNG 18.000 ĐỒNG MỖI THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='LÔ ĐÙI GÀ CỦA ANH KHOA (GIẢ ĐỊNH, EM TỰ TÍNH)', so='Giá tại cảng giả định 30.000 đ/kg · thuế 15%', dau='EM TÍNH', dieu=[
        ('Thuế mỗi ký', '4.500 ĐỒNG'), ('Giá vốn mỗi ký: có thuế, bỏ thuế', '34.500 VÀ 30.000'), ('Cả lô 10 tấn, tiền thuế', '45 TRIỆU ĐỒNG')]),
      say=("Nhà ăn bốn ký mỗi tháng thì rẻ khoảng mười tám nghìn đồng mỗi tháng, nếu người bán giảm đủ.")),
 D3('vp', ('huy', 'chitay', 'smile'), (KHOA, 'noi', 'relief'), 'CHI TIẾT 2 · BA CHỮ ĐẦU TÍT TIN', ('CHI TIẾT 2: "TUYÊN BỐ CHUNG"', 'CHƯA PHẢI HIỆP ĐỊNH ĐÃ KÝ'),
    ("Chi tiết hai, ba chữ đầu tít tin: tuyên bố chung. Rạng sáng mười lăm tháng Mười Hai giờ Việt Nam, hai nhà lãnh đạo ký tuyên bố chung kết thúc đàm phán. "
     "Hiệp định thì chưa ký. Hai bên còn làm thủ tục trong nước để ký rồi mới có hiệu lực, và chưa ai công bố ngày. "
     "Nên hôm nay, ai nhập đùi gà Mỹ cũng vẫn nộp mười lăm phần trăm như anh.")),
 dict(k='giay', cap=('ĐẾN 20/12/2026', 'CHƯA CÓ NGÀY HIỆU LỰC'), cols=CR, moc=True, giay=dict(
        tieu_de='THỎA THUẬN THƯƠNG MẠI ĐỐI ỨNG VIỆT NAM – HOA KỲ', so='TTXVN 15/12/2026 · Bộ Công Thương (VietnamPlus 15/12/2026) · KPMG 14/12/2026', dau='TIN THẬT', dieu=[
        ('Tuyên bố chung kết thúc đàm phán', 'ĐÃ KÝ 14/12 GIỜ MỸ'), ('Hiệp định', 'CHƯA KÝ'), ('Ngày có hiệu lực', 'CHƯA CÓ'), ('Danh sách mặt hàng về 0%', 'CHƯA CÔNG BỐ')]),
      say=("Hiệu lực là ngày văn bản bắt đầu được áp dụng thật. Đến cuối tuần này, ngày ký hiệp định, ngày hiệu lực, danh sách mặt hàng về không đều chưa có. "
           "Điều này nghĩa là gì với túi tiền anh chị? Đùi gà, sữa, xe Mỹ ngoài cửa hàng tuần này vẫn chịu thuế như cũ. Em không đoán ngày nào thay đổi.")),
 D3('vp', ('huy', 'chitay', 'smile'), (KHOA, 'noi', 'worried'), 'CHI TIẾT 3 · CON SỐ TRONG TIN NHẮN', ('CHI TIẾT 3: 20% LÀ MỨC "CÓ THỂ"', 'ĐANG ÁP THẬT: THÊM 12,5%'), nguoc=True,
    say=("Chi tiết ba, con số hai mươi phần trăm trong tin nhắn anh Vinh. Theo VietnamPlus, Đại diện Thương mại Mỹ là cơ quan lo đàm phán thương mại của Mỹ. Cuối tháng Mười Một, cơ quan này đề xuất thuế bổ sung tối đa ba mươi lăm phần trăm với hàng Việt. "
         "Mức này có thể giảm còn hai mươi phần trăm nếu đạt hiệp định. Tức là hai mươi mới là mức có thể, chưa chốt. "
         "Còn mức đang áp thật, từ hai mươi tư tháng Bảy, là thêm mười hai phẩy năm phần trăm với nhiều mặt hàng Việt, có loại được miễn.")),
 dict(k='cards', anh=HCM, cap=('HÀNG VIỆT SANG MỸ', 'ĐANG ÁP VÀ ĐỀ XUẤT'), cols=CC, moc=True,
      cards=[('ĐANG ÁP: THÊM 12,5%', 'Từ 24/7/2026, nhiều mặt hàng', 'VnEconomy 25/7/2026'), ('ĐỀ XUẤT: TỐI ĐA 35%', 'Có thể còn 20% nếu có HĐ', 'Chốt sớm nhất 2/2027')],
      say=("Quyết định cuối của Mỹ dự kiến sớm nhất vào tháng Hai, muộn nhất ngày mười một tháng Ba năm sau. Mức mới có thể tính trừ thuế đang áp, cách tính chưa công bố. "
           "Thêm nữa, tháng Hai năm nay, tòa án tối cao Mỹ đã bác các mức thuế đối ứng theo luật khẩn cấp. Đó là mức Mỹ đặt riêng cho từng nước, trong đó có mức hai mươi phần trăm với hàng Việt. Sau đó Mỹ chuyển sang các cuộc điều tra mới.")),
 D3('vp', ('huy', 'chitay', 'smile'), (KHOA, 'noi', 'relief'), 'TRẢ LỜI CÂU HỎI CỦA ANH KHOA', ('KHO CHƯA RỚT GIÁ VÌ THUẾ', 'ĐÙI GÀ RẺ TỐI ĐA VÀI NGHÌN/KÝ'),
    ("Vậy em trả lời thẳng ba câu của anh Khoa. Một, kho của anh chưa bị rớt giá vì thuế, vì hiệp định chưa ký, ai nhập gà Mỹ cũng nộp như anh. "
     "Hai, nếu đùi gà có trong danh sách, mỗi ký rẻ tối đa vài nghìn đồng, không phải một nửa. "
     "Ba, đổi lại, nhiều hàng Việt sang Mỹ đang chịu thêm mười hai phẩy năm phần trăm, mức sau hiệp định chưa chốt.")),
 # ---- Chương 4
 dict(k='cards', ch='Chương 4 – Ba con đường cho kho của anh Khoa', anh=HN, cap=('3 CON ĐƯỜNG', 'CHO LÔ HÀNG TẾT'), cols=CC, moc=True,
      cards=[('GIỮ NHƯ KẾ HOẠCH', 'Bán lô cũ theo mùa Tết', 'Chờ danh sách chính thức'), ('NHẬP NHỎ TỪNG LÔ', 'Vay ít hơn, quay vòng nhanh', 'Đổi lại tốn thêm phí'), ('ĐA DẠNG NGUỒN', 'Thêm gà trong nước, nơi khác', 'Không dồn vào một chỗ')],
      say=("Anh Khoa có ba con đường, em không chọn thay anh. Một, giữ như kế hoạch, bán lô cũ theo mùa Tết, chờ danh sách chính thức. "
           "Hai, nhập nhỏ từng lô, vay ít hơn, đổi lại tốn thêm phí vận chuyển, thủ tục. "
           "Ba, đa dạng nguồn, thêm gà trong nước hoặc nơi khác.")),
 dict(k='chat', cap=('"KÝ ĐÂU MÀ KÝ', 'MỚI TUYÊN BỐ CHUNG THÔI"'), cols=CC, moc=True, chat=dict(ten='Vinh – bạn hàng', tv='Đang hoạt động', gio='11:30', mau=G_, msgs=[
        ('me', 'Ký đâu mà ký, mới tuyên bố chung thôi'),
        ('Vinh – bạn hàng', 'Thế cái hai mươi phần trăm?'),
        ('me', 'Mới là mức có thể, đang áp thật là 12,5%')]),
      say=("Trưa Chủ nhật, anh Khoa nhắn anh Vinh: ký đâu mà ký, mới tuyên bố chung thôi. "
           "Anh Vinh hỏi con số hai mươi. Anh Khoa gõ: mới là mức có thể, đang áp thật là mười hai phẩy năm.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'HÀNG MỸ TRONG CHI TIÊU NHÀ MÌNH'), cols=CC, moc=True,
      items=[('A. Dưới 2% chi tiêu tháng', G_), ('B. Từ 2% đến 10%', V_), ('C. Trên 10%', R_)],
      say=("Phép thử cho nhà mình. Anh chị lấy tiền chi tiêu một tháng, cộng riêng những món ghi xuất xứ Mỹ: đùi gà, táo, sữa, hạt. "
           "A, dưới hai phần trăm. B, từ hai phần trăm đến mười phần trăm. C, trên mười phần trăm. "
           "Mốc này em tự đặt để soi. Nhà anh Khoa chi khoảng mười hai triệu mỗi tháng, hàng Mỹ khoảng bốn trăm nghìn, tức hơn ba phần trăm, ra B.")),
 dict(k='checklist', anh=HN, cap=('3 ĐIỀU NÊN THEO DÕI', 'TRƯỚC KHI CHỜ HÀNG MỸ RẺ'), cols=CC, moc=True,
      items=[('Ngày ký và ngày hiệu lực', V_), ('Danh sách mặt hàng về 0%', V_), ('Quyết định thuế Mỹ, từ 2/2027', V_)],
      say=("Ba điều nên theo dõi. Một, ngày ký và ngày hiệu lực của hiệp định. "
           "Hai, danh sách mặt hàng về không, có đùi gà, sữa, dòng xe nhà mình định mua không. Ba, quyết định cuối của Mỹ về thuế với hàng Việt, sớm nhất tháng Hai năm sau.")),
 D3('cf', (KHOA, 'noi', 'relief'), (HANG, 'noi', 'smile'), 'KẾT · QUÁN CÀ PHÊ VỈA HÈ', ('XE CHỜ DANH SÁCH', 'KHO THÌ BÁN THEO MÙA TẾT'),
    ("Trưa Chủ nhật, hai vợ chồng ngồi quán cà phê vỉa hè. Chị Hằng gửi vào nhóm chị em một dòng: mới là tuyên bố chung nhé cả nhà. "
     "Còn chuyện xe, chị bảo chờ có danh sách rồi tính. Anh Khoa kẹp tờ khai lại vào cặp."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'HÀNG MỸ TRONG CHI TIÊU'), cols=CC,
      say=("Hàng Mỹ chiếm bao nhiêu trong chi tiêu một tháng của nhà anh chị? "
           "A, dưới hai phần trăm. B, từ hai đến mười. Hay C, trên mười phần trăm? Nếu ở C, anh chị sẽ chờ danh sách, mua như cũ, hay đổi sang hàng nơi khác?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Thuế Hàng Mỹ 0%, Hàng Việt 20% Thật Không? Nhà Mình Được Gì?'
MT = ("Thuế hàng Mỹ về 0% – đùi gà, sữa, xe Mỹ sắp rẻ hơn bao nhiêu, và đổi lại hàng Việt sang Mỹ chịu thuế bao nhiêu? "
      "Rạng sáng 15/12/2026 (giờ Việt Nam), Việt Nam và Hoa Kỳ ký Tuyên bố chung kết thúc đàm phán Hiệp định Thương mại đối ứng. Vậy thuế hàng Mỹ đã về 0% chưa, và hàng Việt sang Mỹ chịu bao nhiêu? "
      "Anh Khoa, 39 tuổi, chủ đại lý thực phẩm đông lạnh ở Hải Phòng, kho đang đầy đùi gà Mỹ nhập cho Tết, cùng vợ là chị Hằng, giáo viên, tính xem kho có rớt giá không, nhà mua đùi gà rẻ được bao nhiêu và xe Mỹ có rẻ thật. "
      "Ba chi tiết, một lần trước (thuế xe ASEAN về 0% năm 2018) và một phép thử 5 phút. Giá đùi gà tại cảng 30.000 đ/kg, lô 10 tấn và mức ăn 4 kg/tháng là ví dụ giả định; giá bán lẻ còn phụ thuộc phí kho lạnh, vận chuyển, thuế giá trị gia tăng, lãi người bán.\n\n"
      "Nguồn số liệu:\n"
      "• TTXVN (Báo Hải Phòng 15/12/2026), Dân trí 16/12/2026: chiều 14/12 giờ Mỹ, bên lề Hội nghị G20 tại Miami, Tổng Bí thư, Chủ tịch nước Tô Lâm và Tổng thống Donald Trump ký Tuyên bố chung kết thúc đàm phán Hiệp định Thương mại đối ứng; hai bên tiếp tục thủ tục trong nước để ký và thực thi\n"
      "• Nhà Trắng 14/12/2026 (tóm tắt qua KPMG 14/12/2026, Thompson Hine 18/12/2026): Việt Nam sẽ xóa bỏ thuế với gần như toàn bộ hàng công nghiệp và nông sản Mỹ, có nêu sữa, một số loại xe, thiết bị y tế, hóa chất; hai bên bắt đầu thủ tục nội bộ để ký và đưa vào hiệu lực\n"
      "• BBW 14/12/2026: Đại diện Thương mại Mỹ nói Việt Nam đưa thuế hàng công nghiệp Mỹ về 0%, miễn thuế gần như toàn bộ nông sản; danh sách 0%, quy tắc xuất xứ chưa công bố\n"
      "• VietnamPlus 26/11/2026: Đại diện Thương mại Mỹ đề xuất thuế bổ sung tối đa 35% với hàng Việt Nam, có thể giảm còn 20% nếu đạt Hiệp định; có thể tính đến thuế Mục 301, 232 hiện hành; mới là đề xuất, chưa hiệu lực; điều trần từ 25/1/2027; quyết định cuối sớm nhất 2/2027, muộn nhất 11/3/2027\n"
      "• VnEconomy 25/7/2026: Mỹ áp thuế bổ sung 12,5% với hàng Việt Nam từ 24/7/2026 (điều tra Mục 301 về lao động cưỡng bức), miễn một số nhóm như hàng đã chịu thuế Mục 232\n"
      "• VnEconomy 21/2/2026: ngày 20/2/2026 Tòa án Tối cao Mỹ bác thuế đối ứng (luật IEEPA không cho Tổng thống quyền áp thuế). Tuổi Trẻ 28/10/2025: mức 20% với hàng Việt Nam là thuế đối ứng theo Sắc lệnh 14257. Atlas Institute 18/12/2026: mức thuế cuối cùng sau thỏa thuận chưa được xác nhận\n"
      "• VietnamPlus 15/12/2026 (Thứ trưởng Bộ Công Thương Lương Hoàng Thái): Việt Nam sẽ phê chuẩn hiệp định; Bộ chuẩn bị để triển khai ngay sau khi ký và phê chuẩn\n"
      "• Nghị định 73/2025/NĐ-CP, hiệu lực 31/3/2025 (Báo Đầu tư 31/3/2025, VnEconomy 1/4/2025): đùi gà đông lạnh 20% xuống 15%; táo tươi 8% xuống 5%; ô tô mã 8703.23.63, 8703.23.57 từ 64% xuống 50%; mã 8703.24.51 từ 45% xuống 32%\n"
      "• Tiền Phong 17/12/2026: đùi gà góc tư Mỹ bán lẻ 39.000 đ/kg, đùi gà Mỹ loại lớn 51.000 đ/kg, đùi tỏi 56.000 đ/kg (một số cửa hàng); 10 tháng nhập khoảng 793.500 tấn thịt, 2,4 tỷ USD; thịt Mỹ chiếm 11,6% lượng nhập, đứng thứ hai sau Ấn Độ\n"
      "• Lần trước – Thanh Niên 31/3/2018: thuế ô tô nhập từ ASEAN đủ điều kiện giảm từ 30% về 0% từ năm 2018; đại lý dự tính giá giảm khoảng 23%; một mẫu xe 7 chỗ lô thuế 0% giảm 15–16%; Nghị định 116/2017 làm tăng chi phí kiểm tra, lưu bãi. VnExpress 18/10/2018: khách \"vỡ mộng\" giảm giá ô tô\n"
      "• Em tự tính: bỏ thuế t% tính trên giá tại cảng thì giá vốn giảm t/(100+t): 15% → khoảng 13%; 30% → khoảng 23%; 50% → khoảng 33%; 32% → khoảng 24% (thuế tiêu thụ đặc biệt và VAT tính trên giá đã có thuế nhập khẩu nên giảm cùng tỷ lệ; phí vận chuyển, bảo hành, lãi đại lý không giảm). "
      "Giả định 30.000 đ/kg × 15% = 4.500 đ/kg; lô 10 tấn = 45 triệu; 4 kg/tháng × 4.500 = 18.000 đ/tháng. Mốc A/B/C (2% và 10%) là mốc tự đặt để soi.\n\n"
      "Thuế, giá cả, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-21', gio_goi_y='10:00', gio='10:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Dùng được tới khi hiệp định được ký hoặc có danh sách mặt hàng 0%',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['thuế hàng Mỹ 0%', 'hiệp định thương mại đối ứng Việt Mỹ', 'thuế đối ứng', 'Việt Nam giảm thuế hàng Mỹ', 'đùi gà Mỹ', 'xe Mỹ giảm giá', 'thuế 20%', 'thuế 12,5%', 'tuyên bố chung Việt Nam Hoa Kỳ', 'chứng khoán Huy Nguyễn'],
    bia_hook=['NHẬP MỸ 0%', 'SANG MỸ 20%???'], badge='THUẾ ĐỐI ỨNG VIỆT – MỸ', bia_anh=HN,
    bia_hook_b=['ĐÙI GÀ MỸ', 'RẺ THÊM MẤY?'], badge_b='ĐẠI LÝ ĐÔNG LẠNH',
    bia_hook_c=['XE MỸ RẺ HẲN', 'THẬT KHÔNG???'], badge_c='LẦN TRƯỚC: NĂM 2018',
    reel_hook='HÀNG MỸ VỀ 0%|HÀNG VIỆT 20% THẬT KHÔNG???',
    fb_post=("Thuế hàng Mỹ về 0%: đùi gà, sữa, xe Mỹ sắp rẻ hơn bao nhiêu?\n"
             "👉 Đùi gà góc tư Mỹ đang niêm yết 39.000 đ/kg ở một kênh bán lẻ (Tiền Phong 17/12)\n👉 Còn hàng Việt sang Mỹ: 20% thật không?\n"
             "Ba chi tiết trong kho của một đại lý đông lạnh Hải Phòng trả lời.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: THUẾ HÀNG MỸ 0%% – HÀNG VIỆT 20%% (NV1 20/12/2026). %d cảnh 3D.\n" % n3 +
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
