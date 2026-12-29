"""Run: python test_link_new_notes.py"""
import os, tempfile, time, unittest
from pathlib import Path

from link_new_notes import run


class LinkNewNotes(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.note("Home.md", "# Home\n")
        self.note("Product/Start here.md", "# Product\n")

    def note(self, name, text="text\n", age=3600):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
        os.utime(path, (time.time() - age,) * 2)

    def read(self, name):
        return (self.root / name).read_bytes().decode("utf-8")

    def test_uses_the_nearest_hub_and_prefers_an_index(self):
        self.note("Product/Research/Prices.md")
        self.note("Loose.md")
        self.note("Handoffs/Index.md", "# Handoffs\n")
        self.note("Handoffs/Start here.md", "[[Handoffs/Index]]\n")
        self.note("Handoffs/Done/Launch.md")
        run(self.root)
        self.assertEqual(self.read("Product/Start here.md"), "# Product\n\n## New notes\n\n- [[Product/Research/Prices|Prices]]\n")
        self.assertIn("[[Loose|Loose]]", self.read("Home.md"))
        self.assertIn("[[Handoffs/Done/Launch|Launch]]", self.read("Handoffs/Index.md"))

    def test_second_run_changes_nothing_and_later_notes_join_the_section(self):
        self.note("Product/A.md")
        run(self.root)
        self.assertEqual(run(self.root), [])
        self.note("Product/Start here.md", self.read("Product/Start here.md") + "\n## Later\n\nKeep.\n")
        self.note("Product/B.md")
        run(self.root)
        self.assertIn("- [[Product/A|A]]\n- [[Product/B|B]]\n\n## Later\n\nKeep.\n", self.read("Product/Start here.md"))

    def test_left_alone(self):
        self.note("Product/Fresh.md", age=60)
        self.note("Product/Empty.md", "")
        self.note("Product/Links out.md", "see [[Home]]\n")
        self.note("Product/Named.md")
        self.note("Product/Other.md", "| [[Named\\|x]] |\n")
        self.note(".claude/skills/x/SKILL.md")
        self.assertEqual(run(self.root), [])

    def test_waits_while_the_hub_is_being_edited(self):
        self.note("Product/Start here.md", "# Product\n", age=5)
        self.note("Product/A.md")
        self.assertEqual(run(self.root), [])

    def test_keeps_windows_line_endings(self):
        self.note("Home.md", "# Home\r\n")
        self.note("Loose.md")
        run(self.root)
        self.assertEqual(self.read("Home.md"), "# Home\r\n\r\n## New notes\r\n\r\n- [[Loose|Loose]]\r\n")


if __name__ == "__main__":
    unittest.main()
