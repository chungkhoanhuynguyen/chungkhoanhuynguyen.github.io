# Tốc độ web – Lighthouse điện thoại (2026-12-20)

Mỗi trang đo 2 lần, lấy lần tốc độ cao hơn. Ngưỡng báo: tốc độ < 70 hoặc CLS > 0,1.

| Trang | Tốc độ | SEO | Dễ dùng | Chuẩn | LCP | TBT | CLS | Cần sửa |
|---|---|---|---|---|---|---|---|---|
| / | 95 | 100 | 100 | 73 | 1.4 s | 260 ms | 0.005 | Browser errors were logged to the console; Uses deprecated APIs; Minimize main-thread work |
| /dich-vu-kenh-youtube.html | 99 | 100 | 100 | 73 | 1.6 s | 0 ms | 0.028 | Browser errors were logged to the console; Uses deprecated APIs; Issues were logged in the `Issues` panel in Chrome Devtools |
| /dinh-gia-co-phieu.html | 93 | 100 | 100 | 73 | 1.6 s | 0 ms | 0.144 | Browser errors were logged to the console; Uses deprecated APIs; Avoid large layout shifts |
| /f0/ | 98 | 100 | 100 | 73 | 1.9 s | 0 ms | 0.007 | Browser errors were logged to the console; Uses deprecated APIs; Issues were logged in the `Issues` panel in Chrome Devtools |
| /gia-vang-sjc-hom-nay.html | 84 | 100 | 100 | 73 | 1.6 s | 0 ms | 0.301 | Browser errors were logged to the console; Uses deprecated APIs; Avoid large layout shifts |
| /ma/FPT.html | 86 | 100 | 100 | 73 | 1.6 s | 0 ms | 0.258 | Browser errors were logged to the console; Uses deprecated APIs; Avoid large layout shifts |

## Nguồn dịch chuyển bố cục (CLS > 0,05)

- /dinh-gia-co-phieu.html: 0.142 – body.hnbar > main > article > p `<p>` Web font loaded, Web font loaded, Web font loaded
- /dinh-gia-co-phieu.html: 0.002 – article > table.mt > tbody > tr `<tr>` 
- /gia-vang-sjc-hom-nay.html: 0.301 – body.hnbar > main > article > div.vgk `<div class="vgk">` Web font loaded, Web font loaded, Web font loaded
- /ma/FPT.html: 0.258 – body.hnbar > main > article > section#soi3 `<section class="s3" id="soi3" aria-label="Soi 3 dòng báo cáo tài chính FPT">` Web font loaded, Web font loaded, Web font loaded
- /ma/FPT.html: 0.020 – body.hnbar > main > article > section#soi3 `<section class="s3" id="soi3" aria-label="Soi 3 dòng báo cáo tài chính FPT">` 
