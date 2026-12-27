"""Exercise the student release without importing the instructor checkout."""

from pathlib import Path
import subprocess
import sys

from plans import HELPERS
from render.render_lab_readmes import generate


def test_tally_release(tmp_path):
    release = tmp_path / "student"
    patch = Path("lab/exercises/exercise-03/change.patch")
    generate(HELPERS.parents[1] / "labs/lab-01", release=release,
             include=[Path(name) for name in ("README.md", "flake.nix", "flake.lock", "tally.py", patch)])

    def run(*args, check=True):
        return subprocess.run(args, cwd=release, capture_output=True, text=True, check=check)

    def tally(case, expected):
        result = run(sys.executable, "tally.py", case)
        assert result.stdout == f"poll-17 {expected}\n"
        assert result.stderr == ""

    run("git", "init", "-q")
    run("git", "add", "tally.py")
    original = (release / "tally.py").read_bytes()
    first = "Ana=A A=1 B=0"
    switch = "Ana=B A=0 B=1"
    tally("first", first)
    tally("switch", switch)
    missing = run(sys.executable, "missing.py", "switch", check=False)
    assert missing.returncode == 2
    assert missing.stdout == ""
    assert "missing.py" in missing.stderr

    run("git", "apply", "--index", patch)
    tally("first", first)
    tally("switch", first)
    run("git", "apply", "--reverse", "--index", patch)
    assert (release / "tally.py").read_bytes() == original
    tally("switch", switch)
