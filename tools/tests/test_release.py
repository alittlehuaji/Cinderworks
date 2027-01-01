import os
from pathlib import Path
import tempfile
from unittest.mock import patch

from support import Workspace, LOG_TEXT
import pack
import release as r


class ReleaseTests(Workspace):
    def setUp(self):
        super().setUp()
        self.enterContext(patch("release.shutil.which", return_value="available"))
        self.enterContext(patch("release.refresh"))
        self.build = self.enterContext(patch("release.build"))
        r.git("init", "-q", "-b", "main")
        for key, value in [("user.name", "Test"), ("user.email", "test@example.invalid"),
                           ("commit.gpgsign", "false"), ("tag.gpgsign", "false")]:
            r.git("config", key, value)
        r.git("add", ".")
        r.git("commit", "-qm", "initial")

    def test_release_and_push(self):
        with tempfile.TemporaryDirectory() as remote:
            r.git("init", "--bare", "-q", remote)
            r.git("remote", "add", "origin", remote)
            self.build.side_effect = ValueError("network")
            with self.assertRaises(ValueError):
                r.release("1.1.0")
            self.assertEqual(r.git("tag"), "")
            archived = r.LOG.read_bytes()
            self.build.side_effect = None
            r.release(push=True)
            r.release("1.1.0", push=True)
            self.assertEqual(r.LOG.read_bytes(), archived)
            head = r.git("rev-parse", "HEAD")
            for ref in ("refs/heads/main", "refs/tags/v1.1.0"):
                self.assertEqual(r.git("--git-dir", remote, "rev-parse", ref), head)
            self.assertEqual(r.git("rev-list", "--count", "HEAD"), "2")
            r.git("commit", "--allow-empty", "-qm", "newer")
            with self.assertRaises(ValueError):
                r.release("1.1.0")

    def test_reject_dirty_or_conflicting(self):
        Path("untracked").touch()
        with self.assertRaises(ValueError):
            r.release("1.1.0")
        Path("untracked").unlink()
        r.git("tag", "1.1.0")
        with self.assertRaises(ValueError):
            r.release("1.1.0")
        self.assertEqual(r.read_version()[0], "1.0.0")
        self.build.assert_not_called()


class CITests(Workspace):
    @patch("pack.build")
    def test_events(self, build):
        Path("build").mkdir()
        output = Path("output")
        notes = Path("build/release-notes.md")
        with patch.dict(os.environ, GITHUB_OUTPUT=str(output), GITHUB_EVENT_NAME="workflow_dispatch",
                        GITHUB_SHA="12345678", GITHUB_REF_NAME="v1.1.0-beta.1"):
            pack.ci()
            self.assertIn("Cinderworks-1.0.0-dev.1234567", output.read_text())
            self.assertFalse(notes.exists())
            os.environ["GITHUB_EVENT_NAME"] = "push"
            with self.assertRaises(ValueError):
                pack.ci()
            r.PACK.write_bytes(r.updated_pack("1.1.0-beta.1"))
            with self.assertRaises(ValueError):
                pack.ci()
            r.LOG.write_text(r.archive(LOG_TEXT, "1.1.0-beta.1"), encoding="utf-8")
            pack.ci()
            self.assertIn("prerelease=true", output.read_text())
            self.assertEqual(notes.read_text(encoding="utf-8"), "### 修复\n\n- 修复测试问题\n")
            self.assertEqual(build.call_count, 2)
