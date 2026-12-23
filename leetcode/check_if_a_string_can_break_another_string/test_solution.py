import pytest

from leetcode_py import logged_test

from .helpers import assert_check_if_can_break, run_check_if_can_break
from .solution import Solution


class TestCheckIfAStringCanBreakAnotherString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s1, s2, expected",
        [
            ("abc", "xya", True),
            ("abe", "acd", False),
            ("leetcodee", "interview", True),
            ("a", "a", True),
            ("a", "z", True),
            ("z", "a", True),
            ("abc", "abc", True),
            ("cba", "abc", True),
            ("az", "by", False),
            ("by", "az", False),
            ("aaaa", "aaab", True),
            ("aabb", "abab", True),
            ("aacc", "bbbb", False),
            ("yopumzgd", "pamntyya", True),
            ("qwerty", "asdfgh", True),
        ],
    )
    def test_check_if_can_break(self, s1: str, s2: str, expected: bool):
        result = run_check_if_can_break(Solution, s1, s2)
        assert_check_if_can_break(result, expected)

    @pytest.mark.parametrize(
        "s1, s2, expected",
        [
            pytest.param("a" * 100000, "z" * 100000, True, id="all-a-all-z"),
            pytest.param("ab" * 50000, "ba" * 50000, True, id="same-letters"),
            pytest.param("a" * 50000 + "z" * 50000, "m" * 100000, False, id="crossing"),
            pytest.param("z" * 99999 + "a", "y" * 99999 + "b", False, id="one-letter-off"),
        ],
    )
    def test_check_if_can_break_near_limits(self, s1: str, s2: str, expected: bool):
        result = run_check_if_can_break(Solution, s1, s2)
        assert_check_if_can_break(result, expected)
