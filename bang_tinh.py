# Phòng Web 22/12/2026 – MVP "Bảng tính Đọc BCTC 8 quý" (chi_dao mvp_bang_tinh_bctc_2012).
# Sinh tai/bctc-8-quy-<MÃ>.xlsx cho 5 ngân hàng thử. Mọi số do script tính từ data/bctc/<MÃ>.bin và data/fund.bin,
# không gõ tay. Chỉ chỉ số phổ thông (P/E, P/B, ROE, ROA, NIM ước tính, CIR); không khuyến nghị, không giá mục tiêu.
import os, hncodec
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
ROOT = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(ROOT, "tai")
MA = ["VCB", "BID", "CTG", "TCB", "MBB"]
TIM, VANG, TRANG = "4C2766", "F3D27A", "FFFFFF"
def row(sec, name):
    for r in sec:
        if r[0] == name and r[1] == 1: return r[2]
    for r in sec:
        if r[0] == name: return r[2]
    return None
def ql(d): y, m = d[:4], int(d[5:7]); return f"Q{(m + 2) // 3}/{y}"
def ttm(v, i): return sum(v[i:i + 4]) if v and len(v) >= i + 4 and None not in v[i:i + 4] else None
def avg(v, i): return (v[i] + v[i + 4]) / 2 if v and len(v) > i + 4 else (v[i] if v else None)
def dv(a, b): return a / b if a is not None and b else None
F = hncodec.load(os.path.join(ROOT, "data/fund.bin"))
FU, FF = F["updated"], F["v"]["f"]
thin = Side(style="thin", color="DDD3EA"); bd = Border(bottom=thin)
def mot(m):
    b = hncodec.load(os.path.join(ROOT, "data/bctc/%s.bin" % m)); q = b["q"]; d = q["d"]; n = len(d)
    IS, BS = q["is"], q["bs"]
    nii, toi, opx = row(IS, "Thu nhập lãi thuần"), row(IS, "Tổng thu nhập hoạt động"), row(IS, "Chi phí quản lý doanh nghiệp")
    prov, np_ = row(IS, "Chi phí dự phòng rủi ro tín dụng"), row(IS, "Lợi nhuận sau thuế của Công ty mẹ")
    ta, loan, dep, eq = row(BS, "TỔNG CỘNG TÀI SẢN"), row(BS, "Cho vay khách hàng"), row(BS, "Tiền gửi của khách hàng"), row(BS, "Vốn chủ sở hữu")
    ea = [sum(x for x in (row(BS, k)[i] if row(BS, k) else 0 for k in ("Tiền gửi tại NHNN", "Tiền, vàng gửi tại các TCTD khác và cho vay các TCTD khác", "Chứng khoán kinh doanh", "Cho vay khách hàng", "Chứng khoán đầu tư"))) for i in range(n)]
    wb = Workbook(); ws = wb.active; ws.title = "8 quý"
    ws["A1"] = f"{m} – Đọc báo cáo tài chính 8 quý (tỷ đồng)"; ws["A1"].font = Font(bold=True, size=14, color=TIM)
    ws["A2"] = f"Số liệu tại {ql(d[0])}, BCTC hợp nhất. Nguồn: báo cáo tài chính công bố, tổng hợp bởi chungkhoanhuynguyen.com"; ws["A2"].font = Font(italic=True, size=9, color="666666")
    hd = ["Chỉ tiêu"] + [ql(x) for x in d]
    for j, h in enumerate(hd, 1):
        c = ws.cell(4, j, h); c.font = Font(bold=True, color=TRANG); c.fill = PatternFill("solid", fgColor=TIM); c.alignment = Alignment(horizontal="center")
    R = [("KẾT QUẢ KINH DOANH", None, None), ("Thu nhập lãi thuần", nii, "0"), ("Tổng thu nhập hoạt động", toi, "0"), ("Chi phí hoạt động", opx, "0"),
         ("Chi phí dự phòng rủi ro tín dụng", prov, "0"), ("Lợi nhuận sau thuế công ty mẹ", np_, "0"),
         ("CÂN ĐỐI KẾ TOÁN (cuối quý)", None, None), ("Tổng tài sản", ta, "0"), ("Cho vay khách hàng (sau dự phòng)", loan, "0"), ("Tiền gửi của khách hàng", dep, "0"), ("Vốn chủ sở hữu", eq, "0"),
         ("CHỈ SỐ (4 quý gần nhất tính đến quý đó)", None, None),
         ("ROE (%)", [dv(ttm(np_, i), avg(eq, i)) and 100 * dv(ttm(np_, i), avg(eq, i)) for i in range(n)], "0.0"),
         ("ROA (%)", [dv(ttm(np_, i), avg(ta, i)) and 100 * dv(ttm(np_, i), avg(ta, i)) for i in range(n)], "0.00"),
         ("NIM ước tính (%)", [dv(ttm(nii, i), avg(ea, i)) and 100 * dv(ttm(nii, i), avg(ea, i)) for i in range(n)], "0.00"),
         ("Chi phí / thu nhập CIR (%)", [dv(ttm(opx, i), ttm(toi, i)) and 100 * dv(ttm(opx, i), ttm(toi, i)) for i in range(n)], "0.0"),
         ("Cho vay / tiền gửi khách hàng (%)", [dv(loan[i], dep[i]) and 100 * dv(loan[i], dep[i]) for i in range(n)], "0.0")]
    r = 5
    for name, v, fmt in R:
        c = ws.cell(r, 1, name)
        if v is None:
            c.font = Font(bold=True, color=TIM); c.fill = PatternFill("solid", fgColor=VANG)
            for j in range(2, n + 2): ws.cell(r, j).fill = PatternFill("solid", fgColor=VANG)
        else:
            for j, x in enumerate(v[:n], 2):
                cc = ws.cell(r, j, None if x is None else round(x, 4)); cc.number_format = "#,##" + fmt if fmt == "0" else fmt; cc.border = bd
            c.border = bd
        r += 1
    fv = FF.get("v", {}) if False else F["v"]["d"].get(m)
    r += 1; ws.cell(r, 1, f"Định giá theo giá đóng cửa (cập nhật {FU})").font = Font(bold=True, color=TIM); r += 1
    if fv:
        k = dict(zip(FF, fv))
        for lab, key, fm in (("P/E (lần)", "pe", "0.0"), ("P/B (lần)", "pb", "0.00"), ("ROE theo dữ liệu thị trường (%)", "roe", "0.0"), ("Vốn hóa (tỷ đồng)", "mc", "#,##0")):
            ws.cell(r, 1, lab); c = ws.cell(r, 2, k.get(key)); c.number_format = fm; r += 1
    r += 1
    for t in ("Ghi chú: NIM ước tính = thu nhập lãi thuần 4 quý / bình quân tài sản sinh lãi (tiền gửi NHNN, tiền gửi và cho vay TCTD, chứng khoán, cho vay khách hàng); có thể lệch với NIM ngân hàng công bố.",
              "Tỷ lệ nợ xấu không có trong bảng vì nằm ở thuyết minh BCTC, không thuộc 3 báo cáo chính.",
              "Bảng tính để học cách đọc số, không phải khuyến nghị mua bán chứng khoán.",
              "Hỏi thêm về cách đọc số: Zalo 0365.188.286 · chungkhoanhuynguyen.com/ma/" + m + ".html"):
        ws.cell(r, 1, t).font = Font(size=9, color="555555"); r += 1
    ws.column_dimensions["A"].width = 42
    for j in range(2, n + 2): ws.column_dimensions[get_column_letter(j)].width = 12
    ws.freeze_panes = "B5"
    g = wb.create_sheet("Đọc số này thế nào")
    T = [("Đọc số này thế nào? (cho người mới)", None),
         ("Thu nhập lãi thuần", "Tiền lãi ngân hàng thu từ cho vay trừ tiền lãi trả cho người gửi. Đây là nguồn thu chính, thường 70–80% tổng thu nhập."),
         ("Chi phí dự phòng", "Tiền ngân hàng để riêng phòng khi khoản vay không đòi được. Dự phòng tăng mạnh thì lợi nhuận giảm, dù kinh doanh vẫn ổn."),
         ("ROE", "Lợi nhuận một năm trên mỗi 100 đồng vốn của cổ đông. ROE 20% nghĩa là 100 đồng vốn làm ra 20 đồng lãi mỗi năm."),
         ("ROA", "Lợi nhuận trên tổng tài sản. Ngân hàng dùng nhiều tiền gửi nên ROA thường chỉ 1–2%."),
         ("NIM", "Biên lãi ròng: chênh lệch lãi cho vay và lãi huy động, tính trên tài sản sinh lãi. NIM cao nghĩa là mỗi đồng cho vay lãi nhiều hơn."),
         ("CIR", "Chi phí hoạt động trên thu nhập. CIR 30% nghĩa là cứ 100 đồng thu nhập thì tốn 30 đồng để vận hành."),
         ("Cho vay / tiền gửi", "Ngân hàng đang cho vay ra bao nhiêu so với tiền khách gửi. Quá cao thì phải vay thêm từ nơi khác."),
         ("P/E", "Giá cổ phiếu chia lợi nhuận mỗi cổ phiếu. P/E 10 lần: bỏ 10 đồng để mua 1 đồng lãi mỗi năm."),
         ("P/B", "Giá cổ phiếu chia giá trị sổ sách mỗi cổ phiếu. P/B 1,5 lần: trả 1,5 đồng cho 1 đồng vốn trên sổ sách."),
         ("Cách dùng bảng", "Nhìn xu hướng 8 quý thay vì 1 con số; so với ngân hàng cùng nhóm; đọc kèm tin tức và thuyết minh BCTC. Không có chỉ số nào tự nó nói nên mua hay bán.")]
    for i, (a, bb) in enumerate(T, 1):
        g.cell(i, 1, a).font = Font(bold=True, color=TIM, size=13 if bb is None else 11)
        if bb: c = g.cell(i, 2, bb); c.alignment = Alignment(wrap_text=True, vertical="top")
    g.column_dimensions["A"].width = 22; g.column_dimensions["B"].width = 90
    os.makedirs(OUT, exist_ok=True); fn = os.path.join(OUT, "bctc-8-quy-%s.xlsx" % m); wb.save(fn); return fn, ql(d[0])
if __name__ == "__main__":
    for m in MA:
        try: print(*mot(m))
        except Exception as ex: print("LOI", m, ex)
