# -*- coding: utf-8 -*-
# Video BCTC quý – 1 mã/video cho kênh phụ Y2. Xoay vòng VN30 + ngân hàng, mỗi mã 1 lần/quý.
# KHÔNG nêu vùng giá mua (28/12: giá mua tích sản chỉ gửi riêng khách 1:1). Cảnh cuối: quan điểm cá nhân + câu hỏi mở.
import os, sys, json, datetime
CW = os.environ.get('CW', os.path.abspath(os.path.dirname(__file__) + '/../..')); os.environ['CW'] = CW
sys.path.insert(0, CW + '/_video/nv1')
import gen, re
from gen import *
_doc = gen.doc
def _r1(m): return ('%.1f' % (float(m.group(1) + '.' + m.group(2)) + 1e-9)).replace('.', ',')
gen.doc = lambda t: _doc(re.sub(r"(?<![\d.,])(\d+),(\d{2,})(?!\d)", _r1, t))  # lời đọc làm tròn 1 số lẻ, thẻ giữ số chính xác
VN30 = "ACB BCM BID BVH CTG FPT GAS GVR HDB HPG LPB MBB MSN MWG PLX SAB SHB SSB SSI STB TCB TPB VCB VHM VIB VIC VJC VNM VPB VRE".split()
KENH = "Y2 Soi Báo Cáo Tài Chính (@chungkhoanhuynguyen8)"
SO = CW + '/_video/bctc/da_lam.json'
def ds_ma():
    q = max(x['q'] for x in KQ.values() if x.get('q'))
    banks = sorted(s for s, x in KQ.items() if x.get('form') == 'bank' and x.get('q') == q and fund(s).get('mc', 0) >= 3000)
    L = [s for s in VN30 if s in KQ and KQ[s].get('q') == q] + [b for b in banks if b not in VN30]
    return q, L
def chon(n=1):
    """Lấy n mã chưa làm trong quý, vốn hóa lớn trước."""
    q, L = ds_ma(); so = json.load(open(SO)) if os.path.exists(SO) else {}
    da = so.get(q, [])
    L = sorted([s for s in L if s not in da], key=lambda s: -(fund(s).get('mc', 0) or 0))
    return q, L[:n], so
def g2(v): return vn(v, 2).rstrip('0').rstrip(',')
def mot(key, s, ngay, gio, PX):
    x = KQ[s]; gen.NGAY_DL = x.get('date') or datetime.date.today().strftime('%d/%m/%Y')
    sc, M = gen.doc_bctc(key, s, ngay, gio, PX)
    bank = x['form'] == 'bank'; ten = gen.TEN.get(s, s); c = close(s)
    end = sc.pop()
    q_end = ("Định giá trong video theo quan điểm đầu tư cá nhân của Chứng Khoán Huy Nguyễn, và em biết chắc sẽ có anh chị không đồng tình. "
             "Vậy em hỏi thẳng: với giá khoảng %s nghìn đồng hôm nay, anh chị thấy %s đang rẻ hay đắt? "
             "Anh chị bình luận giúp em đúng một con số: mức giá anh chị sẵn sàng mua %s. Người định giá thấp nhất và cao nhất, em sẽ ghim lên đầu và phân tích lại ở video sau. "
             "Nếu anh chị đang cầm %s, bình luận chữ cầm, còn đang chờ mua thì bình luận chữ chờ, để em xem mọi người đang đứng ở phía nào.") % (gen.gia(c), s, s, s)
    end['say'] = doc(q_end); end['cap'] = ('%s RẺ HAY ĐẮT?' % s, 'BÌNH LUẬN 1 CON SỐ'); sc.append(end)
    M['ghim'] = "Anh chị sẵn sàng mua %s ở giá bao nhiêu? Bình luận 1 con số – em ghim mức thấp nhất và cao nhất, phân tích lại ở video sau. Đang cầm ghi CẦM, đang chờ ghi CHỜ." % s
    M['mo_ta'] = M['mo_ta'] + "\n\n" + M['ghim']
    M.update(kenh=KENH, seri="Soi BCTC quý", seri_web="Đọc BCTC")
    if not bank: M['title'] = M['tieu_de'] = M['title'].replace("Đọc BCTC 5 phút | ", "")[:100]
    return sc, M
if __name__ == '__main__':
    n = int(os.environ.get('SO_MA', '1')); now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) + datetime.timedelta(hours=7)
    q, L, so = chon(n)
    if not L: print('HET MA QUY', q); sys.exit(0)
    import pprint
    sys.path.insert(0, CW + '/_video'); import kiem_loi, xung_ho
    lo = now.strftime('%Y%m%d') + '_bctc'; d = CW + '/_video/queue/' + lo; S, M, PX = {}, {}, {}
    for i, s in enumerate(L):
        ngay = (now + datetime.timedelta(days=1)).strftime('%Y-%m-%d'); k = 'BC%s%s' % (now.strftime('%d%m'), s)
        S[k], M[k] = mot(k, s, ngay, '19:00', PX)
        e = [l for l in kiem_loi.kiem([{'loi': xung_ho.le_phep(c['say'])} for c in S[k]], tin_nong=False) if l.startswith('LỖI')]
        print(k, M[k]['title'], 'LOI', e[:3])
    os.makedirs(d, exist_ok=True)
    with open(d + '/video_dai.py', 'w', encoding='utf-8') as f:
        f.write("# -*- coding: utf-8 -*-\n# VIDEO BCTC QUÝ %s – tự sinh %s: %s\n" % (q, now.strftime('%d/%m/%Y'), ", ".join(L)))
        f.write("GOLD = (255, 196, 0); RED = (239, 68, 68); GREEN = (34, 197, 94); BLUE = (56, 189, 248); WHITE = (255, 255, 255)\n\nS = {}\n\n")
        for k, sc in S.items(): f.write("S[%r] = %s\n\n" % (k, pprint.pformat(sc, width=160, sort_dicts=False)))
    json.dump(M, open(d + '/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(PX, open(d + '/px_tuan.json', 'w', encoding='utf-8'), ensure_ascii=False)
    so.setdefault(q, []).extend(L); json.dump(so, open(SO, 'w'), ensure_ascii=False, indent=0)
    open(os.environ.get('GITHUB_OUTPUT', '/dev/null'), 'a').write('lo=%s\n' % lo)
