import csv
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_crosswalk as v  # noqa: E402


def good_rows():
    return [
        {
            "TX-RAMP Family": fam, "NIST 800-53 Family": nist, "Level 1 Controls": str(l1),
            "Level 2 Controls": str(l2), "Portfolio Evidence": "evidence",
            "Indicative ISO 27001 Annex A": "A.5.1", "Readiness Status": "Partial", "Gap Summary": "gap",
        }
        for fam, (nist, l1, l2) in v.BASELINE.items()
    ]


def check(rows):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "control-family-crosswalk.csv"
        with p.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=v.COLUMNS)
            w.writeheader()
            w.writerows(rows)
        return v.validate_crosswalk(p)


class CrosswalkTests(unittest.TestCase):
    def test_baseline_totals_are_117_and_223(self):
        self.assertEqual(sum(b[1] for b in v.BASELINE.values()), v.TOTAL_L1)
        self.assertEqual(sum(b[2] for b in v.BASELINE.values()), v.TOTAL_L2)

    def test_complete_crosswalk_passes(self):
        self.assertEqual(check(good_rows()), [])

    def test_wrong_family_count_fails(self):
        rows = good_rows()
        rows[0]["Level 2 Controls"] = "34"
        self.assertTrue(any("Appendix A" in e[2] for e in check(rows)))

    def test_missing_family_fails(self):
        self.assertTrue(any("missing from crosswalk" in e[2] for e in check(good_rows()[:-1])))

    def test_duplicate_family_fails(self):
        rows = good_rows()
        rows.append(dict(rows[0]))
        self.assertTrue(any("duplicate" in e[2] for e in check(rows)))

    def test_unknown_status_fails(self):
        rows = good_rows()
        rows[0]["Readiness Status"] = "Implemented"
        self.assertTrue(any("Readiness Status" in e[2] for e in check(rows)))

    def test_unknown_family_fails(self):
        rows = good_rows()
        rows[0]["TX-RAMP Family"] = "Made Up Family"
        self.assertTrue(any("not a TX-RAMP control family" in e[2] for e in check(rows)))


if __name__ == "__main__":
    unittest.main()
