import pytest

from leetcode_py import logged_test

from .helpers import assert_closest_divisors, run_closest_divisors
from .solution import Solution


class TestClosestDivisors:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, expected",
        [
            (8, [3, 3]),
            (123, [5, 25]),
            (999, [40, 25]),
            (1, [1, 2]),
            (2, [2, 2]),
            (3, [2, 2]),
            (4, [2, 3]),
            (5, [2, 3]),
            (6, [2, 4]),
            (7, [3, 3]),
            (14, [4, 4]),
            (23, [5, 5]),
            (47, [7, 7]),
            (100, [6, 17]),
            (9999, [100, 100]),
            (123456, [2, 61729]),
            (999983, [996, 1004]),
            (99999999, [10000, 10000]),
            (999999998, [31250, 32000]),
            (999999999, [31250, 32000]),
            (1000000000, [23658, 42269]),
        ],
    )
    def test_closest_divisors(self, num: int, expected: list[int]):
        result = run_closest_divisors(Solution, num)
        assert_closest_divisors(result, expected)
