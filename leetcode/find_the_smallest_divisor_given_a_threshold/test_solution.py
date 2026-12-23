import pytest

from leetcode_py import logged_test

from .helpers import assert_smallest_divisor, run_smallest_divisor
from .solution import Solution


class TestFindTheSmallestDivisorGivenAThreshold:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, threshold, expected",
        [
            ([1, 2, 5, 9], 6, 5),
            ([44, 22, 33, 11, 1], 5, 44),
            ([1], 1, 1),
            ([7], 1, 7),
            ([10], 3, 4),
            ([2, 3, 5, 7, 11], 11, 3),
            ([19], 5, 4),
            ([5, 5, 5, 5], 8, 3),
            ([1, 2, 3, 4, 5], 15, 1),
            ([1, 2, 3, 4, 5], 14, 2),
            ([100, 200, 300], 3, 300),
            ([962551, 933661, 905225], 10, 311221),
            ([961, 10, 390, 761, 228], 19, 138),
            ([53, 792, 704], 11, 159),
            ([643, 681, 658, 36, 984, 41], 15, 246),
            ([153, 497, 602, 300, 630, 775, 109, 955], 24, 194),
        ],
    )
    def test_smallest_divisor(self, nums: list[int], threshold: int, expected: int):
        result = run_smallest_divisor(Solution, nums, threshold)
        assert_smallest_divisor(result, expected)

    @pytest.mark.parametrize(
        "nums, threshold, expected",
        [
            pytest.param([10**6] * 50000, 50000, 1000000, id="max-values-tight"),
            pytest.param([10**6] * 50000, 1000000, 50000, id="max-values-loose"),
            pytest.param([1] * 50000, 50000, 1, id="all-ones"),
            pytest.param(list(range(1, 50001)), 1000000, 1283, id="range"),
            pytest.param([10**6] + [1] * 49999, 50000, 1000000, id="one-large"),
        ],
    )
    def test_smallest_divisor_near_limits(self, nums: list[int], threshold: int, expected: int):
        result = run_smallest_divisor(Solution, nums, threshold)
        assert_smallest_divisor(result, expected)
