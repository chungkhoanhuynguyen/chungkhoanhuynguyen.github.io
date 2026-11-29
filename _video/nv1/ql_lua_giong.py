# -*- coding: utf-8 -*-
# NV1 30/11/2026 00:36 – VIDEO DÀI kênh chính "AI nhái giọng chỉ cần 3 giây – người Việt mất 18.900 tỷ: cả nhà cần 1 câu mật khẩu?"
# Lý do chọn: Short kênh chính "Câu mật khẩu của cả nhà – cách chặn lừa đảo giả giọng" +808 view 7 ngày (bao_cao 29/11, top 4) → luật >800 view làm bản dài ≤5 ngày;
#   chỉ đạo shorts_chinh_tui_tien_2811: lừa đảo là đề túi tiền gia đình. Không trùng 7 ngày (chưa có video dài về lừa đảo giả giọng).
# Nguồn (agent mở từng trang 30/11/2026, trích nguyên văn):
#  - Tuổi Trẻ 16/12/2024 (khảo sát NCA 2024): người Việt mất 18.900 tỷ năm 2024; cứ 220 người dùng điện thoại thông minh có 1 nạn nhân; 62,08% từng nhận cuộc gọi mạo danh công an, toà án, thuế, ngân hàng.
#  - VietNamNet 7/1/2026 (NCA + Bộ Công an): 11 tháng 2025 thiệt hại trên 6.000 tỷ; tỷ lệ nạn nhân 1/555; chỉ 32,12% nạn nhân báo cơ quan chức năng.
#  - Đại biểu Nhân dân 14/5/2026 (Phó Cục trưởng A05): năm 2025 thiệt hại ước vượt 8.000 tỷ.
#  - VOV 30/12/2025 (Bộ Công an): từ 2020 hơn 24.000 vụ, gần 40.000 tỷ.
#  - Tiền Phong 13/11/2026: 9 tháng 2026 hơn 1.800 vụ lừa đảo trực tuyến, giảm 20% cùng kỳ.
#  - McAfee 2023 (BusinessWire 1/5/2023): 3 giây âm thanh đủ để nhái giọng; 70% người lớn không tự tin phân biệt giọng thật và giọng nhái.
#  - Fortune 17/5/2024: Arup (Hồng Kông) mất 25,6 triệu USD qua 15 lần chuyển sau cuộc gọi video deepfake giả giám đốc tài chính.
#  - Đại Đoàn Kết 19/6/2023: Thanh Hoá, một phụ nữ mất gần 350 triệu – kẻ gian chiếm Facebook của chị gái (ở Nhật), gọi video deepfake vào nhóm gia đình.
#  - Znews 4/4/2023: cuộc gọi video giả người thân dưới 30 giây vẫn lừa được.
#  - LuatVietnam 27/12/2023: Quyết định 2345/QĐ-NHNN, từ 1/7/2024 chuyển trên 10 triệu/lần hoặc trên 20 triệu/ngày phải xác thực sinh trắc học.
#  - VietTimes 26/9/2024 (Vụ Thanh toán NHNN): tháng 8/2024 tài khoản liên quan lừa đảo giảm 72%, giao dịch lừa đảo giảm 50%.
#  - CafeF 8/10/2026 (NHNN): SIMO tới 28/9/2026 – 5,6 triệu lượt cảnh báo, hơn 1,9 triệu lượt dừng/huỷ giao dịch, trên 6.300 tỷ.
#  - Tiền Phong 12/5/2026: 50% nạn nhân lừa đảo tài chính trên hệ thống MoMo là sinh viên dưới 22 tuổi.
#  - Báo Đầu tư 22/9/2020: 6 tháng đầu 2020 có 776 vụ, giả danh công an, viện kiểm sát, toà án chiếm trên 65%; một vụ ở Hà Nội mất 13 tỷ.
#  - VTC News 15/3/2023: chiêu "con cấp cứu" Nam Từ Liêm, phụ huynh chuyển 200 triệu.
#  - CafeF 9/6/2026 (Công an tỉnh Ninh Bình): cuộc gọi rất ngắn, khuôn mặt thiếu biểu cảm là dấu hiệu deepfake.
#  - Công an tỉnh Tây Ninh 13/8/2026: gia đình thống nhất trước "mật khẩu an toàn" hoặc câu hỏi xác minh; không gọi lại số mới do người đang liên hệ cung cấp.
# Lưu ý số: 18.900 tỷ (2024, ước tính theo khảo sát NCA) và 6.000–8.000 tỷ (2025, Bộ Công an) KHÁC cách đếm → lời đọc nói rõ, không nói "giảm".
# Số tự tính: 1,9 triệu lượt ÷ 5,6 triệu lượt = 34% lượt cảnh báo dẫn tới dừng/huỷ.
# Trang, Hùng (chồng), Tú (em trai Trang ở Nhật), bố Trang là nhân vật hư cấu. Không logo ngân hàng thật, không hô mua bán.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261130_0100'
KEY = 'CH0112LD'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
CAM_VP = {'from': [[0.9, 1.5, 4.4], [0.3, 1.3, -1.0], 44], 'to': [[0.6, 1.45, 3.4], [0.2, 1.35, -1.2], 39]}
SOFA_T = [0.35, 0, -1.85]; SOFA_P = [1.65, 0, -1.85]
CAM_PK = {'from': [[1.0, 1.3, 2.6], [1.0, 0.9, -1.8], 38], 'to': [[1.0, 1.25, 2.0], [1.0, 0.9, -1.8], 33]}

