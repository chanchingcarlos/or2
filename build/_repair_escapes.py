#!/usr/bin/env python3
"""Repair p_hw.py: 將「字符串外面」嘅 literal backslash-n 換成真換行。

背景：另一個 worker 用 heredoc 寫檔案時，將 triple-quoted block 入面嘅
換行寫成咗兩個字元（backslash + n），令 Python 語法錯誤。
"""
import pathlib
import sys

BS = chr(92)  # backslash

def scan_fix(s):
    out = []
    i = 0
    n = len(s)
    in_str = None   # None | '"' | "'" | '"""' | "'''"
    fixed = 0
    while i < n:
        c = s[i]
        # detect triple quotes
        if in_str is None:
            if s.startswith('"""', i):
                in_str = '"""'; out.append('"""'); i += 3; continue
            if s.startswith("'''", i):
                in_str = "'''"; out.append("'''"); i += 3; continue
            if c == '"':
                in_str = '"'; out.append(c); i += 1; continue
            if c == "'":
                in_str = "'"; out.append(c); i += 1; continue
            # outside string: convert literal \n to real newline
            if c == BS and i + 1 < n and s[i+1] == 'n':
                out.append('\n'); i += 2; fixed += 1; continue
            out.append(c); i += 1; continue
        else:
            out.append(c); i += 1
            if in_str == '"':
                if c == BS:
                    if i < n:
                        out.append(s[i]); i += 1
                    continue
                if c == '"':
                    in_str = None
            elif in_str == "'":
                if c == BS:
                    if i < n:
                        out.append(s[i]); i += 1
                    continue
                if c == "'":
                    in_str = None
            else:  # triple
                if s.startswith(in_str, i):
                    out.append(s[i+1]); out.append(s[i+2]); i += 3
                    in_str = None
                    continue
    return ''.join(out), fixed


def main():
    p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "p_hw.py")
    s = p.read_text(encoding="utf-8")
    s2, fixed = scan_fix(s)
    if fixed:
        p.write_text(s2, encoding="utf-8")
    print(f"converted {fixed} literal backslash-n outside string literals")


if __name__ == "__main__":
    main()
