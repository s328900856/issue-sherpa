# Issue Sherpa

**Turn vague GitHub issues into a clear next action — without a SaaS account or API key.**

[繁體中文](README.zh-TW.md)

Issue Sherpa is a small, installable Codex Skill plus an offline CLI for open-source maintainers. Paste an issue or feedback thread and it produces a factual triage brief: missing questions, suggested labels/priority, one next action, and a respectful reply you can post.

> A completeness score is not a severity score. The tool helps you ask better questions; maintainers make the decisions.

![Issue Sherpa before/after demo](assets/issue-sherpa-before-after.svg)

## Before / After example

See the [synthetic 30-second triage example](examples/before-after.md). It is a reproducible demonstration, not a claim about real users or adoption.

## v0.1.0 release

The first public release includes the repository Skill, offline scorer, bilingual docs, tests, and the before/after demo. See [release notes](RELEASE_NOTES_v0.1.0.md).

Community usage cases will be added only with maintainer consent and verifiable links. A blank [case-study template](examples/maintainer-case-template.md) is provided for that purpose.

## Why it exists

Most maintainer time is lost before the bug is even understood: no reproduction, no version, no expected behavior. Generic issue templates help only after a reporter chooses to use them. Issue Sherpa helps with the real-world reports that arrive incomplete.

## What you get

- A focused `issue-sherpa` Skill for Codex, with a consistent triage format.
- A dependency-free local Python CLI that scores issue completeness.
- Safety-aware guidance: potentially sensitive security reports are directed to a private channel, never expanded in public.
- No telemetry, no network calls, no GitHub token.

## Install as a repository Skill

Copy `skills/issue-sherpa` into your repository at `.agents/skills/issue-sherpa`:

```text
your-repo/
└── .agents/skills/
    └── issue-sherpa/
        ├── SKILL.md
        ├── agents/openai.yaml
        └── scripts/score_issue.py
```

Then ask Codex:

```text
Use $issue-sherpa to triage this issue and draft a reply:
[paste issue]
```

Codex supports standalone skills with a `SKILL.md`, and repository-scoped skills live under `.agents/skills`; see the [official Skill documentation](https://learn.chatgpt.com/docs/build-skills).

## Use the CLI without Codex

Requires Python 3.9+ and works entirely locally.

```bash
python skills/issue-sherpa/scripts/score_issue.py examples/incomplete-bug.md
python skills/issue-sherpa/scripts/score_issue.py examples/incomplete-bug.md --json
cat issue.md | python skills/issue-sherpa/scripts/score_issue.py
```

Example result:

```text
Completeness: 40/100 — Needs clarification before triage

Checklist:
  [PASS] Reproduction steps (25 pts)
  [MISS] Expected behavior (15 pts)
  ...
```

## Development

```bash
python -m unittest discover -s tests -v
python skills/issue-sherpa/scripts/score_issue.py examples/complete-bug.md
```

## Roadmap

- [ ] Add localized reply templates contributed by maintainers.
- [ ] Add opt-in GitHub Action that comments only after maintainer approval.
- [ ] Publish a small collection of anonymized, consented before/after triage examples.

## Contributing

Bug reports and additions are welcome. Please avoid posting credentials, private URLs, customer data, or unpatched vulnerability details in public issues. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a PR.

## License

[MIT](LICENSE)
