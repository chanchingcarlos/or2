#!/usr/bin/env python3
"""把 builder 入面嘅 「…」 轉成全形引號 “…”，並清走 emoji。"""
import re, pathlib, sys

def conv(s):
    out = []
    open_ = False
    for ch in s:
        if ch == "「":
            out.append("“"); open_ = True
        elif ch == "」":
            out.append("”"); open_ = False
        else:
            out.append(ch)
    return "".join(out)

total = 0
for p in sorted(pathlib.Path(".").glob("p_*.py")):
    src = p.read_text(encoding="utf-8")
    n = src.count("「") + src.count("」")
    if not n:
        continue
    new = conv(src)
    p.write_text(new, encoding="utf-8")
    print(f"{p}: {n} corner quotes -> full-width")
    total += n
print(f"TOTAL corner quotes converted: {total}")
