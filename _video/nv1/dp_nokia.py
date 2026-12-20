# -*- coding: utf-8 -*-
# KHO DỰ PHÒNG 21/12/2026 – VIDEO DÀI kênh chính "Bài học tiền bạc": NOKIA – ÔNG LỚN KHÔNG VĨNH VIỄN (KEY DP2112NK, lô 20261221_dp09, không hẹn giờ)
# Nguồn (đã mở trang gốc 20/12/2026; KIỂM NĂM, NGÀY từng bài):
#  - Computerworld 27/2/2008 ("2007 was a blockbuster year for mobile phones"), số của Gartner: năm 2007 thế giới bán hơn 1,15 tỷ điện thoại;
#    Nokia bán 435 triệu máy; thị phần cả năm 2007 là 37,8%; quý 4/2007 lần đầu vượt 40%.
#  - Apple Newsroom 9/1/2007 ("Apple Reinvents the Phone with iPhone", Macworld San Francisco): ra mắt iPhone; bán ở Mỹ từ tháng 6/2007; 4GB giá 499 USD, 8GB giá 599 USD.
#  - Bloomberg 27/4/2012 ("Samsung Ends Nokia's 14-Year Run as Biggest Handset Maker", số Strategy Analytics): quý 1/2012 Samsung giao 93,5 triệu máy,
#    Nokia 82,7 triệu; chấm dứt 14 năm Nokia đứng đầu thế giới.
#  - Microsoft News Center 3/9/2013: Microsoft mua mảng Thiết bị & Dịch vụ của Nokia, tổng giá 5,44 tỷ euro tiền mặt: 3,79 tỷ euro mua mảng thiết bị,
#    1,65 tỷ euro mua quyền dùng bằng sáng chế; khoảng 32.000 người dự kiến chuyển sang Microsoft.
#  - Nokia (thông cáo sở giao dịch) 25/4/2014: hoàn tất bán mảng thiết bị cho Microsoft; Nokia còn 3 mảng: NSN (hạ tầng mạng viễn thông), HERE (bản đồ, định vị),
#    Advanced Technologies (phát triển và cấp phép công nghệ).
#  - Microsoft News Center 8/7/2015: ghi giảm giá trị khoảng 7,6 tỷ USD liên quan mảng Thiết bị & Dịch vụ của Nokia; chi phí tái cấu trúc 750–850 triệu USD;
#    cắt giảm tới 7.800 vị trí, chủ yếu ở mảng điện thoại.
# Em tự tính: 435 triệu / 1,15 tỷ ≈ 37,8% (khớp Gartner); hơn 40% = cứ 10 máy bán ra có hơn 4 máy Nokia (quý 4/2007);
#   chi tiêu giả định 9 triệu/tháng x 6 tháng = 54 triệu quỹ dự phòng; tiết kiệm giả định 120 triệu - 54 = 66 triệu.
# Nhân vật trong truyện: Vy (29, công nhân nhà máy linh kiện), bố Lực (61, thợ sửa điện thoại cũ), Khoa (đồng nghiệp), chú Sáu (bạn của bố);
#   tiệm sửa, cuốn sổ thu chi, lương, 120 triệu, 9 triệu chi tiêu là chi tiết truyện/giả định. Không nhắc tên nhà máy, không nhắc mã cổ phiếu nào.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__)); import lib
CW = os.environ.get('CW', '/tmp/cw')
sys.path.insert(0, CW + '/_video'); from phat_am import doc as phat_am_doc
from lib import GOLD, RED, GREEN, BLUE, WHITE
LO = CW + '/_video/queue/20261221_dp09'
KEY = 'DP2112NK'; CC = (WHITE, GOLD); CR = (WHITE, RED)
R_, V_, X_, G_ = (239, 68, 68), (255, 196, 0), (56, 189, 248), (34, 197, 94)
HCM = 'ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline'
HN = 'ov:Hanoi skyline night||Hanoi skyline'
KCN = 'ov:electronics factory assembly line||industrial park Vietnam'
HEL = 'ov:Helsinki skyline||Helsinki harbor'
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

