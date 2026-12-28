# -*- coding: utf-8 -*-
"""Mở phần đã mã hoá trong lúc workflow chạy (28/12, anh Huy: không để người ngoài chép phương pháp).
Khoá nằm ở GitHub Secrets (MWH_KEY), truyền qua biến môi trường K. Không in nội dung ra log, không ghi bản đọc được vào kho.
- cong_thuc(ten): _ts/<ten>.enc -> mã nguồn (AES-256).
- so_lenh(tep):   tệp do kho riêng gửi sang, khoá bằng chứng chỉ _ts/khoa.crt -> dữ liệu. Khoá mở nằm trong _ts/khoa.enc.
Muốn sửa công thức: xem .github/workflows/ma_hoa_mwh.yml."""
import json, os, subprocess, tempfile
D = os.path.dirname(os.path.abspath(__file__))


def _mo(p):
    if not os.environ.get("K"): raise SystemExit("Thieu khoa K (secrets.MWH_KEY)")
    r = subprocess.run(["openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-iter", "200000", "-pass", "env:K", "-in", p], capture_output=True)
    if r.returncode: raise SystemExit("Khong mo duoc " + os.path.basename(p))
    return r.stdout


def cong_thuc(ten):
    return compile(_mo(os.path.join(D, ten + ".enc")).decode(), "<%s>" % ten, "exec")


def so_lenh(tep):
    fd, k = tempfile.mkstemp()  # mkstemp: chỉ chủ tiến trình đọc được
    try:
        os.write(fd, _mo(os.path.join(D, "khoa.enc"))); os.close(fd)
        r = subprocess.run(["openssl", "cms", "-decrypt", "-binary", "-inform", "DER", "-in", tep, "-inkey", k], capture_output=True)
    finally:
        os.remove(k)
    if r.returncode: raise SystemExit("Khong mo duoc " + os.path.basename(tep))
    return json.loads(r.stdout)
