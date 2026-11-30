---
title: RAG 與 LLM Wiki 的比較
type: analysis
summary: 兩者的差別在於知識是每次提問時才整理，還是事先整理並持續維護。
sources: [sources/karpathy-llm-wiki-2026]
updated: 2026-11-29
status: reviewed
---

# RAG 與 LLM Wiki 的比較

## 問題
Karpathy 提出的 LLM Wiki，和一般的 RAG 用法差在哪裡？

## 一句話摘要
兩者的差別在於知識是每次提問時才整理，還是事先整理並持續維護。

## 比較
| 面向 | RAG 式用法 | LLM Wiki |
|---|---|---|
| 知識何時整理 | 提問當下檢索片段 | 收錄資料時就整合進 wiki |
| 是否累積 | 沒有，每次重新發現 | 有，wiki 隨資料與提問增長 |
| 交叉引用與矛盾 | 每次提問時才可能被拼出來 | 事先建立、事先標記 |
| 維護工作 | 較少 | 由 LLM 負責（更新、補連結、保持一致） |
| 人的角色 | 提問、閱讀答案 | 挑選資料、提問、檢視 wiki 並思考意義 |

（以上依據：[[sources/karpathy-llm-wiki-2026]]，此表呈現的是作者的立場。）

## 我的理解
- 這個比較出自提出 LLM Wiki 的作者之口，立場偏向自己的做法。
- 兩者不是互斥：作者也提到 wiki 變大後可以再加搜尋工具。

## 爭議與待查證
- 沒有收錄兩種做法的實測比較。該 Gist 的留言區有人回報編譯後的 wiki 會遺漏細節、需回頭查原文，但這是未驗證的個別經驗，待查證。

## 來源
- [[sources/karpathy-llm-wiki-2026]]

## 相關頁面
- [[concepts/llm-wiki]]
- [[concepts/rag]]
