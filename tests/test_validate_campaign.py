import copy
import json
import unittest
from pathlib import Path
from scripts.validate_campaign import validate

ROOT = Path(__file__).resolve().parents[1]

class CampaignTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "campaigns/faros/2027-teaser/campaign.json").read_text())
    def test_draft_valid(self):
        self.assertEqual(validate(self.data), [])
    def test_template_valid(self):
        template = json.loads((ROOT / "templates/campaign/campaign.json").read_text())
        self.assertEqual(validate(template), [])
    def test_gap_rejected(self):
        self.data["shots"][1]["start"] += 1
        self.assertTrue(validate(self.data))
    def test_wrong_duration_rejected(self):
        self.data["duration_seconds"] = 31
        self.assertTrue(validate(self.data))
    def test_unapproved_release_rejected(self):
        self.data["status"] = "published"
        self.assertTrue(validate(self.data))
    def test_unknown_claim_rejected(self):
        self.data["shots"][0]["claim_id"] = "missing"
        self.assertTrue(validate(self.data))
    def test_duplicate_shot_rejected(self):
        self.data["shots"][1]["id"] = self.data["shots"][0]["id"]
        self.assertTrue(validate(self.data))

if __name__ == "__main__":
    unittest.main()
