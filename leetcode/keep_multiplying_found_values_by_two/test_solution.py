import pytest

from leetcode_py import logged_test

from .helpers import assert_find_final_value, run_find_final_value
from .solution import Solution


class TestKeepMultiplyingFoundValuesByTwo:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, original, expected",
        [
            ([5, 3, 6, 1, 12], 3, 24),
            ([2, 7, 9], 4, 4),
            ([1], 1, 2),
            ([1], 2, 2),
            ([1000], 1000, 2000),
            ([2, 2, 2], 2, 4),
            ([1, 2, 4, 8, 16], 1, 32),
            ([16, 8, 4, 2, 1], 1, 32),
            ([4, 8, 16], 2, 2),
            ([3, 12, 24], 3, 6),
            ([1, 2, 4, 8, 16, 32, 64, 128, 256, 512], 1, 1024),
            ([250, 500, 1000, 7], 250, 2000),
            ([9, 18, 18, 36, 5], 9, 72),
            ([999, 998, 997], 500, 500),
        ],
    )
    def test_find_final_value(self, nums: list[int], original: int, expected: int):
        result = run_find_final_value(Solution, nums, original)
        assert_find_final_value(result, expected)

    @pytest.mark.parametrize(
        "nums, original, expected", [([1000] * 1000, 1000, 2000), (list(range(1, 1001)), 1, 1024)]
    )
    def test_find_final_value_near_limits(self, nums: list[int], original: int, expected: int):
        result = run_find_final_value(Solution, nums, original)
        assert_find_final_value(result, expected)
