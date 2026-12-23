"""Run the shell blocks of the user docs, as written, against the wheel of this checkout.

One page is one terminal session in an empty folder. A block that starts with `mkdir` starts a new
session, and it must install what it uses. Other sessions get the wheel and pytest preinstalled.
Only fenced `bash` blocks are checked, not inline commands.
"""

import os
import re
import shutil
import subprocess
import sys
import textwrap
from dataclasses import dataclass
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
USER_PAGES = ["getting-started", "cli", "practice"]
SHELL = {"bash", "sh", "shell", "zsh", "console"}
FENCE = re.compile(r"^([ \t]*)```([^\n]*)\n(.*?)^\1```[ \t]*$", re.MULTILINE | re.DOTALL)
FENCE_LINE = re.compile(r"(?:[ \t>]|[-*+] |\d+\. )*(?:```|~~~)")
PLAIN_FENCE = re.compile(r"[ \t]*```[a-z]*[ \t]*")
PACKAGE = re.compile(r"(?<![\w-])leetcode[-_]py[-_]sdk(?![\w-])")
PINNED = re.compile(PACKAGE.pattern + r"(\[[^\]]*\])?([<>=!~@]|\s+[<>=!~]=)")
# pytest also exits 1 when the generated files are broken, not only when a test fails
BROKEN = re.compile(r"No module named|ImportError|NameError|SyntaxError|fixture '.*' not found")
SEPARATE_EXAMPLES = "Each line below is a separate example"
LIVE_SCRAPE = "calls leetcode.com; the live-scrape job covers it"
SKIPPED = {
    "lcpy scrape -n 198": LIVE_SCRAPE,
    "lcpy scrape -s house-robber > house_robber.json": LIVE_SCRAPE,
}
EARLIER_PAGE_SETUP = {"docs/site/practice/testing.mdx": "lcpy gen -n 1"}


@dataclass
class Session:
    name: str
    page: str
    lines: list[str]

    @property
    def installs_itself(self) -> bool:
        return self.lines[0].startswith("mkdir ")


def _pages() -> dict[str, str]:
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    pages = {"README.md": readme.split("\n## 🛠️ Development")[0]}
    for folder in USER_PAGES:
        for path in sorted((REPO / "docs/site" / folder).rglob("*.md*")):
            pages[path.relative_to(REPO).as_posix()] = path.read_text(encoding="utf-8")
    return pages


def _command(line: str) -> str:
    return re.sub(r"(^|\s+)#.*$", "", line).strip()


def _sessions() -> list[Session]:
    sessions: list[Session] = []
    for page, text in _pages().items():
        current: Session | None = None
        for fence in FENCE.finditer(text):
            if fence[2].split(" ")[0] not in SHELL:
                continue
            block = textwrap.dedent(fence[3]).splitlines()
            lines = [line for line in block if _command(line) and _command(line) not in SKIPPED]
            if not lines:
                continue
            name = f"{page}:{text.count(chr(10), 0, fence.start()) + 1}"
            before = text[: fence.start()].rstrip().rsplit("\n", 1)[-1]
            if before.startswith(SEPARATE_EXAMPLES):
                sessions += [Session(f"{name} {_command(line)}", page, [line]) for line in lines]
            elif current is None or lines[0].startswith("mkdir "):
                current = Session(name, page, lines)
                sessions.append(current)
            else:
                current.lines += lines
    return sessions


@dataclass(frozen=True)
class Machine:
    environment: dict[str, str]
    venv_bin: Path


