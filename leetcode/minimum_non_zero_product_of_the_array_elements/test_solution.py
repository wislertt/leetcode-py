import pytest

from leetcode_py import logged_test

from .helpers import assert_min_non_zero_product, run_min_non_zero_product
from .solution import Solution


class TestMinimumNonZeroProductOfTheArrayElements:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "p, expected",
        [
            (1, 1),
            (2, 6),
            (3, 1512),
            (4, 581202553),
            (5, 202795991),
            (6, 57405498),
            (10, 586669277),
            (16, 539112180),
            (29, 26450314),
            (30, 945196305),
            (31, 138191773),
            (35, 112322054),
            (45, 865308368),
            (59, 926891661),
            (60, 813987236),
        ],
    )
    def test_min_non_zero_product(self, p: int, expected: int):
        result = run_min_non_zero_product(Solution, p)
        assert_min_non_zero_product(result, expected)
