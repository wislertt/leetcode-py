import pytest
from bakelib.managed_content import ManagedContentError, ManagedFile

from bakefile import drop_contributing_setup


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
            ("- Set up the repo: `bake setup-dev`,", "- Set up the repo: `bake setup`,"),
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
