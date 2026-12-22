import json
from typing import Any
from unittest.mock import patch

import pytest
import requests
from typer.testing import CliRunner

from leetcode_py.cli.main import app
from scripts.check_live_scrape import find_failure

SLUG = "two-sum"
QUESTION = {
    "questionFrontendId": "1",
    "title": "Two Sum",
    "titleSlug": SLUG,
    "content": "<p>Add two numbers.</p>",
    "isPaidOnly": False,
    "difficulty": "Easy",
    "topicTags": [],
    "codeSnippets": [{"langSlug": "python3", "code": "class Solution:"}],
    "exampleTestcases": "[2,7]\n9",
}


def _response(status: int, body: str) -> requests.Response:
    response = requests.Response()
    response.status_code = status
    response.url = "https://leetcode.com/graphql"
    response._content = body.encode()
    return response


def _question(**changes: Any) -> requests.Response:
    return _response(200, json.dumps({"data": {"question": QUESTION | changes}}))


def _scrape(answer: requests.Response | Exception) -> str | None:
    with patch("requests.post", side_effect=[answer]):
        result = CliRunner().invoke(app, ["scrape", "-s", SLUG])
    return find_failure(result.exit_code, result.stdout, result.stderr, SLUG)


def test_a_complete_problem_is_no_failure() -> None:
    assert _scrape(_question()) is None


@pytest.mark.parametrize(
    "answer",
    [
        _response(403, "Forbidden"),
        _response(429, "Too Many Requests"),
        _response(500, ""),
        _response(503, ""),
        _response(200, "<html>Just a moment...</html>"),
        _response(200, ""),
        requests.ReadTimeout("HTTPSConnectionPool(host='leetcode.com'): Read timed out."),
        requests.ConnectTimeout("Connection to leetcode.com timed out. (connect timeout=30)"),
    ],
    ids=["403", "429", "500", "503", "html", "empty", "read-timeout", "connect-timeout"],
)
def test_a_refusal_by_leetcode_is_named(answer: requests.Response | Exception) -> None:
    assert (_scrape(answer) or "").startswith("LeetCode blocked us: ")


@pytest.mark.parametrize(
    "answer",
    [
        _response(400, ""),
        _response(404, ""),
        _response(200, '{"errors": [{"message": "Cannot query field"}]}'),
        _response(200, '{"data": {"question": null}}'),
        _question(title=None),
        _question(titleSlug="add-two-numbers"),
        _question(codeSnippets=[{"langSlug": "java", "code": "class Solution"}]),
        KeyError("data"),
    ],
    ids=["400", "404", "graphql", "not-found", "no-title", "wrong-slug", "no-python", "crash"],
)
def test_any_other_failure_is_ours(answer: requests.Response | Exception) -> None:
    assert (_scrape(answer) or "").startswith("our code broke: ")


def test_output_that_is_not_json_is_ours() -> None:
    assert (find_failure(0, "Two Sum", "", SLUG) or "").startswith("our code broke: ")
