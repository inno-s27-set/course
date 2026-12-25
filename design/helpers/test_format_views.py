"""Check the formatting applied before publishing or comparing generated pages."""
from pathlib import Path
import unittest

from format_views import format_pages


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
