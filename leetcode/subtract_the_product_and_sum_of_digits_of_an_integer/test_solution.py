import pytest

from leetcode_py import logged_test

from .helpers import assert_subtract_product_and_sum, run_subtract_product_and_sum
from .solution import Solution


class TestSubtractTheProductAndSumOfDigitsOfAnInteger:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (234, 15),
            (4421, 21),
            (1, 0),
            (9, 0),
            (10, -1),
            (11, -1),
            (22, 0),
            (99, 63),
            (100, -1),
            (123, 0),
            (705, -12),
            (1111, -3),
            (99999, 59004),
            (100000, -1),
            (55555, 3100),
        ],
    )
    def test_subtract_product_and_sum(self, n: int, expected: int):
        result = run_subtract_product_and_sum(Solution, n)
        assert_subtract_product_and_sum(result, expected)
