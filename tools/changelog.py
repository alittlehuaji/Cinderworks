"""解析仓库使用的 Markdown 版本章节和文末链接。"""

from datetime import date
from pathlib import Path
import re

from version import tag

LOG = Path("CHANGELOG.md")
UNRELEASED = "Unreleased"


def parse(text):
    body, separator, footer = text.rpartition("\n---\n")
    if not separator:
        raise ValueError("CHANGELOG 缺少链接区分隔线")
    parts = re.split(r"(?m)^## ", body)
    if len(parts) < 3 or not parts[1].startswith("[Unreleased]\n"):
        raise ValueError("CHANGELOG 必须以 [Unreleased] 和最近版本章节开头")
    sections = {}
    for part in parts[1:]:
        heading, _, content = part.partition("\n")
        key = UNRELEASED
        if heading != "[Unreleased]":
            match = re.fullmatch(r"\[([^\]]+)\] - (\d{4}-\d{2}-\d{2})", heading)
            if not match:
                raise ValueError(f"无效的 CHANGELOG 标题: {heading}")
            key = match[1]
            tag(key)
            date.fromisoformat(match[2])
        if key in sections:
            raise ValueError(f"重复的 CHANGELOG 章节: {key}")
        sections[key] = content.strip()

    links = re.findall(r"(?m)^\[([^\]]+)\]: (\S+)$", footer)
    if [key for key, _ in links] != list(sections) or len(links) != len(footer.strip().splitlines()):
        raise ValueError("CHANGELOG 版本章节与链接不一致")
    base, sep, _ = links[0][1].partition("/compare/")
    if not sep or not base.startswith("https://"):
        raise ValueError("无效的 Unreleased 对比链接")
    for i, (key, url) in enumerate(links):
        if i == len(links) - 1:
            expected = f"{base}/releases/tag/{tag(key)}"
        else:
            end = "HEAD" if i == 0 else tag(key)
            expected = f"{base}/compare/{tag(links[i + 1][0])}...{end}"
        if url != expected:
            raise ValueError(f"CHANGELOG 链接冲突: {key}")
    return sections, base


def has_changes(content):
    content = re.sub(r"<!--.*?-->", "", content, flags=re.DOTALL)
    return any(line.strip() not in ("", "-", "*", "+") and not line.lstrip().startswith("#")
               for line in content.splitlines())


def notes(text, version):
    sections, _ = parse(text)
    content = sections.get(version, "")
    if not has_changes(content):
        raise ValueError(f"CHANGELOG 缺少 {version} 的发布内容")
    return content + "\n"


def archive(text, version):
    sections, base = parse(text)
    previous = list(sections)[1]
    pending = sections[UNRELEASED]
    if version in sections:
        if version == previous and not pending and has_changes(sections[version]):
            return text
        raise ValueError(f"版本 {version} 已归档，不能覆盖")
    if not has_changes(pending):
        raise ValueError("请先在 [Unreleased] 填写变更内容")
    result = text.replace(
        "## [Unreleased]\n",
        f"## [Unreleased]\n\n## [{version}] - {date.today()}\n", 1,
    ).replace(
        f"[Unreleased]: {base}/compare/{tag(previous)}...HEAD",
        f"[Unreleased]: {base}/compare/{tag(version)}...HEAD\n"
        f"[{version}]: {base}/compare/{tag(previous)}...{tag(version)}", 1,
    )
    if notes(result, version).strip() != pending:
        raise ValueError("归档后内容不一致")
    return result
