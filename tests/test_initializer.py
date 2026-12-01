import os
import shutil
import stat
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

from tools import initialize

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = Path("tools/initialize.py")
META = Path("pyproject.toml")
CI = Path(".github/workflows/ci.yml")
FUNDING = Path(".github/FUNDING.yml")
COVER = Path("docs/assets/python-project-skeleton-readme-cover.png")
LOCALES = ("en", "es", "zh", "fr", "de")
READMES = (
    Path("README.md"),
    *(Path(f"docs/langs/{lang}/README.md") for lang in LOCALES),
)
NEW_URL = "https://github.com/example-owner/field-notes"
OPTIONS = ("--repo", "field-notes", "--description", 'An "editable" project.')
ANSWERS = "field-notes\nAn editable project.\n\n\n\n"


@pytest.fixture
def project(tmp_path: Path) -> Path:
    root = tmp_path / "project"
    root.mkdir()
    for path in (".github", "docs/langs", "examples", "src/project_example"):
        shutil.copytree(
            ROOT / path,
            root / path,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
        )
    for path in (
        "AGENTS.md",
        "LICENSE",
        "README.md",
        "requirements-dev.txt",
        "pyproject.toml",
        "tests/test_initializer.py",
        "tests/test_repeat.py",
        SCRIPT,
    ):
        destination = root / path
        destination.parent.mkdir(exist_ok=True)
        shutil.copy2(ROOT / path, destination)
    return root


def run(root: Path, *args: str, answers: str = "") -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-B", str(SCRIPT), *args],
        cwd=root,
        input=answers,
        capture_output=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        check=False,
        timeout=15,
    )


def files(root: Path) -> dict[str, bytes]:
    return {
        path.relative_to(root).as_posix(): path.read_bytes()
        for path in root.rglob("*")
        if path.is_file()
    }


def append(path: Path, data: bytes) -> None:
    with path.open("ab") as stream:
        stream.write(data)


@pytest.mark.parametrize("kind", ["stable", "changed-ctime", "wrong-inode"])
def test_snapshot_windows_stat_difference(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, kind: str
) -> None:
    path = tmp_path / "sample.txt"
    path.write_bytes(b"Current content")
    original = path.lstat()
    real_fstat = os.fstat
    calls = 0

    def descriptor_stat(fd: int) -> os.stat_result:
        nonlocal calls
        calls += 1
        info = real_fstat(fd)
        fields = list(info)
        if kind == "wrong-inode":
            fields[1] += 1
        ctime = original.st_ctime_ns + 1_000_000_000
        if kind == "changed-ctime" and calls > 1:
            ctime += 1
        return os.stat_result(
            fields, {"st_mtime_ns": info.st_mtime_ns, "st_ctime_ns": ctime}
        )

    with monkeypatch.context() as patch:
        patch.setattr(sys, "platform", "win32")
        patch.setattr(os, "fstat", descriptor_stat)
        if kind == "stable":
            first = initialize.snapshot(path)
            assert first.data == b"Current content"
            assert first == initialize.snapshot(path)
        else:
            with pytest.raises(initialize.InitializationError, match="input changed"):
                initialize.snapshot(path)


def test_help_and_preview(project: Path) -> None:
    original = files(project)
    help_result = run(project, "--help")
    assert help_result.returncode == 0
    assert "--repo" in help_result.stdout and "--apply" in help_result.stdout
    result = run(project, *OPTIONS, "--owner", "example-owner", "--branch", "main")
    assert result.returncode == 0, result.stderr
    assert "Remove .github/FUNDING.yml" in result.stdout
    assert "Update .github/workflows/ci.yml" in result.stdout
    assert "No changes written." in result.stdout
    assert files(project) == original


@pytest.mark.parametrize("answers", ["", ANSWERS, ANSWERS + "no\n", ANSWERS + "YES\n"])
def test_interactive_without_confirmation(project: Path, answers: str) -> None:
    original = files(project)
    result = run(project, answers=answers)
    assert result.returncode == 0, result.stderr
    assert "No changes written." in result.stdout
    assert files(project) == original


