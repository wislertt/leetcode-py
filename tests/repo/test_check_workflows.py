import json
import re
from pathlib import Path
from typing import Any

from tests.repo.test_deploy_workflows import WORKFLOWS, load_workflow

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
PULL_REQUEST_WORKFLOWS = {"ci", "regressed-in", "semantic-pull-request"}
FORK_GATE = (
    "(!github.event.pull_request"
    " || github.event.pull_request.head.repo.full_name == github.repository)"
)
SAME_ON_EVERY_EVENT = re.compile(
    re.escape(FORK_GATE)
    + r"|-\$\{\{ github\.workflow \}\}-"
    + r"|github[._](workspace|job|run_id|run_attempt|path|output|env|step_summary|token)\b"
    + r"|https://(?:[\w-]+\.)?github\.com\b"
    + r"|\.github/workflows/",
    re.IGNORECASE,
)


def _checks(workflow: str) -> dict[Any, Any]:
    content = load_workflow(workflow)
    jobs = {name: job for name, job in content["jobs"].items() if name not in RELEASE_JOBS}
    # YAML 1.1 reads the key `on` as True
    own = {"name", True, "concurrency"}
    return {key: value for key, value in content.items() if key not in own} | {"jobs": jobs}


def _called_workflows(content: dict[Any, Any]) -> dict[str, dict[Any, Any]]:
    called = {}
    for job in content["jobs"].values():
        if "uses" in job:
            name = Path(job["uses"]).stem
            called[name] = load_workflow(name)
            called |= _called_workflows(called[name])
    return called


def test_a_merge_to_main_runs_the_checks_of_a_pull_request() -> None:
    checks = _checks("ci")
    assert _checks("cd") == checks
    assert set(checks["jobs"]) == {"test", "lint", "repo-checks"}
    for job in checks["jobs"].values():
        assert job.keys() <= {"permissions", "uses"}


def test_no_check_depends_on_the_event_or_may_fail() -> None:
    called = _called_workflows(_checks("ci"))
    assert set(called) == {"test", "lint", "repo-checks", "test-reproducibility"}
    for name, content in called.items():
        text = SAME_ON_EVERY_EVENT.sub("", json.dumps(content))
        assert "github" not in text.lower(), name
        assert "continue-on-error" not in text, name


def test_only_the_listed_workflows_start_on_a_pull_request() -> None:
    started = {
        path.stem
        for path in WORKFLOWS.glob("*.y*ml")
        if "pull_request" in json.dumps(load_workflow(path.stem)[True])
    }
    assert started == PULL_REQUEST_WORKFLOWS
