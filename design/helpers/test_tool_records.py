"""Check tool source contracts, generated pages and grouped inventory."""
from pathlib import Path
from shutil import copy, copytree
from tempfile import TemporaryDirectory
import unittest

from render_tool_records import HELPERS, generate


class ToolRecordTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.design = Path(directory.name)
        copy(HELPERS.parent / "contracts.ncl", self.design)
        folder = copytree(HELPERS.parent / "tools", self.design / "tools")
        self.source = folder / "tool/TOOL-001.ncl"
        self.page = self.source.with_suffix(".md")
        self.guide = folder / "README.md"

    def test_regenerate_and_check(self):
        generate(self.design, check=True)
        original = self.page.read_text()
        self.source.write_text(self.source.read_text().replace('title = "psql"', 'title = "SQL client"'))
        with self.assertRaisesRegex(ValueError, "Stale .*TOOL-001.md"):
            generate(self.design, check=True)
        self.assertEqual(self.page.read_text(), original)
        generate(self.design)
        self.assertIn("TOOL-001 · SQL client", self.page.read_text())
        index = self.guide.read_text()
        self.assertLess(index.index("TOOL-001 · SQL client"), index.index("TOOL-005 · pgAdmin"))
        self.assertIn("psql is a command-line client", self.page.read_text())
        self.assertNotIn("## Lab setup", self.page.read_text())
        self.assertNotIn("## Lab setup", self.page.with_name("TOOL-033.md").read_text())
        self.guide.write_text(index.replace("SQL client", "Old title"))
        with self.assertRaisesRegex(ValueError, "Stale .*README.md"):
            generate(self.design, check=True)

    def test_invalid_records(self):
        original = self.source.read_text()
        description = original[original.index("  description ="):original.index('"%,') + 3]
        for old, new in [
            ('kind = "CLI"', 'kind = " "'),
            ('group = "lab"', 'group = "other"'),
            ("order = 7", "order = 0"),
            (description, ""),
            (description, '  description = " ",'),
            (description, '  setup = "Prepare a database",' + description),
            (description, '  example = "Run a query",' + description),
        ]:
            with self.subTest(new=new):
                self.source.write_text(original.replace(old, new))
                with self.assertRaisesRegex(ValueError, "TOOL-001.ncl"):
                    generate(self.design)

    def test_duplicate_position(self):
        self.source.write_text(self.source.read_text().replace("order = 7", "order = 1"))
        with self.assertRaisesRegex(ValueError, "duplicate order"):
            generate(self.design)


if __name__ == "__main__":
    unittest.main()
