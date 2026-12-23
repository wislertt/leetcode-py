import json
import socket
import subprocess
from typing import Any
from unittest.mock import Mock, patch

import pytest
import requests
from typer.testing import CliRunner

from leetcode_py.cli.main import app
from scripts.check_live_scrape import (
    HOW_TO_TELL,
    Failure,
    find_failure,
    find_not_found_failure,
    main,
)

SLUG = "two-sum"
QUESTION = {
    "questionFrontendId": "1",
    "title": "Two Sum",
    "titleSlug": SLUG,
    "content": (
        "<p>Add two numbers.</p>"
        "<p><strong>Example 1:</strong></p><pre><strong>Input:</strong> nums = [2,7]</pre>"
        "<p><strong>Constraints:</strong></p><ul><li>2 numbers</li></ul>"
    ),
    "isPaidOnly": False,
    "difficulty": "Easy",
    "topicTags": [{"name": "Array"}],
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


def _scrape(answer: requests.Response | Exception) -> Failure | None:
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
    assert str(_scrape(answer)).startswith("LeetCode blocked us: ")


@pytest.mark.parametrize(
    "broken",
    [
        {"getaddrinfo": Mock(side_effect=socket.gaierror(8, "nodename nor servname provided"))},
        {
            "getaddrinfo": Mock(return_value=[(socket.AF_INET, socket.SOCK_STREAM, 6, "", ())]),
            "socket.connect": Mock(side_effect=ConnectionRefusedError(61, "Connection refused")),
        },
    ],
    ids=["dns", "refused"],
)
def test_an_unreachable_leetcode_is_named(
    broken: dict[str, Mock], monkeypatch: pytest.MonkeyPatch
) -> None:
    for name, replacement in broken.items():
        monkeypatch.setattr(f"socket.{name}", replacement)
    result = CliRunner().invoke(app, ["scrape", "-s", SLUG])
    failure = find_failure(result.exit_code, result.stdout, result.stderr, SLUG)
    assert str(failure).startswith("LeetCode could not be reached: ")


RETRIES = (
    "HTTPSConnectionPool(host='leetcode.com', port=443): Max retries exceeded with url: /graphql"
)


@pytest.mark.parametrize(
    "error",
    [
        requests.ConnectionError(
            "Connection aborted.", ConnectionResetError(54, "Connection reset by peer")
        ),
        requests.exceptions.ChunkedEncodingError(
            "Connection broken: IncompleteRead(3 bytes read, 97 more expected)"
        ),
        requests.exceptions.SSLError(
            f"{RETRIES} (Caused by SSLError(SSLEOFError(8, 'EOF occurred in violation')))"
        ),
        requests.exceptions.SSLError("[SSL: DECRYPTION_FAILED_OR_BAD_RECORD_MAC] bad record mac"),
        requests.exceptions.ProxyError(
            f"{RETRIES} (Caused by ProxyError('Unable to connect to proxy', "
            "OSError('Tunnel connection failed: 403 Forbidden')))"
        ),
    ],
    ids=["reset", "cut-short", "tls-handshake", "tls-read", "proxy"],
)
def test_a_broken_connection_is_not_ours(error: Exception) -> None:
    assert str(_scrape(error)).startswith("LeetCode could not be reached: ")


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
        _question(topicTags=[]),
        _question(content="<p>Add two numbers.</p>"),
        KeyError("data"),
    ],
    ids=[
        "400",
        "404",
        "graphql",
        "not-found",
        "no-title",
        "wrong-slug",
        "no-python",
        "no-topics",
        "no-examples",
        "crash",
    ],
)
def test_any_other_failure_is_ours(answer: requests.Response | Exception) -> None:
    assert str(_scrape(answer)).startswith("our code broke: ")


def test_output_that_is_not_json_is_ours() -> None:
    assert str(find_failure(0, "Two Sum", "", SLUG)).startswith("our code broke: ")


NOT_FOUND = "Error: Problem slug 'two-sum' not found"


@pytest.mark.parametrize(
    "exit_code, stderr, expected",
    [
        (1, f"{NOT_FOUND}\n", None),
        (0, "", "our code broke: "),
        (1, "Error fetching problem: 403 Client Error: Forbidden\n", "LeetCode blocked us: "),
        (1, "Error fetching problem: LeetCode sent an unexpected response\n", "our code broke: "),
    ],
    ids=["not-found", "found", "403", "unexpected"],
)
def test_a_problem_that_does_not_exist(exit_code: int, stderr: str, expected: str | None) -> None:
    failure = find_not_found_failure(exit_code, stderr, NOT_FOUND)
    assert failure is None if expected is None else str(failure).startswith(expected)


@pytest.mark.parametrize(
    "answers, exit_code, annotation",
    [
        ([_response(403, "Forbidden")] * 4, 0, "::warning::LeetCode blocked us: "),
        ([_response(400, "")] * 4, 1, "::error::our code broke: "),
        ([_response(403, "Forbidden")] * 3 + [_response(400, "")], 1, "::error::our code broke: "),
    ],
    ids=["blocked", "broken", "blocked-then-broken"],
)
def test_only_our_own_failure_fails_the_check(
    answers: list[requests.Response],
    exit_code: int,
    annotation: str,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    def run_lcpy(command: list[str], **_: Any) -> subprocess.CompletedProcess[str]:
        result = CliRunner().invoke(app, command[1:])
        return subprocess.CompletedProcess(command, result.exit_code, result.stdout, result.stderr)

    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    monkeypatch.setattr("subprocess.run", run_lcpy)
    with patch("requests.post", side_effect=answers):
        assert main() == exit_code
    output = capsys.readouterr().out
    assert annotation in output
    assert output.count(HOW_TO_TELL) == output.count("::warning::")
