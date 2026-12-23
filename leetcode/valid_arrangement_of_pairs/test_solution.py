import pytest

from leetcode_py import logged_test

from .helpers import assert_valid_arrangement, run_valid_arrangement
from .solution import Solution


class TestValidArrangementOfPairs:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "pairs, expected",
        [
            ([[5, 1], [4, 5], [11, 9], [9, 4]], [[11, 9], [9, 4], [4, 5], [5, 1]]),
            ([[1, 3], [3, 2], [2, 1]], [[1, 3], [3, 2], [2, 1]]),
            ([[1, 2], [1, 3], [2, 1]], [[1, 2], [2, 1], [1, 3]]),
            ([[0, 1]], [[0, 1]]),
            ([[1000000000, 0]], [[1000000000, 0]]),
            ([[0, 1000000000], [1000000000, 0]], [[0, 1000000000], [1000000000, 0]]),
            ([[3, 4], [2, 3], [1, 2]], [[1, 2], [2, 3], [3, 4]]),
            ([[1, 2], [2, 1], [1, 3], [3, 1], [1, 4]], [[1, 2], [2, 1], [1, 3], [3, 1], [1, 4]]),
            ([[0, 5], [0, 1], [1, 0]], [[0, 1], [1, 0], [0, 5]]),
            (
                [[1, 2], [2, 3], [3, 1], [1, 4], [4, 5], [5, 1]],
                [[1, 2], [2, 3], [3, 1], [1, 4], [4, 5], [5, 1]],
            ),
            ([[8, 7], [7, 8], [8, 9]], [[8, 7], [7, 8], [8, 9]]),
            ([[1, 3], [0, 3], [0, 4], [3, 1], [4, 0]], [[0, 4], [4, 0], [0, 3], [3, 1], [1, 3]]),
            (
                [[2, 4], [4, 0], [4, 2], [1, 3], [3, 4], [3, 1], [0, 3]],
                [[2, 4], [4, 0], [0, 3], [3, 1], [1, 3], [3, 4], [4, 2]],
            ),
            ([[4, 2], [2, 4], [1, 4], [2, 1]], [[2, 4], [4, 2], [2, 1], [1, 4]]),
            ([[2, 0], [2, 1], [1, 4], [0, 2], [4, 0]], [[2, 0], [0, 2], [2, 1], [1, 4], [4, 0]]),
            ([[3, 0], [2, 1], [0, 3], [1, 2], [1, 0]], [[1, 2], [2, 1], [1, 0], [0, 3], [3, 0]]),
        ],
    )
    def test_valid_arrangement(self, pairs: list[list[int]], expected: list[list[int]]):
        result = run_valid_arrangement(Solution, pairs)
        assert_valid_arrangement(result, expected)

    @pytest.mark.parametrize(
        "pairs, expected",
        [
            pytest.param(
                [[i, i + 1] for i in range(99999, -1, -1)],
                [[i, i + 1] for i in range(100000)],
                id="long-path",
            ),
            pytest.param(
                [[0, i] for i in range(1, 50001)] + [[i, 0] for i in range(1, 50001)],
                [p for i in range(1, 50001) for p in ([0, i], [i, 0])],
                id="hub-loops",
            ),
        ],
    )
    def test_valid_arrangement_near_limits(self, pairs: list[list[int]], expected: list[list[int]]):
        result = run_valid_arrangement(Solution, pairs)
        assert_valid_arrangement(result, expected)
