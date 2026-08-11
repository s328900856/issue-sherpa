---
name: issue-sherpa
description: Triage a GitHub issue, bug report, feature request, or pasted user feedback into an actionable maintainer brief. Use when a maintainer needs to identify missing reproduction details, choose labels and priority, write a respectful follow-up reply, or turn vague feedback into a scoped next action. Do not use to implement a fix or make repository changes without an explicit request.
---

# Issue Sherpa

Turn one report into a small, reviewable triage artifact. Preserve facts; mark every assumption as an assumption.

## Workflow

1. Read the title, body, comments, and any linked context provided by the user. Do not open external links unless asked.
2. Run `python scripts/score_issue.py <issue-file>` when a local Markdown or text file is available. For pasted text, either save it in the task workspace first or assess the same fields manually.
3. Classify the report as one primary type: `bug`, `feature`, `question`, `documentation`, or `security`. Do not label a possible security report as public; recommend moving it to the project's private reporting channel.
4. State only evidence-backed facts, then list missing information as short, answerable questions. Ask for the minimum set needed to make the next decision.
5. Produce the following sections, in this order:
   - `Triage`: type, confidence, suggested priority, and suggested labels.
   - `What we know`: 2–5 factual bullets.
   - `What is missing`: only decision-relevant questions; omit fields already present.
   - `Next action`: one concrete owner/action pair, such as reproduce locally, clarify scope, or close as duplicate.
   - `Reply to post`: a warm, concise Markdown response suitable for GitHub. Never promise a timeline or a fix.

## Priority heuristic

- `P0`: credible security exposure, data loss, or widespread service breakage. Escalate; do not solicit sensitive details publicly.
- `P1`: reproducible core workflow breakage with a usable workaround absent.
- `P2`: bounded defect or high-value request; plan after confirmation.
- `P3`: polish, question, or idea lacking demonstrated user impact.

Lower confidence rather than inventing impact. A label is a suggestion, not a repository mutation.

## Script output

`score_issue.py` checks whether an issue includes reproducible steps, expected and actual behavior, environment, version, logs, and a defined ask. Treat its score as a completeness signal—not a severity score—and customize its questions to the report.
