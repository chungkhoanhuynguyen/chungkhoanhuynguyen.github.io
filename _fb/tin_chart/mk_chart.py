"""Ảnh FB kiểu 'VIC metro' (anh Huy 27/11): đầu tối (tên, giá to, %), hook 2 dòng (dòng 2 nền vàng),
biểu đồ trắng có nhãn viên thuốc đen + dây dẫn, vùng tô mờ, đường đứt đoạn, chữ web góc phải dưới.
Dùng: python3 _fb/tin_chart/mk_chart.py cfg.json   (mảng cấu hình, xem mẫu out/*.json)
cfg: ra, ten, sym, gia (chuỗi), doi (chuỗi), mau_doi ('xanh'|'do'), st [[nhãn,giá trị]...], hook1, hook2,
 loai: 'nen' (ohlc: lay_gia mã + den_ngay) | 'duong' (series: [{ten,mau,diem:[[ngày,giá]...]}]),
 diem [{t,g,chu,dx,dy}], muc [{g,chu}], vung [{tren,duoi,chu,mau}], don_vi, nguon (chữ nhỏ dưới chart).
R&D 10/12 (loai 'nen' mặc định kiểu app giá/TradingView; 'kieu_nen':'cu' = kiểu cũ): trục phiên liền, thân nến 0,72 khe,
 tag giá cuối màu nến (muc lệch ≤0,3% giá cuối tự nhập vào tag, giữ chữ muc), nhãn MA20/MA50, số trục kiểu Việt,
 'pct_tu':'YYYY-MM-DD' (+'pct_chu':'từ đáy 9/11', 'pct_gia' nếu muốn mốc khác đáy/đỉnh phiên đó) = mũi tên + thẻ % thật tới giá cuối,
 'le_phai' (mặc định 9 phiên trống bên phải). Ảnh trước/sau: _fb/tin_chart/rd/SS_*.jpg."""
import sys, os, json, datetime as dt
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')); sys.path.insert(0, ROOT); sys.path.insert(0, ROOT + '/_fb/anh_lo')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.dates as md
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, Rectangle
FD = ROOT + '/_video/engine/fonts/BeVietnamPro-'
for w in ('Medium', 'SemiBold', 'Bold', 'ExtraBold', 'Black'): fm.fontManager.addfont(FD + w + '.ttf')
plt.rcParams['font.family'] = 'Be Vietnam Pro'
UP, DN, INK = '#1f8a57', '#c43c32', '#1d1726'
D = lambda s: dt.date.fromisoformat(s)
def VN(v):  # số kiểu Việt: 26.342 / 4.215,5 / 57,1
    if abs(v) >= 1000: return '{:,.0f}'.format(v).replace(',', '.')
    return ('{:,.2f}'.format(v) if abs(v) < 100 else '{:,.1f}'.format(v)).replace(',', 'X').replace('.', ',').replace('X', '.').rstrip('0').rstrip(',')

