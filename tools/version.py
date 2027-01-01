"""从项目根目录读取整合包版本，供构建、发布和 CI 共用。"""

from pathlib import Path
import re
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
    return validate(version)


def validate(version):
    if not isinstance(version, str) or not (match := SEMVER.fullmatch(version)):
        raise ValueError(f"{PACK} 顶层 version 必须是无 v 前缀的 SemVer 字符串，实际为 {version!r}")
    pre = match["pre"]
    if pre and any(re.fullmatch(r"0[0-9]+", part) for part in pre.split(".")):
        raise ValueError(f"预发布数字标识不能有前导零: {version}")
    return version, pre is not None


def render_title(version):
    template = TITLE.read_bytes().decode("utf-8")
    title = tomllib.loads(template).get("title")
    if not isinstance(title, str) or title.count(TOKEN) != 1 or template.count(TOKEN) != 1:
        raise ValueError(f"{TITLE} 必须在 title 中且仅在该处包含一个 {TOKEN}")
    rendered = template.replace(TOKEN, version)
    if tomllib.loads(rendered)["title"] != title.replace(TOKEN, version):
        raise ValueError(f"{TITLE} 的版本占位符必须直接写在 title 中")
    return rendered.encode("utf-8")


def tag(version):
    return "v" + validate(version)[0]


def check_tag(version, ref):
    if ref not in (version, tag(version)):
        raise ValueError(f"标签 {ref!r} 与整合包版本 {version} 不一致")


def updated_pack(version):
    """只替换 Packwiz 写出的顶层版本行，并核对其他 TOML 值。"""
    validate(version)
    source = PACK.read_bytes().decode("utf-8")
    expected = tomllib.loads(source)
    expected["version"] = version
    result, count = re.subn(
        r"""(?m)^([ \t]*version[ \t]*=[ \t]*)(["'])[^"'\r\n]*\2""",
        lambda m: m[1] + m[2] + version + m[2], source, count=1,
    )
    if not count or tomllib.loads(result) != expected:
        raise ValueError("无法安全替换 pack.toml 顶层版本")
    return result.encode("utf-8")
