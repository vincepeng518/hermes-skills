---
name: exam-formula-cheatsheet
description: Use when 要把習題整理成「題型＋公式＋照抄步驟」考試速查。
---

# 題型×公式 考試速查

把一章習題變成「看到關鍵字 → 認出題型 → 套公式照抄步驟」的速查，給只有高中數學程度、英文不好的學生。輸出純文字數學，不用 LaTeX。

## 流程
1. **取題**：Google Doc 用 `https://docs.google.com/document/d/<ID>/export?format=txt`。匯出常把上標吃掉（cos²x 變 cos 2x），所以有原始題庫或手冊解答就優先用那份，並把可疑的題目標出來。
2. **一次 2～3 個小節**：題目太多時，便宜模型後面的題會亂算。
3. **產生**：`scripts/run.py` 把 `templates/prompt.md`、題目、參考解答（有的話）送到 OpenAI 相容端點（預設 gemini-3.8-flash）。
4. **硬檢查**：`$` 和反斜線都要是 0 個（腳本會自動印出來）。
5. **逐題驗算，中間步驟也要看**：模型常常最後答案對、中間步驟錯（4.2 #15 就是這樣），也會寫出看似合理的錯誤規則，例如「Wronskian = 0 就是相依」。驗算可以用 `templates/verify.md` 交給第二個模型，但最終由主 agent 自己抽驗，然後直接修正輸出檔。
6. **交付**：在聊天裡貼全文，並把修過的地方逐點列出。

## 執行
```
export LLM_BASE_URL=http://127.0.0.1:8045/v1 LLM_API_KEY=... LLM_MODEL=gemini-3.8-flash
python3 scripts/run.py problems.md [answers.md] -o out.md
python3 scripts/run.py --verify out.md -o check.md
```

## 常見錯誤
- 用 `$...$` 或 g(x)、P(x) 卻不解釋：學生會退件，說「完全看不懂」。
- 只核對最後答案：中間步驟錯了，照抄還是會被扣分。
- 手冊沒有解答的題目被模型硬編答案：要寫「積不出來，保留積分號」或「題目資料不完整」。
- 公開 repo 不放 API key 或個人資料，一律用環境變數。
