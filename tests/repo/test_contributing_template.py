import pytest
from bakelib.managed_content import ManagedContentError, ManagedFile

from bakefile import add_contributing_intro


class TestAddContributingIntro:
    def test_puts_the_intro_between_the_title_and_read_first(self) -> None:
        template = ManagedFile.from_text("# Contributing\n\n## Read first\n\n- A line.\n")
        lines = add_contributing_intro(template).read_template().splitlines()
        assert lines[0] == "# Contributing"
        assert lines[2] == "{% editable intro %}"
        assert lines[-3:] == ["## Read first", "", "- A line."]

    @pytest.mark.parametrize(
        "changed",
        [
            "# Contributing guide\n\n## Read first\n",
            "# Contributing\n\n## Setup and checks\n\n## Read first\n",
            "<!-- a new first line -->\n# Contributing\n\n## Read first\n",
        ],
    )
    def test_refuses_a_template_that_starts_differently(self, changed: str) -> None:
        with pytest.raises(ManagedContentError, match="expected it to start with"):
            add_contributing_intro(ManagedFile.from_text(changed))
