import re

import pytest
from typer.testing import CliRunner

from leetcode_py.cli.main import app

runner = CliRunner()


def test_list_help():
    result = runner.invoke(app, ["list", "--help"])
    assert result.exit_code == 0
    # Remove ANSI color codes for reliable string matching
    clean_output = re.sub(r"\x1b\[[0-9;]*m", "", result.stdout)
    assert "--tag" in clean_output
    assert "--difficulty" in clean_output


def test_list_all_problems():
    result = runner.invoke(app, ["list"])
    assert result.exit_code == 0
    assert "LeetCode Problems" in result.stdout
    assert "Number" in result.stdout
    assert "Title" in result.stdout
    assert "Difficulty" in result.stdout


def test_list_by_tag():
    result = runner.invoke(app, ["list", "-t", "grind-75"])
    assert result.exit_code == 0
    assert "LeetCode Problems" in result.stdout
    assert "Two Sum" in result.stdout


def test_list_by_difficulty():
    result = runner.invoke(app, ["list", "-d", "Easy"])
    assert result.exit_code == 0
    assert "LeetCode Problems" in result.stdout
    assert "Easy" in result.stdout
    assert "Two Sum" in result.stdout


def test_list_invalid_tag():
    result = runner.invoke(app, ["list", "-t", "nonexistent-tag"])
    assert result.exit_code == 1
    assert "No problems found with tag 'nonexistent-tag'" in result.stderr


def test_list_unknown_difficulty():
    result = runner.invoke(app, ["list", "-d", "Nope"])
    assert result.exit_code == 1
    assert "Unknown difficulty 'Nope'. Valid values: Easy, Medium, Hard" in result.stderr


def test_list_completion_skips_difficulty_check():
    result = runner.invoke(
        app,
        prog_name="lcpy",
        env={"_LCPY_COMPLETE": "complete_zsh", "_TYPER_COMPLETE_ARGS": "lcpy list -d x -"},
    )
    assert "--tag" in result.stdout
    assert result.stderr == ""


@pytest.mark.parametrize("difficulty", ["Easy", "easy", "EASY", ""])
def test_list_accepted_difficulty_spellings(difficulty):
    result = runner.invoke(app, ["list", "-t", "grind-75", "-d", difficulty])
    assert result.exit_code == 0
    assert "Two Sum" in result.stdout


def test_list_combined_filters():
    result = runner.invoke(app, ["list", "-t", "grind-75", "-d", "Easy"])
    assert result.exit_code == 0
    assert "LeetCode Problems" in result.stdout
    assert "Two Sum" in result.stdout


def test_list_says_when_tag_and_difficulty_match_no_problem(easy_only_tag):
    result = runner.invoke(app, ["list", "-t", easy_only_tag, "-d", "Hard"])

    assert result.exit_code == 0
    assert "No problems matched tag 'easy-only' and difficulty 'Hard'" in result.stderr
