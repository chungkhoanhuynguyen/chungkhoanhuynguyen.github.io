# BRIEF BIÊN KỊCH VIDEO DÀI KÊNH CHÍNH – Chứng Khoán Huy Nguyễn (NV1 4/12/2026 03:50)

Bạn là biên kịch + nhà nghiên cứu số liệu. Viết 1 kịch bản video dài kể chuyện cho kênh YouTube chính, dưới dạng script Python giống hệt mẫu.
Repo đã clone sẵn ở /tmp/cw (KHÔNG git add/commit/push/pull – NV1 sẽ đẩy). Chỉ tạo/sửa ĐÚNG 1 file script `_video/nv1/<ten>.py` của bạn; script tự ghi lô `_video/queue/<LÔ>/`.

## Mẫu bắt buộc đọc trước khi viết
- `_video/nv1/ql_thuong_tet.py` (mẫu chính: cấu trúc S, hàm D3 cho cảnh 3D, noti/giay/chat/call/bignum/cards/bars/checklist, MT mô tả + nguồn, META, cuối file chạy _kiem_chung.py). Sao chép khung, đổi LO, KEY, nội dung.
- `_video/nv1/ql_margin_sap.py`, `_video/nv1/ql_tien_mat.py` (mẫu thứ 2, 3).
- Chạy: `cd /tmp/cw && CW=/tmp/cw python3 _video/nv1/<ten>.py` → in số chữ, số cảnh, badge, lỗi kiem_loi/kiem_goi/XUNG_HO/CAP DAI… Phải SẠCH (dòng 'câu cụt' bỏ qua). `SO=1` in mọi câu có số sau chuyển phụ đề – đọc hết, câu nào ra số sai (vd "2000 tám", "6.000.001", "9.000.000 tỷ") thì sửa lời. `KB=/tmp/cw_brief/<KEY>_kb.txt` xuất kịch bản cho người chấm.

## Công thức (anh Huy 27/11 – hướng "vĩ mô CHẠM TÚI TIỀN")
- 1.700–1.800 chữ (lib.dem) ≈ 7,5–8 phút. Dưới 1.450 là chưa đạt.
- Tiêu đề ≤60 ký tự, mở bằng cụm nóng/2 CON SỐ THẬT đối lập, kết câu hỏi; không mở bằng mã CK; không "bạn".
- Bìa: bia_hook A/B/C mỗi dòng ≤14 ký tự, badge ≤22 ký tự, không lặp tiêu đề; một bìa 2 con số đối nhau; số trên bìa là số THẬT. bia_anh = skyline. reel_hook 'DÒNG 1|DÒNG 2???'.
- Mở bằng cảnh đắt nhất + cú lật trong 30s; mỗi 60–90s một móc mới; nhân vật hư cấu đời thường + số thật; ≥30% lời ở cảnh 3D (hàm D3), ≥1/3 cảnh điện thoại/giấy tờ (noti/chat/call/giay).
- Khuôn manh mối: cảnh 3 checklist "NHỚ GIÚP EM 3 CHI TIẾT NÀY" (3 chi tiết đời thường có thật trong truyện); GIỮA PHIM KHÔNG giải sớm (cả lời nhân vật và chữ trên màn); chương "Huy Nguyễn ghép ba chi tiết" trả đúng thứ tự 1-2-3, mỗi chi tiết 1 số có nguồn.
- Có 1 cảnh "lần trước" (lịch sử VN hoặc nước khác, SỐ CÓ NGUỒN) + checklist "giống 2, khác 2" (điểm khác phải thật khác) + cards "3 con đường" + PHÉP THỬ 5 phút A/B/C (mốc tự soi) + 3 điều nên theo dõi + tin nhắn cuối. Kết câu hỏi mở đúng phép thử. CHI_CTA_CUOI=True (engine tự thêm cảnh Zalo/web).
- ĐỘ DỄ HIỂU (người 45 tuổi chưa từng đầu tư, chỉ gửi tiết kiệm): mỗi thuật ngữ giải thích 1 câu đời thường; mỗi cảnh 1 ý, đọc tối đa 1–2 số; số lớn quy đổi ra thứ dễ hình dung (mỗi người bao nhiêu, mấy tháng lương); sau đoạn số có câu "điều này nghĩa là gì với túi tiền anh chị".
- Xưng "em", gọi "anh chị". Trung lập: không hô mua/bán, không dự đoán giá, không "môi giới"/"MBS", không logo/tên ngân hàng hay doanh nghiệp thật ở cảnh tiêu cực, vụ án chỉ tên tổ chức không tên bị can, ý kiến cơ quan chỉ chức danh.

## Số liệu (QUAN TRỌNG NHẤT)
- Mọi con số phải mở được trang gốc bằng WebSearch/WebFetch (báo chính thống, cơ quan nhà nước), ghi tên báo + NGÀY cho từng số trong MT (mô tả) và comment đầu script. Không bịa, không dùng số chỉ thấy ở tiêu đề tin liên quan mà chưa mở bài.
- Số tự tính: ghi cách tính (comment + MT, "em tự tính"). Tự tính lại bằng python.
- Hôm nay 4/12/2026; video đăng ngày ghi trong đề. Mốc thời gian trong truyện KHÔNG được sau ngày đăng, không đọc tin chưa ra.
- Lỗi reviewer độc lập hay bắt (tránh trước): so 2 cách đo khác nhau; "lớn nhất/thấp nhất" sai khi còn nhóm khác; nối 2 tin liền nhau thành nhân quả khi nguồn không nói; ghép số khác kỳ/khác nguồn; phép tính giả định mâu thuẫn hành động nhân vật; luật đã thông qua ≠ đang hiệu lực; dùng bình quân nói về "người quanh bình quân".

