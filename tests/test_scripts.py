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

    def test_parses_block_scalar_description(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            self.write(root, "c", "---\nname: gamma\ndescription: |\n  Use when testing.\n  Second line.\n---\n")
            self.write(root, "d", "---\nname: delta\ndescription: >-\n  Folded text.\n---\n")
            seen = skill_index.collect([root])
            self.assertEqual(seen["gamma"][0], "Use when testing. Second line.")
            self.assertEqual(seen["delta"][0], "Folded text.")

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


    def test_project_dirs_stop_at_repo_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = pathlib.Path(tmp).resolve() / "repo"
            deep = repo / "a" / "b"
            deep.mkdir(parents=True)
            (repo / ".git").mkdir()
            self.assertEqual(skill_index.project_dirs(deep), [deep, repo / "a", repo])

    def test_project_dirs_outside_repo_is_cwd_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = pathlib.Path(tmp).resolve()
            self.assertEqual(skill_index.project_dirs(d), [d])

    def test_default_roots_cover_both_hosts(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = pathlib.Path(tmp).resolve()
            old = os.environ.get("CODEX_HOME")
            os.environ["CODEX_HOME"] = str(d / "codexhome")
            try:
                roots = skill_index.default_roots(d)
            finally:
                if old is None:
                    del os.environ["CODEX_HOME"]
                else:
                    os.environ["CODEX_HOME"] = old
            home = pathlib.Path.home()
            for r in [d / ".claude" / "skills", d / ".agents" / "skills",
                      home / ".claude" / "skills", home / ".agents" / "skills",
                      d / "codexhome" / "skills"]:
                self.assertIn(r, roots)
            self.assertEqual(len(roots), len(set(roots)))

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
