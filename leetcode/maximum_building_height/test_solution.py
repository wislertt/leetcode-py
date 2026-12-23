import pytest

from leetcode_py import logged_test

from .helpers import assert_max_building, run_max_building
from .solution import Solution


class TestMaximumBuildingHeight:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, restrictions, expected",
        [
            (5, [[2, 1], [4, 1]], 2),
            (6, [], 5),
            (10, [[5, 3], [2, 5], [7, 4], [10, 3]], 5),
            (2, [], 1),
            (2, [[2, 0]], 0),
            (2, [[2, 1000000000]], 1),
            (3, [[3, 0]], 1),
            (4, [[4, 0]], 1),
            (10, [[10, 0]], 4),
            (10, [[9, 0], [2, 0], [5, 9]], 3),
            (10, [[2, 9], [3, 8], [4, 7]], 9),
            (10, [[8, 1], [3, 7], [6, 6]], 4),
            (20, [[20, 19], [10, 2]], 12),
            (8, [[5, 8], [3, 3], [4, 8], [6, 4]], 6),
            (15, [[5, 1], [12, 8], [15, 0], [6, 1], [8, 4], [13, 3], [7, 5]], 5),
            (
                25,
                [
                    [11, 2],
                    [9, 1],
                    [5, 5],
                    [25, 5],
                    [20, 2],
                    [2, 5],
                    [10, 6],
                    [4, 6],
                    [24, 3],
                    [3, 0],
                    [17, 3],
                    [12, 4],
                ],
                5,
            ),
        ],
    )
    def test_max_building(self, n: int, restrictions: list[list[int]], expected: int):
        result = run_max_building(Solution, n, restrictions)
        assert_max_building(result, expected)

    @pytest.mark.parametrize(
        "n, restrictions, expected",
        [
            (1000000000, [], 999999999),
            (1000000000, [[1000000000, 1000000000]], 999999999),
            (1000000000, [[1000000000, 0]], 499999999),
            (100001, [[i, 0] for i in range(2, 100002)], 0),
            (1000000000, [[i, 1000000000] for i in range(100001, 1, -1)], 999999999),
            (1000000000, [[i * 10000, i % 2 * 5000] for i in range(1, 100001)], 7500),
        ],
    )
    def test_max_building_near_limits(self, n: int, restrictions: list[list[int]], expected: int):
        result = run_max_building(Solution, n, restrictions)
        assert_max_building(result, expected)
