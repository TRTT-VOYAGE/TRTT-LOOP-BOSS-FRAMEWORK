"""Standard-library checks for the documentation-only integration contract."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "hub-integration-contract.schema.json"
EXAMPLE_PATH = ROOT / "examples" / "hub-integration.contract.example.json"


class IntegrationContractFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        cls.example = json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))

    def test_schema_declares_closed_object_and_required_contract_fields(self):
        self.assertEqual(self.schema["type"], "object")
        self.assertIs(self.schema["additionalProperties"], False)
        self.assertEqual(
            set(self.schema["required"]),
            {"contract_id", "contract_version", "producer", "consumer", "relationship", "boundary", "evidence"},
        )

    def test_example_has_expected_contract_shape(self):
        item = self.example
        self.assertRegex(item["contract_id"], r"^[A-Z0-9][A-Z0-9._-]{2,63}$")
        self.assertRegex(item["contract_version"], r"^[0-9]+\.[0-9]+\.[0-9]+$")
        self.assertIn(item["relationship"], self.schema["properties"]["relationship"]["enum"])
        self.assertEqual(set(item["boundary"]), {"runtime_dependency", "data_exchange", "execution_enabled"})
        self.assertEqual(set(item["evidence"]), {"status", "source_refs", "checks"})

    def test_navigation_example_does_not_claim_runtime_or_data_exchange(self):
        self.assertEqual(self.example["relationship"], "portfolio_navigation")
        self.assertEqual(
            self.example["boundary"],
            {"runtime_dependency": False, "data_exchange": False, "execution_enabled": False},
        )
        self.assertEqual(self.example["evidence"]["status"], "NOT_TESTED")

    def test_endpoints_are_canonical_owner_repo_pairs(self):
        for endpoint in (self.example["producer"], self.example["consumer"]):
            self.assertRegex(endpoint["repository"], r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
            self.assertGreaterEqual(len(endpoint["role"]), 2)


if __name__ == "__main__":
    unittest.main()
