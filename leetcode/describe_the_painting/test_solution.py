import pytest

from leetcode_py import logged_test

from .helpers import assert_split_painting, run_split_painting
from .solution import Solution


class TestDescribeThePainting:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "segments, expected",
        [
            ([[1, 4, 5], [4, 7, 7], [1, 7, 9]], [[1, 4, 14], [4, 7, 16]]),
            ([[1, 7, 9], [6, 8, 15], [8, 10, 7]], [[1, 6, 9], [6, 7, 24], [7, 8, 15], [8, 10, 7]]),
            ([[1, 4, 5], [1, 4, 7], [4, 7, 1], [4, 7, 11]], [[1, 4, 12], [4, 7, 12]]),
            ([[1, 2, 1]], [[1, 2, 1]]),
            ([[1, 100000, 1000000000]], [[1, 100000, 1000000000]]),
            ([[1, 3, 4], [5, 8, 6]], [[1, 3, 4], [5, 8, 6]]),
            ([[1, 5, 3], [5, 9, 4]], [[1, 5, 3], [5, 9, 4]]),
            ([[1, 10, 1], [3, 7, 2]], [[1, 3, 1], [3, 7, 3], [7, 10, 1]]),
            ([[5, 9, 2], [1, 6, 8]], [[1, 5, 8], [5, 6, 10], [6, 9, 2]]),
            ([[2, 6, 10], [2, 6, 20], [2, 6, 30]], [[2, 6, 60]]),
            ([[1, 3, 5], [3, 6, 2], [3, 6, 3]], [[1, 3, 5], [3, 6, 5]]),
            (
                [[1, 100000, 1000000000], [1, 100000, 999999999], [1, 100000, 999999998]],
                [[1, 100000, 2999999997]],
            ),
            (
                [[4, 7, 45], [2, 5, 43], [3, 5, 4], [6, 7, 40]],
                [[2, 3, 43], [3, 4, 47], [4, 5, 92], [5, 6, 45], [6, 7, 85]],
            ),
            (
                [[4, 7, 14], [4, 6, 23], [1, 6, 28], [5, 11, 59], [5, 7, 20], [4, 10, 39]],
                [[1, 4, 28], [4, 5, 104], [5, 6, 183], [6, 7, 132], [7, 10, 98], [10, 11, 59]],
            ),
            (
                [
                    [4, 13, 44],
                    [11, 13, 41],
                    [7, 11, 47],
                    [7, 9, 54],
                    [6, 11, 13],
                    [13, 14, 20],
                    [4, 6, 22],
                    [3, 10, 42],
                ],
                [
                    [3, 4, 42],
                    [4, 6, 108],
                    [6, 7, 99],
                    [7, 9, 200],
                    [9, 10, 146],
                    [10, 11, 104],
                    [11, 13, 85],
                    [13, 14, 20],
                ],
            ),
        ],
    )
    def test_split_painting(self, segments: list[list[int]], expected: list[list[int]]):
        result = run_split_painting(Solution, segments)
        assert_split_painting(result, expected)

    @pytest.mark.parametrize(
        "segments, expected",
        [
            pytest.param(
                [[i, i + 1, i] for i in range(1, 20001)],
                [[i, i + 1, i] for i in range(1, 20001)],
                id="disjoint",
            ),
            pytest.param(
                [[1, 100000, 10**9 - i] for i in range(20000)],
                [[1, 100000, sum(10**9 - i for i in range(20000))]],
                id="same-span",
            ),
            pytest.param(
                [[i, i + 2, i] for i in range(1, 20001)],
                [
                    [1, 2, 1],
                    *([i, i + 1, 2 * i - 1] for i in range(2, 20001)),
                    [20001, 20002, 20000],
                ],
                id="chain",
            ),
        ],
    )
    def test_split_painting_near_limits(self, segments: list[list[int]], expected: list[list[int]]):
        result = run_split_painting(Solution, segments)
        assert_split_painting(result, expected)
