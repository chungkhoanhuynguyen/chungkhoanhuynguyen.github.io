# Tự kiểm văn phong lời thoại trước khi dựng (anh Huy 6/11: "viết lời thoại hơi kém, tự cải thiện, đừng để tôi sửa nhiều").
# Trả về danh sách lỗi; xưởng ghi vào KEY_qc.txt, NV3 không đăng nếu còn dòng "LỖI".
import re
CAM = [(r"\btôi\b|(?<!\d )(?<!người )\bbạn\b(?!\s*(bè|nào|học|đồng hành|đời|thân|[A-Z]{2,})\b)", "gọi 'bạn'/xưng 'tôi' – phải xưng em, gọi anh chị"),
       (r"không phải (là )?khuyến nghị|chia sẻ kiến thức", "câu miễn trừ – anh Huy đã bỏ"),
       (r"(?i)nhân vật (là )?hư cấu|(câu )?chuyện hư cấu|là hư cấu", "câu 'nhân vật hư cấu' – anh Huy 10/12: video kể chuyện/3D vốn là hư cấu, không cần nói"),
       (r"em là Huy|môi giới chứng khoán\.", "tự giới thiệu 'em là môi giới' – không cần"),
       (r"bình luận giúp em|để lại (giúp em )?một chữ", "câu cuối phải là câu hỏi mở thuần, không xin bình luận"),
       (r"phần trăm (một|1) năm", "viết 'X phần trăm mỗi năm' – 'một năm' làm phụ đề ra '5 phần 101 năm' (VT6VANG)"),
       (r"\bphẩy (hai|ba|bốn|năm|sáu|bảy|tám|chín) mươi\b|\bphẩy mười\b", "số lẻ 2 chữ số sau dấu phẩy ('tám phẩy tám mươi hai' ra phụ đề '8,8 12%' – CH2411NX V0; 'bốn phẩy mười lăm' NONG1711A) – nói làm tròn 1 chữ số, số chính xác để trên thẻ"),
       (r"\b(tỷ|triệu) (một|hai|ba|bốn|năm|sáu|bảy|tám|chín)(?! (trăm|mươi|nghìn|triệu|phần|tháng|năm|người|lần|cây|khu|ngân|tuổi|giờ|hai nghìn|một nghìn))\b", "nói tắt 'một tỷ hai', 'hai triệu bảy' – phụ đề ra '1.000.000.002', '2.000.007' (NV1 21/11: CH2611HT V1, CH2811TP V1; lần 4 sau CH2411NX, CH2711TN) – nói đủ 'một tỷ hai trăm triệu', 'hai triệu bảy trăm nghìn'"),
       (r"(?<!phần )\btrăm (một|hai|ba|bốn|sáu|bảy|tám|chín)\b(?! (mươi|mốt))|(?<!phần )\btrăm năm (đô|đồng|nghìn|triệu|tỷ|điểm|tấn)\b", "số 'hai trăm bảy' người nghe hiểu là 270 (CH3012VM: 206,7 đô) – nói 'hai trăm linh bảy' hoặc 'hai trăm bảy mươi'"),
       (r"\b(hai|ba|bốn) phần (ba|tư|năm)\b", "phân số 'hai phần ba' ra phụ đề '2 phần ba' (NONG2611A V1) – nói 'khoảng sáu mươi bảy phần trăm'"),
       (r"\bmột phần\b(?! trăm)", "'một phần …' ra phụ đề '1 phần' (CH2011VON, CH2211VANG, CH2311DN V1) – nói 'khoảng X phần trăm' hoặc 'có nguyên nhân từ'"),
       (r"\b(OK|ok|wow|(?<!nhập )(?<!xuất )siêu(?! thị)(?! âm)(?! xe)|cực kỳ khủng|bùng nổ|x\d+ tài khoản)\b", "từ giật gân/thiếu chuẩn mực")]
CHU_NGU = r"\b(em|anh chị|ngân hàng|nhà nước|NHNN|thị trường|cổ phiếu|doanh nghiệp|công ty|giá|lãi suất|đây|điều|số tiền|khoản|kỳ hạn|tin|mốc|hợp đồng|hai bên|nhà đầu tư|dòng tiền|lợi nhuận|vốn|họ|nó|các|mỗi|như vậy|vì vậy|tuy nhiên|theo|nếu|khi|trong|sau|từ|với|hạn mức|quy mô|chênh|đợt|cơ chế|hoán đổi|[A-Z]{3}\b)"
def kiem_bang_dien():
    """25/12 QL1: màn hình bảng điện trong cảnh 3D không được ghi chỉ số/mã/giá (số cũ hoặc số bịa)."""
    import os
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "anim3d/src/videos/chitiet/sets_tc.ts")
    if os.path.exists(p) and re.search(r"VN-?INDEX|\"(VNM|HPG|VCB|FPT)\"", open(p, encoding="utf-8").read()): return ["LỖI bảng điện 3D: sets_tc.ts ghi mã/chỉ số gõ cứng – chỉ vẽ nến và ô màu"]
    return []