## Luật lời đọc → phụ đề (engine so_chu chuyển chữ→số)
- Viết số bằng CHỮ trong 'say'. Không "X phần trăm một năm"; không nói tắt "một tỷ hai", "bốn triệu bảy" (nói đủ "một tỷ hai trăm triệu"); không "X triệu tỷ" (nói "X nghìn nghìn tỷ" cũng cấm – đổi cách diễn đạt/tỷ lệ); không "một phần …" (trừ "phẩy một phần trăm"); không "không" ngay sau số/đơn vị; số lẻ 2 chữ số sau dấu phẩy nói làm tròn ("gần ba phẩy năm"), số đủ để trên thẻ; số "một trăm lẻ X", "sáu trăm lẻ tám" dễ nghe nhầm → nói tròn ("hơn sáu trăm triệu"); không mở câu bằng "Mỗi năm,"; "X triệu mỗi tháng"; năm viết "năm hai nghìn không trăm hai mươi hai". Lời nhân vật "mình + động từ" bị đổi thành "em" → kể gián tiếp.
- Chữ trên màn (cap/cards/items): không "~", "→", "−"; cap ≤32 ký tự, cards ≤30, checklist ≤32 & ≤4 dòng, bars ≤3 thanh nhãn ≤16; ô nào cũng có số/chữ, không rỗng.
- Ảnh 'anh': chỉ skyline ('ov:Ho Chi Minh City skyline night||Ho Chi Minh City skyline', 'ov:Hanoi skyline night||Hanoi skyline', 'ov:Ho Chi Minh City Stock Exchange', 'Bitexco Financial Tower'); CẤM 'World map', 'Blue Marble', 'banknotes', 'grocery store', 'candlestick chart', 'bank vault', 'man looking', 'stock exchange board'.

## Nộp
Khi xong, trả lời NV1 (≤25 dòng): tên script, KEY, lô, số chữ, % 3D, % điện thoại/giấy, tiêu đề, 3 bìa + badge, danh sách nguồn (báo + ngày), cách tính số tự tính, đường dẫn kb.txt, chỗ còn nghi ngờ. KHÔNG tự chấm điểm. NV1 sẽ mở người chấm độc lập rồi gửi lỗi lại cho bạn sửa.

## Bổ sung 4/12 06:40 (lỗi người chấm bắt lượt trước)
- Dùng ĐÚNG tên nhân vật NV1 giao trong đề (không tự chọn "chị Hạnh" – các video cùng tuần trùng tên).
- Không nói tỷ lệ gộp cả ngành như "trên từng sản phẩm"; "DN Việt đứng tên xuất" ≠ "Việt làm ra"; tiêu đề/bìa cùng kỳ số với cảnh mở đầu; phần nhỏ của một gói không nói như cả gói.
- Tiêu đề/bìa/badge/MT KHÔNG lộ lời giải 3 chi tiết (dùng "HAY", "THẬT KHÔNG???").
- Mốc truyện ("một tuần sau", "tuần sau") cộng lại vẫn trước ngày đăng. Biểu đồ vẽ đúng mức mà chữ nói (giữa khoảng thì vẽ giữa khoảng).

## Bổ sung 5/12 00:50 (QL1 chặn 6/9 video 4/12 – BẮT BUỘC)
- LUẬT SỐNG A1: CÂU ĐẦU TIÊN của cảnh 1 là câu HỎI THẲNG "anh chị" về túi tiền/nỗi lo của họ, kết bằng "?" (vd "Tiền điện nhà anh chị tháng này bao nhiêu?"). Không mở bằng câu đưa tin ("Nhà nước vừa…", "Theo…", "Sáng thứ Sáu…", "Bốn mươi tám tỷ đô…"). _kiem_chung.py nay chạy kiem_loi dai=True – phải sạch dòng "LỖI mở bài".
- Nói GIÁ cổ phiếu/chỉ số/Bitcoin thì phải có ≥1 cảnh nến ('k':'hook' + 'chart' sym …W, xem 20261204_0102) – tốt nhất KHÔNG nói giá cổ phiếu/chỉ số.
- Hôm nay 5/12/2026.

## Bổ sung 5/12 08:20 (lỗi người chấm bắt lượt 06:36)
- Số trên tiêu đề/bìa/cảnh mở phải là số KỲ HIỆN TẠI. Số của mùa/năm trước chỉ được dùng giữa phim và ghi rõ "năm ngoái"/"12/2025" trên màn (TC suýt lấy giá Tết 2025 làm tiêu đề 2026).
- Hai số đặt cạnh nhau trên tiêu đề phải cùng kỳ, cùng cách đo (BX: "1,1 triệu năm 2024" cạnh "giảm 14% 11 tháng 2026" bị chặn).
- Số chỉ có trong cơ sở dữ liệu (WiData) mà không có bài công khai → không đưa lên tiêu đề/màn; dùng số báo công khai, ghi "số ước" nếu là ước.
- "Giống 2 khác 2": điểm khác không được là mức độ của điểm giống, và không được lộ lời giải manh mối.

## Bổ sung 6/12 02:30 (lỗi người chấm bắt lượt 00:36)
- Mốc truyện đọc tin phải SAU ngày tin ra (KH: thứ Ba đã dùng tỷ giá/CPI công bố thứ Năm).
- Phép tính giả định phải khớp hành động nhân vật (phí trừ vào tiền gửi hay trả riêng; "mai đi gửi" mà 2 hôm sau mới đổi kênh).
- So giá nguyên liệu với thành phẩm (lúa tươi vs gạo) phải có tỷ lệ quy đổi CÓ NGUỒN; không có thì không ngụ ý phần chênh là lời người giữa.
- Bình quân thế giới không gán thành số thật của nhân vật; mốc A/B/C không đặt trùng đúng số vừa tính.
- Thuế/ưu đãi tạm thời: nêu cả mức khi hết hạn theo luật (vd thuế BVMT về khung NQ 579/2018), không chỉ "như đầu năm".
- Thẻ/top ghi "Bộ X" thì chỉ ghi điều Bộ X nói; phần mình đối chiếu ghi "em đối chiếu".

