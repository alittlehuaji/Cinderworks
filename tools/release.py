"""本地发布。所有 Git 操作均在项目根目录执行。"""

from pathlib import Path
import shutil
import subprocess
import tempfile

from build import INDEX, build, refresh
from changelog import LOG, archive
from version import PACK, read_version, tag, updated_pack

FILES = (PACK, INDEX, LOG)


def git(*args):
    return subprocess.check_output(["git", *args], text=True).rstrip("\n")


def check_changes():
    changed = git("diff", "--no-renames", "--name-only", "-z", "HEAD").split("\0")
    staged = git("diff", "--cached", "--no-renames", "--name-only", "-z").split("\0")
    untracked = git("ls-files", "--others", "--exclude-standard", "-z")
    if untracked:
        first = untracked.split("\0", 1)[0]
        raise ValueError(f"存在未跟踪文件: {first}")
    for name in changed + staged:
        if name and Path(name) not in FILES:
            raise ValueError(f"发布范围外的改动: {name}")


def check_repo(push):
    for command in ("git", "packwiz"):
        if not shutil.which(command):
            raise ValueError(f"找不到 {command}")
    if Path(git("rev-parse", "--show-toplevel")).resolve() != Path.cwd():
        raise ValueError("项目必须位于 Git 仓库根目录")
    branch = git("branch", "--show-current")
    if not branch:
        raise ValueError("请先切换到本地分支")
    for marker in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge", "rebase-apply"):
        if Path(git("rev-parse", "--git-path", marker)).exists():
            raise ValueError(f"未完成的 Git 操作: {marker}")
    check_changes()
    if push:
        git("remote", "get-url", "origin")
    return branch


def replace(path, data):
    if path.read_bytes() == data:
        return
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        staging = Path(tmp) / path.name
        staging.write_bytes(data)
        shutil.copymode(path, staging)
        staging.replace(path)


def release(target=None, push=False):
    branch = check_repo(push)
    current, _ = read_version()
    version = current if target is None else target
    name = tag(version)
    print(f"发布 {current} → {name}", flush=True)
    tags = git("tag", "--list", name, version).splitlines()
    if version in tags:
        raise ValueError(f"已存在无前缀标签 {version}")
    retry = name in tags
    if retry and (current != version or git("status", "--porcelain")
                  or git("rev-list", "-1", f"refs/tags/{name}") != git("rev-parse", "HEAD")):
        raise ValueError(f"标签 {name} 已存在且与本次发布冲突")

    original = LOG.read_bytes()
    text = original.decode("utf-8").replace("\r\n", "\n")
    result = archive(text, version)
    if retry and result != text:
        raise ValueError("已有标签的日志尚未归档")
    if b"\r\n" in original:
        result = result.replace("\n", "\r\n")
    log = result.encode("utf-8")
    pack = updated_pack(version) if version != current else PACK.read_bytes()
    replace(PACK, pack)
    replace(LOG, log)
    refresh()
    check_changes()
    if read_version()[0] != version or LOG.read_bytes() != log:
        raise ValueError("刷新索引后版本或更新日志发生变化")
    snapshot = [p.read_bytes() for p in FILES]
    with tempfile.TemporaryDirectory() as tmp:
        build(Path(tmp) / f"Cinderworks-{version}.mrpack", index_refreshed=True)
    check_changes()
    if snapshot != [p.read_bytes() for p in FILES]:
        raise ValueError("构建期间发布文件发生变化")
    if git("diff", "--name-only", "HEAD") or git("diff", "--cached", "--name-only"):
        if retry:
            raise ValueError("已有标签，无法提交新的发布文件")
        git("add", "--", *FILES)
        print(git("commit", "-m", f"chore: 更新版本至 {name}", "--", *FILES))
    if git("status", "--porcelain"):
        raise ValueError("发布提交后工作区不干净，暂不创建标签")
    if not retry:
        git("tag", name, "HEAD")
    if git("rev-list", "-1", f"refs/tags/{name}") != git("rev-parse", "HEAD"):
        raise ValueError("标签未指向发布提交")
    if push:
        git("push", "--atomic", "--no-follow-tags", "origin",
            f"HEAD:refs/heads/{branch}", f"refs/tags/{name}")
        print(f"已推送 {branch} 和 {name}")
    else:
        print(f"本地发布完成。推送命令: python3 tools/pack.py release {version} --push")
