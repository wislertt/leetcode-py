import pytest

from leetcode_py import logged_test

from .helpers import assert_min_operations, run_min_operations
from .solution import Solution


class TestMinimumOperationsToMakeASubsequence:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "target, arr, expected",
        [
            ([5, 1, 3], [9, 4, 2, 3, 4], 2),
            ([6, 4, 8, 1, 3, 2], [4, 7, 6, 2, 3, 8, 6, 1], 3),
            ([1], [1], 0),
            ([1], [2], 1),
            ([1, 2, 3], [1, 2, 3], 0),
            ([1, 2, 3], [3, 2, 1], 2),
            ([1, 2, 3], [4, 5, 6], 3),
            ([1, 2], [2, 2, 2, 1, 1, 1], 1),
            ([7, 3], [7, 7, 7, 7], 1),
            ([1000000000, 1], [1000000000, 5, 1], 0),
            ([4, 2, 9], [9], 2),
            ([2], [1, 1, 2, 2, 3, 3], 0),
            ([6, 4, 2, 1, 8], [5, 3, 6, 5, 10, 8, 3, 3, 5, 9], 3),
            ([1, 4, 3, 7, 10, 2, 8], [11, 1, 5, 5, 8, 8, 5, 1, 11, 3, 14, 13, 2, 10], 4),
            (
                [14, 1, 9, 5, 15, 10, 16, 7, 12],
                [11, 2, 11, 7, 15, 11, 15, 3, 12, 7, 17, 7, 10, 5, 13, 17, 3, 7],
                6,
            ),
            (
                [10, 5, 12, 15, 2, 17, 3, 23, 21, 1, 19, 7],
                [
                    1,
                    9,
                    16,
                    20,
                    23,
                    24,
                    1,
                    20,
                    9,
                    10,
                    9,
                    10,
                    3,
                    8,
                    11,
                    1,
                    4,
                    15,
                    2,
                    14,
                    2,
                    21,
                    10,
                    9,
                ],
                8,
            ),
        ],
    )
    def test_min_operations(self, target: list[int], arr: list[int], expected: int):
        result = run_min_operations(Solution, target, arr)
        assert_min_operations(result, expected)

    @pytest.mark.parametrize(
        "target, arr, expected",
        [
            (list(range(1, 100001)), list(range(1, 100001)), 0),
            (list(range(1, 100001)), list(range(100000, 0, -1)), 99999),
            (list(range(1, 100001)), [1000000000] * 100000, 100000),
        ],
    )
    def test_min_operations_near_limits(self, target: list[int], arr: list[int], expected: int):
        result = run_min_operations(Solution, target, arr)
        assert_min_operations(result, expected)
