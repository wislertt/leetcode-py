import pytest

from leetcode_py import logged_test

from .helpers import assert_largest_number, run_largest_number
from .solution import Solution


class TestFormLargestIntegerWithDigitsThatAddUpToTarget:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "cost, target, expected",
        [
            ([4, 3, 2, 5, 6, 7, 2, 5, 5], 9, "7772"),
            ([7, 6, 5, 5, 5, 6, 8, 7, 8], 12, "85"),
            ([2, 4, 6, 2, 4, 6, 4, 4, 4], 5, "0"),
            ([1, 1, 1, 1, 1, 1, 1, 1, 1], 1, "9"),
            ([5, 5, 5, 5, 5, 5, 5, 5, 5], 4, "0"),
            ([2, 2, 2, 2, 2, 2, 2, 2, 2], 7, "0"),
            ([1, 1, 1, 1, 1, 1, 1, 1, 1], 5, "99999"),
            ([3, 9, 9, 9, 9, 9, 9, 9, 9], 12, "1111"),
            ([9, 9, 9, 9, 9, 2, 9, 9, 3], 11, "96666"),
            ([6, 10, 15, 40, 40, 40, 40, 40, 40], 40, "211111"),
            ([10, 6, 40, 40, 40, 40, 40, 40, 15], 31, "921"),
            ([3, 3, 4, 3, 9, 3, 3, 3, 7], 24, "88888888"),
            ([8, 5, 7, 9, 5, 7, 2, 7, 8], 13, "77775"),
            ([9, 7, 2, 4, 2, 8, 7, 4, 6], 28, "55555555555555"),
            ([5, 7, 2, 2, 6, 6, 7, 8, 6], 16, "44444444"),
            ([3, 9, 4, 7, 5, 6, 6, 9, 2], 14, "9999999"),
            ([5, 2, 9, 7, 4, 3, 2, 3, 7], 25, "877777777777"),
        ],
    )
    def test_largest_number(self, cost: list[int], target: int, expected: str):
        result = run_largest_number(Solution, cost, target)
        assert_largest_number(result, expected)

    @pytest.mark.parametrize(
        "cost, target, expected",
        [
            pytest.param([1] * 9, 5000, "9" * 5000, id="all-ones"),
            pytest.param([5000] * 9, 5000, "9", id="one-digit"),
            pytest.param([2] * 9, 4999, "0", id="impossible"),
            pytest.param(
                [2, 3, 5000, 5000, 5000, 5000, 5000, 5000, 5000],
                4999,
                "2" + "1" * 2498,
                id="one-odd",
            ),
            pytest.param([5000] * 8 + [1], 5000, "9" * 5000, id="only-nine-cheap"),
        ],
    )
    def test_largest_number_near_limits(self, cost: list[int], target: int, expected: str):
        result = run_largest_number(Solution, cost, target)
        assert_largest_number(result, expected)
