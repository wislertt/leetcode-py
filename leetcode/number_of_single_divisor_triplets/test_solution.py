import pytest

from leetcode_py import logged_test

from .helpers import assert_single_divisor_triplet, run_single_divisor_triplet
from .solution import Solution


class TestNumberOfSingleDivisorTriplets:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([4, 6, 7, 3, 2], 12),
            ([1, 2, 2], 6),
            ([1, 1, 1], 0),
            ([2, 3, 5], 0),
            ([2, 2, 4], 0),
            ([3, 3, 4], 0),
            ([100, 100, 99], 0),
            ([1, 2, 3], 0),
            ([1, 2, 3, 4, 5, 6, 7, 8], 138),
            ([9, 7, 5, 3, 3, 5, 7, 9], 60),
            ([1, 1, 1, 2, 2, 1, 2], 72),
            ([6, 3, 9, 2, 7, 10, 10, 6, 8, 3, 4, 9], 330),
            ([90, 62, 60, 58, 88, 8, 25, 42, 89, 32, 15, 29, 41, 95, 79, 96, 15, 15, 17, 49], 660),
            (
                [
                    11,
                    1,
                    11,
                    1,
                    11,
                    1,
                    7,
                    2,
                    11,
                    5,
                    2,
                    3,
                    7,
                    12,
                    6,
                    6,
                    11,
                    7,
                    7,
                    9,
                    3,
                    4,
                    9,
                    9,
                    6,
                    8,
                    3,
                    10,
                    8,
                    10,
                ],
                9048,
            ),
        ],
    )
    def test_single_divisor_triplet(self, nums: list[int], expected: int):
        result = run_single_divisor_triplet(Solution, nums)
        assert_single_divisor_triplet(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1] * 100000, 0),
            ([1] * 50000 + [2] * 50000, 374992500000000),
            ([2] * 33333 + [3] * 33333 + [4] * 33334, 444437777777778),
            (list(range(1, 101)) * 1000, 134137329000000),
        ],
    )
    def test_single_divisor_triplet_near_limits(self, nums: list[int], expected: int):
        result = run_single_divisor_triplet(Solution, nums)
        assert_single_divisor_triplet(result, expected)
