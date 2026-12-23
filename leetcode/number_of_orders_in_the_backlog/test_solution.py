import pytest

from leetcode_py import logged_test

from .helpers import assert_get_number_of_backlog_orders, run_get_number_of_backlog_orders
from .solution import Solution


class TestNumberOfOrdersInTheBacklog:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "orders, expected",
        [
            ([[10, 5, 0], [15, 2, 1], [25, 1, 1], [30, 4, 0]], 6),
            ([[7, 1000000000, 1], [15, 3, 0], [5, 999999995, 0], [5, 1, 1]], 999999984),
            ([[1, 1, 0]], 1),
            ([[1000000000, 1000000000, 1]], 1000000000),
            ([[5, 3, 0], [5, 3, 1]], 0),
            ([[5, 3, 1], [5, 3, 0]], 0),
            ([[5, 3, 0], [6, 3, 1]], 6),
            ([[6, 3, 1], [5, 3, 0]], 6),
            ([[1, 2, 1], [2, 2, 1], [3, 2, 1], [2, 5, 0]], 3),
            ([[3, 2, 0], [2, 2, 0], [1, 2, 0], [2, 5, 1]], 3),
            ([[4, 10, 0], [4, 3, 1], [4, 3, 1], [4, 6, 1]], 2),
            ([[1, 1000000000, 0], [2, 1000000000, 0]], 999999993),
            ([[2, 5, 0], [5, 7, 0], [6, 4, 1], [3, 1, 0]], 17),
            ([[4, 5, 1], [8, 1, 0], [2, 6, 0], [8, 1, 0], [1, 4, 0], [1, 9, 1]], 4),
            (
                [
                    [5, 9, 0],
                    [7, 2, 0],
                    [7, 3, 1],
                    [4, 1, 0],
                    [1, 9, 0],
                    [7, 4, 1],
                    [1, 4, 0],
                    [3, 3, 1],
                ],
                25,
            ),
            (
                [
                    [5, 5, 1],
                    [2, 7, 1],
                    [6, 9, 0],
                    [1, 1, 1],
                    [8, 6, 0],
                    [8, 3, 0],
                    [1, 8, 0],
                    [3, 9, 0],
                    [2, 5, 0],
                    [6, 6, 0],
                    [5, 7, 1],
                    [3, 3, 0],
                ],
                29,
            ),
        ],
    )
    def test_get_number_of_backlog_orders(self, orders: list[list[int]], expected: int):
        result = run_get_number_of_backlog_orders(Solution, orders)
        assert_get_number_of_backlog_orders(result, expected)

    @pytest.mark.parametrize(
        "orders, expected",
        [
            ([[1, 10**9, 1]] * 100000, 999300007),
            ([[i, 10**9, 0] for i in range(1, 100001)], 999300007),
            ([[5, 10**9, 0], [5, 10**9, 1]] * 50000, 0),
            ([[i, 1, 1] for i in range(1, 100000)] + [[10**9, 10**9, 0]], 999900001),
        ],
    )
    def test_get_number_of_backlog_orders_near_limits(self, orders: list[list[int]], expected: int):
        result = run_get_number_of_backlog_orders(Solution, orders)
        assert_get_number_of_backlog_orders(result, expected)
