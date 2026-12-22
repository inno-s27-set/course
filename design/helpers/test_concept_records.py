"""Check concept contracts, example rendering and catalog drift."""
from pathlib import Path
import re
from shutil import copy, copytree
from tempfile import TemporaryDirectory
import unittest

from render_concept_records import HELPERS, generate


class ConceptTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.design = Path(directory.name)
        copy(HELPERS.parent / "contracts.ncl", self.design)
        folder = copytree(HELPERS.parent / "concepts", self.design / "concepts")
        self.source = folder / "concept/CONCEPT-001.ncl"
        self.page = self.source.with_suffix(".md")
        self.guide = folder / "README.md"

    def test_regenerate_and_check(self):
        generate(self.design, check=True)
        original = self.page.read_text()
        self.source.write_text(self.source.read_text().replace("Container writable layer", "Writable layer"))
        with self.assertRaisesRegex(ValueError, "Stale .*CONCEPT-001.md"):
            generate(self.design, check=True)
        self.assertEqual(self.page.read_text(), original)
        generate(self.design)
        self.assertIn("CONCEPT-001 · Writable layer", self.page.read_text())
        self.assertIn("CONCEPT-001 · Writable layer", self.guide.read_text())
        self.assertIn("> **Example.**", self.page.read_text())
        self.assertIn("> **Example — Lecture Polls.**", self.page.with_name("CONCEPT-009.md").read_text())
        self.guide.write_text(self.guide.read_text().replace("Writable layer", "Old title"))
        with self.assertRaisesRegex(ValueError, "Stale .*README.md"):
            generate(self.design, check=True)

    def test_contract(self):
        original = self.source.read_text()
        for field in ("definition", "example", "title", "status", "key"):
            with self.subTest(field=field):
                pattern = rf'  {field} = (?:m%".*?"%|"[^"]*"),'
                self.source.write_text(re.sub(pattern, f'  {field} = " ",', original, flags=re.S))
                with self.assertRaisesRegex(ValueError, "CONCEPT-001.ncl"):
                    generate(self.design)

    def test_unknown_reference(self):
        self.source.write_text(self.source.read_text().replace("CONCEPT-002.md", "CONCEPT-999.md"))
        with self.assertRaisesRegex(ValueError, "unknown concept CONCEPT-999"):
            generate(self.design)


if __name__ == "__main__":
    unittest.main()
