# NOTES.md — 收工交接

## 目前狀態
- 已收錄 1 份資料：Karpathy LLM Wiki（`raw/articles/karpathy-llm-wiki-2026.md` 為來源紀錄，非全文）。
- wiki 有 9 頁（1 來源、5 概念、2 實體、1 分析），皆 `reviewed`；`wiki/overview.md` 為 `draft`。
- 網站已用 `python tools/build_site.py` 轉出。

## 下次從哪開始
1. 收錄 LLM 本身的研究資料（例如 Transformer 論文），一次一份，依 AGENTS.md 第 6 節。
2. 收錄後執行 `python tools/build_site.py`，並更新 `wiki/overview.md`。
3. 執行一次健檢（lint），確認沒有孤兒頁。

## 待辦
- [ ] 確認專案正式名稱
- [ ] 設定 GitHub Pages（Settings → Pages → `main` 分支的 `/docs`）
- [ ] 請人類快速讀過各頁，必要時把 `status` 改回 `draft`
