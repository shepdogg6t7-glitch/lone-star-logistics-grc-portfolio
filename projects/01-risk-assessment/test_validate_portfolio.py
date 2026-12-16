import shutil
import tempfile
import unittest
from pathlib import Path

from validate_portfolio import validate_portfolio


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]


class PortfolioValidationTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        (self.root / "projects").mkdir()
        for project in (
            "01-risk-assessment",
            "02-iso27001-gap-assessment",
            "03-third-party-risk",
        ):
            shutil.copytree(
                REPOSITORY_ROOT / "projects" / project,
                self.root / "projects" / project,
                ignore=shutil.ignore_patterns("__pycache__"),
            )

    def tearDown(self):
        self.temporary_directory.cleanup()

    def mutate(self, relative_path, old, new):
        path = self.root / relative_path
        contents = path.read_text(encoding="utf-8")
        self.assertIn(old, contents)
        path.write_text(contents.replace(old, new, 1), encoding="utf-8")

    def assert_invalid_with(self, expected):
        errors = validate_portfolio(self.root)
        self.assertTrue(
            any(expected in error for error in errors),
            f"Expected {expected!r} in errors, got: {errors}",
        )

    def test_complete_portfolio_passes(self):
        self.assertEqual(validate_portfolio(self.root), [])

    def test_risk_register_rejects_header_mismatch(self):
        self.mutate("projects/01-risk-assessment/risk-register.csv", "Risk ID,", "ID,")
        self.assert_invalid_with("headers do not match")

    def test_risk_register_rejects_wrong_row_width(self):
        self.mutate(
            "projects/01-risk-assessment/risk-register.csv",
            "LSL-R-001,Ransomware",
            "LSL-R-001,EXTRA,Ransomware",
        )
        self.assert_invalid_with("wrong number of columns")

    def test_risk_register_rejects_incorrect_score_math(self):
        self.mutate(
            "projects/01-risk-assessment/risk-register.csv",
            ",4,5,20,High,",
            ",4,5,19,High,",
        )
        self.assert_invalid_with("Inherent Score is 19; expected 20")

    def test_risk_register_rejects_incorrect_rating(self):
        self.mutate(
            "projects/01-risk-assessment/risk-register.csv",
            ",4,5,20,High,",
            ",4,5,20,Critical,",
        )
        self.assert_invalid_with("score 20 maps to 'High'")

    def test_risk_register_rejects_likelihood_out_of_range(self):
        self.mutate(
            "projects/01-risk-assessment/risk-register.csv",
            ",4,5,20,High,",
            ",6,5,20,High,",
        )
        self.assert_invalid_with("must each be between 1 and 5")

    def test_risk_register_rejects_duplicate_ids(self):
        self.mutate(
            "projects/01-risk-assessment/risk-register.csv",
            "LSL-R-002,",
            "LSL-R-001,",
        )
        self.assert_invalid_with("duplicate Risk ID")

    def test_risk_register_rejects_readme_band_mismatch(self):
        self.mutate(
            "projects/01-risk-assessment/README.md",
            "15-20 High",
            "15-20 Critical",
        )
        self.assert_invalid_with("documented risk-rating bands do not match")

    def test_gap_assessment_rejects_invalid_annex_control_id(self):
        self.mutate(
            "projects/02-iso27001-gap-assessment/gap-assessment.csv",
            "A.5.1,",
            "A.9.1,",
        )
        self.assert_invalid_with("invalid ISO/IEC 27001:2022 Annex A control ID")

    def test_gap_assessment_rejects_duplicate_control_ids(self):
        self.mutate(
            "projects/02-iso27001-gap-assessment/gap-assessment.csv",
            "A.5.3,",
            "A.5.1,",
        )
        self.assert_invalid_with("duplicate control ID")

    def test_statement_counts_must_match_gap_assessment(self):
        self.mutate(
            "projects/02-iso27001-gap-assessment/statement-of-applicability.md",
            "| Partially implemented | 10 |",
            "| Partially implemented | 9 |",
        )
        self.assert_invalid_with("status counts")

    def test_supplier_composite_score_checks_sum_and_maximum(self):
        path = "projects/03-third-party-risk/supplier-assessment.md"
        for replacement in ("24/35", "23/34"):
            with self.subTest(replacement=replacement):
                original = (self.root / path).read_text(encoding="utf-8")
                self.mutate(path, "23/35", replacement)
                self.assert_invalid_with("composite score is")
                (self.root / path).write_text(original, encoding="utf-8")

        original = (self.root / path).read_text(encoding="utf-8")
        incomplete = original.replace(
            "| Subprocessor management | 3 | List exists but change-notification terms require clarification |\n",
            "",
        ).replace("23/35", "20/30", 1)
        (self.root / path).write_text(incomplete, encoding="utf-8")
        self.assert_invalid_with("found 6 supplier domains; expected 7")

    def test_supplier_domain_scores_must_be_between_one_and_five(self):
        self.mutate(
            "projects/03-third-party-risk/supplier-assessment.md",
            "| Governance | 4 |",
            "| Governance | 6 |",
        )
        self.assert_invalid_with("score 6 is outside 1-5")


if __name__ == "__main__":
    unittest.main()
