---
title: LLM Wiki
type: concept
summary: 由 LLM 持續建立並維護、互相連結的個人知識庫模式，知識累積在 wiki 裡，而不是每次提問才重新整理。
sources: [sources/karpathy-llm-wiki-2026]
updated: 2026-11-29
status: reviewed
---

# LLM Wiki

## 一句話摘要
由 LLM 持續建立並維護、互相連結的個人知識庫模式，知識累積在 wiki 裡，而不是每次提問才重新整理。

## 它是什麼
- 在使用者與原始資料之間，放一層由 LLM 撰寫與維護的 markdown wiki，內容包含摘要、概念頁、實體頁、比較與總覽。（來源：[[sources/karpathy-llm-wiki-2026]]）
- 新資料進來時，LLM 會閱讀、擷取重點，並整合進既有頁面：更新相關頁、修改主題摘要、標出與舊說法矛盾的地方。（來源：同上）
- 作者把它比喻成：Obsidian 是 IDE，LLM 是程式設計師，wiki 是程式碼庫。（來源：同上）

## 分工
- 人：挑選資料、探索方向、提出好問題、思考結果的意義。
- LLM：摘要、交叉引用、歸檔與維護一致性等整理工作。（來源：同上）

## 適用情境
作者列舉的情境包括：個人目標與自我整理、長期的主題研究、讀書時逐章建立人物與主題頁、團隊內部知識庫，以及競品分析、旅行規劃、課程筆記等。（來源：同上）

## 淵源
作者指出這個想法和 Vannevar Bush 在 1945 年提出的 Memex 概念精神相近：一個私人、經過策展、文件之間的連結和文件本身同樣重要的知識庫；Bush 沒能解決的「誰來維護」，在這裡由 LLM 負責。（來源：同上）

## 我的理解
- 關鍵詞是「累積」：知識整理一次、之後持續更新，而不是每次提問都重新推導。
- 本專案是把這個模式套用在「LLM 研究」主題上，並多了一層網站輸出。

## 爭議與待查證
- 這種做法的實際效益（成本、遺漏細節的程度）尚未有可靠的比較資料，待查證。

## 來源
- [[sources/karpathy-llm-wiki-2026]]

## 相關頁面
- [[concepts/rag]]
- [[concepts/three-layer-architecture]]
- [[concepts/wiki-operations]]
- [[analyses/rag-vs-llm-wiki]]
