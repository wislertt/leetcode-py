import pytest

from leetcode_py import logged_test

from .helpers import assert_largest_multiple_of_three, run_largest_multiple_of_three
from .solution import Solution


class TestLargestMultipleOfThree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "digits, expected",
        [
            ([8, 1, 9], "981"),
            ([8, 6, 7, 1, 0], "8760"),
            ([1], ""),
            ([0], "0"),
            ([3], "3"),
            ([2], ""),
            ([0, 0, 0, 0], "0"),
            ([1, 1, 1], "111"),
            ([1, 1], ""),
            ([2, 2], ""),
            ([1, 2], "21"),
            ([0, 1], "0"),
            ([5, 8], ""),
            ([2, 2, 1, 1, 1], "2211"),
            ([1, 1, 1, 2], "111"),
            ([3, 6, 9], "963"),
            ([9, 8, 6, 8, 6], "966"),
            ([0, 0, 1, 1], "0"),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9], "987654321"),
            ([1, 6, 4, 0, 3, 7, 6], "7664310"),
            ([4, 4, 0, 5, 0, 6, 1, 9, 4, 4, 3, 7], "97644443100"),
            ([5, 1, 1, 3, 5, 1, 4], "543111"),
            ([7, 1, 2, 5, 0, 0, 5, 5], "7555200"),
            ([0, 5, 6, 7, 1], "7650"),
        ],
    )
    def test_largest_multiple_of_three(self, digits: list[int], expected: str):
        result = run_largest_multiple_of_three(Solution, digits)
        assert_largest_multiple_of_three(result, expected)

    @pytest.mark.parametrize(
        "digits, expected",
        [
            ([9] * 10000, "9" * 10000),
            ([0] * 10000, "0"),
            ([1] * 10000, "1" * 9999),
            ([2] * 9999 + [1], "2" * 9999),
            ([0] * 9999 + [1], "0"),
            (list(range(10)) * 1000, "".join(str(d) * 1000 for d in range(9, -1, -1))),
        ],
    )
    def test_largest_multiple_of_three_near_limits(self, digits: list[int], expected: str):
        result = run_largest_multiple_of_three(Solution, digits)
        assert_largest_multiple_of_three(result, expected)