@pytest.fixture(scope="module")
def machine(tmp_path_factory: pytest.TempPathFactory, wheel: Path, oldest_python: str) -> Machine:
    def uv(*args: str | Path, env: dict[str, str] | None = None) -> str:
        command = ["uv", *args]
        environment = os.environ | (env or {})
        return subprocess.run(
            command, env=environment, check=True, capture_output=True, text=True
        ).stdout.strip()

    root = tmp_path_factory.mktemp("machine")
    (root / "home").mkdir()
    # nothing is written outside the temp folder, the uv cache excepted
    installs = {"UV_PYTHON_INSTALL_DIR": str(root / "python"), "UV_PYTHON_INSTALL_BIN": "0"}

    def managed_python(version: str) -> Path:
        find = ["python", "find", "--no-project", "--system", "--managed-python"]
        find += ["--no-python-downloads", version]
        if subprocess.run(["uv", *find], capture_output=True).returncode == 0:
            return Path(uv(*find))
        uv("python", "install", version, env=installs)
        return Path(uv(*find, env=installs))

    python = managed_python(oldest_python)
    documented = managed_python("3.12")  # the docs run `uv venv --python 3.12`
    # uv alone: its folder can be the repo's .venv/bin, whose lcpy and pytest would hide a break
    (root / "bin").mkdir()
    (root / "bin" / "uv").symlink_to(shutil.which("uv") or "uv")
    environment = {
        "PATH": os.pathsep.join(
            [str(python.parent), str(documented.parent), str(root / "bin"), "/usr/bin", "/bin"]
        ),
        "HOME": str(root / "home"),
        "PIP_CACHE_DIR": str(root / "pip-cache"),
        "UV_CACHE_DIR": uv("cache", "dir"),
        "PIP_DEFAULT_TIMEOUT": "120",
        "UV_HTTP_TIMEOUT": "120",
        **installs,
    }
    uv("venv", "--python", python, root / "venv")
    uv("pip", "install", "--python", root / "venv", wheel, "pytest")
    return Machine(environment, root / "venv" / "bin")


def _script(session: Session, wheel: Path) -> str:
    script = ["set -ex -o pipefail", "expect_red() { [ $? -eq 1 ]; }"]
    if not session.installs_itself and session.page in EARLIER_PAGE_SETUP:
        script.append(EARLIER_PAGE_SETUP[session.page])
    for line in session.lines:
        assert not PINNED.search(line), f"a pinned version installs from PyPI: {line}"
        line = PACKAGE.sub(lambda _: f"'{wheel}'", line)
        # a generated problem is unsolved, so its tests fail: exit 1 and no other
        if re.match(r"(python -m )?pytest\b", _command(line)):
            line = f"{_command(line)} || expect_red"
        elif "&&" in _command(line):
            line = f"{_command(line)} || exit"  # set -e ignores a failed left side of &&
        script.append(line)
    return "\n".join(script)


@pytest.mark.skipif(sys.platform == "win32", reason="the documented blocks are POSIX shell")
@pytest.mark.parametrize("session", _sessions(), ids=lambda session: session.name)
def test_documented_commands_run(
    session: Session, machine: Machine, wheel: Path, tmp_path: Path
) -> None:
    environment = dict(machine.environment)
    if not session.installs_itself:
        environment["PATH"] = f"{machine.venv_bin}{os.pathsep}{environment['PATH']}"

    result = subprocess.run(
        ["bash", "--noprofile", "--norc", "-c", _script(session, wheel)],
        cwd=tmp_path,
        env=environment,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=300,
    )

    tail = f"{result.stdout[-4000:]}\n{result.stderr[-4000:]}"
    assert result.returncode == 0, f"{session.name} exited {result.returncode}\n{tail}"
    output = f"{result.stdout}\n{result.stderr}"
    assert not BROKEN.search(output), output


def test_every_skipped_command_is_still_documented() -> None:
    documented = {_command(line) for text in _pages().values() for line in text.splitlines()}
    assert set(SKIPPED) - documented == set()


def test_every_code_fence_is_plain() -> None:
    unreadable = [
        f"{page}: {line}"
        for page, text in _pages().items()
        for line in text.splitlines()
        if FENCE_LINE.match(line) and not PLAIN_FENCE.fullmatch(line)
    ]
    assert unreadable == [], "the check would skip this block: write the fence as ```language"


def test_every_code_block_names_its_language() -> None:
    unnamed = [
        f"{page}:{text.count(chr(10), 0, fence.start()) + 1}"
        for page, text in _pages().items()
        for fence in FENCE.finditer(text)
        if not fence[2].strip()
    ]
    assert unnamed == [], "name the language, or the check cannot tell whether to run the block"
