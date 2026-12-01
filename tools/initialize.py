"""Initialize an editable, trusted copy of the Python Project Skeleton."""

from __future__ import annotations

import argparse
import json
import os
import posixpath
import re
import stat
import sys
import tempfile
import tomllib
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

OWNER = "yaleksandr89"
REPO = "python-project-skeleton"
BRANCH = "master"
URL = f"https://github.com/{OWNER}/{REPO}"
COVER = f"docs/assets/{REPO}-readme-cover.png"
METADATA = "pyproject.toml"
WORKFLOW = ".github/workflows/ci.yml"
FUNDING = ".github/FUNDING.yml"
LOCALES = ("en", "es", "zh", "fr", "de")
SUPPORT = ("CONTRIBUTING.md", "SECURITY.md")
TARGETS = (
    "AGENTS.md",
    WORKFLOW,
    *(f".github/{name}" for name in SUPPORT),
    *(
        f".github/ISSUE_TEMPLATE/{name}.yml"
        for name in ("bug_report", "feature_request", "config")
    ),
    "README.md",
    *(
        f"docs/langs/{locale}/{name}"
        for locale in LOCALES
        for name in ("README.md", *SUPPORT)
    ),
    *(f"docs/langs/{locale}/getting-started.md" for locale in ("ru", *LOCALES)),
    FUNDING,
    METADATA,
)
SIZE_LIMIT = 1024 * 1024
MARKER = re.compile(r"<!-- skeleton-only:(start|end) -->")
SOURCE_URL = re.compile(
    rf"(?<![\w/])(?P<base>{re.escape(URL)}|git@github\.com:{OWNER}/{REPO})"
    r"(?=\.git(?![\w.\-/])|[/?#]|[\s\x22\x27<>()\[\]|`]|$)"
    r"(?P<ref>/(?:blob|tree|raw|commits)/|/archive/(?:refs/heads/)?)?"
)
URL_END = r"""[?#\s'"<>()\[\]|`]"""
OLD_REF = re.compile(rf"master(?=/|{URL_END}|$)")
ARCHIVE_REF = re.compile(rf"master(?=\.(?:zip|tar\.gz)(?:{URL_END}|$))")
IMAGE = re.compile(
    r"""!\[[^\]\r\n]*\]\(<?(?P<target>[^\s<>()]+)>?(?:[ \t]+["'][^"']*["'])?\)"""
)
LINKED_IMAGE = re.compile(r"\[(!.*)\]\([^\r\n]+\)")
FENCE = re.compile(r" {0,3}(?P<marker>`{3,}|~{3,})(?P<suffix>[^\r\n]*)")
HEADING = re.compile(r" {0,3}#[ \t]+[^\r\n]*")
STANDARD_TITLE = re.compile(
    r"( {0,3}#[ \t]+)Python Project Skeleton([ \t]+(?:#+[ \t]*)?|)"
)
GETTING_STARTED_BRANCH = re.compile(
    r"(?<=\| Protect )master(?= \|)|"
    r"(?P<pr>\b(?:PR (?:and|и|y|和|et) |PR- und ))"
    r"master(?=\s|[.,;:!?](?:\s|$)|-CI\b|。|$)"
)
TOML_TOKEN = re.compile(
    r'''(?P<multi>"""(?:\\[\s\S]|"(?!"")|[^"\\])*?"{3,5}'''
    r"""|'''[\s\S]*?'{3,5})"""
    r"""|"(?:\\[^\r\n]|[^"\\\r\n])*"|'[^'\r\n]*'|#[^\r\n]*"""
)
TOML_ASSIGNMENT = re.compile(
    r"""[ \t]*(?P<key>[\w-]+|"[^"\\]*"|'[^']*')[ \t]*=[ \t]*"""
    r"""(?P<value>"(?:\\.|[^"\\])*"|'[^']*')(?=[ \t]*(?:#|$))"""
)
YAML_KEY = re.compile(
    r"""(?P<indent> *)(?P<quote>['"]?)(?P<key>[\w-]+)(?P=quote):"""
    r"(?=[ \t]|$)(?P<value>.*)"
)
YAML_BRANCH = r"""(?:'[!A-Za-z0-9_./*?+-]+'|"[!A-Za-z0-9_./*?+-]+"|[A-Za-z0-9_./-]+)"""


