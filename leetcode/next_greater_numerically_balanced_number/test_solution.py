import pytest

from leetcode_py import logged_test

from .helpers import assert_next_beautiful_number, run_next_beautiful_number
from .solution import Solution


class TestNextGreaterNumericallyBalancedNumber:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (1, 22),
            (1000, 1333),
            (3000, 3133),
            (0, 1),
            (21, 22),
            (22, 122),
            (122, 212),
            (333, 1333),
            (4444, 14444),
            (55555, 122333),
            (123456, 132233),
            (666666, 1224444),
            (999999, 1224444),
            (1000000, 1224444),
        ],
    )
    def test_next_beautiful_number(self, n: int, expected: int):
        result = run_next_beautiful_number(Solution, n)
        assert_next_beautiful_number(result, expected)
