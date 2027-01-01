"""构建 Modrinth 整合包。调用方在仓库根目录运行。"""

import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time
from urllib.error import HTTPError
from urllib.request import urlopen
from zipfile import ZipFile, ZIP_DEFLATED

from version import PACK, TITLE, read_version, render_title

INDEX = Path("index.toml")
RESOURCE_PACKS = [
    ("alittlehuaji/Cinderworks-TranslatePack", r"Cinderworks_TranslatePack\.zip"),
]


def download(url, path):
    for attempt in range(4):
        try:
            with urlopen(url, timeout=60) as response, path.open("wb") as target:
                shutil.copyfileobj(response, target)
            return
        except OSError as error:
            if isinstance(error, HTTPError) and error.code < 500 and error.code not in (408, 429):
                raise
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


def verify_zip(archive):
    if bad := archive.testzip():
        raise ValueError(f"ZIP 校验失败: {bad}")


def resource(repo, pattern, work):
    metadata = work / "release.json"
    download(f"https://api.github.com/repos/{repo}/releases/latest", metadata)
    assets = json.loads(metadata.read_bytes())["assets"]
    asset = next((a for a in assets if re.fullmatch(pattern, a["name"])), None)
    if not asset or not re.fullmatch(r"[^/\\]+\.zip", asset["name"]):
        raise ValueError(f"{repo} 未找到匹配的 ZIP 资源包")
    path = work / asset["name"]
    download(asset["browser_download_url"], path)
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if asset.get("digest") != f"sha256:{digest}":
        raise ValueError(f"{path.name} SHA-256 校验失败")
    with ZipFile(path) as archive:
        verify_zip(archive)
    return path


def refresh():
    subprocess.run(["packwiz", "refresh"], check=True)


def embed(path, title, resources):
    files = {TITLE.as_posix(): title}
    for folder in ("client-overrides", "server-overrides"):
        for file in Path(folder).rglob("*"):
            if file != TITLE and file.is_file():
                files[file.as_posix()] = file
    for file in resources:
        name = f"client-overrides/resourcepacks/{file.name}"
        if name in files:
            raise ValueError(f"资源包路径重复: {name}")
        files[name] = file

    with ZipFile(path, "a", compression=ZIP_DEFLATED) as archive:
        if files.keys() & set(archive.namelist()):
            raise ValueError("导出文件已包含同名覆盖文件，请检查 .packwizignore")
        for name, data in files.items():
            if isinstance(data, bytes):
                archive.writestr(name, data)
            else:
                archive.write(data, name)
    with ZipFile(path) as archive:
        verify_zip(archive)
        if archive.read(TITLE.as_posix()) != title:
            raise ValueError("窗口标题写入失败")
        if json.loads(archive.read("modrinth.index.json"))["versionId"] != read_version()[0]:
            raise ValueError("导出版本与 pack.toml 不一致")


def build(output=None, *, index_refreshed=False):
    version, _ = read_version()
    output = output or Path(f"build/Cinderworks-{version}.mrpack")
    if output.suffix != ".mrpack":
        raise ValueError("输出文件扩展名必须为 .mrpack")
    title = render_title(version)
    before = PACK.read_bytes(), INDEX.read_bytes()
    if not index_refreshed:
        refresh()
    if before != (PACK.read_bytes(), INDEX.read_bytes()):
        raise ValueError("索引已过期，已刷新，请检查 pack.toml 和 index.toml 后重试")

    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        archive = work / "Cinderworks.mrpack"
        subprocess.run(["packwiz", "modrinth", "export", "--output", archive], check=True)
        if before != (PACK.read_bytes(), INDEX.read_bytes()):
            raise ValueError("Packwiz 导出期间索引发生变化，请检查后重试")
        if not archive.is_file() or not archive.stat().st_size:
            raise ValueError("Packwiz 未生成有效产物")
        resources = [resource(repo, pattern, work) for repo, pattern in RESOURCE_PACKS]
        embed(archive, title, resources)
        # 导出完成后再在目标文件系统上暂存，避免 Packwiz 索引临时文件。
        with tempfile.TemporaryDirectory(dir=output.parent) as staging:
            staged = Path(staging) / output.name
            shutil.copyfile(archive, staged)
            staged.replace(output)
    print(f"构建完成: {output}")
    return output
