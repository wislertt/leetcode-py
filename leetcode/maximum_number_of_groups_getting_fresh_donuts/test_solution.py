import pytest

from leetcode_py import logged_test

from .helpers import assert_max_happy_groups, run_max_happy_groups
from .solution import Solution


class TestMaximumNumberOfGroupsGettingFreshDonuts:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "batch_size, groups, expected",
        [
            (3, [1, 2, 3, 4, 5, 6], 4),
            (4, [1, 3, 2, 5, 2, 2, 1, 6], 4),
            (1, [5], 1),
            (9, [1000000000], 1),
            (1, [7, 7, 7, 3], 4),
            (2, [1, 1, 1], 2),
            (2, [2, 4, 6, 8], 4),
            (3, [1, 1, 1, 1, 1, 1], 2),
            (3, [1, 1, 1, 1, 2], 2),
            (5, [1, 2, 3, 4, 5], 3),
            (6, [3, 3, 3, 2, 2, 2, 1], 3),
            (7, [1, 2, 4, 1, 2, 4, 1], 3),
            (9, [1, 2, 3, 4, 5, 6, 7, 8, 9], 5),
            (8, [999999999, 1000000000, 4, 4, 4, 2, 6, 7], 4),
            (8, [36, 57, 6, 17, 42, 93, 14, 90, 78, 97, 86, 79, 100, 79], 6),
            (7, [77, 38, 43, 61, 74, 54, 4, 18, 74], 4),
            (4, [78, 93, 8, 41, 85, 91, 84, 54, 96, 45], 6),
            (5, [6, 55, 76, 11, 74, 29, 94, 77], 5),
        ],
    )
    def test_max_happy_groups(self, batch_size: int, groups: list[int], expected: int):
        result = run_max_happy_groups(Solution, batch_size, groups)
        assert_max_happy_groups(result, expected)

    @pytest.mark.parametrize(
        "batch_size, groups, expected",
        [
            (9, [1] * 30, 4),
            (9, [10**9] * 30, 4),
            (9, list(range(1, 31)), 16),
            (9, [1, 2, 3, 4] * 7 + [1, 2], 9),
            (9, [1, 1, 4, 7, 7] * 6, 10),
            (8, [1, 2, 3, 4, 5] * 6, 12),
            (7, [10**9 - i for i in range(30)], 17),
        ],
    )
    def test_max_happy_groups_near_limits(self, batch_size: int, groups: list[int], expected: int):
        result = run_max_happy_groups(Solution, batch_size, groups)
        assert_max_happy_groups(result, expected)
