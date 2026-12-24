import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import validate_purview


class TestPurviewValidator(unittest.TestCase):
    def test_repo_artifacts_pass(self) -> None:
        self.assertEqual(validate_purview.main(), 0)

    def test_corrupt_xml_fails_safely(self) -> None:
        with TemporaryDirectory() as tmpdir:
            bad_xml = Path(tmpdir) / "bad.xml"
            bad_xml.write_text("<RulePackage><Broken></RulePackage>", encoding="utf-8")
            with patch.object(validate_purview, "XML_PATH", bad_xml):
                errors: list[str] = []
                validate_purview.validate_xml(errors)
                self.assertTrue(any("XML parse error" in e for e in errors))

    def test_missing_sit_fails_safely(self) -> None:
        with TemporaryDirectory() as tmpdir:
            incomplete_xml = Path(tmpdir) / "incomplete.xml"
            incomplete_xml.write_text(
                '<RulePackage xmlns="http://microsoft.com">'
                '<Rules><Regex id="R1">\\d+</Regex></Rules></RulePackage>',
                encoding="utf-8",
            )
            with patch.object(validate_purview, "XML_PATH", incomplete_xml):
                errors: list[str] = []
                validate_purview.validate_xml(errors)
                self.assertTrue(any("Expected custom SIT" in e for e in errors))


if __name__ == "__main__":
    unittest.main()