# -*- coding: utf-8 -*-
"""Chạy một tệp .enc ở gốc kho: python _ts/chay.py mwh.enc (mở trong bộ nhớ, không ghi bản đọc được ra đĩa; cần biến K)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(D), D]
import bi_mat
exec(compile(bi_mat._mo(sys.argv[1]).decode(), "<ct>", "exec"), {"__name__": "__main__"})
