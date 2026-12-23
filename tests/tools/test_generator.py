import json
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest
import typer

from leetcode_py.cli.utils.resources import get_problems_json_path, get_template_path
from leetcode_py.tools.generator import (
    batch_format_and_check,
    check_problem_exists,
    generate_problem,
    load_json_data,
    validate_problem_name,
)


def generate_two_sum_copy(tmp_path: Path, **tags: object) -> str:
    """Generate two_sum under a name no tag lists, and return its README."""
    data = load_json_data(get_problems_json_path() / "two_sum.json")
    del data["_tags"]
    data |= {"problem_name": "untagged_problem", **tags}
    json_path = tmp_path / "untagged_problem.json"
    json_path.write_text(json.dumps(data), encoding="utf-8")
    generate_problem(json_path, get_template_path(), tmp_path / "out")
    return (tmp_path / "out/untagged_problem/README.md").read_text(encoding="utf-8")


class TestGenerator:
    @pytest.mark.parametrize("tags", [{}, {"_tags": {"list": []}}])
    def test_a_problem_without_tags_gets_no_tags_line(self, tmp_path: Path, tags: dict):
        readme = generate_two_sum_copy(tmp_path, **tags)

        assert "**Tags:**" not in readme
        assert "**Topics:** Array, Hash Table\n\n**LeetCode:**" in readme

    def test_a_problem_with_tags_keeps_its_tags_line(self, tmp_path: Path):
        readme = generate_two_sum_copy(tmp_path, _tags={"list": ["a", "b"]})

        assert "**Topics:** Array, Hash Table\n**Tags:** a, b\n\n**LeetCode:**" in readme

    def test_load_json_data_success(self, tmp_path: Path):
        json_path = tmp_path / "data.json"
        json_path.write_text(json.dumps({"problem_name": "test"}), encoding="utf-8")

        data = load_json_data(json_path)
        assert data == {"problem_name": "test"}

    def test_load_json_data_real_file(self):
        real_json_path = get_problems_json_path() / "two_sum.json"

        data = load_json_data(real_json_path)

        assert data["problem_name"] == "two_sum"
        assert data["solution_class_name"] == "Solution"
        assert data["problem_number"] == "1"
        assert data["problem_title"] == "Two Sum"

    def test_load_json_data_file_not_found(self):
        with pytest.raises(typer.Exit):
            load_json_data(Path("/nonexistent/file.json"))

    def test_load_json_data_invalid_json(self, tmp_path: Path):
        json_path = tmp_path / "invalid.json"
        json_path.write_text("invalid json", encoding="utf-8")

        with pytest.raises(typer.Exit):
            load_json_data(json_path)

    def test_check_problem_exists_force_true(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir)
            problem_dir = output_dir / "test_problem"
            problem_dir.mkdir()

            # Should not raise with force=True
            check_problem_exists("test_problem", output_dir, force=True)

    def test_check_problem_exists_no_conflict(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir)

            # Should not raise when problem doesn't exist
            check_problem_exists("nonexistent_problem", output_dir, force=False)

    def test_check_problem_exists_conflict(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir)
            problem_dir = output_dir / "test_problem"
            problem_dir.mkdir()

            with pytest.raises(typer.Exit):
                check_problem_exists("test_problem", output_dir, force=False)

    @pytest.mark.parametrize("problem_name", ["two_sum", "unknown", "lru_cache2"])
    def test_validate_problem_name_valid(self, problem_name: str):
        validate_problem_name(problem_name)

    @pytest.mark.parametrize(
        "problem_name", ["", "../x", "a/b", "/etc", "Two_Sum", "1_two_sum", "two-sum", "a\\b"]
    )
    def test_validate_problem_name_invalid(self, problem_name: str):
        with pytest.raises(typer.Exit):
            validate_problem_name(problem_name)

    @pytest.mark.parametrize("problem_name", ["../outside", "a/../../outside"])
    def test_check_problem_exists_rejects_path_escape(self, problem_name: str):
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "output"
            output_dir.mkdir()

            with pytest.raises(typer.Exit):
                check_problem_exists(problem_name, output_dir, force=False)

    def test_generate_problem_rejects_invalid_name(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_json = Path(temp_dir) / "bad.json"
            temp_json.write_text(json.dumps({"problem_name": "../escape"}))
            output_dir = Path(temp_dir) / "output"
            output_dir.mkdir()

            with pytest.raises(typer.Exit):
                generate_problem(temp_json, get_template_path(), output_dir)

            assert not (Path(temp_dir) / "escape").exists()

    def test_generate_problem_real_integration(self):
        # Use real paths from the project
        real_json_path = get_problems_json_path() / "two_sum.json"
        real_template_path = get_template_path()

        with tempfile.TemporaryDirectory() as temp_dir:
            # Copy real JSON to temp location
            temp_json = Path(temp_dir) / "two_sum.json"
            shutil.copy2(real_json_path, temp_json)

            # Copy entire template directory (including cookiecutter.json)
            temp_template = Path(temp_dir) / "template"
            shutil.copytree(real_template_path, temp_template)

            output_dir = Path(temp_dir) / "output"
            output_dir.mkdir()

            # Generate problem
            generate_problem(temp_json, temp_template, output_dir, force=True)

            # Assert files were created
            problem_dir = output_dir / "two_sum"
            assert problem_dir.exists()
            assert (problem_dir / "README.md").exists()
            assert (problem_dir / "solution.py").exists()
            assert (problem_dir / "test_solution.py").exists()
            assert (problem_dir / "helpers.py").exists()
            assert (problem_dir / "__init__.py").exists()

            # Assert content is correct
            solution_content = (problem_dir / "solution.py").read_text()
            assert "class Solution:" in solution_content
            assert (
                "def two_sum(self, nums: list[int], target: int) -> list[int]:" in solution_content
            )

            readme_content = (problem_dir / "README.md").read_text()
            assert "# Two Sum" in readme_content
            assert "Given an array of integers" in readme_content

    def test_generate_problem_leaves_out_template_bytecode(self, tmp_path: Path):
        template_dir = tmp_path / "leetcode"
        shutil.copytree(
            get_template_path(), template_dir, ignore=shutil.ignore_patterns("json", "__pycache__")
        )
        pycache = template_dir / "{{cookiecutter.problem_name}}" / "__pycache__"
        pycache.mkdir()
        (pycache / "__init__.cpython-313.pyc").write_bytes(b"\x00")

        output_dir = tmp_path / "output"
        generate_problem(get_problems_json_path() / "two_sum.json", template_dir, output_dir)

        assert {path.name for path in (output_dir / "two_sum").iterdir()} == {
            "README.md",
            "__init__.py",
            "helpers.py",
            "playground.ipynb",
            "solution.py",
            "test_solution.py",
        }

    def test_generate_problem_writes_template_braces_as_text(self, tmp_path: Path):
        text = "`{{a,b},{b,c}}`, `{% x %}` and `{# y #}`"
        data = load_json_data(get_problems_json_path() / "two_sum.json")
        data["readme_description"] = text
        data["_readme_examples"]["list"][0]["content"] = text
        json_path = tmp_path / "two_sum.json"
        json_path.write_text(json.dumps(data), encoding="utf-8")

        generate_problem(json_path, get_template_path(), tmp_path / "out")

        readme = (tmp_path / "out" / "two_sum" / "README.md").read_text(encoding="utf-8")
        assert readme.count(text) == 2

    def test_batch_format_and_check_ignores_missing_imports_quietly(
        self, tmp_path: Path, capfd: pytest.CaptureFixture[str]
    ):
        (tmp_path / "solution.py").write_text("import not_installed\n\nnot_installed.run()\n")

        batch_format_and_check([tmp_path])

        captured = capfd.readouterr()
        output = captured.out + captured.err
        assert "All checks passed!" in output
        assert "warning[" not in output
        assert "error[" not in output

    def test_batch_format_and_check_fits_the_windows_command_limit(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ):
        directories = [tmp_path / f"problem_{number:04}_{'x' * 60}" for number in range(600)]
        for directory in directories:
            directory.mkdir()
        commands: list[list[str]] = []

        def record(command: list[str], **_: object) -> subprocess.CompletedProcess[str]:
            commands.append(command)
            return subprocess.CompletedProcess(command, 0)

        monkeypatch.setattr(subprocess, "run", record)
        batch_format_and_check(directories)

        assert max(len(subprocess.list2cmdline(command)) for command in commands) < 32_767
        for tool in (["ruff", "format"], ["ruff", "check"], ["ty", "check"]):
            checked = [
                argument
                for command in commands
                if [Path(command[0]).stem, command[1]] == tool
                for argument in command
                if argument.startswith(str(tmp_path))
            ]
            assert checked == [str(directory) for directory in directories]
