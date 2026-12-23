import pytest

from leetcode_py import logged_test

from .helpers import assert_find_numbers, run_find_numbers
from .solution import Solution


class TestFindNumbersWithEvenNumberOfDigits:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([12, 345, 2, 6, 7896], 2),
            ([555, 901, 482, 1771], 1),
            ([1], 0),
            ([10], 1),
            ([100000], 1),
            ([9, 10, 99, 100], 2),
            ([999, 1000, 9999, 10000], 2),
            ([22, 22, 22], 3),
            ([1, 3, 5, 7, 9], 0),
            ([11, 1111, 10101], 2),
            ([5, 50, 500, 5000, 50000], 2),
            ([100000, 99999, 10000, 1000, 100, 10, 1], 3),
            ([42, 7, 2024, 31337, 8, 65536, 77], 3),
        ],
    )
    def test_find_numbers(self, nums: list[int], expected: int):
        result = run_find_numbers(Solution, nums)
        assert_find_numbers(result, expected)

    @pytest.mark.parametrize("nums, expected", [([10] * 500, 500), ([100000] * 499 + [1], 499)])
    def test_find_numbers_near_limits(self, nums: list[int], expected: int):
        result = run_find_numbers(Solution, nums)
        assert_find_numbers(result, expected)
