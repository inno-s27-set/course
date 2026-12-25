"""Apply the course's nix fmt pipeline before writing or checking views."""
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


def format_pages(pages, *, mode="markdown"):
    """Format a batch in isolation so even a failed check leaves the checkout alone."""
    root = Path(__file__).resolve().parents[2]
    package = subprocess.check_output(
        ["nix", "build", "--no-link", "--print-out-paths", ".#md-format"],
        cwd=root, text=True,
    ).strip()
    formatter = Path(package) / "bin/inno-md-format-treefmt"
    with TemporaryDirectory() as directory:
        files = {path: Path(directory) / f"{i}-{path.name}" for i, path in enumerate(pages)}
        for path, temp in files.items():
            temp.write_text(pages[path])
        result = subprocess.run(
            [formatter, mode, *(temp.name for temp in files.values())],
            cwd=directory, stdout=subprocess.PIPE, text=True,
        )
        if result.returncode:
            raise RuntimeError(f"Formatting failed for {list(pages)}\n{result.stdout}")
        return {path: temp.read_text() for path, temp in files.items()}


def format_page(path, page):
    mode = "markdown" if path.suffix == ".md" else "prettier"
    return format_pages({path: page}, mode=mode)[path]
