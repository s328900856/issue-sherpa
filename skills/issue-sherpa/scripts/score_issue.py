#!/usr/bin/env python3
"""Score issue-report completeness without sending data anywhere."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class Check:
    key: str
    label: str
    weight: int
    found: bool
    hint: str


CHECKS = (
    ("steps", "Reproduction steps", 25, r"(?im)(?:^\s*\d+[.)]|steps? to reproduce|repro(?:duction)?|how to reproduce)", "Add the smallest numbered sequence that reproduces it."),
    ("expected", "Expected behavior", 15, r"(?im)expected|should (?:be|show|work|return)", "State what should have happened."),
    ("actual", "Actual behavior", 15, r"(?im)actual|instead|but (?:it|the app)|error|fails?|crash", "State what happened, including the exact symptom."),
    ("environment", "Environment", 15, r"(?im)(?:os|windows|macos|linux|browser|device|environment|python|node|docker)\b", "Add OS, runtime/browser, and relevant configuration."),
    ("version", "Version", 10, r"(?im)(?:version|v\d+|\d+\.\d+(?:\.\d+)?)", "Add the affected project version or commit."),
    ("evidence", "Logs or screenshot context", 10, r"(?im)(?:```|stack trace|traceback|logs?|screenshot|console)", "Add a short redacted log, stack trace, or screenshot description."),
    ("ask", "Clear request", 10, r"(?im)(?:please|could you|request|feature|would (?:it|you)|need|want)", "Say whether this is a bug fix, question, or feature request."),
)


def analyze(text: str) -> dict[str, object]:
    """Return a deterministic completeness report for issue text."""
    checks = [
        Check(key, label, weight, bool(re.search(pattern, text)), hint)
        for key, label, weight, pattern, hint in CHECKS
    ]
    score = sum(check.weight for check in checks if check.found)
    missing = [check.hint for check in checks if not check.found]
    if score >= 85:
        verdict = "Ready to triage"
    elif score >= 55:
        verdict = "Needs a few details"
    else:
        verdict = "Needs clarification before triage"
    return {
        "score": score,
        "verdict": verdict,
        "checks": [asdict(check) for check in checks],
        "next_questions": missing,
    }


def render_text(report: dict[str, object]) -> str:
    lines = [f"Completeness: {report['score']}/100 — {report['verdict']}", "", "Checklist:"]
    for check in report["checks"]:  # type: ignore[index]
        mark = "PASS" if check["found"] else "MISS"
        lines.append(f"  [{mark}] {check['label']} ({check['weight']} pts)")
    missing = report["next_questions"]  # type: ignore[assignment]
    if missing:
        lines.extend(["", "Ask next:"])
        lines.extend(f"  - {hint}" for hint in missing)
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Score GitHub issue-report completeness locally.")
    parser.add_argument("file", nargs="?", help="Markdown/text issue file; omit to read stdin")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON")
    args = parser.parse_args()
    try:
        text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    except OSError as error:
        parser.error(str(error))
    if not text.strip():
        parser.error("issue text is empty")
    report = analyze(text)
    print(json.dumps(report, ensure_ascii=False, indent=2) if args.json else render_text(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
