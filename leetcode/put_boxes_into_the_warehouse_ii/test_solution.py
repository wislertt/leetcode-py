import pytest

from leetcode_py import logged_test

from .helpers import assert_max_boxes_in_warehouse, run_max_boxes_in_warehouse
from .solution import Solution


class TestPutBoxesIntoTheWarehouseII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "boxes, warehouse, expected",
        [
            ([1, 2, 2, 3, 4], [3, 4, 1, 2], 4),
            ([3, 5, 5, 2], [2, 1, 3, 4, 5], 3),
            ([1], [1], 1),
            ([2], [1], 0),
            ([1, 2], [2], 1),
            ([4, 4, 4], [5], 1),
            ([1, 2, 3], [1, 2, 3, 4], 3),
            ([1, 2, 3], [4, 3, 2, 1], 3),
            ([5, 5], [5, 1, 5], 2),
            ([5, 5, 5], [5, 5, 1, 5], 3),
            ([2, 2, 2], [1, 9, 1], 0),
            ([3, 1, 2], [2, 2, 2], 2),
            ([4, 3, 4, 1], [5, 3, 3, 4, 1], 3),
            ([1000000000, 1000000000], [1000000000, 1, 1000000000], 2),
            ([1000000000, 1], [999999999, 1, 999999999], 1),
            ([7, 6, 5, 4, 3, 2, 1], [1, 2, 3, 4, 5, 6, 7], 7),
            ([1, 4, 3, 3], [5, 4, 3], 3),
            ([4, 4, 6, 3, 5, 3], [6, 6, 3, 2], 3),
            ([2, 2, 6, 1, 1], [5, 7, 3, 3], 4),
            ([2, 6, 6, 6, 2, 3], [5, 2, 2, 1, 5], 3),
            ([1, 5, 1, 4], [6, 3, 5, 6], 4),
            ([5, 1, 2, 4, 5, 3], [6, 2, 6, 3, 4], 5),
        ],
    )
    def test_max_boxes_in_warehouse(self, boxes: list[int], warehouse: list[int], expected: int):
        result = run_max_boxes_in_warehouse(Solution, boxes, warehouse)
        assert_max_boxes_in_warehouse(result, expected)

    @pytest.mark.parametrize(
        "boxes, warehouse, expected",
        [
            ([1] * 100000, [10**9] * 100000, 100000),
            ([10**9] * 100000, [10**9 - 1] * 100000, 0),
            (list(range(1, 100001)), list(range(1, 100001)), 100000),
            ([10**9] * 100000, [10**9] + [1] * 99998 + [10**9], 2),
            ([2] * 100000, [2] * 50000 + [1] + [2] * 49999, 99999),
        ],
    )
    def test_max_boxes_in_warehouse_near_limits(
        self, boxes: list[int], warehouse: list[int], expected: int
    ):
        result = run_max_boxes_in_warehouse(Solution, boxes, warehouse)
        assert_max_boxes_in_warehouse(result, expected)
