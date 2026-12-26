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
from plans import HELPERS
from render.render_lab_readmes import generate


class LabTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.course = Path(directory.name)
        (self.course / "design").symlink_to(HELPERS.parent, target_is_directory=True)
        (self.course / "wiki").symlink_to(HELPERS.parents[1] / "wiki")
        self.lab = self.course / "labs/lab-07"
        self.fixture = HELPERS / "fixtures/lab-07"
        copytree(self.fixture, self.lab)
        # The fixture lives under design/helpers/fixtures, while checkouts live under labs.
        for source in self.lab.rglob("*.ncl"):
            original = self.fixture / source.relative_to(self.lab)
            old = relpath(HELPERS.parent, original.parent)
            new = relpath(self.course / "design", source.parent)
            source.write_text(source.read_text().replace(f'import "{old}/', f'import "{new}/'))
        generate(self.lab)  # The copied fixture now has a labs/ source path.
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
                for path in isolated.rglob("*"):
                    self.assertFalse(path.is_symlink(), path)
                generate(isolated, check=True)

    def test_checkpoint_must_belong_to_its_exercise(self):
        self.replace(self.exercise, 'id = "EX@LAB-07//EX-03",', """
          id = "EX@LAB-07//EX-03",
          checks = [{
            id = "observe", kind = "Practice", checkpoint = "missing",
            outcomes = ["OUT-01"], evidence = "Show the row.", limit = "Guided.",
          }],""")
        with self.assertRaisesRegex(ValueError, "EX@LAB-07//EX-03.*missing"):
            load_lab(self.lab)

    def test_fixture_matches_checkout(self):
        self.assertEqual(load_lab(self.fixture), load_lab(self.lab))

    def test_two_lab_directories_and_reordering(self):
        other = self.course / "labs/lab-08"
        copytree(self.lab, other)
        self.replace(other / "lab/lab.ncl", "LAB-07", "LAB-08")
        for path in other.rglob("exercise.ncl"):
            path.write_text(path.read_text().replace("EX@LAB-07", "EX@LAB-08"))
        with self.assertRaisesRegex(ValueError, "PLAN-08.*PLAN-07"):
            load_lab(other)
        for path in other.rglob("exercise.ncl"):
            path.write_text(re.sub(r"r\.outcomes\.plan_07\.[a-z_]+", '"OUT-01"', path.read_text()))
        self.replace(other / self.exercise.relative_to(self.lab), "Sketch the final", "Draw the final")
        ref = "ACT@LAB-07//EX-03//predict"
        before = resolve(self.course, ref)
        self.assertEqual(before["task"], "Sketch the final rows.")
        self.assertEqual(resolve(self.course, "ACT@LAB-08//EX-03//predict")["task"], "Draw the final rows.")
        lines = self.schedule.read_text().splitlines(keepends=True)
        entries = [line for line in lines if '"EX-' in line]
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
        self.assertEqual(lab["stack"], ["TOOL@TOPIC:backend//fastapi", "TOOL@TOPIC:database//postgresql"])
        self.assertEqual(exercise["requires"], ["CONCEPT@TOPIC:database//composite_key"])
        self.assertEqual(index["ACT@LAB-07//EX-03//inspect"]["operations"][0]["tools"], ["TOOL@TOPIC:database//psql"])
        self.assertEqual(index["ACT@LAB-07//EX-01//orient"]["minutes"], 5)
        self.assertEqual(sum(a["minutes"] for a in exercise["activities"]), 45)
        self.assertEqual(exercise["minutes"], 45)
        self.assertEqual(set(exercise["student"]), {"title", "sections"})
        self.assertTrue(exercise["instructor"]["evidence"])

    def test_draft_has_own_budget_and_cannot_be_released(self):
        entry = '"EX-02" = import "exercises/exercise-02/exercise.ncl", '
        self.replace(self.schedule, '"EX-03"', entry + '"EX-03"')
        for number in ("02", "03"):
            spec = self.exercise.parent.parent / f"exercise-{number}/exercise.ncl"
            spec.parent.mkdir(exist_ok=True)
            spec.write_text(f'''{{ id = "EX-{number}", draft = true, minutes = {20 if number == "02" else 25}, student = {{
              title = "Draft {number}", sections = [{{heading = "Try", text = "Predict."}}],
            }} }}''')
        generate(self.lab)
        generate(self.lab, check=True)
        self.assertEqual(self.exercise.with_name("README.md").read_text(),
                         "<!--\nThis file is generated. Do not edit it directly.\n"
                         "Edit labs/lab-07/lab/exercises/exercise-03/exercise.ncl or its imports instead.\n"
                         "Regenerate with render_lab_readmes.py.\n-->\n\n# Draft 03\n\n## Try\n\nPredict.\n")
        release = self.course / "release"
        with self.assertRaisesRegex(ValueError, "Cannot release draft"):
            generate(self.lab, release=release)
        self.assertFalse(release.exists())
        self.replace(self.schedule, entry, "")
        self.replace(self.exercise, "minutes = 25", "minutes = 45")
        with self.assertRaisesRegex(ValueError, "Unscheduled exercise"):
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
                         {trace / "README.md", trace / "events.csv", query / "README.md"})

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
        self.assertEqual(re.findall(r"^## (.*)$", page, re.M), ["Predict", "Verify", "Evidence"])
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

        for private in ("Ana has only B", "Identify the row replaced", "Discuss the overwritten",
                        "Supply a read-only connection", "CONCEPT@TOPIC:database//composite_key", "exercise.ncl"):
            self.assertNotIn(private, page)

    def test_release_rejects_private_paths(self):
        release = self.course / "release"
        (self.lab / "alias").symlink_to(self.exercise)
        for path in (Path("alias"), Path("lab/lab.ncl"), Path("lab/exercises"), Path("../lab-07/alias")):
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "regular student file"):
                generate(self.lab, release=release, include=[path])
            self.assertFalse(release.exists())

    def test_invalid_sources(self):
        for path, old, new, error in [
            (self.schedule, "LAB-07", "LAB-08", "unexpected lab ID"),
            (self.schedule, "exercise-01", "exercise-02", "exercise-02"),
            (self.schedule, "EX-01", "EX-02", "expected EX-02, found EX@LAB-07//EX-01"),
            (self.schedule, "EX-01", "orient", "expected orient"),
            (self.schedule, "170", "169", "allocated 170 of 169"),
            (self.exercise, "minutes = 45", "minutes = 46", "exercise budget"),
            (self.exercise, "minutes = 45", "minutes = 0", "contract"),
            (self.exercise, 'requires = ["predict"]', 'requires = ["ACT@LAB-07//EX-01//trace"]', "out-of-order"),
            (self.schedule, "r.tools.fastapi", '"TOOL@TOPIC:database//unknown"', "TOOL@TOPIC:database//unknown"),
            (self.exercise, 'key = "EX-03"', 'key = "EX-04"', "expected EX-03"),
            (self.exercise, 'id = "EX@LAB-07//EX-03"', 'id = "EX@LAB-07//EX-04"', "expected EX@LAB-07//EX-03"),
            (self.exercise, 'id = "EX@LAB-07//EX-03"', 'id = "EX-04"', "Invalid exercise key"),
            (self.exercise, 'id = "inspect"', 'id = "predict"', "Duplicate ID"),
            (self.exercise, 'requires = ["predict"]', 'requires = ["later"]', "later"),
            (self.exercise, 'outcomes = [r.outcomes.plan_07.distinguish_faults]', 'outcomes = ["absent"]', "contract"),
            (self.exercise, "requires = [concept]", 'requires = ["CONCEPT@database//composite_key"]', "contract"),
            (self.exercise, "requires = [concept]", 'requires = ["CONCEPT@TOPIC:database//unknown"]', "CONCEPT@TOPIC:database//unknown"),
            (self.exercise, "requires = [concept]", "requires = [r.tools.fastapi]", "contract"),
            (self.exercise, "r.tools.psql", '"TOOL@TOPIC:database//unknown"', "TOOL@TOPIC:database//unknown"),
            (self.exercise, "r.tools.psql", "concept", "contract"),
            (self.exercise, 'role = "guided"', 'role = "guided", requires = ["OP@LAB-07//EX-03//ACT:inspect//missing"]', "contract"),
            (self.exercise, 'role = "guided"', 'role = "guided", requires = ["CMP:missing"]', "CMP:missing"),
            (self.exercise, 'role = "guided"', 'role = "guided", practises = [concept, concept]', "contract"),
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
