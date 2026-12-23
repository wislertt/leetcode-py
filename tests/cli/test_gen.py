import re
import tempfile
from pathlib import Path

import pytest
from typer.testing import CliRunner

from leetcode_py.cli.main import app

runner = CliRunner()


def test_gen_help():
    result = runner.invoke(app, ["gen", "--help"])
    assert result.exit_code == 0
    # Remove ANSI color codes for reliable string matching
    clean_output = re.sub(r"\x1b\[[0-9;]*m", "", result.stdout)
    assert "--problem-num" in clean_output
    assert "--problem-slug" in clean_output
    assert "--problem-tag" in clean_output
    assert "--difficulty" in clean_output
    assert "--all" in clean_output


def test_gen_no_options():
    result = runner.invoke(app, ["gen"])
    assert result.exit_code == 1
    assert (
        "Exactly one of --problem-num, --problem-slug, --problem-tag, or --all is required"
        in result.stderr
    )


@pytest.mark.parametrize(
    "args",
    [
        ["-n", "1", "-s", "two-sum"],
        ["-n", "1", "-t", "grind-75"],
        ["-s", "two-sum", "-t", "grind-75"],
        ["-n", "1", "--all"],
    ],
)
def test_gen_multiple_options(args):
    result = runner.invoke(app, ["gen", *args])
    assert result.exit_code == 1
    assert (
        "Exactly one of --problem-num, --problem-slug, --problem-tag, or --all is required"
        in result.stderr
    )


@pytest.mark.parametrize(
    "args,expected_problems,expected_count",
    [
        (["-n", "1"], ["two_sum"], "1 successful, 0 failed"),
        (["-n", "1", "-n", "125"], ["two_sum", "valid_palindrome"], "2 successful, 0 failed"),
    ],
)
def test_gen_by_numbers(args, expected_problems, expected_count):
    with tempfile.TemporaryDirectory() as temp_dir:
        result = runner.invoke(app, ["gen", *args, "-o", temp_dir, "--force"])
        assert result.exit_code == 0

        for problem in expected_problems:
            assert f"Generated problem: {problem}" in result.stdout
            problem_dir = Path(temp_dir) / problem
            assert problem_dir.exists()
            assert (problem_dir / "solution.py").exists()

        assert f"Completed: {expected_count}" in result.stdout


@pytest.mark.parametrize(
    "args,expected_problems,expected_count",
    [
        (["-s", "valid_palindrome"], ["valid_palindrome"], "1 successful, 0 failed"),
        (
            ["-s", "two_sum", "-s", "valid_palindrome"],
            ["two_sum", "valid_palindrome"],
            "2 successful, 0 failed",
        ),
    ],
)
def test_gen_by_slugs(args, expected_problems, expected_count):
    with tempfile.TemporaryDirectory() as temp_dir:
        result = runner.invoke(app, ["gen", *args, "-o", temp_dir, "--force"])
        assert result.exit_code == 0

        for problem in expected_problems:
            assert f"Generated problem: {problem}" in result.stdout
            problem_dir = Path(temp_dir) / problem
            assert problem_dir.exists()
            assert (problem_dir / "solution.py").exists()

        assert f"Completed: {expected_count}" in result.stdout


def test_gen_by_tag():
    with tempfile.TemporaryDirectory() as temp_dir:
        result = runner.invoke(app, ["gen", "-t", "grind-75", "-o", temp_dir, "--force"])
        assert result.exit_code == 0
        assert "Found" in result.stdout
        assert "problems with tag 'grind-75'" in result.stdout
        assert "Generated problem:" in result.stdout
        assert "successful" in result.stdout


def test_gen_with_difficulty_filter():
    with tempfile.TemporaryDirectory() as temp_dir:
        result = runner.invoke(
            app, ["gen", "-t", "grind-75", "-d", "Easy", "-o", temp_dir, "--force"]
        )
        assert result.exit_code == 0
        assert "Found" in result.stdout
        assert "Filtered to" in result.stdout
        assert "problems with difficulty 'Easy'" in result.stdout


@pytest.mark.parametrize(
    "args,expected_error",
    [
        (["-n", "99999"], "Problem number 99999 not found"),
        (["-t", "nonexistent"], "No problems found with tag 'nonexistent'"),
    ],
)
def test_gen_invalid_inputs(args, expected_error):
    result = runner.invoke(app, ["gen", *args])
    assert result.exit_code == 1
    assert expected_error in result.stderr


