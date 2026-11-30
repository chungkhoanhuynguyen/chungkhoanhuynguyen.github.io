# NV1 1/12/2026 – Thêm cảnh 3D vào video dài đã dựng (QL1 30/11: 3D ≥25% thời lượng).
# Cách làm: đổi các cảnh "câu kể nối tiếp" (nửa sau của cặp cảnh đã tách, lời nhân vật/lời dẫn) thành cảnh 3D,
# GIỮ NGUYÊN lời đọc (say), 'ch', 'short'; cap mới khớp đúng lời cảnh đó. Ghi lại video_dai.py + them3d.json trong lô.
# Dùng: python3 them_3d.py <lô> <KEY> <plan.json> [canh.json để tính %]
import sys, json, os
lo, key, plan = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3], encoding='utf-8'))
CC = [[255, 255, 255], [255, 196, 0]]
CAM = {
 'pk': {'from': [[1.0, 1.3, 2.6], [1.0, 0.9, -1.8], 38], 'to': [[1.0, 1.25, 2.0], [1.0, 0.9, -1.8], 33]},
 'vp': {'from': [[0.9, 1.5, 4.4], [0.3, 1.3, -1.0], 44], 'to': [[0.6, 1.45, 3.4], [0.2, 1.35, -1.2], 39]},
 'cf': {'from': [[-27.4, 1.5, 2.3], [-27.7, 0.8, 5.2], 42], 'to': [[-27.6, 1.42, 3.0], [-27.7, 0.8, 5.2], 38]}}
SET = {'pk': 'phongkhach', 'vp': 'vanphong', 'cf': 'cafevh'}
POS = {'pk': ([0.35, 0, -1.85], [1.65, 0, -1.85]), 'vp': ([-0.7, 0, 0.5], [0.9, 0, 0.7]), 'cf': ([-28.25, 0.15, 5.2], [-27.15, 0.15, 5.2])}
def canh(t, a, b, label, cap, nguoc=False):
    """a, b: (nhân vật, act, expr) hoặc None. pk/cf: ngồi; vp: đứng, a = Huy bên trái."""
    cam = CAM[t] if not nguoc else {'from': CAM[t]['to'], 'to': CAM[t]['from']}
    cast = []
    for p, x in zip(POS[t], (a, b)):
        if not x: continue
        c = {'a': x[0], 'p': p, 'act': x[1], 'expr': x[2]}
        if t in ('pk', 'cf'): c['ngoi'] = True
        else: c['side'] = -1
        cast.append(c)
    return {'k': '3d', 'set': SET[t], 'light': 'day', 'cam': cam, 'label': label, 'cast': cast, 'cap': tuple(cap), 'cols': CC}
f = os.path.join(lo, 'video_dai.py'); src = open(f, encoding='utf-8').read()
ns = {}; exec(src, ns); S = ns['S'][key]; META = ns['META']
for i, p in sorted(plan.items(), key=lambda x: int(x[0])):
    i = int(i); old = S[i]; nc = canh(p['t'], p.get('a'), p.get('b'), p['label'], p['cap'], p.get('nguoc', False))
    for k in ('say', 'ch', 'short'):
        if k in old: nc[k] = old[k]
    S[i] = nc
n3 = sum(1 for c in S if c['k'] == '3d')
hdr = src.split('\nS = {}')[0].split('\n')
hdr[0] = hdr[0].split('. ')[0].rstrip('.') + '. %d cảnh 3D (NV1 1/12 thêm 3D theo QL1: >=25%% thời lượng).' % n3
out = '\n'.join(hdr) + '\nS = {}\n' + 'S[%r] = %r\n' % (key, S) + 'META = %r\n' % META
open(f, 'w', encoding='utf-8').write(out)
json.dump(plan, open(os.path.join(lo, 'them3d.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if len(sys.argv) > 4:
    c = json.load(open(sys.argv[4])); T = c[-1]['e']
    d3 = sum(c[i]['e'] - c[i]['a'] for i, s in enumerate(S) if s['k'] == '3d')
    dp = sum(c[i]['e'] - c[i]['a'] for i, s in enumerate(S) if s['k'] in ('call', 'chat', 'noti', 'giay'))
    print(key, 'cảnh 3D', n3, 'ước %.0fs/%.0fs = %.1f%%' % (d3, T, 100 * d3 / T), '| điện thoại/giấy %.0f%%' % (100 * dp / T))
