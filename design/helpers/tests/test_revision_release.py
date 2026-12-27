"""Replay the published Lab 2 files in a disposable repository."""

from contextlib import contextmanager
from pathlib import Path
import subprocess
import sys

from plans import HELPERS
from render.render_lab_readmes import generate


def test_revision_release(tmp_path):
    release = tmp_path / "lab02"
    patch = Path("lab/exercises/exercise-02/change.patch")
    generate(HELPERS.parents[1] / "labs/lab-02", release=release, include=[
        Path(name) for name in ("README.md", "polls.py", "check.py", "lab.py",
                                ".github/workflows/tally.yml", patch)
    ])

    def run(*args):
        return subprocess.run(args, cwd=release, capture_output=True, text=True,
                              check=True, timeout=10).stdout.strip()

    def git(*args):
        return run("git", *args)

    def commit(message):
        git("commit", "-qm", message)
        return git("rev-parse", "HEAD")

    def check_push(branch, revision):
        workflow = (release / ".github/workflows/tally.yml").read_text()
        assert "on: push" in workflow
        commands = workflow.split("run: |", 1)[1]
        log = run("env", "GITHUB_EVENT_NAME=push", f"GITHUB_REF=refs/heads/{branch}",
                  "GITHUB_RUN_ID=42", "bash", "-e", "-c", commands)
        assert log.splitlines() == [
            f"event=push ref=refs/heads/{branch} run=42", revision, "Poll 17 A=0 B=1",
        ]

    @contextmanager
    def serve(revision):
        with subprocess.Popen([sys.executable, "lab.py", "deploy", revision, "--port", "0"],
                              cwd=release, stdout=subprocess.PIPE, text=True) as server:
            try:
                line = server.stdout.readline()
                assert line.startswith(f"Serving {revision} on ")
                yield f"http://127.0.0.1:{int(line.split()[-1])}"
            finally:
                server.terminate()

    def check(url, revision, stale=False):
        result = run(sys.executable, "lab.py", "probe", url)
        expected = [f"Build {revision}"]
        for label in (17, 18):
            poll = 18 if stale else label
            counts = "A=0 B=1" if poll == 17 else "A=1 B=0"
            expected.append(f"{label} -> /results/{poll} -> Build {revision} Poll {poll} {counts}")
        assert result.splitlines() == expected

    git("init", "-q", "-b", "main")
    git("config", "user.name", "Lab 2")
    git("config", "user.email", "student@example.org")
    git("config", "commit.gpgsign", "false")
    git("add", ".")
    baseline = commit("Working links")
    with serve(baseline) as url:
        check(url, baseline)
    git("apply", "--index", patch)
    fault = commit("Change destination")
    assert run(sys.executable, "-B", "check.py") == "Poll 17 A=0 B=1"
    with serve(fault) as url:
        check(url, fault, stale=True)
        git("switch", "-c", "fix-links")
        git("apply", "--reverse", "--index", patch)
        head = commit("Restore destination")
        check_push("fix-links", head)
        git("switch", "main")
        git("merge", "--no-ff", "-m", "Merge correction", "fix-links")
        merge = git("rev-parse", "HEAD")
        assert merge != head
        assert git("diff", head, merge) == git("diff", baseline, merge) == ""
        check_push("main", merge)
        check(url, fault, stale=True)
    with serve(merge) as url:
        check(url, merge)
    with serve(fault) as url:
        check(url, fault, stale=True)
    assert git("status", "--short") == ""
