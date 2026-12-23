import pytest

from leetcode_py import logged_test

from .helpers import assert_min_changes, run_min_changes
from .solution import Solution


class TestMakeTheXOROfAllSegmentsEqualToZero:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1, 2, 0, 3, 0], 1, 3),
            ([3, 4, 5, 2, 1, 7, 3, 4, 7], 3, 3),
            ([1, 2, 4, 1, 2, 5, 1, 2, 6], 3, 3),
            ([0], 1, 0),
            ([5], 1, 1),
            ([7, 7], 2, 0),
            ([1, 2], 2, 1),
            ([1, 2, 3], 3, 0),
            ([4, 4, 4, 4], 1, 4),
            ([1, 1, 2, 2, 3, 3], 2, 4),
            ([1023, 512, 511, 1023, 512, 511], 3, 0),
            ([1, 2, 3, 4, 5, 6, 7, 8], 4, 4),
            ([26, 19, 19, 28, 13, 14, 6, 25, 28, 19, 0, 15, 25, 11], 3, 11),
            ([4, 4, 4, 0, 3, 1, 3, 0, 4, 2], 2, 6),
            ([3, 0, 2, 0, 5, 5, 2, 3, 0], 3, 6),
            ([0, 5, 1, 4, 5, 5, 1, 3], 3, 4),
            ([5, 1, 0, 3, 4, 1, 3, 1, 3, 2, 1, 4], 4, 7),
        ],
    )
    def test_min_changes(self, nums: list[int], k: int, expected: int):
        result = run_min_changes(Solution, nums, k)
        assert_min_changes(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([0] * 2000, 1, 0),
            ([1023] * 2000, 1, 2000),
            ([1023] * 2000, 2000, 0),
            ([1023] * 2000, 1999, 1),
            ([i % 1024 for i in range(2000)], 1000, 1000),
            ([(i * i + 7 * i) % 1024 for i in range(2000)], 3, 1994),
        ],
    )
    def test_min_changes_near_limits(self, nums: list[int], k: int, expected: int):
        result = run_min_changes(Solution, nums, k)
        assert_min_changes(result, expected)