S = [
 dict(k='call', ch='Mở đầu', cap=('"CHỊ ƠI, CHUYỂN GẤP', 'CHO EM 80 TRIỆU"'), cols=CR, call=dict(ten='Tú (em trai)', phu='Cuộc gọi video · 0:08', mau=R_, loi=[
        'Chị ơi, đồng nghiệp em cấp cứu', 'Chuyển gấp giúp em 80 triệu', 'Mạng yếu, em nhắn số tài khoản']),
      say=("Chín giờ bốn mươi tối, điện thoại chị Trang rung. Cuộc gọi video từ tài khoản của Tú, em trai chị đang làm việc ở Nhật. "
           "Khuôn mặt hơi mờ, giọng đúng giọng Tú: chị ơi, đồng nghiệp em đang cấp cứu, chuyển gấp giúp em tám mươi triệu. "
           "Tám giây sau cuộc gọi tắt, kèm một dòng: mạng yếu, em nhắn số tài khoản.")),
 dict(k='bignum', short=True, anh=HN, cap=('AI NHÁI GIỌNG', 'CHỈ CẦN 3 GIÂY'), cols=CR,
      value=3, fmt='{:,.0f}', unit=' GIÂY', top='GIỌNG NÓI ĐỦ ĐỂ AI NHÁI · BÁO CÁO MCAFEE 2023', sub='70% người lớn được hỏi không tự tin phân biệt giọng thật, giọng nhái', col=R_,
      say=("Ba giây. Theo báo cáo của hãng bảo mật McAfee, chỉ cần khoảng ba giây giọng nói, công cụ AI đã nhái được giọng một người. "
           "Phần lớn người lớn được hỏi không tự tin phân biệt được giọng thật với giọng nhái.")),
 dict(k='bignum', anh=HCM, cap=('NGƯỜI VIỆT MẤT', '18.900 TỶ NĂM 2024'), cols=CR,
      value=18900, fmt='{:,.0f}', unit=' TỶ', top='THIỆT HẠI DO MỌI KIỂU LỪA ĐẢO NĂM 2024 · KHẢO SÁT NCA, TUỔI TRẺ 16/12/2024', sub='Cứ 220 người dùng điện thoại thông minh, 1 người là nạn nhân', col=R_,
      say=("Còn ở Việt Nam, theo khảo sát của Hiệp hội An ninh mạng quốc gia, riêng năm hai nghìn không trăm hai mươi tư, người Việt mất khoảng mười tám nghìn chín trăm tỷ đồng. Đó là thiệt hại của mọi kiểu lừa đảo cộng lại. "
           "Khi kẻ gian đã có cả giọng nói, nhà mình chặn bằng gì? Cuối phim em chỉ anh chị một câu hỏi năm phút là đặt xong.")),
 dict(k='3d', set='phongkhach', light='day', cam=CAM_PK, label='TỐI THỨ HAI · NHÀ TRANG VÀ HÙNG',
      cast=[{'a': 'trang', 'p': SOFA_T, 'act': 'dienthoai', 'ngoi': True, 'expr': 'worried'},
            {'a': 'hung', 'p': SOFA_P, 'act': 'noi', 'ngoi': True, 'expr': 'worried'}],
      cap=('"GIỌNG ĐÚNG THẰNG TÚ', 'MÀ SAO EM THẤY LẠ"'), cols=CC,
      say=("Em, Huy Nguyễn, kể chuyện chị Trang và anh Hùng. Nhân vật hư cấu, số liệu thật. Trang làm kế toán. "
           "Trang quay sang chồng: giọng đúng thằng Tú, mà sao em thấy lạ. Hùng bảo em trai vợ thì vợ biết rõ nhất, cứ hỏi thêm cho chắc.")),
 dict(k='checklist', anh=HN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Cuộc gọi chỉ 8 giây', V_), ('2. Tên chủ tài khoản lạ', V_), ('3. Câu đầu tiên "Tú" nói', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết, cuối phim sẽ cần đến. Một, cuộc gọi video chỉ kéo dài tám giây. "
           "Hai, tên chủ tài khoản nhận tiền không phải tên Tú. Ba, câu đầu tiên người trong cuộc gọi nói với Trang. Anh chị nghe lại thử, cuối phim em giải.")),
 # ---- Chương 1
 dict(k='chat', ch='Chương 1 – Tám giây và một số tài khoản', short=True, cap=('"EM ĐANG GẤP LẮM', 'CHỊ CHUYỂN LUÔN NHÉ"'), cols=CR, moc=True, chat=dict(ten='Tú (em trai)', tv='Đang hoạt động', gio='21:41', mau=R_, msgs=[
        ('Tú (em trai)', 'Chị chuyển vào tài khoản này giúp em'),
        ('Tú (em trai)', 'Tài khoản đồng nghiệp em, chị đừng lo'),
        ('me', 'Sao không gọi lại cho chị?'),
        ('Tú (em trai)', 'Em đang trong viện, gấp lắm chị ơi')]),
      say=("Tin nhắn đến liền. Số tài khoản kèm một câu: tài khoản của đồng nghiệp em, tên khác chị đừng lo. "
           "Trang hỏi sao không gọi lại. Bên kia trả lời đang ở trong viện, gấp lắm. Mỗi câu đều đẩy về một hướng: chuyển ngay, đừng hỏi.")),
 dict(k='noti', cap=('TRÊN 10 TRIỆU MỖI LẦN', 'PHẢI QUÉT KHUÔN MẶT'), cols=CC, moc=True, noti=dict(gio='21:43', ngay='Thứ Hai 30/11', items=[
        ('Ngân hàng', 'Ứng dụng ngân hàng', 'Giao dịch trên 10 triệu: vui lòng xác thực khuôn mặt', V_),
        ('Ngân hàng', 'Cảnh báo', 'Tài khoản nhận có dấu hiệu nghi vấn. Bạn có muốn tiếp tục?', R_)]),
      say=("Trang mở ứng dụng ngân hàng, gõ tám mươi triệu. Màn hình bắt quét khuôn mặt, vì từ tháng bảy năm hai nghìn không trăm hai mươi tư, chuyển trên mười triệu một lần phải xác thực sinh trắc học. "
           "Rồi một dòng cảnh báo hiện lên: tài khoản nhận có dấu hiệu nghi vấn.")),
 dict(k='bignum', short=True, anh=HCM, cap=('NGÂN HÀNG CẢNH BÁO', '5,6 TRIỆU LƯỢT'), cols=CC,
      value=5.6, fmt='{:,.1f}', unit=' TRIỆU LƯỢT', top='CẢNH BÁO GIAO DỊCH NGHI VẤN ĐẾN 28/9/2026 · NHNN, CAFEF 8/10/2026', sub='Hơn 1,9 triệu lượt dừng hoặc huỷ, trên 6.300 tỷ đồng', col=G_,
      say=("Dòng cảnh báo ấy không phải chuyện nhỏ. Theo Ngân hàng Nhà nước, tính đến cuối tháng chín năm nay, hệ thống đã gửi khoảng năm triệu sáu trăm nghìn lượt cảnh báo. "
           "Nhờ những cảnh báo ấy, hơn sáu nghìn ba trăm tỷ đồng giao dịch đã được khách dừng hoặc huỷ.")),
 dict(k='bignum', anh=HN, cap=('LƯỢT CẢNH BÁO', 'KHOẢNG 1/3 DỪNG LẠI'), cols=CR,
      value=34, fmt='{:,.0f}', unit='%', top='1,9 TRIỆU LƯỢT DỪNG ÷ 5,6 TRIỆU LƯỢT CẢNH BÁO · EM TỰ TÍNH', sub='Số lượt còn lại không được ghi nhận là dừng', col=R_,
      say=("Nhưng em chia thử hai con số. Cứ ba lượt cảnh báo, chỉ khoảng một lượt dừng lại. "
           "Hai lượt kia đi tiếp, có lần là giao dịch thật, có lần có thể không. Ngón tay của Trang cũng đang đặt trên nút tiếp tục.")),
 dict(k='giay', short=True, cap=('2023 Ở THANH HOÁ', 'MẤT GẦN 350 TRIỆU'), cols=CR, moc=True, giay=dict(
        tieu_de='MỘT VỤ THẬT NĂM 2023', so='Đại Đoàn Kết 19/6/2023', dau='VỤ THẬT', dieu=[
        ('Nơi xảy ra', 'THANH HOÁ'),
        ('Kẻ gian chiếm', 'FACEBOOK CHỊ GÁI Ở NHẬT'),
        ('Cách lừa', 'GỌI VIDEO GIẢ MẶT'),
        ('Số tiền mất', 'GẦN 350 TRIỆU')]),
      say=("Chuyện của Trang là hư cấu, nhưng kịch bản thì đã xảy ra thật. Năm hai nghìn không trăm hai mươi ba ở Thanh Hoá, kẻ gian chiếm tài khoản mạng xã hội của một người chị đang ở Nhật, "
           "rồi gọi video giả khuôn mặt vào nhóm chat gia đình. Người em mất gần ba trăm năm mươi triệu đồng.")),
 # ---- Chương 2
 dict(k='cards', ch='Chương 2 – Ai đang mắc bẫy', anh=HCM, cap=('BA CÁCH ĐẾM', 'ĐỀU LÀ HÀNG NGHÌN TỶ'), cols=CR, moc=True,
      cards=[('18.900 TỶ', 'Năm 2024', 'Khảo sát NCA'), ('HƠN 6.000 TỶ', '11 tháng năm 2025', 'NCA và Bộ Công an'), ('GẦN 40.000 TỶ', 'Cộng dồn 2020 đến 2025', 'Bộ Công an')],
      say=("Mỗi nơi đếm thiệt hại một kiểu, nhưng con số nào cũng là hàng nghìn tỷ. "
           "Theo Bộ Công an, cộng dồn từ năm hai nghìn không trăm hai mươi đến cuối năm ngoái, người Việt đã mất gần bốn mươi nghìn tỷ đồng.")),
 dict(k='chat', cap=('"CHẮC CHỈ NGƯỜI GIÀ', 'MỚI BỊ LỪA THÔI"'), cols=CC, moc=True, chat=dict(ten='Nhóm Kế toán', tv='6 thành viên', gio='21:45', mau=V_, msgs=[
        ('me', 'Có ai bị em trai gọi video xin tiền chưa?'),
        ('Chị Mai', 'Mấy vụ này toàn lừa người già thôi'),
        ('me', 'Em ba mươi tám tuổi đây chị')]),
      say=("Trang nhắn vội vào nhóm đồng nghiệp. Chị Mai trả lời ngay, như an ủi: mấy vụ này toàn lừa người già thôi. Trang đáp lại rằng chị mới ba mươi tám tuổi, và chị cũng đang suýt bấm.")),
 dict(k='bignum', short=True, anh=HN, cap=('CÚ LẬT: TRÊN MỘT VÍ ĐIỆN TỬ', '1/2 NẠN NHÂN LÀ SINH VIÊN'), cols=CR,
      value=50, fmt='{:,.0f}', unit='%', top='NẠN NHÂN LỪA ĐẢO TÀI CHÍNH TRÊN MOMO · TIỀN PHONG 12/5/2026', sub='Là sinh viên dưới 22 tuổi', col=R_,
      say=("Và đây là cú lật. Theo dữ liệu của ví điện tử MoMo, báo Tiền Phong đăng tháng năm năm nay, một nửa số người dùng bị lừa mà ví ghi nhận là sinh viên dưới hai mươi hai tuổi. "
           "Người trẻ quen điện thoại, nhưng quen điện thoại không có nghĩa là quen nghi ngờ.")),
 dict(k='noti', cap=('CHỈ KHOẢNG 32% NẠN NHÂN', 'BÁO CƠ QUAN CHỨC NĂNG'), cols=CR, moc=True, noti=dict(gio='21:46', ngay='Thứ Hai 30/11', items=[
        ('Tin tức', 'Tóm tắt theo VietNamNet · 7/1/2026', 'Chỉ 32,12% nạn nhân lừa đảo trực tuyến báo cơ quan chức năng', R_),
        ('Tin tức', 'Tóm tắt theo Tiền Phong · 13/11/2026', '9 tháng 2026: hơn 1.800 vụ, giảm 20% cùng kỳ', V_)]),
      say=("Một chi tiết nữa: theo khảo sát năm ngoái, chỉ khoảng ba mươi hai phần trăm nạn nhân báo cơ quan chức năng. Phần lớn im lặng. "
           "Năm nay số vụ được ghi nhận có giảm, nhưng đó là số vụ được trình báo, chưa chắc là toàn bộ.")),
 dict(k='cards', anh=HCM, cap=('MỘT CUỘC GỌI VIDEO GIẢ', '25,6 TRIỆU ĐÔ LA'), cols=CR, moc=True,
      cards=[('ĐẦU 2024', 'Hồng Kông, công ty Arup', 'Cuộc gọi video toàn hình giả'), ('15 LẦN', 'Nhân viên chuyển tiền', 'Fortune 17/5/2024'), ('25,6 TRIỆU', 'Đô la Mỹ bị mất', 'Khoảng 200 triệu đô Hồng Kông')],
      say=("Không chỉ người thường. Đầu năm hai nghìn không trăm hai mươi tư ở Hồng Kông, một nhân viên công ty kiến trúc Arup dự một cuộc gọi video với giám đốc tài chính và đồng nghiệp. Tất cả đều là hình giả. "
           "Anh chuyển mười lăm lần, tổng cộng hơn hai mươi lăm triệu đô la Mỹ. Còn Trang, lúc này ngón tay vẫn đặt trên nút tiếp tục.")),
 # ---- Chương 3: lần trước
 dict(k='call', ch='Chương 3 – Lần trước kẻ gian giả ai', cap=('"NĂM 2020 BỐ CŨNG', 'BỊ CÔNG AN GIẢ GỌI"'), cols=CC, moc=True, call=dict(ten='Bố', phu='Đang gọi', mau=V_, loi=[
        'Năm 2020 có người xưng công an', 'Bảo bố liên quan một vụ án', 'Bố gác máy, gọi chú con']),
      say=("Trang chợt nhớ cuộc gọi của bố hồi năm hai nghìn không trăm hai mươi. Có người xưng là công an gọi đến, bảo ông liên quan một vụ án, phải chuyển tiền để xác minh. "
           "Ông gác máy, gọi cho chú của Trang đang làm ở phường. Không có vụ án nào cả.")),
 dict(k='giay', short=True, cap=('6 THÁNG 2020: 776 VỤ', 'HƠN 65% GIẢ DANH CƠ QUAN'), cols=CR, moc=True, giay=dict(
        tieu_de='NHỮNG CON SỐ LẦN TRƯỚC', so='Báo Đầu tư 22/9/2020 · VTC News 15/3/2023', dau='LẦN TRƯỚC', dieu=[
        ('6 tháng đầu 2020', '776 VỤ'),
        ('Giả công an, toà án', 'HƠN 65% SỐ VỤ'),
        ('Một vụ ở Hà Nội', 'MẤT 13 TỶ'),
        ('"Con cấp cứu" 2023', 'CHUYỂN 200 TRIỆU')]),
      say=("Những con số lần trước. Sáu tháng đầu năm hai nghìn không trăm hai mươi, cứ ba vụ lừa qua mạng thì khoảng hai vụ là giả danh công an, viện kiểm sát, toà án. Một vụ ở Hà Nội mất mười ba tỷ. "
           "Ba năm sau, đến chiêu con đang cấp cứu: một phụ huynh ở Hà Nội chuyển hai trăm triệu.")),
 dict(k='checklist', anh=HN, cap=('SO VỚI LẦN TRƯỚC', 'GIỐNG 2, KHÁC 2'), cols=CC, moc=True,
      items=[('Giống: luôn ép làm ngay', R_), ('Giống: đánh vào nỗi sợ', R_), ('Khác: giả được mặt và giọng', V_), ('Khác: ngân hàng có cảnh báo', G_)],
      say=("So với lần trước, hai điểm giống: lúc nào cũng ép làm ngay, và lúc nào cũng đánh vào nỗi sợ, sợ người thân gặp nạn hay sợ dính vào vụ án. "
           "Hai điểm khác: giờ kẻ gian giả được cả khuôn mặt lẫn giọng nói, còn mình thì có thêm lớp cảnh báo của ngân hàng. Công nghệ của kẻ gian mới, nhưng kịch bản thì vẫn cũ.")),
 # ---- Chương 4: ghép 3 chi tiết
 dict(k='3d', ch='Chương 4 – Huy Nguyễn ghép ba chi tiết', set='vanphong', light='day', cam=CAM_VP, label='SÁNG THỨ BA · VĂN PHÒNG',
      cast=[{'a': 'huy', 'p': [-0.7, 0, 0.5], 'act': 'chitay', 'side': -1, 'expr': 'smile'},
            {'a': 'hung', 'p': [0.9, 0, 0.7], 'act': 'noi', 'side': -1, 'expr': 'worried'}],
      cap=('"VỢ EM SUÝT CHUYỂN', 'MÀ GIỌNG Y HỆT"'), cols=CC,
      say=("Sáng hôm sau Hùng ghé văn phòng em. Anh hỏi: giọng y hệt thằng Tú, vợ em làm sao biết được? Em bảo không cần nghe ra giọng giả. "
           "Chỉ cần nhìn ba chi tiết, đúng theo thứ tự.")),
 dict(k='checklist', cap=('CHI TIẾT 1', '8 GIÂY LÀ DẤU HIỆU'), cols=CC, moc=True,
      items=[('Gọi thật thì nói được lâu', V_), ('Hình giả sợ bị nhìn kỹ', R_), ('Công an: gọi quá ngắn là lạ', G_)],
      say=("Chi tiết một, cuộc gọi chỉ tám giây. Người thật đang gấp thì càng muốn nói lâu. Hình giả thì sợ bị nhìn kỹ, nên tắt sớm rồi chuyển sang nhắn tin. "
           "Công an tỉnh Ninh Bình từng cảnh báo: cuộc gọi rất ngắn, khuôn mặt ít biểu cảm, là dấu hiệu cần nghi.")),
 dict(k='checklist', cap=('CHI TIẾT 2 VÀ 3', 'TÊN LẠ, CÁCH GỌI LẠ'), cols=CC, moc=True,
      items=[('Tiền đi vào tên người lạ', R_), ('Người thật không ngại gọi lại', V_), ('Gọi sai cách cả nhà vẫn gọi', R_)],
      say=("Chi tiết hai, tiền đi vào tài khoản mang tên người lạ, kèm lời dặn đừng lo. Người thân thật không ngại để anh chị gọi lại số cũ. "
           "Chi tiết ba là chi tiết quyết định. Câu đầu tiên trong cuộc gọi là chị ơi. Ở nhà, Tú chưa bao giờ gọi như thế, Tú gọi chị là chị Hai. Kẻ gian có giọng của Tú, nhưng không có thói quen của nhà Tú.")),
 dict(k='chat', cap=('"CHỊ HAI À?', 'EM ĐANG NGỦ MÀ"'), cols=CC, moc=True, chat=dict(ten='Tú (em trai)', tv='Zalo · số cũ', gio='21:50', mau=G_, msgs=[
        ('me', 'Tú ơi, em vừa gọi chị à?'),
        ('Tú (em trai)', 'Chị Hai à? Em đang ngủ mà'),
        ('Tú (em trai)', 'Facebook em bị chiếm rồi chị ơi')]),
      say=("Tối hôm đó, Trang không bấm tiếp tục. Chị gọi lại cho Tú qua số Zalo cũ. Tú bắt máy, giọng ngái ngủ: chị Hai à, em đang ngủ mà. "
           "Tài khoản mạng xã hội của Tú đã bị chiếm từ chiều.")),
 dict(k='cards', anh=HCM, cap=('3 LỚP KHOÁ', 'CHO TIỀN CỦA CẢ NHÀ'), cols=CC, moc=True,
      cards=[('LỚP 1', 'Gác máy, gọi lại số cũ', 'Không dùng số họ đưa'), ('LỚP 2', 'Câu mật khẩu của cả nhà', 'Không dùng ngày sinh'), ('LỚP 3', 'Đọc kỹ cảnh báo ngân hàng', 'Thấy cảnh báo là dừng')],
      say=("Từ đó em gửi anh chị ba lớp khoá. Lớp một, gác máy, gọi lại số cũ đã lưu trong máy, không gọi số người kia đưa. "
           "Lớp hai, một câu mật khẩu của cả nhà. Công an tỉnh Tây Ninh khuyên thống nhất trước một câu hỏi chỉ người trong nhà biết, không dùng ngày sinh hay số điện thoại. "
           "Lớp ba, thấy cảnh báo của ngân hàng là dừng lại, gọi người thân trước rồi mới tính.")),
 dict(k='giay', short=True, cap=('CÂU MẬT KHẨU', 'CỦA NHÀ TRANG'), cols=CC, moc=True, giay=dict(
        tieu_de='TỜ GIẤY DÁN CẠNH TỦ LẠNH (VÍ DỤ)', so='Trong truyện · em đặt ví dụ', dau='CẢ NHÀ', dieu=[
        ('Hỏi', 'CON CHÓ ĐẦU TIÊN TÊN GÌ?'),
        ('Ai cần thuộc', 'BỐ MẸ, VỢ CHỒNG, CÁC EM'),
        ('Khi nào hỏi', 'CÓ AI XIN TIỀN GẤP'),
        ('Không dùng', 'NGÀY SINH, SỐ ĐIỆN THOẠI')]),
      say=("Tối thứ Ba, cả nhà Trang đặt một câu hỏi: con chó đầu tiên của nhà mình tên gì. Bố mẹ, vợ chồng, các em đều thuộc. "
           "Ai xin tiền gấp, dù giọng giống đến đâu, phải trả lời được câu này.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', cap=('PHÉP THỬ', 'NHÀ MÌNH CÓ CÂU MẬT KHẨU?'), cols=CC, moc=True,
      items=[('Có, cả nhà đều thuộc', G_), ('Có, nhưng ông bà chưa biết', V_), ('Chưa có: tối nay đặt', R_)],
      say=("Phép thử cho nhà mình. Có câu mật khẩu và cả nhà đều thuộc, anh chị đã có một lớp khoá rất chắc. "
           "Có nhưng ông bà hoặc con nhỏ chưa biết, đó là chỗ hở, vì kẻ gian có thể nhắm vào người dễ tin nhất. "
           "Chưa có, tối nay là lúc đặt, mất năm phút. Đây là mốc em tự đặt để soi, anh chị điều chỉnh theo nhà mình.")),
 dict(k='3d', ch='Kết', set='phongkhach', light='day', cam=CAM_PK, label='TỐI THỨ BA · NHÀ TRANG VÀ HÙNG',
      cast=[{'a': 'trang', 'p': SOFA_T, 'act': 'noi', 'ngoi': True, 'expr': 'relief'},
            {'a': 'hung', 'p': SOFA_P, 'act': 'dienthoai', 'ngoi': True, 'expr': 'smile'}],
      cap=('KẺ GIAN CÓ GIỌNG', 'KHÔNG CÓ THÓI QUEN NHÀ MÌNH'), cols=CC,
      say=("Tối thứ Ba, Hùng gọi cho mẹ anh ở quê, dạy bà câu mật khẩu. Trang thì nói một câu em rất thích: kẻ gian lấy được giọng của em mình, nhưng không lấy được thói quen của nhà mình.")),
 dict(k='cards', anh=HCM, cap=('NHẬN TIN ĐÒI CHUYỂN TIỀN?', 'EM XEM CÙNG ANH CHỊ'), cols=CC, moc=True,
      cards=[('Em không bao giờ', 'Nhắn trước xin chuyển tiền', 'Ai xin tiền nhân danh em: giả'), ('Lỡ chuyển rồi?', 'Gọi tổng đài ngân hàng', 'Báo công an gần nhất'), ('Còn phân vân?', 'Zalo 0365.188.286', 'Em xem cùng anh chị')],
      say=("Anh chị nhớ giúp em: em không bao giờ nhắn trước để xin chuyển tiền hay mời đầu tư, ai xưng Huy Nguyễn mà xin tiền là giả. Lỡ chuyển rồi, gọi ngay tổng đài ngân hàng và báo công an gần nhất. "
           "Còn tin nhắn nào đòi chuyển tiền mà anh chị phân vân, cứ nhắn Zalo cho em, em xem cùng. Tin tài chính mỗi ngày em để trên web chứng khoán Huy Nguyễn chấm com.")),
 dict(k='end', cap=('NHÀ ANH CHỊ ĐÃ CÓ', 'CÂU MẬT KHẨU CHƯA?'), cols=CC,
      say=("Kể em nghe ở phần bình luận nhé: nhà anh chị đã có câu mật khẩu chưa, và trong nhà, ai là người dễ bị gọi nhất? Nhớ đừng ghi câu mật khẩu thật lên đây nhé.")),
]
import ql_post; S = ql_post.tach(S, max_tu=50)
for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))

