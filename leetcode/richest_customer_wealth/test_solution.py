import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_wealth, run_maximum_wealth
from .solution import Solution


class TestRichestCustomerWealth:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "accounts, expected",
        [
            ([[1, 2, 3], [3, 2, 1]], 6),
            ([[1, 5], [7, 3], [3, 5]], 10),
            ([[2, 8, 7], [7, 1, 3], [1, 9, 5]], 17),
            ([[1]], 1),
            ([[100]], 100),
            ([[1, 2, 3, 4, 5]], 15),
            ([[4], [9], [2]], 9),
            ([[5, 5], [5, 5], [5, 5]], 10),
            ([[1, 1], [2, 2], [3, 3], [4, 4]], 8),
            ([[10, 1, 1], [3, 3, 3], [1, 1, 1]], 12),
            ([[69, 37, 27, 65], [69, 97, 5, 3], [67, 11, 44, 10]], 198),
            ([[79, 90, 86], [90, 42, 55], [40, 12, 62], [27, 88, 11], [45, 71, 52]], 255),
            (
                [
                    [62, 30, 86, 85, 89, 78],
                    [26, 91, 41, 67, 37, 76],
                    [46, 24, 3, 41, 25, 53],
                    [35, 34, 44, 20, 8, 87],
                    [64, 86, 47, 40, 67, 91],
                    [70, 40, 40, 47, 69, 89],
                ],
                430,
            ),
        ],
    )
    def test_maximum_wealth(self, accounts: list[list[int]], expected: int):
        result = run_maximum_wealth(Solution, accounts)
        assert_maximum_wealth(result, expected)

    @pytest.mark.parametrize(
        "accounts, expected",
        [
            ([[100] * 50 for _ in range(50)], 5000),
            ([[1] * 50 for _ in range(50)], 50),
            ([[1] * 50 for _ in range(49)] + [[100] * 50], 5000),
        ],
    )
    def test_maximum_wealth_near_limits(self, accounts: list[list[int]], expected: int):
        result = run_maximum_wealth(Solution, accounts)
        assert_maximum_wealth(result, expected)
