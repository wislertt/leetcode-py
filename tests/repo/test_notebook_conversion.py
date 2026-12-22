from pathlib import Path

import pytest
import typer
from bake.cli.common.context import context

from bakefile import bakebook

EMPTY_NOTEBOOK = '{"cells": [], "metadata": {}, "nbformat": 4, "nbformat_minor": 5}'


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

    def test_a_dry_run_leaves_every_notebook(
        self, notebooks: list[Path], tmp_path: Path, capfd: pytest.CaptureFixture[str]
    ) -> None:
        with context(dry_run=True):
            bakebook._convert_notebooks_to_python(tmp_path)

        assert capfd.readouterr().err.count("jupytext --to py:percent") == 2
        assert all(path.exists() for path in notebooks)
        assert not list(tmp_path.rglob("*.py"))
