"""Exercise CMP contracts, page generation and catalogue drift detection."""
from pathlib import Path
from shutil import copy, copytree
from tempfile import TemporaryDirectory
import unittest

from render_competency_records import HELPERS, generate


class CompetencyTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.design = Path(directory.name)
        copy(HELPERS.parent / "contracts.ncl", self.design)
        folder = copytree(HELPERS.parent / "competencies", self.design / "competencies")
        self.guide = folder / "README.md"
        self.source = folder / "cmp/CMP-001.ncl"
        self.page = self.source.with_suffix(".md")

    def test_regenerate_and_check(self):
        generate(self.design, check=True)
        old = self.page.read_text()
        self.assertTrue(old.startswith("<!--\nThis file is generated. Do not edit it directly."))
        self.assertIn("Edit design/competencies/cmp/CMP-001.ncl or its imports instead.", old)
        self.assertIn("-->\n\n# CMP-001 ·", old)
        self.source.write_text(self.source.read_text().replace("Reproduce a discrepancy", "Replay a case"))
        with self.assertRaisesRegex(ValueError, "Stale .*CMP-001.md"):
            generate(self.design, check=True)
        self.assertEqual(self.page.read_text(), old)
        generate(self.design)
        self.assertIn("CMP-001 · Replay a case", self.page.read_text())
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
                with self.assertRaisesRegex(ValueError, "CMP-001.ncl"):
                    generate(self.design)

    def test_duplicate_key(self):
        self.source.write_text(self.source.read_text().replace("reproduce_discrepancy", "diagnose_discrepancy"))
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            generate(self.design)

    def test_unknown_reference(self):
        self.source.write_text(self.source.read_text().replace("None within SET.", "[Missing](CMP-999.md)"))
        with self.assertRaisesRegex(ValueError, "unknown competency CMP-999"):
            generate(self.design)

    def test_missing_source(self):
        self.source.unlink()
        with self.assertRaisesRegex(ValueError, "Missing competency sources"):
            generate(self.design)


if __name__ == "__main__":
    unittest.main()
