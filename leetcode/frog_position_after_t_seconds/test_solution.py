import pytest

from leetcode_py import logged_test

from .helpers import assert_frog_position, run_frog_position
from .solution import Solution


class TestFrogPositionAfterTSeconds:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, edges, t, target, expected",
        [
            (7, [[1, 2], [1, 3], [1, 7], [2, 4], [2, 6], [3, 5]], 2, 4, 0.16666666666666666),
            (7, [[1, 2], [1, 3], [1, 7], [2, 4], [2, 6], [3, 5]], 1, 7, 0.3333333333333333),
            (7, [[1, 2], [1, 3], [1, 7], [2, 4], [2, 6], [3, 5]], 20, 6, 0.16666666666666666),
            (7, [[1, 2], [1, 3], [1, 7], [2, 4], [2, 6], [3, 5]], 1, 4, 0.0),
            (7, [[1, 2], [1, 3], [1, 7], [2, 4], [2, 6], [3, 5]], 2, 7, 0.3333333333333333),
            (7, [[1, 2], [1, 3], [1, 7], [2, 4], [2, 6], [3, 5]], 3, 7, 0.3333333333333333),
            (7, [[1, 2], [1, 3], [1, 7], [2, 4], [2, 6], [3, 5]], 2, 2, 0.0),
            (1, [], 1, 1, 1.0),
            (2, [[2, 1]], 1, 2, 1.0),
            (2, [[1, 2]], 1, 1, 0.0),
            (3, [[2, 1], [3, 2]], 1, 2, 1.0),
            (5, [[1, 2], [2, 3], [3, 4], [4, 5]], 4, 5, 1.0),
            (5, [[1, 2], [2, 3], [3, 4], [4, 5]], 3, 5, 0.0),
            (5, [[1, 2], [2, 3], [3, 4], [4, 5]], 50, 5, 1.0),
            (7, [[1, 4], [1, 2], [4, 6], [4, 5], [2, 3], [2, 7]], 2, 5, 0.25),
            (
                10,
                [[5, 6], [2, 3], [2, 7], [4, 5], [3, 10], [1, 2], [3, 9], [7, 8], [1, 4]],
                2,
                7,
                0.25,
            ),
            (
                9,
                [[1, 2], [2, 5], [2, 4], [2, 3], [3, 7], [5, 6], [3, 8], [8, 9]],
                2,
                3,
                0.3333333333333333,
            ),
            (9, [[2, 3], [1, 2], [3, 7], [3, 8], [2, 6], [2, 9], [3, 4], [2, 5]], 2, 9, 0.25),
        ],
    )
    def test_frog_position(
        self, n: int, edges: list[list[int]], t: int, target: int, expected: float
    ):
        result = run_frog_position(Solution, n, edges, t, target)
        assert_frog_position(result, expected)

    @pytest.mark.parametrize(
        "n, edges, t, target, expected",
        [
            (100, [[1, i] for i in range(2, 101)], 1, 100, 1 / 99),
            (100, [[1, i] for i in range(2, 101)], 50, 2, 1 / 99),
            (100, [[1, i] for i in range(2, 101)], 50, 1, 0.0),
            (100, [[i, i + 1] for i in range(1, 100)], 50, 51, 1.0),
            (100, [[i, i + 1] for i in range(1, 100)], 50, 100, 0.0),
        ],
    )
    def test_frog_position_near_limits(
        self, n: int, edges: list[list[int]], t: int, target: int, expected: float
    ):
        result = run_frog_position(Solution, n, edges, t, target)
        assert_frog_position(result, expected)