def ve(c):
    fig = plt.figure(figsize=(10.8, 10.8), dpi=100)
    APP = c.get('kieu', 'app' if c['loai'] in ('nen', 'duong') else 'cu') == 'app'
    col = '#22c55e' if c.get('mau_doi', 'xanh') == 'xanh' else '#f05252'
    if APP:  # 29/11 anh Huy: đầu gọn kiểu app giá (nền trắng, mã to, giá to, bỏ hàng số phụ)
        col = '#16a34a' if c.get('mau_doi', 'xanh') == 'xanh' else '#dc2626'
        fig.text(.035, .955, c.get('ma_ngan', c['ten']), fontsize=34, fontweight='bold', color=INK, va='center')
        fig.text(.035, .915, c.get('ten_dai', c.get('sym', '')), fontsize=17, color='#6b6577', va='center')
        fig.text(.965, .955, c['gia'], fontsize=40, fontweight='bold', color=col, ha='right', va='center')
        fig.text(.965, .915, c['doi'], fontsize=17, fontweight='semibold', color=col, ha='right', va='center')
        fig.add_artist(plt.Line2D([.035, .965], [.885, .885], color='#e6e2ea', lw=1.5))
    else:
        fig.patches.append(Rectangle((0, .865), 1, .135, transform=fig.transFigure, color='#0b1222', zorder=0))
        fig.text(.025, .963, c['ten'], fontsize=31, fontweight='bold', color='white', va='center')
        fig.text(.025, .925, c.get('sym', ''), fontsize=19, color='#9aa3b5', va='center')
        fig.text(.975, .958, c['gia'], fontsize=46, fontweight='black', color=col, ha='right', va='center')
        fig.text(.975, .918, c['doi'], fontsize=22, fontweight='bold', color=col, ha='right', va='center')
        x = .025; R = fig.canvas.get_renderer()
        for a, b in c.get('st', []):
            t = fig.text(x, .885, a, fontsize=16, color='#9aa3b5', va='center'); x += t.get_window_extent(R).width / 1080 + .008
            t = fig.text(x, .885, b, fontsize=16, fontweight='bold', color='white', va='center'); x += t.get_window_extent(R).width / 1080 + .028
    # 29/11 anh Huy gợi ý: kiểu ảnh app giá – chart chiếm gần hết khung, thẻ tin báo, hook 2 dòng to đè lên chart (đen + đỏ)
    if not APP:
        fig.text(.5, c.get('h1y', .824), c['hook1'], fontsize=c.get('co1', 34), fontweight='black', color=INK, ha='center', va='center')
        fig.text(.5, .757, c['hook2'], fontsize=c.get('co2', 34), fontweight='black', color=INK, ha='center', va='center',
                 bbox=dict(boxstyle='round,pad=0.25', fc='#ffd23f', ec='none'))
        fig.add_artist(plt.Line2D([0, 1], [.718, .718], color=INK, lw=3))
    ax = fig.add_axes([.02, .05, .89, .80] if APP else [.02, .095, .89, .605]); ax.yaxis.tick_right(); ax.tick_params(labelsize=15, colors='#5f5a69', length=0)
    for s in ('top', 'left', 'bottom', 'right'): ax.spines[s].set_visible(False)
    ax.grid(color='#f1eef4', lw=1)
    if c['loai'] == 'nen':
        if c.get('hh'):  # 29/11: nến hàng hóa/tỷ giá thế giới từ data/hh_ohlc.json (ohlc.py): gold, silver, brent, wti, dxy, usdvnd, btc, sp500
            b = [r for r in json.load(open(ROOT + '/data/hh_ohlc.json'))[c['hh']] if r['time'] <= c['den_ngay']][-(c.get('n', 125) + 50):]
        else:
            from lay_gia import lay
            b = [r for r in lay(c['ma'], c.get('n', 125)) if r['time'] <= c['den_ngay']]
        TV = c.get('kieu_nen', 'tv') == 'tv'  # R&D 10/12: kiểu app giá/TradingView – trục phiên liền (bỏ khoảng nghỉ), thân nến dày, tag giá cuối theo màu nến, nhãn MA, mũi tên % từ mốc
        if TV:
            if c.get('hh') and len(b) > 50: b0 = 50
            else: b0 = 0
            xs = list(range(len(b))); IDX = {r['time']: i for i, r in enumerate(b)}
            def XI(t):
                ks = [i for tt, i in IDX.items() if tt <= t]; return max(ks) if ks else 0
            c['_XI'] = XI; w = .72
            for xx, r in zip(xs, b):
                u = r['close'] >= r['open']; cl = UP if u else DN
                ax.vlines(xx, r['low'], r['high'], color=cl, lw=1.5)
                ax.add_patch(Rectangle((xx - w / 2, min(r['open'], r['close'])), w, max(abs(r['close'] - r['open']), (r['high'] - r['low']) * .08 + 1e-9), color=cl))
            cs = [r['close'] for r in b]
            for n, cl in ((20, '#d08a1e'), (50, '#6a2d86')):
                m = [None if i < n - 1 else sum(cs[i - n + 1:i + 1]) / n for i in range(len(cs))]
                ax.plot([xx for xx, v in zip(xs, m) if v], [v for v in m if v], color=cl, lw=2.6)
            ax2 = ax.twinx(); ax2.bar(xs, [r['volume'] for r in b], color=[(UP if r['close'] >= r['open'] else DN) for r in b], alpha=.3, width=.75)
            ax2.set_ylim(0, max(max(r['volume'] for r in b), 1) * (9 if APP else 5.5)); ax2.set_yticks([]); ax2.yaxis.set_visible(False)
            for sp in ax2.spines.values(): sp.set_visible(False)
            ax.yaxis.tick_right(); ax.set_zorder(ax2.get_zorder() + 1); ax.patch.set_visible(False)
            bb = b[b0:]; lo = min(r['low'] for r in bb); hi = max(r['high'] for r in bb)
            ax.set_xlim(b0 - 1.5, len(b) - 1 + c.get('le_phai', 9))
            lc = UP if b[-1]['close'] >= b[-1]['open'] else DN
            ax.axhline(cs[-1], color=lc, lw=1.2, ls=(0, (2, 3)), alpha=.8)
            c['_tag'] = (cs[-1], lc); c['_muc_bo'] = True
            gan = [m for m in c.get('muc', []) if abs(m['g'] - cs[-1]) <= .003 * abs(cs[-1])]  # mức trùng giá cuối → nhập vào tag, giữ chữ của cfg
            if gan and not c.get('tag_chu'): c['tag_chu'] = gan[0]['chu']
            c['muc'] = [m for m in c.get('muc', []) if m not in gan]
            ax.text(.012, .985, 'MA20', transform=ax.transAxes, fontsize=14, fontweight='bold', color='#d08a1e', va='top')
            ax.text(.095, .985, 'MA50', transform=ax.transAxes, fontsize=14, fontweight='bold', color='#6a2d86', va='top')
            if c.get('pct_tu'):  # mũi tên % từ một mốc (giá trị thật: giá đóng/đáy/đỉnh của phiên đó) tới giá cuối
                i0 = XI(c['pct_tu']); g0 = c.get('pct_gia', b[i0]['low'] if cs[-1] >= b[i0]['close'] else b[i0]['high'])
                pc = (cs[-1] / g0 - 1) * 100; xa = len(b) + 2.5; pcl = '#16a34a' if pc >= 0 else '#dc2626'
                ax.plot([i0, xa], [g0, g0], color='#8a8496', lw=1.1, ls=(0, (4, 3)))
                ax.annotate('', xy=(xa, cs[-1]), xytext=(xa, g0), arrowprops=dict(arrowstyle='-|>,head_width=0.5,head_length=0.9', color=pcl, lw=3.2))
                c['_pct'] = (xa, (g0 + cs[-1]) / 2, ('+' if pc >= 0 else '−') + ('%.1f' % abs(pc)).replace('.', ',') + '%', c.get('pct_chu', ''), pcl)
        else:
            xs = [D(r['time']) for r in b]; w = .6
            for xx, r in zip(xs, b):
                u = r['close'] >= r['open']; cl = UP if u else DN
                ax.vlines(xx, r['low'], r['high'], color=cl, lw=1.2)
                ax.add_patch(Rectangle((md.date2num(xx) - w / 2, min(r['open'], r['close'])), w, max(abs(r['close'] - r['open']), (r['high'] - r['low']) * .04 + 1e-9), color=cl))
            cs = [r['close'] for r in b]
            for n, cl in ((20, '#d08a1e'), (50, '#6a2d86')):
                m = [None if i < n - 1 else sum(cs[i - n + 1:i + 1]) / n for i in range(len(cs))]
                ax.plot([xx for xx, v in zip(xs, m) if v], [v for v in m if v], color=cl, lw=2.6)
            lo, hi = min(r['low'] for r in b), max(r['high'] for r in b)
            ax2 = ax.twinx(); ax2.bar(xs, [r['volume'] for r in b], color=[(UP if r['close'] >= r['open'] else DN) for r in b], alpha=.3, width=.7)
            ax2.set_ylim(0, max(r['volume'] for r in b) * (9 if APP else 5.5)); ax2.set_yticks([]); ax2.yaxis.set_visible(False)
            for sp in ax2.spines.values(): sp.set_visible(False)
            ax.yaxis.tick_right(); ax.set_zorder(ax2.get_zorder() + 1); ax.patch.set_visible(False)
            ax.axhline(cs[-1], color='#6a2d86', lw=1, ls=':', alpha=.6)
            if c.get('hh') and len(xs) > 50:  # đã lấy dư 50 phiên để MA50 chạy từ mép trái
                ax.set_xlim(md.date2num(xs[50]) - 2, md.date2num(xs[-1]) + 3); lo = min(r['low'] for r in b[50:]); hi = max(r['high'] for r in b[50:])
    elif c['loai'] == 'cot':  # 28/11: so 2–3 con số thật – cot: [[nhãn, giá trị, chữ trên cột], ...], noi: [chỉ số tô đỏ], chenh: chữ nhãn chênh
        hs = c['cot']; xs = list(range(len(hs)))
        cls = [DN if i in c.get('noi', [len(hs) - 1]) else '#3b4cc0' for i in xs]
        ax.bar(xs, [h[1] for h in hs], color=cls, width=.55, zorder=3)
        for i, h in enumerate(hs):
            ax.text(i, h[1], h[2] if len(h) > 2 else str(h[1]), ha='center', va='bottom', fontsize=30, fontweight='black', color=cls[i])
        ax.set_xticks(xs); ax.set_xticklabels([h[0] for h in hs], fontsize=19, fontweight='bold', color=INK)
        lo, hi = 0, max(h[1] for h in hs) * 1.42
        if c.get('chenh'): ax.text(.5, .98, c['chenh'], transform=ax.transAxes, ha='center', va='top', fontsize=24, fontweight='black', color='white', bbox=dict(boxstyle='round,pad=0.4', fc=INK, ec='none'))
    else:
        lo, hi = 1e18, -1e18
        for s in c['series']:
            xs = [D(p[0]) for p in s['diem']]; ys = [p[1] for p in s['diem']]
            ax.plot(xs, ys, color=s.get('mau', '#3b4cc0'), lw=s.get('lw', 3.2), label=s.get('ten'))
            ax.scatter([xs[-1]], [ys[-1]], s=60, color=s.get('mau', '#3b4cc0'), zorder=5)
            lo, hi = min(lo, min(ys)), max(hi, max(ys))
        if any(s.get('ten') for s in c['series']): ax.legend(loc='upper left', fontsize=15, frameon=False)
    for m in c.get('muc', []): lo, hi = min(lo, m['g']), max(hi, m['g'])
    if c['loai'] == 'cot': ax.set_ylim(0, hi); ax.set_yticks([])
    else: pad = (hi - lo) * c.get('dem', .42 if APP else .18); ax.set_ylim(lo - pad, hi + pad)
    for v in c.get('vung', []):
        ax.axhspan(v['duoi'], v['tren'], color=v.get('mau', '#c43c32'), alpha=.10, lw=0)
        ax.text(.02 if v.get('trai') else .97, v['tren'], v['chu'], transform=ax.get_yaxis_transform(), ha='left' if v.get('trai') else 'right', va='bottom', fontsize=15, fontweight='semibold', color=v.get('mau_chu', '#7a2620'))
    for m in c.get('muc', []):
        ax.axhline(m['g'], color='#8a8496', lw=1.2, ls=(0, (5, 4)))
        ax.text(.99, m['g'], ' ' + m['chu'] + ' ', transform=ax.get_yaxis_transform(), ha='right', va='center', fontsize=14, color='white', bbox=dict(boxstyle='square,pad=0.2', fc='#5f5a69', ec='none'))
    if c['loai'] == 'cot': pass
    elif c.get('_XI'): ax.set_xticks([])
    elif c.get('truc_nam'): ax.xaxis.set_major_locator(md.YearLocator()); ax.xaxis.set_major_formatter(md.DateFormatter('%Y'))  # chuỗi nhiều năm (27/11)
    else: ax.xaxis.set_major_locator(md.MonthLocator()); ax.xaxis.set_major_formatter(md.DateFormatter('T%-m'))
    if c.get('y_cham'): ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: '{:,.0f}'.format(v).replace(',', '.')))
    if c['loai'] != 'cot': ax.tick_params(axis='x', labelsize=17, colors=INK)
    if APP and not c.get('_XI'): ax.set_xticklabels([]); ax.tick_params(axis='x', length=0)
    if c.get('_XI') and not c.get('y_cham'): ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: VN(v)))
    for d in c.get('diem', []):
        xx = c['_XI'](d['t']) if c.get('_XI') else D(d['t']); ax.scatter([xx], [d['g']], s=90, facecolor='white', edgecolor=INK, lw=2.4, zorder=8)
        ax.annotate(d['chu'], (xx, d['g']), xytext=(d.get('dx', 30), d.get('dy', 0)), textcoords='offset points',
                    fontsize=15, fontweight='semibold', color='white', va='center', ha='left' if d.get('dx', 30) >= 0 else 'right', zorder=9,
                    bbox=dict(boxstyle='round,pad=0.45,rounding_size=0.9', fc=INK, ec='none'),
                    arrowprops=dict(arrowstyle='-', color=INK, lw=1.3, shrinkA=0, shrinkB=5))
    if c.get('_tag'):  # tag giá cuối kiểu app: hộp màu nến dính trục phải
        g, lc = c['_tag']; ax.text(1.0, g, ' ' + c.get('tag_chu', VN(g)) + ' ', transform=ax.get_yaxis_transform(), ha='left', va='center', fontsize=15, fontweight='bold', color='white', zorder=10, clip_on=False, bbox=dict(boxstyle='square,pad=0.25', fc=lc, ec='none'))
    if c.get('_pct'):
        xa, ym, t1, t2, pcl = c['_pct']
        lo_, hi_ = ax.get_ylim(); up_ = pcl == '#16a34a'; yb = c['_tag'][0] + (hi_ - lo_) * (.05 if up_ else -.05)
        ax.text(xa + .6, yb, t1 + ('\n' + t2 if t2 else ''), ha='right', va='bottom' if up_ else 'top', fontsize=24, fontweight='black', color='white', zorder=10, linespacing=1.0,
                bbox=dict(boxstyle='round,pad=0.35,rounding_size=0.6', fc=pcl, ec='white', lw=2.5))
    if APP:
        import matplotlib.patheffects as pe
        st = [pe.withStroke(linewidth=7, foreground='white')]
        f1 = c.get('co1') if c.get('kieu') == 'app' and c.get('co1') else min(54, int(54 * 24 / max(len(c['hook1']), 1)))
        f2 = c.get('co2') if c.get('kieu') == 'app' and c.get('co2') else min(54, int(54 * 24 / max(len(c['hook2']), 1)))
        fig.text(.04, c.get('hook_y', .145), c['hook1'], fontsize=f1, fontweight='black', color=INK, path_effects=st)
        fig.text(.04, c.get('hook_y', .145) - .08, c['hook2'], fontsize=f2, fontweight='black', color='#d32f2f', path_effects=st)
        if not c.get('the') and c.get('tin'): c['the'] = {'nhan': c.get('nhan', 'TIN NÓNG'), 'tieu_de': c['tin']}
        if c.get('the'):  # thẻ tin báo: nhãn đỏ + tiêu đề đậm
            t = c['the']; x0, w = c.get('the_x', .43), c.get('the_w', .55); y1 = .87
            fig.patches.append(Rectangle((x0, y1 - .045), w, .045, transform=fig.transFigure, color='#b91c1c', zorder=5))
            fig.text(x0 + .015, y1 - .0225, t['nhan'], fontsize=15, color='white', va='center', zorder=6)
            import textwrap
            ln = textwrap.wrap(t['tieu_de'], c.get('the_cr', 34)); h = .045 * len(ln) + .02
            fig.patches.append(FancyBboxPatch((x0, y1 - .045 - h), w, h, boxstyle='square,pad=0', transform=fig.transFigure, fc='white', ec='#e6e2ea', lw=1.2, zorder=5))
            for i, l in enumerate(ln): fig.text(x0 + .015, y1 - .045 - .032 - .045 * i, l, fontsize=c.get('the_co', 21), fontweight='bold', color=INK, va='center', zorder=6)
    if c.get('don_vi'): fig.text(.92, .705, c['don_vi'], fontsize=13, color='#8a8496', ha='right')
    if c.get('nguon') and not APP: fig.text(.025, .018, c['nguon'], fontsize=13, color='#8a8496')  # 29/11 anh Huy: kiểu app không ghi nguồn trên ảnh
    fig.text(.975, .02, 'chungkhoanhuynguyen.com', fontsize=17, fontweight='semibold', color='#8a8496', ha='right')
    fig.savefig(c['ra'], dpi=100, facecolor='white'); plt.close(fig)

if __name__ == '__main__':
    for c in json.load(open(sys.argv[1], encoding='utf-8')): ve(c); print('ok', c['ra'])
