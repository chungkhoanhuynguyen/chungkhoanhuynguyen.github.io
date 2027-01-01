# -*- coding: utf-8 -*-
# BIÊN KỊCH 2/1/2027 – VIDEO DÀI kênh chính "Đáo Hạn Ngân Hàng 1 Tỷ: Vay Nóng 3 Ngày Mất Bao Nhiêu?" (KEY CH0501DH, lô 20270103_0105, đăng thứ Ba 5/1/2027 17:00)
# Tên file khác đề giao: ql_dao_han.py đã có (CH1212DH, 12/12/2026, vụ 17,3 tỷ, xưởng gỗ) nên đặt ql_dao_han_vay_nong.py. Không lặp truyện, manh mối, phép thử của phim đó.
# LỜI GIẢI (không lộ trước chương 4): (1) số 3 trong tin nhắn = 3 ngày LÀM VIỆC, vướng nghỉ Tết Dương lịch + cuối tuần => 30/12 tới 5/1 là 6 ngày lịch, tốn 14,3 triệu;
#   (2) chữ bị gạch = "lãi" sửa thành "phí"; quy ra 0,24%/ngày = 87,6%/năm, gấp hơn 4 lần trần 20%/năm; (3) tờ giấy xanh kẹp trong sổ = giấy đối chiếu công nợ 1,1 tỷ đã ký => bớt 10 triệu để thu tiền sớm.
# Nguồn (mở trang 2/1/2027):
#  - Người Lao Động 17/7/2024 "Cẩn trọng với dịch vụ đáo hạn ngân hàng" (đọc toàn văn): người A: 1 tỷ, 28 triệu cho 7 ngày, trả sau 2-3 ngày vẫn đủ 28 triệu; người B: 1 tỷ, 12 triệu cho 5 ngày, quá 5 ngày mỗi ngày 2,3 triệu;
#    NGUYÊN VĂN: "cứ vay 1 tỉ đồng để đáo hạn, khách hàng sẽ phải trả 28 triệu đồng cho 7 ngày hoặc 40 triệu đồng cho 10 ngày"; "Dù khách có hoàn trả số tiền trên sau 2-3 ngày kể từ lúc vay, vẫn phải trả đủ 28 triệu đồng cho 7 ngày vì phần lãi là cố định cho mỗi lần vay";
#    "cứ vay 1 tỉ đồng, khách hàng phải trả phí đáo hạn 12 triệu đồng cho 5 ngày. Nếu khách vay để đáo hạn quá 5 ngày, phí mỗi ngày là 2,3 triệu đồng" (https://tuoitre.vn/nld/can-trong-voi-dich-vu-dao-han-ngan-hang-196240716203313341.htm, 17/07/2024)
#    lãnh đạo một ngân hàng: không được cho vay tiếp thì gánh nợ "tín dụng đen" lãi rất cao.
#  - Báo Lào Cai 9/10/2026: Công an Hưng Yên khởi tố (5/10/2026) một vụ cho vay 500 triệu, 3.000 đồng/triệu/ngày = 109,5%/năm; Điều 468 BLDS trần 20%/năm, phần vượt không có hiệu lực;
#    Điều 201 BLHS đang áp dụng: từ 100%/năm VÀ thu lợi bất chính từ 30 triệu (hoặc dưới mức đó nhưng đã bị phạt/kết án): phạt tiền 50-200 triệu hoặc cải tạo không giam giữ đến 3 năm.
#    Khung hai hiện hành: thu lợi từ 100 triệu: phạt 200 triệu - 1 tỷ hoặc tù 6 tháng - 3 năm. Vụ Hưng Yên: bài KHÔNG nói vay để đáo hạn.
#  - Bộ luật Hình sự số 36/2026/QH16 (luatvietnam.vn, toàn văn), thông qua 20/11/2026, hiệu lực 1/3/2027: Điều 184 giữ mốc 5 lần và 30 triệu; phạt tiền 100-400 triệu, cải tạo đến 3 năm hoặc tù 6 tháng - 3 năm.
#    NGUYÊN VĂN khoản 1: "Người nào trong giao dịch dân sự mà cho vay với lãi suất gấp 05 lần trở lên của mức lãi suất cao nhất"; "thu lợi bất chính từ 30.000.000 đồng đến dưới 100.000.000 đồng"; "thì bị phạt tiền từ 100.000.000 đồng đến 400.000.000 đồng, phạt cải tạo không giam giữ đến 03 năm"; "hoặc phạt tù từ 06 tháng đến 03 năm".
#  - Văn bản hợp nhất 86/VBHN-NHNN (tháng 7/2026, datafiles.chinhphu.vn) = TT 39/2016 sửa tới TT 29/2026 (hiệu lực 15/8/2026): Điều 8 k5 không cho vay trả nợ tại chính mình; k6 vay ngân hàng khác để trả nợ TRƯỚC HẠN,
#    thời hạn mới không quá thời hạn còn lại, khoản vay chưa từng được lùi hạn; Điều 13 k4c lãi quá hạn không quá 150% lãi trong hạn; Điều 19 cơ cấu trước hoặc trong 10 ngày từ ngày đến hạn, khi được đánh giá có khả năng trả.
#  - Thông tư 31/2024/TT-NHNN, Điều 10 khoản 1 (mở lại luatvietnam 2/1/2027: "Khoản nợ quá hạn đến 90 ngày", "Khoản nợ quá hạn từ 91 ngày đến 180 ngày", "Khoản nợ gia hạn nợ lần đầu còn trong hạn" là nhóm 3; TT 61/2026 sửa, hiệu lực 4/2/2027 theo người chấm): quá hạn 10-90 ngày nhóm 2, từ 91 ngày nhóm 3 trở lên là nợ xấu; gia hạn lần đầu còn trong hạn: nhóm 3. 
#    Văn bản hợp nhất 104/VBHN-NHNN 9/2026 (TT 15/2023 sửa bởi TT 46/2026), Điều 13 k1 NGUYÊN VĂN: "Thông tin tiêu cực về khách hàng vay chỉ được cung cấp trong thời gian tối đa 05 năm, kể từ ngày kết thúc thông tin tiêu cực đó". Nợ nhóm 2: tối đa 1 năm (CafeF/Thời báo Ngân hàng 2/10/2026).
#  - Lần trước: VnEconomy 7/12/2022 (theo cáo trạng): Hà Nội, 18/6/2018 vay ngoài 12,3 tỷ để đáo hạn, hôm sau ngân hàng giải ngân, trả lãi 175 triệu; nhóm cho vay bị truy tố tội cho vay lãi nặng.
#  - Vụ đã xử: Tiền Phong 10/11/2026: TAND TP.HCM tuyên (sơ thẩm) 15 năm tù một giám đốc, nói vay tiền đáo hạn, mấy lần đầu trả đủ, chiếm đoạt 8,4 tỷ. Không nêu tên người, tên công ty.
# Em tự tính (assert): 3 ngày, 1 tỷ: 3.000 đ/triệu/ngày = 9 triệu; gói B 12; gói A 28. Gói B 6 ngày: 12 + 2,3 = 14,3; 19 ngày (30/12 -> 18/1): 12 + 14 x 2,3 = 44,2.
#   12/5 = 2,4 triệu/ngày/tỷ = 0,24% = 87,6%/năm; trần 20%: 0,548 triệu/ngày; lãi ngân hàng 9%/năm GIẢ ĐỊNH: 0,247 triệu/ngày, 19 ngày 4,7 triệu. 175/12,3 = 14,2 triệu mỗi tỷ.
#   Công nợ 1.100 = trả ngay 1.000 + bớt 10 + còn 90 tới 18/1.
# Quý, Mận, Thạnh, khoản vay, công nợ, lãi 9% là ví dụ minh hoạ. Mốc A/B/C tự đặt. Không tư vấn tín dụng cho từng nhà.
import os, sys, json, datetime
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20270103_0105'
KEY = 'CH0501DH'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
SG = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
CT = 'File:Hoang Mai apartment complexes in 2016.jpg'
XE = 'File:Lascar Ho Chi Minh City The Capital of Motorbikes (4607948894).jpg'
BALOAI = 'File:Market tricycle Vietnam.jpg'
TOI = 'File:Saigon at Blue Hour.jpg'
DUONG = 'File:Lascar Ho Chi Minh City - The capital of motorbikes (4607953274).jpg'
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

