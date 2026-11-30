
| 頁面 | 檔案 | 內容 |
|---|---|---|
| 首頁 | `index.html` | 課程地圖、章節入口、學習路徑 |
| 數學基礎 | `ch0-background.html` | 線性代數、矩陣、2×2 Hessian 正定檢查器 |
| 整數規劃 | `ch2-ip.html` | IP 建模、big-M、分支定界、big-M 計算器 |
| 分支定界 | `ch3-bnb.html` | 分支定界流程、界計算 |
| 一維線搜索 | `ch4-nlp-1d.html` | 窮舉／二分／斐波那契／黃金分割／牛頓法，附互動模擬器 |
| 多維下降法 | `ch5-nlp-nd.html` | 最陡下降、牛頓法、方向性加速 |
| 約束最優化 | `ch6-constrained.html` | 拉格朗日乘子、KKT 條件、附逐步求解器 |
| 公式速查表 | `formulas.html` | 25 條必背公式，支援即時搜尋 |
| 自測測驗 | `quiz.html` | 31 條選擇題，即時對錯同解析，計分 |
| 作業逐步解 | `hw-guide.html` | 五份作業完整手算解答 |
| 2526 逐題解 | `exam-final-2526.html` | 2526 終期試逐題拆解 |
| 考試日策略 | `exam-day.html` | 考試當日溫書流程 |
| 歷屆試卷 | `past-papers.html` | 歷屆試卷索引 |
| 術語表 | `glossary.html` | 中英術語對照 |
| PDF 資料庫 | `library.html` | 121 份講義／試卷 PDF，支援即時搜尋 |

---

## 互動工具

網站入面有五個互動工具，全部用原生 JavaScript（無框架、無外部依賴）寫成：

1. **一維線搜索模擬器**（`ch4-nlp-1d.html`）—— 畫出目標函數圖，揀方法之後逐步行，
   每一步都記低求值點同淘汰理由；支援「跑到最後」自動收斂。
2. **2×2 Hessian 正定檢查器**（`ch0-background.html`）—— 輸入矩陣三個元素，
   即時判斷正定／半正定／不定／負定。
3. **big-M 計算器**（`ch2-ip.html`）—— 輸入線性規劃問題，自動計出 big-M 常數
   同生成等價約束。
4. **拉格朗日／KKT 逐步求解器**（`ch6-constrained.html`）—— 輸入
   <code>f(x₁,x₂)</code> 同 <code>h(x₁,x₂)</code>，自動行牛頓法搵出所有候選點、
   計出每個點嘅 λ，再喺**臨界（切）方向**上做二階測試。
   預設就係 2526 終期試第 5 題嘅題目，鎖定 x₂ = 0 就可以重現官方答案。
5. **自測測驗**（`quiz.html`）—— 31 題選擇題，即時對錯、解釋同計分環。

另外仲有公式／PDF 即時搜尋、閱讀進度條、頁尾前後頁導航等細節。

---

## 點樣重新產生網站

網站係用 Python script 生成嘅，所有頁面都唔係手寫 HTML。

```bash
cd build
python3 build_all.py       # 產生全部 15 個頁面
```

`build_all.py` 會逐個執行 `p_*.py`，每個 script 負責一頁：

| Script | 產生 |
|---|---|
| `p_index.py` | `index.html` |
| `p_ch0.py` | `ch0-background.html` |
| `p_ch2.py` | `ch2-ip.html` |
| `p_ch3.py` | `ch3-bnb.html` |
| `p_ch4.py` | `ch4-nlp-1d.html` |
| `p_ch5.py` | `ch5-nlp-nd.html` |
| `p_ch6.py` | `ch6-constrained.html` |
| `p_formulas.py` | `formulas.html` |
| `p_quiz.py` | `quiz.html` |
| `p_hwguide.py` | `hw-guide.html` |
| `p_examday.py` | `exam-day.html` |
| `p_exam2526.py` | `exam-final-2526.html` |
| `p_past.py` | `past-papers.html` |
| `p_glossary.py` | `glossary.html` |
| `p_library.py` | `library.html` |

共用嘅版面邏輯（導航、頁首頁尾、公式卡、表格、步驟清單）喺 `build/common.py`。
`build/content/` 放住用獨立 HTML 檔案維護嘅頁面內容，避免 Python 字串轉義問題。

---

## 自我檢查工具

```bash
cd build
python3 build_all.py        # 產生全部頁面
python3 smoke_test.py       # 瀏覽器自動測試（58 項）
python3 validate_html.py    # HTML 結構 + 內部連結檢查
python3 kkt_compare.py      # KKT 求解器 vs Python 參考實作對照
python3 _console.py index.html quiz.html   # 收集 console 錯誤
```

- `smoke_test.py` 用 headless Chrome（CDP）實際操作每個互動工具，
  檢查佢哋係咪真係計得出正確結果。
- `kkt_reference.py` 係 KKT 求解器嘅 Python 參考實作，
  `kkt_compare.py` 會喺瀏覽器同 Python 之間逐項對照數值，
  確保 JavaScript 同數學答案一致。
- `validate_html.py` 檢查每個 HTML 嘅標籤嵌套同內部連結有冇斷。

---

## 資料來源

`assets/pdf/` 入面嘅 121 份 PDF 來自以下位置：

| 類別 | 說明 |
|---|---|
| 講義 | `ch01-3.pdf`、`ch02-3.pdf`、`ch03-3.pdf`、`ch04-3.pdf`、`ch05-4.pdf`、`ch05b-2.pdf` |
| 作業 | `hw1-2.pdf`、`hw2-3.pdf`、`hw3-3.pdf`、`hw4-3.pdf`、`hw5-2.pdf` |
| 試卷 | `2526final.pdf`（2526 終期試）、`2526final_sol.pdf`（官方答案） |

PDF 係原封不動抄入嘅，冇改過，確保同講義／答案完全一致。

---

## 部署

用 GitHub Actions 部署 GitHub Pages。每有 push 落 `main` 就會自動重新部署。

- Workflow：`.github/workflows/deploy.yml`
- 網址：<https://chanchingcarlos.github.io/or2/>

---

## 技術說明

- 純靜態網站，無框架、無建置工具、無外部依賴
- 樣式：`assets/css/main.css`（版面）+ `assets/css/tools.css`（互動元件）
- 互動邏輯：`assets/js/tools.js`（單一原生 JavaScript 檔案）
- 字體用系統 serif / sans / mono stack，無需載入外部字體
- 全部介面文字為繁體中文（`lang="zh-Hant-HK"`）

## 授權

個人溫習用途。講義與試卷 PDF 嘅版權屬於 CUHK 教師所有。
