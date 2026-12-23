import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_common_subsequence, run_longest_common_subsequence
from .solution import Solution


class TestLongestCommonSubsequenceBetweenSortedArrays:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arrays, expected",
        [
            ([[1, 3, 4], [1, 4, 7, 9]], [1, 4]),
            ([[2, 3, 6, 8], [1, 2, 3, 5, 6, 7, 10], [2, 3, 4, 6, 9]], [2, 3, 6]),
            ([[1, 2, 3, 4, 5], [6, 7, 8]], []),
            ([[1], [1]], [1]),
            ([[1], [2]], []),
            ([[100], [100], [100]], [100]),
            ([[1, 100], [1, 100]], [1, 100]),
            ([[1, 2, 3], [1, 2, 3], [1, 2, 3]], [1, 2, 3]),
            ([[1, 2], [2, 3], [3, 4]], []),
            ([[5, 10, 15, 20], [10, 20, 30]], [10, 20]),
            ([[1, 2, 3, 4, 5, 6], [2, 4, 6], [4, 6, 8]], [4, 6]),
            ([[7], [1, 3, 5, 7, 9], [6, 7, 8]], [7]),
            ([[1, 3, 5], [1, 3, 5], [2, 4, 6]], []),
            (
                [
                    [1, 2, 4, 5, 6, 7, 9, 10],
                    [5, 6, 8, 9, 10, 12],
                    [2, 3, 4, 5, 7, 8, 10, 11, 12],
                    [3, 5, 6, 7, 8, 10, 11, 12],
                ],
                [5, 10],
            ),
            (
                [
                    [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
                    [2, 6, 7, 8, 9, 11, 12],
                    [1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12],
                ],
                [2, 6, 8, 9, 11, 12],
            ),
            ([[1, 2, 3, 5, 6, 7, 9, 11, 12], [4, 5, 6, 7, 9, 10, 11]], [5, 6, 7, 9, 11]),
            ([[1, 3, 4, 5, 7, 9, 10, 11], [1, 4, 5, 6, 9, 10, 11, 12]], [1, 4, 5, 9, 10, 11]),
            (
                [
                    [1, 2, 5, 6, 7, 9, 11],
                    [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
                    [1, 2, 3, 5, 8, 10, 11],
                ],
                [2, 5, 11],
            ),
        ],
    )
    def test_longest_common_subsequence(self, arrays: list[list[int]], expected: list[int]):
        result = run_longest_common_subsequence(Solution, arrays)
        assert_longest_common_subsequence(result, expected)

    @pytest.mark.parametrize(
        "arrays, expected",
        [
            pytest.param(
                [list(range(1, 101)) for _ in range(100)], list(range(1, 101)), id="all-identical"
            ),
            pytest.param(
                [list(range(1, 101)) for _ in range(99)] + [[100]], [100], id="last-row-single"
            ),
            pytest.param(
                [list(range(1, 101, 2)), list(range(2, 101, 2))] * 50, [], id="odd-even-disjoint"
            ),
        ],
    )
    def test_longest_common_subsequence_near_limits(
        self, arrays: list[list[int]], expected: list[int]
    ):
        result = run_longest_common_subsequence(Solution, arrays)
        assert_longest_common_subsequence(result, expected)
