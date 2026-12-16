import csv
import shutil
import tempfile
import unittest
from pathlib import Path

from validate_tx_ramp import validate


class TxRampMappingTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.mapping_path = Path(self.temporary_directory.name) / "control-mapping.csv"
        shutil.copyfile(Path(__file__).with_name("control-mapping.csv"), self.mapping_path)

    def tearDown(self):
        self.temporary_directory.cleanup()

    def set_cell(self, row_index, column, value):
        with self.mapping_path.open(newline="", encoding="utf-8") as mapping_file:
            reader = csv.DictReader(mapping_file)
            fieldnames = reader.fieldnames
            rows = list(reader)
        rows[row_index][column] = value
        with self.mapping_path.open("w", newline="", encoding="utf-8") as mapping_file:
            writer = csv.DictWriter(mapping_file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

    def assert_invalid_with(self, expected):
        errors = validate(self.mapping_path)
        self.assertTrue(
            any(expected in error for error in errors),
            f"Expected {expected!r} in errors, got: {errors}",
        )

    def test_rejects_invalid_nist_control_id(self):
        self.set_cell(0, "NIST SP 800-53 Control ID(s)", "RA-INVALID")
        self.assert_invalid_with("invalid NIST control ID format")

    def test_rejects_unknown_status(self):
        self.set_cell(0, "Mapping Status", "Approved")
        self.assert_invalid_with("unknown mapping status")

    def test_rejects_empty_evidence(self):
        self.set_cell(0, "Evidence / Evidence Needed", " ")
        self.assert_invalid_with("Evidence / Evidence Needed must not be empty")


if __name__ == "__main__":
    unittest.main()
