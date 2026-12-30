"""Check the formatting applied before publishing or comparing generated pages."""
from pathlib import Path
import unittest
from unittest.mock import Mock

from format_views import format_pages

from .drift import reuse_formatting


def test_drift_reuse_requires_identical_batch_and_settings():
    renderer = Mock()
    formatter = renderer.format_pages
    formatter.return_value = {Path("a.md"): "formatted"}
    pages = {Path("a.md"): "a", Path("b.md"): "b"}
    with reuse_formatting(renderer):
        renderer.format_pages(pages).clear()
        assert renderer.format_pages(pages.copy()) == formatter.return_value
        formatter.assert_called_once_with(pages)
        renderer.format_pages(dict(reversed(pages.items())))
        renderer.format_pages(pages, mode="prettier")
        formatter.assert_called_with(pages, mode="prettier")
        pages[Path("a.md")] = "changed"
        renderer.format_pages(pages)
        renderer.format_pages({Path("c.md"): "changed", Path("b.md"): "b"})
        assert formatter.call_count == 5


class FormatViewsTests(unittest.TestCase):
    def test_whole_sentences_in_pages_with_the_same_filename(self):
        first = Path("PLAN-01/README.md")
        second = Path("PLAN-02/README.md")
        pages = format_pages({
            first: "A sentence wraps\nacross lines. Another follows.\n",
            second: "- Read the logs. Check the result.\n\n```text\nKeep. Together.\n```\n",
        })
        self.assertEqual(pages[first], "A sentence wraps across lines.\nAnother follows.\n")
        self.assertEqual(pages[second], "- Read the logs.\n  Check the result.\n\n```text\nKeep. Together.\n```\n")


if __name__ == "__main__":
    unittest.main()
