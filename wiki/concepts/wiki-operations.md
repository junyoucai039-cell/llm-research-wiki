---
title: 收錄、提問與健檢（Ingest, Query, Lint）
type: concept
summary: LLM Wiki 的三種日常操作：把新資料整合進 wiki、對 wiki 提問並把好答案存回，以及定期檢查品質。
sources: [sources/karpathy-llm-wiki-2026]
updated: 2026-11-29
status: reviewed
---

# 收錄、提問與健檢（Ingest, Query, Lint）

## 一句話摘要
LLM Wiki 的三種日常操作：把新資料整合進 wiki、對 wiki 提問並把好答案存回，以及定期檢查品質。

## 收錄（ingest）
- 把新資料放進 raw，請 LLM 處理。範例流程：閱讀資料、和使用者討論重點、寫摘要頁、更新索引、更新相關的實體與概念頁，最後在日誌新增一筆紀錄。
- 一份資料可能影響 10 到 15 個頁面。作者個人偏好一次收錄一份、全程參與；也可以批次收錄、減少監督。流程由使用者自行決定，並寫進規則文件。
（來源：[[sources/karpathy-llm-wiki-2026]]）

## 提問（query）
- 對 wiki 提問，LLM 搜尋並閱讀相關頁面，綜合出附引用的答案。答案可以是頁面、比較表、簡報、圖表等形式。
- 好的答案可以存回 wiki 成為新頁，讓探索的成果也累積起來。
（來源：同上）

## 健檢（lint）
- 定期請 LLM 檢查：頁面之間的矛盾、被新資料取代的過時說法、沒有任何連入連結的孤兒頁、被提到卻沒有自己頁面的重要概念、缺少的交叉引用，以及可以用網路搜尋補上的資料缺口。
- LLM 也適合建議下一步可以調查的問題與找哪些來源。
（來源：同上）

## 我的理解
- 本專案在 `AGENTS.md` 第 6 節把這三種操作寫成步驟，並加上「先給計畫、同意才動手」與「健檢只列清單不直接改」兩條自己的規則，這兩條不是原文的內容。

## 爭議與待查證
- 尚無。

## 來源
- [[sources/karpathy-llm-wiki-2026]]

## 相關頁面
- [[concepts/index-and-log]]
- [[concepts/three-layer-architecture]]
