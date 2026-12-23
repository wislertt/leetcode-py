import pytest

from leetcode_py import logged_test

from .helpers import assert_number_of_sets, run_number_of_sets
from .solution import Solution


class TestNumberOfSetsOfKNonOverlappingLineSegments:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, k, expected",
        [
            (4, 2, 5),
            (3, 1, 3),
            (30, 7, 796297179),
            (2, 1, 1),
            (3, 2, 1),
            (4, 1, 6),
            (4, 3, 1),
            (5, 2, 15),
            (5, 3, 7),
            (6, 3, 28),
            (10, 4, 1287),
            (10, 9, 1),
            (50, 10, 984308396),
            (1000, 1, 499500),
            (1000, 500, 70047606),
            (1000, 999, 1),
        ],
    )
    def test_number_of_sets(self, n: int, k: int, expected: int):
        result = run_number_of_sets(Solution, n, k)
        assert_number_of_sets(result, expected)
