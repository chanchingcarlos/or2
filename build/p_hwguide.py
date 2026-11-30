import pathlib
import sys

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
from common import page

# 頁面內容用獨立 HTML 檔案維護，避免 Python 字串轉義問題
BODY_FILE = HERE / "content" / "hw-guide.body.html"
BODY = BODY_FILE.read_text(encoding="utf-8")

if __name__ == "__main__":
    out = HERE.parent / "hw-guide.html"
    out.write_text(
        page(
            slug="hw-guide.html",
            title="五份作業逐步解",
            crumb="<b>習題詳解</b> · 作業逐步解",
            body=BODY,
        ),
        encoding="utf-8",
    )
    print("wrote", out)
