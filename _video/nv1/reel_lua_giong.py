# -*- coding: utf-8 -*-
# Reel dọc RV3011LD – đi kèm CH0112LD (NV1 30/11/2026). Nguồn: xem ql_lua_giong.py.
import json, os
CW = os.environ.get('CW', '/tmp/cw'); LO = CW + '/_video/queue/20261130_0100_reel'
def c(chu, loi, the): return dict(chu_to=chu, loi=loi, loi_doc=loi, anh=[], the=the)
CANH = [
 c("AI NHÁI GIỌNG CHỈ CẦN 3 GIÂY", "Nếu tối nay em trai anh chị gọi video xin chuyển gấp tám mươi triệu, anh chị có nhận ra đó là giọng giả không? Theo báo cáo của McAfee, chỉ cần khoảng ba giây giọng nói là AI đã nhái được.",
   dict(loai='lon', tieu='GIỌNG NÓI ĐỦ ĐỂ AI NHÁI', nguon='McAfee 2023', dong=[['3 GIÂY', 130, 'do'], ['70% NGƯỜI LỚN', 56, 'vang'], ['KHÔNG CHẮC PHÂN BIỆT ĐƯỢC', 46, 'trang']])),
 c("NĂM 2024: MẤT 18.900 TỶ", "Năm hai nghìn không trăm hai mươi tư, theo khảo sát của Hiệp hội An ninh mạng quốc gia, người Việt mất khoảng mười tám nghìn chín trăm tỷ đồng vì các kiểu lừa đảo.",
   dict(loai='lon', tieu='THIỆT HẠI DO LỪA ĐẢO NĂM 2024', nguon='Khảo sát NCA, Tuổi Trẻ 16/12/2024', dong=[['18.900 TỶ', 120, 'do'], ['MỌI KIỂU LỪA ĐẢO', 52, 'vang'], ['220 NGƯỜI CÓ 1 NẠN NHÂN', 46, 'trang']])),
 c("CẢNH BÁO: CHỈ 1/3 DỪNG LẠI", "Ngân hàng đã gửi khoảng năm triệu sáu trăm nghìn lượt cảnh báo giao dịch nghi vấn. Nhưng cứ ba lượt cảnh báo, chỉ khoảng một lượt dừng lại.",
   dict(loai='cot', tieu='CẢNH BÁO ĐẾN 28/9/2026 (TRIỆU LƯỢT)', nguon='NHNN, CafeF 8/10/2026', hang=[['Lượt cảnh báo', 5.6], ['Lượt dừng hoặc huỷ', 1.9]], noi=[1], dv='')),
 c("NẠN NHÂN TRẺ CŨNG BỊ LỪA", "Đừng nghĩ chỉ người già mới bị lừa. Trên một ví điện tử, một nửa số người dùng bị lừa mà ví ghi nhận là sinh viên dưới hai mươi hai tuổi.",
   dict(loai='lon', tieu='TRÊN MỘT VÍ ĐIỆN TỬ', nguon='Tiền Phong 12/5/2026', dong=[['50%', 130, 'do'], ['NẠN NHÂN LÀ SINH VIÊN', 54, 'vang'], ['DƯỚI 22 TUỔI', 54, 'trang']])),
 c("3 DẤU HIỆU CUỘC GỌI GIẢ", "Ba dấu hiệu cần nghi: cuộc gọi video rất ngắn rồi chuyển sang nhắn tin, tiền đi vào tài khoản tên người lạ, và người gọi không nói đúng cách nhà mình vẫn gọi nhau.",
   dict(loai='chuoi', tieu='3 DẤU HIỆU CẦN NGHI', nguon='Công an Ninh Bình, CafeF 9/6/2026', buoc=['GỌI RẤT NGẮN', 'TÊN TÀI KHOẢN LẠ', 'XƯNG HÔ SAI'], mau=['tim', 'vang', 'do'])),
 c("CẢ NHÀ CẦN 1 CÂU MẬT KHẨU", "Công an tỉnh Tây Ninh khuyên các gia đình thống nhất trước một câu hỏi chỉ người trong nhà biết, không dùng ngày sinh hay số điện thoại. Ai xin tiền gấp mà không trả lời được thì gác máy, gọi lại số cũ.",
   dict(loai='chuoi', tieu='3 LỚP KHOÁ CHO CẢ NHÀ', nguon='Công an Tây Ninh 13/8/2026', buoc=['GÁC MÁY, GỌI LẠI SỐ CŨ', 'HỎI CÂU MẬT KHẨU', 'THẤY CẢNH BÁO LÀ DỪNG'], mau=['tim', 'vang', 'do'])),
]
R = [dict(key='RV3011LD', tieu_de='AI nhái giọng chỉ cần 3 giây, năm 2024 người Việt mất 18.900 tỷ vì lừa đảo: cả nhà cần một câu mật khẩu?',
  hook=['NHÁI GIỌNG 3 GIÂY', 'MẤT 18.900 TỶ???'], nhan='LỪA ĐẢO · TÚI TIỀN',
  short_caption=("McAfee 2023: khoảng 3 giây giọng nói đủ để AI nhái giọng; 70% người lớn không tự tin phân biệt. Tuổi Trẻ 16/12/2024 (khảo sát NCA): năm 2024 người Việt mất khoảng 18.900 tỷ vì lừa đảo. "
                 "CafeF 8/10/2026 (NHNN): 5,6 triệu lượt cảnh báo, 1,9 triệu lượt dừng/huỷ, trên 6.300 tỷ. Tiền Phong 12/5/2026: 50% nạn nhân lừa đảo tài chính trên MoMo là sinh viên dưới 22 tuổi. "
                 "Công an Tây Ninh 13/8/2026: gia đình nên thống nhất câu hỏi xác minh. Em không bao giờ nhắn xin chuyển tiền; ai xưng Huy Nguyễn xin tiền là giả."),
  tags=[], toc=1.1, nhac='lofi', music_db=-2, hieu_ung=1, canh=CANH,
  cau_hoi=c("NHÀ ANH CHỊ CÓ CÂU MẬT KHẨU CHƯA?", "Kể em nghe ở phần bình luận nhé: nhà anh chị đã có câu mật khẩu chưa? Nhớ đừng ghi câu thật lên đây.",
            dict(loai='lon', tieu='CÂU HỎI CHO ANH CHỊ', dong=[['NHÀ ANH CHỊ', 70, 'vang'], ['CÓ CÂU MẬT KHẨU?', 70, 'do']])),
  keo_web=dict(chu_to='TIN TÀI CHÍNH MỖI NGÀY', loi='Tin tài chính và lãi suất, em cập nhật mỗi ngày trên chungkhoanhuynguyen.com.',
            loi_doc='Tin tài chính và lãi suất, em cập nhật mỗi ngày trên chứng khoán Huy Nguyễn chấm com.', anh=[],
            the=dict(loai='lon', tieu='CHUNGKHOANHUYNGUYEN.COM', dong=[[' ', 120, 'trang'], [' ', 120, 'trang'], ['VĨ MÔ MỖI NGÀY', 50, 'vang'], ['XEM MIỄN PHÍ', 50, 'trang']])))]
os.makedirs(LO, exist_ok=True)
json.dump(R, open(LO + '/reel.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    import sys; sys.path.insert(0, CW + '/_video'); import kiem_loi
    n = sum(len(x['loi'].split()) for x in CANH) + len(R[0]['cau_hoi']['loi'].split()) + len(R[0]['keo_web']['loi'].split())
    print('so tu', n, 'hook', [len(h) for h in R[0]['hook']])
    for q in kiem_loi.kiem([{"loi": x['loi']} for x in CANH + [R[0]['cau_hoi']]], None, False): print(q)
