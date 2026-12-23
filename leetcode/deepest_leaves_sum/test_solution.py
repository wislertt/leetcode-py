import pytest

from leetcode_py import logged_test

from .helpers import assert_deepest_leaves_sum, run_deepest_leaves_sum
from .solution import Solution


class TestDeepestLeavesSum:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, expected",
        [
            ([1, 2, 3, 4, 5, None, 6, 7, None, None, None, None, 8], 15),
            ([6, 7, 8, 2, 7, 1, 3, 9, None, 1, 4, None, None, None, 5], 19),
            ([1], 1),
            ([100], 100),
            ([1, 2], 2),
            ([1, None, 2], 2),
            ([1, 2, 3], 5),
            ([5, 5, 5, 5, 5, 5, 5], 20),
            ([1, 2, 3, 4], 4),
            ([1, 2, 3, None, None, None, 4], 4),
            ([1, 2, 3, 4, None, None, 5], 9),
            ([10, 9, 8, 7, 6, 5, 4, 3, 2, 1], 6),
            ([1, 2, 3, 4, None, None, None, 5, None, 6], 6),
            (
                [
                    62,
                    73,
                    60,
                    95,
                    None,
                    85,
                    69,
                    None,
                    None,
                    None,
                    92,
                    None,
                    52,
                    None,
                    14,
                    None,
                    None,
                    55,
                ],
                55,
            ),
            (
                [
                    19,
                    62,
                    42,
                    None,
                    29,
                    90,
                    27,
                    None,
                    28,
                    44,
                    55,
                    None,
                    None,
                    13,
                    76,
                    59,
                    25,
                    None,
                    None,
                    8,
                    None,
                    None,
                    97,
                    None,
                    None,
                    None,
                    72,
                    94,
                    None,
                    None,
                    None,
                    48,
                ],
                142,
            ),
            (
                [
                    18,
                    38,
                    32,
                    55,
                    None,
                    9,
                    33,
                    30,
                    95,
                    2,
                    None,
                    None,
                    None,
                    66,
                    17,
                    None,
                    None,
                    None,
                    None,
                    13,
                    46,
                    None,
                    19,
                    None,
                    None,
                    89,
                    76,
                ],
                165,
            ),
            (
                [
                    100,
                    8,
                    47,
                    42,
                    73,
                    None,
                    None,
                    46,
                    24,
                    51,
                    62,
                    None,
                    None,
                    None,
                    94,
                    23,
                    None,
                    None,
                    None,
                    31,
                ],
                31,
            ),
        ],
    )
    def test_deepest_leaves_sum(self, root_list: list[int | None], expected: int):
        result = run_deepest_leaves_sum(Solution, root_list)
        assert_deepest_leaves_sum(result, expected)

    @pytest.mark.parametrize(
        "root_list, expected",
        [([1] + [None, 1] * 9998 + [None, 7], 7), ([100] * 10000, 100 * (10000 - 8191))],
    )
    def test_deepest_leaves_sum_near_limits(self, root_list: list[int | None], expected: int):
        result = run_deepest_leaves_sum(Solution, root_list)
        assert_deepest_leaves_sum(result, expected)