def test_interactive_confirmation_preserves_funding_and_default_ci(
    project: Path,
) -> None:
    funding = b"# Edited funding\r\ngithub: [different-sponsor]\r\n"
    (project / FUNDING).write_bytes(funding)
    original_ci = (project / CI).read_bytes()
    result = run(project, answers=ANSWERS + "yes\n")
    assert result.returncode == 0, result.stderr
    assert "Initialization applied." in result.stdout
    assert "Review LICENSE attribution" in result.stdout
    assert (project / FUNDING).read_bytes() == funding
    assert (project / CI).read_bytes() == original_ci
    metadata = tomllib.loads((project / META).read_text(encoding="utf-8"))
    assert metadata["project"]["name"] == "field-notes"


def test_branch_owner_and_all_locales(project: Path) -> None:
    # Exercise exact substitutions on controlled examples, not current prose.
    for path in READMES:
        (project / path).write_text(
            "# Python Project Skeleton\n\n"
            f"git clone {initialize.URL}.git\ncd python-project-skeleton\n"
            "<!-- skeleton-only:start -->\nTemplate instructions\n"
            "<!-- skeleton-only:end -->\n",
            encoding="utf-8",
            newline="\n",
        )
    for locale in ("ru", *LOCALES):
        (project / f"docs/langs/{locale}/getting-started.md").write_text(
            "| Protect master |\n\nKeep the master example in this paragraph.\n",
            encoding="utf-8",
            newline="\n",
        )
    before = files(project)
    result = run(
        project,
        *OPTIONS,
        "--owner",
        "example-owner",
        "--branch",
        "123",
        "--display",
        "Field Notes Café",
        "--apply",
    )
    assert result.returncode == 0, result.stderr
    assert "Initialization applied." in result.stdout
    updated = files(project)
    changed = {
        path for path in before | updated if before.get(path) != updated.get(path)
    }
    assert changed <= set(initialize.TARGETS)
    assert FUNDING.as_posix() not in updated
    for path in READMES:
        assert b"<!-- skeleton-only:" not in updated[path.as_posix()]
        assert initialize.URL.encode() not in updated[path.as_posix()]
    for path in READMES:
        text = updated[path.as_posix()].decode()
        assert text.startswith("# Field Notes Café\n")
        assert f"git clone {NEW_URL}.git\ncd field-notes" in text
    for locale in ("ru", *LOCALES):
        text = updated[f"docs/langs/{locale}/getting-started.md"].decode()
        assert "| Protect 123 |" in text
        assert "Keep the master example in this paragraph." in text
    assert b"'123'" in updated[CI.as_posix()]
    metadata = tomllib.loads(updated[META.as_posix()].decode())
    assert metadata["project"]["name"] == "field-notes"
    assert metadata["project"]["description"] == 'An "editable" project.'
    repeated = run(project, "--repo", "second", "--description", "Second.", "--apply")
    assert repeated.returncode != 0
    assert "already be initialized" in repeated.stderr
    assert files(project) == updated


@pytest.mark.parametrize("eol", [b"\n", b"\r\n"])
def test_edited_readmes_preserve_current_content(project: Path, eol: bytes) -> None:
    cover = project / COVER
    cover.parent.mkdir()
    cover.write_bytes(b"synthetic cover bytes")
    originals = {}
    for path in READMES:
        prefix = "" if path.parent == Path(".") else "../../../"
        relative = f"{prefix}{COVER.as_posix()}"
        custom = (
            (
                "# A maintained heading  \n\n"
                "<!-- cover comment -->\n"
                f"[![Optional cover](<{relative}>)](https://example.org/)\n"
                "<!-- /cover comment -->\n"
                f"![Optional cover]({relative})\n"
                "![Other](elsewhere/python-project-skeleton-readme-cover.png)\n\n"
                "```markdown\n"
                f"![Fenced image example]({relative})\n"
                "```\n\n"
                "Python and master in an edited paragraph.  \n"
                f"[Adjacent repository]({initialize.URL}-extras/blob/master/notes.md)\n"
                f"[Different branch]({initialize.URL}/blob/master.fix/notes.md)\n"
                f"[Source]({initialize.URL}/blob/master/notes.md)\n"
                "cd python-project-skeleton-extra\n"
                "## Python Project Skeleton\n"
                "Final line without a newline"
            )
            .encode()
            .replace(b"\n", eol)
        )
        (project / path).write_bytes(custom)
        originals[path] = custom
    result = run(project, *OPTIONS, "--branch", "main", "--apply")
    assert result.returncode == 0, result.stderr
    for path, original in originals.items():
        expected = b"".join(
            line
            for line in original.splitlines(keepends=True)
            if b"![Optional cover]" not in line
        )
        expected = expected.replace(
            f"{initialize.URL}/blob/master/notes.md".encode(),
            b"https://github.com/yaleksandr89/field-notes/blob/main/notes.md",
        ).replace(
            f"{initialize.URL}/blob/master.fix/".encode(),
            b"https://github.com/yaleksandr89/field-notes/blob/master.fix/",
        )
        assert (project / path).read_bytes() == expected
    assert cover.read_bytes() == b"synthetic cover bytes"


