# hermes-skills

Hermes Agent / Claude 相容格式的公開 skills。

| Skill | 用途 |
|---|---|
| [exam-formula-cheatsheet](skills/exam-formula-cheatsheet) | 把一章習題整理成「題型＋公式＋照抄步驟」的考試速查，純文字數學，不用 LaTeX |
| [knowledge-storyteller](skills/knowledge-storyteller) | 故事化記憶、互動問答、間隔複習與考前衝刺 |

## 安裝（Hermes）
```
git clone https://github.com/vincepeng518/hermes-skills
cp -r hermes-skills/skills/exam-formula-cheatsheet ~/.hermes/skills/productivity/
cp -r hermes-skills/skills/knowledge-storyteller ~/.hermes/skills/productivity/
```

## 不用 agent 的用法
把 `skills/exam-formula-cheatsheet/templates/prompt.md` 整份貼給任何 AI，最後貼上題目即可。

知識說書人可在 Gemini 網頁版的技能頁直接上傳 [SKILL.md](skills/knowledge-storyteller/SKILL.md)，或將 YAML frontmatter 下方正文貼入一般 AI 對話。詳見 [Gemini 官方技能說明](https://support.google.com/gemini/answer/17094296)。

## 腳本
```
export LLM_BASE_URL=https://your-openai-compatible-endpoint/v1 LLM_API_KEY=... LLM_MODEL=gemini-3.8-flash
python3 skills/exam-formula-cheatsheet/scripts/run.py problems.md [answers.md] -o out.md
python3 skills/exam-formula-cheatsheet/scripts/run.py --verify out.md -o check.md
```
