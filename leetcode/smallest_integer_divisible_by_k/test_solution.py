import pytest

from leetcode_py import logged_test

from .helpers import assert_smallest_repunit_div_by_k, run_smallest_repunit_div_by_k
from .solution import Solution


class TestSmallestIntegerDivisibleByK:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "k, expected",
        [
            (1, 1),
            (2, -1),
            (3, 3),
            (4, -1),
            (5, -1),
            (6, -1),
            (7, 6),
            (9, 9),
            (10, -1),
            (11, 2),
            (13, 6),
            (17, 16),
            (19, 18),
            (25, -1),
            (27, 27),
            (37, 3),
            (41, 5),
            (81, 81),
            (101, 4),
            (111, 3),
            (1111, 4),
            (2187, 2187),
            (9901, 12),
            (59049, 59049),
            (99989, 99988),
            (99990, -1),
            (99999, 45),
            (100000, -1),
        ],
    )
    def test_smallest_repunit_div_by_k(self, k: int, expected: int):
        result = run_smallest_repunit_div_by_k(Solution, k)
        assert_smallest_repunit_div_by_k(result, expected)
