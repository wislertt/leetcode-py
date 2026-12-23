import pytest

from leetcode_py import logged_test

from .helpers import assert_are_numbers_ascending, run_are_numbers_ascending
from .solution import Solution


class TestCheckIfNumbersAreAscendingInASentence:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("1 box has 3 blue 4 red 6 green and 12 yellow marbles", True),
            ("hello world 5 x 5", False),
            ("sunset is at 7 51 pm overnight lows will be in the low 50 and 60 s", False),
            ("1 2", True),
            ("2 1", False),
            ("7 7", False),
            ("9 10", True),
            ("10 9", False),
            ("a 1 b 99 c", True),
            ("1 2 3 4 5 6 7 8 9", True),
            ("1 2 3 4 5 4", False),
            ("5 1 2 3", False),
            ("cat 98 dog 99", True),
            ("owl 20 a 30 tree 43 a 65 a 78", True),
            ("owl 32 owl 63 tree 99 owl 58 it 68", False),
            ("a 8 owl 11 a 40 owl 51 owl 64", True),
            ("it 58 tree 27 it 68 it 46 tree 53", False),
        ],
    )
    def test_are_numbers_ascending(self, s: str, expected: bool):
        result = run_are_numbers_ascending(Solution, s)
        assert_are_numbers_ascending(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("1 " + "a " * 97 + "2", True, id="two-numbers-99-tokens"),
            pytest.param("1 " + "a " * 98 + "1", False, id="equal-ends-100-tokens"),
            pytest.param(" ".join(map(str, range(1, 70))), True, id="ascending-69-numbers"),
            pytest.param(" ".join(map(str, range(1, 69))) + " 68", False, id="repeat-at-end"),
            pytest.param("99 " * 66 + "99", False, id="all-99"),
        ],
    )
    def test_are_numbers_ascending_near_limits(self, s: str, expected: bool):
        result = run_are_numbers_ascending(Solution, s)
        assert_are_numbers_ascending(result, expected)
