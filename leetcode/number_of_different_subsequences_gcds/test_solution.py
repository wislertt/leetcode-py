import pytest

from leetcode_py import logged_test

from .helpers import assert_count_different_subsequence_gcds, run_count_different_subsequence_gcds
from .solution import Solution


class TestNumberOfDifferentSubsequencesGCDs:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([6, 10, 3], 5),
            ([5, 15, 40, 5, 6], 7),
            ([1], 1),
            ([200000], 1),
            ([7, 7, 7, 7], 1),
            ([2, 3], 3),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 10),
            ([2, 4, 8, 16, 32, 64], 6),
            ([64, 32, 16, 8, 4, 2], 6),
            ([30, 42, 70, 105], 15),
            ([6, 10, 15], 7),
            ([12, 18, 27, 45, 60, 90], 11),
            ([199999, 200000], 3),
            ([100000, 200000, 150000, 125000], 6),
            ([4, 71, 81, 55, 54, 28, 32, 12, 76, 28, 52, 1], 15),
            ([84, 204, 480, 420, 540, 156, 432, 348, 420, 48, 360, 516, 252, 96, 360], 21),
            (
                [
                    158945,
                    34357,
                    34818,
                    113829,
                    36797,
                    56202,
                    44509,
                    69308,
                    133886,
                    33838,
                    28085,
                    44931,
                    62396,
                    125132,
                    122725,
                    19189,
                    130692,
                    116110,
                    139450,
                    7120,
                ],
                38,
            ),
        ],
    )
    def test_count_different_subsequence_gcds(self, nums: list[int], expected: int):
        result = run_count_different_subsequence_gcds(Solution, nums)
        assert_count_different_subsequence_gcds(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([*range(1, 100001)], 100000),
            ([*range(100001, 200001)], 166666),
            ([200000] * 100000, 1),
            ([*range(2, 200001, 2)], 100000),
        ],
    )
    def test_count_different_subsequence_gcds_near_limits(self, nums: list[int], expected: int):
        result = run_count_different_subsequence_gcds(Solution, nums)
        assert_count_different_subsequence_gcds(result, expected)
