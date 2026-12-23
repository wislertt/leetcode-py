import pytest

from leetcode_py import logged_test

from .helpers import assert_num_steps, run_num_steps
from .solution import Solution


class TestNumberOfStepsToReduceANumberInBinaryRepresentationToOne:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("1101", 6),
            ("10", 1),
            ("1", 0),
            ("11", 3),
            ("100", 2),
            ("101", 5),
            ("110", 4),
            ("111", 4),
            ("1000", 3),
            ("1001", 7),
            ("1010", 6),
            ("1111", 5),
            ("10101010", 12),
            ("1100110011", 15),
            ("1111011110000111", 22),
        ],
    )
    def test_num_steps(self, s: str, expected: int):
        result = run_num_steps(Solution, s)
        assert_num_steps(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [("1" * 500, 501), ("1" + "0" * 499, 499), ("1" + "0" * 498 + "1", 999), ("10" * 250, 750)],
    )
    def test_num_steps_near_limits(self, s: str, expected: int):
        result = run_num_steps(Solution, s)
        assert_num_steps(result, expected)