## Bổ sung 6/12 06:30 (lỗi người chấm bắt lượt 03:36 – 5 video 13/12)
- Không chia 2 số khác cách đo để ra "bình quân mỗi vụ/mỗi người" (thiệt hại ƯỚC cả nước ÷ số vụ PHÁT HIỆN). Tỷ lệ tự tính không lên bìa; bìa dùng 2 số thật.
- Đọc kỹ chữ nhỏ văn bản nước ngoài ("net of existing tariffs" = tính trừ, không cộng dồn; cách tính chưa rõ thì nói chưa rõ). Thuế ngành riêng (Mục 232) có thể thay thế thuế chung – kiểm mặt hàng nhân vật làm.
- Số 10 tháng và 11 tháng không đặt chung một thẻ. Số quý cũ khi đã có quý mới → dùng quý mới.
- Mốc lãi suất/giá dùng trong phép tính phải đúng kỳ hạn, đúng nhóm ngân hàng, đúng ngày nhân vật quyết định (giá vàng ngày 4/12, không phải 19/11).
- Lời giải manh mối không được hiện ra dưới dạng SỐ ở chương đầu (6,6% xuất hiện cảnh 14 làm lộ chi tiết 3).
- Video/bài mạng hư cấu trong truyện không gắn số lượt xem; tên nền tảng (Zalo…) không đặt ở cảnh lừa đảo/tiêu cực.
- Gán đúng cơ quan cho từng câu trích (A05 ≠ Hiệp hội An ninh mạng; "Chính phủ" ≠ NHNN); "được cho là" ≠ "phần lớn".

## Bổ sung 6/12 07:40 (lỗi người chấm bắt lượt 06:36 – 5 video 14/12)
- Lãi thả nổi = tham chiếu + biên độ: nếu cộng bình quân không ra mức báo cáo thị trường thì nói rõ "mỗi ngân hàng tự đặt tham chiếu riêng", không im lặng để lời giải tự mâu thuẫn.
- Lãi vay MUA NHÀ không gán cho vay mua ĐẤT NỀN; dùng làm mốc phải nói rõ. Phép tính vay phải có cả TIỀN GỐC (không chỉ lãi).
- "Giống 2, khác 2" không được dùng lại đúng câu lời giải manh mối (DK: "mới ở bước chủ trương" = chi tiết 1).
- Hai số trên tiêu đề khác kỳ (Thái giữa 2026 vs VN 9/2025) → bỏ 1 số; số "dự kiến" không đọc như thực tế.
- Số đo khác thước trong cùng truyện (tỷ giá VCB vs tỷ giá tự do; GDP/người vs thu nhập/người) phải ghi thước trên thẻ.
- Định nghĩa thuật ngữ đặt ngay sau manh mối có thể lộ lời giải (VS: "giá mua vào" ngay sau manh mối "hai cột số").
- Mốc "nghỉ ngay Tết" phải tính lại theo đúng ngày đó; "kỷ lục" chỉ khi nguồn nói kỷ lục ("lớn nhất từ 2017" ≠ kỷ lục).
- Trước khi đặt tên file: kiểm _video/nv1/<ten>.py chưa tồn tại (ql_gia_truoc_giau.py đã là CH0212GG).

## Bổ sung 10/12 22:00 (anh Huy 10/12 – BẮT BUỘC)
- HÔM NAY 10/12/2026 (thứ Năm). Video đăng 15/12/2026 (thứ Hai). Mốc truyện ≤ 14/12 và sau ngày ra tin.
- 3D kể chuyện: BỎ hẳn câu kiểu "Nhân vật hư cấu, số liệu thật" / "đây là câu chuyện hư cấu" khỏi lời đọc và chữ trên màn (chỉ được ghi trong MT mô tả YouTube).
- Giọng đọc mới đã tự áp (engine), không cần làm gì.
- Tên lô do NV1 giao (20261210_22xx) – không dùng lô khác; tên script do NV1 giao, kiểm chưa tồn tại.

## Bổ sung 10/12 23:00 (lỗi người chấm bắt lượt 10/12 – 5 video 15/12)
- Lần 3 lỗi "2 số trên tiêu đề khác kỳ/khác thước" (TP: tăng trưởng 9T/2026 + thu nhập 2025) → tiêu đề phải cùng kỳ CÙNG đơn vị; badge ghi kỳ không cứu được (tiêu đề hiện riêng ở gợi ý/tìm kiếm).
- Pháp lý: mua bán ngoại tệ sai chỗ nay theo NĐ 340/2025/NĐ-CP (hiệu lực 9/2/2026), KHÔNG còn NĐ 88/2019. Địa giới: Quảng Ninh (1/9/2026) và Bắc Ninh (20/9/2026) là thành phố trực thuộc TW – không gọi "tỉnh" ở thời điểm sau đó.
- Mốc dự kiến chưa có quyết định (ngày mở sân bay…) không đưa lên bìa như sự thật; ghi "mốc cũ/đề xuất".
- Ô "giống 2 khác 2": điểm "giống" phải CÙNG thước đo cả hai lần (không ghép % trong số DN giải thể với % trong số DN đang hoạt động).
- Mọi nhãn checklist ≤32 ký tự TÍNH CẢ "Giống: "/"Khác: ".

## Bổ sung 12/12 01:00 (NV1 – lượt 12/12, 5 video 16/12 thứ Tư)
- HÔM NAY 12/12/2026 (thứ Bảy). Video đăng 16/12/2026 (thứ Tư). Mốc truyện ≤ 15/12 và sau ngày ra tin.
- Engine giọng vừa sửa (giọng đảo ngược 10/12) – không cần làm gì.
- Không trùng 7 ngày: giải thể DN, cà phê, Long Thành, GRDP tỉnh, Fed–tỷ giá (15/12); sinh con, trả góp nhà, Vân Phong, già hoá Thái Lan, vàng SJC (14/12); lãi tiết kiệm 3,5%, lừa đảo tài khoản, thuế Mỹ 35%, chi tiêu chợ, nhà mua 2022 rao giảm (13/12); sổ đỏ, đáo hạn, xăng Thái, lúa gạo, kiều hối (12/12).
- WiData: dùng được (tin news_feed + vĩ mô), nhưng mọi số vẫn phải mở bài gốc.

