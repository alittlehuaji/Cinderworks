import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().with_name("version.py")


class VersionTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.pack = self.root / "pack.toml"
        self.pack.write_text('version = "1.2.3"')

    def cli(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], cwd=self.root, capture_output=True, text=True
        )
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stderr, "")
        else:
            self.assertNotEqual(result.returncode, 0, args)
            self.assertTrue(result.stderr)
            self.assertEqual(result.stdout, "")
        return result.stdout.strip()

    def test_versions(self):
        for value, pre in [
            ("0.0.0", "false"),
            ("1.2.3+build-01.002", "false"),
            ("1.2.3-beta.0", "true"),
            ("1.2.3-01a.2+build.01", "true"),
        ]:
            with self.subTest(value=value):
                self.pack.write_text(f"version = '{value}' # pack\n[other]\nversion = 3")
                self.assertEqual(self.cli("get"), value)
                self.assertEqual(self.cli("tag"), "v" + value)
                self.assertEqual(self.cli("is-prerelease"), pre)
                self.cli("check-tag", value)
                self.cli("check-tag", "v" + value)

    def test_invalid_version(self):
        for value in ("", "v1.2.3", "1.2", "01.2.3", "1.02.3", "1.2.03",
                      "1.2.3-beta.01", "1.2.3-", "1.2.3+a..b", "1.2.3 "):
            with self.subTest(value=value):
                self.pack.write_text(f'version = "{value}"')
                self.cli("get", success=False)

    def test_invalid_pack(self):
        for data in ("", "[other]\nversion='1.2.3'", "version=42",
                     "version='1.2.3'\nversion='1.2.3'"):
            self.pack.write_text(data)
            self.cli("get", success=False)

    def test_mismatched_tag(self):
        for tag in ("vv1.2.3", "v1.2.30", "1.2.3+build", "1.2.3-beta"):
            self.cli("check-tag", tag, success=False)

    def test_title(self):
        template = self.root / "client-overrides/config/customwindowtitle-client.toml"
        template.parent.mkdir(parents=True)
        source = b"title = 'Cinderworks @PACK_VERSION@ {mcversion}'\r\nicon='test'\r\n"
        template.write_bytes(source)
        output = self.root / "embed/title.toml"
        self.cli("render-title", output)
        self.assertEqual(output.read_bytes(), source.replace(b"@PACK_VERSION@", b"1.2.3"))
        self.cli("render-title", template, success=False)
        self.assertEqual(template.read_bytes(), source)
        for data in ("title='none'", "title='@PACK_VERSION@ @PACK_VERSION@'",
                     "title='none'\nicon='@PACK_VERSION@'"):
            template.write_text(data)
            self.cli("render-title", "bad.toml", success=False)
            self.assertFalse((self.root / "bad.toml").exists())


if __name__ == "__main__":
    unittest.main()
