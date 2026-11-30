---
title: Obsidian
type: entity
summary: Karpathy 文件中用來瀏覽 wiki 的 markdown 筆記工具，並提到數個相關功能與外掛。
sources: [sources/karpathy-llm-wiki-2026]
updated: 2026-11-29
status: reviewed
---

# Obsidian

## 一句話摘要
Karpathy 文件中用來瀏覽 wiki 的 markdown 筆記工具，並提到數個相關功能與外掛。

## 基本資料
- 種類：工具
- 在來源中的角色：作者即時瀏覽 LLM 所維護 wiki 的介面。

## 重點
文件中提到的相關功能或工具如下。（來源：[[sources/karpathy-llm-wiki-2026]]）
- Web Clipper：把網頁文章轉成 markdown，方便加入 raw。
- 附件資料夾設定：把圖片下載到固定資料夾，讓 LLM 能直接查看圖片，而不依賴可能失效的網址。
- 圖譜檢視（graph view）：觀察頁面之間的連結、樞紐頁與孤兒頁。
- Marp：以 markdown 製作簡報。
- Dataview：依 frontmatter 欄位產生動態表格與清單。
- 作者也提到可選用本機的 markdown 搜尋工具（例如 qmd），在 wiki 變大、index 不夠用時使用。

## 我的理解
- 這些都是選用的。本專案目前只用 markdown 與 git，網站則由 `tools/build_site.py` 轉出。

## 爭議與待查證
- 各工具的現況與功能以官方說明為準，本頁未查證。

## 來源
- [[sources/karpathy-llm-wiki-2026]]

## 相關頁面
- [[concepts/llm-wiki]]
