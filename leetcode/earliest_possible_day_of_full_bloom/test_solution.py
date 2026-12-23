import pytest

from leetcode_py import logged_test

from .helpers import assert_earliest_full_bloom, run_earliest_full_bloom
from .solution import Solution


class TestEarliestPossibleDayOfFullBloom:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "plant_time, grow_time, expected",
        [
            ([1, 4, 3], [2, 3, 1], 9),
            ([1, 2, 3, 2], [2, 1, 2, 1], 9),
            ([1], [1], 2),
            ([10000], [10000], 20000),
            ([1, 1], [1, 1], 3),
            ([10000, 1], [1, 10000], 10002),
            ([2, 2, 2], [3, 3, 3], 9),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], 16),
            ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5], 16),
            ([3, 1, 4, 1, 5, 2], [2, 7, 1, 8, 2, 8], 17),
            ([3, 1], [9, 8], 12),
            ([4, 4, 1, 5], [2, 5, 8, 4], 16),
            ([7, 8, 9, 7, 4], [8, 1, 8, 7, 3], 36),
            ([3, 8, 8, 8, 7, 3], [2, 4, 2, 2, 2, 2], 39),
            ([7, 3, 3, 4, 3, 8, 5], [3, 9, 7, 4, 1, 8, 3], 34),
        ],
    )
    def test_earliest_full_bloom(self, plant_time: list[int], grow_time: list[int], expected: int):
        result = run_earliest_full_bloom(Solution, plant_time, grow_time)
        assert_earliest_full_bloom(result, expected)

    @pytest.mark.parametrize(
        "plant_time, grow_time, expected",
        [([10000] * 100000, [10000] * 100000, 1000010000), ([1] * 100000, [1] * 100000, 100001)],
    )
    def test_earliest_full_bloom_near_limits(
        self, plant_time: list[int], grow_time: list[int], expected: int
    ):
        result = run_earliest_full_bloom(Solution, plant_time, grow_time)
        assert_earliest_full_bloom(result, expected)
