import subprocess
import sys
from pathlib import Path

import pytest

from project_example import repeat


@pytest.mark.parametrize("count", [0, 3, 9, 10])
def test_repeat(count: int) -> None:
    assert repeat("Hi", count) == "Hi" * count


@pytest.mark.parametrize("count", [-1, 11, 99])
def test_invalid_count(count: int) -> None:
    with pytest.raises(ValueError, match="count must be between 0 and 10"):
        repeat("Hi", count)


@pytest.mark.parametrize(
    ("args", "code", "stdout", "stderr"),
    [
        (["Hi", "9"], 0, "Hi" * 9 + "\n", ""),
        (["Hi", "99"], 1, "", "Error: count must be between 0 and 10\n"),
        (["Hi", "abc"], 1, "", "Error: count must be an integer\n"),
        ([], 1, "", "Usage: repeat <value> <count>\n"),
    ],
)
def test_demo(args: list[str], code: int, stdout: str, stderr: str) -> None:
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, str(root / "examples" / "repeat.py"), *args],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
        timeout=10,
    )
    assert (result.returncode, result.stdout, result.stderr) == (code, stdout, stderr)
