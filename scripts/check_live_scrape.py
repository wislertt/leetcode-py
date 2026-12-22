"""Run the real `lcpy scrape` against LeetCode, and say whose fault a failure is."""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

LCPY = Path(sys.executable).with_name("lcpy")
CALLS = [("-n", "205", "isomorphic-strings"), ("-s", "valid-anagram", "valid-anagram")]
REQUIRED_FIELDS = ("number", "title", "difficulty", "description", "python_code")
BLOCKED = re.compile(
    r"\b(403|429|5\d\d) (Client|Server) Error"
    r"|timed out"
    # the JSON decoder's position: LeetCode answered with a page that is not JSON
    r"|line \d+ column \d+ \(char \d+\)"
)


def find_failure(exit_code: int, stdout: str, stderr: str, slug: str) -> str | None:
    if exit_code != 0:
        detail = " ".join(stderr.split()) or f"exit code {exit_code} with no message"
        verdict = "LeetCode blocked us" if BLOCKED.search(detail) else "our code broke"
        return f"{verdict}: {detail}"

    try:
        problem = json.loads(stdout)
    except ValueError:
        return "our code broke: the output is not JSON"
    if problem.get("slug") != slug:
        return f"our code broke: expected {slug}, got {problem.get('slug')}"
    missing = [field for field in REQUIRED_FIELDS if not problem.get(field)]
    return f"our code broke: no {', '.join(missing)}" if missing else None


def main() -> int:
    failures = 0
    for option, value, slug in CALLS:
        command = f"lcpy scrape {option} {value}"
        result = subprocess.run(
            [LCPY, "scrape", option, value], capture_output=True, encoding="utf-8"
        )
        failure = find_failure(result.returncode, result.stdout, result.stderr, slug)
        if failure is None:
            print(f"{command}: ok")
            continue
        failures += 1
        annotation = "::error::" if os.environ.get("GITHUB_ACTIONS") == "true" else ""
        print(f"{annotation}{failure} ({command})")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
