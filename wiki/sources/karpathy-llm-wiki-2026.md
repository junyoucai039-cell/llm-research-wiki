---
title: Karpathy 的 LLM Wiki 想法文件（Karpathy's LLM Wiki）
type: source
summary: Karpathy 提出讓 LLM 持續建立並維護一套互相連結的 wiki，取代每次提問才臨時檢索文件的做法。
sources: [raw/articles/karpathy-llm-wiki-2026.md]
updated: 2026-11-29
status: reviewed
---

# Karpathy 的 LLM Wiki 想法文件（Karpathy's LLM Wiki）

## 一句話摘要
Karpathy 提出讓 LLM 持續建立並維護一套互相連結的 wiki，取代每次提問才臨時檢索文件的做法。

## 基本資料
- 作者：Andrej Karpathy（見 [[entities/andrej-karpathy]]）
- 發表：2026-04-04，GitHub Gist
- 類型：想法文件，設計成可以直接貼給自己的 LLM Agent（例如 Codex、Claude Code）
- raw 檔案：`raw/articles/karpathy-llm-wiki-2026.md`

## 主要內容
1. 作者認為常見的 RAG 式用法，LLM 每次提問都得從頭拼湊知識，沒有累積。這是他提出新做法的出發點。（見 [[concepts/rag]]）
2. 新做法是讓 LLM 在你和原始資料之間，逐步建立並維護一套互相連結的 markdown wiki；新資料進來時，LLM 會把內容整合進既有頁面，而不只是建立索引。（見 [[concepts/llm-wiki]]）
3. 系統分成三層：原始資料、wiki、規則文件（schema）。（見 [[concepts/three-layer-architecture]]）
4. 日常操作有三種：收錄、提問、健檢。（見 [[concepts/wiki-operations]]）
5. 兩個特殊檔案幫助導覽：內容導向的 `index.md` 與依時間記錄的 `log.md`。（見 [[concepts/index-and-log]]）
6. 作者提到可搭配的工具，例如 Obsidian 的剪輯、圖譜與外掛，以及本機的 markdown 搜尋工具。（見 [[entities/obsidian]]）
7. 作者認為維護知識庫最累的是整理與更新的瑣事，而這正是 LLM 不會厭倦的工作；人只需負責挑選資料、提問與思考。
8. 文件刻意寫得很抽象，目錄結構與格式要由使用者和自己的 LLM 一起決定。

## 我的理解
- 這份文件的重點不是某個工具，而是「把整理知識的成本壓低」。這也是本專案把規則寫進 `AGENTS.md` 的理由：規則寫得越清楚，AI 越能穩定維護 wiki。
- 本專案的設計（`raw/`、`wiki/`、`AGENTS.md`、`index.md`、`log.md`）直接取材自這份文件，並加上網站輸出的規則。

## 爭議與待查證
- 文件中的規模說法（index 在約 100 份資料、數百頁時仍堪用）出自作者個人經驗，不是實測數據，待查證。
- 該 Gist 的留言區有使用者分享不同看法，例如編譯後的 wiki 可能遺漏細節、需要回頭查原始資料，也有人分享自己的實作與測試。這些是個別使用者的經驗，尚未驗證，也未收錄為正式來源，待查證。

## 相關頁面
- [[concepts/llm-wiki]]
- [[analyses/rag-vs-llm-wiki]]
