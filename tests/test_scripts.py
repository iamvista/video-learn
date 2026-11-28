import os
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import append_log  # noqa: E402
import skill_index  # noqa: E402


class SkillIndexTest(unittest.TestCase):
    def write(self, root, name, body):
        d = root / name
        d.mkdir(parents=True)
        (d / "SKILL.md").write_text(body)

    def test_parses_normal_and_glued_frontmatter(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            self.write(root, "a", "---\nname: alpha\ndescription: Use when framing a frame.\n---\nbody")
            self.write(root, "b", '---\nname: beta\ndescription: "看影片的畫面"---\nbody')
            seen = skill_index.collect([root])
            self.assertEqual(seen["alpha"][0], "Use when framing a frame.")
            self.assertEqual(seen["beta"][0], "看影片的畫面")

    def test_keyword_matching(self):
        self.assertTrue(skill_index.keyword_pattern("frame").search("a frame here"))
        self.assertFalse(skill_index.keyword_pattern("frame").search("a framework"))
        self.assertTrue(skill_index.keyword_pattern("畫面").search("看影片的畫面內容"))

    def test_first_root_wins(self):
        with tempfile.TemporaryDirectory() as t1, tempfile.TemporaryDirectory() as t2:
            self.write(pathlib.Path(t1), "x", "---\nname: same\ndescription: first\n---\n")
            self.write(pathlib.Path(t2), "x", "---\nname: same\ndescription: second\n---\n")
            seen = skill_index.collect([pathlib.Path(t1), pathlib.Path(t2)])
            self.assertEqual(seen["same"][0], "first")


class AppendLogTest(unittest.TestCase):
    def test_append_then_skip_duplicate(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "sub" / "LEARNING-LOG.md"
            entry = "### 2026-01-01 Demo\nhttps://example.com/v1\n- Already have: 2"
            self.assertEqual(append_log.append(entry, "https://example.com/v1", path), "ok")
            self.assertEqual(append_log.append(entry, "https://example.com/v1", path), "skipped")
            text = path.read_text()
            self.assertEqual(text.count("https://example.com/v1"), 1)
            self.assertTrue(text.startswith("# Learning log"))

    def test_log_path_respects_env(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["VIDEO_LEARN_HOME"] = tmp
            try:
                self.assertEqual(append_log.log_path(), pathlib.Path(tmp) / "LEARNING-LOG.md")
            finally:
                del os.environ["VIDEO_LEARN_HOME"]


if __name__ == "__main__":
    unittest.main()
