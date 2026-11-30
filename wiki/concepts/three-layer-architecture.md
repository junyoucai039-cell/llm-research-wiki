---
title: 三層架構（Three-Layer Architecture）
type: concept
summary: LLM Wiki 分成原始資料、wiki 與規則文件三層，各層的讀寫權限不同。
sources: [sources/karpathy-llm-wiki-2026]
updated: 2026-11-29
status: reviewed
---

# 三層架構（Three-Layer Architecture）

## 一句話摘要
LLM Wiki 分成原始資料、wiki 與規則文件三層，各層的讀寫權限不同。

## 三層說明
| 層 | 內容 | 誰負責 |
|---|---|---|
| 原始資料（raw sources） | 文章、論文、圖片、資料檔；不可修改，是事實的來源 | 使用者挑選，LLM 只讀 |
| wiki | LLM 產生的 markdown 檔：摘要、實體頁、概念頁、比較、總覽 | LLM 全權維護，使用者閱讀 |
| 規則文件（schema） | 說明 wiki 的結構、慣例與各種操作流程，例如 `CLAUDE.md` 或 `AGENTS.md` | 使用者與 LLM 共同演進 |

（來源：[[sources/karpathy-llm-wiki-2026]]）

作者強調規則文件是關鍵設定檔，它讓 LLM 成為有紀律的 wiki 維護者，而不是一般的聊天機器人。（來源：同上）

## 我的理解
- 本專案的對應：`raw/`、`wiki/`、`AGENTS.md`。
- 「raw 不可改」這條規則很重要，因為它讓 wiki 裡的每個說法都能回頭核對。

## 爭議與待查證
- 尚無。

## 來源
- [[sources/karpathy-llm-wiki-2026]]

## 相關頁面
- [[concepts/llm-wiki]]
- [[concepts/wiki-operations]]
