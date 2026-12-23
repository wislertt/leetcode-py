import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_top, run_maximum_top
from .solution import Solution


class TestMaximizeTheTopmostElementAfterKMoves:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([5, 2, 2, 4, 0, 6], 4, 5),
            ([2], 1, -1),
            ([2], 0, 2),
            ([2], 2, 2),
            ([3, 7], 1, 7),
            ([9, 1], 2, 9),
            ([1, 2, 3], 0, 1),
            ([1, 2, 9], 2, 9),
            ([1, 2, 9], 3, 2),
            ([1, 2, 9], 4, 9),
            ([4, 4, 4, 4], 3, 4),
            ([1, 2, 3, 4, 5], 3, 4),
            ([5, 4, 3, 2, 1], 3, 5),
            ([0, 0], 5, 0),
            ([8, 1, 2, 3], 1, 1),
            ([2, 16], 3, 16),
            ([2, 4, 16], 7, 16),
            ([17, 8, 12, 4], 7, 17),
            ([3, 19, 12], 4, 19),
        ],
    )
    def test_maximum_top(self, nums: list[int], k: int, expected: int):
        result = run_maximum_top(Solution, nums, k)
        assert_maximum_top(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            pytest.param(list(range(100_000)), 10**9, 99_999, id="ascending-huge-k"),
            pytest.param(list(range(100_000)), 100_000, 99_998, id="k-equals-n"),
            pytest.param([10**9] * 100_000, 50_000, 10**9, id="all-max"),
            pytest.param([7], 10**9 - 1, -1, id="single-odd-k"),
        ],
    )
    def test_maximum_top_near_limits(self, nums: list[int], k: int, expected: int):
        result = run_maximum_top(Solution, nums, k)
        assert_maximum_top(result, expected)
