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
def test_scrape_success_real_api(
    args, expected_number, expected_title, expected_slug, expected_difficulty
):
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
def test_scrape_not_found_real_api(args, expected_error):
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
    assert result.stderr == "Error: Problem 156 is premium: LeetCode gives no statement\n"


@pytest.mark.parametrize("args", [["-n", "4"], ["-s", "two-sum"]])
@pytest.mark.parametrize("failure", ["403 Forbidden", "timed out"])
def test_scrape_failed_lookup(args, failure):
    if failure == "timed out":
        post = Mock(side_effect=requests.Timeout(failure))
    else:
        response = requests.Response()
        response.status_code, response.reason = 403, "Forbidden"
        post = Mock(return_value=response)

    with patch("requests.post", post):
        result = runner.invoke(app, ["scrape", *args])

    assert result.exit_code == 1
    assert "Error fetching problem: " in result.stderr
    assert failure.split()[-1] in result.stderr
    assert "not found" not in result.stderr
