import hashlib
import io
import json
from pathlib import Path
from unittest.mock import patch
from zipfile import BadZipFile, ZipFile

from support import Workspace
import build as b


class BuildTests(Workspace):
    def setUp(self):
        super().setUp()
        b.TITLE.parent.mkdir(parents=True)
        b.TITLE.write_text("title='@PACK_VERSION@'")

    @patch("build.time.sleep")
    @patch("build.urlopen")
    def test_retry(self, request, sleep):
        request.side_effect = [TimeoutError(), io.BytesIO(b"ok")]
        path = Path("download")
        b.download("example", path)
        self.assertEqual(path.read_bytes(), b"ok")
        sleep.assert_called_once()

    def test_bad_asset(self):
        for digest, error in [("wrong", ValueError), (hashlib.sha256(b"bad").hexdigest(), BadZipFile)]:
            metadata = {"assets": [{"name": "a.zip", "digest": f"sha256:{digest}",
                                    "browser_download_url": "asset"}]}
            with patch("build.urlopen", side_effect=[io.BytesIO(json.dumps(metadata).encode()),
                                                     io.BytesIO(b"bad")]), self.assertRaises(error):
                b.resource("test", r"a\.zip", Path.cwd())

    @patch("build.refresh")
    @patch("build.subprocess.run")
    def test_archive(self, run, refresh):
        def export(args, **kwargs):
            with ZipFile(args[-1], "w") as archive:
                archive.writestr("modrinth.index.json", '{"versionId":"1.0.0"}')
        run.side_effect = export
        Path("server-overrides").mkdir()
        Path("server-overrides/config").write_bytes(b"server")
        output = Path("old.mrpack")
        output.write_bytes(b"old")
        with patch("build.resource", side_effect=ValueError()), self.assertRaises(ValueError):
            b.build(output)
        self.assertEqual(output.read_bytes(), b"old")
        with patch("build.RESOURCE_PACKS", []):
            b.build(output)
        with ZipFile(output) as archive:
            self.assertEqual(archive.read("server-overrides/config"), b"server")
            self.assertEqual(archive.read(b.TITLE.as_posix()), b"title='1.0.0'")
            self.assertEqual(archive.namelist().count(b.TITLE.as_posix()), 1)
