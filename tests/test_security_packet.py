"""Check the v0.1 JSON contract without executing any declared checks."""

import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry

ROOT = Path(__file__).resolve().parents[1]


def load(relative_path):
    return json.loads((ROOT / relative_path).read_text(encoding="utf-8"))


class PacketTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        schema = load("schemas/security-as-code-v0.1.json")
        if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
            raise ValueError("Expected the JSON Schema 2020-12 dialect")
        Draft202012Validator.check_schema(schema)
        # An empty registry prevents implicit retrieval of external references.
        cls.validator = Draft202012Validator(schema, registry=Registry())

    def test_example(self):
        self.validator.validate(load("examples/security-check-v0.1.example.json"))

    def test_valid_fixture(self):
        self.validator.validate(load("fixtures/valid/security-check-v0.1.valid.json"))

    def test_invalid_fixture_rejects_each_documented_defect(self):
        packet = load("fixtures/invalid/security-check-v0.1.invalid.json")
        # A single unrelated validation failure must not mask a lost constraint.
        errors = [
            (tuple(e.path), e.validator) for e in self.validator.iter_errors(packet)
        ]
        self.assertCountEqual(
            errors,
            [
                (("securityManifest", "version"), "minimum"),
                (("authority", "canActOnBehalfOf"), "minItems"),
                (("exceptionPolicy", "approverRole"), "minLength"),
                (("receiptRequirements",), "required"),
                (("receiptRequirements", "secretBoundary"), "minLength"),
                (("receiptRequirements", "review"), "minLength"),
            ],
        )

    def test_each_receipt_is_required(self):
        packet = load("fixtures/valid/security-check-v0.1.valid.json")
        receipts = packet["receiptRequirements"]
        for name in (
            "threat",
            "permission",
            "secretBoundary",
            "dependency",
            "review",
            "exception",
            "release",
        ):
            with self.subTest(receipt=name):
                incomplete = receipts.copy()
                del incomplete[name]
                errors = list(
                    self.validator.iter_errors(
                        packet | {"receiptRequirements": incomplete}
                    )
                )
                self.assertEqual(
                    [(list(e.path), e.validator) for e in errors],
                    [(["receiptRequirements"], "required")],
                )
