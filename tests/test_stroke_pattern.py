"""Regression tests for the stroke ICD-10 pattern."""

import re
import unittest
from pathlib import Path

import yaml


class TestStrokePattern(unittest.TestCase):
    def test_icd10_pattern(self):
        schema_path = (
            Path(__file__).resolve().parents[1]
            / "src/clinical_microschemas/schema/clinical_microschemas.yaml"
        )
        with schema_path.open() as schema_file:
            schema = yaml.safe_load(schema_file)
        alternatives = schema["classes"]["StrokeStatusRecord"]["slot_usage"]["condition_type"]["any_of"]
        pattern = re.compile(next(item["pattern"] for item in alternatives if "pattern" in item))

        for value in ("ICD10:I60", "ICD10:I64.9", "ICD10:I69.A123"):
            with self.subTest(value=value):
                self.assertIsNotNone(pattern.search(value))

        for value in ("ICD10:I59", "ICD10:I70", "ICD10:I6X", "xICD10:I60", "ICD9:I60"):
            with self.subTest(value=value):
                self.assertIsNone(pattern.search(value))

        # Preserve the existing prefix match, pending clinical review of the range and anchors.
        self.assertEqual(pattern.search("ICD10:I60.12345").group(), "ICD10:I60.1234")