# ---- kiểm số tự tính ----
r = lambda x, n=2: round(x + 1e-9, n)
assert (r(1000*.003*3), r(12+2.3), r(12+14*2.3), r(12/5)) == (9.0, 14.3, 44.2, 2.4)
assert (r(12/5/1000*365*100, 1), r(1000*.2/365, 3), r(1000*.09/365, 3), r(1000*.09/365*19, 1), r(175/12.3, 1), r(.003*365*100, 1)) == (87.6, .548, .247, 4.7, 14.2, 109.5)
assert r(12/3/1000*365*100, 1) == 146.0 and min(14.3, 18, 28) == 14.3
assert 1000 + 10 + 90 == 1100 and r(87.6/20, 1) == 4.4
_d = datetime.date
assert [_d(*x).weekday() for x in ((2026, 12, 24), (2026, 12, 26), (2026, 12, 28), (2026, 12, 29), (2026, 12, 30), (2027, 1, 1), (2027, 1, 3), (2027, 1, 5), (2027, 1, 18))] == [3, 5, 0, 1, 2, 4, 6, 1, 0]
assert (_d(2027, 1, 5) - _d(2026, 12, 30)).days == 6 and (_d(2027, 1, 18) - _d(2026, 12, 30)).days == 19

QUY = 'hung'; MAN = 'trang'; THANH = 'lam'
S = [
 dict(k='noti', ch='Mở đầu', cap=('NỢ 1 TỶ TỚI HẠN', 'KHÁCH DỜI NGÀY TRẢ TIỀN'), cols=CR, noti=dict(gio='19:10', ngay='Thứ Năm 24/12', items=[
        ('Ngân hàng', 'Nhắc nợ', 'Khoản vay 1 tỷ đồng tới hạn thứ Tư 30/12', R_),
        ('Khách công trình', '1 tin mới', 'Tiền hàng xin dời tới 18/1', V_)]),
      say=("Vay nóng một tỷ đồng trong ba ngày, anh chị đoán mất bao nhiêu tiền? "
           "Tối thứ Năm, hai mươi tư tháng Mười Hai, điện thoại anh Quý báo hai tin. Ngân hàng nhắc: khoản vay một tỷ tới hạn thứ Tư. Khách hàng nhắn: tiền vật liệu xin dời sang giữa tháng Một.")),
 dict(k='text', anh=BALOAI, cap=('TIỆM VẬT LIỆU Ở QUẢNG NGÃI', 'CÒN ĐÚNG 6 NGÀY'), cols=CR,
      say=("Anh Quý bốn mươi lăm tuổi, có tiệm vật liệu xây dựng ở Quảng Ngãi. Còn đúng sáu ngày.")),
 dict(k='text', anh=CT, cap=('TIỀN CÓ, NHƯNG NẰM Ở', 'CÔNG TRÌNH CỦA NGƯỜI TA'), cols=CC,
      say=("Tiền thì có, nhưng đang nằm ở công trình của người ta. Một người quen bảo: dễ mà, vay nóng vài ngày là xong.")),
 dict(k='chat', cap=('ANH QUÝ HỎI NGÂN HÀNG', 'BAO LÂU ĐƯỢC VAY LẠI'), cols=CC, moc=True, chat=dict(ten='Nhân viên tín dụng', tv='Ngân hàng', gio='19:32', mau=X_, msgs=[
        ('me', 'Trả xong gốc thì bao lâu vay lại được em?'),
        ('NV', 'Dạ khoảng 3 ngày làm việc ạ'),
        ('NV', 'Còn duyệt hay không em chưa dám hứa'),
        ('me', 'Ok em, 3 ngày')]),
      say=("Anh nhắn hỏi ngân hàng: trả xong, bao lâu được vay lại? Bên kia đáp khoảng ba ngày làm việc, còn duyệt hay không thì chưa dám hứa. Anh Quý ghi vào sổ tay một số ba thật to.")),
 dict(k='checklist', anh=SG, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Số 3 trong tin nhắn', V_), ('2. Chữ bị gạch trên tờ giấy', V_), ('3. Tờ giấy xanh kẹp trong sổ', V_)],
      say=("Nhớ giúp em ba chi tiết. Một, số ba trong tin nhắn ấy. Hai, một chữ bị gạch trên tờ giấy. Ba, tờ giấy xanh kẹp trong sổ của chị Mận. "
           "Cuối phim có phép thử năm phút cho nhà mình.")),
 # ---- Chương 1
 D3('pk', (MAN, 'noi', 'worried'), (QUY, 'noi', 'worried'), 'TỐI THỨ NĂM 24/12 · NHÀ ANH QUÝ', ('"TIỀN CỦA MÌNH', 'MÀ MÌNH PHẢI ĐI VAY"'),
    ("Chị Mận, vợ anh, mở cuốn sổ bán hàng. Một công trình còn nợ nhà chị một tỷ một trăm triệu, hẹn mười tám tháng Một mới trả. Chị kẹp vào đó một tờ giấy xanh, rồi thở dài: tiền của mình mà mình phải đi vay."),
    ch='Chương 1 – Tiền về sau ngày trả nợ'),
 dict(k='giay', cap=('TRẢ GỐC TRƯỚC', 'RỒI MỚI XÉT CHO VAY LẠI'), cols=CC, moc=True, giay=dict(
        tieu_de='ĐÁO HẠN KHOẢN VAY LÀ GÌ?', so='Quy định cho vay của NHNN, Điều 8 · bản hợp nhất 86, 2026', dau='ĐANG ÁP DỤNG', dieu=[
        ('Vay mới trả nợ cũ cùng nơi', 'KHÔNG ĐƯỢC'), ('Việc phải làm trước', 'TRẢ HẾT GỐC'), ('Khoản vay sau đó', 'XÉT LẠI, KHÔNG CHẮC')]),
      say=("Đáo hạn, nói nôm na, là tới ngày phải trả hết gốc. Ngân hàng không được cho vay để trả nợ cho chính mình. "
           "Nên anh Quý phải kiếm đủ một tỷ trả trước, rồi mới được xét vay lại. Nhiều người lấp khoảng trống ở giữa bằng vay nóng.")),
 dict(k='giay', cap=('NẾU ĐỂ TRỄ HẠN', 'CÁI GIÁ KHÔNG CHỈ LÀ LÃI'), cols=CR, moc=True, giay=dict(
        tieu_de='TRẢ TRỄ TẠI NGÂN HÀNG', so='Bản hợp nhất 86 (2026), Điều 13 · Thông tư 31/2024, Điều 10 · Thông tư 15/2023, Điều 13', dau='ĐANG ÁP DỤNG', dieu=[
        ('Lãi trên phần gốc trễ', 'TỐI ĐA 150% LÃI CŨ'), ('Trễ từ 10 ngày', 'NHÓM 2, CẦN CHÚ Ý'), ('Trễ từ 91 ngày', 'NỢ XẤU, CÒN TRA ĐƯỢC TỚI 5 NĂM')]),
      say=("Còn để trễ? Lãi phần gốc trễ tối đa bằng một lần rưỡi lãi cũ. Nhưng cái giá lớn hơn là cái tên. Trễ từ mười ngày là vào nhóm hai, nợ cần chú ý. Trễ hơn chín mươi ngày là nợ xấu. "
           "Trung tâm thông tin tín dụng, nơi các ngân hàng tra lịch sử vay, có thể còn cung cấp chuyện nợ xấu tới sáu mươi tháng sau khi trả xong. Nên để trễ cũng chẳng phải đường rẻ.")),
 # ---- Chương 2
 D3('cf', (THANH, 'noi', 'smile'), (QUY, 'noi', 'worried'), 'SÁNG THỨ BẢY 26/12 · QUÁN CÀ PHÊ', ('"VÀI NGÀY LÀ XONG', 'ANH LO GÌ"'),
    ("Sáng thứ Bảy, anh Quý gặp Thạnh, người chuyên cho vay đáo hạn. Thạnh nói gọn: một tỷ, năm ngày, mười hai triệu. Anh đưa hợp đồng vay ngân hàng cho bên em xem, sáng hôm trả nợ là có tiền."),
    ch='Chương 2 – Người cho vay nóng'),
 dict(k='giay', cap=('TỜ GIẤY VIẾT TAY', 'CÓ MỘT CHỮ BỊ GẠCH'), cols=CC, moc=True, giay=dict(
        tieu_de='GIẤY VAY TIỀN (VIẾT TAY)', so='Tờ giấy Thạnh đưa · mức tiền theo giá báo Người Lao Động ghi năm 2024', dau='CHƯA KÝ', dieu=[
        ('Số tiền vay', '1 TỶ ĐỒNG'), ('(chữ bị gạch, mờ mực), 5 ngày', '12 TRIỆU'), ('Quá 5 ngày, mỗi ngày', '2,3 TRIỆU')]),
      say=("Thạnh chìa ra một tờ giấy viết tay. Có thêm dòng nhỏ: quá năm ngày, mỗi ngày trả thêm hai triệu ba trăm nghìn. Ở dòng tiền phải trả có một chữ bị gạch, thay bằng chữ khác. Anh Quý hỏi sao gạch. Thạnh cười: viết nhầm thôi anh.")),
 dict(k='bars', anh=SG, cap=('VAY NÓNG 1 TỶ, DÙNG 3 NGÀY', 'MẤT 12 ĐẾN 28 TRIỆU'), cols=CR, moc=True,
      top='TRIỆU ĐỒNG, VAY 1 TỶ DÙNG 3 NGÀY · GIÁ HAI NGƯỜI LÀM DỊCH VỤ BÁO · NGƯỜI LAO ĐỘNG 17/7/2024',
      bars=[('Gói 5 ngày', 12, R_, '12'), ('Gói 7 ngày', 28, R_, '28')],
      say=("Giá ấy có thật. Năm hai nghìn không trăm hai mươi tư, báo Người Lao Động hỏi hai người làm dịch vụ. Một người lấy đúng mười hai triệu. Người kia bán gói bảy ngày, hai mươi tám triệu, dùng ba ngày cũng không bớt.")),
 dict(k='text', anh=DUONG, cap=('3.000 ĐỒNG MỖI TRIỆU MỖI NGÀY', 'VỤ HƯNG YÊN: ĐÃ BỊ KHỞI TỐ'), cols=CR,
      say=("Còn tính từng ngày, như một vụ cho vay ở Hưng Yên năm ngoái, ba nghìn đồng mỗi triệu, thì ba ngày là chín triệu. Nghe rẻ nhất, nhưng người cho vay vụ đó đã bị khởi tố, vụ án còn đang điều tra.")),
 dict(k='text', anh=XE, cap=('GIÁ NĂM 2024', 'NAY MỖI NƠI MỖI KHÁC'), cols=CC,
      say=("Giá nay mỗi nơi mỗi khác. Anh Quý nhẩm: mười hai triệu, bằng tiền lời mấy xe cát, thôi cũng ráng.")),
 D3('pk', (MAN, 'noi', 'worried'), (QUY, 'noi', 'worried'), 'TỐI CHỦ NHẬT 27/12 · NHÀ ANH QUÝ', ('"HAY MÌNH HỎI', 'BÀ CON CHO CHẮC?"'),
    ("Tối Chủ nhật, chị Mận bàn hay hỏi mượn bà con. Chị gọi ba nhà, nhà nào nghe tới hai chữ đáo hạn cũng ngập ngừng."), nguoc=True),
 dict(k='giay', cap=('NÓI VAY ĐỂ ĐÁO HẠN', 'RỒI CHIẾM ĐOẠT 8,4 TỶ'), cols=CR, moc=True, giay=dict(
        tieu_de='MỘT VỤ ĐÃ XỬ Ở TP.HCM', so='Tiền Phong 10/11/2026 · án sơ thẩm', dau='TIN THẬT', dieu=[
        ('Lý do đưa ra', 'VAY ĐỂ ĐÁO HẠN'), ('Mấy lần đầu', 'TRẢ ĐỦ GỐC, LÃI'), ('Chiếm đoạt', '8,4 TỶ'), ('Mức án', '15 NĂM TÙ')]),
      say=("Bà con sợ cũng có lý. Tháng Mười Một năm ngoái, tòa ở Thành phố Hồ Chí Minh tuyên mười lăm năm tù một giám đốc. Người này nói vay tiền để đáo hạn, mấy lần đầu trả đủ cả gốc lẫn lãi, rồi vay lớn và cắt liên lạc. "
           "Số tiền chiếm đoạt là tám tỷ bốn trăm triệu đồng. Nên người cho vay cũng sợ mất tiền.")),
 # ---- Chương 3
 D3('nh', (QUY, 'noi', 'worried'), (MAN, 'noi', 'worried'), 'SÁNG THỨ HAI 28/12 · QUẦY TÍN DỤNG', ('"CÓ CÁCH NÀO', 'KHỎI VAY NGOÀI KHÔNG EM?"'),
    ("Sáng thứ Hai, hai vợ chồng ra ngân hàng. Anh Quý hỏi thẳng: có cách nào khỏi vay ngoài không? Nhân viên nói có thể nộp đơn xin gia hạn, tức lùi ngày trả. Ngân hàng xét xem mình còn khả năng trả hay không. "
     "Nhưng khoản đã gia hạn thường bị xếp vào nợ xấu, sau này vay khó hơn."), nv=True, ch='Chương 3 – Hỏi cho hết đường'),
 dict(k='giay', cap=('NHỜ NGÂN HÀNG KHÁC', 'PHẢI TÍNH TỪ SỚM'), cols=CC, moc=True, giay=dict(
        tieu_de='VAY NGÂN HÀNG KHÁC ĐỂ TRẢ NỢ', so='Quy định cho vay của NHNN, Điều 8 khoản 6 · bản hợp nhất 86, 2026', dau='ĐANG ÁP DỤNG', dieu=[
        ('Dùng để', 'TRẢ NỢ TRƯỚC HẠN'), ('Thời hạn mới', 'KHÔNG QUÁ PHẦN CÒN LẠI'), ('Khoản vay cũ', 'CHƯA TỪNG LÙI HẠN')]),
      say=("Vậy vay ngân hàng khác trả cho ngân hàng này? Quy định cho phép, nhưng chỉ để trả nợ trước hạn, khoản cũ chưa từng lùi ngày, và thời hạn vay mới không được dài hơn phần còn lại. "
           "Nhà anh Quý chỉ còn hai ngày, nên đường này coi như đóng.")),
 D3('nh', (MAN, 'noi', 'worried'), (QUY, 'noi', 'worried'), 'SÁNG THỨ HAI 28/12 · QUẦY TÍN DỤNG', ('"TRẢ XONG', 'CÓ CHẮC VAY LẠI KHÔNG EM?"'),
    ("Chị Mận hỏi thêm: trả xong, có chắc vay lại được không em? Nhân viên lắc đầu: phải xem lại hồ sơ, sổ sách, tài sản. Chị nhìn sang chồng. Anh Quý im lặng gấp cuốn sổ tay."), nguoc=True, nv=True),
 dict(k='giay', cap=('HÀ NỘI, THÁNG 6/2018', 'VAY NGOÀI 12,3 TỶ'), cols=CC, moc=True, giay=dict(
        tieu_de='LẦN TRƯỚC: HÀ NỘI, NĂM 2018', so='VnEconomy 7/12/2022, theo cáo trạng', dau='TIN CŨ', dieu=[
        ('Vay ngoài để đáo hạn', '12,3 TỶ'), ('Ngân hàng đưa tiền', 'SÁNG HÔM SAU'), ('Tiền lãi phải trả', '175 TRIỆU')]),
      say=("Lần trước có một vụ nổi tiếng ở Hà Nội. Theo bản buộc tội của viện kiểm sát, đó là tháng Sáu năm hai nghìn không trăm mười tám. Một người vay ngoài mười hai tỷ ba trăm triệu để đáo hạn. Ngay sáng hôm sau ngân hàng đưa tiền. Tiền lãi: một trăm bảy mươi lăm triệu. "
           "Mỗi tỷ hơn mười bốn triệu, chỉ qua một đêm. Nhóm cho vay về sau bị truy tố tội cho vay lãi nặng.")),
 dict(k='checklist', anh=SG, cap=('HÀ NỘI 2018, NHÀ QUÝ 2026', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: vay ngoài trả ngân hàng', V_), ('Giống: chờ ngân hàng cho vay lại', V_), ('Khác: họ bị cáo buộc chiếm đoạt', X_), ('Khác: công ty vay, đây là tiệm', X_)],
      say=("Hai điểm giống: đều vay ngoài để trả ngân hàng, và đều trông vào khoản vay lại. Hai điểm khác: người vay vụ kia bị cáo buộc chiếm đoạt tiền, còn anh Quý làm ăn thật; "
           "và bên kia là công ty đứng vay, còn đây là một tiệm gia đình.")),
 dict(k='noti', cap=('BA CÂU HỎI', 'TRONG ĐIỆN THOẠI ANH QUÝ'), cols=CC, moc=True, noti=dict(gio='21:05', ngay='Thứ Hai 28/12', items=[
        ('Ghi chú', 'Câu 1', 'Số 3, sao cứ thấy lo?', V_),
        ('Ghi chú', 'Câu 2', 'Chữ bị gạch, vốn là chữ gì?', V_),
        ('Ghi chú', 'Câu 3', 'Còn tờ giấy xanh thì sao?', V_)]),
      say=("Tối đó anh Quý ghi ba câu. Số ba, sao cứ thấy lo? Chữ bị gạch, vốn là chữ gì? Còn tờ giấy xanh thì sao?")),
 # ---- Chương 4
 D3('vp', ('huy', 'chitay', 'smile'), None, 'GỌI VIDEO · CHI TIẾT 1 · SỐ 3 TRONG TIN NHẮN', ('CHI TIẾT 1: SỐ 3', 'LÀ 3 NGÀY LÀM VIỆC'),
    ("Thứ Ba, anh Quý gọi video hỏi em. Em ghép lần lượt. Một, số ba. Ngân hàng nói ba ngày làm việc, nghĩa là chỉ đếm những ngày họ mở cửa. Mà giữa chừng có Tết Dương lịch, rồi tới cuối tuần. "
     "Anh thử lật tờ lịch ra đếm coi, thấy khác liền."),
    ch='Chương 4 – Huy Nguyễn ghép ba chi tiết'),
 dict(k='giay', cap=('3 NGÀY LÀM VIỆC', 'LÀ 6 NGÀY TIỀN LÃI'), cols=CR, moc=True, giay=dict(
        tieu_de='TỜ LỊCH, TRẢ NỢ THỨ TƯ 30/12', so='Ngân hàng nghỉ Tết Dương lịch và cuối tuần', dau='EM ĐẾM', dieu=[
        ('Thứ Năm 31/12', 'NGÀY 1'), ('Từ 1/1 đến 3/1', 'NGHỈ'), ('Thứ Hai 4/1', 'NGÀY 2'), ('Thứ Ba 5/1', 'NGÀY 3')]),
      say=("Ngân hàng đếm ba ngày. Nhưng ba ngày nghỉ ở giữa, tiền vay nóng vẫn chạy. Cộng lại là sáu ngày.")),
 dict(k='bars', anh=SG, cap=('CÙNG 1 TỶ VAY NÓNG', 'CHỜ CÀNG LÂU CÀNG ĐẮT'), cols=CR, moc=True,
      top='TRIỆU ĐỒNG · GÓI 12 TRIỆU/5 NGÀY, QUÁ HẠN 2,3 TRIỆU/NGÀY (NGƯỜI LAO ĐỘNG 17/7/2024) · EM TÍNH',
      bars=[('3 ngày', 12, V_, '12'), ('6 ngày', 14.3, V_, '14,3'), ('19 ngày', 44.2, R_, '44,2')],
      say=("Sáu ngày thì tốn mười bốn triệu ba trăm nghìn. Còn nếu ngân hàng không cho vay lại, anh phải đợi khách trả ngày mười tám tháng Một. Mười chín ngày, hơn bốn mươi tư triệu. "
           "Khách lại dời nữa, thì mỗi tuần thêm hơn mười sáu triệu, mà món nợ một tỷ vẫn nguyên.")),
 D3('vp', ('huy', 'chitay', 'smile'), None, 'GỌI VIDEO · CHI TIẾT 2 · CHỮ BỊ GẠCH', ('CHI TIẾT 2: CHỮ "LÃI"', 'BỊ SỬA THÀNH CHỮ "PHÍ"'),
    ("Chi tiết hai, chữ bị gạch. Nhìn kỹ dưới nét mực là chữ lãi, sửa thành chữ phí. Gọi là phí thì nghe như trả một lần rồi thôi. Anh chị cứ làm một phép tính: lấy số tiền chia cho số ngày. "
     "Mười hai triệu chia cho năm ngày, nhân lên cả năm, là gần tám mươi tám phần trăm. Còn nếu chỉ dùng ba ngày mà vẫn trả đủ, thì tới một trăm bốn mươi sáu phần trăm."), nguoc=True),
 dict(k='bars', anh=SG, cap=('1 TỶ, MỖI NGÀY', 'TRẢ BAO NHIÊU TIỀN LÃI?'), cols=CR, moc=True,
      top='TRIỆU ĐỒNG MỖI NGÀY TRÊN 1 TỶ · LÃI NGÂN HÀNG 9%/NĂM LÀ GIẢ ĐỊNH · EM TÍNH',
      bars=[('Ngân hàng 9%', 0.25, G_, '0,25'), ('Trần luật 20%', 0.55, X_, '0,55'), ('Gói 5 ngày', 2.4, R_, '2,4')],
      say=("Bộ luật Dân sự cho thỏa thuận cao nhất hai mươi phần trăm mỗi năm. Với một tỷ, tức chừng năm trăm năm mươi nghìn mỗi ngày. Phần vượt không có hiệu lực. Tờ giấy của Thạnh cao hơn bốn lần mức trần ấy.")),
 dict(k='giay', cap=('TỪ 100%/NĂM', 'CÓ THỂ THÀNH TỘI HÌNH SỰ'), cols=CR, moc=True, giay=dict(
        tieu_de='TỘI CHO VAY LÃI NẶNG', so='Báo Lào Cai 9/10/2026 (Điều 201 đang áp dụng) · Bộ luật Hình sự 36/2026/QH16, Điều 184', dau='SẮP THAY 1/3/2027', dieu=[
        ('Lãi từ 100%/năm VÀ thu lợi bất chính', 'TỪ 30 TRIỆU'), ('Khung đầu, nay', 'PHẠT 50 ĐẾN 200 TRIỆU'), ('Khung đầu, từ 1/3/2027', '100 ĐẾN 400 TRIỆU, HOẶC TÙ')]),
      say=("Lãi từ một trăm phần trăm mỗi năm, cộng thu lợi bất chính từ ba mươi triệu, tức phần lãi ăn vượt mức luật cho, thì có thể thành tội. Hiện nay, khung nặng hơn mới có án tù. Từ mùng một tháng Ba, ngay khung đầu đã có.")),
 D3('vp', ('huy', 'chitay', 'smile'), None, 'GỌI VIDEO · CHI TIẾT 3 · TỜ GIẤY XANH', ('CHI TIẾT 3: GIẤY XÁC NHẬN NỢ', '1,1 TỶ, KHÁCH ĐÃ KÝ'),
    ("Chi tiết ba, tờ giấy xanh. Chị Mận chụp gửi qua: đó là giấy đối chiếu công nợ, khách đã ký nhận còn nợ một tỷ một trăm triệu. Nó làm được hai việc. "
     "Với ngân hàng, nó cho thấy mình có nguồn trả thật. Với khách, nó là cớ để thương lượng: trả sớm thì bớt."), nguoc=True),
 dict(k='giay', cap=('BỚT CHO KHÁCH 10 TRIỆU', 'ĐỂ TIỀN VỀ TRƯỚC HẠN'), cols=CC, moc=True, giay=dict(
        tieu_de='NẾU KHÁCH CHỊU TRẢ SỚM 1 TỶ', so='Ví dụ nhà anh Quý · mức bớt là giả định', dau='EM TÍNH', dieu=[
        ('Khách trả ngay', '1 TỶ'), ('Bớt cho khách', '10 TRIỆU'), ('Còn lại, hẹn 18/1', '90 TRIỆU')]),
      say=("Giả sử bớt cho khách mười triệu, đổi lấy một tỷ về ngay. Mười triệu cũng là tiền, nhưng mất một lần là hết. Vay nóng sáu ngày, tính kiểu nào cũng hơn mười bốn triệu, mà còn treo câu hỏi có được vay lại không. "
           "Tất nhiên, không phải khách nào cũng chịu.")),
 D3('vp', ('huy', 'chitay', 'smile'), None, 'GỌI VIDEO · TRẢ LỜI CÂU HỎI CỦA ANH QUÝ', ('NGÀY TRẢ ĐƯỢC NỢ NÓNG', 'AI QUYẾT ĐỊNH?'),
    ("Vậy vay nóng ba ngày mất bao nhiêu? Trên giấy là mười hai triệu. Ngoài đời, số ấy do ngày tiền về quyết định, mà ngày đó lại nằm trong tay ngân hàng và khách hàng, không nằm trong tay anh. Chưa chắc ngày về thì đừng tin con số trên giấy.")),
 dict(k='call', cap=('CHIỀU THỨ BA 29/12', 'GỌI CHO KHÁCH CÔNG TRÌNH'), cols=CC, moc=True, call=dict(ten='Khách công trình', phu='Đang gọi', mau=G_, loi=[
        'Trả trước 1 tỷ, em bớt 10 triệu', 'Bớt thật không đó?', 'Ừ, sáng mai tôi chuyển']),
      say=("Chiều đó anh Quý gọi khách công trình: trả trước một tỷ, em bớt mười triệu. Bên kia nghĩ một lúc, rồi chịu, hẹn sáng mai chuyển.")),
 # ---- Chương 5
 dict(k='cards', ch='Chương 5 – Ba con đường khi nợ tới hạn', anh=TOI, cap=('3 CON ĐƯỜNG', 'KHI TIỀN VỀ TRỄ'), cols=CC, moc=True,
      cards=[('THU TIỀN SỚM', 'Bớt 10 triệu, chỉ một lần', 'Khách có thể không chịu'), ('XIN NGÂN HÀNG LÙI HẠN', 'Lãi vẫn theo ngân hàng', 'Thường bị xếp nợ xấu'), ('VAY NÓNG (GIÁ 2024)', '6 ngày mất 14,3 triệu mỗi tỷ', 'Kẹt nếu không được vay lại')],
      say=("Ba con đường, đường nào cũng có giá. Một, thu tiền sớm: mất phần bớt, và khách có thể không chịu. Hai, xin ngân hàng lùi hạn, trước hoặc trong mười ngày kể từ ngày tới hạn: lãi nhẹ hơn nhiều, nhưng thường bị xếp nợ xấu. "
           "Ba, vay nóng: nhanh nhất, đắt nhất, và dễ kẹt nhất nếu không được vay lại.")),
 D3('nh', (QUY, 'noi', 'relief'), (MAN, 'noi', 'smile'), 'SÁNG THỨ TƯ 30/12 · QUẦY GIAO DỊCH', ('1 TỶ NỘP ĐÚNG HẠN', 'KHÔNG VAY NÓNG ĐỒNG NÀO'),
    ("Sáng thứ Tư, tiền về. Hai vợ chồng ra quầy nộp đủ gốc, đúng hạn, cầm biên lai. Hồ sơ vay lại thì vẫn phải chờ. Nhưng chờ mấy ngày cũng không còn ai tính tiền theo ngày với anh nữa."), nv=True),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=SG, cap=('PHÉP THỬ 5 PHÚT', 'TIỀN VỀ LỆCH MẤY NGÀY?'), cols=CC, moc=True,
      items=[('A. Tiền về trước hoặc đúng ngày', G_), ('B. Về trễ dưới 10 ngày', V_), ('C. Trễ hơn, hoặc chưa biết', R_)],
      say=("Phép thử năm phút. Lấy tờ giấy, kẻ hai cột. Cột trái ghi ngày khoản nợ tới hạn. Cột phải ghi ngày tiền chắc chắn về, có giấy tờ, không phải lời hứa. Lệch nhau mấy ngày? "
           "A, tiền về trước hoặc đúng ngày. B, về trễ dưới mười ngày. C, trễ từ mười ngày trở lên, hoặc chưa biết. Nhà anh Quý lúc đầu lệch mười chín ngày, rơi vào C. "
           "B cũng đã là trễ hạn, vẫn bị tính lãi trễ. Ở B hay C, nên gặp ngân hàng và khách nợ mình từ sớm, đừng đợi tuần cuối.")),
 dict(k='noti', cap=('3 ĐIỀU NÊN THEO DÕI', 'KHI NHÀ CÓ KHOẢN VAY'), cols=CC, moc=True, noti=dict(gio='18:20', ngay='Chủ nhật 3/1', items=[
        ('Ghi chú', 'Điều 1', 'Ngày tới hạn có vướng ngày nghỉ?', V_),
        ('Ghi chú', 'Điều 2', 'Tiền lãi quy ra mỗi ngày', V_),
        ('Ghi chú', 'Điều 3', 'Giấy đối chiếu nợ của khách', V_)]),
      say=("Ba điều nên theo dõi. Một, ngày tới hạn có vướng lễ hay Tết Nguyên đán không. Hai, mọi khoản vay đều quy ra tiền lãi mỗi ngày. Ba, ai nợ mình thì có giấy đối chiếu, có chữ ký.")),
 D3('cf', (MAN, 'noi', 'smile'), (QUY, 'noi', 'relief'), 'KẾT · CHỦ NHẬT 3/1 · QUÁN CÀ PHÊ', ('"SỐ 3 CỦA ANH', 'SUÝT NỮA ĐẮT GHÊ"'),
    ("Chủ nhật, hai vợ chồng ngồi quán cà phê. Thạnh đi ngang, hỏi anh còn cần không. Anh Quý lắc đầu. Chị Mận chỉ vào số ba trong sổ tay, cười: số ba của anh, suýt nữa đắt ghê."), ch='Kết'),
 dict(k='end', cap=('A, B HAY C?', 'TIỀN VỀ LỆCH MẤY NGÀY'), cols=CC,
      say=("Khoản nợ gần nhất của nhà anh chị, tiền về lệch mấy ngày so với ngày phải trả? A, về trước hoặc đúng ngày. B, trễ dưới mười ngày. Hay C, trễ hơn, hoặc chưa biết?")),
]
for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Đáo Hạn Ngân Hàng 1 Tỷ: Vay Nóng 3 Ngày Mất Bao Nhiêu?'
MT = ("Đáo hạn ngân hàng 1 tỷ đồng mà tiền hàng chưa về, vay nóng vài ngày để trả thì mất bao nhiêu? Anh Quý, 45 tuổi, có tiệm vật liệu xây dựng ở Quảng Ngãi, còn 6 ngày để xoay. "
      "Một người quen nói vay nóng vài ngày là xong. Ba chi tiết, một vụ ở Hà Nội năm 2018 và một phép thử 5 phút cho nhà mình. Khoản vay và tiền hàng trong phim là ví dụ để minh họa cách tính; từng trường hợp cụ thể anh chị hỏi ngân hàng đang cho vay.\n\n"
      "Nguồn số liệu (nên xem hết phim rồi đọc):\n"
      "• Người Lao Động 17/7/2024 – mức tiền hai người làm dịch vụ đáo hạn báo cho khoản 1 tỷ đồng: 12 triệu cho 5 ngày (quá 5 ngày mỗi ngày 2,3 triệu) và 28 triệu cho 7 ngày\n"
      "• Báo Lào Cai 9/10/2026 – vụ khởi tố tại Hưng Yên ngày 5/10/2026 (đang điều tra; bài không nói khoản vay này để đáo hạn); giới hạn theo Điều 468 Bộ luật Dân sự; Điều 201 Bộ luật Hình sự đang áp dụng (khung hai, thu lợi từ 100 triệu, có án tù 6 tháng đến 3 năm; cũng áp dụng khi thu lợi dưới 30 triệu nhưng đã bị xử phạt hoặc kết án về hành vi này)\n"
      "• Bộ luật Hình sự số 36/2026/QH16, Điều 184 – thông qua 20/11/2026, hiệu lực 1/3/2027\n"
      "• Văn bản hợp nhất 86/VBHN-NHNN năm 2026 (Thông tư 39/2016, sửa đổi gần nhất bởi Thông tư 29/2026) – Điều 8, Điều 13, Điều 19: cho vay, trễ hạn, lùi hạn trả nợ\n"
      "• Thông tư 31/2024/TT-NHNN – nhóm nợ theo số ngày quá hạn (trễ dưới 10 ngày vẫn có thể ở nhóm 1 nếu được đánh giá có khả năng thu hồi đủ); Thông tư 15/2023/TT-NHNN (sửa đổi bởi Thông tư 46/2026), Điều 13 – thông tin tiêu cực được cung cấp tối đa 5 năm kể từ ngày kết thúc; theo Thời báo Ngân hàng (CafeF đăng lại 2/10/2026), nợ nhóm 2 tối đa 1 năm\n"
      "• Tiền Phong 10/11/2026 – vụ án sơ thẩm tại TAND TP.HCM\n"
      "• VnEconomy 7/12/2022 – vụ vay ngoài để đáo hạn ở Hà Nội năm 2018, theo cáo trạng\n"
      "• Em tự tính: số tiền cho 1 tỷ đồng theo các mức trên; một năm tính 365 ngày. Lãi ngân hàng 9%/năm và khoản bớt cho khách là giả định. Mức năm 2024 chỉ để tham khảo, mỗi nơi mỗi khác. Mốc A, B, C là mốc tự đặt.\n\n"
      "Tin vĩ mô, chính sách chạm túi tiền cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2027-01-05', gio_goi_y='17:00', gio='17:00', nhac='lofi', can_duyet='QL1 tự duyệt (tu_duyet_video_dai_0112)',
    du_phong='Mức 12 và 28 triệu là giá báo Người Lao Động ghi 17/7/2024, thẻ và badge có ghi năm. link_web là đường dẫn dự kiến, trang /hoc/ chưa tạo. Đã có phim cùng đề rộng 12/12/2026 (CH1212DH), khác truyện và manh mối.',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    link_web='https://chungkhoanhuynguyen.com/hoc/dao-han-ngan-hang-1-ty-vay-nong-3-ngay-mat-bao-nhieu.html',
    tags=['đáo hạn ngân hàng', 'vay nóng', 'đáo hạn ngân hàng là gì', 'phí đáo hạn ngân hàng', 'vay đáo hạn', 'dịch vụ đáo hạn', 'lãi suất vay nóng', 'cho vay lãi nặng', 'nợ quá hạn', 'nợ xấu',
          'gia hạn nợ', 'chứng khoán Huy Nguyễn'],
    bia_hook=['NỢ TỚI HẠN', 'AI CỨU ĐÂY???'], badge='TIỀN HÀNG CHƯA VỀ', bia_anh=SG,
    bia_hook_b=['12 TRIỆU', 'HAY 28 TRIỆU?'], badge_b='GIÁ VAY 1 TỶ, NĂM 2024',
    bia_hook_c=['VAY NÓNG', 'LIỆU CÓ XONG?'], badge_c='CHUYỆN QUÝ VÀ MẬN',
    reel_hook='VAY NÓNG 1 TỶ ĐỒNG|MẤT BAO NHIÊU TIỀN???',
    fb_post=("Khoản vay 1 tỷ tới hạn mà tiền hàng chưa về. Vay nóng vài ngày để trả ngân hàng thì mất bao nhiêu?\n"
             "👉 Năm 2024, báo Người Lao Động hỏi giá hai người làm dịch vụ: 12 triệu cho 5 ngày, hoặc 28 triệu cho 7 ngày.\n"
             "👉 Ngân hàng không được cho vay để trả nợ cho chính mình, nên phải trả hết gốc trước rồi mới được xét vay lại.\n"
             "Ba chi tiết và một phép thử 5 phút cho nhà đang có khoản vay.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}

os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: ĐÁO HẠN 1 TỶ, VAY NÓNG 3 NGÀY (biên kịch 2/1/2027). %d cảnh 3D.\n" % n3 +
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    tong = sum(len(c['say'].split()) for c in S); t3 = sum(len(c['say'].split()) for c in S if c['k'] == '3d')
    tp = sum(len(c['say'].split()) for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    ntp = sum(1 for c in S if c['k'] in ('call', 'chat', 'noti', 'giay'))
    print('3D theo lời: %.1f%% (%d cảnh) | điện thoại/giấy %.1f%% lời, %d/%d cảnh' % (100 * t3 / tong, n3, 100 * tp / tong, ntp, len(S)))
    print('ảnh thật File:', sum(1 for c in S if str(c.get('anh', '')).startswith('File:')), '| nến', sum(1 for c in S if c.get('chart')))
    from collections import defaultdict
    bc = defaultdict(int)
    for c in S:
        if c['k'] == '3d': bc[c['set']] += len(c['say'].split())
    print('bối cảnh 3D:', {k: '%.1f%%' % (100 * v / t3) for k, v in bc.items()}, '| số bối cảnh', len(bc))
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
