import pytest

from leetcode_py import logged_test

from .helpers import assert_abbreviate_product, run_abbreviate_product
from .solution import Solution


class TestAbbreviatingTheProductOfARange:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "left, right, expected",
        [
            (1, 4, "24e0"),
            (2, 11, "399168e2"),
            (371, 375, "7219856259e3"),
            (1, 1, "1e0"),
            (10, 10, "1e1"),
            (10000, 10000, "1e4"),
            (1, 10, "36288e2"),
            (1, 15, "1307674368e3"),
            (1, 20, "24329...17664e4"),
            (5, 5, "5e0"),
            (24, 27, "4212e2"),
            (100, 102, "10302e2"),
            (999, 1001, "999999e3"),
            (9998, 10000, "99970002e4"),
            (9999, 10000, "9999e4"),
            (1, 100, "93326...16864e24"),
            (1, 1000, "40238...53472e249"),
            (5000, 6000, "31736...43584e253"),
            (1, 10000, "28462...79008e2499"),
            (3139, 3169, "29151...76416e7"),
            (7312, 7321, "43957...69088e2"),
            (5868, 5877, "48778...64928e4"),
            (6910, 6920, "17286...04288e3"),
            (4597, 4630, "37757...18752e10"),
        ],
    )
    def test_abbreviate_product(self, left: int, right: int, expected: str):
        result = run_abbreviate_product(Solution, left, right)
        assert_abbreviate_product(result, expected)
