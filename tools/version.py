"""从项目根目录读取整合包版本，供构建、发布和 CI 共用。"""

import argparse
from pathlib import Path
import re
import sys

if sys.version_info < (3, 11):
    sys.exit("错误: 需要 Python 3.11 或更高版本")

import tomllib

PACK = Path("pack.toml")
TITLE = Path("client-overrides/config/customwindowtitle-client.toml")
TOKEN = "@PACK_VERSION@"
NUMBER = r"(?:0|[1-9][0-9]*)"
IDENTIFIERS = r"[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*"
SEMVER = re.compile(
    rf"{NUMBER}\.{NUMBER}\.{NUMBER}"
    rf"(?:-(?P<pre>{IDENTIFIERS}))?(?:\+{IDENTIFIERS})?"
)


def read_version():
    with PACK.open("rb") as source:
        version = tomllib.load(source).get("version")
    if not isinstance(version, str) or not (match := SEMVER.fullmatch(version)):
        raise ValueError(f"{PACK} 顶层 version 必须是无 v 前缀的 SemVer 字符串，实际为 {version!r}")
    pre = match["pre"]
    if pre and any(re.fullmatch(r"0[0-9]+", part) for part in pre.split(".")):
        raise ValueError(f"预发布数字标识不能有前导零: {version}")
    return version, pre is not None


def render_title(version, output):
    template = TITLE.read_bytes().decode("utf-8")
    title = tomllib.loads(template).get("title")
    if not isinstance(title, str) or title.count(TOKEN) != 1 or template.count(TOKEN) != 1:
        raise ValueError(f"{TITLE} 必须在 title 中且仅在该处包含一个 {TOKEN}")
    rendered = template.replace(TOKEN, version)
    if tomllib.loads(rendered)["title"] != title.replace(TOKEN, version):
        raise ValueError(f"{TITLE} 的版本占位符必须直接写在 title 中")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("xb") as target:
        target.write(rendered.encode("utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("get")
    commands.add_parser("tag")
    commands.add_parser("is-prerelease")
    commands.add_parser("check-tag").add_argument("tag")
    commands.add_parser("render-title").add_argument("output", type=Path)
    args = parser.parse_args()
    version, prerelease = read_version()
    tag = f"v{version}"
    if args.command == "get":
        print(version)
    elif args.command == "tag":
        print(tag)
    elif args.command == "is-prerelease":
        print("true" if prerelease else "false")
    elif args.command == "check-tag":
        if args.tag not in (version, tag):
            raise ValueError(f"标签 {args.tag!r} 与 {PACK} 版本 {version} 不一致")
    elif args.command == "render-title":
        render_title(version, args.output)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit(f"错误: {error}")
