"""Cinderworks 整合包构建与发布工具。"""

import argparse
from http.client import HTTPException
import os
from pathlib import Path
import subprocess
import sys
from zipfile import BadZipFile

if sys.version_info < (3, 11):
    sys.exit("需要 Python 3.11 或更高版本")

from build import build
from changelog import LOG, notes
from release import release
from version import check_tag, read_version


def ci():
    version, prerelease = read_version()
    event = os.environ["GITHUB_EVENT_NAME"]
    output = Path(os.environ["GITHUB_OUTPUT"])
    artifact = Path("build/Cinderworks.mrpack")
    if event == "push":
        check_tag(version, os.environ["GITHUB_REF_NAME"])
        body = notes(LOG.read_text(encoding="utf-8"), version)
        label = version
    elif event == "workflow_dispatch":
        body = None
        label = f"{version}-dev.{os.environ['GITHUB_SHA'][:7]}"
        prerelease = False
    else:
        raise ValueError(f"不支持的事件: {event}")
    build(artifact)
    if body:
        artifact.with_name("release-notes.md").write_text(body, encoding="utf-8")
    with output.open("a", encoding="utf-8") as stream:
        print(f"artifact_name=Cinderworks-{label}", file=stream)
        print(f"prerelease={str(prerelease).lower()}", file=stream)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    builder = commands.add_parser("build", help="构建 Modrinth 整合包")
    builder.add_argument("-o", "--output", type=Path, help="指定 .mrpack 输出路径")
    publisher = commands.add_parser("release", help="归档更新日志、验证构建、提交并创建标签")
    publisher.add_argument("version", nargs="?", help="无 v 前缀的版本，默认读取 pack.toml")
    publisher.add_argument("--push", action="store_true", help="将分支和标签原子推送至 origin")
    commands.add_parser("version", help="显示当前版本")
    commands.add_parser("ci", help="执行 GitHub Actions 构建")
    args = parser.parse_args()
    output = args.output.absolute() if getattr(args, "output", None) else None
    os.chdir(Path(__file__).resolve().parents[1])
    if args.command == "version":
        print(read_version()[0])
    elif args.command == "build":
        build(output)
    elif args.command == "release":
        release(args.version, args.push)
    else:
        ci()


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, HTTPException, BadZipFile, subprocess.CalledProcessError) as exc:
        sys.exit(f"错误: {exc}")
