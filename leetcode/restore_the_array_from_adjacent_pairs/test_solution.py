import pytest

from leetcode_py import logged_test

from .helpers import assert_restore_array, run_restore_array
from .solution import Solution


class TestRestoreTheArrayFromAdjacentPairs:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "adjacent_pairs, expected",
        [
            ([[2, 1], [3, 4], [3, 2]], [1, 2, 3, 4]),
            ([[4, -2], [1, 4], [-3, 1]], [-2, 4, 1, -3]),
            ([[100000, -100000]], [100000, -100000]),
            ([[1, 2]], [1, 2]),
            ([[0, -1]], [-1, 0]),
            ([[1, 2], [2, 3]], [1, 2, 3]),
            ([[3, 2], [1, 2]], [1, 2, 3]),
            ([[-100000, 0], [0, 100000]], [-100000, 0, 100000]),
            ([[5, 4], [2, 3], [1, 2], [4, 3]], [1, 2, 3, 4, 5]),
            ([[-1, -2], [-3, -4], [-2, -3]], [-4, -3, -2, -1]),
            ([[13, -41], [-29, -37], [-37, -41], [34, -29]], [13, -41, -37, -29, 34]),
            ([[2, -43], [-38, -30], [-30, -14], [8, -38], [-14, -43]], [2, -43, -14, -30, -38, 8]),
            (
                [[5, -40], [40, 42], [5, 43], [29, -40], [42, -50], [29, 40]],
                [-50, 42, 40, 29, -40, 5, 43],
            ),
            (
                [[8, -46], [29, 35], [-39, 40], [40, -46], [0, 34], [-39, 34], [8, 29]],
                [0, 34, -39, 40, -46, 8, 29, 35],
            ),
        ],
    )
    def test_restore_array(self, adjacent_pairs: list[list[int]], expected: list[int]):
        result = run_restore_array(Solution, adjacent_pairs)
        assert_restore_array(result, expected)

    @pytest.mark.parametrize(
        "adjacent_pairs, expected",
        [
            ([[i, i + 1] for i in range(-50000, 49999)], list(range(-50000, 50000))),
            ([[i + 1, i] for i in range(49998, -50001, -1)], list(range(-50000, 50000))),
        ],
    )
    def test_restore_array_near_limits(self, adjacent_pairs: list[list[int]], expected: list[int]):
        result = run_restore_array(Solution, adjacent_pairs)
        assert_restore_array(result, expected)
