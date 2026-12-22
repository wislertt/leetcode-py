from pathlib import Path
from typing import Any

import pytest
import yaml

SETTINGS = Path(__file__).resolve().parents[2] / ".github" / "settings.yml"


@pytest.fixture
def settings() -> dict[str, Any]:
    return yaml.safe_load(SETTINGS.read_text(encoding="utf-8"))


class TestGitHubSettings:
    def test_a_squash_merge_keeps_the_pull_request_body(self, settings: dict[str, Any]) -> None:
        assert settings["repository"]["squash_merge_commit_message"] == "PR_BODY"

    def test_declares_every_label_the_repo_keeps(self, settings: dict[str, Any]) -> None:
        # the Settings app deletes every label missing from the file
        assert {label["name"]: label["color"] for label in settings["labels"]} == {
            "bug": "d73a4a",
            "documentation": "0075ca",
            "duplicate": "cfd3d7",
            "enhancement": "a2eeef",
            "good first issue": "7057ff",
            "help wanted": "008672",
            "invalid": "e4e669",
            "pre-release": "fbca04",
            "problem-request": "c5def5",
            "question": "d876e3",
            "released": "ededed",
            "semantic-release": "ededed",
            "wontfix": "ffffff",
        }

    def test_declares_exactly_bakes_rulesets(self, settings: dict[str, Any]) -> None:
        assert [ruleset["name"] for ruleset in settings["rulesets"]] == [
            "bake-default-branch",
            "bake-release-tags",
        ]
