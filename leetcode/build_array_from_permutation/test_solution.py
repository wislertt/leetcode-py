import pytest

from leetcode_py import logged_test

from .helpers import assert_build_array, run_build_array
from .solution import Solution


class TestBuildArrayFromPermutation:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([0, 2, 1, 5, 3, 4], [0, 1, 2, 4, 5, 3]),
            ([5, 0, 1, 2, 3, 4], [4, 5, 0, 1, 2, 3]),
            ([0], [0]),
            ([0, 1], [0, 1]),
            ([1, 0], [0, 1]),
            ([0, 1, 2, 3, 4], [0, 1, 2, 3, 4]),
            ([4, 3, 2, 1, 0], [0, 1, 2, 3, 4]),
            ([1, 2, 0], [2, 0, 1]),
            ([2, 0, 1], [1, 2, 0]),
            ([1, 2, 3, 4, 0], [2, 3, 4, 0, 1]),
            ([1, 0, 3, 2, 5, 4], [0, 1, 2, 3, 4, 5]),
            ([6, 0, 5, 4, 2, 1, 3], [3, 6, 1, 2, 5, 0, 4]),
            ([8, 4, 2, 3, 5, 0, 7, 1, 6], [6, 5, 2, 3, 0, 8, 1, 4, 7]),
            ([4, 2, 1, 11, 0, 7, 3, 5, 8, 6, 10, 9], [0, 1, 2, 9, 4, 5, 11, 7, 8, 3, 10, 6]),
            (
                [11, 5, 9, 12, 0, 13, 6, 14, 4, 2, 8, 3, 7, 1, 10],
                [3, 13, 2, 7, 11, 1, 6, 10, 0, 9, 4, 12, 14, 5, 8],
            ),
        ],
    )
    def test_build_array(self, nums: list[int], expected: list[int]):
        result = run_build_array(Solution, nums)
        assert_build_array(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            (list(range(1000)), list(range(1000))),
            (list(range(999, -1, -1)), list(range(1000))),
            ([*range(1, 1000), 0], [*range(2, 1000), 0, 1]),
        ],
    )
    def test_build_array_near_limits(self, nums: list[int], expected: list[int]):
        result = run_build_array(Solution, nums)
        assert_build_array(result, expected)
