# Lịch YouTube 30/12/2026 đến 13/1/2027 (cập nhật 31/12, 21:30)

Anh Huy duyệt danh sách 28/12 ("hẹn đi"). Tối 29/12 anh chọn "tải dần": kênh phụ KHÔNG xác minh số điện thoại, tải trong mức YouTube cho mỗi ngày, bài lỡ giờ thì lùi. Đừng hỏi lại chuyện xác minh.

## Đã xong
- Kênh chính: đủ 40 video mới, 31/12 tới 9/1, đã đọc lại trong Studio (đúng giờ, đúng tiêu đề). 5 video ngày 30/12 có từ trước.
- Kênh phụ: 25 video mới (đủ 31/12, 1/1 còn thiếu 3, 2/1 có KP21701), đã đọc lại trong Studio, riêng 2 bài kênh @9 ngày 31/12 chỉ thấy YouTube báo đã lên lịch.

## Còn lại
- 161 video kênh phụ, là các dòng chưa có `xong` trong `dai_lich_3012_0901.json` và `kp_lich_3012_0901.json`. `ngay_cu` là ngày trong bản anh duyệt, `ngay`/`gio` là giờ mới.
- Mức tải thật: cả 8 kênh phụ gộp lại được 15 bài trong 24 giờ, bài thứ 16 bị chặn. Lịch đã xếp lại 15 bài mỗi ngày, hết 13/1, mỗi ngày khoảng 18 tới 23 video tính cả kênh chính (tới 9/1).
- Đợt gần nhất: 31/12 từ 00:21 đến 00:47, nên đợt tới từ 00:30 ngày 1/1. Ưu tiên 3 bài 1/1: KP41401 (@4 14:30), CH2212TN_S1 (@3 15:30), KP91801 (@9 20:30), rồi 2/1.
- Chỉ tải khi anh Huy nhắn và máy đang mở Chrome. Anh KHÔNG muốn nhắc mỗi sáng (31/12), đừng hỏi lại. Bài lỡ giờ thì đẩy xuống cuối hàng, không dồn.

- 1/1/2027 19:05–19:25: tải 10 bài (@9 bốn, @3 hai, @6 ba, @7 một), bài thứ 11 báo hết lượt. Còn 151 bài; gấp nhất ngày 2/1: KP41601 @4 11:30, KP81701 @8 11:30, CH1212DH_S2 @4 12:30, KP51801 @5 14:30, KP81501 @8 17:30, KP52001 @5 20:30. KP41401 và CH2212TN_S1 lỡ giờ 1/1, đã lùi 14/1.

## Cách làm
1. Studio trong Chrome của anh, chuyển đúng kênh (đổi kênh là trang tải lại, phải dán lại runner).
2. Dán `lich_run.js`, đặt `window.__sha='<commit mới nhất>'` (bản main trên raw bị lưu đệm tới 5 phút, có thể tải trùng), gọi `__R('@9','2026-12-30','2026-12-30')`, đọc `__st.join(' | ')` tới DONE. `ERR GIOI HAN` = hết lượt, dừng hẳn hôm đó.
3. Phải gọi công cụ trình duyệt liên tục (chờ từng 10 giây), để yên thì trang ngủ và bấm lịch bị lỗi.
4. Ghi `xong` và `yt` vào hai danh sách, đẩy lên main. Đọc lại lịch trong Studio, nhìn cả bản nháp.
5. Trả Studio về kênh chính.

`dai_phu_lich.json` và `kp_lich_2312_2201.json`: các bài đã chuyển sang danh sách mới được ghi `xong: "CHUYEN sang..."`, đừng hẹn lại từ đó.
