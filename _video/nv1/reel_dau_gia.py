# -*- coding: utf-8 -*-
# Reel dọc RV2911DG – đi kèm CH0112DG (NV1 29/11/2026). Nguồn: xem ql_dau_gia_dat.py.
import json, os
CW = os.environ.get('CW', '/tmp/cw'); LO = CW + '/_video/queue/20261129_0100_reel'
def c(chu, loi, the): return dict(chu_to=chu, loi=loi, loi_doc=loi, anh=[], the=the)
CANH = [
 c("KHỞI ĐIỂM 5,6 TRIỆU, TRÚNG 83 TRIỆU", "Nhà anh chị có ai đang được rủ đi đấu giá đất không? Phiên đấu giá ở Mê Linh, Hà Nội cuối năm ngoái, đất khởi điểm năm triệu sáu trăm nghìn mỗi mét vuông, lô cao nhất trúng hơn tám mươi ba triệu.",
   dict(loai='cot', tieu='MÊ LINH 29/12/2025 (TRIỆU ĐỒNG/M²)', nguon='Báo Đầu tư 14/1/2026', hang=[['Khởi điểm', 5.6], ['Trúng thấp nhất', 53], ['Trúng cao nhất', 83]], noi=[2], dv='')),
 c("LUẬT MỚI: ĐẶT TRƯỚC 20 ĐẾN 50%", "Ngày hai mươi tháng mười một, Quốc hội thông qua luật mới. Từ giữa năm sau, muốn vào phiên đấu giá đất ở phải đặt trước từ hai mươi đến năm mươi phần trăm giá khởi điểm.",
   dict(loai='lon', tieu='LUẬT ĐẤU GIÁ TÀI SẢN SỬA ĐỔI', nguon='Công Thương 20/11/2026', dong=[['20 ĐẾN 50%', 120, 'vang'], ['GIÁ KHỞI ĐIỂM, ĐẤT Ở', 52, 'trang'], ['HIỆU LỰC 1/7/2027', 52, 'do']])),
 c("ĐẶT TRƯỚC 112 TRIỆU, NỘP 6 TỶ", "Em lấy ví dụ lô một trăm mét, khởi điểm năm trăm sáu mươi triệu. Đặt trước hai mươi phần trăm là một trăm mười hai triệu. Nhưng nếu trúng ở sáu mươi triệu mỗi mét, phải nộp sáu tỷ.",
   dict(loai='lon', tieu='VÍ DỤ GIẢ ĐỊNH, LÔ 100 M²', nguon='Em tự tính', dong=[['ĐẶT TRƯỚC 112 TRIỆU', 64, 'trang'], ['TRÚNG PHẢI NỘP', 52, 'trang'], ['6 TỶ', 130, 'do']])),
 c("THANH OAI 2024: 80% BỎ CỌC", "Không nộp nổi thì sao? Tháng tám năm hai nghìn không trăm hai mươi tư ở Thanh Oai, khoảng tám mươi phần trăm người trúng đã bỏ cọc.",
   dict(loai='lon', tieu='THANH OAI 8/2024', nguon='Người Quan Sát 23/12/2024', dong=[['80%', 130, 'do'], ['NGƯỜI TRÚNG BỎ CỌC', 56, 'vang'], ['55 TRƯỜNG HỢP', 50, 'trang']])),
 c("THỦ THIÊM: TỪNG TRẢ 3.820 TỶ", "Ở Thủ Thiêm, một lô từng được trả ba nghìn tám trăm hai mươi tỷ rồi bị bỏ cọc. Năm nay đấu lại, khởi điểm hơn một nghìn chín trăm tỷ, khoảng một nửa.",
   dict(loai='cot', tieu='MỘT LÔ ĐẤT THỦ THIÊM (TỶ ĐỒNG)', nguon='24hmoney 17/8/2026 · Tiền Phong 18/8/2026', hang=[['Trúng 2021', 3820], ['Khởi điểm 2026', 1902]], noi=[0], dv='')),
 c("HOÀI ĐỨC: 400 NGƯỜI CÒN 140", "Hoài Đức năm ấy, phiên tháng tám có khoảng bốn trăm người. Chưa đầy ba tháng sau, một phiên khác cùng huyện còn khoảng một trăm bốn mươi người, giá cao nhất thấp hơn khoảng hai mươi hai phần trăm.",
   dict(loai='cot', tieu='HOÀI ĐỨC, GIÁ TRÚNG CAO NHẤT (TRIỆU/M²)', nguon='VTC News 20/8/2024 · Báo Đầu tư 23/11/2024', hang=[['Phiên 8/2024', 133.3], ['Phiên 11/2024', 103.3]], noi=[1], dv='')),
 c("PHÉP THỬ TRƯỚC KHI GIƠ BIỂN", "Em tự soi một phép thử: nếu trúng, mỗi tháng nhà mình trả nợ bao nhiêu phần trăm thu nhập? Từ ba mươi phần trăm trở lên là căng, trên năm mươi phần trăm thì rất căng.",
   dict(loai='chuoi', tieu='PHÉP THỬ TRƯỚC KHI GIƠ BIỂN', nguon='Mốc tự soi', buoc=['KHÔNG PHẢI VAY', 'TRẢ NỢ DƯỚI 30% THU NHẬP', 'TỪ 30% TRỞ LÊN: CĂNG'], mau=['tim', 'vang', 'do'])),
]
R = [dict(key='RV2911DG', tieu_de='Khởi điểm 5,6 triệu, trúng 83 triệu/m² – đặt trước 112 triệu mà trúng phải nộp 6 tỷ: vì sao luật phải siết cọc?',
  hook=['KHỞI ĐIỂM 5,6 TRIỆU', 'TRÚNG 83 TRIỆU???'], nhan='ĐẤU GIÁ ĐẤT · TÚI TIỀN',
  short_caption=("Báo Đầu tư 14/1/2026: Mê Linh 29/12/2025 khởi điểm 5,6 triệu/m², trúng 53–83 triệu/m². Công Thương 20/11/2026: Quốc hội thông qua Luật Đấu giá tài sản (sửa đổi), đặt trước đất ở 20–50%, hiệu lực 1/7/2027. "
                 "Người Quan Sát 23/12/2024: Thanh Oai 8/2024 khoảng 80% người trúng bỏ cọc. 24hmoney 17/8/2026: lô Thủ Thiêm trúng 3.820 tỷ năm 2021, bỏ cọc, đấu lại khởi điểm gần 1.902 tỷ. "
                 "VTC News, Báo Đầu tư 2024: Hoài Đức cao nhất 133,3 rồi 103,3 triệu/m². Ví dụ lô 100 m² là em tự tính, giả định."),
  tags=[], toc=1.1, nhac='lofi', music_db=-2, hieu_ung=1, canh=CANH,
  cau_hoi=c("ANH CHỊ CÓ GIƠ BIỂN KHÔNG?", "Kể em nghe ở phần bình luận nhé: nếu được rủ đi đấu giá đất, anh chị có giơ biển không, và dừng tay ở giá nào?",
            dict(loai='lon', tieu='CÂU HỎI CHO ANH CHỊ', dong=[['ANH CHỊ', 76, 'vang'], ['CÓ GIƠ BIỂN?', 76, 'do']])),
  keo_web=dict(chu_to='LÃI SUẤT MỖI NGÀY', loi='Lãi suất, tỷ giá và số liệu vĩ mô, em cập nhật mỗi ngày trên chungkhoanhuynguyen.com.',
            loi_doc='Lãi suất, tỷ giá và số liệu vĩ mô, em cập nhật mỗi ngày trên chứng khoán Huy Nguyễn chấm com.', anh=[],
            the=dict(loai='lon', tieu='CHUNGKHOANHUYNGUYEN.COM', dong=[[' ', 120, 'trang'], [' ', 120, 'trang'], ['VĨ MÔ MỖI NGÀY', 50, 'vang'], ['XEM MIỄN PHÍ', 50, 'trang']])))]
os.makedirs(LO, exist_ok=True)
json.dump(R, open(LO + '/reel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    import sys; sys.path.insert(0, CW + '/_video'); import kiem_loi
    n = sum(len(x['loi'].split()) for x in CANH) + len(R[0]['cau_hoi']['loi'].split()) + len(R[0]['keo_web']['loi'].split())
    print('so tu', n, 'hook', [len(h) for h in R[0]['hook']])
    for q in kiem_loi.kiem([{"loi": x['loi']} for x in CANH + [R[0]['cau_hoi']]], None, False): print(q)
