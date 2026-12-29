# Lịch YouTube 30/12/2026 đến 17/1/2027 (cập nhật 29/12, 23:50)

Anh Huy duyệt danh sách 28/12 ("hẹn đi"). Tối 29/12 anh chọn "tải dần": kênh phụ KHÔNG xác minh số điện thoại, tải trong mức YouTube cho mỗi ngày, bài lỡ giờ thì lùi. Đừng hỏi lại chuyện xác minh.

## Đã xong
- Kênh chính: đủ 40 video mới, 31/12 tới 9/1, đã đọc lại trong Studio (đúng giờ, đúng tiêu đề). 5 video ngày 30/12 có từ trước.
- Kênh phụ: 10 video (@8 năm, @4 bốn, @7 một), đã đọc lại đúng.

## Còn lại
- 176 video kênh phụ, là các dòng chưa có `xong` trong `dai_lich_3012_0901.json` và `kp_lich_3012_0901.json`. Trường `ngay_cu` là ngày trong bản anh duyệt, `ngay`/`gio` là giờ mới.
- Các kênh phụ dùng chung mức khoảng 10 lượt tải trong 24 giờ. Lượt gần nhất: 29/12 khoảng 03:17 đến 03:45 (9 bài), 22:28 (1 bài). Nên mỗi đêm tải khoảng 10 bài từ 04:00, ngày gần nhất trước, xong trước 08:30.
- 30/12 còn 8 bài, sớm nhất 11:30. Bài nào tới lượt mà đã quá giờ thì đẩy xuống cuối hàng, giữ khung giờ, không đăng bù dồn.

## Cách làm
1. Studio trong Chrome của anh, chuyển đúng kênh (đổi kênh là trang tải lại, phải dán lại runner).
2. Dán `lich_run.js`, đặt `window.__sha='<commit mới nhất>'` (bản main trên raw bị lưu đệm tới 5 phút, có thể tải trùng), gọi `__R('@9','2026-12-30','2026-12-30')`, đọc `__st.join(' | ')` tới DONE. `ERR GIOI HAN` = hết lượt, dừng hẳn hôm đó.
3. Phải gọi công cụ trình duyệt liên tục (chờ từng 10 giây), để yên thì trang ngủ và bấm lịch bị lỗi.
4. Ghi `xong` và `yt` vào hai danh sách, đẩy lên main. Đọc lại lịch trong Studio, nhìn cả bản nháp.
5. Trả Studio về kênh chính.

`dai_phu_lich.json` và `kp_lich_2312_2201.json`: các bài đã chuyển sang danh sách mới được ghi `xong: "CHUYEN sang..."`, đừng hẹn lại từ đó.
