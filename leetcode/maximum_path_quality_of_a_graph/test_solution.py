import pytest

from leetcode_py import logged_test

from .helpers import assert_maximal_path_quality, run_maximal_path_quality
from .solution import Solution


class TestMaximumPathQualityOfAGraph:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "values, edges, max_time, expected",
        [
            ([0, 32, 10, 43], [[0, 1, 10], [1, 2, 15], [0, 3, 10]], 49, 75),
            ([5, 10, 15, 20], [[0, 1, 10], [1, 2, 10], [0, 3, 10]], 30, 25),
            ([1, 2, 3, 4], [[0, 1, 10], [1, 2, 11], [2, 3, 12], [1, 3, 13]], 50, 7),
            ([7], [], 10, 7),
            ([0], [], 100, 0),
            ([3, 100], [], 100, 3),
            ([5, 9], [[0, 1, 10]], 20, 14),
            ([5, 9], [[0, 1, 10]], 19, 5),
            ([4, 6, 8], [[1, 2, 10]], 100, 4),
            ([1, 2, 3, 4, 5], [[0, 1, 10], [1, 2, 10], [2, 3, 10], [3, 4, 10]], 80, 15),
            ([1, 2, 3, 4, 5], [[0, 1, 10], [1, 2, 10], [2, 3, 10], [3, 4, 10]], 79, 10),
            ([2, 2, 2, 2], [[0, 1, 10], [1, 2, 10], [2, 3, 10], [0, 3, 10]], 40, 8),
            ([0, 1, 1, 1, 50], [[0, 1, 10], [0, 2, 10], [0, 3, 10], [0, 4, 100]], 100, 3),
            (
                [100000000, 100000000, 100000000, 100000000, 100000000],
                [[0, 1, 10], [0, 2, 10], [0, 3, 10], [0, 4, 10]],
                80,
                500000000,
            ),
            (
                [38, 36, 91, 74, 76, 76, 13],
                [
                    [2, 4, 16],
                    [3, 4, 12],
                    [2, 5, 27],
                    [0, 1, 28],
                    [1, 6, 16],
                    [2, 3, 27],
                    [3, 5, 24],
                    [0, 4, 10],
                    [1, 4, 24],
                ],
                51,
                188,
            ),
            (
                [17, 44, 60, 41, 90],
                [
                    [3, 4, 11],
                    [1, 4, 20],
                    [2, 4, 16],
                    [0, 1, 10],
                    [0, 4, 20],
                    [1, 2, 27],
                    [0, 3, 24],
                ],
                74,
                211,
            ),
            (
                [74, 48, 68, 3, 84, 90, 50, 81],
                [
                    [5, 6, 13],
                    [2, 7, 22],
                    [3, 5, 11],
                    [0, 3, 17],
                    [0, 6, 22],
                    [2, 5, 21],
                    [0, 7, 30],
                    [2, 3, 17],
                    [0, 2, 10],
                    [4, 5, 25],
                ],
                60,
                235,
            ),
            (
                [95, 24, 21, 85, 43, 34],
                [
                    [1, 3, 25],
                    [1, 2, 27],
                    [2, 5, 25],
                    [1, 5, 14],
                    [3, 4, 10],
                    [0, 3, 29],
                    [4, 5, 26],
                    [2, 4, 17],
                ],
                47,
                95,
            ),
        ],
    )
    def test_maximal_path_quality(
        self, values: list[int], edges: list[list[int]], max_time: int, expected: int
    ):
        result = run_maximal_path_quality(Solution, values, edges, max_time)
        assert_maximal_path_quality(result, expected)

    @pytest.mark.parametrize(
        "values, edges, max_time, expected",
        [
            (
                list(range(1000)),
                [
                    [min(i, (i + k) % 1000), max(i, (i + k) % 1000), 10]
                    for i in range(1000)
                    for k in (1, 2)
                ],
                100,
                8955,
            ),
            (
                [10**8] * 1000,
                [
                    [min(i, (i + k) % 1000), max(i, (i + k) % 1000), 10]
                    for i in range(1000)
                    for k in (1, 2)
                ],
                100,
                1000000000,
            ),
            ([10**8] * 1000, [], 100, 100000000),
        ],
    )
    def test_maximal_path_quality_near_limits(
        self, values: list[int], edges: list[list[int]], max_time: int, expected: int
    ):
        result = run_maximal_path_quality(Solution, values, edges, max_time)
        assert_maximal_path_quality(result, expected)