## Bổ sung 13/12 01:00 (NV1 – lượt 13/12, 5 video 17/12 thứ Năm)
- HÔM NAY 13/12/2026 (Chủ nhật). Video đăng 17/12/2026 (thứ Năm). Mốc truyện ≤ 16/12 và sau ngày ra tin.
- KHÔNG nói/ghi câu "nhân vật hư cấu, số liệu thật" ở lời đọc hay chữ trên màn (chỉ trong MT). Mô tả MT cũng KHÔNG dùng câu "không khuyến nghị" (NV3 lọc, QL1 12/12).
- Không trùng 7 ngày (10–16/12): bảo hiểm liên kết, hộ kinh doanh thuế, lương tối thiểu, thuốc lá, xe điện, bảng giá đất, rút BHXH, căn hộ bán lại, xuất khẩu lao động Nhật, giỏ quà Tết, sổ đỏ, đáo hạn, xăng Thái, lúa gạo, kiều hối, lãi tiết kiệm 3,5%, lừa đảo tài khoản, thuế Mỹ 35%, chi tiêu chợ, nhà mua 2022, sinh con, trả góp nhà, Vân Phong, già hoá Thái Lan, vàng SJC, giải thể DN, cà phê, Long Thành, thu nhập tỉnh, Fed–tỷ giá, Thủ Thiêm đấu giá, đóng tài khoản, Nvidia, nhà Trung Quốc, vỏ trấu.
- Video kênh chính nay có 2 đoạn mời Zalo do engine tự chèn – không viết thêm CTA trong lời.

## Bổ sung 13/12 02:40 (lỗi người chấm bắt lượt 13/12 – 5 video 17/12)
- Ví dụ "tiết kiệm" phải so với mức nhân vật ĐANG trả (tiệm chưa có công tơ 3 giá trả 1 giá giờ bình thường; điện sinh hoạt tính theo bậc, không theo giờ – TT 60/2025).
- Hai giá trên tiêu đề phải cùng ĐỊA BÀN (giá Vĩnh Long tháng 8 vs "một số nơi miền Tây" tháng 11 = ghép) – không có thì tiêu đề 1 số.
- Cảnh "lần trước" của nước khác (Sri Lanka…) dùng thẻ giấy dấu "LẦN TRƯỚC/Tin cũ", KHÔNG dùng noti ngày hiện tại (người xem tưởng tin VN).
- Câu hỏi lõi của nhân vật ("tiền của bác có sao không") phải được trả lời thẳng trước phép thử.
- Số năm trước dùng trả lời câu hỏi về năm tương lai phải ghi rõ năm trên thẻ + nói "chưa ai công bố, em không đoán".
- Kiểm số "lần trước" có bị cơ quan điều chỉnh sau không (GDP 2022: ước 8,02%, sau sửa 8,54%).
- MT KHÔNG còn câu "X là nhân vật hư cấu; số liệu là thật" (QL1 12/12).

## Bổ sung 14/12 01:00 (NV1 – lượt 14/12, 5 video 18/12 thứ Sáu)
- HÔM NAY 14/12/2026 (thứ Hai). Video đăng 18/12/2026 (thứ Sáu). Mốc truyện ≤ 17/12 và sau ngày ra tin.
- WiData HẾT CREDIT tới 18/12 – KHÔNG gọi. Số liệu bằng WebSearch/WebFetch bài gốc (ghi báo + ngày); giá vàng/dầu/DXY thế giới đọc từ data/wm.bin, data/hh_ohlc.json (lib trong repo).
- Tiêu đề ≤60 ký tự (kiem_goi LỖI >70, cảnh báo 61–70), MỞ BẰNG CỤM NGƯỜI TA GÕ TÌM ("Thưởng Tết 2027", "Shark Phú", "Giá vàng", "Lương", "Xuất khẩu lao động Đài Loan") rồi mới tới 2 số đối lập; có số trong 40 ký tự đầu.
- Không trùng 7 ngày (11–17/12): ngoài danh sách 13/12 thêm GDP 9% vs túi tiền, nợ công 2035, điện khí LNG, giá dừa, Đức phá sản – hàng Việt sang EU.
- Video có lời người thật (Shark Phú): trích NGUYÊN VĂN đã nghe lại từ clip, ghi "Shark Phú – Diễn đàn Kinh tế tư nhân Việt Nam 2026, Hà Nội 2/10/2026" trên màn + MT; KHÔNG ảnh/mặt người đó (thẻ giấy/chữ); nêu cả điểm ĐỒNG Ý và điểm CHƯA ĐỦ DỮ LIỆU bằng số chính thức; không cắt làm sai ý, không công kích.
## Bổ sung 19/12 01:00 (NV1 – lượt 19/12, 5 video 20/12 Chủ nhật)
- HÔM NAY 19/12/2026 (thứ Bảy). Video đăng 20/12/2026 (Chủ nhật). Mốc truyện ≤ 19/12 và sau ngày ra tin. Kiểm THỨ của mọi ngày bằng python datetime.
- Mẫu chính nay là `_video/nv1/ql_shark_phu_nhap_sieu.py` (CH1812SP, đạt 10×9) + `_video/nv1/ql_di_dai_loan.py` (CH1812DL). Sao khung, đổi LO/KEY/nội dung.
- LUẬT BỐI CẢNH XOAY VÒNG (anh Huy 18/12, BẮT BUỘC): mỗi video ≥4 bối cảnh 3D khác nhau; phòng khách 'pk' ≤25% THỜI LƯỢNG 3D; văn phòng 'vp' chỉ cho cảnh lời giải (Huy Nguyễn). Bối cảnh thứ 4 dùng NGÂN HÀNG – thêm vào script:
  CAM['nh'] = {'from': [[0.5, 1.55, 4.0], [0.0, 1.1, -1.5], 42], 'to': [[0.4, 1.5, 3.3], [0.0, 1.1, -1.5], 38]}; SET['nh'] = 'nganhang'; POS['nh'] = ([0, 0, 0.6], [0.8, 0, 0.6]) – trong D3 với t=='nh' cast đứng ('side': -1 cho người thứ 2, không 'ngoi'). Có thể thêm nhân viên quầy {'a': 'nv', 'p': [0, 0, -2.3], 'act': 'noi'} qua kw cast riêng nếu cần (đã dựng thành công lô 20261121_nong_bds). Không ghi tên ngân hàng thật trên label/cap.
  Bối cảnh hợp truyện: quán cafe vỉa hè 'cf' (bàn chuyện), ngân hàng 'nh' (gửi/vay/đổi tiền), phòng khách 'pk' (tối ở nhà), văn phòng 'vp' (lời giải). In cuối script: % thời lượng (theo số chữ 'say') của từng bối cảnh trong 3D; pk ≤25%, đủ 4.