def test_current_metadata_and_workflow_edits(project: Path) -> None:
    path = project / META
    original = (
        "[project]\n"
        'keywords = [\n  "edits [project.urls]",\n]\n'
        'extra = """\n[project.urls]\nname = "example"\n"""\n'
        "name  =  'python-project-skeleton'  # keep\n"
        'description = "An edited template." # keep the new comment\n'
        '[project.urls] # URLs\nCustom = "https://example.org/"\n'
        f'Documentation = "{initialize.URL}/blob/master/notes.md"\n'
    )
    path.write_bytes(original.replace("\n", "\r\n").encode())
    workflow = (
        b"on:\n  pull_request:\n    branches:\n"
        b"      - master # default\n      - 'releases/**'\n"
        b'  push:\n    branches: ["master", maintenance] # push\n'
        b"  workflow_dispatch:\n  schedule:\n    - cron: '1 2 * * 3'\n"
    )
    (project / CI).write_bytes(workflow)
    result = run(project, *OPTIONS, "--branch", "release-1", "--apply")
    assert result.returncode == 0, result.stderr
    metadata = path.read_bytes()
    expected = (
        original.replace("\n", "\r\n")
        .replace("'python-project-skeleton'  # keep", '"field-notes"  # keep')
        .replace('"An edited template." # keep', r'"An \"editable\" project." # keep')
        .replace(initialize.URL, "https://github.com/yaleksandr89/field-notes")
        .replace("/blob/master/", "/blob/release-1/")
    )
    assert metadata == expected.encode()
    assert (project / CI).read_bytes() == workflow.replace(
        b"- master # default", b"- 'release-1' # default"
    ).replace(b'["master", maintenance]', b"['release-1', maintenance]")


@pytest.mark.parametrize(
    "extra",
    [
        ("--repo", "Python_Project.Skeleton"),
        ("--repo", "../other"),
        ("--repo", "a..b"),
        ("--repo", "NUL"),
        ("--repo", "a" * 101),
        ("--owner", "two--hyphens"),
        ("--owner", "bad/owner"),
        ("--branch", "HEAD"),
        ("--branch", "-bad"),
        ("--branch", "x.lock"),
        ("--display", "# injected"),
        ("--display", "one\u202etwo"),
        ("--description", "line\nbreak"),
        ("--description", "<b>html</b>"),
        ("--description", "a" * 351),
        ("--description", ""),
    ],
)
def test_invalid_arguments(project: Path, extra: tuple[str, str]) -> None:
    original = files(project)
    result = run(project, *OPTIONS, f"{extra[0]}={extra[1]}", "--apply")
    assert result.returncode != 0
    assert result.stderr.startswith("Error:")
    assert files(project) == original


