"""Run from anywhere: python3 -I book/.claude/skills/cover/test_cover.py"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cover  # noqa: E402

BRIEF = """---
title: "Hard & Fast Rules"
subtitle: 'How Experts Get Found and Chosen'
cover_author: Pat Lee, PhD
emphasis: "Experts"
accent: "#ff6600"
image: one lighthouse
trim: 5.5x8.5
empty:
---
# Cover Brief
"""


class Cover(unittest.TestCase):
    def test_props(self):
        p = cover.props(BRIEF)
        self.assertEqual(p["title"], "Hard & Fast Rules")
        self.assertEqual(p["subtitle"], "How Experts Get Found and Chosen")
        self.assertEqual(p["cover_author"], "Pat Lee, PhD")
        self.assertNotIn("empty", p)
        self.assertEqual(cover.props("# no properties"), {})

    def test_trim(self):
        self.assertEqual(cover.trim_of("6x9"), (6.0, 9.0))
        self.assertEqual(cover.trim_of(" 5.5 x 8.5 "), (5.5, 8.5))
        with self.assertRaises(SystemExit):
            cover.trim_of("A5")

    def test_counts(self):
        rows = cover.counts(cover.props(BRIEF))
        self.assertEqual([(r[0], r[2], r[3]) for r in rows],
                         [("Title", 4, 17), ("Subtitle", 6, 32), ("Author line", 3, 12)])

    def test_sheet(self):
        with tempfile.TemporaryDirectory() as d:
            book = Path(d)
            with self.assertRaises(SystemExit):     # no brief yet
                cover.sheet(book)
            (book / "Cover" / "Shelf").mkdir(parents=True)
            (book / "Cover" / "Concepts").mkdir()
            (book / "Cover" / "Cover Brief.md").write_text(BRIEF, encoding="utf-8")
            (book / "Cover" / "Shelf" / "Other Book.png").write_bytes(b"")
            (book / "Cover" / "Concepts" / "Concept A.jpg").write_bytes(b"")
            (book / "Cover" / "Concepts" / "notes.txt").write_text("not an image")
            with contextlib.redirect_stdout(io.StringIO()) as out:
                page = cover.sheet(book).read_text(encoding="utf-8")
            self.assertIn("Hard &amp; Fast Rules", page)                  # escaped, never raw
            self.assertIn('<span class="em">Experts</span>', page)
            self.assertIn("aspect-ratio:5.5/8.5", page)
            self.assertIn('src="Concepts/Concept%20A.jpg"', page)
            self.assertIn('src="Shelf/Other%20Book.png"', page)
            self.assertNotIn("notes.txt", page)
            self.assertEqual(page.count("<h2>Concept A</h2>"), 1)
            self.assertIn("1 concept(s) and 1 shelf cover(s)", out.getvalue())

    def test_specs(self):
        md = cover.specs(227, "cream", "6x9")
        self.assertIn("227 pages is odd", md)                       # counted as 228
        self.assertIn("0.570 in (228 pages x 0.0025 in", md)        # 228 x 0.0025
        self.assertIn("12.820 x 9.250 in", md)                      # 6+0.57+6+0.25, 9+0.25
        self.assertIn("Checked " + cover.CHECKED, md)
        self.assertNotIn("too thin", md)
        white = cover.specs(100, "white", "5.5x8.5")
        self.assertNotIn("is odd", white)
        self.assertIn("0.225 in (100 pages x 0.002252 in", white)
        self.assertEqual(cover.specs(60, "cream").count("too thin for spine text"), 1)   # KDP only
        self.assertEqual(cover.specs(40, "cream").count("too thin for spine text"), 2)   # both
        for bad in ((0, "cream"), (200, "glossy")):
            with self.assertRaises(SystemExit):
                cover.specs(*bad)


if __name__ == "__main__":
    unittest.main()
