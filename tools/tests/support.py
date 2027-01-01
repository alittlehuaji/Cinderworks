import os
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

LOG_TEXT = """# 更新日志

## [Unreleased]

### 修复

- 修复测试问题

## [1.0.0] - 2025-01-01

- 首次发布

---

[Unreleased]: https://github.com/example/pack/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/example/pack/releases/tag/v1.0.0
"""


class Workspace(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(temp.name)
        Path("pack.toml").write_text('version = "1.0.0" # pack\n[other]\nversion = 42\n')
        Path("index.toml").touch()
        Path("CHANGELOG.md").write_text(LOG_TEXT, encoding="utf-8")
