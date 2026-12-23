import pytest

from leetcode_py import logged_test

from .helpers import assert_box_delivering, run_box_delivering
from .solution import Solution


class TestDeliveringBoxesFromStorageToPorts:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "boxes, ports_count, max_boxes, max_weight, expected",
        [
            ([[1, 1], [2, 1], [1, 1]], 2, 3, 3, 4),
            ([[1, 2], [3, 3], [3, 1], [3, 1], [2, 4]], 3, 3, 6, 6),
            ([[1, 4], [1, 2], [2, 1], [2, 1], [3, 2], [3, 4]], 3, 6, 7, 6),
            ([[1, 1]], 1, 1, 1, 2),
            ([[1, 1], [1, 1], [1, 1], [1, 1]], 1, 4, 4, 2),
            ([[1, 1], [1, 1], [1, 1], [1, 1], [1, 1]], 1, 2, 10, 6),
            ([[1, 1], [2, 1], [3, 1], [4, 1]], 4, 1, 10, 8),
            ([[1, 1], [2, 1], [3, 1], [4, 1]], 4, 4, 4, 5),
            ([[1, 5], [2, 5], [3, 5]], 3, 3, 5, 6),
            ([[1, 1], [2, 1], [2, 1], [1, 1]], 2, 2, 100, 6),
            ([[2, 1], [1, 2], [1, 2], [2, 1], [2, 1]], 2, 3, 4, 6),
            ([[1, 3], [2, 1], [1, 3], [2, 1], [2, 3], [3, 2], [3, 2]], 3, 4, 6, 9),
            (
                [[3, 2], [2, 4], [3, 4], [1, 3], [1, 2], [2, 1], [1, 1], [1, 2], [1, 2], [1, 5]],
                3,
                4,
                8,
                12,
            ),
            ([[2, 5], [3, 2], [3, 2], [3, 1], [1, 3], [3, 1], [3, 3], [3, 4], [2, 1]], 3, 2, 7, 12),
            (
                [[2, 4], [1, 1], [3, 2], [2, 3], [1, 4], [2, 5], [2, 2], [2, 5], [1, 1], [3, 1]],
                3,
                4,
                9,
                13,
            ),
        ],
    )
    def test_box_delivering(
        self,
        boxes: list[list[int]],
        ports_count: int,
        max_boxes: int,
        max_weight: int,
        expected: int,
    ):
        result = run_box_delivering(Solution, boxes, ports_count, max_boxes, max_weight)
        assert_box_delivering(result, expected)

    @pytest.mark.parametrize(
        "boxes, ports_count, max_boxes, max_weight, expected",
        [
            ([[1, 1]] * 100000, 1, 100000, 100000, 2),
            ([[1, 1], [2, 1]] * 50000, 2, 100000, 100000, 100001),
            ([[1, 1], [2, 1]] * 50000, 2, 1, 100000, 200000),
            ([[100000, 100000]] * 100000, 100000, 100000, 100000, 200000),
            ([[i + 1, 1] for i in range(100000)], 100000, 100000, 100000, 100001),
            ([[i // 3 % 7 + 1, i % 5 + 1] for i in range(100000)], 7, 50000, 1000, 33637),
        ],
    )
    def test_box_delivering_near_limits(
        self,
        boxes: list[list[int]],
        ports_count: int,
        max_boxes: int,
        max_weight: int,
        expected: int,
    ):
        result = run_box_delivering(Solution, boxes, ports_count, max_boxes, max_weight)
        assert_box_delivering(result, expected)
