import pytest

from leetcode_py import logged_test

from .helpers import assert_get_min_dist_sum, run_get_min_dist_sum
from .solution import Solution


class TestBestPositionForAServiceCentre:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "positions, expected",
        [
            ([[0, 1], [1, 0], [1, 2], [2, 1]], 4.0),
            ([[1, 1], [3, 3]], 2.82843),
            ([[1, 1]], 0.0),
            ([[0, 0], [0, 0]], 0.0),
            ([[0, 0], [100, 100]], 141.42136),
            ([[0, 0], [0, 100], [100, 0], [100, 100]], 282.84271),
            ([[0, 0], [1, 0], [2, 0], [3, 0], [4, 0]], 6.0),
            ([[0, 0], [4, 0], [2, 3]], 6.4641),
            ([[0, 0], [100, 0], [50, 1]], 100.02),
            ([[5, 5], [5, 5], [5, 5], [90, 10], [10, 90]], 170.29386),
            ([[1, 1], [1, 1], [2, 2], [2, 2]], 2.82843),
            ([[44, 23], [18, 45], [6, 73], [0, 76], [10, 50], [30, 7], [92, 59]], 224.96514),
            (
                [[34, 23], [57, 30], [1, 79], [45, 71], [88, 12], [63, 99], [14, 6], [72, 54]],
                312.35897,
            ),
        ],
    )
    def test_get_min_dist_sum(self, positions: list[list[int]], expected: float):
        result = run_get_min_dist_sum(Solution, positions)
        assert_get_min_dist_sum(result, expected)

    @pytest.mark.parametrize(
        "positions, expected",
        [
            ([[0, 0]] * 25 + [[100, 100]] * 25, 3535.53391),
            ([[100, 100]] * 50, 0.0),
            ([[i, i] for i in range(50)], 883.88348),
            ([[2 * i, 100 * (i % 2)] for i in range(50)], 2869.36608),
            ([[(37 * i) % 101, (53 * i + 7) % 101] for i in range(50)], 1943.59988),
        ],
    )
    def test_get_min_dist_sum_near_limits(self, positions: list[list[int]], expected: float):
        result = run_get_min_dist_sum(Solution, positions)
        assert_get_min_dist_sum(result, expected)
