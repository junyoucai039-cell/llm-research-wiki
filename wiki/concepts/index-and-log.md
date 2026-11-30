---
title: 目錄與日誌（index.md and log.md）
type: concept
summary: index.md 是依分類列出所有頁面的目錄，log.md 是只新增不修改的時間紀錄。
sources: [sources/karpathy-llm-wiki-2026]
updated: 2026-11-29
status: reviewed
---

# 目錄與日誌（index.md and log.md）

## 一句話摘要
index.md 是依分類列出所有頁面的目錄，log.md 是只新增不修改的時間紀錄。

## index.md
- 以內容為導向：列出 wiki 中每一頁，附連結與一句話摘要，也可加上日期或來源數量等資訊，並依分類（實體、概念、來源等）整理。
- LLM 每次收錄都會更新它；回答問題時，先讀目錄找到相關頁面，再深入閱讀。
- 作者表示在中等規模（約 100 份資料、數百頁）時效果不錯，可以不必建置以向量嵌入為基礎的檢索系統。
（來源：[[sources/karpathy-llm-wiki-2026]]）

## log.md
- 依時間順序、只能新增的紀錄，內容包括收錄、提問與健檢。
- 作者建議每筆紀錄用固定前綴開頭，例如「## [日期] ingest | 標題」，這樣就能用簡單的指令列工具查詢最近幾筆。
（來源：同上）

## 我的理解
- 兩者分工不同：index 讓 AI「找得到」，log 讓人和 AI「知道發生過什麼」。本專案的 `wiki/log.md` 沿用這個前綴格式。

## 爭議與待查證
- 規模上限來自作者個人經驗，待查證（見 [[sources/karpathy-llm-wiki-2026]]）。

## 來源
- [[sources/karpathy-llm-wiki-2026]]

## 相關頁面
- [[concepts/wiki-operations]]
- [[concepts/three-layer-architecture]]
