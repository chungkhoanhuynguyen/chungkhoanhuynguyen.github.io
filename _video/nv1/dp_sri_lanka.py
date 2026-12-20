# -*- coding: utf-8 -*-
# KHO DỰ PHÒNG 21/12/2026 – VIDEO DÀI kênh chính "Bài học tiền bạc": SRI LANKA 2022 – HẾT ĐÔ LA, HẾT XĂNG, GIÁ NHẢY VỌT (KEY DP2112SL, lô 20261221_dp06, không hẹn giờ)
# Nguồn (đã mở trang gốc 20/12/2026; KIỂM NĂM từng bài):
#  LẦN TRƯỚC – Sri Lanka:
#  - NPR 12/4/2022 (URL ghi ngày, ảnh AP): Sri Lanka tạm ngừng trả nợ nước ngoài; 25 tỷ USD nợ nước ngoài, gần 7 tỷ đến hạn trong năm; thiếu nhiên liệu, thực phẩm, cắt điện hằng ngày.
#  - Bộ Tài chính Sri Lanka (treasury.gov.lk, tin 112): "in April 2022, the GOSL announced an interim policy to suspend servicing of external public debt".
#  - AP (Bharatha Mallawarachi) 4/5/2022: Bộ trưởng Tài chính: dự trữ ngoại hối dùng được "less than $50 million"; dự trữ 1,9 tỷ USD cuối tháng 3/2022 (phần lớn không dùng được để trả bằng đô);
#    phải trả 7 tỷ USD trong năm; thiếu nghiêm trọng xăng dầu, gas nấu ăn, thuốc, thực phẩm; người dân xếp hàng hàng giờ.
#  - Al Jazeera 19/5/2022: Sri Lanka vỡ nợ lần đầu trong lịch sử khi hết 30 ngày ân hạn (thứ Tư 18/5/2022) cho 78 triệu USD tiền lãi trái phiếu đến hạn 18/4; lạm phát tháng 4 là 29,8%.
#  - PTI (qua Khaleej Times) 11/6/2022: "By early April the island was experiencing 10-hour power cuts"; xếp hàng đổ xăng từ giữa tháng 2/2022.
#  - AFP (qua Inquirer) 15/7/2022: tài xế xe ba bánh "I have been here for four days"; chính phủ ngừng bán xăng hai tuần; báo địa phương đưa tin hơn chục người chết khi xếp hàng.
#  - Ngân hàng Trung ương Sri Lanka (CBSL) 30/9/2022: lạm phát CCPI 69,8% (9/2022, từ 64,3% tháng 8); lạm phát lương thực 94,9%; phi lương thực 57,6%.
#  - IMF Press Release 23/79 ngày 20/3/2023: duyệt EFF 48 tháng SDR 2,286 tỷ (khoảng 3 tỷ USD), giải ngân ngay khoảng 333 triệu USD.
#    (Ghi chú: con số 2,9 tỷ USD là mức thỏa thuận cấp chuyên viên 9/2022 – em không mở trang gốc số này nên dùng số IMF duyệt 3/2023: khoảng 3 tỷ USD.)
#  NAY – Việt Nam:
#  - Nhà đầu tư 24/6/2026 (số NHNN): dự trữ ngoại hối gần 87,6 tỷ USD tính đến 18/6/2026 (số công bố gần nhất em tìm được).
# Em tự tính: rổ lương thực 100 -> khoảng 195 sau một năm (lạm phát lương thực 94,9%); 87,6 tỷ / 1,9 tỷ ≈ 46 lần (chỉ để hình dung quy mô, không so sức khỏe nền kinh tế).
# Quang (38, thợ sửa điều hòa ở Đà Nẵng), Linh (vợ), Thủy (em gái, từng làm quản lý chuyền may ở Colombo 2021–2023), mẹ Quang: nhân vật kể chuyện;
#   thưởng 60 triệu, chi tiêu 15 triệu mỗi tháng, mốc A/B/C là giả định.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261221_dp06'
KEY = 'DP2112SL'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
DN = 'ov:Da Nang city night||Da Nang city'
CB = 'ov:Colombo Sri Lanka city skyline||Colombo city'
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

