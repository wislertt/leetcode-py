import pytest

from leetcode_py import logged_test

from .helpers import assert_find_min_fibonacci_numbers, run_find_min_fibonacci_numbers
from .solution import Solution


class TestFindTheMinimumNumberOfFibonacciNumbersWhoseSumIsK:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "k, expected",
        [
            (7, 2),
            (10, 2),
            (19, 3),
            (1, 1),
            (2, 1),
            (3, 1),
            (4, 2),
            (5, 1),
            (6, 2),
            (12, 3),
            (33, 4),
            (100, 3),
            (513, 4),
            (1000, 2),
            (9999, 6),
            (123456, 4),
            (832040, 1),
            (1000000, 5),
            (999999999, 13),
            (1000000000, 14),
        ],
    )
    def test_find_min_fibonacci_numbers(self, k: int, expected: int):
        result = run_find_min_fibonacci_numbers(Solution, k)
        assert_find_min_fibonacci_numbers(result, expected)
