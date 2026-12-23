import pytest

from leetcode_py import logged_test

from .helpers import assert_max_number_of_families, run_max_number_of_families
from .solution import Solution


class TestCinemaSeatAllocation:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, reserved_seats, expected",
        [
            (3, [[1, 2], [1, 3], [1, 8], [2, 6], [3, 1], [3, 10]], 4),
            (2, [[2, 1], [1, 8], [2, 6]], 2),
            (4, [[4, 3], [1, 4], [4, 6], [1, 7]], 4),
            (1, [[1, 1]], 2),
            (1, [[1, 10]], 2),
            (1, [[1, 5]], 1),
            (1, [[1, 2]], 1),
            (1, [[1, 3], [1, 7]], 0),
            (1, [[1, 4], [1, 9]], 0),
            (1, [[1, 2], [1, 9]], 1),
            (
                1,
                [[1, 1], [1, 2], [1, 3], [1, 4], [1, 5], [1, 6], [1, 7], [1, 8], [1, 9], [1, 10]],
                0,
            ),
            (5, [[3, 4]], 9),
            (1000000000, [[1, 1]], 2000000000),
            (1000000000, [[1000000000, 5], [1, 4], [1, 6]], 1999999997),
            (4, [[3, 2], [4, 9], [1, 4], [2, 10]], 5),
            (4, [[2, 5], [1, 8], [4, 2], [1, 4], [1, 3], [4, 9], [3, 4], [4, 3]], 3),
            (2, [[1, 2], [1, 6], [1, 1], [2, 9]], 1),
            (2, [[1, 9], [1, 2], [2, 2], [2, 6], [2, 7], [1, 7], [2, 9], [1, 5]], 0),
        ],
    )
    def test_max_number_of_families(self, n: int, reserved_seats: list[list[int]], expected: int):
        result = run_max_number_of_families(Solution, n, reserved_seats)
        assert_max_number_of_families(result, expected)

    @pytest.mark.parametrize(
        "n, reserved_seats, expected",
        [
            (1000, [[r, s] for r in range(1, 1001) for s in range(1, 11)], 0),
            (10**9, [[r, 1] for r in range(1, 10001)], 2 * 10**9),
            (10**9, [[r, 5] for r in range(1, 10001)], 2 * 10**9 - 10000),
        ],
    )
    def test_max_number_of_families_near_limits(
        self, n: int, reserved_seats: list[list[int]], expected: int
    ):
        result = run_max_number_of_families(Solution, n, reserved_seats)
        assert_max_number_of_families(result, expected)
