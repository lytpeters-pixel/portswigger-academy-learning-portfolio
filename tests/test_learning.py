import json
from pathlib import Path
import unittest

from learning.__main__ import report


class LearningTests(unittest.TestCase):
    def setUp(self):
        self.log = json.loads(Path("exercises/backlog.json").read_text())

    def test_published_backlog_claims_no_completion(self):
        self.assertEqual(report(self.log), {"planned": 4, "in_progress": 0, "personally_verified": 0})

    def test_verified_requires_personal_artifacts(self):
        self.log[0]["status"] = "personally_verified"
        with self.assertRaisesRegex(ValueError, "verified entries"):
            report(self.log)

    def test_foreign_link_and_future_date_are_rejected(self):
        row = self.log[0]
        row["lab_url"] = "https://example.invalid/web-security/demo"
        with self.assertRaisesRegex(ValueError, "official Academy"):
            report(self.log)
        row.update(lab_url="https://portswigger.net/web-security/example", status="personally_verified",
                   verified_on="2999-01-01", sanitized_evidence="Synthetic validation test.")
        with self.assertRaisesRegex(ValueError, "verification date"):
            report(self.log)