TIEU = 'Nhái Giọng 3 Giây, Lừa Đảo Lấy 18.900 Tỷ: Cả Nhà Cần Câu Gì?'
MT = ("Chín giờ bốn mươi tối, một cuộc gọi video 8 giây bằng giọng em trai xin chuyển gấp 80 triệu. Theo McAfee (2023), chỉ cần 3 giây giọng nói để nhái một giọng người; năm 2024 người Việt mất khoảng 18.900 tỷ đồng vì lừa đảo (khảo sát NCA). "
      "Hơn 6.300 tỷ đồng giao dịch đã được khách dừng hoặc huỷ sau cảnh báo của ngân hàng, nhưng chỉ khoảng 1/3 lượt cảnh báo dẫn tới dừng lại – và một nửa người dùng bị lừa mà một ví điện tử ghi nhận là sinh viên dưới 22 tuổi. "
      "Ba chi tiết giúp chị Trang không bấm chuyển, và ba lớp khoá cho tiền của cả nhà. Trang, Hùng, Tú và bố Trang là nhân vật hư cấu; số liệu là thật.\n\n"
      "Nguồn số liệu:\n"
      "• McAfee 2023 (thông cáo BusinessWire 1/5/2023): 3 giây âm thanh đủ để nhái giọng; 70% người lớn không tự tin phân biệt giọng thật và giọng nhái\n"
      "• Tuổi Trẻ 16/12/2024 (khảo sát Hiệp hội An ninh mạng quốc gia – NCA): người Việt mất 18.900 tỷ năm 2024; cứ 220 người dùng điện thoại thông minh có 1 nạn nhân\n"
      "• VietNamNet 7/1/2026 (NCA, Bộ Công an): 11 tháng 2025 thiệt hại trên 6.000 tỷ; chỉ 32,12% nạn nhân báo cơ quan chức năng\n"
      "• VOV 30/12/2025 (Bộ Công an): từ năm 2020 hơn 24.000 vụ, gần 40.000 tỷ đồng\n"
      "• Tiền Phong 13/11/2026: 9 tháng 2026 hơn 1.800 vụ lừa đảo trực tuyến, giảm 20% so với cùng kỳ\n"
      "• LuatVietnam 27/12/2023: Quyết định 2345/QĐ-NHNN – từ 1/7/2024 chuyển trên 10 triệu/lần hoặc trên 20 triệu/ngày phải xác thực sinh trắc học\n"
      "• CafeF 8/10/2026 (NHNN): tính đến 28/9/2026 hệ thống SIMO gửi 5,6 triệu lượt cảnh báo; hơn 1,9 triệu lượt dừng hoặc huỷ giao dịch, trên 6.300 tỷ đồng\n"
      "• Tiền Phong 12/5/2026: 50% nạn nhân lừa đảo tài chính trên hệ thống MoMo là sinh viên dưới 22 tuổi (dữ liệu của MoMo)\n"
      "• Đại Đoàn Kết 19/6/2023: Thanh Hoá, mất gần 350 triệu vì cuộc gọi video deepfake từ tài khoản bị chiếm của người chị ở Nhật\n"
      "• Fortune 17/5/2024: Arup (Hồng Kông) mất 25,6 triệu USD qua 15 lần chuyển sau cuộc gọi video deepfake\n"
      "• Báo Đầu tư 22/9/2020: 6 tháng đầu 2020 có 776 vụ, giả danh công an, viện kiểm sát, toà án chiếm trên 65%; một vụ ở Hà Nội mất 13 tỷ\n"
      "• VTC News 15/3/2023: chiêu \"con cấp cứu\" ở Hà Nội, một phụ huynh chuyển 200 triệu\n"
      "• Znews 4/4/2023: cuộc gọi video giả người thân dưới 30 giây vẫn lừa được; CafeF 9/6/2026 (Công an tỉnh Ninh Bình): cuộc gọi rất ngắn, khuôn mặt thiếu biểu cảm là dấu hiệu deepfake\n"
      "• Công an tỉnh Tây Ninh 13/8/2026: gia đình nên thống nhất trước \"mật khẩu an toàn\" hoặc câu hỏi xác minh; không gọi lại số mới do người đang liên hệ cung cấp\n"
      "• Em tự tính: 1,9 triệu lượt dừng ÷ 5,6 triệu lượt cảnh báo ≈ 34%. Số 2024 (khảo sát NCA) và 2025 (Bộ Công an) là hai cách đếm khác nhau, không so trực tiếp.\n\n"
      "Tin tài chính, lãi suất cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Em không bao giờ nhắn trước để xin chuyển tiền hay mời đầu tư; ai xưng Huy Nguyễn xin tiền là giả.\nNhận tin nhắn đòi chuyển tiền mà còn phân vân: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Vĩ mô chạm túi tiền', ngay='2026-12-01', gio_goi_y='20:00', gio='20:00', nhac='lofi', can_duyet='anh Huy duyệt trước khi hẹn',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['lừa đảo giả giọng', 'deepfake', 'AI nhái giọng', 'lừa đảo qua điện thoại', 'mật khẩu gia đình', 'lừa đảo trực tuyến 2026', 'xác thực sinh trắc học', 'cảnh báo lừa đảo ngân hàng', 'cuộc gọi video giả', 'bảo vệ tiền gia đình'],
    bia_hook=['GIỌNG Y HỆT EM', 'XIN 80 TRIỆU???'], badge='CẢ NHÀ CẦN 1 CÂU HỎI', bia_anh='ov:Hanoi skyline night||Hanoi skyline',
    bia_hook_b=['GIỌNG 3 GIÂY', 'LỪA 18.900 TỶ'], badge_b='3 CHI TIẾT LỘ HÀNG GIẢ',
    bia_hook_c=['1 VÍ ĐIỆN TỬ', '1/2 SINH VIÊN'], badge_c='NẠN NHÂN DƯỚI 22 TUỔI',
    reel_hook='AI NHÁI GIỌNG 3 GIÂY|MẤT 18.900 TỶ???',
    fb_post=("Chỉ cần 3 giây giọng nói, AI đã nhái được giọng người thân (McAfee 2023).\n"
             "👉 Năm 2024 người Việt mất khoảng 18.900 tỷ vì lừa đảo (khảo sát NCA)\n👉 Hơn 6.300 tỷ giao dịch được dừng/huỷ sau cảnh báo, nhưng chỉ khoảng 1/3 lượt cảnh báo dẫn tới dừng lại\n👉 Một nửa người dùng bị lừa trên một ví điện tử là sinh viên dưới 22 tuổi\n"
             "Nhà anh chị đã có câu mật khẩu của cả nhà chưa?\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Vĩ mô chạm túi tiền: LỪA ĐẢO GIẢ GIỌNG (NV1 30/11/2026). 3 cảnh 3D.\n"
    "CHI_CTA_CUOI = True\nGOLD=%r; RED=%r; GREEN=%r; BLUE=%r; WHITE=%r\nS = {}\n" % (GOLD, RED, GREEN, BLUE, WHITE) + "S[%r] = %r\n" % (KEY, S) + "META = %r\n" % META)
json.dump(META, open(LO + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    exec(open(os.path.join(os.path.dirname(__file__), '_kiem_chung.py'), encoding='utf-8').read())
