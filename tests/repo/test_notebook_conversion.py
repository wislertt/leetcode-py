from pathlib import Path

import pytest
import typer
from bake.cli.common.context import context

from bakefile import bakebook

EMPTY_NOTEBOOK = '{"cells": [], "metadata": {}, "nbformat": 4, "nbformat_minor": 5}'
LOG_SQLITE_CONNECTIONS = """
import os, sys
from pathlib import Path

def log_connection(event, args):
    if event == "sqlite3.connect":
        log = Path(os.environ["SQLITE_LOG_DIR"], f"{os.getpid()}.log")
        with log.open("a", encoding="utf-8") as file:
            file.write(f"{args[0]}\\n")

sys.addaudithook(log_connection)
"""


@pytest.fixture
def notebooks(tmp_path: Path) -> list[Path]:
    paths = [tmp_path / f"problem_{number:02}" / "playground.ipynb" for number in range(21)]
    for path in paths:
        path.parent.mkdir()
        path.write_text(EMPTY_NOTEBOOK, encoding="utf-8")
    return paths


class TestConvertNotebooksToPython:
    def test_replaces_every_notebook(self, notebooks: list[Path], tmp_path: Path) -> None:
        with context():
            bakebook._convert_notebooks_to_python(tmp_path)

        assert not any(path.exists() for path in notebooks)
        assert all(path.with_suffix(".py").exists() for path in notebooks)

    def test_a_failed_batch_leaves_every_notebook(
        self, notebooks: list[Path], tmp_path: Path
    ) -> None:
        notebooks[0].write_text("not a notebook", encoding="utf-8")

        with context(), pytest.raises(typer.Exit):
            bakebook._convert_notebooks_to_python(tmp_path)

        assert all(path.exists() for path in notebooks)

    @pytest.mark.usefixtures("notebooks")
    def test_batches_share_no_jupyter_state(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        user_dir, hook_dir, log_dir = (tmp_path / name for name in ("user", "hook", "log"))
        ipython_dir = user_dir / "ipython"
        for path in (ipython_dir, hook_dir, log_dir):
            path.mkdir(parents=True)
        (hook_dir / "sitecustomize.py").write_text(LOG_SQLITE_CONNECTIONS, encoding="utf-8")
        monkeypatch.setenv("PYTHONPATH", str(hook_dir))
        monkeypatch.setenv("SQLITE_LOG_DIR", str(log_dir))
        monkeypatch.setenv("IPYTHONDIR", str(ipython_dir))
        monkeypatch.setenv("JUPYTER_CONFIG_DIR", str(user_dir / "config"))
        monkeypatch.setenv("JUPYTER_DATA_DIR", str(user_dir / "data"))

        with context():
            bakebook._convert_notebooks_to_python(tmp_path)

        databases = [set(log.read_text(encoding="utf-8").splitlines()) for log in log_dir.iterdir()]
        assert len(databases) == 2
        assert databases[0].isdisjoint(databases[1])
        assert list(user_dir.rglob("*")) == [ipython_dir]

    def test_a_dry_run_leaves_every_notebook(
        self, notebooks: list[Path], tmp_path: Path, capfd: pytest.CaptureFixture[str]
    ) -> None:
        with context(dry_run=True):
            bakebook._convert_notebooks_to_python(tmp_path)

        assert capfd.readouterr().err.count("jupytext --to py:percent") == 2
        assert all(path.exists() for path in notebooks)
        assert not list(tmp_path.rglob("*.py"))
