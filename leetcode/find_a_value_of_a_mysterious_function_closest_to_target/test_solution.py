import pytest

from leetcode_py import logged_test

from .helpers import assert_closest_to_target, run_closest_to_target
from .solution import Solution


class TestFindAValueOfAMysteriousFunctionClosestToTarget:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, target, expected",
        [
            ([9, 12, 3, 7, 15], 5, 2),
            ([1000000, 1000000, 1000000], 1, 999999),
            ([1, 2, 4, 8, 16], 0, 0),
            ([1], 0, 1),
            ([1], 1, 0),
            ([1000000], 10000000, 9000000),
            ([5, 5, 5], 5, 0),
            ([1, 2, 3, 4, 5], 6, 1),
            ([15, 7, 3, 1], 4, 1),
            ([1, 3, 7, 15], 10000000, 9999985),
            ([15, 26, 24, 22, 19, 30], 11, 1),
            ([37, 61, 36, 53, 42, 38, 33, 50], 22, 10),
            ([216, 255, 248, 174, 185, 150, 168, 133, 230, 254, 203, 255], 100, 28),
            (
                [522, 600, 801, 963, 547, 817, 558, 853, 889, 833, 863, 1022, 1021, 936, 897],
                300,
                212,
            ),
        ],
    )
    def test_closest_to_target(self, arr: list[int], target: int, expected: int):
        result = run_closest_to_target(Solution, arr, target)
        assert_closest_to_target(result, expected)

    @pytest.mark.parametrize(
        "arr, target, expected",
        [([1000000] * 100000, 0, 1000000), (list(range(1, 100001)), 10**7, 9900000)],
    )
    def test_closest_to_target_near_limits(self, arr: list[int], target: int, expected: int):
        result = run_closest_to_target(Solution, arr, target)
        assert_closest_to_target(result, expected)
