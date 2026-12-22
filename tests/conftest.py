from collections.abc import Iterator
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest
import requests

SAVED_RESPONSES = Path(__file__).parent / "leetcode_responses"


def _saved_response(url: str, *, json: dict[str, Any], **_: Any) -> requests.Response:
    variables = json["variables"]
    name = variables.get("titleSlug") or f"search-{variables['keywords']}"
    response = requests.Response()
    response.status_code = 200
    response.url = url
    response._content = (SAVED_RESPONSES / f"{name}.json").read_bytes()
    return response


@pytest.fixture
def saved_leetcode() -> Iterator[None]:
    with patch("requests.post", side_effect=_saved_response):
        yield
