"""Verify the shared catalog and imports in a course checkout."""
from pathlib import Path
from shutil import copy, copytree, rmtree
from tempfile import TemporaryDirectory
import unittest

from plans import export_nickel
from render.render_registry import HELPERS, generate


def export(path):
    return export_nickel(path)


class RegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(cls.enterClassContext(TemporaryDirectory()))
        cls._template = root / "template"
        # Reuse the export cache's path while replacing every writable file.
        cls.course = root / "course"
        design = cls._template / "design"
        copytree(HELPERS.parent / "competencies", design / "competencies")
        copy(HELPERS.parent / "catalog-contracts.ncl", design)
        (design / "curriculum").mkdir()
        copy(HELPERS.parent / "curriculum/expectations.md", design / "curriculum")
        copytree(HELPERS.parents[1] / "wiki", cls._template / "wiki")
        generate(design, check=False)

    def setUp(self):
        copytree(self._template, self.course)
        self.addCleanup(rmtree, self.course)
        self.design = self.course / "design"
        self.concept = self.course / "wiki/database.ncl"
        self.output = self.design / "registry.ncl"

    def test_registry_edits_are_isolated(self):
        original = export(self.output)
        self.output.write_text('{ marker = import "marker.ncl" }')
        marker = self.design / "marker.ncl"
        for value in (1, 2):
            marker.write_text(str(value))
            self.assertEqual(export(self.output), {"marker": value})

        self.doCleanups()
        self.setUp()
        self.assertFalse(marker.exists())
        self.assertEqual(export(self.output), original)

    def test_catalogue_does_not_import_weekly_plans(self):
        self.assertNotIn("outcomes", export(self.output))
        self.assertNotIn("plans/plan/", self.output.read_text())

    def test_entity_types_match_direct_definitions(self):
        registry = export(self.output)
        topic = export(self.concept)
        example = export(self.course / "wiki/examples/meal-counts.ncl")
        cmp = export(self.design / "competencies/cmp/inspect-stored-state.ncl")
        rows = cmp["indicators"]["compare-rows"]
        for tag, record, path in [
            ("Topic", topic, "topics.database"),
            ("Concept", topic["concepts"]["composite-key"], "concepts.composite-key"),
            ("Principle", topic["principles"]["latest-accepted-update"], "principles.latest-accepted-update"),
            ("Tool", topic["tools"]["postgresql"], "tools.postgresql"),
            ("Example", example, "examples.meal-counts"),
            ("Competency", cmp, "competencies.inspect-stored-state"),
            ("Indicator", rows, "competencies.inspect-stored-state.indicators.compare-rows"),
            ("IndicatorLevel", rows["levels"]["basic"],
             "competencies.inspect-stored-state.indicators.compare-rows.levels.basic"),
        ]:
            with self.subTest(tag=tag):
                bound = registry
                for field in path.split("."):
                    bound = bound[field]
                self.assertEqual(record["entity-type"], tag)
                self.assertEqual(bound["entity-type"], tag)
                if tag in ("Concept", "Principle", "Tool"):
                    self.assertEqual(record["kind"], tag.lower())
                probe = self.design / "conflict.ncl"
                probe.write_text(f"""let r = import "registry.ncl" in
                    (r.{path} & {{ entity-type = 'Wrong }}).entity-type""")
                with self.assertRaisesRegex(ValueError, "Wrong"):
                    export(probe)

    def test_competency_binding_includes_authored_fields(self):
        record = export(self.design / "competencies/cmp/trace-behavior.ncl")
        self.assertEqual(record["id"], "CMP:trace-behavior")
        self.assertEqual(export(self.output)["competencies"]["trace-behavior"], record)

    def test_indicator_and_level_references(self):
        source = self.design / "references.ncl"
        bindings = 'let cmp = (import "registry.ncl").competencies in '
        source.write_text(bindings + 'let rows = cmp.inspect-stored-state.indicators.compare-rows in '
                          '{ indicator = rows.id, level = rows.levels.intermediate.id }')
        refs = export(source)
        records = export(self.output)["competencies"]
        indicators = {item["id"]: item for cmp in records.values() for item in cmp["indicators"].values()}
        levels = {level["id"]: level for item in indicators.values() for level in item["levels"].values()}
        rows = export(self.design / "competencies/cmp/inspect-stored-state.ncl")["indicators"]["compare-rows"]
        self.assertEqual(indicators[refs["indicator"]], rows)
        self.assertEqual(levels[refs["level"]], rows["levels"]["intermediate"])

        for path in ("unknown.indicators.compare-rows.levels.basic",
                     "inspect-stored-state.indicators.unknown.levels.basic",
                     "trace-behavior.indicators.compare-rows.levels.basic",
                     "inspect-stored-state.indicators.compare-rows.levels.expert"):
            with self.subTest(path=path):
                source.write_text(bindings + f"cmp.{path}.id")
                with self.assertRaisesRegex(ValueError, "references.ncl"):
                    export(source)

    def test_competency_key_must_match_declared_id(self):
        source = self.design / "competencies/cmp/reproduce-discrepancy.ncl"
        source.write_text(source.read_text().replace('key = "reproduce-discrepancy"', 'key = "replay-case"'))
        with self.assertRaisesRegex(ValueError, "ID, key and filename"):
            generate(self.design, check=False)

    def test_invalid_competency_index(self):
        guide = self.design / "competencies/README.md"
        original = guide.read_text()
        row = next(line for line in original.splitlines() if line.startswith("| [CMP:trace-behavior]"))
        for replacement in (row + "\n" + row, row.replace("CMP:trace-behavior", "CMP:locate-code")):
            with self.subTest(replacement=replacement):
                guide.write_text(original.replace(row, replacement))
                with self.assertRaisesRegex(ValueError, "Stale .*README.md"):
                    generate(self.design, check=False)

    def test_title_change_preserves_bindings(self):
        self.concept.write_text(self.concept.read_text().replace("Composite key", "Compound key"))
        generate(self.design, check=True)
        term = export(self.output)["concepts"]["composite-key"]
        self.assertEqual(term["title"], "Compound key")
        self.assertEqual(term["id"], "CONCEPT@TOPIC:database//composite-key")

    def test_duplicate_key(self):
        duplicate = """{kind = "concept", course-term = true,
                        title = "Bind mount", definition = "Duplicate course key."},"""
        self.concept.write_text(self.concept.read_text().replace(
            "concepts = {", "concepts = {bind-mount = " + duplicate, 1
        ).replace("sections = [", "sections = [concepts.bind-mount,", 1))
        with self.assertRaisesRegex(ValueError, "duplicate key bind-mount"):
            generate(self.design, check=False)

    def test_course_bindings_match_wiki_terms(self):
        wiki = export(self.course / "wiki/registry.ncl")
        registry = export(self.output)
        for group in ("concepts", "principles", "tools"):
            with self.subTest(group=group):
                expected = {
                    key: term
                    for topic in wiki[group].values()
                    for key, term in topic.items()
                    if term.get("course-term")
                }
                self.assertEqual(registry[group], expected)

    def test_reading_bindings_match_wiki_paths(self):
        wiki = export(self.course / "wiki/registry.ncl")
        registry = export(self.output)
        self.assertEqual(registry["topics"], wiki["topics"])
        for key, example in wiki["examples"].items():
            self.assertEqual(registry["examples"][key], {**example, "id": f"EXAMPLE:{key}"})

    def test_non_course_tool_rejected(self):
        source = self.course / "wiki/devshell.ncl"
        text = source.read_text()
        start = text.index("nix = {")
        source.write_text(text[:start] + text[start:].replace("course-term = true,", "", 1))
        with self.assertRaisesRegex(ValueError, "run-known-revision.ncl"):
            export(self.design / "competencies/cmp/run-known-revision.ncl")

    def test_course_tool_cannot_forge_membership(self):
        source = self.course / "wiki/devshell.ncl"
        text = source.read_text()
        start = text.index("nix = {")
        source.write_text(text[:start] + text[start:].replace("course-term = true,", "", 1))
        competency = self.design / "competencies/cmp/run-known-revision.ncl"
        competency.write_text(competency.read_text().replace(
            "topics.devshell.tools.nix", "(topics.devshell.tools.nix & { course-term = true })"
        ))
        with self.assertRaisesRegex(ValueError, "Expected a wiki tool marked"):
            export(competency)

    def test_operation_index_tracks_registry(self):
        index = self.design / "registry-ids.ncl"
        registry = export(self.output)
        ids = {entry["id"] for group in ("concepts", "principles", "tools", "competencies")
               for entry in registry[group].values()}
        ids.update(level["id"] for cmp in registry["competencies"].values()
                   for item in cmp["indicators"].values() for level in item["levels"].values())
        self.assertEqual(export(index), sorted(ids))
        index.write_text("[]")
        with self.assertRaisesRegex(ValueError, "Stale registry-ids"):
            generate(self.design, check=True)
        generate(self.design, check=False)
        self.assertEqual(export(index), sorted(ids))

    def test_registered_reference_checks_index_and_canonical_id(self):
        copy(HELPERS.parent / "contracts.ncl", self.design)
        probe = self.design / "reference.ncl"
        probe.write_text('''
            let git = (import "registry.ncl").tools.git in
            git | (import "contracts.ncl").coverage-item
        ''')
        self.assertEqual(export(probe), "TOOL@TOPIC:integration//git")
        index = self.design / "registry-ids.ncl"
        index.write_text('["TOOL@TOPIC:database//git"]')
        with self.assertRaisesRegex(ValueError, "Expected a registered course reference"):
            export(probe)
        probe.write_text(probe.read_text().replace(
            "git |", 'std.record.update "id" "TOOL@TOPIC:database//git" git |'
        ))
        with self.assertRaisesRegex(ValueError, "Expected a registered course reference"):
            export(probe)

    def test_stale_registry(self):
        self.output.write_text(self.output.read_text().replace("wiki.concepts.database", "wiki.concepts.unknown"))
        with self.assertRaisesRegex(ValueError, "Stale"):
            generate(self.design, check=True)
        self.assertIn("wiki.concepts.unknown", self.output.read_text())

    def test_stack_and_client(self):
        self.assertNotIn("operations", export(self.output))
        tools = export(self.output)["tools"]
        wiki = export(self.course / "wiki/registry.ncl")["tools"]
        compose = tools["docker-compose"]
        self.assertEqual(compose, wiki["containers/storage"]["docker-compose"])
        self.assertEqual(compose["id"], "TOOL@TOPIC:containers/storage//docker-compose")
        self.assertEqual(compose["key"], "docker-compose")
        self.assertEqual(compose["kind"], "tool")
        self.assertEqual(compose["title"], "Docker Compose")
        self.assertEqual(tools["fastapi"], wiki["backend"]["fastapi"])
        self.assertEqual(tools["postgresql"], wiki["database"]["postgresql"])
        self.assertEqual(tools["psql"], wiki["database"]["psql"])

    def test_lecture_and_nested_lab(self):
        generate(HELPERS.parent, check=True)
        lecture = export(HELPERS.parents[1] / "lectures/lecture-07/session.ncl")
        lab = self.course / "labs/lab-07/lab/probe.ncl"
        lab.parent.mkdir(parents=True)
        lab.write_text('let r = import "../../../design/registry.ncl" in r.concepts.composite-key.id\n')
        ref = export(lab)
        self.assertEqual(ref, "CONCEPT@TOPIC:database//composite-key")
        self.assertTrue(any(ref in activity["teaching"] for activity in lecture["activities"]))


if __name__ == "__main__":
    unittest.main()
