"""Run the real `lcpy scrape` against LeetCode, and fail only when our code is at fault."""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

LCPY = Path(sys.executable).with_name("lcpy")
# LeetCode's search for 4 also returns problem 651, "4 Keys Keyboard"
FOUND_CALLS = [
    ("-n", "4", "median-of-two-sorted-arrays"),
    ("-s", "valid-anagram", "valid-anagram"),
]
NOT_FOUND_CALLS = [
    ("-n", "999999", "Error: Problem number 999999 not found"),
    ("-s", "nonexistent-problem", "Error: Problem slug 'nonexistent-problem' not found"),
]
REQUIRED_FIELDS = (
    "number",
    "title",
    "difficulty",
    "topics",
    "description",
    "examples",
    "constraints",
    "python_code",
)
OUR_FAULT = "our code broke"
UNREACHABLE = re.compile(
    r"Failed to resolve|Failed to establish a new connection"
    r"|Connection aborted|Connection broken|SSLError|\[SSL: |ProxyError"
)
BLOCKED = re.compile(
    r"\b(403|429|5\d\d) (Client|Server) Error"
    r"|timed out"
    # the JSON decoder's position: LeetCode answered with a page that is not JSON
    r"|line \d+ column \d+ \(char \d+\)"
)


def _explain_error(exit_code: int, stderr: str) -> str:
    detail = " ".join(stderr.split()) or f"exit code {exit_code} with no message"
    if UNREACHABLE.search(detail):
        return f"LeetCode could not be reached: {detail}"
    if BLOCKED.search(detail):
        return f"LeetCode blocked us: {detail}"
    return f"{OUR_FAULT}: {detail}"


def find_failure(exit_code: int, stdout: str, stderr: str, slug: str) -> str | None:
    if exit_code != 0:
        return _explain_error(exit_code, stderr)

    try:
        problem = json.loads(stdout)
    except ValueError:
        return f"{OUR_FAULT}: the output is not JSON"
    if problem.get("slug") != slug:
        return f"{OUR_FAULT}: expected {slug}, got {problem.get('slug')}"
    missing = [field for field in REQUIRED_FIELDS if not problem.get(field)]
    return f"{OUR_FAULT}: no {', '.join(missing)}" if missing else None


def find_not_found_failure(exit_code: int, stderr: str, message: str) -> str | None:
    if exit_code == 0:
        return f"{OUR_FAULT}: expected {message!r}, got a problem"
    return None if stderr.strip() == message else _explain_error(exit_code, stderr)


def _scrape(option: str, value: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([LCPY, "scrape", option, value], capture_output=True, encoding="utf-8")


def _report(option: str, value: str, failure: str | None) -> bool:
    command = f"lcpy scrape {option} {value}"
    if failure is None:
        print(f"{command}: ok")
        return True
    is_ours = failure.startswith(OUR_FAULT)
    level = "error" if is_ours else "warning"
    annotation = f"::{level}::" if os.environ.get("GITHUB_ACTIONS") == "true" else ""
    print(f"{annotation}{failure} ({command})")
    return not is_ours


def main() -> int:
    passed = []
    for option, value, slug in FOUND_CALLS:
        result = _scrape(option, value)
        failure = find_failure(result.returncode, result.stdout, result.stderr, slug)
        passed.append(_report(option, value, failure))
    for option, value, message in NOT_FOUND_CALLS:
        result = _scrape(option, value)
        failure = find_not_found_failure(result.returncode, result.stderr, message)
        passed.append(_report(option, value, failure))
    return 0 if all(passed) else 1


if __name__ == "__main__":
    sys.exit(main())
