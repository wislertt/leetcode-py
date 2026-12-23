import pytest

from leetcode_py import logged_test

from .helpers import assert_closest_room, run_closest_room
from .solution import Solution


class TestClosestRoom:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "rooms, queries, expected",
        [
            ([[2, 2], [1, 2], [3, 2]], [[3, 1], [3, 3], [5, 2]], [3, -1, 3]),
            ([[1, 4], [2, 3], [3, 5], [4, 1], [5, 2]], [[2, 3], [2, 4], [2, 5]], [2, 1, 3]),
            ([[1, 1]], [[1, 1]], [1]),
            ([[1, 1]], [[1, 2]], [-1]),
            ([[5, 3]], [[1, 3], [10000000, 3]], [5, 5]),
            ([[4, 2], [6, 2]], [[5, 2]], [4]),
            ([[6, 9], [4, 1]], [[5, 1], [5, 2]], [4, 6]),
            ([[1, 5], [2, 5], [3, 5], [4, 5]], [[3, 5], [3, 5], [9, 1]], [3, 3, 4]),
            ([[10000000, 10000000], [1, 1]], [[1, 10000000], [10000000, 1]], [10000000, 10000000]),
            ([[10, 1], [20, 2], [30, 3]], [[1, 3], [30, 1], [19, 2], [25, 1]], [30, 30, 20, 20]),
            (
                [[4, 8], [31, 8], [10, 9], [16, 6], [15, 9]],
                [[26, 5], [29, 2], [35, 2], [31, 4]],
                [31, 31, 31, 31],
            ),
            (
                [[28, 2], [25, 4], [13, 1], [37, 1], [18, 7], [12, 4], [36, 2]],
                [[20, 6], [31, 1], [26, 1], [16, 10], [31, 10], [36, 7]],
                [18, 28, 25, -1, -1, 18],
            ),
            (
                [
                    [26, 6],
                    [10, 7],
                    [19, 4],
                    [37, 9],
                    [28, 2],
                    [18, 2],
                    [17, 6],
                    [11, 7],
                    [5, 1],
                    [25, 3],
                ],
                [[39, 4], [9, 10], [5, 1], [8, 7], [44, 1], [3, 10]],
                [37, -1, 5, 10, 37, -1],
            ),
            (
                [
                    [2, 3],
                    [13, 2],
                    [18, 5],
                    [35, 8],
                    [39, 6],
                    [8, 5],
                    [3, 5],
                    [27, 4],
                    [37, 6],
                    [29, 8],
                    [23, 2],
                    [33, 8],
                ],
                [[27, 6], [45, 7], [13, 5], [19, 3], [41, 4], [15, 9], [39, 7], [32, 8]],
                [29, 35, 8, 18, 39, -1, 35, 33],
            ),
        ],
    )
    def test_closest_room(
        self, rooms: list[list[int]], queries: list[list[int]], expected: list[int]
    ):
        result = run_closest_room(Solution, rooms, queries)
        assert_closest_room(result, expected)

    @pytest.mark.parametrize(
        "rooms, queries, expected",
        [
            pytest.param(
                [[i, i] for i in range(1, 100001)],
                [[1, q % 100 * 1000 + 1] for q in range(10000)],
                [q % 100 * 1000 + 1 for q in range(10000)],
                id="increasing-sizes",
            ),
            pytest.param(
                [[i * 100, 10**7 if i in (1, 100000) else 1] for i in range(1, 100001)],
                [[q % 100 * 100000 + 1, 10**7] for q in range(10000)],
                [100 if q % 100 * 100000 + 1 <= 5000050 else 10**7 for q in range(10000)],
                id="far-ends",
            ),
        ],
    )
    def test_closest_room_near_limits(
        self, rooms: list[list[int]], queries: list[list[int]], expected: list[int]
    ):
        result = run_closest_room(Solution, rooms, queries)
        assert_closest_room(result, expected)
