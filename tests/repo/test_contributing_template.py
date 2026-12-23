import pytest
from bakelib.managed_content import ManagedContentError, ManagedFile

from bakefile import add_contributing_intro, drop_contributing_setup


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


class TestDropContributingSetup:
    def test_drops_the_section_and_keeps_its_neighbours(self) -> None:
        template = ManagedFile.from_text(
            "## Read first\n\n- A line.\n\n## Setup and checks\n\n- `bake setup-dev`.\n\n"
            "{% hook workflow %}\n"
        )
        assert drop_contributing_setup(template).read_template().splitlines() == [
            "## Read first",
            "",
            "- A line.",
            "",
            "{% hook workflow %}",
        ]

    def test_keeps_what_a_hook_inserted_after_the_section(self) -> None:
        template = ManagedFile.from_text(
            "## Setup and checks\n\n- A step.\n\n## Workflow\n\n- A check.\n\n{% hook workflow %}\n"
        )
        assert drop_contributing_setup(template).read_template().startswith("## Workflow\n")

    def test_refuses_a_template_without_the_section(self) -> None:
        with pytest.raises(ManagedContentError, match="found no 'Setup and checks' section"):
            drop_contributing_setup(ManagedFile.from_text("## Read first\n"))
