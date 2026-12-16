import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_decision as v  # noqa: E402

NAMES = ["Governance", "Identity and access", "Data protection", "Resilience and recovery",
         "Incident management", "Vulnerability management", "Subprocessor management"]


def check(scores, decision):
    rows = "\n".join(f"| {n} | {s} | finding |" for n, s in zip(NAMES, scores))
    text = f"| Domain | Score (1-5) | Finding |\n|---|---:|---|\n{rows}\n\n**Decision:** {decision}.\n"
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "supplier-assessment.md"
        p.write_text(text, encoding="utf-8")
        return v.validate_decision(p)


class DecisionTests(unittest.TestCase):
    def test_atlas_scores_give_conditional_approval(self):
        self.assertEqual(check([4, 3, 4, 2, 3, 4, 3], "Conditional approval"), [])

    def test_one_weak_domain_blocks_a_clean_approval(self):
        self.assertTrue(check([5, 5, 5, 2, 5, 5, 5], "Approve"))

    def test_any_domain_of_one_means_do_not_approve(self):
        self.assertEqual(check([5, 5, 5, 1, 5, 5, 5], "Do not approve"), [])

    def test_critical_composite_means_do_not_approve(self):
        self.assertEqual(check([3, 2, 2, 2, 2, 3, 2], "Do not approve"), [])

    def test_moderate_composite_means_approve_with_monitoring(self):
        self.assertEqual(check([4, 4, 4, 4, 4, 3, 3], "Approve with monitoring"), [])

    def test_strong_scores_mean_approve(self):
        self.assertEqual(check([5, 5, 4, 4, 4, 4, 4], "Approve"), [])

    def test_wrong_domain_count_fails(self):
        self.assertTrue(check([4, 3, 4], "Conditional approval"))


if __name__ == "__main__":
    unittest.main()
