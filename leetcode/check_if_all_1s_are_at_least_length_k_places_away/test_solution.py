import pytest

from leetcode_py import logged_test

from .helpers import assert_k_length_apart, run_k_length_apart
from .solution import Solution


class TestCheckIfAll1sAreAtLeastLengthKPlacesAway:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1, 0, 0, 0, 1, 0, 0, 1], 2, True),
            ([1, 0, 0, 1, 0, 1], 2, False),
            ([0], 0, True),
            ([1], 1, True),
            ([0, 0, 0, 0], 4, True),
            ([1, 1, 1, 1], 0, True),
            ([1, 1], 1, False),
            ([1, 0, 1], 1, True),
            ([1, 0, 1], 2, False),
            ([0, 1, 0, 0, 0], 5, True),
            ([1, 0, 0, 0, 0, 1], 4, True),
            ([1, 0, 0, 0, 0, 1], 5, False),
            ([0, 0, 1, 0, 0, 1, 1], 2, False),
            ([1, 0, 0, 1, 0, 0, 1, 0, 0, 1], 2, True),
            ([0, 0, 1, 0, 0, 0, 0, 0, 0], 3, True),
            ([1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1], 3, False),
            ([1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0], 0, True),
            ([0, 0, 1, 0, 0, 1, 0, 0], 0, True),
        ],
    )
    def test_k_length_apart(self, nums: list[int], k: int, expected: bool):
        result = run_k_length_apart(Solution, nums, k)
        assert_k_length_apart(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1] * 100000, 0, True),
            ([1] * 100000, 1, False),
            ([0] * 100000, 100000, True),
            ([1] + [0] * 99998 + [1], 99998, True),
            ([1] + [0] * 99998 + [1], 99999, False),
            ([1, 0, 0] * 33333, 2, True),
        ],
    )
    def test_k_length_apart_near_limits(self, nums: list[int], k: int, expected: bool):
        result = run_k_length_apart(Solution, nums, k)
        assert_k_length_apart(result, expected)
