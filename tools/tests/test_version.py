from support import Workspace
import version as v


class VersionTests(Workspace):
    def test_versions(self):
        for value, pre in [("0.0.0", False), ("1.2.3+build-01.002", False),
                           ("1.2.3-beta.0", True), ("1.2.3-01a.2+build.01", True)]:
            with self.subTest(value=value):
                v.PACK.write_bytes(v.updated_pack(value))
                self.assertIn(b"# pack\n[other]\nversion = 42", v.PACK.read_bytes())
                self.assertEqual(v.read_version(), (value, pre))
                self.assertEqual(v.tag(value), "v" + value)
                v.check_tag(value, value)
                v.check_tag(value, "v" + value)

    def test_invalid_version(self):
        for value in ("", "v1.2.3", "1.2", "01.2.3", "1.02.3", "1.2.03",
                      "1.2.3-beta.01", "1.2.3-", "1.2.3+a..b", "1.2.3 "):
            with self.subTest(value=value), self.assertRaises(ValueError):
                v.updated_pack(value)

    def test_invalid_pack(self):
        for data in ("", "[other]\nversion='1.2.3'", "version=42",
                     "version='1.2.3'\nversion='1.2.3'"):
            v.PACK.write_text(data)
            with self.assertRaises(ValueError):
                v.read_version()

    def test_mismatched_tag(self):
        for ref in ("vv1.2.3", "v1.2.30", "1.2.3+build", "1.2.3-beta"):
            with self.assertRaises(ValueError):
                v.check_tag("1.2.3", ref)

    def test_title(self):
        v.TITLE.parent.mkdir(parents=True)
        source = b"title = 'Cinderworks @PACK_VERSION@ {mcversion}'\r\nicon='test'\r\n"
        v.TITLE.write_bytes(source)
        self.assertEqual(v.render_title("1.2.3"), source.replace(b"@PACK_VERSION@", b"1.2.3"))
        self.assertEqual(v.TITLE.read_bytes(), source)
        for data in ("title='none'", "title='@PACK_VERSION@ @PACK_VERSION@'",
                     "title='none'\nicon='@PACK_VERSION@'"):
            v.TITLE.write_text(data)
            with self.assertRaises(ValueError):
                v.render_title("1.2.3")