def test_gen_unknown_difficulty(tmp_path):
    result = runner.invoke(app, ["gen", "-t", "grind-75", "-d", "Nope", "-o", str(tmp_path)])
    assert result.exit_code == 1
    assert "Unknown difficulty 'Nope'. Valid values: Easy, Medium, Hard" in result.stderr
    assert list(tmp_path.iterdir()) == []


@pytest.mark.parametrize("difficulty", ["Easy", "easy", "EASY", ""])
def test_gen_accepted_difficulty_spellings(difficulty, tmp_path):
    result = runner.invoke(
        app, ["gen", "-n", "1", "-d", difficulty, "-o", str(tmp_path), "--no-check"]
    )
    assert result.exit_code == 0
    assert (tmp_path / "two_sum").is_dir()


def test_gen_existing_problem_without_force():
    with tempfile.TemporaryDirectory() as temp_dir:
        # First generation should succeed
        result1 = runner.invoke(app, ["gen", "-n", "1", "-o", temp_dir, "--force"])
        assert result1.exit_code == 0

        # Second generation without --force should fail
        result2 = runner.invoke(app, ["gen", "-n", "1", "-o", temp_dir])
        assert result2.exit_code == 1
        assert "already exists" in result2.stderr
        assert "Completed: 0 successful, 1 failed" in result2.stdout


def test_gen_mixed_success_failure():
    with tempfile.TemporaryDirectory() as temp_dir:
        # Create one problem first
        runner.invoke(app, ["gen", "-n", "1", "-o", temp_dir, "--force"])

        # Try to generate existing + new problem without force
        result = runner.invoke(app, ["gen", "-n", "1", "-n", "125", "-o", temp_dir])
        assert result.exit_code == 1
        assert "already exists" in result.stderr
        assert "Generated problem: valid_palindrome" in result.stdout
        assert "Completed: 1 successful, 1 failed" in result.stdout


def test_gen_default_output_directory():
    # Test that default output is current directory
    result = runner.invoke(app, ["gen", "--help"])
    assert result.exit_code == 0
    # The help should show the default value
    assert "Output directory" in result.stdout


def test_gen_formats_created_problems_when_another_fails(tmp_path):
    clean, partial = tmp_path / "clean", tmp_path / "partial"
    assert runner.invoke(app, ["gen", "-n", "125", "-o", str(clean)]).exit_code == 0
    runner.invoke(app, ["gen", "-n", "1", "-o", str(partial), "--no-check"])
    untouched = (partial / "two_sum" / "solution.py").read_bytes()

    result = runner.invoke(app, ["gen", "-n", "1", "-n", "125", "-o", str(partial)])

    assert result.exit_code == 1
    assert "Running format and check..." in result.stdout
    for file in ("solution.py", "test_solution.py", "helpers.py"):
        formatted = (clean / "valid_palindrome" / file).read_text(encoding="utf-8")
        assert (partial / "valid_palindrome" / file).read_text(encoding="utf-8") == formatted
    assert (partial / "two_sum" / "solution.py").read_bytes() == untouched


def test_gen_existing_problem_error_says_force_replaces_solution(tmp_path):
    args = ["gen", "-n", "1", "-o", str(tmp_path), "--no-check"]
    runner.invoke(app, args)

    result = runner.invoke(app, args)

    assert result.exit_code == 1
    assert (
        "Error: Problem 'two_sum' already exists. "
        "Use --force to overwrite it, including your own solution.py."
    ) in result.stderr


def _help_text(command: str) -> str:
    # The help is a wrapped, boxed table, so drop colors, borders and line breaks
    output = runner.invoke(app, [command, "--help"]).stdout
    return " ".join(re.sub(r"\x1b\[[0-9;]*m|[│╭╮╰╯─|]", "", output).split())


def test_gen_help_says_force_replaces_solution():
    assert "Overwrite existing problem files, including your own solution.py" in _help_text("gen")


def test_gen_says_when_difficulty_matches_no_problem(tmp_path):
    result = runner.invoke(app, ["gen", "-n", "1", "-d", "Hard", "-o", str(tmp_path)])

    assert result.exit_code == 0
    assert "No problems matched difficulty 'Hard'" in result.stderr


def test_gen_says_when_tag_and_difficulty_match_no_problem(tmp_path, easy_only_tag):
    result = runner.invoke(app, ["gen", "-t", easy_only_tag, "-d", "Hard", "-o", str(tmp_path)])

    assert result.exit_code == 0
    assert "No problems matched tag 'easy-only' and difficulty 'Hard'" in result.stderr


def test_gen_help_says_what_problem_slug_takes():
    text = _help_text("gen")
    assert "Problem name(s) as the folder is named, e.g. two_sum" in text
    assert "Problem slug(s)" not in text