VY = 'linh'; LUC = 'hung'; KHOA = 'quang'; SAU = 'cuong'
S = [
 dict(k='noti', ch='Mở đầu', cap=('CHUYỀN 3 GIẢM CA', 'CHỦ NHẬT ĐẶT CỌC NHÀ'), cols=CR, noti=dict(gio='22:40', ngay='Một tối thứ Năm', items=[
        ('Nhóm chuyền 3', 'Tổ trưởng', '"Tháng sau khách lớn cắt đơn, chuyền mình giảm ca"', R_),
        ('Lịch', 'Nhắc việc', 'Chủ nhật: đặt cọc căn hộ, mang đủ tiền tiết kiệm', V_)]),
      say=("Nếu công ty anh chị đang làm là ông lớn số một, anh chị có dám chắc mười năm nữa nó vẫn trả lương cho mình không? "
           "Một tối thứ Năm, Vy, hai mươi chín tuổi, công nhân nhà máy linh kiện điện thoại, nhận tin: tháng sau khách lớn cắt đơn, chuyền giảm ca. "
           "Mà Chủ nhật này, Vy đã hẹn đặt cọc căn hộ bằng toàn bộ tiền tiết kiệm.")),
 D3('cf', (KHOA, 'noi', 'worried'), (VY, 'dienthoai', 'worried'), 'SÁNG THỨ SÁU · QUÁN CÀ PHÊ CỔNG NHÀ MÁY', ('"VY TĂNG CA ƠI', 'GIẢM CA THÌ LẤY GÌ TRẢ GÓP?"'),
    ("Sáng thứ Sáu, ở quán cà phê cổng nhà máy, Khoa, cậu đồng nghiệp hay được gọi là Khoa Ca Đêm, hỏi: Vy Tăng Ca ơi, giảm ca thì lấy gì trả góp? "
     "Vy gạt đi: chị sẽ bỏ lớp học tối, xin thêm ca bên chuyền khác. Nhà máy này to nhất khu, không sập được.")),
 dict(k='bignum', short=True, anh=HEL, cap=('QUÝ 4/2007: HƠN 40%', 'ĐIỆN THOẠI BÁN RA LÀ NOKIA'), cols=CR,
      value=40, fmt='{:.0f}', unit='%', top='THỊ PHẦN NOKIA, QUÝ 4/2007 · LẦN ĐẦU VƯỢT 40% · ĐÃ XẢY RA',
      sub='Gartner, theo Computerworld 27/2/2008 · Cả năm 2007: 37,8%', col=R_,
      say=("Không sập được, cũng là điều cả thế giới từng nghĩ về một cái tên. Quý bốn năm hai nghìn không trăm lẻ bảy, theo hãng nghiên cứu Gartner, "
           "cứ mười chiếc điện thoại bán ra trên thế giới thì hơn bốn chiếc là Nokia. Tám năm sau, mảng điện thoại ấy bị ghi giảm khoảng bảy phẩy sáu tỷ đô. "
           "Vì sao, và chuyện ấy dính gì tới túi tiền nhà Vy?")),
 dict(k='checklist', anh=KCN, cap=('NHỚ GIÚP EM', '3 CHI TIẾT NÀY'), cols=CC, moc=True,
      items=[('1. Chiếc Nokia cục gạch còn pin', V_), ('2. Cuốn sổ thu chi 2007 và 2012', V_), ('3. Tờ biên lai lớp học bỏ dở', V_)],
      say=("Anh chị nhớ giúp em ba chi tiết. Một, chiếc Nokia cục gạch trong ngăn kéo bố Vy, đến giờ vẫn còn pin. "
           "Hai, cuốn sổ thu chi của tiệm sửa điện thoại, có hai trang, năm hai nghìn không trăm lẻ bảy và năm hai nghìn không trăm mười hai. Ba, một tờ biên lai lớp học bỏ dở.")),
 # ---- Chương 1
 D3('pk', (LUC, 'noi', 'worried'), (VY, 'noi', 'worried'), 'TỐI THỨ SÁU · NHÀ BỐ VY', ('"LỰC CỤC GẠCH ĐÂY,', 'CON NGỒI XUỐNG BỐ KỂ"'),
    ("Tối thứ Sáu, Vy về kể chuyện giảm ca. Ông Lực, sáu mươi mốt tuổi, cả phố gọi là Lực Cục Gạch, lấy ra chiếc Nokia cũ, bấm nút, màn hình vẫn sáng. "
     "Ông bảo: con ngồi xuống, bố kể."), ch='Chương 1 – Năm 2007: ông lớn số một'),
 dict(k='giay', cap=('NĂM 2007: NOKIA BÁN', '435 TRIỆU ĐIỆN THOẠI'), cols=CR, moc=True, giay=dict(
        tieu_de='THỊ TRƯỜNG ĐIỆN THOẠI THẾ GIỚI NĂM 2007', so='Gartner, theo Computerworld 27/2/2008', dau='ĐÃ XẢY RA', dieu=[
        ('Cả thế giới bán ra', 'HƠN 1,15 TỶ MÁY'), ('Nokia bán ra', '435 TRIỆU MÁY'), ('Thị phần Nokia cả năm', '37,8%')]),
      say=("Năm hai nghìn không trăm lẻ bảy, cả thế giới bán ra hơn một tỷ một trăm năm mươi triệu chiếc điện thoại, theo số của Gartner. "
           "Riêng Nokia bán bốn trăm ba mươi lăm triệu chiếc, gần ba mươi tám phần trăm thị trường.")),
 D3('cf', (SAU, 'noi', 'smile'), (LUC, 'noi', 'smile'), 'SÁNG THỨ BẢY · QUÁN CÀ PHÊ ĐẦU PHỐ', ('"HỒI ẤY TIỆM ÔNG', 'KHÁCH XẾP RA TẬN VỈA HÈ"'),
    ("Sáng thứ Bảy, ông Lực rủ Vy ra quán gặp chú Sáu Ăng Ten, người thợ cũ cùng nghề với ông. Chú Sáu cười: hồi ấy tiệm ông Lực khách xếp ra tận vỉa hè, thay màn, thay phím, cài nhạc chuông. "
     "Ông Lực đáp: ông nhớ không, có hôm Lực này chẳng kịp ăn trưa. Vy chưa thấy bố cười như thế lâu rồi."), nguoc=True),
 dict(k='giay', cap=('9/1/2007: MỘT MÁY', 'KHÔNG CÓ BÀN PHÍM RA MẮT'), cols=CR, moc=True, giay=dict(
        tieu_de='SAN FRANCISCO, NGÀY 9/1/2007', so='Thông cáo của Apple, 9/1/2007', dau='ĐÃ XẢY RA', dieu=[
        ('Sản phẩm ra mắt', 'IPHONE ĐẦU TIÊN'), ('Bắt đầu bán ở Mỹ', 'THÁNG 6/2007'), ('Giá hai phiên bản', '499 VÀ 599 ĐÔ')]),
      say=("Nhưng cũng năm ấy, ngày chín tháng Một, Apple ra mắt chiếc iPhone đầu tiên, gần như không có phím bấm. "
           "Máy bán ở Mỹ từ tháng Sáu, giá bốn trăm chín mươi chín đô và năm trăm chín mươi chín đô. Chú Sáu nhớ lại: lúc ấy anh em thợ còn bảo, máy gì mà bấm vào kính.")),
 D3('cf', (SAU, 'noi', 'worried'), (VY, 'noi', 'worried'), 'SÁNG THỨ BẢY · QUÁN CÀ PHÊ ĐẦU PHỐ', ('"CHÚ TƯỞNG CỤC GẠCH', 'BỀN THÌ SỐNG MÃI"'),
    ("Vy hỏi: thế chú có sợ không? Chú Sáu lắc đầu: hồi ấy chú tưởng cục gạch bền thế thì sống mãi, ai lại đi bỏ. "
     "Rồi chú quay sang ông Lực: ông kể cho cháu nghe năm hai nghìn không trăm mười hai đi.")),
 # ---- Chương 2
 dict(k='giay', ch='Chương 2 – Ông lớn rơi khỏi ngôi', cap=('QUÝ 1/2012: NOKIA MẤT NGÔI', 'SAU 14 NĂM ĐỨNG ĐẦU'), cols=CR, moc=True, giay=dict(
        tieu_de='HÃNG BÁN NHIỀU ĐIỆN THOẠI NHẤT, QUÝ 1/2012', so='Strategy Analytics, theo Bloomberg 27/4/2012', dau='ĐÃ XẢY RA', dieu=[
        ('Samsung giao ra', '93,5 TRIỆU MÁY'), ('Nokia giao ra', '82,7 TRIỆU MÁY'), ('Nokia đứng đầu thế giới', 'CHẤM DỨT SAU 14 NĂM')]),
      say=("Quý một năm hai nghìn không trăm mười hai, theo hãng Strategy Analytics, Samsung giao ra khoảng chín mươi ba triệu máy, Nokia khoảng tám mươi ba triệu. "
           "Mười bốn năm đứng đầu thế giới của Nokia chấm dứt.")),
 D3('pk', (LUC, 'noi', 'worried'), (VY, 'noi', 'worried'), 'TỐI THỨ BẢY · NHÀ BỐ VY', ('CUỐN SỔ THU CHI CỦA TIỆM', 'HAI TRANG CÁCH NHAU 5 NĂM'),
    ("Tối đó, ông Lực lật cuốn sổ thu chi. Trang năm hai nghìn không trăm lẻ bảy, ngày nào cũng ghi kín ba chục máy. Trang năm hai nghìn không trăm mười hai, có ngày chỉ ba máy. "
     "Năm sau, tiệm đóng cửa. Ông bán bộ đồ nghề đóng học phí cho Vy lớp mười, rồi đi chạy xe ôm.")),
 dict(k='giay', cap=('3/9/2013: MICROSOFT MUA', 'MẢNG ĐIỆN THOẠI NOKIA'), cols=CR, moc=True, giay=dict(
        tieu_de='THƯƠNG VỤ CÔNG BỐ NGÀY 3/9/2013', so='Thông cáo của Microsoft, 3/9/2013', dau='ĐÃ XẢY RA', dieu=[
        ('Tổng giá, trả bằng tiền mặt', '5,44 TỶ EURO'), ('Mua mảng thiết bị, dịch vụ', '3,79 TỶ EURO'), ('Quyền dùng bằng sáng chế', '1,65 TỶ EURO'), ('Người dự kiến chuyển sang', 'KHOẢNG 32.000')]),
      say=("Ngày ba tháng Chín năm hai nghìn không trăm mười ba, Microsoft công bố mua mảng thiết bị của Nokia, tổng giá khoảng năm phẩy bốn tỷ euro, gồm cả tiền quyền dùng bằng sáng chế. "
           "Khoảng ba mươi hai nghìn người dự kiến chuyển sang làm cho chủ mới.")),
 dict(k='giay', cap=('8/7/2015: GHI GIẢM 7,6 TỶ ĐÔ', 'CẮT TỚI 7.800 VỊ TRÍ'), cols=CR, moc=True, giay=dict(
        tieu_de='MICROSOFT TÁI CẤU TRÚC MẢNG ĐIỆN THOẠI, 8/7/2015', so='Thông cáo của Microsoft, 8/7/2015', dau='ĐÃ XẢY RA', dieu=[
        ('Ghi giảm giá trị mảng mua từ Nokia', 'KHOẢNG 7,6 TỶ ĐÔ'), ('Chi phí tái cấu trúc', '750 ĐẾN 850 TRIỆU ĐÔ'), ('Vị trí bị cắt, chủ yếu mảng điện thoại', 'TỚI 7.800')]),
      say=("Chưa đầy hai năm sau, ngày tám tháng Bảy năm hai nghìn không trăm mười lăm, Microsoft ghi giảm khoảng bảy phẩy sáu tỷ đô giá trị mảng mua từ Nokia. "
           "Tức là thừa nhận nó không còn đáng như giá đã trả. Cùng lúc, họ cắt tới bảy nghìn tám trăm vị trí, chủ yếu ở mảng điện thoại.")),
 D3('nh', (VY, 'noi', 'worried'), None, 'SÁNG CHỦ NHẬT · QUẦY GIAO DỊCH', ('"CHỊ RÚT HẾT THÌ', 'CÒN QUỸ DỰ PHÒNG KHÔNG?"'),
    ("Sáng Chủ nhật, Vy ra ngân hàng rút hết một trăm hai mươi triệu tiết kiệm để đặt cọc. Cô nhân viên hỏi: chị rút hết thì có còn khoản nào dự phòng không? "
     "Vy khựng lại. Cả nhà giờ chỉ trông vào lương của Vy, mà chuyền sắp giảm ca."), nv=True),
 D3('nh', (VY, 'dienthoai', 'worried'), (KHOA, 'noi', 'worried'), 'SÁNG CHỦ NHẬT · SẢNH NGÂN HÀNG', ('"ĐỂ CHỊ GỌI ANH HUY', 'RỒI MỚI ĐẶT CỌC"'),
    ("Khoa đi cùng, đứng ở sảnh hỏi nhỏ: rút không, Vy Tăng Ca? Vy cất lại sổ: để chị gọi anh Huy đã, chiều mới đặt cọc.")),
 dict(k='call', cap=('"CHIỀU NAY EM PHẢI', 'TRẢ LỜI BÊN BÁN NHÀ"'), cols=CC, moc=True, call=dict(ten='Vy', phu='Đang gọi', mau=G_, loi=[
        'Chuyền em sắp giảm ca', 'Em định rút hết tiết kiệm đặt cọc', 'Chiều nay phải trả lời bên bán nhà']),
      say=("Vy gọi cho em: chuyền sắp giảm ca, em định rút hết tiết kiệm đặt cọc, chiều nay phải trả lời bên bán. "
           "Em hẹn Vy mang cả ba thứ của bố đến văn phòng.")),
 # ---- Chương 3
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'worried'), 'TRƯA CHỦ NHẬT · VĂN PHÒNG', ('BA THỨ TRONG NGĂN KÉO', 'GHÉP ĐÚNG THỨ TỰ'),
    ("Trưa Chủ nhật, Vy đặt lên bàn chiếc Nokia, cuốn sổ thu chi và tờ biên lai. Em bảo Vy: mình ghép ba chi tiết theo đúng thứ tự."), ch='Chương 3 – Huy Nguyễn ghép ba chi tiết'),
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'worried'), 'CHI TIẾT 1 · CHIẾC NOKIA CÒN PIN', ('CHI TIẾT 1: MÁY CÒN PIN', 'NHƯNG NGÔI SỐ MỘT THÌ KHÔNG'),
    ("Chi tiết một, chiếc Nokia vẫn còn pin. Máy bền thật, nhưng sự bền ấy không giữ được ngôi số một. "
     "Từ hơn bốn mươi phần trăm thị phần năm hai nghìn không trăm lẻ bảy, đến năm hai nghìn không trăm mười hai Nokia đã mất ngôi, năm sau nữa thì bán mảng điện thoại. "
     "Bài học thứ nhất: ông lớn không vĩnh viễn, kể cả nhà máy to nhất khu của Vy."), nguoc=True),
 dict(k='bars', anh=HEL, cap=('ĐIỆN THOẠI GIAO RA QUÝ 1/2012', 'NGƯỜI MỚI VƯỢT NGƯỜI CŨ'), cols=CR, moc=True,
      top='TRIỆU MÁY · QUÝ 1/2012 · STRATEGY ANALYTICS, THEO BLOOMBERG 27/4/2012 · ĐÃ XẢY RA',
      bars=[('Samsung', 93.5, V_, '93,5 triệu'), ('Nokia', 82.7, R_, '82,7 triệu')],
      say=("Và nó không sập trong một đêm. Chừng ấy thời gian đủ để người đứng sau vượt lên, trong khi người trong cuộc vẫn nghĩ khách hàng sẽ quay lại.")),
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'worried'), 'CHI TIẾT 2 · CUỐN SỔ THU CHI', ('CHI TIẾT 2: CẢ NHÀ SỐNG', 'NHỜ MỘT NGHỀ, MỘT CHỖ'),
    ("Chi tiết hai, cuốn sổ thu chi. Năm ấy cả nhà Vy sống nhờ một nguồn thu duy nhất là tiệm sửa, mà tiệm sống nhờ một loại máy. "
     "Nay cả nhà lại trông vào lương của Vy, ở một nhà máy, làm cho một khách lớn. Bài học thứ hai: đừng để một nguồn thu gánh cả nhà mà không có quỹ dự phòng."), nguoc=True),
 dict(k='cards', anh=HEL, cap=('CÚ LẬT: NOKIA KHÔNG CHẾT', 'NHƯNG NGƯỜI MẢNG ĐIỆN THOẠI?'), cols=CC, moc=True,
      cards=[('HẠ TẦNG MẠNG', 'Nokia giữ lại', 'Theo Nokia 25/4/2014'), ('BẢN ĐỒ, ĐỊNH VỊ', 'Nokia giữ lại', 'Mảng HERE'), ('MẢNG ĐIỆN THOẠI', 'Bán cho Microsoft', '2015 cắt tới 7.800 vị trí')],
      say=("Và đây là cú lật. Nokia không chết. Ngày hai mươi lăm tháng Tư năm hai nghìn không trăm mười bốn, bán xong mảng điện thoại, Nokia vẫn còn ba mảng: hạ tầng mạng viễn thông, bản đồ định vị, và phát triển công nghệ. "
           "Công ty đổi nghề mà sống. Nhưng người làm ở mảng điện thoại thì theo chủ mới, rồi nhiều người mất việc năm hai nghìn không trăm mười lăm. "
           "Điều này nghĩa là gì với túi tiền anh chị? Công ty còn sống chưa chắc việc của mình còn.")),
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'relief'), 'CHI TIẾT 3 · TỜ BIÊN LAI', ('CHI TIẾT 3: LỚP SỬA MÁY', 'CẢM ỨNG, BỐ BỎ GIỮA CHỪNG'),
    ("Chi tiết ba, tờ biên lai. Năm hai nghìn không trăm mười một, ông Lực đóng tiền học lớp sửa máy cảm ứng, rồi bỏ giữa chừng vì tiệm vẫn còn khách cũ. "
     "Đến lúc tiệm vắng hẳn mới quay lại thì đã muộn. Bài học thứ ba: học kỹ năng mới khi còn đang có lương, đừng đợi mất việc mới học."), nguoc=True),
 D3('vp', ('huy', 'chitay', 'smile'), (VY, 'noi', 'worried'), 'ĐIỀU VY ĐỊNH LÀM', ('BỎ LỚP TỐI, RÚT HẾT TIỀN', 'LÀ LẶP LẠI ĐÚNG NĂM 2012'),
    ("Vy định bỏ lớp học tối để tăng ca, lại định rút sạch tiết kiệm. Tức là bỏ đúng hai thứ đã thiếu nhà Vy năm ấy: một kỹ năng mới và một khoản dự phòng.")),
 dict(k='checklist', anh=KCN, cap=('BỐN BÀI HỌC', 'TỪ MỘT CHIẾC CỤC GẠCH'), cols=CC, moc=True,
      items=[('1. Ông lớn không vĩnh viễn', V_), ('2. Công ty sống, việc chưa chắc', V_), ('3. Một nguồn thu gánh cả nhà', V_), ('4. Học nghề mới khi còn lương', V_)],
      say=("Gói lại bốn bài học. Một, ông lớn không vĩnh viễn. Hai, công ty còn sống chưa chắc chỗ làm của mình còn. "
           "Ba, đừng để một nguồn thu gánh cả nhà, nhất là khi không có quỹ dự phòng. Bốn, học nghề mới khi còn đang có lương.")),
 dict(k='bars', anh=KCN, cap=('QUỸ DỰ PHÒNG 6 THÁNG', 'GIẢ ĐỊNH CHI TIÊU 9 TRIỆU'), cols=CC, moc=True,
      top='TRIỆU ĐỒNG · CHI TIÊU GIẢ ĐỊNH 9 TRIỆU MỖI THÁNG · EM TỰ TÍNH',
      bars=[('Tiết kiệm của Vy', 120, V_, '120 triệu'), ('Quỹ 6 tháng', 54, G_, '54 triệu'), ('Còn lại', 66, X_, '66 triệu')],
      say=("Em tự tính, giả định nhà Vy chi tiêu chín triệu mỗi tháng. Một quỹ dự phòng sáu tháng là năm mươi tư triệu. "
           "Một trăm hai mươi triệu tiết kiệm, giữ quỹ ấy lại thì còn sáu mươi sáu triệu. Mốc sáu tháng là mốc em gợi ý để soi, không phải luật.")),
 dict(k='cards', anh=HCM, cap=('3 CON ĐƯỜNG CHO VY', 'EM KHÔNG CHỌN THAY'), cols=CC, moc=True,
      cards=[('ĐẶT CỌC HẾT 120 TRIỆU', 'Có nhà sớm', 'Không còn quỹ dự phòng'), ('GIỮ QUỸ 6 THÁNG', 'Đỡ được lúc giảm ca', 'Cọc ít hơn hoặc lùi lại'), ('HOÃN MUA NHÀ', 'Giữ lớp học tối', 'Chậm có nhà')],
      say=("Vy có ba con đường, em không chọn thay. Một, đặt cọc hết, có nhà sớm nhưng không còn đồng dự phòng nào. "
           "Hai, giữ quỹ sáu tháng, phần còn lại mới tính chuyện cọc, đỡ được lúc giảm ca. Ba, hoãn mua nhà, giữ lớp học tối, chậm có nhà hơn.")),
 dict(k='chat', cap=('"CON KHÔNG BỎ LỚP TỐI', 'BỐ Ạ"'), cols=CC, moc=True, chat=dict(ten='Bố', tv='Đang hoạt động', gio='14:05', mau=G_, msgs=[
        ('me', 'Con xin bên bán lùi lịch cọc rồi bố'),
        ('me', 'Con giữ lớp học tối, không bỏ nữa'),
        ('Bố', 'Ừ. Bố cũng muốn đi học lại cái gì đó')]),
      say=("Đầu giờ chiều, Vy nhắn bố: con xin bên bán lùi lịch cọc, con giữ lớp học tối. "
           "Ông Lực nhắn lại một dòng làm Vy đọc hai lần: bố cũng muốn đi học lại cái gì đó.")),
 dict(k='checklist', ch='Phép thử cho nhà mình', anh=HCM, cap=('PHÉP THỬ 5 PHÚT', 'NẾU NGUỒN THU CHÍNH DỪNG'), cols=CC, moc=True,
      items=[('A. Sống được dưới 3 tháng', R_), ('B. Từ 3 đến 6 tháng', V_), ('C. Trên 6 tháng', G_)],
      say=("Phép thử cho nhà mình. Lấy tổng tiền nhà anh chị rút ra được ngay, chia cho chi tiêu một tháng. "
           "Nếu nguồn thu chính dừng từ mai, nhà mình sống được bao lâu? A, dưới ba tháng. B, từ ba đến sáu tháng. C, trên sáu tháng.")),
 dict(k='checklist', anh=KCN, cap=('3 VIỆC LÀM NGAY', 'TRONG THÁNG NÀY'), cols=CC, moc=True,
      items=[('Đếm xem nhà có mấy nguồn thu', V_), ('Tách riêng quỹ dự phòng', V_), ('Chọn một kỹ năng để học thêm', V_)],
      say=("Ba việc nhỏ làm được ngay. Một, đếm xem nhà mình có mấy nguồn thu. Hai, tách quỹ dự phòng ra một chỗ riêng, không tiêu lẫn. "
           "Ba, chọn một kỹ năng để học thêm, dù chỉ hai buổi tối mỗi tuần.")),
 D3('cf', (KHOA, 'noi', 'smile'), (VY, 'noi', 'relief'), 'KẾT · MỘT SÁNG THỨ HAI · QUÁN CỔNG NHÀ MÁY', ('"THÔI ĐỪNG GỌI VY TĂNG CA', 'GỌI VY LỚP TỐI ĐI"'),
    ("Sáng thứ Hai, ở quán cổng nhà máy, Khoa hỏi: thế không tăng ca nữa à, Vy Tăng Ca? "
     "Vy cười: vẫn tăng ca, nhưng tối thứ Ba thứ Năm chị đi học. Từ giờ gọi chị là Vy Lớp Tối nhé."), ch='Kết'),
 D3('pk', (LUC, 'noi', 'relief'), (VY, 'noi', 'smile'), 'KẾT · TỐI THỨ HAI · NHÀ BỐ VY', ('CHIẾC CỤC GẠCH LÊN KỆ', 'CẠNH TỜ BIÊN LAI MỚI'),
    ("Tối đó, ông Lực đặt chiếc Nokia lên kệ, cạnh tờ biên lai mới của Vy, nói: máy này bền, nhưng bố mong con bền kiểu biết đổi nghề."), nguoc=True),
 dict(k='end', cap=('A, B HAY C?', 'NẾU NGUỒN THU CHÍNH DỪNG'), cols=CC,
      say=("Nếu nguồn thu chính của nhà anh chị dừng từ ngày mai, nhà mình sống được bao lâu? "
           "A, dưới ba tháng. B, từ ba đến sáu tháng. Hay C, trên sáu tháng? Và kỹ năng tiếp theo anh chị định học là gì?")),
]

