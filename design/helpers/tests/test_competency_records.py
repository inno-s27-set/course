"""Exercise CMP contracts, page generation and catalogue drift detection."""
from pathlib import Path
from shutil import copy, copytree
from tempfile import TemporaryDirectory
import unittest

from plans import export_nickel
from render.render_competency_records import HELPERS, generate


class CompetencyTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.design = Path(directory.name)
        copy(HELPERS.parent / "contracts.ncl", self.design)
        folder = copytree(HELPERS.parent / "competencies", self.design / "competencies")
        self.guide = folder / "README.md"
        self.source = folder / "cmp/reproduce_discrepancy.ncl"
        self.page = self.source.with_suffix(".md")

    def test_regenerate_and_check(self):
        generate(self.design, check=True)
        old = self.page.read_text()
        self.assertTrue(old.startswith("<!--\nThis file is generated. Do not edit it directly."))
        self.assertIn("Edit design/competencies/cmp/reproduce_discrepancy.ncl or its imports instead.", old)
        self.assertIn("-->\n\n# CMP:reproduce_discrepancy ·", old)
        self.source.write_text(self.source.read_text().replace("Reproduce a discrepancy", "Replay a case"))
        with self.assertRaisesRegex(ValueError, "Stale .*reproduce_discrepancy.md"):
            generate(self.design, check=True)
        self.assertEqual(self.page.read_text(), old)
        generate(self.design)
        self.assertIn("CMP:reproduce_discrepancy · Replay a case", self.page.read_text())
        self.assertIn("Replay a case", self.guide.read_text())
        self.guide.write_text(self.guide.read_text().replace("Replay a case", "Stale title"))
        with self.assertRaisesRegex(ValueError, "Stale .*README.md"):
            generate(self.design, check=True)

    def test_invalid_fields(self):
        original = self.source.read_text()
        for before, after in [('status = "current"', 'status = "unknown"'),
                              ('area = "Investigation",', ''),
                              ('observable_evidence = [', 'observable_evidence = [" ",')]:
            with self.subTest(field=before):
                self.source.write_text(original.replace(before, after))
                with self.assertRaisesRegex(ValueError, "reproduce_discrepancy.ncl"):
                    generate(self.design)

    def test_diagnosis_progressions_and_legacy_page(self):
        legacy = self.page.read_text()
        records = generate(self.design)
        self.assertEqual(self.page.read_text(), legacy)
        record = records["CMP:diagnose_discrepancy"]
        page = self.page.with_name("diagnose_discrepancy.md").read_text()
        self.assertEqual(record["exam"]["coverage"], "Required")
        self.assertIn("[Proposed minimum]", page)
        self.assertIn("Students may cite the patch", page)
        self.assertIn("shared limits on live assessment", page)
        self.assertIn("Leave unobserved actions unclassified", page)
        sections = page.split("## Evidence in the exam pilot")[0].split("### ")[1:]
        for indicator, section in zip(record["indicators"], sections, strict=True):
            self.assertTrue(section.startswith(f"{indicator['action']} (`{indicator['key']}`)"))
            for field in ("basic", "intermediate", "advanced", "evidence", "support"):
                self.assertIn(f"**{field.capitalize()}.**\n  {indicator[field]}", section)

    def test_indicator_contract(self):
        original = self.source.read_text()
        fields = dict(key="choose_observation", action="Choose a check", basic="Explain a supplied check.",
                      intermediate="Choose a check.", advanced="Adapt the check.",
                      evidence="Predictions.", support="Record hints.")

        def with_indicators(*items):
            rows = ["{" + ", ".join(f'{k} = "{v}"' for k, v in item.items()) + "}" for item in items]
            return original.replace("  title =", f"  indicators = [{', '.join(rows)}],\n  title =")

        # The same key already exists in diagnosis, but is local to each CMP.
        self.source.write_text(with_indicators(fields))
        generate(self.design)
        invalid = [with_indicators(), with_indicators(dict(fields, key="Bad key")),
                   with_indicators(fields, dict(fields, action="Another action"))]
        for field in fields:
            invalid.append(with_indicators(dict(fields, **{field: " "})))
            invalid.append(with_indicators({k: v for k, v in fields.items() if k != field}))
        for source in invalid:
            with self.subTest(indicators=source.split("indicators = ")[1].splitlines()[0]):
                self.source.write_text(source)
                with self.assertRaisesRegex(ValueError, "reproduce_discrepancy.ncl"):
                    export_nickel(self.source)

    def test_duplicate_key(self):
        self.source.write_text(self.source.read_text().replace("reproduce_discrepancy", "diagnose_discrepancy"))
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            generate(self.design)

    def test_duplicate_id(self):
        self.source.write_text(self.source.read_text().replace("CMP:reproduce_discrepancy", "CMP:diagnose_discrepancy"))
        with self.assertRaisesRegex(ValueError, "duplicate ID"):
            generate(self.design)

    def test_mismatched_filename(self):
        self.source.rename(self.source.with_name("replay_case.ncl"))
        with self.assertRaisesRegex(ValueError, "ID, key and filename"):
            generate(self.design)

    def test_unknown_reference(self):
        self.source.write_text(self.source.read_text().replace("None within SET.", "[Missing](missing.md)"))
        with self.assertRaisesRegex(ValueError, "unknown competency CMP:missing"):
            generate(self.design)

    def test_local_link_with_title_and_fragment(self):
        self.source.write_text(self.source.read_text().replace(
            "None within SET.", "[CMP:trace_behavior · Trace system behavior](./trace_behavior.md#dependencies)"))
        generate(self.design)
        generate(self.design, check=True)

    def test_link_label_must_match_destination(self):
        self.source.write_text(self.source.read_text().replace(
            "None within SET.", "[CMP:locate_code](trace_behavior.md)"))
        with self.assertRaisesRegex(ValueError, "CMP:locate_code.*CMP:trace_behavior"):
            generate(self.design)

    def test_missing_source(self):
        self.source.unlink()
        with self.assertRaisesRegex(ValueError, "Missing competency sources"):
            generate(self.design)


if __name__ == "__main__":
    unittest.main()
