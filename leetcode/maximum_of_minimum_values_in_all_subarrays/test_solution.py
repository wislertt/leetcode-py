import pytest

from leetcode_py import logged_test

from .helpers import assert_find_maximums, run_find_maximums
from .solution import Solution


class TestMaximumOfMinimumValuesInAllSubarrays:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([0, 1, 2, 4], [4, 2, 1, 0]),
            ([10, 20, 50, 10], [50, 20, 10, 10]),
            ([7], [7]),
            ([0], [0]),
            ([1000000000], [1000000000]),
            ([3, 3, 3, 3], [3, 3, 3, 3]),
            ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
            ([5, 4, 3, 2, 1], [5, 4, 3, 2, 1]),
            ([2, 1], [2, 1]),
            ([0, 1000000000], [1000000000, 0]),
            ([5, 5, 1, 5, 5, 5], [5, 5, 5, 1, 1, 1]),
            ([1, 3, 2, 3, 1], [3, 2, 2, 1, 1]),
            ([9, 1, 9, 1, 9], [9, 1, 1, 1, 1]),
            ([4, 2, 6, 6, 2, 8, 8, 8, 1, 7], [8, 8, 8, 2, 2, 2, 2, 2, 1, 1]),
            ([1, 1, 0, 2, 3, 2, 2, 0], [3, 2, 2, 2, 0, 0, 0, 0]),
            ([31, 2, 17, 8, 0, 40, 45, 40, 8, 46, 31, 20], [46, 40, 40, 8, 8, 8, 8, 0, 0, 0, 0, 0]),
            (
                [
                    195174420,
                    632532140,
                    212331315,
                    933735107,
                    17944553,
                    281921237,
                    837351841,
                    634336940,
                    408061328,
                    332616160,
                    887712338,
                    260953151,
                    669664355,
                    40535190,
                    995570469,
                ],
                [
                    995570469,
                    634336940,
                    408061328,
                    332616160,
                    332616160,
                    281921237,
                    260953151,
                    260953151,
                    40535190,
                    40535190,
                    17944553,
                    17944553,
                    17944553,
                    17944553,
                    17944553,
                ],
            ),
        ],
    )
    def test_find_maximums(self, nums: list[int], expected: list[int]):
        result = run_find_maximums(Solution, nums)
        assert_find_maximums(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            pytest.param(list(range(100000)), list(range(99999, -1, -1)), id="increasing"),
            pytest.param(list(range(100000, 0, -1)), list(range(100000, 0, -1)), id="decreasing"),
            pytest.param([10**9] * 100000, [10**9] * 100000, id="all-equal"),
            pytest.param(
                [0] * 50000 + [10**9] + [0] * 49999, [10**9] + [0] * 99999, id="single-peak"
            ),
            pytest.param([0, 10**9] * 50000, [10**9] + [0] * 99999, id="alternating"),
        ],
    )
    def test_find_maximums_near_limits(self, nums: list[int], expected: list[int]):
        result = run_find_maximums(Solution, nums)
        assert_find_maximums(result, expected)
