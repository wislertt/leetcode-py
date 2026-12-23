from pathlib import Path
from typing import Any

import yaml

WORKFLOWS = Path(__file__).resolve().parents[2] / ".github" / "workflows"
RELEASE_JOBS = {
    "check-pre-release",
    "semantic-release",
    "zerv-versioning",
    "tag-pre-release",
    "create-version-prefix-tags",
    "build",
    "deploy-pypi",
    "deploy-test-pypi",
}


def _checks(workflow: str) -> dict[str, Any]:
    text = (WORKFLOWS / f"{workflow}.yml").read_text(encoding="utf-8")
    return {
        name: job for name, job in yaml.safe_load(text)["jobs"].items() if name not in RELEASE_JOBS
    }


def test_a_merge_to_main_runs_the_checks_of_a_pull_request() -> None:
    assert _checks("cd") == _checks("ci")
    assert set(_checks("ci")) == {"test", "lint", "repo-checks"}


def test_no_shared_check_depends_on_the_event() -> None:
    for name in ("repo-checks", "test-reproducibility"):
        assert "github.event" not in (WORKFLOWS / f"{name}.yml").read_text(encoding="utf-8")
