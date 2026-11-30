#!/usr/bin/env python3
"""Debug the JS KKT solver internals in the browser."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import smoke_test as S


def main():
    proc = S.start_chrome()
    if not S.wait_port():
        print("no chrome"); return
    try:
        ws, _ = S.open_tab("about:blank")
        S.goto(ws, f"file://{S.SITE}/ch6-constrained.html")
        expr = r"""
        (() => {
          const root = document.querySelector('.kk');
          root.querySelector('.kk__f').value = '(x1^2 + e^x2)/(x2 + 1)';
          root.querySelector('.kk__h').value = '-x1^2 + x2 + 1';
          root.querySelector('.kk__x2').value = '0';
          root.querySelector('.kk__go').click();
          const out = root.querySelector('.kk__out');
          return {
            html: out.innerHTML.slice(0, 1400),
            text: out.textContent.replace(/\s+/g,' ').slice(0, 600),
          };
        })()
        """
        r = S.evaluate(ws, expr)
        print("TEXT:", r.get("text"))
        print()
        print("HTML:", r.get("html"))
    finally:
        proc.terminate()


main()
