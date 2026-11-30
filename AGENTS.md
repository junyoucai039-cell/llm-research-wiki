# AGENTS.md — LLM 研究小百科

> 給 AI 看的專案規則。每次開新對話，請依序讀：本檔 → `NOTES.md` → `wiki/index.md`，再開始工作。
> 若工具讀的是 `CLAUDE.md`，內容與本檔相同。

## 1. 這個專案是什麼
- 主題：大型語言模型（LLM）相關研究的個人知識庫，採用 Andrej Karpathy 提出的「LLM Wiki」做法：AI 持續整理並維護一套互相連結的 wiki，而不是每次提問才臨時翻找文件。
- 讀者：對 LLM 有興趣的大學生，具備基本 Python 與統計概念，但不一定讀過論文。
- 成果有兩份：`wiki/`（markdown 知識庫）與 `docs/`（由 wiki 轉出的靜態網站，發佈在 GitHub Pages）。
- 目標：之後只要把新資料丟進 `raw/`，AI 依本檔規則就能新增 wiki 頁、更新網站，且風格一致。

## 2. 三層架構（務必遵守）
| 層 | 位置 | 誰負責 | AI 的權限 |
|---|---|---|---|
| 原始資料 | `raw/` | 我 | 只讀。不得修改、改名或刪除 |
| 知識頁 | `wiki/` | AI | 可建立、更新、補連結 |
| 規則手冊 | `AGENTS.md` | 我與 AI 共同維護 | 只能提出修改建議，我同意後才改 |

網站 `docs/` 的內容一律由 `wiki/` 轉出。不要直接在 `docs/` 寫 wiki 裡沒有的新內容。

## 3. 資料夾結構
```
AGENTS.md            本檔
NOTES.md             收工交接：做到哪、下次從哪開始
raw/
  papers/            論文（PDF 或轉成 md 的文字）
  articles/          文章、部落格、講義、影片逐字稿
  assets/            圖片與附件
wiki/
  index.md           目錄：每頁一行摘要，依分類排列
  log.md             工作日誌，只新增、不修改舊紀錄
  overview.md        整個主題的總覽與目前的整體觀點
  sources/           每份 raw 資料一頁摘要
  concepts/          概念頁（例如：注意力機制、RAG、微調）
  entities/          實體頁（模型、機構、人物、資料集）
  analyses/          比較與綜合分析（好的提問答案可存這裡）
templates/           各類頁面模板（新增頁面一律從這裡複製）
tools/
  build_site.py      把 reviewed 的 wiki 頁轉成 docs/ 網站
docs/
  index.html         網站首頁
  pages/             由 wiki 轉出的頁面
  assets/style.css   全站樣式
```

## 4. 命名規則
- 檔名一律用小寫英文與連字號，不用空白或中文：`attention-mechanism.md`。
- raw 檔名：`作者或來源-簡短標題-年份.副檔名`，例如 `vaswani-attention-is-all-you-need-2017.pdf`。
- `wiki/sources/` 的檔名與對應的 raw 檔名主體相同。
- wiki 內部連結用雙括號 `[[concepts/attention-mechanism]]`；轉成網頁時改為相對路徑的 `.html` 連結。
- 同一個概念只能有一頁。新增前先查 `wiki/index.md` 與既有頁面，能擴充就擴充，不要建立近似重複的頁。

## 5. wiki 頁面格式
每一頁開頭必須有 frontmatter，欄位如下：
```
---
title: 頁面標題（中文，括號附英文原名）
type: source | concept | entity | analysis
summary: 一句話摘要（會顯示在網站首頁與頁面頂端）
sources: [raw 檔名或 sources/ 頁名]
updated: YYYY-MM-DD
status: draft | reviewed
---
```
內文依 `templates/` 內對應模板的段落順序撰寫。共通要求：
- 以繁體中文撰寫，專有名詞第一次出現時附英文原名，例如「注意力機制（attention mechanism）」。
- 中文使用全形標點。
- 每一項主張、數字、日期、作者、模型名稱，都要在句尾或段尾標註來源頁，例如 `（來源：[[sources/vaswani-attention-is-all-you-need-2017]]）`。
- 「原文怎麼說」與「AI 或我的詮釋」要分開寫，詮釋放在「我的理解」段落。
- 各頁結尾有「相關頁面」，列出至少兩個互相連結的頁面（沒有時寫「尚無」）。

