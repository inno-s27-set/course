"""Exercise the public fixture at the same paths as pinned private labs."""
import csv
from os.path import relpath
from pathlib import Path
import re
from shutil import copytree, which
import sqlite3
import subprocess
from tempfile import TemporaryDirectory
import unittest

from labs import load_lab, resolve
from plans import HELPERS, export_nickel, validate_activity
from render.render_lab_readmes import generate


class LabTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        directory = TemporaryDirectory()
        cls.addClassCleanup(directory.cleanup)
        cls.template = Path(directory.name)
        (cls.template / "design").symlink_to(HELPERS.parent, target_is_directory=True)
        (cls.template / "wiki").symlink_to(HELPERS.parents[1] / "wiki")
        lab = cls.template / "labs/lab-07"
        cls.fixture = HELPERS / "fixtures/lab-07"
        copytree(cls.fixture, lab)
        # The fixture lives under design/helpers/fixtures, while checkouts live under labs.
        for source in lab.rglob("*.ncl"):
            original = cls.fixture / source.relative_to(lab)
            old = relpath(HELPERS.parent, original.parent)
            new = relpath(cls.template / "design", source.parent)
            source.write_text(source.read_text().replace(f'import "{old}/', f'import "{new}/'))
        generate(lab)  # The copied fixture now has a labs/ source path.

    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        # Copy writable lab files while preserving the design and wiki links.
        self.course = copytree(self.template, Path(directory.name) / "course", symlinks=True)
        self.lab = self.course / "labs/lab-07"
        self.schedule = self.lab / "lab/lab.ncl"
        self.exercise = self.lab / "lab/exercises/exercise-03/exercise.ncl"

    def replace(self, path, old, new):
        source = path.read_text()
        self.assertIn(old, source)
        path.write_text(source.replace(old, new, 1))

    def test_private_instructions_render_without_sibling_labs(self):
        labs = HELPERS.parents[1] / "labs"
        self.assertTrue((labs / ".git").exists(), "Missing labs checkout")
        for week in range(1, 11):
            name = f"lab-{week:02}"
            with self.subTest(lab=name), TemporaryDirectory() as directory:
                root = Path(directory)
                (root / "design").symlink_to(HELPERS.parent, target_is_directory=True)
                (root / "wiki").symlink_to(HELPERS.parents[1] / "wiki")
                isolated = root / "labs" / name
                copytree(labs / name / "lab", isolated / "lab", symlinks=True)
                for page in ("README.md", "TA.md"):
                    (isolated / page).write_bytes((labs / name / page).read_bytes())
                for path in isolated.rglob("*"):
                    self.assertFalse(path.is_symlink(), path)
                generate(isolated, check=True)

    def test_checkpoint_keys_are_local_and_resolve_per_exercise(self):
        standalone = export_nickel(self.exercise)
        self.assertEqual(standalone["checkpoint"]["checks"][0]["id"], "observe")
        for number in ("01", "03"):
            ref = f"CHECK@LAB-07//EX-{number}//observe"
            self.assertEqual(resolve(self.course, ref)["id"], ref)

    def test_missing_checkpoint_blocks_promotion(self):
        source = self.exercise.read_text()
        self.exercise.write_text(source[:source.index("  checkpoint =")] + source[source.index("  student ="):])
        with self.assertRaisesRegex(ValueError, "checkpoint|checks-order"):
            export_nickel(self.exercise)
        with self.assertRaisesRegex(ValueError, "checkpoint|checks-order"):
            load_lab(self.lab)

    def test_checkpoint_contract(self):
        source = self.exercise.read_text()
        for old, new in [
            ('["observe"]', '[]'),
            ('["observe"]', '["observe", "observe"]'),
            ('["observe"]', '["unknown"]'),
            ('observe', 'BadKey'),
            ('prompt =', 'missing ='),
            ('"Which stored rows explain the result?"', '" "'),
            ('checkpoint = {', 'checkpoint = { eligible = false,'),
            ('checks.observe = {', 'checks.observe = { key = "other",'),
            ('prompt =', 'eligible = false, prompt ='),
            ('prompt =', 'id = "CHECK@LAB-07//EX-03//observe", prompt ='),
            ('prompt =', 'checkpoint = "inspect", prompt ='),
            ('checkpoint = {', 'checks = [], checkpoint = {'),
        ]:
            self.exercise.write_text(source.replace(old, new))
            for load in (lambda: export_nickel(self.exercise), lambda: load_lab(self.lab)):
                with self.subTest(new=new, load=load), self.assertRaises(ValueError):
                    load()

    def test_operation_support_and_private_follow_ups(self):
        index = load_lab(self.lab)
        legacy = index["EX@LAB-07//EX-01"]
        self.assertNotIn("guidance", legacy["activities"][0]["operations"][0])
        self.assertNotIn("follow-ups", legacy["checkpoint"]["checks"][0])
        for exercise in (export_nickel(self.exercise), index["EX@LAB-07//EX-03"]):
            predict, inspect = exercise["activities"]
            sketch, = predict["operations"]
            query, evidence = inspect["operations"]
            self.assertEqual([op["student-section"] for op in (sketch, query, evidence)],
                             [section["heading"] for section in exercise["student"]["sections"]])
            self.assertEqual(set(sketch["guidance"]), {"student"})
            self.assertEqual(set(sketch["troubleshooting"]), {"instructor"})
            self.assertEqual(set(query["guidance"]), {"student", "instructor"})
            self.assertEqual(set(query["troubleshooting"]), {"student"})
            self.assertEqual(set(evidence["guidance"]), {"instructor"})
            self.assertNotIn("troubleshooting", evidence)
            self.assertEqual(exercise["checkpoint"]["checks"][0]["follow-ups"],
                             ["What if Ana voted in another poll?", "Which columns distinguish those rows?"])

    def test_draft_can_skip_private_steps_and_unlinked_sections(self):
        source = self.exercise.read_text().replace("labs/exercise.ncl", "labs/draft.ncl")
        source = source.replace("minutes = 45,", "draft = true, minutes = 45,")
        source = source[:source.index("  instructor = { notes")] + "} | Exercise"
        self.exercise.write_text(source.replace('student-section = "Evidence",', ''))
        draft = load_lab(self.lab)["EX@LAB-07//EX-03"]
        private = draft["activities"][1]["operations"][1]
        self.assertNotIn("student-section", private)
        self.assertIn("instructor", private["guidance"])
        generate(self.lab)
        self.assertNotIn(private["action"], self.exercise.with_name("README.md").read_text())
        self.replace(self.exercise, 'student-section = "Verify"', 'student-section = "Missing"')
        with self.assertRaises(ValueError):
            load_lab(self.lab)

    def test_operation_support_contract(self):
        source = self.exercise.read_text()
        for old, new in [
            ('student-section = "Verify"', 'student-section = "Unknown"'),
            ('student-section = "Verify"', 'student-section = "Predict"'),
            ('["run-poll-query", "record-evidence"]', '["record-evidence", "run-poll-query"]'),
            ('["predict", "inspect"]', '["inspect", "predict"]'),
            ('guidance.student', 'guidance.staff'),
            ('troubleshooting.instructor', 'troubleshooting.other'),
            ('"Start with an empty table."', '" "'),
            ('follow-ups = [', 'follow-ups = [" ", '),
            ('["What if Ana voted in another poll?", "Which columns distinguish those rows?"]', '[]'),
        ]:
            with self.subTest(new=new):
                self.assertIn(old, source)
                self.exercise.write_text(source.replace(old, new, 1))
                with self.assertRaises(ValueError):
                    export_nickel(self.exercise)
                with self.assertRaises(ValueError):
                    load_lab(self.lab)

    def test_lab_operation_rejects_support(self):
        step = export_nickel(self.exercise)["activities"][0]
        step["operations"][0]["support"] = "Diagram."
        with self.assertRaisesRegex(ValueError, "Invalid operation at"):
            validate_activity(step, False, step["id"])
        self.replace(self.exercise, 'student-section = "Predict"', 'student-section = "Predict", support = "Diagram."')
        with self.assertRaises(ValueError):
            export_nickel(self.exercise)

    def test_lab_activity_rejects_lecture_fields(self):
        source = self.exercise.read_text()
        step = export_nickel(self.exercise)["activities"][0]
        for field in (
            'support = "Diagram."',
            'supplied = ["Script"]',
            'decisions = ["Which row?"]',
            'results = ["Two rows"]',
            'teaching = {}',
            'problem = { context = "Poll", observed = "A", expected = "B", stakes = "Wrong vote" }',
        ):
            with self.subTest(field=field):
                with self.assertRaisesRegex(ValueError, "Invalid lab activity fields"):
                    validate_activity({**step, field.split()[0]: None}, False, step["id"])
                self.exercise.write_text(source.replace("predict = {", "predict = { " + field + ",", 1))
                with self.assertRaises(ValueError):
                    export_nickel(self.exercise)

    def test_named_members_and_orders_are_required(self):
        source = self.exercise.read_text()
        for old, new in [
            ('activities-order = ["predict", "inspect"],', ''),
            ('checks-order = ["observe"],', ''),
            ('operations-order = ["compare"],', ''),
            ('operations-order = ["sketch-current-rows"],', ''),
            ('predict = {', 'predict = { unexpected = true,'),
            ('minutes = 15,', ''),
            ('minutes = 15,', 'minutes = "15",'),
            ('sketch-current-rows = {', 'sketch-current-rows = { unexpected = true,'),
            ('action = "Sketch the current rows.",', ''),
            ('action = "Sketch the current rows.",', 'action = false,'),
            ('operations.compare = {', 'operations.compare = { unexpected = true,'),
            ('action = "Compare the choices with the events.",', ''),
            ('action = "Compare the choices with the events.",', 'action = 1,'),
        ]:
            with self.subTest(old=old, new=new):
                self.assertIn(old, source)
                self.exercise.write_text(source.replace(old, new, 1))
                with self.assertRaises(ValueError):
                    export_nickel(self.exercise)

    def test_fixture_matches_checkout(self):
        self.assertEqual(load_lab(self.fixture), load_lab(self.lab))

    def test_schedule_qualifies_keys_and_preserves_operation_order(self):
        self.exercise.write_text(self.exercise.read_text().replace("run-poll-query", "observe")
                                 .replace("sketch-current-rows", "observe"))
        standalone = export_nickel(self.exercise, self.course / "design/labs/spec.ncl")
        self.assertNotIn("id", standalone)
        self.assertEqual(standalone["activities"][0]["operations"][0]["key"], "observe")

        schedule = self.schedule.read_text()
        self.schedule.write_text(schedule.replace("EX-03", "EX-05"))
        moved = load_lab(self.lab)["EX@LAB-07//EX-05"]
        self.assertEqual(moved["key"], "EX-05")
        self.assertEqual(moved["activities"][0]["id"], "ACT@LAB-07//EX-05//predict")
        self.schedule.write_text(schedule)

        operation = '%s = { action = "Look.", result = "Rows.", role = "guided", requires = {}, practises = {} }'
        source = self.exercise.read_text()
        for keys in (["first", "second"], ["second", "first"], ["first", "first"]):
            ops = ", ".join(operation % key for key in ("first", "second"))
            order = f'["{keys[0]}", "{keys[1]}", "observe"]'
            self.exercise.write_text(source.replace('operations-order = ["observe"]', f'operations-order = {order}', 1)
                                     .replace("operations = {", f"operations = {{{ops},", 1))
            if keys[0] == keys[1]:
                with self.assertRaisesRegex(ValueError, "contract"):
                    load_lab(self.lab)
                continue
            index = load_lab(self.lab)
            step = index["ACT@LAB-07//EX-03//predict"]
            self.assertEqual([op["id"] for op in step["operations"]],
                             [f"OP@LAB-07//EX-03//ACT:predict//{key}" for key in [*keys, "observe"]])
            self.assertEqual(index["ACT@LAB-07//EX-03//inspect"]["operations"][0]["id"],
                             "OP@LAB-07//EX-03//ACT:inspect//observe")

    def test_invalid_lab_directory(self):
        for name in ("lab-7", "LAB-07", "lab-aa", "lab-007"):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, "Invalid lab directory"):
                load_lab(self.lab.with_name(name))

    def test_shared_intro_and_release(self):
        self.replace(self.schedule, "Ana changes her vote", "Ben changes his vote")
        release = self.course / "release"
        with self.assertRaisesRegex(ValueError, "Stale"):
            generate(self.lab, release=release)
        generate(self.lab)
        generate(self.lab, release=release)
        for page in (self.lab / "README.md", self.lab / "TA.md", release / "README.md"):
            self.assertIn("# Lab 07\n\nBen changes his vote", page.read_text())
        self.replace(self.schedule, "Ben changes his vote", "[Answer](TA.md)")
        with self.assertRaisesRegex(ValueError, "Private file reference"):
            generate(self.lab)

    def test_two_lab_directories_and_reordering(self):
        other = self.course / "labs/lab-08"
        copytree(self.lab, other)
        self.replace(other / self.exercise.relative_to(self.lab), "Sketch the final", "Draw the final")
        ref = "ACT@LAB-07//EX-03//predict"
        before = resolve(self.course, ref)
        self.assertEqual(before["task"], "Sketch the final rows.")
        self.assertEqual(resolve(self.course, "ACT@LAB-08//EX-03//predict")["task"], "Draw the final rows.")
        lines = self.schedule.read_text().splitlines(keepends=True)
        entries = [line for line in lines if "EX-" in line]
        self.replace(self.schedule, "".join(entries), "".join(reversed(entries)))
        self.assertEqual(list(load_lab(self.lab)["LAB-07"]["exercises"]), ["EX-01", "EX-03"])
        self.replace(self.exercise, "Check the stored votes", "Read the rows")
        self.assertEqual(resolve(self.course, ref), before)
        with self.assertRaisesRegex(ValueError, "Unknown lab reference"):
            resolve(self.course, "ACT@LAB-07//EX-03//missing")

    def test_separate_tools_requirements_and_estimates(self):
        index = load_lab(self.lab)
        lab = index["LAB-07"]
        exercise = index["EX@LAB-07//EX-03"]
        self.assertFalse({"environment", "stack", "software-requirements"} & lab.keys())
        self.assertFalse({"requires", "capabilities"} & exercise.keys())
        query, record = index["ACT@LAB-07//EX-03//inspect"]["operations"]
        self.assertEqual(query["practises"]["levels"], ["LVL@CMP:inspect-stored-state//query-psql/basic"])
        self.assertNotIn("tools", query)
        self.assertNotIn("tools", record)
        self.assertEqual(index["ACT@LAB-07//EX-01//orient"]["minutes"], 5)
        self.assertEqual(sum(a["minutes"] for a in exercise["activities"]), 45)
        self.assertEqual(exercise["minutes"], 45)
        self.assertEqual(set(exercise["student"]), {"title", "sections"})
        self.assertEqual(set(exercise["instructor"]), {"notes"})

    def test_draft_has_own_budget_and_cannot_be_released(self):
        entry = 'EX-02 = import "exercises/exercise-02/exercise.ncl", '
        self.replace(self.schedule, "EX-03", entry + "EX-03")
        for number in ("02", "03"):
            spec = self.exercise.parent.parent / f"exercise-{number}/exercise.ncl"
            spec.parent.mkdir(exist_ok=True)
            spec.write_text(f'''{{ draft = true, minutes = {20 if number == "02" else 25}, student = {{
              title = "Draft {number}", sections = [{{heading = "Try", text = "Predict."}}],
            }} }}''')
        generate(self.lab)
        generate(self.lab, check=True)
        self.assertIn("Incomplete checkpoint", self.exercise.with_name("TA.md").read_text())
        self.assertIn("Incomplete checkpoint", (self.lab / "TA.md").read_text())
        self.assertEqual(self.exercise.with_name("README.md").read_text(),
                         "<!--\nThis file is generated. Do not edit it directly.\n"
                         "Edit labs/lab-07/lab/exercises/exercise-03/exercise.ncl or its imports instead.\n"
                         "Regenerate with render_lab_readmes.py.\n-->\n\n# Draft 03\n\n## Try\n\nPredict.\n\n"
                         "## Exercise checkpoint\n\nIncomplete checkpoint.\nThis draft has no questions yet.\n")
        release = self.course / "release"
        with self.assertRaisesRegex(ValueError, "Cannot release draft"):
            generate(self.lab, release=release)
        self.assertFalse(release.exists())
        self.replace(self.schedule, entry, "")
        self.replace(self.exercise, "minutes = 25", "minutes = 45")
        with self.assertRaisesRegex(ValueError, "Unscheduled exercise"):
            generate(self.lab)

    def test_swapped_imports_cannot_overwrite_student_pages(self):
        schedule = self.schedule.read_text()
        self.schedule.write_text(schedule.replace("exercise-01", "placeholder")
                                 .replace("exercise-03", "exercise-01")
                                 .replace("placeholder", "exercise-03"))
        page = self.exercise.with_name("README.md")
        before = page.read_bytes()
        with self.assertRaisesRegex(ValueError, "exercise-01.*does not match"):
            generate(self.lab)
        self.assertEqual(page.read_bytes(), before)

    def test_schedule_rejects_local_exercise_id_bypassing_derivation(self):
        self.replace(self.exercise, "minutes = 45", 'id = "EX-03", minutes = 45')
        with self.assertRaisesRegex(ValueError, "merge"):
            export_nickel(self.schedule)

    def test_operation_must_belong_to_its_activity(self):
        self.replace(self.exercise, 'run-poll-query = {',
                     'run-poll-query = { id = "OP@LAB-07//EX-03//ACT:predict//run-poll-query",')
        with self.assertRaisesRegex(ValueError, "contract"):
            load_lab(self.lab)

    def test_guide_order_and_privacy(self):
        guide = self.exercise.with_name("TA.md").read_text()
        public = self.exercise.with_name("README.md").read_text()
        shared = ["Start with an empty table", "Predict the current", "Check which database",
                  "In psql run", "If no rows appear", "Submit your predicted", "Which stored rows"]
        private = ["Ana has B and Ben has A.", "If they keep both", "Ask for the prediction",
                   "The stored votes match", "Leave the explanation", "The explanation accounts",
                   "Use the supplied example", "Match voter keys", "Compare the two events",
                   "What if Ana voted", "Which columns distinguish", "does not test concurrent"]
        for page in (public, guide):
            self.assertEqual(sorted(page.index(t) for t in shared), [page.index(t) for t in shared])
            self.assertTrue(page.rstrip().endswith("to the autochecker."))
        positions = [guide.index(t) for t in private]
        self.assertEqual(positions, sorted(positions))
        self.assertLess(positions[2], guide.index("In psql run"))
        self.assertLess(guide.index("In psql run"), positions[3])
        self.assertIn("> [!NOTE]\n> **TA · Guidance**", guide)
        for marker in private + ["TA.md", "TA ·"]:
            self.assertNotIn(marker, public)
        self.replace(self.exercise, "autochecker-eligible = true", "autochecker-eligible = false")
        generate(self.lab)
        for page in self.lab.rglob("*.md"):
            self.assertNotIn("autochecker", page.read_text())

    def test_lab_navigation_and_drift(self):
        guide = (self.lab / "TA.md").read_text()
        self.assertIn("170 minutes total", guide)
        self.assertIn("80 minutes for the shared routine", guide)
        self.assertIn("25 minutes for peer review", guide)
        self.assertEqual(guide.count("45 min"), 2)
        self.assertLess(guide.index("exercise-01"), guide.index("exercise-03"))
        self.assertEqual(guide.count("TA.md#exercise-checkpoint"), 2)
        for page in self.lab.rglob("*.md"):
            if page.name == "README.md":
                self.assertNotIn("TA.md", page.read_text())
            for link in re.findall(r"\]\(([^)]+)\)", page.read_text()):
                target, _, anchor = link.partition("#")
                destination = page.parent / target
                self.assertTrue(destination.is_file(), link)
                if anchor:
                    self.assertEqual(anchor, "exercise-checkpoint")
                    self.assertIn("## Exercise checkpoint", destination.read_text())
        for page in (self.lab / "README.md", self.lab / "TA.md", self.exercise.with_name("TA.md")):
            original = page.read_bytes()
            page.write_text("out of date")
            with self.assertRaisesRegex(ValueError, "Stale"):
                generate(self.lab, check=True)
            with self.assertRaisesRegex(ValueError, "Stale"):
                generate(self.lab, release=self.course / "release")
            self.assertFalse((self.course / "release").exists())
            page.write_bytes(original)

    def test_included_markdown_cannot_link_to_a_guide_or_copy_its_callouts(self):
        release = self.course / "release"
        path = Path("lab/help.md")
        for body in ("[Answers](../TA.md#help)", self.exercise.with_name("TA.md").read_text().split("-->")[1]):
            (self.lab / path).write_text(body)
            with self.assertRaisesRegex(ValueError, "Private file reference"):
                generate(self.lab, release=release, include=[path])
            self.assertFalse(release.exists())

    def test_private_link_in_student_source(self):
        self.replace(self.exercise, "Predict the current", "[Guide](TA.md) Predict the current")
        with self.assertRaisesRegex(ValueError, "Private file reference"):
            generate(self.lab)

    def test_readme_drift(self):
        generate(self.lab, check=True)
        page = self.exercise.with_name("README.md")
        expected = page.read_bytes()
        page.unlink()
        with self.assertRaisesRegex(ValueError, "Stale .*exercise-03"):
            generate(self.lab, check=True)
        generate(self.lab)
        self.assertEqual(page.read_bytes(), expected)
        self.replace(self.exercise, "Predict the current", "Sketch the current")
        release = self.course / "release"
        with self.assertRaisesRegex(ValueError, "Stale .*exercise-03"):
            generate(self.lab, release=release)
        self.assertFalse(release.exists())
        self.assertEqual(page.read_bytes(), expected)
        generate(self.lab)
        self.assertIn("Sketch the current", page.read_text())
        generate(self.lab, check=True)

    def test_student_release(self):
        exercises = Path("lab/exercises")
        trace = exercises / "exercise-01"
        query = exercises / "exercise-03"
        for name in ("answers.md", "rubric.md", "notes.txt"):
            (self.lab / query / name).write_text("Staff only")
        release = self.course / "release"
        generate(self.lab, release=release, include=[trace / "events.csv"])
        self.assertEqual({p.relative_to(release) for p in release.rglob("*") if p.is_file()},
                         {Path("README.md"), trace / "README.md", trace / "events.csv", query / "README.md"})

        for path in release.rglob("*.md"):
            for marker in ("TA.md", "TA ·", ".ncl", "Ask for the prediction", "Acceptable answer"):
                self.assertNotIn(marker, path.read_text())
        self.assertIn("autochecker", (release / query / "README.md").read_text())

        # Remove access to the course imports and expose only the documented command.
        (self.course / "design").unlink()
        commands = self.course / "bin"
        commands.mkdir()
        (commands / "cat").symlink_to(which("cat"))
        prompt = (release / trace / "README.md").read_text()
        self.assertIn("Give the final counts.", prompt)
        self.assertIn("[event list](events.csv)", prompt)
        self.assertIn("`cat events.csv`", prompt)
        result = subprocess.run(["cat", "events.csv"], cwd=release / trace,
                                env={"PATH": str(commands)}, check=True, capture_output=True)
        self.assertEqual(result.stdout, (release / trace / "events.csv").read_bytes())
        self.assertIn(b"7,Ana,B", result.stdout)

        page = (release / query / "README.md").read_text()
        self.assertEqual(re.findall(r"^## (.*)$", page, re.M), ["Predict", "Verify", "Evidence", "Exercise checkpoint"])
        self.assertEqual(page.count("Which stored rows explain the result?"), 1)
        self.assertNotIn("Match voter keys to their current choices.", page)
        self.assertNotIn("Use the supplied example.", page)
        self.assertIn("Predict the current rows for poll 7.", page)
        self.assertIn("`SELECT voter, choice FROM votes WHERE poll_id = 7;`", page)
        self.assertIn("Submit your predicted rows and the query output", page)
        # Replay the released events to smoke-test the portable SELECT without a server.
        database = sqlite3.connect(":memory:")
        self.addCleanup(database.close)
        database.execute("CREATE TABLE votes (poll_id INTEGER, voter, choice, PRIMARY KEY (poll_id, voter))")
        events = csv.reader(result.stdout.decode().splitlines())
        next(events)
        database.executemany("INSERT OR REPLACE INTO votes VALUES (?, ?, ?)", events)
        sql, = re.findall(r"`(SELECT [^`]+)`", page)
        self.assertCountEqual(database.execute(sql), [("Ana", "B"), ("Ben", "A")])

        for private in ("What if Ana voted", "Leave the explanation", "Ask for the prediction",
                        "If they keep both choices", "Record the comparison.", "Ana has only B", "Identify the row replaced", "Discuss the overwritten",
                        "CONCEPT@TOPIC:database//composite-key", "exercise.ncl"):
            self.assertNotIn(private, page)

    def test_release_rejects_private_paths(self):
        release = self.course / "release"
        (self.lab / "alias").symlink_to(self.exercise)
        nested = Path("lab/exercises/exercise-03/extra/ta.MD")
        (self.lab / nested).parent.mkdir()
        (self.lab / nested).write_text("Private")
        for path in (Path("TA.md"), Path("lab/exercises/exercise-03/TA.md"), nested, Path("alias"), Path("lab/lab.ncl"), Path("lab/exercises"), Path("../lab-07/alias")):
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "regular student file"):
                generate(self.lab, release=release, include=[path])
            self.assertFalse(release.exists())

    def test_invalid_sources(self):
        for path, old, new, error in [
            (self.schedule, "intro =", 'id = "LAB-07", intro =', "contract"),
            (self.schedule, "intro =", 'id = "LAB-08", intro =', "contract"),
            (self.schedule, "intro =", 'overview = { title = "Lab", purpose = "Why" }, intro =', "contract"),
            (self.schedule, "intro =", "missing =", "contract"),
            (self.schedule, "exercise-01", "exercise-02", "exercise-02"),
            (self.schedule, "EX-01", "orient", "contract"),
            (self.schedule, "170", "169", "allocated 170 of 169"),
            (self.schedule, "170", "170, routine-minutes = 80", "contract"),
            (self.exercise, "minutes = 45", "minutes = 46", "exercise budget"),
            (self.exercise, "minutes = 45", "minutes = 0", "contract"),
            (self.exercise, 'requires = ["predict"]', 'requires = ["ACT@LAB-07//EX-01//trace"]', "out-of-order"),
            (self.schedule, "intro =", 'environment = "Local", intro =', "contract"),
            (self.schedule, "intro =", "stack = [], intro =", "contract"),
            (self.schedule, "intro =", 'software-requirements = ["Local"], intro =', "contract"),
            (self.exercise, 'minutes = 45', 'key = "EX-04", minutes = 45', "merge"),
            (self.exercise, 'minutes = 45', 'id = "EX@LAB-07//EX-04", minutes = 45', "merge"),
            (self.exercise, 'minutes = 45', 'id = "EX-04", minutes = 45', "merge"),
            (self.exercise, '["predict", "inspect"]', '["predict", "predict"]', "contract"),
            (self.exercise, 'requires = ["predict"]', 'requires = ["later"]', "later"),
            (self.exercise, 'guidance = "guided"', 'guidance = "guided", assesses = ["absent"]', "contract"),
            (self.exercise, "r.competencies.inspect-stored-state.indicators.query-psql.levels.basic", '"LVL@CMP:inspect-stored-state//unknown/basic"', "LVL@CMP:inspect-stored-state//unknown/basic"),
            (self.exercise, "r.competencies.inspect-stored-state.indicators.query-psql.levels.basic", "r.concepts.composite-key", "contract"),
            (self.exercise, 'requires = {}', 'requires = { knowledge.apply = ["OP@LAB-07//EX-03//ACT:inspect//missing"] }', "contract"),
            (self.exercise, 'requires = {}', 'requires = { competencies = ["CMP:missing"] }', "CMP:missing"),
            (self.exercise, 'practises = {}', 'practises = { knowledge.apply = [r.concepts.composite-key, r.concepts.composite-key] }', "contract"),
            (self.exercise, "minutes = 15", "minutes = -1", "contract"),
        ]:
            with self.subTest(old=old, new=new):
                source = path.read_text()
                try:
                    self.replace(path, old, new)
                    with self.assertRaisesRegex(ValueError, error):
                        load_lab(self.lab)
                finally:
                    path.write_text(source)


if __name__ == "__main__":
    unittest.main()
