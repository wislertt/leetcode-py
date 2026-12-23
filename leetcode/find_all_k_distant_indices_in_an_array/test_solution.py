import pytest

from leetcode_py import logged_test

from .helpers import assert_find_k_distant_indices, run_find_k_distant_indices
from .solution import Solution


class TestFindAllKDistantIndicesInAnArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, key, k, expected",
        [
            ([3, 4, 9, 1, 3, 9, 5], 9, 1, [1, 2, 3, 4, 5, 6]),
            ([2, 2, 2, 2, 2], 2, 2, [0, 1, 2, 3, 4]),
            ([1], 1, 1, [0]),
            ([5, 1], 5, 1, [0, 1]),
            ([1, 5], 5, 1, [0, 1]),
            ([7, 1, 1, 1, 1, 1], 7, 2, [0, 1, 2]),
            ([1, 1, 1, 1, 1, 7], 7, 2, [3, 4, 5]),
            ([4, 1, 1, 1, 1, 1, 4], 4, 2, [0, 1, 2, 4, 5, 6]),
            ([8, 1, 1, 8, 1, 1], 8, 1, [0, 1, 2, 3, 4]),
            ([1, 2, 3, 4, 5, 6, 7], 4, 2, [1, 2, 3, 4, 5]),
            ([1, 1, 1, 1000, 1, 1, 1], 1000, 7, [0, 1, 2, 3, 4, 5, 6]),
            ([6, 3, 6, 6, 2, 1, 9, 6], 6, 1, [0, 1, 2, 3, 4, 6, 7]),
            ([3, 1, 4, 4, 2, 2, 1, 3], 1, 1, [0, 1, 2, 5, 6, 7]),
            ([3, 1, 2, 4, 3, 3, 1, 3, 2, 2, 4], 4, 1, [2, 3, 4, 9, 10]),
            (
                [1, 1, 3, 3, 3, 1, 3, 4, 3, 1, 2, 1, 2, 1],
                1,
                2,
                [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
            ),
        ],
    )
    def test_find_k_distant_indices(self, nums: list[int], key: int, k: int, expected: list[int]):
        result = run_find_k_distant_indices(Solution, nums, key, k)
        assert_find_k_distant_indices(result, expected)

    @pytest.mark.parametrize(
        "nums, key, k, expected",
        [
            ([1] * 1000, 1, 1000, list(range(1000))),
            ([1000] * 1000, 1000, 1, list(range(1000))),
            ([2] + [1] * 999, 2, 999, list(range(1000))),
            ([1] * 999 + [2], 2, 500, list(range(499, 1000))),
            (list(range(1, 1001)), 500, 100, list(range(399, 600))),
        ],
    )
    def test_find_k_distant_indices_near_limits(
        self, nums: list[int], key: int, k: int, expected: list[int]
    ):
        result = run_find_k_distant_indices(Solution, nums, key, k)
        assert_find_k_distant_indices(result, expected)
