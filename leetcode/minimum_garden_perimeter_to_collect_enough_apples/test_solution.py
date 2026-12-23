import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_perimeter, run_minimum_perimeter
from .solution import Solution


class TestMinimumGardenPerimeterToCollectEnoughApples:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "needed_apples, expected",
        [
            (1, 8),
            (13, 16),
            (1000000000, 5040),
            (12, 8),
            (60, 16),
            (61, 24),
            (168, 24),
            (169, 32),
            (1000, 48),
            (123456, 248),
            (999999999999, 50400),
            (1000000000000000, 503968),
        ],
    )
    def test_minimum_perimeter(self, needed_apples: int, expected: int):
        result = run_minimum_perimeter(Solution, needed_apples)
        assert_minimum_perimeter(result, expected)