for c in S: c['say'] = lib.doc(phat_am_doc(c['say']))
import ql_post; S = ql_post.tach(S, max_tu=50)

TIEU = 'Nokia Hơn 40% Thị Phần, 6 Năm Sau Bán 5,44 Tỷ Euro – Lương?'
MT = ("Nokia từng là ông lớn số một: quý 4/2007, hơn 40% điện thoại bán ra trên thế giới là Nokia (Gartner). Cũng năm 2007, iPhone ra mắt. "
      "Quý 1/2012 Nokia mất ngôi đầu sau 14 năm; 9/2013 Microsoft mua mảng điện thoại; 7/2015 Microsoft ghi giảm khoảng 7,6 tỷ đô và cắt tới 7.800 vị trí. "
      "Vy, 29 tuổi, công nhân nhà máy linh kiện, sắp bị giảm ca nhưng định rút hết tiết kiệm đặt cọc nhà và bỏ lớp học tối. Bố Vy từng là thợ sửa điện thoại \"cục gạch\". "
      "Một chiếc Nokia còn pin, một cuốn sổ thu chi và một tờ biên lai: Huy Nguyễn ghép ba chi tiết thành bốn bài học cho người đi làm và người góp vốn, cùng một phép thử 5 phút. "
      "Video không gợi ý mua bán cổ phiếu nào; tiền tiết kiệm 120 triệu, chi tiêu 9 triệu/tháng và chi tiết tiệm sửa là ví dụ giả định trong truyện.\n\n"
      "Nguồn số liệu:\n"
      "• Gartner, theo Computerworld 27/2/2008: năm 2007 thế giới bán hơn 1,15 tỷ điện thoại; Nokia bán 435 triệu máy, thị phần cả năm 37,8%, quý 4/2007 lần đầu vượt 40%\n"
      "• Apple Newsroom 9/1/2007: ra mắt iPhone tại Macworld San Francisco; bán ở Mỹ từ tháng 6/2007, giá 499 và 599 USD\n"
      "• Strategy Analytics, theo Bloomberg 27/4/2012: quý 1/2012 Samsung giao 93,5 triệu máy, Nokia 82,7 triệu; chấm dứt 14 năm Nokia đứng đầu\n"
      "• Microsoft News Center 3/9/2013: mua mảng Thiết bị & Dịch vụ của Nokia, tổng 5,44 tỷ euro (3,79 tỷ mảng thiết bị + 1,65 tỷ quyền dùng bằng sáng chế); khoảng 32.000 người dự kiến chuyển sang Microsoft\n"
      "• Nokia 25/4/2014: hoàn tất bán mảng thiết bị; Nokia còn 3 mảng: hạ tầng mạng (NSN), bản đồ định vị (HERE), phát triển và cấp phép công nghệ (Advanced Technologies)\n"
      "• Microsoft News Center 8/7/2015: ghi giảm khoảng 7,6 tỷ USD liên quan mảng Thiết bị & Dịch vụ của Nokia; chi phí tái cấu trúc 750–850 triệu USD; cắt tới 7.800 vị trí, chủ yếu mảng điện thoại\n"
      "• Em tự tính: quỹ dự phòng 6 tháng × 9 triệu (giả định) = 54 triệu; 120 − 54 = 66 triệu. Mốc 6 tháng và mốc A/B/C là mốc tự đặt để soi.\n\n"
      "Lãi suất, tỷ giá, tin vĩ mô cập nhật mỗi ngày: https://chungkhoanhuynguyen.com\n"
      "Cần trao đổi riêng: Zalo 0365.188.286")