@pytest.mark.parametrize(
    ("path", "data", "diagnostic"),
    [
        (META, b"[project\n", "pyproject.toml"),
        (
            META,
            b'[project]\nname="python-project-skeleton"\ndescription="""long"""\n',
            "unsupported assignments",
        ),
        (
            META,
            b'[project]\nname="my-project"\ndescription="Edited"\n',
            "already be initialized",
        ),
        (Path("README.md"), b"<!-- skeleton-only:start -->\n", "unclosed"),
        (Path("README.md"), b"<!-- skeleton-only:end -->\n", "unbalanced"),
        (
            Path("README.md"),
            b"<!-- skeleton-only:start -->\n<!-- skeleton-only:start -->\n",
            "unbalanced",
        ),
        pytest.param(
            Path("README.md"), b"a" * (1024 * 1024 + 1), "1 MiB", id="oversized"
        ),
        (Path("README.md"), b"\xff", "utf-8"),
        (CI, b"on: {push: [master], pull_request: [master]}\n", "cannot safely update"),
        (CI, b"on:\n  push:\n  pull_request:\n", "cannot safely update"),
    ],
)
def test_invalid_sources(
    project: Path, path: Path, data: bytes, diagnostic: str
) -> None:
    (project / path).write_bytes(data)
    original = files(project)
    result = run(project, *OPTIONS, "--branch", "main", "--apply")
    assert result.returncode != 0
    assert diagnostic in result.stderr
    assert files(project) == original


@pytest.mark.parametrize("kind", ["missing", "directory", "venv", "egg-info"])
def test_required_paths_and_generated_metadata(project: Path, kind: str) -> None:
    target = project / "docs/langs/fr/README.md"
    if kind in {"missing", "directory"}:
        target.unlink()
        if kind == "directory":
            target.mkdir()
    elif kind == "venv":
        (project / ".venv").mkdir()
    else:
        (project / "src/example.egg-info").mkdir()
    original = files(project)
    result = run(project, *OPTIONS, "--apply")
    assert result.returncode != 0
    assert {
        "missing": "README.md",
        "directory": "unsafe path",
        "venv": "before creating .venv",
        "egg-info": "before installing",
    }[kind] in result.stderr
    assert files(project) == original


def symlink(path: Path, target: Path) -> None:
    try:
        path.symlink_to(target, target_is_directory=target.is_dir())
    except (NotImplementedError, OSError) as error:
        pytest.skip(f"Symlinks unavailable: {error}")


@pytest.mark.parametrize("kind", ["file", "parent", "root-ancestor"])
def test_links_are_rejected(project: Path, tmp_path: Path, kind: str) -> None:
    identity = initialize.Identity(
        "example-owner", "field-notes", "Field Notes", "Notes.", "main"
    )
    if kind == "root-ancestor":
        container = tmp_path / "container"
        container.mkdir()
        original = container / "project"
        project.rename(original)
        alias = tmp_path / "alias"
        symlink(alias, container)
        with pytest.raises(initialize.InitializationError, match="unsafe path"):
            initialize.build_plan(alias / "project", identity)
        return
    parent = project / ".github"
    target = parent / "SECURITY.md" if kind == "file" else parent
    outside = tmp_path / target.name
    target.rename(outside)
    symlink(target, outside)
    with pytest.raises(initialize.InitializationError, match="unsafe path"):
        initialize.build_plan(project, identity)


def test_hard_link_and_mode(project: Path, tmp_path: Path) -> None:
    readme = project / "README.md"
    readme.write_text("# Python Project Skeleton\n", encoding="utf-8")
    outside = tmp_path / "outside"
    try:
        os.link(readme, outside)
    except OSError as error:
        pytest.skip(f"Hard links unavailable: {error}")
    if os.name == "posix":
        readme.chmod(0o640)
    original = outside.read_bytes()
    result = run(project, *OPTIONS, "--apply")
    assert result.returncode == 0, result.stderr
    assert outside.read_bytes() == original
    assert readme.read_bytes() != original
    if os.name == "posix":
        assert stat.S_IMODE(readme.stat().st_mode) == 0o640


