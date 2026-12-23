import pytest

from leetcode_py import logged_test

from .helpers import assert_interpret, run_interpret
from .solution import Solution


class TestGoalParserInterpretation:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "command, expected",
        [
            ("G()(al)", "Goal"),
            ("G()()()()(al)", "Gooooal"),
            ("(al)G(al)()()G", "alGalooG"),
            ("G", "G"),
            ("()", "o"),
            ("(al)", "al"),
            ("GGGG", "GGGG"),
            ("()()()", "ooo"),
            ("(al)(al)(al)", "alalal"),
            ("G(al)", "Gal"),
            ("(al)G", "alG"),
            ("()G()", "oGo"),
            ("G()G(al)()", "GoGalo"),
            pytest.param("G" * 100, "G" * 100, id="max-G"),
            pytest.param("()" * 50, "o" * 50, id="max-o"),
            pytest.param("(al)" * 25, "al" * 25, id="max-al"),
        ],
    )
    def test_interpret(self, command: str, expected: str):
        result = run_interpret(Solution, command)
        assert_interpret(result, expected)
