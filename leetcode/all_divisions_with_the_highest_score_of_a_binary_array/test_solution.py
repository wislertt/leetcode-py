import pytest

from leetcode_py import logged_test

from .helpers import assert_max_score_indices, run_max_score_indices
from .solution import Solution


class TestAllDivisionsWithTheHighestScoreOfABinaryArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([0, 0, 1, 0], [2, 4]),
            ([0, 0, 0], [3]),
            ([1, 1], [0]),
            ([0], [1]),
            ([1], [0]),
            ([0, 1], [1]),
            ([1, 0], [0, 2]),
            ([0, 0, 1, 1], [2]),
            ([1, 1, 0, 0], [0, 4]),
            ([0, 1, 0, 1], [1, 3]),
            ([1, 0, 1, 0], [0, 2, 4]),
            ([0, 0, 1, 0, 1], [2, 4]),
            ([0, 0, 0, 1, 1, 1, 1], [3]),
            ([0, 1, 0, 0, 0, 0, 0, 1, 1], [7]),
            ([1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0], [0, 8, 10, 12]),
            ([1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0], [0, 2]),
        ],
    )
    def test_max_score_indices(self, nums: list[int], expected: list[int]):
        result = run_max_score_indices(Solution, nums)
        assert_max_score_indices(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([0] * 100000, [100000]),
            ([1] * 100000, [0]),
            ([0] * 50000 + [1] * 50000, [50000]),
            ([1] * 50000 + [0] * 50000, [0, 100000]),
            ([0, 1] * 50000, list(range(1, 100000, 2))),
        ],
    )
    def test_max_score_indices_near_limits(self, nums: list[int], expected: list[int]):
        result = run_max_score_indices(Solution, nums)
        assert_max_score_indices(result, expected)
