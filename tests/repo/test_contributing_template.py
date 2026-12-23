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


def bakelib_contributing() -> str:
    return ManagedFile("bakelib.factories", "contributing.md").read_template()


class TestDropContributingSetup:
    def test_drops_the_section_of_bakelib_s_template_and_keeps_the_rest(self) -> None:
        source = bakelib_contributing()
        dropped = drop_contributing_setup(ManagedFile.from_text(source)).read_template()
        before, setup = source.split("## Setup and checks\n")
        assert dropped == before + setup[setup.index("{% hook workflow %}") :]

    def test_keeps_what_a_hook_inserted_after_the_section(self) -> None:
        source = bakelib_contributing().replace(
            "{% hook workflow %}", "## Workflow\n\n- A check.\n\n{% hook workflow %}"
        )
        dropped = drop_contributing_setup(ManagedFile.from_text(source)).read_template()
        assert "## Workflow\n\n- A check." in dropped

    @pytest.mark.parametrize(
        "old, new",
        [
            ("{% hook pre_pr_commands %}", "- A command a hook added."),
            ("{% hook pre_pr_commands %}\n", ""),
            ("- Set up the repo: `bake setup-dev`.", "- Set up the repo: `bake setup`."),
            ("`bake --help`.\n", "`bake --help`.\n\n{% editable setup %}\n{% endeditable %}\n"),
        ],
    )
    def test_refuses_a_section_that_differs(self, old: str, new: str) -> None:
        source = bakelib_contributing()
        assert old in source
        with pytest.raises(ManagedContentError, match="'Setup and checks' section"):
            drop_contributing_setup(ManagedFile.from_text(source.replace(old, new)))

    def test_refuses_a_template_without_the_section(self) -> None:
        with pytest.raises(ManagedContentError, match="'Setup and checks' section"):
            drop_contributing_setup(ManagedFile.from_text("## Read first\n"))