class InitializationError(Exception):
    """Report input or filesystem errors without a traceback."""


@dataclass(frozen=True)
class Identity:
    owner: str
    repo: str
    display: str
    description: str
    branch: str


@dataclass(frozen=True)
class Snapshot:
    data: bytes
    signature: tuple[int, int, int, int, int, int]


@dataclass(frozen=True)
class Change:
    snapshot: Snapshot
    replacement: bytes | None  # None schedules removal.


def distribution_name(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def physical_lines(text: str) -> list[str]:
    parts = text.split("\n")
    return [*(part + "\n" for part in parts[:-1]), parts[-1]]


def identifier(label: str, value: str, pattern: str, limit: int) -> str:
    if (
        len(value) > limit
        or re.fullmatch(pattern, value) is None
        or ".." in value
        or value.lower().endswith((".git", ".lock"))
        or re.fullmatch(
            r"(?i:con|prn|aux|nul|com[0-9]|lpt[0-9])", value.split(".", 1)[0]
        )
        or (label == "branch" and value.lower() == "head")
    ):
        raise InitializationError(f"Invalid {label}. Use a simple ASCII {label} name.")
    return value


def plain_text(label: str, value: str, limit: int) -> str:
    if (
        not 0 < len(value) <= limit
        or value != value.strip()
        or not value.isprintable()
        or re.search(r"[<>\[\]`*_#~|\\]|&\w+;", value)
        or re.match(r"(?:[-+=]|[0-9]+[.)])(?: |$)", value)
    ):
        raise InitializationError(
            f"Invalid {label}. Use 1 to {limit} printable plain-text characters."
        )
    return value


def parse_identity(args: argparse.Namespace) -> Identity:
    owner = identifier("owner", args.owner, r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*", 39)
    repo = identifier(
        "repository", args.repo, r"[A-Za-z0-9](?:[A-Za-z0-9_.-]*[A-Za-z0-9])?", 100
    )
    if distribution_name(repo) == REPO:
        raise InitializationError("Choose a distribution name other than the skeleton.")
    branch = identifier(
        "branch", args.branch, r"[A-Za-z0-9](?:[A-Za-z0-9_.-]*[A-Za-z0-9])?", 100
    )
    display = args.display
    if display is None:
        display = " ".join(part.capitalize() for part in re.split(r"[-_.]+", repo))
    return Identity(
        owner,
        repo,
        plain_text("display title", display, 100),
        plain_text("description", args.description, 350),
        branch,
    )


def replace_source_urls(text: str, identity: Identity) -> str:
    def replace(match: re.Match[str]) -> str:
        prefix = (
            "git@github.com:"
            if match["base"].startswith("git@")
            else "https://github.com/"
        )
        return f"{prefix}{identity.owner}/{identity.repo}{match['ref'] or ''}"

    pieces = []
    end = 0
    for match in SOURCE_URL.finditer(text):
        pieces.extend((text[end : match.start()], replace(match)))
        end = match.end()
        ref = match["ref"]
        if ref and (ARCHIVE_REF if ref.startswith("/archive/") else OLD_REF).match(
            text, end
        ):
            pieces.append(identity.branch)
            end += len(BRANCH)
    pieces.append(text[end:])
    return "".join(pieces)


def without_sections(text: str, path: str) -> str:
    kept = []
    inside = False
    for line in physical_lines(text):
        marker = MARKER.fullmatch(line.strip())
        if marker is not None:
            opening = marker[1] == "start"
            if opening == inside:
                raise InitializationError(f"{path}: unbalanced skeleton-only section.")
            inside = opening
        elif MARKER.search(line):
            raise InitializationError(
                f"{path}: skeleton-only markers need their own lines."
            )
        elif not inside:
            kept.append(line)
    if inside:
        raise InitializationError(f"{path}: unclosed skeleton-only section.")
    return "".join(kept)


def is_cover_link(line: str, path: str) -> bool:
    markup = line.strip()
    if linked := LINKED_IMAGE.fullmatch(markup):
        markup = linked[1]
    match = IMAGE.fullmatch(markup)
    if not match:
        return False
    target = re.split(r"[?#]", match["target"], maxsplit=1)[0]
    if target.startswith((f"{URL}/blob/{BRANCH}/", f"{URL}/raw/{BRANCH}/")):
        return target.split(f"/{BRANCH}/", 1)[1] == COVER
    if target.startswith("//") or re.match(r"[A-Za-z][A-Za-z0-9+.-]*:", target):
        return False
    base = PurePosixPath(path).parent.as_posix()
    return posixpath.normpath(posixpath.join(base, target)).removeprefix("/") == COVER


def update_readme(text: str, path: str, display: str) -> str:
    output = []
    fence = ""
    seen_heading = False
    for line in physical_lines(text):
        body = line.rstrip("\r\n")
        if marker := FENCE.fullmatch(body):
            token = marker["marker"]
            if not fence and (token[0] == "~" or "`" not in marker["suffix"]):
                fence = token
            elif fence and token.startswith(fence) and not marker["suffix"].strip():
                fence = ""
        elif not fence:
            if not body.startswith(("    ", "\t")) and is_cover_link(body, path):
                continue
            if not seen_heading and HEADING.fullmatch(body):
                seen_heading = True
                if standard := STANDARD_TITLE.fullmatch(body):
                    line = f"{standard[1]}{display}{standard[2]}{line[len(body) :]}"
        output.append(line)
    return "".join(output)


def update_document(text: str, path: str, identity: Identity) -> str:
    text = without_sections(text, path)
    filename = PurePosixPath(path).name
    if filename == "README.md":
        text = update_readme(text, path, identity.display)
    if filename == "getting-started.md" and identity.branch != BRANCH:
        text = GETTING_STARTED_BRANCH.sub(
            lambda match: (match["pr"] or "") + identity.branch, text
        )
    text = re.sub(
        rf"""(?m)^([ \t]*cd[ \t]+)(['"]?){REPO}\2(?=[ \t]*(?:&&|\r?$))""",
        lambda match: f"{match[1]}{match[2]}{identity.repo}{match[2]}",
        text,
    )
    return replace_source_urls(text, identity)


def update_metadata(text: str, identity: Identity) -> str:
    data = tomllib.loads(text)
    project = data.get("project")
    if not isinstance(project, dict) or project.get("name") != REPO:
        raise InitializationError(
            f"{METADATA}: expected [project].name = {REPO!r}. "
            "This copy may already be initialized."
        )

    wanted = {
        ("[project]", "name"): identity.repo,
        ("[project]", "description"): identity.description,
    }
    urls = project.get("urls", {})
    if not isinstance(urls, dict):
        raise InitializationError(f"{METADATA}: [project].urls must be a table.")
    for key, url in urls.items():
        if isinstance(url, str) and SOURCE_URL.match(url):
            updated = replace_source_urls(url, identity)
            if updated != url:
                wanted["[project.urls]", key] = updated

    # Mask strings and comments for bracket tracking, without moving offsets.
    def blank(match: re.Match[str]) -> str:
        return re.sub(r"[^\r\n]", " ", match[0])

    masked = TOML_TOKEN.sub(
        lambda match: blank(match) if match["multi"] else match[0],
        text,
    )
    structure = TOML_TOKEN.sub(blank, text)
    replacements = []
    found = set()
    table = ""
    depth = 0
    offset = 0
    for line, syntax in zip(
        physical_lines(masked), physical_lines(structure), strict=True
    ):
        stripped = line.strip()
        match = None
        if depth == 0:
            if stripped.startswith("["):
                table = re.sub(r"[ \t]+", "", stripped.partition("#")[0])
            else:
                match = TOML_ASSIGNMENT.match(line.rstrip("\r\n"))
        if match and (address := (table, match["key"].strip("\"'"))) in wanted:
            if address in found:
                raise InitializationError(
                    f"{METADATA}: ambiguous {address[1]} assignment."
                )
            found.add(address)
            value = wanted[address]
            start, end = match.span("value")
            replacements.append(
                (offset + start, offset + end, json.dumps(value, ensure_ascii=False))
            )
            target = urls if table == "[project.urls]" else project
            target[address[1]] = value
        offset += len(line)
        depth += syntax.count("[") + syntax.count("{")
        depth -= syntax.count("]") + syntax.count("}")

    if missing := wanted.keys() - found:
        fields = ", ".join(f"{table} {key}" for table, key in sorted(missing))
        raise InitializationError(f"{METADATA}: unsupported assignments for {fields}.")
    for start, end, value in reversed(replacements):
        text = text[:start] + value + text[end:]
    # Compare parsed values, including unrelated NaN values which are unequal
    # to themselves when compared directly.
    if repr(tomllib.loads(text)) != repr(data):
        raise InitializationError(f"{METADATA}: edits would change unrelated metadata.")
    return text


def yaml_mapping(
    lines: list[str], start: int, end: int, parent_indent: int
) -> dict[str, tuple[int, int, re.Match[str]]]:
    """Locate immediate mapping keys and the end of each key's block."""
    entries = []
    indent = None
    for index in range(start, end):
        line = lines[index].rstrip("\r\n")
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        width = len(line) - len(line.lstrip(" "))
        if width <= parent_indent:
            end = index
            break
        if indent is None:
            indent = width
        if width < indent:
            end = index
            break
        if width == indent and not line.lstrip().startswith("- "):
            entries.append((index, YAML_KEY.fullmatch(line)))
    if not entries:
        return {}
    result = {}
    for (index, match), (stop, _) in zip(
        entries, [*entries[1:], (end, None)], strict=True
    ):
        if match:
            name = match["key"]
            if name in result:
                raise InitializationError(f"{WORKFLOW}: ambiguous YAML key {name!r}.")
            result[name] = (index, stop, match)
    return result


def update_workflow(text: str, branch: str) -> str:
    if branch == BRANCH:
        return text
    lines = physical_lines(text)
    try:
        index, end, trigger = yaml_mapping(lines, 0, len(lines), -1)["on"]
        if trigger["value"].split("#", 1)[0].strip():
            raise KeyError("on")
        events = yaml_mapping(lines, index + 1, end, len(trigger["indent"]))
        for event in ("pull_request", "push"):
            index, end, trigger = events[event]
            if trigger["value"].split("#", 1)[0].strip():
                raise KeyError(event)
            options = yaml_mapping(lines, index + 1, end, len(trigger["indent"]))
            index, end, branches = options["branches"]
            filters = branch_filters(lines, index, end, branches)
            names = [name for name, *_ in filters]
            if names.count(BRANCH) == 1 and branch not in names:
                _, index, start, stop = filters[names.index(BRANCH)]
                lines[index] = (
                    lines[index][:start] + f"'{branch}'" + lines[index][stop:]
                )
            elif BRANCH in names or names.count(branch) != 1:
                raise KeyError(event)
    except KeyError as error:
        raise InitializationError(
            f"{WORKFLOW}: cannot safely update {error.args[0]!r} branch triggers."
        ) from error
    return "".join(lines)


def branch_filters(
    lines: list[str], index: int, end: int, key: re.Match[str]
) -> list[tuple[str, int, int, int]]:
    """Find simple YAML branch scalars with their original line offsets."""
    inline = re.fullmatch(
        rf"[ \t]*\[(?P<items>[ \t]*{YAML_BRANCH}"
        rf"(?:[ \t]*,[ \t]*{YAML_BRANCH})*[ \t]*,?[ \t]*)\]"
        r"(?:[ \t]+#.*)?[ \t]*",
        key["value"],
    )
    following = [
        (row, lines[row].rstrip("\r\n"))
        for row in range(index + 1, end)
        if lines[row].strip() and not lines[row].lstrip().startswith("#")
    ]
    if inline and not following:
        offset = key.start("value") + inline.start("items")
        return [
            (item[0].strip("\"'"), index, offset + item.start(), offset + item.end())
            for item in re.finditer(YAML_BRANCH, inline["items"])
        ]
    if key["value"].split("#", 1)[0].strip():
        return []
    filters = []
    indents = set()
    for row, line in following:
        item = re.fullmatch(
            rf"(?P<indent> *)- +(?P<item>{YAML_BRANCH})(?:[ \t]+#.*)?[ \t]*",
            line,
        )
        if item is None:
            return []
        indents.add(item["indent"])
        start, stop = item.span("item")
        filters.append((item["item"].strip("\"'"), row, start, stop))
    return filters if len(indents) == 1 else []


def signature(info: os.stat_result) -> tuple[int, int, int, int, int, int]:
    return (
        info.st_dev,
        info.st_ino,
        info.st_mode,
        info.st_size,
        info.st_mtime_ns,
        info.st_ctime_ns,
    )


def safe_stat(path: Path, *, directory: bool = False) -> os.stat_result:
    info = path.lstat()
    correct_kind = stat.S_ISDIR if directory else stat.S_ISREG
    if (
        not correct_kind(info.st_mode)
        or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
        or (os.name == "nt" and path.is_junction())
    ):
        raise InitializationError(f"{path}: unsafe path or wrong file type.")
    return info


def check_directories(path: Path) -> None:
    for directory in (*reversed(path.parents), path):
        safe_stat(directory, directory=True)


def check_pristine(root: Path) -> None:
    check_directories(root)
    try:
        (root / ".venv").lstat()
    except FileNotFoundError:
        pass
    else:
        raise InitializationError("Initialize a fresh copy before creating .venv.")
    source = root / "src"
    try:
        safe_stat(source, directory=True)
    except FileNotFoundError:
        return
    if any(child.name.lower().endswith(".egg-info") for child in source.iterdir()):
        raise InitializationError("Initialize a fresh copy before installing it.")


def snapshot(path: Path) -> Snapshot:
    check_directories(path.parent)
    initial = signature(safe_stat(path))
    with path.open("rb") as stream:
        opened = signature(os.fstat(stream.fileno()))
        # On Windows, path stat and descriptor stat can disagree on ctime.
        # Compare ctime only within the same API (CPython issue #157671).
        if initial != opened and not (
            sys.platform == "win32" and initial[:-1] == opened[:-1]
        ):
            raise InitializationError(f"{path}: input changed during reading.")
        data = stream.read(SIZE_LIMIT + 1)
        if signature(os.fstat(stream.fileno())) != opened:
            raise InitializationError(f"{path}: input changed during reading.")
    if len(data) > SIZE_LIMIT:
        raise InitializationError(f"{path}: file exceeds the 1 MiB input limit.")
    if signature(safe_stat(path)) != initial:
        raise InitializationError(f"{path}: input changed during reading.")
    return Snapshot(data, opened)


def build_plan(root: Path, identity: Identity) -> dict[str, Change]:
    check_pristine(root)
    plan = {}
    # Use the project name to reject repeat runs before checking removed funding.
    for path in (METADATA, *TARGETS[:-1]):
        original = snapshot(root / path)
        try:
            if path == FUNDING:
                replacement = original.data if identity.owner.lower() == OWNER else None
            else:
                text = original.data.decode("utf-8")
                if path == METADATA:
                    text = update_metadata(text, identity)
                elif path == WORKFLOW:
                    text = update_workflow(text, identity.branch)
                else:
                    text = update_document(text, path, identity)
                replacement = text.encode("utf-8")
        except (UnicodeError, tomllib.TOMLDecodeError) as error:
            raise InitializationError(f"{path}: {error}") from error
        plan[path] = Change(original, replacement)
    return plan


def observed_change(root: Path, path: str, original: Snapshot) -> None:
    if snapshot(root / path) != original:
        raise InitializationError(f"{path}: input changed since planning.")


def apply_plan(root: Path, plan: dict[str, Change]) -> None:
    pending = {
        path: plan[path]
        for path in TARGETS
        if plan[path].replacement != plan[path].snapshot.data
    }
    staged: dict[str, tuple[Path, tuple[int, int]]] = {}
    changed = []
    error = None
    try:
        check_pristine(root)
        for path, change in plan.items():
            observed_change(root, path, change.snapshot)

        for path, change in pending.items():
            if change.replacement is None:
                continue
            parent = (root / path).parent
            check_directories(parent)
            descriptor, name = tempfile.mkstemp(prefix=".initialize-", dir=parent)
            temporary = Path(name)
            with os.fdopen(descriptor, "wb") as stream:
                info = os.fstat(stream.fileno())
                staged[path] = temporary, (info.st_dev, info.st_ino)
                stream.write(change.replacement)
            os.chmod(temporary, stat.S_IMODE(change.snapshot.signature[2]))

        check_pristine(root)
        for path, change in plan.items():
            observed_change(root, path, change.snapshot)

        for path, change in pending.items():
            destination = root / path
            if path == METADATA:
                for unchanged in plan.keys() - pending.keys():
                    observed_change(root, unchanged, plan[unchanged].snapshot)
            observed_change(root, path, change.snapshot)
            if change.replacement is None:
                destination.unlink()
            else:
                temporary, identity = staged[path]
                info = safe_stat(temporary)
                if (info.st_dev, info.st_ino) != identity:
                    raise InitializationError(f"{temporary}: staged file was replaced.")
                os.replace(temporary, destination)
                del staged[path]
            changed.append(path)
    except (OSError, InitializationError, KeyboardInterrupt) as failure:
        error = failure

    cleanup_errors = []
    for temporary, identity in staged.values():
        try:
            check_directories(temporary.parent)
            info = safe_stat(temporary)
            if (info.st_dev, info.st_ino) != identity:
                raise InitializationError(f"{temporary}: staged file was replaced.")
            if os.name == "nt" and not info.st_mode & stat.S_IWRITE:
                os.chmod(temporary, stat.S_IWRITE)
            temporary.unlink()
        except (OSError, InitializationError) as failure:
            cleanup_errors.append(str(failure))

    if error is not None:
        remaining = ", ".join(path for path in pending if path not in changed)
        details = [
            str(error) or "Interrupted.",
            f"Changed paths: {', '.join(changed) or '(none)'}",
            f"Pending paths: {remaining or '(none)'}",
            "Temporary file cleanup: "
            + ("; ".join(cleanup_errors) if cleanup_errors else "complete"),
        ]
        if changed:
            details.append(
                "Partial initialization. Review the changes before proceeding."
            )
        raise InitializationError("\n".join(details)) from error


def show_plan(plan: dict[str, Change], identity: Identity) -> None:
    print(f"Project: {identity.owner}/{identity.repo} (branch {identity.branch})")
    print(f"Display title: {ascii(identity.display)}")
    print(f"Description: {ascii(identity.description)}")
    for path in TARGETS:
        change = plan[path]
        if change.replacement is None:
            print(f"  Remove {path}")
        elif change.replacement != change.snapshot.data:
            print(f"  Update {path}")
    print("Review LICENSE attribution. The initializer preserves LICENSE.")


def parse_args(argv: list[str], prompt: Callable[[str], str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--repo", required=True, help="new GitHub repository name")
    parser.add_argument("--description", required=True, help="plain-text description")
    parser.add_argument(
        "--owner", default=OWNER, help=f"GitHub owner (default {OWNER})"
    )
    parser.add_argument("--display", help="README title (default derived from --repo)")
    parser.add_argument("--branch", default=BRANCH, help=f"default branch ({BRANCH})")
    parser.add_argument("--apply", action="store_true", help="apply the displayed plan")
    if argv:
        return parser.parse_args(argv)
    return argparse.Namespace(
        repo=prompt("Repository name: "),
        description=prompt("Description: "),
        owner=prompt(f"Owner [{OWNER}]: ") or OWNER,
        display=prompt("Display title [derived from repository]: ") or None,
        branch=prompt(f"Branch [{BRANCH}]: ") or BRANCH,
        apply=False,
    )


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    try:
        args = parse_args(argv, input)
        identity = parse_identity(args)
        root = Path.cwd()
        plan = build_plan(root, identity)
        show_plan(plan, identity)
        if not argv:
            args.apply = input("Apply this plan? Type yes to confirm: ") == "yes"
        if args.apply:
            apply_plan(root, plan)
            print("Initialization applied.")
        else:
            print("No changes written.")
    except EOFError:
        print("No changes written.")
    except (InitializationError, OSError, KeyboardInterrupt) as error:
        print(f"Error: {error or 'Interrupted.'}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
