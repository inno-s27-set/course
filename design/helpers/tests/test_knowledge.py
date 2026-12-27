"""Validate SET knowledge decisions independently of weekly plans."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from plans import HELPERS, export_nickel


CURRICULUM = HELPERS.parent / "curriculum"
VOLUME = "CONCEPT@TOPIC:containers/storage//named-volume"
REUSE = "PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data"


class KnowledgeTests(unittest.TestCase):
    def test_course_decisions(self):
        export_nickel(CURRICULUM / "knowledge.ncl", CURRICULUM / "knowledge-contract.ncl")

    def test_storage_example(self):
        entries = export_nickel(HELPERS / "fixtures/knowledge.ncl")
        self.assertEqual({e["item"]: e["expectation"] for e in entries}, {
            VOLUME: ["recognize", "explain"],
            REUSE: ["explain"],
            "CONCEPT@TOPIC:containers/storage//bind-mount": "excluded",
            "PRIN@TOPIC:containers/storage//restart-preserves-writable-layer": "pending",
        })

    def test_decision_contract(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "knowledge.ncl"

            def validate(*rows):
                source.write_text("[" + ", ".join(
                    f'{{ item = "{item}", expectation = {json.dumps(value)} }}'
                    for item, value in rows
                ) + "]")
                return export_nickel(source, CURRICULUM / "knowledge-contract.ncl")

            self.assertEqual(validate(), [])
            validate((VOLUME, ["recall"]), (REUSE, ["apply", "explain"]))
            target = (VOLUME, ["apply"])
            for rows in [
                [(VOLUME + "-missing", ["apply"])],
                [("CMP:diagnose-discrepancy", "excluded")],
                [("TOOL@TOPIC:containers/storage//docker", "pending")],
                [(REUSE, [])],
                [(REUSE, ["procedure"])],
                [(VOLUME, ["apply", "excluded"])],
                [(VOLUME, ["apply", "explain", "apply"])],
                [target, target],
                [target, (REUSE, "pending"), (VOLUME, "excluded")],
                [target, (VOLUME, ["explain"])],
            ]:
                with self.subTest(rows=rows), self.assertRaises(ValueError):
                    validate(*rows)
