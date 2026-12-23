import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_removal, run_minimum_removal
from .solution import Solution


class TestRemovingMinimumNumberOfMagicBeans:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "beans, expected",
        [
            ([4, 1, 6, 5], 4),
            ([2, 10, 3, 2], 7),
            ([1], 0),
            ([100000], 0),
            ([7, 7, 7, 7], 0),
            ([1, 100], 1),
            ([50, 100], 50),
            ([1, 2, 3, 4, 5], 6),
            ([5, 4, 3, 2, 1], 6),
            ([1, 1, 1, 100], 3),
            ([3, 3, 3, 10, 10], 9),
            ([100000, 1, 100000], 1),
            ([4, 10, 7, 10, 7, 5], 15),
            ([7, 4, 4, 18, 19, 5, 1, 13, 6], 38),
            ([39, 1, 12, 34, 32, 38, 21, 23, 41, 5, 9, 32], 95),
            ([41, 68, 12, 78, 63, 49, 56, 49, 95, 88, 96, 30, 44, 6, 33, 88, 5, 36, 98, 54], 501),
        ],
    )
    def test_minimum_removal(self, beans: list[int], expected: int):
        result = run_minimum_removal(Solution, beans)
        assert_minimum_removal(result, expected)

    @pytest.mark.parametrize(
        "beans, expected",
        [
            ([100000] * 100000, 0),
            ([1] * 100000, 0),
            (list(range(1, 100001)), 2500000000),
            (list(range(100000, 0, -1)), 2500000000),
            ([1] * 99999 + [100000], 99999),
            ([1] * 50000 + [100000] * 50000, 50000),
        ],
    )
    def test_minimum_removal_near_limits(self, beans: list[int], expected: int):
        result = run_minimum_removal(Solution, beans)
        assert_minimum_removal(result, expected)
