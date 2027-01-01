from datetime import date
import unittest

from support import LOG_TEXT
from changelog import archive, notes


class LogTests(unittest.TestCase):
    def test_archive_and_retry(self):
        for version in ("1.1.0", "1.1.0-beta.1+build.2"):
            result = archive(LOG_TEXT, version)
            self.assertIn(f"## [Unreleased]\n\n## [{version}] - {date.today()}", result)
            self.assertIn(f"/compare/v1.0.0...v{version}", result)
            self.assertIn(f"/compare/v{version}...HEAD", result)
            self.assertEqual(notes(result, version), "### 修复\n\n- 修复测试问题\n")
            self.assertEqual(notes(result, "1.0.0"), "- 首次发布\n")
            result = result.replace(str(date.today()), "2025-03-02")
            self.assertEqual(archive(result, version), result)
            with self.assertRaises(ValueError):
                archive(result, "1.0.0")

    def test_reject_empty_or_broken(self):
        for data in (LOG_TEXT.replace("- 修复测试问题", ""),
                     LOG_TEXT.replace("- 修复测试问题", "<!-- todo -->"),
                     LOG_TEXT.replace("## [Unreleased]", ""),
                     LOG_TEXT.replace("...HEAD", "...oops"),
                     LOG_TEXT.replace("### 修复", "## [Unreleased]"),
                     LOG_TEXT.replace("### 修复", "## [1.0.0] - 2024-01-01")):
            with self.assertRaises(ValueError):
                archive(data, "2.0.0")
        with self.assertRaises(ValueError):
            archive(LOG_TEXT, "1.0.0")
        with self.assertRaises(ValueError):
            notes(LOG_TEXT, "2.0.0")
