---
title: 檢索增強生成（RAG, Retrieval-Augmented Generation）
type: concept
summary: 上傳文件後，LLM 在提問時檢索相關片段並生成答案的常見用法；本頁只整理 Karpathy 文件中對它的描述。
sources: [sources/karpathy-llm-wiki-2026]
updated: 2026-11-29
status: reviewed
---

# 檢索增強生成（RAG, Retrieval-Augmented Generation）

## 一句話摘要
上傳文件後，LLM 在提問時檢索相關片段並生成答案的常見用法；本頁只整理 Karpathy 文件中對它的描述。

## 它是什麼
- 使用者上傳一批文件，LLM 在提問當下檢索相關片段，再據此生成答案。（來源：[[sources/karpathy-llm-wiki-2026]]）
- 作者認為這種用法有效，但 LLM 每次都得從頭重新發現知識，沒有累積；遇到需要綜合多份文件的細緻問題，每次都要重新拼湊片段。（來源：同上）
- 作者舉例的產品類型包括 NotebookLM 與 ChatGPT 的檔案上傳。（來源：同上）

## 我的理解
- 此頁是「LLM Wiki 與 RAG 的對照」所需的最小說明，並不是 RAG 的完整定義。技術細節（向量資料庫、切塊方式、重排序等）尚未收錄。

## 爭議與待查證
- 本頁沒有納入 RAG 的原始論文與其他技術資料，待之後收錄相關來源再擴充。

## 來源
- [[sources/karpathy-llm-wiki-2026]]

## 相關頁面
- [[concepts/llm-wiki]]
- [[analyses/rag-vs-llm-wiki]]