- WiData: còn credit (dùng ≤3 lần, gộp id) – mọi số vẫn phải mở bài gốc công khai, ghi báo + ngày.
- Không trùng 7 ngày (13–19/12): Thủ Thiêm đấu giá, tài khoản ngân hàng 3 năm, Nvidia, nhà Trung Quốc, vỏ trấu, GDP 9%, nợ công 2035, điện khí LNG, giá dừa, Đức phá sản, thưởng Tết 2027, Shark Phú nhập siêu, Đài Loan lao động, xe tay ga, Nixon 1971 vàng, giải thể DN, cà phê, Long Thành, thu nhập tỉnh, Fed–tỷ giá, lãi tiết kiệm 3,5%, lừa đảo tài khoản, thuế Mỹ 35%, trả góp nhà, vàng SJC.
- Video 1/5 của lượt: không viết thêm CTA Zalo trong lời (engine tự chèn).

## Bổ sung 19/12 02:40 (lỗi người chấm bắt lượt 19/12 – 5 video 20/12)
- Số trên tiêu đề/bìa phải CÒN ĐÚNG NGÀY ĐĂNG (WTI "còn 76" khi đăng đã 81) – ưu tiên số điều hành còn hiệu lực (giá xăng kỳ hiện hành).
- Lãi tiết kiệm: tách TẠI QUẦY vs TRỰC TUYẾN vs mức ĐẶC BIỆT (số tiền lớn) – không đặt cạnh nhau trên tiêu đề.
- Mốc so sánh theo thời gian phải là mốc của nhân vật (lúc họ bắt đầu), mốc khác thì ghi NGÀY cụ thể, không chọn mốc đẹp.
- Ưu đãi thuế tạm thời: nêu mức khi hết hạn theo văn bản gốc (BVMT, VAT, TTĐB).
- Video trích lời người thật: không lấy 1 trường hợp để bác câu ông nói về cả nước.

## Bổ sung 20/12 01:00 (NV1 – lượt 20/12, 5 video 21/12 thứ Hai)
- HÔM NAY 20/12/2026 (Chủ nhật). Video đăng 21/12/2026 (thứ Hai). Mốc truyện ≤ 20/12 và sau ngày ra tin. Kiểm THỨ bằng python datetime.
- Mẫu chính: `_video/queue/20261219_0101/video_dai.py` (CH2012LS – đạt 10×9, có bối cảnh 'nh') + `_video/nv1/ql_shark_phu_nhap_sieu.py`. Giữ LUẬT BỐI CẢNH XOAY VÒNG (≥4 bối cảnh, pk ≤25% 3D, vp chỉ cho lời giải). In % bối cảnh cuối script.
- Không trùng 7 ngày (14–20/12): lãi tiết kiệm cuối năm, phạt vượt đèn đỏ, tỷ giá yên, giá xăng giảm, Shark Phú chi đầu tư, Đài Loan lao động, thưởng Tết, xe tay ga, Nixon 1971, Shark Phú nhập siêu, Đức phá sản, điện khí LNG, giá dừa, GDP 9%, nợ công 2035, Nvidia, Thủ Thiêm, tài khoản 3 năm, nhà Trung Quốc, vỏ trấu, Vân Phong, trả góp nhà, sinh con, già hoá Thái Lan, vàng SJC – SJC (CH1412VS).
- Số trên tiêu đề/bìa CÒN ĐÚNG ngày 21/12 (giá ngày 19–20/12, kỳ hiện hành). Hai số cùng kỳ, cùng thước, cùng địa bàn.
- WiData: KHÔNG gọi (để NV1). WebSearch/WebFetch bài gốc, ghi báo + ngày; giá thế giới từ data/wm.bin, data/hh_ohlc.json.

## Bổ sung 23/12 00:50 (NV1 – lượt 23/12, 5 video 28/12 thứ Hai)
- HÔM NAY 23/12/2026 (thứ Tư). Video đăng 28/12/2026 (thứ Hai). Mốc truyện ≤ 27/12 VÀ sau ngày ra tin. Kiểm THỨ bằng python datetime. Số trên tiêu đề/bìa phải còn đúng tới 28/12 (giá/lãi kỳ hiện hành, ghi ngày trên thẻ).
- Mẫu chính: `_video/queue/20261221_0202/video_dai.py` (script `_video/nv1/ql_lai_vay_thang25.py`) + `_video/queue/20261219_0101/video_dai.py`. Giữ LUẬT BỐI CẢNH XOAY VÒNG (≥4 bối cảnh, pk ≤25% 3D, vp chỉ cho lời giải) và in % bối cảnh cuối script. QL1 22/12: thêm 5–8 cảnh ẢNH THẬT tràn khung ('k':'text' + 'anh':'File:…' Commons đích danh, đã mở trang file để chắc có thật, không ảnh có tên công ty/ngân hàng/dự án ở chuyện xấu, không ảnh mặt người thật) xen giữa các cảnh số.
- Không trùng 7 ngày (21–27/12): cà phê, thuế Mỹ 0%/20%, vàng nhẫn, lạm phát 2008, đất vườn, BHXH 1 lần, thịt heo Tết, căn hộ TP.HCM, tỷ giá baht, giảm trừ gia cảnh, vé Tết, lãi vay mua nhà, chung cư HN–Bangkok, thuế hộ kinh doanh, gạo xuất khẩu, sầu riêng, vàng–Fed, lừa đảo cuối năm, vay tiêu dùng Tết, lương Campuchia, Bitcoin, ngân sách 2027, Argentina, ô tô Thái, đấu giá đất Thanh Oai, trợ cấp thất nghiệp, quán ăn, nhà cho thuê, Nhật nhà trống, nợ hộ Thái; kho dự phòng: Zimbabwe, Hàn 1997, Iceland, Madoff, lãi vay nhà Mỹ 1980, Sri Lanka, Thổ Nhĩ Kỳ, thẻ tín dụng Hàn, Nokia, Nhật tiền gửi, Síp 2013, Enron, Detroit lương hưu, Hằng Đại, hoá đơn điện Texas. Cũng đã có cách đây 8–14 ngày: nhà Trung Quốc, GDP 9%, lãi tiết kiệm 10%, xăng Thái, xe tay ga.
- LỖI LƯỢT 21/12 lặp 8/12 KEY: LỘ LỜI GIẢI ở BÌA, chữ trên màn, MT, fb_post. Trước khi nộp: grep mọi chuỗi lời giải của 3 chi tiết trong bia_hook/badge/tieu_de/MT/fb_post/cap các cảnh trước chương ghép. Bìa KHÔNG dùng số giả định hoặc số của 1 người như mức chung. grep "hư cấu" phải = 0 (cả MT).
- WiData: KHÔNG gọi (NV1 giữ). WebSearch/WebFetch bài gốc, ghi báo + ngày; giá thế giới/VN-Index đọc từ data (lib trong repo: data/c/VNINDEX.bin, data/wm.bin, data/hh_ohlc.json).
- Hạn mức tìm web còn ít: mỗi biên kịch ≤25 lượt WebSearch/WebFetch – tìm đúng bài gốc, không tìm lan man.

