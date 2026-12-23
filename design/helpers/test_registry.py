"""Verify the shared catalog and imports in a course checkout."""
import json
from pathlib import Path
from shutil import copytree
import subprocess
from tempfile import TemporaryDirectory
import unittest

import yaml

from render_registry import FOLDERS, HELPERS, generate


def export(path):
    return json.loads(subprocess.check_output(["nickel", "export", path]))


class RegistryTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.course = Path(directory.name)
        self.design = self.course / "design"
        for folder in FOLDERS:
            namespace = Path(folder).parent
            copytree(HELPERS.parent / namespace, self.design / namespace)
        self.concept = self.design / "concepts/concept/CONCEPT-009.md"
        self.output = self.design / "registry.ncl"
        generate(self.design, check=False)

    def test_title_change_preserves_bindings(self):
        self.concept.write_text(self.concept.read_text().replace("Composite key", "Compound key"))
        generate(self.design, check=True)

    def test_duplicate_key(self):
        self.concept.write_text(self.concept.read_text().replace("composite_key", "bind_mount"))
        with self.assertRaisesRegex(ValueError, "duplicate key bind_mount"):
            generate(self.design, check=False)

    def test_dangling_catalog_entry(self):
        self.concept.unlink()
        with self.assertRaisesRegex(ValueError, "missing records.*CONCEPT-009"):
            generate(self.design, check=False)

    def test_stale_registry(self):
        self.output.write_text(self.output.read_text().replace("CONCEPT-009", "CONCEPT-999"))
        with self.assertRaisesRegex(ValueError, "Stale"):
            generate(self.design, check=True)
        self.assertIn("CONCEPT-999", self.output.read_text())

    def test_stack_and_client(self):
        self.assertNotIn("operations", export(self.output))
        tools = export(self.output)["tools"]
        for key, kind in [("fastapi", "framework"), ("postgresql", "DBMS"), ("psql", "CLI")]:
            record = self.design / "tools/tool" / f"{tools[key]}.md"
            self.assertEqual(yaml.safe_load(record.read_text().split("---")[1])["kind"], kind)

    def test_lecture_and_nested_lab(self):
        generate(HELPERS.parent, check=True)
        lecture = export(HELPERS.parents[1] / "lectures/lecture-07/session.ncl")
        lab = self.course / "labs/lab-07/lab/lab.ncl"
        lab.parent.mkdir(parents=True)
        lab.write_text('let r = import "../../../design/registry.ncl" in r.concepts.composite_key\n')
        ref = export(lab)
        self.assertEqual(ref, "CONCEPT-009")
        self.assertTrue(any(ref in activity["teaching"] for activity in lecture["activities"]))


if __name__ == "__main__":
    unittest.main()
