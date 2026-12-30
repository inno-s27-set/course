"""Exercise CMP contracts, page generation and catalogue drift detection."""
from pathlib import Path
from shutil import copy, copytree, rmtree
from tempfile import TemporaryDirectory
from textwrap import indent
import unittest

from plans import export_nickel
from render.render_competency_records import HELPERS, generate


class CompetencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(cls.enterClassContext(TemporaryDirectory()))
        (root / "wiki").symlink_to(HELPERS.parents[1] / "wiki")
        cls.design = root / "design"

    def setUp(self):
        # Keep the export path stable, but replace the writable tree for each test.
        self.design.mkdir()
        self.addCleanup(rmtree, self.design)
        copy(HELPERS.parent / "catalog-contracts.ncl", self.design)
        (self.design / "curriculum").mkdir()
        copy(HELPERS.parent / "curriculum/expectations.md", self.design / "curriculum")
        folder = copytree(HELPERS.parent / "competencies", self.design / "competencies")
        self.guide = folder / "README.md"
        self.source = folder / "cmp/reproduce-discrepancy.ncl"
        self.page = self.source.with_suffix(".md")

    def test_checkout_isolation(self):
        original = export_nickel(self.source)
        self.source.write_text(self.source.read_text().replace("Reproduce a discrepancy", "Replay a case"))
        self.assertEqual(export_nickel(self.source)["title"], "Replay a case")
        self.page.unlink()

        self.doCleanups()
        self.setUp()
        self.assertEqual(export_nickel(self.source), original)
        self.assertIn("Reproduce a discrepancy", self.page.read_text())

    def test_regenerate_and_check(self):
        generate(self.design, check=True)
        old = self.page.read_text()
        self.assertTrue(old.startswith("<!--\nThis file is generated. Do not edit it directly."))
        self.assertIn("Edit design/competencies/cmp/reproduce-discrepancy.ncl or its imports instead.", old)
        self.assertIn("-->\n\n# CMP:reproduce-discrepancy ·", old)
        self.source.write_text(self.source.read_text().replace("Reproduce a discrepancy", "Replay a case"))
        with self.assertRaisesRegex(ValueError, "Stale .*reproduce-discrepancy.md"):
            generate(self.design, check=True)
        self.assertEqual(self.page.read_text(), old)
        generate(self.design)
        self.assertIn("CMP:reproduce-discrepancy · Replay a case", self.page.read_text())
        self.assertIn("Replay a case", self.guide.read_text())
        stale = self.guide.read_text().replace("Replay a case", "Stale title")
        self.guide.write_text(stale)
        with self.assertRaisesRegex(ValueError, "Stale .*README.md"):
            generate(self.design, check=True)
        self.assertEqual(self.guide.read_text(), stale)

    def test_invalid_fields(self):
        original = self.source.read_text()
        for before, after in [('status = "current"', 'status = "unknown"'),
                              ('rationale =', 'missing ='),
                              ('description =', 'unknown =')]:
            with self.subTest(field=before):
                self.source.write_text(original.replace(before, after))
                with self.assertRaisesRegex(ValueError, "reproduce-discrepancy.ncl"):
                    generate(self.design)

    def test_catalog_progressions(self):
        records = generate(self.design, check=True)
        overview = (self.design / "curriculum/expectations.md").read_text()
        rows = [line for line in overview.splitlines() if line.startswith("| [")]
        self.assertEqual(len(rows), sum(len(record["indicators"]) for record in records.values()))
        self.assertNotIn("Exam pilot", self.guide.read_text())
        diagnosis = self.page.with_name("diagnose-discrepancy.md").read_text()
        self.assertIn("Given a stored vote lookup", diagnosis)
        self.assertIn("independently choose where to inspect", diagnosis)
        self.assertEqual(len(records["CMP:diagnose-discrepancy"]["indicators"]), 4)
        for record in records.values():
            page = self.page.with_name(record["key"] + ".md").read_text()
            self.assertIn("## Why it matters\n\n" + record["rationale"], page)
            self.assertIn("## Description\n\n" + record["description"], page)
            self.assertNotIn("## Observable evidence", page)
            self.assertNotIn("**Support.**", page)
            sections = page.split("### ")[1:]
            self.assertTrue(sections)
            actions = [row.split(" | ")[1].strip() for row in rows if f"cmp/{record['key']}.md)" in row]
            self.assertEqual(actions, [record["indicators"][key]["action"].replace("|", r"\|")
                                       for key in record["indicators-order"]])
            for key, section in zip(record["indicators-order"], sections, strict=True):
                indicator = record["indicators"][key]
                self.assertNotIn("key", indicator)
                path = f"{record['id']}//{key}"
                self.assertEqual(indicator["id"], f"IND@{path}")
                self.assertTrue(section.startswith(f"{indicator['action']} (`{key}`)"))
                for name in ("basic", "intermediate", "advanced"):
                    level = indicator["levels"][name]
                    self.assertEqual(level["id"], f"LVL@{path}/{name}")
                    self.assertIn(f"**{name.capitalize()}.**\n{indent(level['performance'], '  ')}\n"
                                  f"  **Evidence.**\n{indent(level['evidence'], '  ')}", section)

    def test_expectations_and_drift(self):
        source = self.source.with_name("diagnose-discrepancy.ncl")
        page = source.with_suffix(".md")
        overview = self.design / "curriculum/expectations.md"
        records = generate(self.design, check=True)
        items = records["CMP:diagnose-discrepancy"]["indicators"]
        for key, item in items.items():
            minimum = "Intermediate" if key == "explain-mechanism" else "Basic"
            row = next(line for line in overview.read_text().splitlines() if item["action"] in line)
            self.assertEqual([cell.strip() for cell in row.split("|")[-4:-1]],
                             ["None required", minimum, "Intermediate"])
            section = page.read_text().split(f"(`{key}`)")[1].split("### ")[0]
            self.assertIn(f"**Entry** None required · **Minimum** {minimum} · **Target** Intermediate", section)
        self.assertIn("reproduce-discrepancy.md", overview.read_text())
        source.write_text(source.read_text().replace('minimum = "basic", target = "intermediate"',
                                                     'minimum = "no-minimum", target = "pending"', 1))
        with self.assertRaisesRegex(ValueError, "Stale .*diagnose-discrepancy.md"):
            generate(self.design, check=True)
        old = overview.read_text()
        generate(self.design)
        for view in (page, overview):
            self.assertIn("No passing minimum", view.read_text())
            self.assertIn("Pending", view.read_text())
        overview.write_text(old)
        with self.assertRaisesRegex(ValueError, "Stale .*expectations.md"):
            generate(self.design, check=True)
        self.assertEqual(overview.read_text(), old)

    def test_expectation_contract(self):
        source = self.source.with_name("diagnose-discrepancy.ncl")
        original = source.read_text()
        for before, after in (
            ('entry = "none-required"', 'entry = "advanced"'),
            ('minimum = "basic"', 'minimum = "pending"'),
            ('target = "intermediate"', 'target = "pending"'),
        ):
            source.write_text(original.replace(before, after, 1))
            export_nickel(source)
        for before, after in (
            ('expectations =', 'unknown ='),
            ('entry = "none-required",', ''),
            ('entry = "none-required"', 'entry = "no-minimum"'),
            ('minimum = "basic"', 'minimum = "none-required"'),
            ('minimum = "basic"', 'minimum = "advanced"'),
            ('target = "intermediate"', 'target = "expert"'),
            ('target = "intermediate"', 'target = "no-minimum"'),
        ):
            with self.subTest(change=(before, after)):
                source.write_text(original.replace(before, after, 1))
                with self.assertRaisesRegex(ValueError, "diagnose-discrepancy.ncl"):
                    export_nickel(source)

    def test_removed_fields_are_rejected(self):
        original = self.source.read_text()
        for field in ("lab_practice", "exam", "dependencies", "permitted_support", "evidence_notes"):
            with self.subTest(field=field):
                self.source.write_text(original.replace("  rationale =", f'  {field} = "extra", rationale ='))
                with self.assertRaisesRegex(ValueError, "reproduce-discrepancy.ncl"):
                    export_nickel(self.source)

    def test_indicator_order(self):
        source = self.source.with_name("diagnose-discrepancy.ncl")
        original = source.read_text()
        start = original.index("  indicators-order")
        end = original.index("  indicators =")
        unordered = original[:start] + original[end:]
        before = export_nickel(source)
        source.write_text(unordered.replace('action = "', 'action = "Revised ', 1)
                          .replace('evidence = "', 'evidence = "Revised ', 1))
        record = export_nickel(source)
        keys = sorted(record["indicators"])
        self.assertEqual(record["indicators-order"], keys)
        self.assertNotEqual(before["indicators-order"], keys)
        for key in keys:
            old, new = before["indicators"][key], record["indicators"][key]
            self.assertEqual(old["id"], new["id"])
            for name, level in old["levels"].items():
                self.assertEqual(level["id"], new["levels"][name]["id"])
        for order in ([], keys[:-1], keys + keys[:1], keys[:-1] + ["unknown"]):
            with self.subTest(order=order):
                values = ", ".join(f'"{key}"' for key in order)
                source.write_text(original[:start] + f"  indicators-order = [{values}],\n" + original[end:])
                with self.assertRaisesRegex(ValueError, "diagnose-discrepancy.ncl"):
                    export_nickel(source)

    def test_level_tools(self):
        source = self.source.with_name("run-known-revision.ncl")
        record = export_nickel(source)["indicators"]
        runtime = record["verify-runtime"]["levels"]
        python = "TOOL@TOPIC:python//python-interpreter"
        shell = "TOOL@TOPIC:shell//terminal-and-shell"
        self.assertEqual(runtime["basic"]["tools"], [shell, python])
        self.assertEqual(runtime["intermediate"]["tools"], [python])
        self.assertEqual(record["judge-readiness"]["levels"]["basic"]["tools"], [])
        page = source.with_suffix(".md").read_text()
        self.assertIn(f"**Tools.** `{shell}`, `{python}`", page)
        self.assertIn("**Tools.** None", page)

    def test_invalid_level_tools(self):
        original = 'let topics = (import "../../../wiki/registry.ncl").topics in\n' + self.source.read_text()
        for field in ("", 'tools = ["TOOL@TOPIC:database//psql"],',
                      "tools = [topics.database.tools.psql.id],",
                      "tools = [topics.shell.concepts.standard-streams],",
                      "tools = [topics.database.tools.psql, topics.database.tools.psql & { extra = true }],",
                      "tools = { required = [topics.database.tools.psql] },",
                      "tools = [[topics.database.tools.psql, topics.database.tools.pgadmin]],",
                      'tools = [{ kind = "tool", id = "TOOL@TOPIC:database//unknown" }],'):
            with self.subTest(field=field):
                self.source.write_text(original.replace("tools = [],", field, 1))
                with self.assertRaises(ValueError):
                    export_nickel(self.source)

    def test_indicator_contract(self):
        original = self.source.read_text()
        before, after = original.index("  description"), original.index("} | (import")
        rationale = original[original.index("  rationale"):original.index("  indicators-order")]
        levels = {name: f'tools = [], performance = "Act at {name}", evidence = "Result"'
                  for name in ("basic", "intermediate", "advanced")}

        def indicator(levels):
            rows = ", ".join(f"{name} = {{{fields}}}" for name, fields in levels.items())
            return ('action = "Choose a check", '
                    'expectations = { entry = "pending", minimum = "pending", target = "pending" }, '
                    'levels = {' + rows + '}')

        item = indicator(levels)
        overview = 'description = "Reproduce a discrepancy", indicators = { choose-observation = {' + item + '} },'

        def source(overview):
            return original[:before] + rationale + overview + original[after:]

        # The same key already exists in diagnosis, but is local to each CMP.
        self.source.write_text(source(overview))
        records = generate(self.design)
        for ref in ("CMP:diagnose-discrepancy", "CMP:reproduce-discrepancy"):
            shared = records[ref]["indicators"]["choose-observation"]
            self.assertEqual(shared["id"], f"IND@{ref}//choose-observation")
            self.assertEqual(shared["levels"]["basic"]["id"], f"LVL@{ref}//choose-observation/basic")
        legacy = 'expected_performance = "Replay", observable_evidence = ["Result"],'
        invalid = [
            "", legacy, legacy + overview, 'description = "Only a description",',
            'description = "Empty", indicators = [],',
            overview.replace('description = "Reproduce a discrepancy",', ''),
            'description = "Empty", indicators = {},',
            overview.replace("choose-observation", '"Bad key"'),
            overview.replace(item, item + ', id = "IND@CMP:diagnose-discrepancy//choose-observation"'),
            overview.replace("basic = {", 'basic = {id = "LVL@CMP:reproduce-discrepancy//choose-observation/advanced", '),
            overview.replace(item, item + ', key = "choose-observation"'),
            overview.replace(item, item + "}, another-key = {" + item),
            overview.replace('action = "Choose a check", ', ""),
            overview.replace("Choose a check", " "),
            overview.replace("Act at advanced", "Act at basic"),
            overview.replace(item, item + ', tools = []'),
            overview.replace(item, item + ', intrinsic = "TOOL@TOPIC:database//psql"'),
            overview.replace(item, item + ', examples = ["TOOL@TOPIC:database//pgadmin"]'),
            overview.replace(item, item + ', intrinsic = "TOOL@TOPIC:database//psql", '
                             'examples = ["TOOL@TOPIC:database//pgadmin"]'),
            overview.replace(item, item + ', support = "Hint"'),
            overview.replace(item, item + ', evidence = "Shared"'),
        ]
        for name in levels:
            missing = {k: v for k, v in levels.items() if k != name}
            invalid.append(overview.replace(item, indicator(missing)))
            for fields in ('performance = "Act"', 'evidence = "Result"',
                           'performance = " ", evidence = "Result"', 'performance = "Act", evidence = " "'):
                invalid.append(overview.replace(item, indicator({**levels, name: "tools = [], " + fields})))
        for candidate in invalid:
            with self.subTest(overview=candidate):
                self.source.write_text(source(candidate))
                with self.assertRaisesRegex(ValueError, "reproduce-discrepancy.ncl"):
                    export_nickel(self.source)

    def test_duplicate_key(self):
        self.source.write_text(self.source.read_text().replace("reproduce-discrepancy", "diagnose-discrepancy"))
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            generate(self.design)

    def test_conflicting_id(self):
        self.source.write_text(self.source.read_text().replace('key = "', 'id = "CMP:diagnose-discrepancy", key = "', 1))
        with self.assertRaisesRegex(ValueError, "reproduce-discrepancy.ncl"):
            generate(self.design)

    def test_mismatched_filename(self):
        self.source.rename(self.source.with_name("replay_case.ncl"))
        with self.assertRaisesRegex(ValueError, "ID, key and filename"):
            generate(self.design)

    def test_unknown_reference(self):
        self.source.write_text(self.source.read_text().replace("During a customer trial", "[Missing](missing.md)"))
        with self.assertRaisesRegex(ValueError, "unknown competency CMP:missing"):
            generate(self.design)

    def test_local_link_with_title_and_fragment(self):
        self.source.write_text(self.source.read_text().replace(
            "During a customer trial", "[CMP:trace-behavior · Trace system behavior](./trace-behavior.md#why-it-matters)"))
        generate(self.design)
        generate(self.design, check=True)

    def test_link_label_must_match_destination(self):
        self.source.write_text(self.source.read_text().replace(
            "During a customer trial", "[CMP:locate-code](trace-behavior.md)"))
        with self.assertRaisesRegex(ValueError, "CMP:locate-code.*CMP:trace-behavior"):
            generate(self.design)

    def test_missing_source(self):
        self.source.unlink()
        with self.assertRaisesRegex(ValueError, "Missing competency sources"):
            generate(self.design)


if __name__ == "__main__":
    unittest.main()
