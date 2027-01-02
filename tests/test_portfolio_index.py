"""Offline checks for the public case-study index.

Run from the repository root: python -m unittest discover -s tests
External URLs are intentionally skipped; these tests make no network requests.
"""

from collections import Counter
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
CASE_DIRS = (ROOT / "case-studies", ROOT / "projects")

# The portfolio uses inline Markdown links with unspaced destinations.
LINK = re.compile(r"\[[^\]\n]*\]\(([^)\s]+)\)")


def case_studies():
    return sorted(path for directory in CASE_DIRS for path in directory.glob("*.md"))


def local_destinations(markdown):
    for destination in LINK.findall(markdown):
        parsed = urlsplit(destination)
        if not parsed.scheme and not parsed.netloc:
            yield parsed


class PortfolioIndexTests(unittest.TestCase):
    def test_local_file_links_resolve(self):
        for document in [README, *case_studies()]:
            for link in local_destinations(document.read_text(encoding="utf-8")):
                if not link.path:
                    continue
                with self.subTest(document=document.relative_to(ROOT), link=link.path):
                    target = (document.parent / unquote(link.path)).resolve()
                    self.assertTrue(target.is_relative_to(ROOT), "Link leaves repository")
                    self.assertTrue(target.exists(), f"Missing target: {link.path}")

    def test_every_case_study_is_indexed_once(self):
        markdown = README.read_text(encoding="utf-8")
        sections = markdown.split("## Published work", 1)
        self.assertEqual(len(sections), 2, "Published work section missing")
        index = re.split(r"(?m)^## ", sections[1], maxsplit=1)[0]
        expected = {path.relative_to(ROOT).as_posix() for path in case_studies()}
        counts = Counter(
            unquote(link.path)
            for link in local_destinations(index)
            if unquote(link.path).startswith(("case-studies/", "projects/"))
        )
        self.assertTrue(expected, "No case studies found")
        self.assertEqual(counts, Counter({path: 1 for path in expected}))

    def test_browse_link_points_to_published_work_heading(self):
        markdown = README.read_text(encoding="utf-8")
        self.assertRegex(markdown, r"\]\(#published-work\)")
        self.assertRegex(markdown, r"(?m)^## Published work[ \t]*$")


if __name__ == "__main__":
    unittest.main()