def kiem(canh, cau_hoi=None, tin_nong=True, dai=False):
    loi = []
    loi += kiem_bang_dien()
    for i, c in enumerate(canh):
        t = c.get("loi", "")
        for pat, ly in CAM:
            if "miễn trừ" in ly and not tin_nong: continue
            if re.search(pat, t, re.I if "bạn" not in pat else 0): loi.append("LỖI cảnh %d: %s" % (i + 1, ly))
        for s in re.split(r"(?<=[.!?])\s+", t.strip()):
            w = s.split()
            if 0 < len(w) < 6 and not re.search(CHU_NGU, s, re.I): loi.append(("LỖI" if tin_nong else "CẢNH BÁO") + " cảnh %d: câu cụt thiếu chủ ngữ – \"%s\"" % (i + 1, s))
            if len(w) > 38: loi.append("CẢNH BÁO cảnh %d: câu quá dài (%d từ) – tách đôi" % (i + 1, len(w)))
        if re.search(r"\b(\w+) \1\b", t, re.I): loi.append("CẢNH BÁO cảnh %d: lặp từ liền nhau" % (i + 1))
    if tin_nong and canh:
        # (25/11 anh Huy: "Ko có mở bài à đọc thế ai nghe" – SN2511NOXAU mở thẳng bằng tin) → cảnh 1 = MỞ BÀI chạm túi tiền/nỗi lo người xem,
        # tin (ai – vừa làm gì – bao nhiêu – khi nào) nằm ở cảnh 1 hoặc 2.
        t0 = canh[0].get("loi", "")
        if not re.search(r"anh chị", t0, re.I) or not re.search(r"\?", t0):
            loi.append("LỖI cảnh 1: thiếu MỞ BÀI – câu đầu phải hỏi thẳng anh chị về nỗi lo/túi tiền của họ (có dấu ?), rồi mới vào tin")
        tin = " ".join(c.get("loi", "") for c in canh[:4])   # dẫn chuyện kiểu TBCK: hỏi → niềm tin → chuyện trước/sau → tin
        if len(tin.split()) < 25 or not re.search(r"\bvừa\b|\bhôm nay\b|\bsáng nay\b|\bchiều nay\b|\btối qua\b|\bphiên\b", tin, re.I):
            loi.append("LỖI cảnh 1–4: chưa nói rõ TIN GÌ (ai – vừa làm gì – bao nhiêu – khi nào)")
    if dai and canh:
        # (4/12 QL1: 4/9 video dài CH0712NS/TS/TG, CH0812DA mở thẳng bằng tin, lọt máy soát vì trước đây chỉ kiểm tin_nong) →
        # video dài: 2 cảnh đầu (~30 giây) phải có câu hỏi/câu chuyện chạm anh chị, câu đầu KHÔNG được là câu đưa tin.
        t2 = " ".join(c.get("loi", "") for c in canh[:2]); c0 = re.split(r"(?<=[.!?])\s+", canh[0].get("loi", "").strip())[0]
        if "?" not in t2 or not re.search(r"anh chị|nhà mình|mình|ai trong", t2, re.I):
            loi.append("LỖI mở bài video dài: 2 cảnh đầu phải có câu hỏi hoặc câu chuyện chạm anh chị (có dấu ?), chưa vào tin vội")
        if re.match(r"\s*(theo |ngày \d|sáng |chiều |tối |hôm qua|vừa |tổng cục|cục thống kê|ngân hàng nhà nước|bộ |chính phủ|quốc hội|tháng \d+ vừa|quý \w+ vừa)", c0, re.I) or re.match(r"\s*(NHNN|[A-Z]{3}\b)", c0):
            loi.append("LỖI mở bài video dài: câu đầu là câu đưa tin (\"%s…\") – mở bằng câu hỏi/tình huống người thật trước" % c0[:50])
    if cau_hoi is not None:
        q = cau_hoi.get("loi", "")
        if not q.strip().endswith("?"): loi.append("LỖI câu kết: phải là câu hỏi mở, kết bằng dấu ?")
        if not re.search(r"anh chị", q, re.I): loi.append("CẢNH BÁO câu kết: nên hỏi thẳng 'anh chị'")
    return loi