## Bổ sung 24/12 (PPC v63 – lộ lời giải lượt thứ 3 liên tiếp, 5/5 KEY)
- Trước chương ghép: nhân vật phụ chỉ PHẢN ỨNG ("để về tính đã"), không nêu lý do; ô Giống/Khác không chứa đối tượng/lý do của chi tiết nào; cap cảnh manh mối chỉ ghi giờ/nơi chụp; bìa ẩn dụ cũng là lộ lời giải.
- Số PPP giá hiện hành 2 năm khác nhau không so thẳng; "tỷ đô la quốc tế" ≠ "tỷ USD"; tỷ lệ tăng cả năm không áp cho 1–2 tháng; chỉ số khảo sát không ghi kỳ thì không gắn dịp lễ trên tiêu đề.

## Bổ sung 25/12 01:00 (NV1 – lượt 25/12: 5 video 30/12 thứ Tư + 5 video 31/12 thứ Năm)
- HÔM NAY 25/12/2026 (thứ Sáu). Mốc truyện ≤ ngày trước ngày đăng VÀ sau ngày ra tin; kiểm THỨ bằng python datetime. Số trên tiêu đề/bìa phải còn đúng ngày đăng. Đề xuất ≠ đã ban hành; sắp hiệu lực ≠ đang hiệu lực.
- Mẫu chính: `_video/nv1/ql_luong_toi_thieu_27.py` (chuyện chính sách–túi tiền), `_video/nv1/ql_doi_tien_1985.py` (chuyện lịch sử), `_video/nv1/ql_vuot_thai_ppp.py` (so nước). Giữ LUẬT BỐI CẢNH XOAY VÒNG (≥4 bối cảnh, pk ≤25% 3D, vp chỉ cho lời giải), in % bối cảnh cuối script; 5–8 cảnh ẢNH THẬT tràn khung 'File:' Commons đích danh.
- ẢNH: chuyện phá sản/lừa đảo/tiêu cực KHÔNG dùng từ khoá ảnh có tên công ty/toà nhà công ty (lỗi Enron: ảnh ra đúng LOGO) – dùng skyline thành phố đó. File: của Commons ưu tiên dùng lại tệp đã đạt trong lô 20261221–20261224.
- CẢNH CUỘC GỌI: ≤3 câu, mỗi câu ≤45 ký tự; _kiem_chung in "LỖI CALL" là phải rút.
- LỘ LỜI GIẢI là lỗi 4 lượt liền: trước khi nộp viết ra lời giải 3 chi tiết, grep từng ý trong tiêu đề/bìa/badge/MT/fb_post/cap/lời thoại trước chương ghép.
- Không trùng: toàn bộ danh sách 23/12 + lương tối thiểu 2027, sắm Tết, nhập khẩu Trung Quốc, đổi tiền 1985, VN–Thái PPP, 100 triệu vàng/sổ 2026, nhà ở xã hội, nợ Mỹ, lương hưu 8%, VN-Index trước Tết.
- Mỗi biên kịch ≤18 lượt WebSearch/WebFetch cho MỖI video; đọc file mẫu 1 lần dùng cho cả 2 video.

## Bổ sung 25/12 03:00 (lỗi người chấm bắt lượt 25/12 – 10 video 30–31/12)
- LỘ LỜI GIẢI lần 5: chỗ hay lộ nhất là CẢNH "BA CÂU HỎI" ngay trước chương ghép (HU, NL, CD, VM, AN) và câu giới thiệu vật ở 60s đầu (KT "đã mười tám tuổi", VX "đã tạm ngừng thu"). Ba câu hỏi chỉ được hỏi "X thì liên quan gì?", không gợi hướng trả lời.
- Số khuyến mãi/hiệu lực hết ĐÚNG NGÀY ĐĂNG không lên tiêu đề (CD 8,8% tới 31/12) – chọn cặp số còn hiệu lực sau ngày đăng.
- Tiêu đề "0 đồng hay 3 triệu" phải nói rõ mỗi số là tiền gì (đo / sửa). Bìa số của ĐỀ XUẤT luôn có "?".
- Lịch sử: tìm lệnh/văn bản SỬA sau đó (Mỹ 28/12/1933 bỏ mức giữ 100 đô của lệnh 5/4/1933), không dừng ở văn bản đầu.
- Đề về quy định: tra văn bản cùng đề tài 60 ngày gần nhất trước khi viết (TK thiếu NĐ 436/2026; DL phải thay NĐ 88/2019 bằng NĐ 340/2025).
- Không tự suy "có người thiệt" khi không nguồn nào nói; suy luận cách tính thì ghi trên màn "em hiểu theo khoản…, cần cơ quan … xác nhận".
- Cảnh ngân hàng tránh chiều thứ Bảy/Chủ nhật (quầy nghỉ).

