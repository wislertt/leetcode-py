import pytest

from leetcode_py import logged_test

from .helpers import assert_add_poly, run_add_poly
from .solution import Solution


class TestAddTwoPolynomialsRepresentedAsLinkedLists:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "poly1, poly2, expected",
        [
            ([[1, 1]], [[1, 0]], [[1, 1], [1, 0]]),
            ([[2, 2], [4, 1], [3, 0]], [[3, 2], [-4, 1], [-1, 0]], [[5, 2], [2, 0]]),
            ([[1, 2]], [[-1, 2]], []),
            ([], [], []),
            ([], [[5, 3], [4, 1], [-7, 0]], [[5, 3], [4, 1], [-7, 0]]),
            ([[5, 3], [4, 1], [-7, 0]], [], [[5, 3], [4, 1], [-7, 0]]),
            ([[1, 0]], [[1, 0]], [[2, 0]]),
            ([[7, 0]], [[-7, 0]], []),
            ([[9, 5], [8, 4]], [[7, 3], [6, 2]], [[9, 5], [8, 4], [7, 3], [6, 2]]),
            ([[7, 3], [6, 2]], [[9, 5], [8, 4]], [[9, 5], [8, 4], [7, 3], [6, 2]]),
            ([[1, 4], [1, 2], [1, 0]], [[2, 3], [2, 1]], [[1, 4], [2, 3], [1, 2], [2, 1], [1, 0]]),
            ([[3, 3], [2, 2], [1, 1]], [[-3, 3], [-2, 2], [1, 1]], [[2, 1]]),
            ([[4, 6], [2, 3], [5, 0]], [[-2, 3]], [[4, 6], [5, 0]]),
            ([[1000000000, 1000000000]], [[1000000000, 1000000000]], [[2000000000, 1000000000]]),
            ([[-1000000000, 1000000000], [1, 0]], [[1000000000, 1000000000], [-1, 0]], []),
            ([[-5, 8]], [[3, 9], [5, 8], [1, 1]], [[3, 9], [1, 1]]),
        ],
    )
    def test_add_poly(
        self, poly1: list[list[int]], poly2: list[list[int]], expected: list[list[int]]
    ):
        result = run_add_poly(Solution, poly1, poly2)
        assert_add_poly(result, expected)

    @pytest.mark.parametrize(
        "poly1, poly2, expected",
        [
            (
                [[1, p] for p in range(19999, 0, -2)],
                [[1, p] for p in range(19998, -1, -2)],
                [[1, p] for p in range(19999, -1, -1)],
            ),
            (
                [[10**9, p] for p in range(9999, -1, -1)],
                [[-(10**9), p] for p in range(9999, -1, -1)],
                [],
            ),
            (
                [[10**9, p] for p in range(10**9, 10**9 - 10**4, -1)],
                [[10**9, p] for p in range(10**9, 10**9 - 10**4, -1)],
                [[2 * 10**9, p] for p in range(10**9, 10**9 - 10**4, -1)],
            ),
            (
                [[1, p] for p in range(10**4, 0, -1)],
                [[2, 0]],
                [[1, p] for p in range(10**4, 0, -1)] + [[2, 0]],
            ),
        ],
    )
    def test_add_poly_near_limits(
        self, poly1: list[list[int]], poly2: list[list[int]], expected: list[list[int]]
    ):
        result = run_add_poly(Solution, poly1, poly2)
        assert_add_poly(result, expected)