## 6. 三種操作

### 收錄（ingest）：處理一份新資料
1. 我把資料放進 `raw/`，並告訴你檔名。
2. 先給我「計畫」：預計新增哪些頁、更新哪些既有頁。我說「照做」才動手。
3. 讀完資料，先和我說 3–5 個重點。
4. 在 `wiki/sources/` 建立該資料的摘要頁。
5. 新增或更新相關的 `concepts/`、`entities/` 頁；既有頁面要改寫摘要，不要只在最後追加。
6. 新資料與舊頁面矛盾時，兩邊都保留並寫在該頁的「爭議與待查證」。
7. 更新 `wiki/index.md` 與 `wiki/overview.md`（若整體觀點有變）。
8. 在 `wiki/log.md` 最後新增一行：`## [YYYY-MM-DD] ingest | 資料標題`，下方列出動到的檔案。
9. 一份資料通常會動到多個頁面，完成後列出所有被修改的檔案。

### 提問（query）
- 先讀 `wiki/index.md` 找出相關頁，再讀那些頁面後回答，回答要標註引用的頁面。
- 若答案有長期價值（比較、整理、新發現），問我是否存成 `wiki/analyses/` 的新頁。
- 在 `wiki/log.md` 記一行 `## [YYYY-MM-DD] query | 問題摘要`。

### 健檢（lint）
- 檢查：頁面之間的矛盾、過時的說法、沒有任何連入連結的孤兒頁、被提到卻沒有自己頁面的重要概念、缺少來源標註的句子。
- 只列出問題清單與建議，不要直接修改。我確認後再改。
- 在 `wiki/log.md` 記一行 `## [YYYY-MM-DD] lint | 發現幾項問題`。

## 7. 新增網站頁面的流程（wiki → docs）
1. 確認該頁在 `wiki/` 的 `status` 是 `reviewed`；`draft` 不會被轉出，也不要手動轉出。
2. 確認 frontmatter 有 `title`、`summary`、`updated`，且正文有「# 標題」與「## 一句話摘要」（轉換時會抽出放在頁面頂端）。
3. 執行 `python tools/build_site.py`（需先 `pip install markdown`）。它會把雙括號連結轉成相對路徑連結，重建 `docs/pages/` 與 `docs/index.html`。
4. 不要手動修改 `docs/pages/` 與 `docs/index.html`；要改內容就改 `wiki/`，要改版面就改 `templates/site-page.html`（需經我同意）。
5. 在本機開啟 `docs/index.html`，確認首頁列表、頁面連結與版面都正常。

## 8. 網頁風格（不要擅自改動）
- 整體：簡潔、白底深色字、留白多，重點用淡色底的卡片。支援深色模式。
- 色票、字體、間距只在 `docs/assets/style.css` 定義，新頁面只能引用，不得另外寫行內樣式。
- 每頁固定區塊順序：標題 → 一句話摘要 → 正文 → 我的理解 → 爭議與待查證 → 來源 → 相關頁面 → 最後更新日期（由模板與 wiki 頁的固定段落共同決定）。
- 每頁頂端有回首頁連結，底部有「相關頁面」（來自 wiki 頁的同名段落）。
- 手機優先，單欄排版也要好讀。

## 9. 不能做的事
- 不得修改、改名、刪除 `raw/` 內任何檔案。
- 不得憑空編造論文標題、作者、年份、數字、引文或連結；查不到或不確定一律寫「待查證」。
- 不得把自己的推測寫成論文的結論；詮釋必須放在「我的理解」。
- 不得整段照抄原文；以自己的話改寫，必要時只引用很短的句子並標註出處。
- 不得修改 `docs/assets/style.css` 的色票與字體，除非我明確要求。
- 刪除檔案、覆蓋檔案、`git push --force` 之前一定要先問我。
- 一次只處理一份新資料，不要在沒有指示時批次大改既有頁面。

## 10. 收工時要做的事
- 列出這次新增與修改的檔案。
- 更新 `NOTES.md`：做到哪、有哪些待辦、下次從哪開始。
- 如果我這次糾正了你的做法，問我是否要把它寫進本檔。

## 11. 本檔的維護
- 規則會隨使用慢慢變厚。每次我糾正你，整理成一句具體的規則，經我同意後加進對應的章節。
- 修改本檔後，在 `wiki/log.md` 記一行 `## [YYYY-MM-DD] schema | 修改了哪一節`。
