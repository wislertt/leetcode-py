import json
import re
from unittest.mock import Mock, patch

import pytest
import requests
from typer.testing import CliRunner

from leetcode_py.cli.main import app

runner = CliRunner()


def test_scrape_help():
    result = runner.invoke(app, ["scrape", "--help"])
    assert result.exit_code == 0
    # Remove ANSI color codes for reliable string matching
    clean_output = re.sub(r"\x1b\[[0-9;]*m", "", result.stdout)
    assert "--problem-num" in clean_output
    assert "--problem-slug" in clean_output


def test_scrape_no_options():
    result = runner.invoke(app, ["scrape"])
    assert result.exit_code == 1
    assert "Exactly one of --problem-num or --problem-slug is required" in result.stderr


def test_scrape_multiple_options():
    result = runner.invoke(app, ["scrape", "-n", "1", "-s", "two-sum"])
    assert result.exit_code == 1
    assert "Exactly one of --problem-num or --problem-slug is required" in result.stderr


@pytest.mark.parametrize(
    "args, expected_number, expected_title, expected_slug, expected_difficulty",
    [
        (["-n", "205"], "205", "Isomorphic Strings", "isomorphic-strings", "Easy"),
        (["-s", "two-sum"], "1", "Two Sum", "two-sum", "Easy"),
    ],
)
@pytest.mark.usefixtures("saved_leetcode")
def test_scrape_success(args, expected_number, expected_title, expected_slug, expected_difficulty):
    result = runner.invoke(app, ["scrape", *args])

    assert result.exit_code == 0

    # Parse JSON output
    data = json.loads(result.stdout)

    # Verify problem data
    assert data["number"] == expected_number
    assert data["title"] == expected_title
    assert data["slug"] == expected_slug
    assert data["difficulty"] == expected_difficulty

    # Verify structure for number-based test only
    if "-n" in args:
        assert "Hash Table" in data["topics"]
        assert "String" in data["topics"]
        assert data["description"]  # Should have description
        assert data["examples"]  # Should have examples
        assert data["constraints"]  # Should have constraints


@pytest.mark.parametrize(
    "args, expected_error",
    [
        (["-n", "999999"], "Problem number 999999 not found"),
        (["-s", "nonexistent-problem"], "Problem slug 'nonexistent-problem' not found"),
    ],
)
@pytest.mark.usefixtures("saved_leetcode")
def test_scrape_not_found(args, expected_error):
    result = runner.invoke(app, ["scrape", *args])

    assert result.exit_code == 1
    assert result.stderr == f"Error: {expected_error}\n"


PREMIUM_SEARCH = {
    "questionList": {
        "data": [{"questionFrontendId": "156", "titleSlug": "binary-tree-upside-down"}]
    }
}
PREMIUM_QUESTION = {
    "question": {
        "questionFrontendId": "156",
        "title": "Binary Tree Upside Down",
        "titleSlug": "binary-tree-upside-down",
        "content": None,
        "isPaidOnly": True,
        "difficulty": "Medium",
        "topicTags": [{"name": "Tree"}],
        "codeSnippets": None,
        "exampleTestcases": None,
    }
}


def json_response(data):
    return Mock(status_code=200, json=Mock(return_value={"data": data}))


@pytest.mark.parametrize(
    "args, payloads",
    [
        (["-n", "156"], [PREMIUM_SEARCH, PREMIUM_QUESTION]),
        (["-s", "binary-tree-upside-down"], [PREMIUM_QUESTION]),
    ],
)
def test_scrape_premium(args, payloads):
    with patch("requests.post", side_effect=[json_response(payload) for payload in payloads]):
        result = runner.invoke(app, ["scrape", *args])

    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr == (
        "Error: Problem 156 (binary-tree-upside-down) is premium: LeetCode gives no statement\n"
    )


FREE_QUESTION = {
    "questionFrontendId": "1",
    "title": "Two Sum",
    "titleSlug": "two-sum",
    "content": "<p>Add two numbers.</p>",
    "isPaidOnly": False,
    "difficulty": "Easy",
    "topicTags": [],
    "codeSnippets": [{"langSlug": "python3", "code": "class Solution:"}],
    "exampleTestcases": "[2,7]\n9",
}


def scrape_question(question):
    with patch("requests.post", return_value=json_response({"question": question})):
        return runner.invoke(app, ["scrape", "-s", "two-sum"])


@pytest.mark.parametrize(
    "missing", [{"content": None}, {"content": ""}, {"codeSnippets": None}, {"codeSnippets": []}]
)
@pytest.mark.parametrize(
    "paid, expected_error",
    [
        (True, "Error: Problem 1 (two-sum) is premium: LeetCode gives no statement\n"),
        (
            False,
            "Error fetching problem: LeetCode's response was incomplete: "
            "no statement or no code list for free problem 1 (two-sum)\n",
        ),
    ],
    ids=["premium", "free"],
)
def test_scrape_statement_or_code_list_missing(missing, paid, expected_error):
    result = scrape_question(FREE_QUESTION | {"isPaidOnly": paid} | missing)

    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr == expected_error


@pytest.mark.parametrize("field", ["content", "codeSnippets"])
def test_scrape_free_problem_with_absent_field(field):
    result = scrape_question({k: v for k, v in FREE_QUESTION.items() if k != field})

    assert result.exit_code == 1
    assert "LeetCode's response was incomplete" in result.stderr


def test_scrape_non_python_problem_has_null_python_code():
    snippets = [{"langSlug": "mysql", "code": "# Write your MySQL query"}]
    result = scrape_question(FREE_QUESTION | {"codeSnippets": snippets})

    assert result.exit_code == 0
    assert json.loads(result.stdout)["python_code"] is None


def forbidden_response():
    response = requests.Response()
    response.status_code, response.reason = 403, "Forbidden"
    return response


@pytest.mark.parametrize("args", [["-n", "4"], ["-s", "two-sum"]])
@pytest.mark.parametrize(
    "outcome, expected_error",
    [
        (forbidden_response(), "403 Client Error: Forbidden"),
        (requests.Timeout("timed out"), "timed out"),
    ],
    ids=["403", "timeout"],
)
def test_scrape_failed_lookup(args, outcome, expected_error):
    with patch("requests.post", side_effect=[outcome]):
        result = runner.invoke(app, ["scrape", *args])

    assert result.exit_code == 1
    assert result.stderr.startswith(f"Error fetching problem: {expected_error}")
