# Issue Sherpa

![Issue Sherpa 前後對照示範](assets/issue-sherpa-before-after.svg)

## Before / After 範例

請看[合成的 30 秒分流範例](examples/before-after.md)。這是可重現的示範，不代表真實使用者或採用數據。

## v0.1.0 首次發布

首個公開版本包含 repository Skill、離線評分工具、中英文文件、測試，以及 Before/After 示範。詳見[發布說明](RELEASE_NOTES_v0.1.0.md)。

未來只有在維護者同意且有可驗證連結時，才會加入真實使用案例；目前提供[案例模板](examples/maintainer-case-template.md)。

**把模糊的 GitHub Issue 變成清楚的下一步——不用 SaaS 帳號，也不用 API key。**

[English](README.md)

Issue Sherpa 是給開源維護者使用的小型 Codex Skill 加上離線 CLI。貼上 Issue 或使用者回饋後，它會產出有憑據的分流摘要：缺少哪些資訊、可考慮的標籤與優先級、一個明確的下一步，以及能直接貼回 GitHub 的禮貌回覆。

> 完整度分數不是嚴重程度分數。工具只協助提出更好的問題，判斷仍由維護者作出。

## 解決什麼問題？

維護者常把時間花在理解問題之前：沒有重現步驟、沒有版本、也沒說預期行為。Issue template 只能幫到願意填表的回報者；Issue Sherpa 則協助處理那些最常見、資訊不完整的真實回報。

## 內容

- 聚焦的 `issue-sherpa` Codex Skill，固定輸出可複查的分流格式。
- 純本機、零相依的 Python CLI，用來檢查 Issue 完整度。
- 安全設計：可能涉及資安的回報會建議走私密通報管道，不會要求在公開區補充敏感細節。
- 沒有遙測、沒有網路請求、沒有 GitHub token。

## 安裝成 repository Skill

將 `skills/issue-sherpa` 複製到你專案的 `.agents/skills/issue-sherpa`：

```text
your-repo/
└── .agents/skills/
    └── issue-sherpa/
        ├── SKILL.md
        ├── agents/openai.yaml
        └── scripts/score_issue.py
```

接著在 Codex 輸入：

```text
Use $issue-sherpa to triage this issue and draft a reply:
[貼上 issue]
```

Codex 的 Skill 以含有 `SKILL.md` 的資料夾為單位；repository 範圍的 Skill 放在 `.agents/skills`。詳見[官方 Skill 文件](https://learn.chatgpt.com/docs/build-skills)。

## 不用 Codex 也能用 CLI

需要 Python 3.9+，完全離線執行。

```bash
python skills/issue-sherpa/scripts/score_issue.py examples/incomplete-bug.md
python skills/issue-sherpa/scripts/score_issue.py examples/incomplete-bug.md --json
cat issue.md | python skills/issue-sherpa/scripts/score_issue.py
```

## 開發

```bash
python -m unittest discover -s tests -v
python skills/issue-sherpa/scripts/score_issue.py examples/complete-bug.md
```

## 初期 Roadmap

- [ ] 收錄由維護者貢獻的各語言回覆模板。
- [ ] 加入需維護者明確同意才會留言的 GitHub Action。
- [ ] 蒐集匿名、取得同意的 before／after 分流案例。

## 貢獻

歡迎回報問題與改善建議。請勿在公開 Issue 或測試資料中放入帳密、私有網址、個資、客戶資料或尚未修補的漏洞細節。送 PR 前請先閱讀 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 授權

[MIT](LICENSE)