QUANG = 'quang'; LINH = 'linh'; THUY = 'thuyto'; ME = 'me'
S = [
 dict(k='noti', ch='Mở đầu', cap=('THƯỞNG CUỐI NĂM VỀ', 'QUANG ĐỊNH TIÊU HẾT'), cols=CR, noti=dict(gio='17:05', ngay='Thứ Sáu', items=[
        ('Ngân hàng', 'Biến động số dư', '+60.000.000đ · Thưởng cuối năm', G_),
        ('Zalo', 'Cửa hàng xe', '"Xe mới về, anh ghé xem nhé"', V_)]),
      say=("Nếu một sáng cây xăng đóng cửa, hiệu thuốc hết thuốc, giá đồ ăn tăng gấp đôi, nhà anh chị sống được bao lâu? "
           "Chiều thứ Sáu ở Đà Nẵng, Quang, ba mươi tám tuổi, thợ sửa điều hòa, nhận sáu mươi triệu tiền thưởng. Cùng lúc, cửa hàng xe nhắn: xe mới về, anh ghé xem nhé.")),
 D3('cf', (QUANG, 'dienthoai', 'smile'), (LINH, 'noi', 'worried'), 'CHIỀU THỨ SÁU · CÀ PHÊ VỈA HÈ', ('"TIỀN THƯỞNG THÌ PHẢI TIÊU', 'CHỨ ĐỂ LÀM GÌ?"'),
    ("Ở quán cà phê vỉa hè, Quang giơ điện thoại khoe vợ. Linh hỏi: anh định làm gì với sáu mươi triệu? "
     "Quang cười: đổi xe, tiền thưởng thì phải tiêu chứ để làm gì. Cả xóm gọi anh là Quang Tiêu Hết, vì lương tháng nào hết sạch tháng đó. "
     "Linh lật cuốn sổ chi tiêu: nhà mình chưa có đồng dự phòng nào đâu anh.")),
 dict(k='bignum', short=True, anh=CB, cap=('SRI LANKA 9/2022', 'LẠM PHÁT 69,8%'), cols=CR,
      value=69.8, fmt='{:.1f}', unit='%', top='LẠM PHÁT SRI LANKA, THÁNG 9/2022 SO VỚI CÙNG KỲ · LẦN TRƯỚC',
      sub='Ngân hàng Trung ương Sri Lanka (CBSL), 30/9/2022 · Lạm phát lương thực 94,9%', col=R_,
      say=("Và đây là chuyện có thật. Năm hai nghìn không trăm hai mươi hai, ở Sri Lanka, một đảo quốc phía nam Ấn Độ, người dân xếp hàng nhiều ngày để mua xăng. "
           "Tháng Chín năm ấy, theo Ngân hàng Trung ương Sri Lanka, lạm phát lên sáu mươi chín phẩy tám phần trăm. "
           "Người kể chuyện này cho Quang lại là em gái anh, vừa từ Colombo về.")),
 dict(k='checklist', anh=DN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Chiếc can nhựa năm lít', V_), ('2. Tờ hóa đơn chợ ở Colombo', V_), ('3. Vỉ thuốc huyết áp của mẹ', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, chiếc can nhựa năm lít Thủy mang từ Sri Lanka về. "
           "Hai, tờ hóa đơn chợ Thủy giữ trong ví. Ba, vỉ thuốc huyết áp mẹ Quang uống mỗi sáng.")),
 # ---- Chương 1
 D3('cf', (THUY, 'noi', 'worried'), (QUANG, 'noi', 'smile'), 'TỐI THỨ SÁU · CÀ PHÊ VỈA HÈ', ('"ANH CÓ BIẾT VÌ SAO', 'EM GIỮ CÁI CAN NÀY KHÔNG?"'),
    ("Tối đó, Thủy, ba mươi ba tuổi, ra quán ngồi cùng anh chị. Hai năm làm quản lý chuyền may ở Colombo, Thủy mang về một chiếc can nhựa năm lít. "
     "Quang trêu: mang cái can rỗng về làm gì cho nặng? Thủy đáp: anh có biết vì sao em giữ nó không? Năm ấy, em ôm nó xếp hàng bốn ngày."),
    ch='Chương 1 – Sri Lanka, năm 2022'),
 dict(k='giay', cap=('THÁNG 4/2022: SRI LANKA', 'TẠM NGỪNG TRẢ NỢ NƯỚC NGOÀI'), cols=CR, moc=True, giay=dict(
        tieu_de='SRI LANKA, THÁNG 4/2022', so='Bộ Tài chính Sri Lanka · NPR 12/4/2022 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Nợ nước ngoài', 'KHOẢNG 25 TỶ ĐÔ'), ('Đến hạn trong năm 2022', 'GẦN 7 TỶ ĐÔ'), ('Quyết định tháng 4/2022', 'TẠM NGỪNG TRẢ NỢ')]),
      say=("Thủy kể, tháng Tư năm hai nghìn không trăm hai mươi hai, chính phủ Sri Lanka tuyên bố tạm ngừng trả nợ nước ngoài. "
           "Theo NPR, nước này nợ nước ngoài khoảng hai mươi lăm tỷ đô, gần bảy tỷ đến hạn ngay trong năm.")),
 dict(k='giay', cap=('THÁNG 5/2022: KHO ĐÔ', 'DÙNG ĐƯỢC CÒN DƯỚI 50 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='DỰ TRỮ NGOẠI HỐI SRI LANKA', so='AP, 4/5/2022 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Dự trữ cuối tháng 3/2022', '1,9 TỶ ĐÔ'), ('Phần dùng được, đầu tháng 5/2022', 'DƯỚI 50 TRIỆU ĐÔ')]),
      say=("Dự trữ ngoại hối, tức kho đô la quốc gia để mua hàng nhập khẩu, cuối tháng Ba còn một phẩy chín tỷ đô. "
           "Đầu tháng Năm, theo hãng tin AP, Bộ trưởng Tài chính nói phần dùng được chỉ còn dưới năm mươi triệu đô. Điều này nghĩa là gì với túi tiền anh chị? Xăng, gas, thuốc đều phải mua bằng đô.")),
 dict(k='giay', cap=('19/5/2022: VỠ NỢ', 'LẦN ĐẦU TRONG LỊCH SỬ'), cols=CR, moc=True, giay=dict(
        tieu_de='SRI LANKA, THÁNG 5/2022', so='Al Jazeera 19/5/2022 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Tiền lãi trái phiếu đến hạn 18/4', '78 TRIỆU ĐÔ'), ('Hết 30 ngày ân hạn', 'THỨ TƯ 18/5/2022'), ('Kết quả', 'VỠ NỢ LẦN ĐẦU')]),
      say=("Đến tháng Năm, khoản lãi trái phiếu bảy mươi tám triệu đô vẫn không trả được. Hết ba mươi ngày ân hạn, Sri Lanka vỡ nợ lần đầu trong lịch sử, theo Al Jazeera.")),
 D3('cf', (QUANG, 'noi', 'worried'), (THUY, 'noi', 'worried'), 'TỐI THỨ SÁU · CÀ PHÊ VỈA HÈ', ('"BỐN NGÀY CHỈ ĐỂ', 'ĐỔ ĐẦY MỘT CÁI CAN?"'),
    ("Quang hỏi: nước vỡ nợ thì liên quan gì đến cây xăng? Thủy đáp: không có đô thì không mua được xăng về. "
     "Bốn ngày chỉ để đổ đầy một cái can, anh ạ. Đêm em ngủ trên xe máy, sáng chị đồng nghiệp người Sri Lanka mang cơm ra cho em."), nguoc=True),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Có tiền mà không mua được', cap=('XẾP HÀNG XĂNG NHIỀU NGÀY', 'CẮT ĐIỆN 10 TIẾNG'), cols=CR, moc=True, giay=dict(
        tieu_de='SRI LANKA, GIỮA NĂM 2022', so='PTI 11/6/2022 · AFP 15/7/2022 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Cắt điện, đầu tháng 4/2022', '10 TIẾNG MỖI NGÀY'), ('Một tài xế xe ba bánh xếp hàng', '4 NGÀY'), ('Người chết khi xếp hàng', 'HƠN MỘT CHỤC')]),
      say=("Chuyện ấy không chỉ xảy ra với Thủy. Theo hãng PTI, đầu tháng Tư, cả đảo bị cắt điện mười tiếng mỗi ngày. "
           "Tháng Bảy, một tài xế xe ba bánh nói với AFP: em đã đứng đây bốn ngày. Báo địa phương đưa tin hơn một chục người chết trong lúc xếp hàng.")),
 dict(k='giay', cap=('LẠM PHÁT 69,8%', 'LƯƠNG THỰC 94,9%'), cols=CR, moc=True, giay=dict(
        tieu_de='LẠM PHÁT SRI LANKA, THÁNG 9/2022', so='Ngân hàng Trung ương Sri Lanka, 30/9/2022 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Lạm phát chung, so với cùng kỳ', '69,8%'), ('Lạm phát lương thực', '94,9%'), ('Tháng 4/2022', '29,8%')]),
      say=("Còn giá cả. Tháng Tư, lạm phát mới hai mươi chín phẩy tám phần trăm. "
           "Đến tháng Chín, theo Ngân hàng Trung ương Sri Lanka, lạm phát chung lên sáu mươi chín phẩy tám phần trăm, riêng lương thực chín mươi tư phẩy chín phần trăm.")),
 dict(k='bars', anh=CB, cap=('CÙNG MỘT RỔ ĐỒ ĂN', 'SAU 1 NĂM GẦN GẤP ĐÔI'), cols=CR, moc=True,
      top='GIÁ MỘT RỔ LƯƠNG THỰC · THÁNG 9/2021 = 100 · EM TỰ TÍNH THEO LẠM PHÁT LƯƠNG THỰC 94,9% · LẦN TRƯỚC',
      bars=[('Tháng 9/2021', 100, V_, '100'), ('Tháng 9/2022', 195, R_, 'khoảng 195')],
      say=("Em tự tính. Một rổ đồ ăn tháng Chín năm trước giá một trăm, thì tháng Chín năm ấy giá khoảng một trăm chín mươi lăm. "
           "Thủy rút trong ví ra tờ hóa đơn chợ cũ: cùng mấy món ấy, cuối năm em trả gần gấp đôi.")),
 D3('nh', (THUY, 'noi', 'worried'), None, 'HỒI ỨC 2022 · NGÂN HÀNG Ở COLOMBO', ('"TIỀN TRONG TÀI KHOẢN CÒN', 'MÀ HIỆU THUỐC HẾT THUỐC"'),
    ("Thủy kể chuyện chị đồng nghiệp. Chị có tiền tiết kiệm trong ngân hàng, rút ra được. Nhưng bố chị cần thuốc tim, chạy ba hiệu thuốc đều hết. "
     "Chị hỏi nhân viên ngân hàng: tiền em còn đây, sao không mua được? Người ta chỉ lắc đầu: hàng nhập phải trả bằng đô."), nv=True),
 dict(k='call', cap=('"CÓ TIỀN MÀ KHÔNG MUA ĐƯỢC', 'MỚI LÀ ĐÁNG SỢ"'), cols=CR, moc=True, call=dict(ten='Chị đồng nghiệp ở Colombo', phu='Gọi video', mau=G_, loi=[
        'Bố chị đỡ rồi Thủy ạ', 'Hồi ấy có tiền mà không mua được', 'Giờ chị luôn giữ đơn thuốc và một khoản riêng']),
      say=("Tối hôm ấy, Thủy gọi video sang Colombo. Chị đồng nghiệp cười: bố chị đỡ rồi, Thủy ạ. "
           "Hồi ấy có tiền mà không mua được mới đáng sợ. Giờ chị luôn giữ đơn thuốc của bố, và một khoản riêng không bao giờ đụng.")),
 D3('cf', (LINH, 'noi', 'worried'), (QUANG, 'noi', 'worried'), 'TỐI THỨ SÁU · CÀ PHÊ VỈA HÈ', ('"NHÀ MÌNH MÀ GẶP VẬY', 'SỐNG ĐƯỢC MẤY NGÀY?"'),
    ("Thủy chào anh chị rồi về trước. Linh quay sang hỏi chồng: nhà mình mà gặp vậy, sống được mấy ngày hả anh? "
     "Quang đếm trên đầu ngón tay: trong ví hơn hai triệu, tài khoản thì lương về là trả góp điện thoại, tiền nhà, tiền học. "
     "Anh im một lúc rồi nói: chắc được một tuần, nếu không ai ốm."), nguoc=True),
 dict(k='giay', cap=('3/2023: IMF DUYỆT GÓI', 'KHOẢNG 3 TỶ ĐÔ'), cols=CR, moc=True, giay=dict(
        tieu_de='SRI LANKA, THÁNG 3/2023', so='IMF, Press Release 23/79 ngày 20/3/2023 · Tin cũ', dau='LẦN TRƯỚC', dieu=[
        ('Gói vay IMF duyệt, 48 tháng', 'KHOẢNG 3 TỶ ĐÔ'), ('Giải ngân ngay', 'KHOẢNG 333 TRIỆU ĐÔ')]),
      say=("Mãi đến tháng Ba năm hai nghìn không trăm hai mươi ba, Quỹ Tiền tệ Quốc tế mới duyệt cho Sri Lanka gói vay khoảng ba tỷ đô, trong bốn mươi tám tháng. "
           "Gần một năm, nhiều gia đình đã phải sống bằng gì có trong nhà.")),
 D3('pk', (ME, 'noi', 'worried'), (QUANG, 'noi', 'worried'), 'SÁNG THỨ BẢY · NHÀ QUANG', ('"THUỐC CỦA MẸ', 'CÒN MẤY VỈ HẢ MẸ?"'),
    ("Sáng thứ Bảy, Quang thấy mẹ bóc vỉ thuốc huyết áp cuối cùng. Anh hỏi: thuốc của mẹ còn mấy vỉ hả mẹ? "
     "Mẹ bảo: hết vỉ này thì chiều con chở mẹ đi lấy. Quang chợt nhớ câu của Thủy: có tiền mà không mua được.")),
 D3('nh', (QUANG, 'noi', 'worried'), (LINH, 'noi', 'worried'), 'SÁNG THỨ BẢY · SẢNH NGÂN HÀNG', ('"ANH VẪN MUỐN ĐỔI XE', 'NHƯNG GIỜ THẤY LẤN CẤN"'),
    ("Quang chở Linh ra ngân hàng. Anh định rút hết sáu mươi triệu để đặt cọc xe. Ngồi ở sảnh, anh nói nhỏ: anh vẫn muốn đổi xe, nhưng giờ thấy lấn cấn. "
     "Linh bảo: hay hỏi anh Huy một câu đã.")),
 dict(k='chat', cap=('"EM QUA ANH ĐƯỢC KHÔNG', 'NHÀ EM CHƯA CÓ QUỸ NÀO"'), cols=CC, moc=True, chat=dict(ten='Linh', tv='Đang hoạt động', gio='09:40', mau=G_, msgs=[
        ('Linh', 'Anh Huy ơi, chồng em định tiêu hết tiền thưởng'),
        ('Linh', 'Nhà em chưa có quỹ dự phòng nào'),
        ('me', 'Chiều nay hai em qua văn phòng anh nhé')]),
      say=("Linh nhắn cho em: chồng em định tiêu hết tiền thưởng, nhà em chưa có quỹ dự phòng nào. "
           "Em hẹn hai vợ chồng chiều qua văn phòng, mang theo cuốn sổ chi tiêu.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (QUANG, 'noi', 'worried'), 'CHIỀU THỨ BẢY · VĂN PHÒNG', ('"SRI LANKA XA LẮC', 'LIÊN QUAN GÌ NHÀ EM?"'),
    ("Chiều thứ Bảy, Quang hỏi ngay: Sri Lanka xa lắc, liên quan gì nhà em hả anh? "
     "Em bảo Quang: mình ghép ba chi tiết, theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (QUANG, 'noi', 'worried'), 'CHI TIẾT 1 · CHIẾC CAN NHỰA', ('CHI TIẾT 1: THIẾU ĐÔ LA', 'LÀ THIẾU HÀNG NHẬP KHẨU'),
    ("Chi tiết một, chiếc can nhựa. Người Sri Lanka vẫn có tiền rupee trong túi, cái nước ấy thiếu là đô la. Mà xăng, gas và nhiều loại thuốc phải nhập, trả bằng đô. "
     "Kho đô cạn thì hàng không về, có tiền trong túi cũng phải xếp hàng. "
     "Quang hỏi: thế nhà em làm được gì, chuyện tỷ giá đâu phải việc của em? Em đáp: đúng, phần ấy là việc của Nhà nước. Phần của nhà mình là chuẩn bị cho những ngày như thế."), nguoc=True),
 dict(k='giay', cap=('VIỆT NAM: DỰ TRỮ NGOẠI HỐI', 'GẦN 87,6 TỶ ĐÔ'), cols=CC, moc=True, giay=dict(
        tieu_de='SỐ CHÍNH THỨC GẦN NHẤT EM TÌM ĐƯỢC', so='NHNN, theo Nhà đầu tư 24/6/2026', dau='TIN THẬT', dieu=[
        ('Dự trữ ngoại hối Việt Nam, 18/6/2026', 'GẦN 87,6 TỶ ĐÔ'), ('Sri Lanka, cuối tháng 3/2022', '1,9 TỶ ĐÔ')]),
      say=("Còn ở mình, theo Ngân hàng Nhà nước, dự trữ ngoại hối đến ngày mười tám tháng Sáu năm hai nghìn không trăm hai mươi sáu là gần tám mươi bảy phẩy sáu tỷ đô. "
           "Đây là số gần nhất em tìm được. Em không so để đoán chuyện gì sẽ xảy ra, chỉ để anh chị biết con số ấy nằm ở đâu và nên xem nó.")),
 D3('vp', ('huy', 'chitay', 'smile'), (LINH, 'noi', 'worried'), 'CHI TIẾT 2 · TỜ HÓA ĐƠN CHỢ', ('CHI TIẾT 2: GIÁ CÓ THỂ', 'CHẠY NHANH HƠN LƯƠNG'),
    ("Chi tiết hai, tờ hóa đơn chợ. Giá đồ ăn gần gấp đôi trong một năm, mà lương thì không ai tăng gấp đôi kịp. "
     "Linh hỏi: vậy giữ tiền mặt có mất giá không anh? Em đáp: có, nên quỹ dự phòng không cần to, chỉ cần có sẵn, rút được ngay, đủ cho vài tháng thiết yếu."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), (QUANG, 'noi', 'relief'), 'CHI TIẾT 3 · VỈ THUỐC CỦA MẸ', ('CHI TIẾT 3: KHI CÓ CHUYỆN', 'THỨ CẦN TRƯỚC LÀ THUỐC'),
    ("Chi tiết ba, vỉ thuốc huyết áp của mẹ. Khi có chuyện, thứ nhà mình cần trước tiên không phải chiếc xe mới, mà là thuốc, xăng đi làm, gạo trong bếp. "
     "Bài học của chị đồng nghiệp rất đơn giản: giữ đơn thuốc, biết thứ gì nhà mình không thể thiếu, và có một khoản riêng không đụng."), nguoc=True),
 dict(k='giay', cap=('GIẢ ĐỊNH: CHI 15 TRIỆU', 'MỖI THÁNG'), cols=CC, moc=True, giay=dict(
        tieu_de='QUỸ DỰ PHÒNG NHÀ QUANG (GIẢ ĐỊNH)', so='Số giả định để soi, không phải lời khuyên chung', dau='EM TÍNH', dieu=[
        ('Chi tiêu thiết yếu mỗi tháng', '15 TRIỆU'), ('Tiền thưởng', '60 TRIỆU'), ('Nếu để riêng toàn bộ', 'ĐỦ KHOẢNG 4 THÁNG')]),
      say=("Em tự tính với số giả định. Nhà Quang chi thiết yếu khoảng mười lăm triệu mỗi tháng. "
           "Sáu mươi triệu tiền thưởng, nếu để riêng, đủ khoảng bốn tháng. Quang không cần bỏ xe, chỉ cần đổi thứ tự.")),
 # ---- Chương 4
 dict(k='checklist', ch='Chương 4 – Bài học cho túi tiền', anh=DN, cap=('4 ĐIỀU TỪ SRI LANKA', 'CHO TÚI TIỀN NHÀ MÌNH'), cols=CC, moc=True,
      items=[('1. Thiếu đô là thiếu hàng nhập', G_), ('2. Giá chạy nhanh hơn lương', G_), ('3. Quỹ dự phòng trước, xe sau', G_), ('4. Biết thứ nhà không thể thiếu', G_)],
      say=("Bốn điều từ Sri Lanka cho túi tiền nhà mình. Một, một nước thiếu đô la thì người dân thiếu xăng, thiếu thuốc. "
           "Hai, giá cả có thể chạy nhanh hơn lương rất nhiều. Ba, quỹ dự phòng trước, đồ mới sau. "
           "Bốn, biết những thứ nhà mình không thể thiếu, như thuốc của người già, và giữ sẵn đơn thuốc.")),
 dict(k='cards', anh=DN, cap=('3 CON ĐƯỜNG', 'CHO 60 TRIỆU TIỀN THƯỞNG'), cols=CC, moc=True,
      cards=[('ĐỔI XE NGAY', 'Có xe mới liền', 'Nhà không còn đồng dự phòng'), ('ĐỂ RIÊNG CẢ 60 TRIỆU', 'Đủ khoảng 4 tháng', 'Xe cũ chạy thêm một năm'), ('CHIA ĐÔI', 'Có quỹ khoảng 2 tháng', 'Đặt cọc xe rẻ hơn')],
      say=("Quang có ba con đường, em không chọn thay. Một, đổi xe ngay, nhà không còn đồng dự phòng nào. "
           "Hai, để riêng cả sáu mươi triệu, đủ khoảng bốn tháng, xe cũ chạy thêm một năm. Ba, chia đôi, có quỹ khoảng hai tháng, chọn xe rẻ hơn.")),
 D3('cf', (QUANG, 'noi', 'relief'), (THUY, 'noi', 'smile'), 'TỐI THỨ BẢY · CÀ PHÊ VỈA HÈ', ('"ANH TIÊU HẾT', 'TỪ NAY ĐỔI TÊN NHÉ"'),
    ("Tối thứ Bảy, Quang ra quán, đặt chiếc can nhựa lên bàn. Anh bảo Thủy: anh để riêng ba mươi triệu, đặt cọc xe rẻ hơn. "
     "Thủy cười: thế anh Tiêu Hết từ nay đổi tên nhé. Quang gãi đầu: gọi là Quang Để Dành cũng được.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=DN, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN SẴN CÓ ĐỦ MẤY THÁNG?'), cols=CC, moc=True,
      items=[('A. Dưới 1 tháng chi tiêu', R_), ('B. Từ 1 đến 3 tháng', V_), ('C. Trên 3 tháng', G_)],
      say=("Phép thử cho nhà mình. Cộng tiền nhà anh chị rút được ngay, chia cho chi tiêu thiết yếu một tháng. "
           "A, dưới một tháng. B, từ một đến ba tháng. C, trên ba tháng. Mốc ba tháng em tự đặt để soi.")),
 D3('pk', (ME, 'noi', 'relief'), (LINH, 'noi', 'smile'), 'KẾT · TỐI CHỦ NHẬT · NHÀ QUANG', ('ĐƠN THUỐC CỦA MẸ', 'KẸP TRONG SỔ CHI TIÊU'),
    ("Tối Chủ nhật, Linh kẹp đơn thuốc của mẹ vào cuốn sổ chi tiêu, trang đầu ghi: quỹ không đụng. "
     "Mẹ hỏi: sổ gì mà kỹ thế con? Linh cười: sổ của cái can nhựa, mẹ ạ."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN SẴN CÓ ĐỦ MẤY THÁNG?'), cols=CC,
      say=("Nếu ngày mai thu nhập dừng lại, tiền nhà anh chị rút được ngay đủ sống mấy tháng? "
           "A, dưới một tháng. B, từ một đến ba tháng. Hay C, trên ba tháng? Thứ gì nhà anh chị không thể thiếu, dù chỉ một tuần?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Sri Lanka: Kho Đô Dưới 50 Triệu, Lạm Phát 69,8% – Nhà Mình?'
MT = ("Sri Lanka 2022: tháng 4/2022 chính phủ tạm ngừng trả nợ nước ngoài, tháng 5/2022 vỡ nợ lần đầu trong lịch sử. Dự trữ ngoại hối dùng được còn dưới 50 triệu đô; người dân xếp hàng nhiều ngày mua xăng, cắt điện 10 tiếng mỗi ngày; tháng 9/2022 lạm phát lên 69,8%. "
      "Quang, 38 tuổi, thợ sửa điều hòa ở Đà Nẵng, định tiêu hết 60 triệu tiền thưởng. Em gái Thủy, từng làm ở Colombo, kể lại năm ấy. "
      "Một chiếc can nhựa, một tờ hóa đơn chợ và một vỉ thuốc: Huy Nguyễn ghép ba chi tiết, rút 4 điều cho túi tiền gia đình, và một phép thử 5 phút. "
      "Video không dự đoán khủng hoảng, không gợi ý mua bán; tiền thưởng 60 triệu, chi tiêu 15 triệu mỗi tháng là ví dụ giả định.\n\n"
      "Nguồn số liệu:\n"
      "• Bộ Tài chính Sri Lanka (treasury.gov.lk): tháng 4/2022 công bố chính sách tạm ngừng trả nợ công nước ngoài; NPR 12/4/2022: nợ nước ngoài khoảng 25 tỷ USD, gần 7 tỷ đến hạn trong năm\n"
      "• AP 4/5/2022: dự trữ ngoại hối 1,9 tỷ USD cuối tháng 3/2022; phần dùng được dưới 50 triệu USD (Bộ trưởng Tài chính); thiếu xăng dầu, gas, thuốc, thực phẩm\n"
      "• Al Jazeera 19/5/2022: Sri Lanka vỡ nợ lần đầu trong lịch sử khi hết 30 ngày ân hạn cho 78 triệu USD tiền lãi trái phiếu đến hạn 18/4/2022; lạm phát tháng 4/2022 là 29,8%\n"
      "• PTI 11/6/2022: đầu tháng 4/2022 cắt điện 10 tiếng mỗi ngày; AFP 15/7/2022: tài xế xếp hàng mua xăng 4 ngày, báo địa phương đưa tin hơn một chục người chết khi xếp hàng\n"
      "• Ngân hàng Trung ương Sri Lanka 30/9/2022: lạm phát CCPI tháng 9/2022 là 69,8%, lạm phát lương thực 94,9%\n"
      "• IMF, Press Release 23/79 (20/3/2023): duyệt gói EFF 48 tháng khoảng 3 tỷ USD, giải ngân ngay khoảng 333 triệu USD\n"
      "• Nhà đầu tư 24/6/2026 (số NHNN): dự trữ ngoại hối Việt Nam gần 87,6 tỷ USD tính đến 18/6/2026\n"
      "• Em tự tính: rổ lương thực 100 → khoảng 195 sau một năm (lạm phát lương thực 94,9%); giả định 60 triệu ÷ 15 triệu = khoảng 4 tháng. Mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Lãi suất, tỷ giá, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Bài học tiền bạc', ngay='', gio_goi_y='', gio='', nhac='lofi', can_duyet='Kho dự phòng – tải riêng tư, chưa hẹn',
    du_phong='KHO DỰ PHÒNG (không hẹn giờ). Trước khi đăng kiểm lại: số dự trữ ngoại hối Việt Nam (đang dùng gần 87,6 tỷ USD ngày 18/6/2026) – nếu NHNN đã công bố số mới thì thay ở cảnh "Việt Nam: dự trữ ngoại hối" và MT',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Sri Lanka 2022', 'khủng hoảng Sri Lanka', 'vỡ nợ', 'dự trữ ngoại hối', 'lạm phát 69,8%', 'thiếu xăng', 'quỹ dự phòng gia đình', 'tiền thưởng cuối năm', 'bài học tiền bạc', 'chứng khoán Huy Nguyễn'],
    bia_hook=['CÓ TIỀN', 'HẾT XĂNG???'], badge='SRI LANKA, 2022', bia_anh=CB,
    bia_hook_b=['XẾP HÀNG', '4 NGÀY???'], badge_b='CẮT ĐIỆN 10 TIẾNG',
    bia_hook_c=['60 TRIỆU', 'TIÊU HẾT?'], badge_c='QUỸ ĐỦ MẤY THÁNG?',
    reel_hook='SRI LANKA 2022: KHO ĐÔ CÒN DƯỚI 50 TRIỆU|XẾP HÀNG XĂNG 4 NGÀY???',
    fb_post=("Sri Lanka 2022: kho đô dùng được còn dưới 50 triệu (AP 4/5/2022), vỡ nợ lần đầu trong lịch sử, lạm phát tháng 9/2022 lên 69,8% (CBSL).\n"
             "👉 Người dân xếp hàng 4 ngày mua xăng, cắt điện 10 tiếng mỗi ngày\n👉 Một gia đình Đà Nẵng định tiêu hết 60 triệu tiền thưởng – có tiền mà không mua được thì sao?\n"
             "4 điều cho túi tiền gia đình, và một phép thử 5 phút.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Kho dự phòng: SRI LANKA 2022, HẾT ĐÔ LA, HẾT XĂNG, LẠM PHÁT 69,8%% (21/12/2026). %d cảnh 3D.\n" % n3 +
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
