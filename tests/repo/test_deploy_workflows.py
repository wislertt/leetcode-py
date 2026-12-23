from pathlib import Path
from typing import Any

import pytest
import yaml

WORKFLOWS = Path(__file__).resolve().parents[2] / ".github" / "workflows"


def load_workflow(name: str) -> dict[Any, Any]:
    path = next(WORKFLOWS.glob(f"{name}.y*ml"))
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _jobs(workflow: str) -> dict[str, Any]:
    return load_workflow(workflow)["jobs"]


class TestDeployJobPermissions:
    @pytest.mark.parametrize(
        "workflow, job",
        [("cd", "deploy-pypi"), ("cd", "deploy-test-pypi"), ("ci", "deploy-test-pypi")],
    )
    def test_grants_only_trusted_publishing_and_deploy_events(
        self, workflow: str, job: str
    ) -> None:
        assert _jobs(workflow)[job]["permissions"] == {
            "contents": "write",
            "id-token": "write",
            "pull-requests": "read",
        }

    def test_a_pull_request_writes_the_repository_only_to_tag_or_deploy(self) -> None:
        writers = {
            name
            for name, job in _jobs("ci").items()
            if job.get("permissions", {}).get("contents") == "write"
        }
        assert writers == {"tag-pre-release", "deploy-test-pypi"}


def test_every_pull_request_builds_and_only_a_labelled_one_of_this_repo_deploys() -> None:
    jobs = _jobs("ci")
    assert jobs["build"] == _jobs("cd")["build"]
    assert "if" not in jobs["build"]
    gate = jobs["deploy-test-pypi"]["if"]
    assert "needs.check-pre-release.outputs.has_label == 'true' &&" in gate
    assert "github.event.pull_request.head.repo.full_name == github.repository" in gate
