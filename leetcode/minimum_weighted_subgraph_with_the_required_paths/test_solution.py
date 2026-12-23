import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_weight, run_minimum_weight
from .solution import Solution


class TestMinimumWeightedSubgraphWithTheRequiredPaths:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, edges, src1, src2, dest, expected",
        [
            (
                6,
                [
                    [0, 2, 2],
                    [0, 5, 6],
                    [1, 0, 3],
                    [1, 4, 5],
                    [2, 1, 1],
                    [2, 3, 3],
                    [2, 3, 4],
                    [3, 4, 2],
                    [4, 5, 1],
                ],
                0,
                1,
                5,
                9,
            ),
            (3, [[0, 1, 1], [2, 1, 1]], 0, 1, 2, -1),
            (3, [], 0, 1, 2, -1),
            (3, [[0, 2, 4], [1, 2, 7]], 0, 1, 2, 11),
            (3, [[0, 1, 2], [1, 2, 3]], 0, 1, 2, 5),
            (4, [[0, 2, 1], [1, 2, 1], [2, 3, 10]], 0, 1, 3, 12),
            (4, [[0, 3, 5], [1, 3, 5], [0, 2, 4], [1, 2, 4], [2, 3, 4]], 0, 1, 3, 10),
            (3, [[0, 2, 100000], [1, 2, 100000]], 0, 1, 2, 200000),
            (3, [[0, 2, 5], [0, 2, 2], [1, 2, 3], [1, 2, 9]], 0, 1, 2, 5),
            (3, [[2, 0, 1], [2, 1, 1]], 0, 1, 2, -1),
            (4, [[0, 3, 1], [3, 1, 1]], 0, 1, 3, -1),
            (4, [[2, 1, 9], [2, 3, 5], [3, 0, 10], [1, 3, 14], [1, 3, 7], [2, 1, 13]], 1, 3, 0, 17),
            (
                5,
                [
                    [3, 2, 18],
                    [1, 4, 1],
                    [3, 0, 5],
                    [0, 1, 8],
                    [2, 1, 5],
                    [2, 1, 2],
                    [2, 3, 7],
                    [2, 3, 9],
                    [3, 1, 4],
                ],
                2,
                1,
                4,
                3,
            ),
            (
                6,
                [
                    [2, 0, 20],
                    [0, 1, 1],
                    [5, 2, 14],
                    [4, 1, 14],
                    [1, 0, 15],
                    [2, 5, 1],
                    [2, 4, 11],
                    [0, 3, 19],
                    [3, 0, 9],
                    [2, 5, 19],
                    [5, 3, 8],
                    [0, 5, 8],
                ],
                2,
                4,
                1,
                25,
            ),
            (
                7,
                [
                    [4, 2, 6],
                    [0, 3, 15],
                    [1, 4, 3],
                    [1, 6, 12],
                    [0, 1, 14],
                    [6, 4, 13],
                    [2, 3, 19],
                    [6, 4, 1],
                    [1, 0, 15],
                    [0, 1, 1],
                    [6, 0, 4],
                    [5, 3, 18],
                    [2, 4, 1],
                    [5, 2, 3],
                ],
                6,
                1,
                0,
                16,
            ),
            (
                8,
                [
                    [4, 2, 1],
                    [0, 4, 14],
                    [0, 6, 1],
                    [7, 0, 16],
                    [0, 5, 18],
                    [3, 5, 17],
                    [6, 1, 17],
                    [7, 5, 12],
                    [5, 3, 6],
                    [2, 1, 3],
                    [3, 1, 19],
                    [7, 3, 4],
                    [0, 5, 19],
                    [0, 2, 11],
                    [0, 1, 9],
                    [6, 0, 10],
                    [7, 3, 11],
                    [6, 0, 19],
                    [4, 1, 18],
                    [6, 0, 6],
                ],
                7,
                6,
                3,
                34,
            ),
        ],
    )
    def test_minimum_weight(
        self, n: int, edges: list[list[int]], src1: int, src2: int, dest: int, expected: int
    ):
        result = run_minimum_weight(Solution, n, edges, src1, src2, dest)
        assert_minimum_weight(result, expected)

    @pytest.mark.parametrize(
        "n, edges, src1, src2, dest, expected",
        [
            (100000, [[i, i + 1, 100000] for i in range(99999)], 0, 1, 99999, 9999900000),
            (100000, [[i, 0, 1] for i in range(1, 100000)], 1, 2, 0, 2),
        ],
    )
    def test_minimum_weight_near_limits(
        self, n: int, edges: list[list[int]], src1: int, src2: int, dest: int, expected: int
    ):
        result = run_minimum_weight(Solution, n, edges, src1, src2, dest)
        assert_minimum_weight(result, expected)
