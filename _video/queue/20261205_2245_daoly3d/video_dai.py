# THỬ: phim 3D ngắn "Đạo lý tiền bạc" – Tiền thật thì im lặng (QL1 5/12/2026, anh Huy yêu cầu bản 3D). Không số liệu thị trường.
CHI_CTA_CUOI = True
GOLD=(255, 196, 0); RED=(239, 68, 68); GREEN=(34, 197, 94); WHITE=(255, 255, 255)
CF = {'from': [[-27.4, 1.5, 2.3], [-27.7, 0.8, 5.2], 42], 'to': [[-27.6, 1.42, 3.0], [-27.7, 0.8, 5.2], 38]}
CF2 = {'from': CF['to'], 'to': CF['from']}
PK = {'from': [[1.0, 1.3, 2.6], [1.0, 0.9, -1.8], 38], 'to': [[1.0, 1.25, 2.0], [1.0, 0.9, -1.8], 33]}
PK2 = {'from': PK['to'], 'to': PK['from']}
VP = {'from': [[0.9, 1.5, 4.4], [0.3, 1.3, -1.0], 44], 'to': [[0.6, 1.45, 3.4], [0.2, 1.35, -1.2], 39]}
VP2 = {'from': VP['to'], 'to': VP['from']}
def cafe(a1, e1, a2, e2, cam=CF): return {'k': '3d', 'set': 'cafevh', 'light': 'day', 'cam': cam, 'cast': [{'a': a1, 'p': [-28.25, 0.15, 5.2], 'act': 'noi', 'expr': e1, 'ngoi': True}, {'a': a2, 'p': [-27.15, 0.15, 5.2], 'act': 'noi', 'expr': e2, 'ngoi': True}]}
def nha(a1, e1, a2, e2, cam=PK, act1='noi', act2='noi'): return {'k': '3d', 'set': 'phongkhach', 'light': 'day', 'cam': cam, 'cast': [{'a': a1, 'p': [0.35, 0, -1.85], 'act': act1, 'expr': e1, 'ngoi': True}, {'a': a2, 'p': [1.65, 0, -1.85], 'act': act2, 'expr': e2, 'ngoi': True}]}
def vp(a2, e2, cam=VP): return {'k': '3d', 'set': 'vanphong', 'light': 'day', 'cam': cam, 'cast': [{'a': 'huy', 'p': [-0.7, 0, 0.5], 'act': 'chitay', 'expr': 'smile', 'side': -1}, {'a': a2, 'p': [0.9, 0, 0.7], 'act': 'noi', 'expr': e2, 'side': -1}]}
def W(d, **k): d = dict(d); d.update(k); d.setdefault('cols', (WHITE, GOLD)); return d
S = {}
S['CH0612DL'] = [
 W(cafe('hung', 'smile', 'cuong', 'smile'), ch='Mở đầu', label='SÁNG THỨ HAI · QUÁN NƯỚC', cap=('NGƯỜI CÓ TIỀN THẬT', 'VÌ SAO ÍT KỂ?'),
   say='Vì sao người có tiền thật lại ít kể chuyện tiền? Anh chị xem chuyện của anh Tuấn và chị Lan, cùng một phòng, cùng bắt đầu đầu tư một năm.'),
 W(cafe('hung', 'smile', 'cuong', 'smile', CF2), label='SÁNG THỨ HAI · QUÁN NƯỚC', cap=('"THÁNG ĐẦU', 'ĐÃ LÃI RỒI NHÉ"'),
   say='Tháng đầu, Tuấn lãi. Anh chụp màn hình tài khoản, đăng ngay vào nhóm bạn bè. Cường ngồi đối diện vỗ vai: ông giỏi thật đấy, chỉ mã cho anh em với.'),
 {'k': 'chat', 'ch': 'Chương 1 – Cái giá của lời khen', 'cap': ('MỘT LỜI KHOE', 'BA NGƯỜI HỎI VAY'), 'cols': (WHITE, RED),
  'chat': {'ten': 'Nhóm bạn cấp 3', 'tv': '12 thành viên', 'gio': '21:10', 'mau': (34, 197, 94),
           'msgs': [('Cường', 'Lãi thế cho tớ vay 30 triệu nhé'), ('Hà', 'Mã gì đấy, chỉ với'), ('Phú', 'Tuần sau mua gì báo anh em')]},
  'say': 'Tối hôm đó, ba người nhắn hỏi vay, năm người xin mã. Từ lúc ấy, Tuấn không còn đầu tư cho mình nữa, mà đầu tư cho lời khen.'},
 W(nha('hung', 'worried', 'trang', 'worried'), label='MỘT THÁNG SAU · NHÀ TUẤN', cap=('ĐÁNG LẼ PHẢI DỪNG', 'LẠI VAY THÊM'), cols=(WHITE, RED),
   say='Một tháng sau, thị trường quay đầu. Tuấn biết mình nên dừng, nhưng cả nhóm đang nhìn. Vợ hỏi: sao không bán bớt đi anh? Tuấn bảo: bán bây giờ, người ta cười cho.'),
 W(nha('hung', 'worried', 'trang', 'worried', PK2), label='MỘT THÁNG SAU · NHÀ TUẤN', cap=('BẪY THỨ NHẤT', 'GIỮ THỂ DIỆN'), cols=(WHITE, RED),
   say='Thế là anh vay thêm, mua thêm. Đó là cái bẫy thứ nhất: đã nói ra thì phải giữ thể diện, dù thể diện ấy đang ăn vào tiền của mình.'),
 {'k': 'checklist', 'ch': 'Chương 2 – Hai cái bẫy', 'anh': 'ov:Hanoi skyline night||Hanoi skyline', 'cap': ('HAI CÁI BẪY', 'KHI KHOE LÃI'), 'cols': (WHITE, RED), 'moc': True,
  'items': [('1. Nói ra rồi phải giữ thể diện', RED), ('2. Kể lúc lãi, giấu lúc lỗ', RED)],
  'say': 'Cái bẫy thứ hai: chỉ kể lúc lãi, giấu lúc lỗ. Kể mãi thành tin luôn. Cuối năm cộng lại, tài khoản không lớn như lời mình vẫn nói.'},
 W(vp('trang', 'smile', VP2), ch='Chương 3 – Cuốn sổ của chị Lan', label='CÙNG LÚC ẤY · VĂN PHÒNG', cap=('CHỊ LAN', 'KHÔNG KỂ VỚI AI'),
   say='Còn chị Lan cùng phòng, tháng nào cũng mua đều một khoản nhỏ, không kể với ai. Không ai hỏi vay, không ai thúc, chị cứ đi đúng kế hoạch của mình.'),
 {'k': 'giay', 'cap': ('CUỐN SỔ', 'CỦA CHỊ LAN'), 'cols': (WHITE, GOLD), 'moc': True,
  'giay': {'tieu_de': 'SỔ ĐẦU TƯ CỦA LAN', 'so': 'Ghi tay mỗi tháng', 'dau': 'KỶ LUẬT',
           'dieu': [('Mỗi tháng', 'MUA ĐỀU MỘT KHOẢN'), ('Lãi', 'KHÔNG KỂ'), ('Lỗ', 'GHI LẠI LÝ DO'), ('Kế hoạch', 'VIẾT RA GIẤY')]},
  'say': 'Chị có một cuốn sổ. Lãi thì không kể, lỗ thì ghi lại lý do để tháng sau khỏi lặp. Kế hoạch viết ra giấy, không nói ra miệng.'},
 W(vp('hung', 'worried'), ch='Chương 4 – Tuấn hỏi Huy Nguyễn', label='CUỐI NĂM · VĂN PHÒNG', cap=('"SAO CHỊ ẤY LÃI ÍT', 'MÀ TÀI SẢN NHIỀU HƠN?"'),
   say='Cuối năm, Tuấn sang hỏi em: sao chị Lan tháng nào cũng lãi ít, mà cuối năm tài sản lại hơn em? Em bảo: vì chị ấy chưa bao giờ phải thắng cho người khác xem.'),
 W(vp('hung', 'relief', VP2), label='CUỐI NĂM · VĂN PHÒNG', cap=('ĐẦU TƯ CHO MÌNH', 'KHÔNG CHO LỜI KHEN'),
   say='Người đầu tư cho lời khen thì phải thắng mỗi tháng. Người đầu tư cho mình chỉ cần đúng kế hoạch nhiều năm. Hai cuộc chơi ấy, luật hoàn toàn khác nhau.'),
 {'k': 'checklist', 'ch': 'Chương 5 – Đúc kết', 'anh': 'ov:Hanoi skyline night||Hanoi skyline', 'cap': ('ĐÚC KẾT', 'BA ĐIỀU NÊN NHỚ'), 'cols': (WHITE, GOLD), 'moc': True,
  'items': [('1. Lãi thì im, lỗ thì ghi', GOLD), ('2. Kế hoạch viết ra giấy, không nói ra miệng', GOLD), ('3. Đo mình bằng tài sản sau 5 năm', GOLD)],
  'say': 'Đúc kết ba điều. Một, lãi thì im, lỗ thì ghi. Hai, kế hoạch viết ra giấy, không nói ra miệng. Ba, đo mình bằng tài sản sau năm năm, đừng đo bằng lời khen hôm nay.'},
 W(nha('trang', 'smile', 'hung', 'relief'), label='TẾT · NHÀ CHỊ LAN', cap=('"TIỀN THẬT', 'THÌ IM LẶNG"'),
   say='Tết năm ấy, Tuấn hỏi chị Lan: sao chị chẳng bao giờ kể? Chị cười: tiền thật thì im lặng em ạ, chỉ tiền chưa chắc của mình mới ồn ào.'),
 {'k': 'cards', 'anh': 'ov:Hanoi skyline night||Hanoi skyline', 'cap': ('ĐẠO LÝ TIỀN BẠC', 'MỖI TUẦN MỘT BÀI'), 'cols': (WHITE, GOLD), 'moc': True,
  'cards': [('Trên web', 'Kiến thức đầu tư', 'Cập nhật mỗi ngày'), ('Miễn phí', 'Xem không cần đăng ký', 'Chứng khoán Huy Nguyễn'), ('Kỷ luật', 'Tích sản đều đặn', 'Không cần khoe')],
  'say': 'Mỗi tuần một bài học tiền bạc, em để trên web chứng khoán Huy Nguyễn chấm com.'},
 {'k': 'end', 'cap': ('ANH CHỊ LÀ AI?', 'TUẤN HAY LAN?'), 'cols': (WHITE, GOLD),
  'say': 'Còn anh chị, đã bao giờ vì sĩ diện mà giữ một khoản đầu tư lâu hơn mình muốn chưa? Anh chị giống Tuấn hay giống chị Lan?'},
]
META = {'CH0612DL': {'kenh': '@chungkhoanhuynguyen', 'seri': 'Đạo lý tiền bạc', 'ngay': '2026-12-20', 'gio_goi_y': '20:00', 'gio': '20:00', 'nhac': 'lofi',
  'can_duyet': 'MẪU THỬ – chờ anh Huy duyệt, KHÔNG tự đăng', 'du_phong': 'Không đăng khi chưa duyệt',
  'tieu_de': 'Tiền Thật Thì Im Lặng: Vì Sao Người Có Tiền Ít Kể Chuyện Tiền?', 'title': 'Tiền Thật Thì Im Lặng: Vì Sao Người Có Tiền Ít Kể Chuyện Tiền?',
  'mo_ta': 'Chuyện anh Tuấn khoe lãi chứng khoán và chị Lan lặng lẽ tích sản: hai cái bẫy khi khoe lãi và ba điều nên nhớ khi đầu tư.',
  'tags': ['đạo lý tiền bạc', 'bài học đầu tư', 'tích sản', 'tâm lý đầu tư', 'chứng khoán huy nguyễn'],
  'bia_hook': ['TIỀN THẬT', 'THÌ IM LẶNG'], 'badge': 'ĐẠO LÝ TIỀN BẠC', 'bia_anh': 'ov:Hanoi skyline night||Hanoi skyline',
  'bia_hook_b': ['KHOE LÃI', 'MẤT TIỀN?'], 'badge_b': 'HAI CÁI BẪY', 'bia_hook_c': ['TUẤN HAY LAN', 'ANH CHỊ LÀ AI?'], 'badge_c': 'ĐẠO LÝ TIỀN BẠC',
  'reel_hook': 'NGƯỜI CÓ TIỀN THẬT|VÌ SAO ÍT KỂ???',
  'chuong': ['Mở đầu', 'Chương 1 – Cái giá của lời khen', 'Chương 2 – Hai cái bẫy', 'Chương 3 – Cuốn sổ của chị Lan', 'Chương 4 – Tuấn hỏi Huy Nguyễn', 'Chương 5 – Đúc kết']}}