## Bổ sung 26/12 01:00 (NV1 – lượt 26/12: 5 video 1/1/2027 thứ Sáu, Tết Dương lịch)
- HÔM NAY 26/12/2026 (thứ Bảy). Video đăng 1/1/2027. Mốc truyện ≤ 31/12 VÀ sau ngày ra tin; tin mới nhất đọc được là 25–26/12. 1/1/2027 ngân hàng, sàn, cơ quan nhà nước NGHỈ. Kiểm THỨ bằng python datetime (28/12 = thứ Hai, 31/12 = thứ Năm).
- Mẫu chính: `_video/nv1/ql_luong_toi_thieu_27.py` (chính sách–túi tiền), `_video/nv1/ql_doi_tien_1985.py` (lịch sử), `_video/nv1/ql_vuot_indonesia.py` (so nước), `_video/nv1/ql_nhieu_tai_khoan.py` (tin ngân hàng). Đọc 1 mẫu hợp đề, không đọc cả 4.
- Giữ LUẬT BỐI CẢNH XOAY VÒNG (≥4 bối cảnh, pk ≤25% 3D, vp chỉ lời giải), in % bối cảnh cuối script; ≥30% lời ở 3D; 5–8 cảnh ẢNH THẬT 'File:' Commons, ưu tiên tệp đã dùng trong lô 20261221–20261225; ảnh phải HỢP LỜI cảnh đó (sạp rau trong chuyện ngân hàng/lương hưu là lỗi QL1 25/12 bắt).
- SỐ ĐỌC: 'hai trăm bảy đô' người nghe hiểu là 270 → số 101–109 cuối phải có 'linh' ('hai trăm linh bảy'); 'một trăm sáu triệu' → 'một trăm sáu mươi triệu'. kiem_loi nay báo LỖI.
- CẢNH CUỘC GỌI ≤3 câu, mỗi câu ≤45 ký tự.
- LỘ LỜI GIẢI là lỗi 5 lượt liền: viết 1 câu lời giải cho mỗi chi tiết, grep ý đó trong tiêu đề/bìa/badge/MT/fb_post/cap/lời trước chương ghép; "ba câu hỏi" chỉ hỏi "X thì liên quan gì?"; câu giới thiệu vật ở 60s đầu không giải luôn.
- Đề xuất/dự thảo ≠ đã ban hành. Tra văn bản cùng đề 60 ngày gần nhất.
- Không trùng: danh sách 23/12 + 25/12 + VAT riêng xăng dầu, năng suất lao động, khí thải xe máy, Indonesia, Mỹ 1933, đổi tiền lẻ Tết, trợ cấp nghỉ hưu, nhiều tài khoản, chứng chỉ tiền gửi, Anh 1992.
- Mỗi biên kịch ≤18 lượt WebSearch/WebFetch; WebFetch chỉ mở được link do WebSearch trả về. WiData KHÔNG gọi.

## Bổ sung 27/12 01:00 (NV1 – lượt 27/12: 5 video 2/1/2027 thứ Bảy, giữa kỳ nghỉ Tết Dương lịch)
- HÔM NAY 27/12/2026 (Chủ nhật). Video đăng 2/1/2027 (thứ Bảy). Mốc truyện ≤ 1/1/2027 VÀ sau ngày ra tin; tin mới nhất đọc được là 26–27/12. 1/1–3/1 ngân hàng, sàn, cơ quan nhà nước NGHỈ. Kiểm THỨ bằng python datetime.
- Giữ mọi luật 25/12 và 26/12 (bối cảnh xoay vòng ≥4, pk ≤25% 3D, ≥30% lời ở 3D, 5–8 ảnh 'File:' Commons hợp lời, cuộc gọi ≤3 câu × ≤45 ký tự, số 101–109 có "linh", ba câu hỏi không gợi hướng).
- NẾN/biểu đồ ở chương đầu KHÔNG chạy tới mốc thời gian của manh mối. Phép tính gia đình thử cả LÚC BÌNH THƯỜNG. Mua rải nhiều lần thì "chờ mấy năm" chỉ nói cho từng lần mua. Tin nước ngoài: tên nước ở ĐẦU tiêu đề.
- LỘ LỜI GIẢI: ghi 1 câu lời giải mỗi chi tiết ở comment đầu script, grep ý đó trong tiêu đề/bìa/badge/MT/fb_post/cap/lời trước chương ghép.
- Không trùng: danh sách 23–26/12 + kế hoạch tiền 2027, VAT 10%, 10 năm vàng–lương, Campuchia 500 đô, Philippines–Hàn Quốc.
- Mỗi biên kịch ≤18 lượt WebSearch/WebFetch; WebFetch chỉ mở được link do WebSearch trả về. WiData KHÔNG gọi.

## Bổ sung 27/12 01:20 (lỗi người chấm bắt lượt 27/12 – 5 video 2/1)
- Định nghĩa của cơ quan này không gán cho số của cơ quan khác (TC). So hai kênh giữ tiền: thử đổi cả mốc BẮT ĐẦU (VD). Trợ giá/ưu đãi nước ngoài: có dành cho người nước ngoài không (ML). Giá/thuế đổi: so cả với kỳ gần nhất (TD). Ngưỡng luật: đủ mọi điều kiện đi kèm (XC).
- Tiêu đề không dùng số tự chia; số giả định của nhân vật trên bìa là cấm.