def test_revalidate_after_interactive_confirmation(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(project)
    original = files(project)
    values = iter(["field-notes", "Notes.", "", "", ""])

    def answer(prompt: str) -> str:
        if prompt.startswith("Apply"):
            append(project / FUNDING, b"# Observed funding edit\n")
            return "yes"
        return next(values)

    monkeypatch.setattr("builtins.input", answer)
    assert initialize.main([]) == 1
    assert "FUNDING.yml: input changed" in capsys.readouterr().err
    original[FUNDING.as_posix()] += b"# Observed funding edit\n"
    assert files(project) == original


def test_stage_failure_leaves_originals_untouched(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(project)
    original = files(project)
    mkstemp = initialize.tempfile.mkstemp

    def stage(*, prefix: str, dir: Path) -> tuple[int, str]:
        if dir != project:
            raise OSError("injected staging failure")
        return mkstemp(prefix=prefix, dir=dir)

    monkeypatch.setattr(initialize.tempfile, "mkstemp", stage)
    assert initialize.main([*OPTIONS, "--owner", "example-owner", "--apply"]) == 1
    output = capsys.readouterr().err
    assert "injected staging failure" in output
    assert "Changed paths: (none)" in output
    assert "Temporary file cleanup: complete" in output
    assert files(project) == original


def test_live_edit_during_staging_is_preserved(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(project)
    original = files(project)
    mkstemp = initialize.tempfile.mkstemp
    addition = b"# Maintainer edit\n"

    def stage(*, prefix: str, dir: Path) -> tuple[int, str]:
        append(project / META, addition)
        return mkstemp(prefix=prefix, dir=dir)

    monkeypatch.setattr(initialize.tempfile, "mkstemp", stage)
    assert initialize.main([*OPTIONS, "--apply"]) == 1
    assert "pyproject.toml: input changed" in capsys.readouterr().err
    assert (project / META).read_bytes().endswith(addition)
    original[META.as_posix()] = (project / META).read_bytes()
    assert files(project) == original


def test_late_edit_detected_before_its_publication(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(project)
    replace = os.replace
    original = files(project)
    addition = b"\nA live README edit.\n"

    def publish(source: Path, destination: Path) -> None:
        replace(source, destination)
        if destination.name == "AGENTS.md":
            append(project / "README.md", addition)

    monkeypatch.setattr(initialize.os, "replace", publish)
    assert initialize.main([*OPTIONS, "--apply"]) == 1
    output = capsys.readouterr().err
    assert "README.md: input changed" in output
    assert "Partial initialization." in output
    assert (project / "README.md").read_bytes() == original["README.md"] + addition
    assert (project / META).read_bytes() == original[META.as_posix()]
    assert not list(project.rglob(".initialize-*"))


def test_partial_publish_lists_exact_paths_and_cleans_up(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(project)
    original = files(project)
    replace = os.replace
    published = []

    def publish(source: Path, destination: Path) -> None:
        if destination == project / META:
            raise OSError("injected publication failure")
        replace(source, destination)
        published.append(destination.relative_to(project).as_posix())

    monkeypatch.setattr(initialize.os, "replace", publish)
    assert initialize.main([*OPTIONS, "--owner", "example-owner", "--apply"]) == 1
    output = capsys.readouterr().err
    changed = ", ".join([*published, FUNDING.as_posix()])
    current = files(project)
    assert "injected publication failure" in output
    assert f"Changed paths: {changed}\n" in output
    assert "Pending paths: pyproject.toml\n" in output
    assert "Temporary file cleanup: complete" in output
    assert set(published) | {FUNDING.as_posix()} == {
        path for path in original | current if original.get(path) != current.get(path)
    }


def test_derived_sample_after_template_cleanup(project: Path) -> None:
    cover = project / COVER
    cover.parent.mkdir()
    cover.write_bytes(b"synthetic")
    result = run(project, *OPTIONS, "--apply")
    assert result.returncode == 0, result.stderr
    for path in (SCRIPT, Path("tests/test_initializer.py"), COVER):
        (project / path).unlink()
    for count, code, stdout, stderr in [
        ("9", 0, "Hi" * 9 + "\n", ""),
        ("99", 1, "", "Error: count must be between 0 and 10\n"),
    ]:
        demo = subprocess.run(
            [sys.executable, "-B", "examples/repeat.py", "Hi", count],
            cwd=project,
            env={**os.environ, "PYTHONPATH": str(project / "src")},
            capture_output=True,
            text=True,
            check=False,
            timeout=10,
        )
        assert (demo.returncode, demo.stdout, demo.stderr) == (code, stdout, stderr)
