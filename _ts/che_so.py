# -*- coding: utf-8 -*-
"""Sổ lệnh trên bao-cao-2026.html: 3 lệnh đầu là số thật, các dòng sau là ô trống. Bản đầy đủ giữ ở kho riêng.
`python3 _ts/che_so.py kiem` báo lỗi nếu quá 3 dòng thật."""
import base64, os, re, sys
KE = 'hn-bc-208'
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'bao-cao-2026.html')
CON = 3


def xr(b): return bytes(b[i] ^ ord(KE[i % len(KE)]) ^ ((i * 7) & 255) for i in range(len(b)))


def che(body):
    k = [0]
    def hang(m):
        k[0] += 1
        if k[0] <= CON: return m.group(0)
        mo = re.match(r'<tr[^>]*>', m.group(0)).group(0)
        o = re.findall(r'<td\b[^>]*>', m.group(0))
        o = [re.sub(r' (pos|neg)\b', '', x) for x in o]
        return mo + ''.join(x + '••••</td>' for x in o) + '</tr>'
    return re.sub(r'<tr\b.*?</tr>', hang, body, flags=re.S)


def so_dong_that(t):
    out = []
    for e in re.findall(r'data-e="([^"]+)"', t):
        b = xr(base64.b64decode(e)).decode()
        out.append(sum(1 for r in re.findall(r'<tr\b.*?</tr>', b, re.S) if re.search(r'\d', re.sub(r'<[^>]+>', '', r))))
    return out


if __name__ == '__main__':
    t = open(P, encoding='utf-8').read()
    if sys.argv[1:] == ['kiem']:
        n = so_dong_that(t); print('dong that:', n); sys.exit(any(x > CON for x in n))
    t = re.sub(r'(data-e=")([^"]+)(")', lambda m: m.group(1) + base64.b64encode(xr(che(xr(base64.b64decode(m.group(2))).decode()).encode())).decode() + m.group(3), t)
    open(P, 'w', encoding='utf-8').write(t); print('dong that con:', so_dong_that(t))