## Bổ sung 1/1/2027 19:30 (NV1 – 3 video 3/1 Chủ nhật 07:00, 10:00, 17:00 + 2 video 4/1 thứ Hai 07:00, 10:00)
- HÔM NAY 1/1/2027 (thứ Sáu, nghỉ Tết Dương lịch). Mốc truyện ≤ 1/1/2027 VÀ sau ngày ra tin. 1/1–3/1 ngân hàng, sàn, cơ quan nhà nước NGHỈ. Kiểm THỨ bằng python datetime. Tết Đinh Mùi: tự kiểm ngày trước khi nói còn bao nhiêu ngày.
- CÔNG THỨC THẮNG TUẦN (PPC Bản 67): 1 khoản tiền quen thuộc của một nhà + câu hỏi "ra / bớt / nhận lại bao nhiêu?". Tiêu đề ≤60 ký tự mở bằng cụm người ta gõ tìm, có 1 SỐ TIỀN trong 40 ký tự đầu.
- Giữ mọi luật 25–27/12: bối cảnh xoay vòng ≥4, pk ≤25% 3D, vp chỉ lời giải; ≥30% lời ở 3D; 5–8 ảnh 'File:' Commons hợp lời, ưu tiên tệp đã dùng trong lô 20261221–20261227 (máy này không mở được Commons để xem ảnh mới); cuộc gọi ≤3 câu × ≤45 ký tự; số 101–109 có "linh"; ba câu hỏi không gợi hướng; nến không chạy tới mốc manh mối.
- LỘ LỜI GIẢI: ghi 1 câu lời giải mỗi chi tiết ở comment đầu script, grep ý đó trong tiêu đề/bìa/badge/MT/fb_post/cap/lời trước chương ghép.
- Luật: nêu đủ điều kiện; tra văn bản sửa/thay trong 60 ngày gần nhất; so cả với kỳ gần nhất. Bìa không dùng số giả định của nhân vật.
- KHÔNG dùng nhân vật 'cuong' ở cảnh xấu. Không trùng: toàn bộ danh sách trước + các bài 31/12–2/1.
- Mỗi biên kịch ≤18 lượt WebSearch/WebFetch. WiData KHÔNG gọi.

## Bổ sung 1/1/2027 20:00 (lỗi người chấm bắt lượt 1/1 – 5 video 3/1 và 4/1)
- Đi làm nước ngoài: kiểm NGÀNH được nhận theo thoả thuận trước khi chọn nghề nhân vật (BK thợ cơ khí phải đổi thành thợ xây).
- Luật: không tự suy "khung này nghiêng về phạt nhẹ"; biểu đồ so các cách xử lý không được để hành vi sai trông "rẻ" hơn cách đúng (CN). Luật sắp thay: đóng dấu "sắp thay", ghi mốc mới theo báo nào.
- Hết ưu đãi thuế: nói "trở về quy định cũ", không chốt mức nếu chưa mở nguồn (XG). Số một phần thuế phải ghi "chưa kể VAT".
- Phép thử nợ–vàng so theo LÃI SUẤT, không chia tổng lãi cho số chỉ (VC). Giấy tờ của ai chỉ ghi số của người đó (SM).
- Nghị định, biểu phí: mở trang GỐC của nơi ban hành, chắc hơn 2 bài báo trái nhau (SM).
- File nháp của mỗi biên kịch để ở thư mục riêng /tmp/nhap_<KEY> (lượt này 2 lần ghi đè nhau ở /tmp/gen.py).

## Bổ sung 2/1/2027 01:00 (NV1 – 1 video 4/1 thứ Hai 17:00 + 4 video 5/1 thứ Ba 07:00, 10:00, 12:00, 17:00)
- HÔM NAY 2/1/2027 (thứ Bảy, 01:00 sáng). Tin mới nhất đọc được là 1/1/2027. Mốc truyện ≤ 3/1/2027 VÀ sau ngày ra tin. Ngân hàng, cơ quan nhà nước nghỉ 1/1 tới hết 3/1: nhân vật ra quầy thì để 30–31/12 (thứ Tư, thứ Năm) hoặc trước đó. Mùng 1 Tết Đinh Mùi = 6/2/2027. Kiểm THỨ bằng python datetime.
- Mẫu chính lượt này (đọc 1 mẫu hợp đề): `_video/nv1/ql_luong_bangkok.py` (so nước), `_video/nv1/ql_chuyen_khoan_nham.py` (ngân hàng, luật), `_video/nv1/ql_phi_tin_nhan.py` (khoản tiền quen), `_video/nv1/ql_vang_cuoi.py` (so cách xử lý khoản nợ).
- CÔNG THỨC: 1 khoản tiền quen + "bao nhiêu?". Tiêu đề ≤60 ký tự, mở bằng cụm người ta gõ tìm, có 1 SỐ TIỀN có nguồn trong 40 ký tự đầu.
- Giữ MỌI luật 25/12–1/1 ở trên. Nháp để riêng /tmp/nhap_<KEY>. Lời không dùng "hôm nay", "hôm qua", "đêm qua": nói ngày cụ thể. Không "hư cấu". Không dùng nhân vật 'cuong'.
- Ảnh File: chỉ dùng tệp đã có trong lô 20261221–20270102 (grep "File:" ở meta.json/script), hợp lời cảnh đó; không lặp 1 ảnh >2 lần trong phim.
- Mỗi biên kịch ≤18 lượt WebSearch/WebFetch. WiData KHÔNG gọi.

## Bổ sung 2/1/2027 02:00 (lỗi người chấm bắt lượt 2/1 – CH0401HQ, CH0501 BX LG HB DH)
- Bậc đền theo bảng pháp luật là mức "không vượt quá": viết "cao nhất", không viết "thấp nhất" (BX).
- Biểu đồ so các cách: không thanh nào của cách xấu (vay nóng, giữ tiền nhầm) ngắn hơn cách đúng; số tiền mỗi ngày phải đổi ra tổng số ngày thật (DH).
- Video hướng dẫn khẩn cấp: nhân vật phải làm ĐÚNG việc nên làm, đúng lúc; không để nhân vật làm chậm rồi mới sửa ở lời giải (LG).
- "Giữ lại/đóng băng" chưa phải "đã trả"; số đòi được phải kèm trạng thái (LG).
- Phép thử A/B/C phải loại trừ trường hợp không áp dụng được (HB: bảo hiểm chỉ bảo vệ).
- Đi làm nước ngoài: một năm có nhiều đợt tuyển, ghi rõ ĐỢT; khoản có điều kiện (ngày nghỉ có lương, tiền thôi việc) nói đủ điều kiện (HQ).
- Từ 2/1 cảnh 'bars' đã vẽ dòng 'top' (đơn vị, nguồn) ở đầu khung, 2 dòng; viết ≤110 ký tự cho dễ đọc.