META = {KEY: dict(kenh='@chungkhoanhuynguyen', seri='Bài học tiền bạc', ngay='', gio_goi_y='', gio='', nhac='lofi', can_duyet='Kho dự phòng – tải riêng tư, chưa hẹn',
    du_phong='KHO DỰ PHÒNG (không hẹn giờ). Đề lịch sử, số liệu là số cũ cố định (2007–2015) – không cần cập nhật số Việt Nam; trước khi đăng chỉ kiểm lại link web và Zalo trong mô tả',
    tieu_de=TIEU, title=TIEU, mo_ta=MT,
    tags=['Nokia', 'Nokia sụp đổ', 'bài học Nokia', 'Microsoft mua Nokia', 'điện thoại cục gạch', 'quỹ dự phòng', 'mất việc', 'học kỹ năng mới', 'bài học tiền bạc', 'chứng khoán Huy Nguyễn'],
    bia_hook=['TỪNG SỐ 1', 'RỒI SAO???'], badge='HƠN 40% THỊ PHẦN', bia_anh=HEL,
    bia_hook_b=['ÔNG LỚN', 'CŨNG NGÃ'], badge_b='MẢNG ĐIỆN THOẠI 2015',
    bia_hook_c=['GIẢM CA RỒI', 'CÒN CỌC NHÀ?'], badge_c='CỤC GẠCH CÒN PIN',
    reel_hook='NOKIA: HƠN 40% THỊ PHẦN|6 NĂM SAU BÁN 5,44 TỶ EURO???',
    fb_post=("Quý 4/2007, hơn 40% điện thoại bán ra trên thế giới là Nokia (Gartner). Tháng 7/2015, mảng điện thoại ấy bị Microsoft ghi giảm khoảng 7,6 tỷ đô, cắt tới 7.800 vị trí.\n"
             "👉 Ông lớn số một mất ngôi chỉ sau 5 năm\n👉 Một chiếc cục gạch còn pin, một cuốn sổ thu chi, một tờ biên lai – bài học cho người đi làm\n"
             "Bốn bài học và một phép thử 5 phút cho nhà mình.\n🎬 Xem đầy đủ: {LINK}"),
    chuong=[c['ch'] for c in S if c.get('ch')])}
os.makedirs(LO, exist_ok=True)
n3 = sum(1 for c in S if c['k'] == '3d')
open(LO + '/video_dai.py', 'w', encoding='utf-8').write(
    "# VIDEO DÀI kênh chính – Kho dự phòng: NOKIA, HƠN 40%% THỊ PHẦN RỒI BỊ GHI GIẢM 7,6 TỶ ĐÔ (21/12/2026). %d cảnh 3D.\n" % n3 +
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
