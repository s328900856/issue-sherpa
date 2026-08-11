import importlib.util
import sys
import unittest
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "skills" / "issue-sherpa" / "scripts" / "score_issue.py"
SPEC = importlib.util.spec_from_file_location("score_issue", SCRIPT)
score_issue = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
sys.modules[SPEC.name] = score_issue
SPEC.loader.exec_module(score_issue)


class ScoreIssueTests(unittest.TestCase):
    def test_complete_report_scores_high(self):
        report = score_issue.analyze((Path(__file__).parents[1] / "examples" / "complete-bug.md").read_text())
        self.assertGreaterEqual(report["score"], 85)
        self.assertEqual(report["verdict"], "Ready to triage")

    def test_incomplete_report_identifies_gaps(self):
        report = score_issue.analyze((Path(__file__).parents[1] / "examples" / "incomplete-bug.md").read_text())
        self.assertLess(report["score"], 55)
        self.assertIn("State what should have happened.", report["next_questions"])


if __name__ == "__main__":
    unittest.main()
