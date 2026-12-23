import pytest

from leetcode_py import logged_test

from .helpers import assert_reverse_even_length_groups, run_reverse_even_length_groups
from .solution import Solution


class TestReverseNodesInEvenLengthGroups:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "head_vals, expected_vals",
        [
            ([5, 2, 6, 3, 9, 1, 7, 3, 8, 4], [5, 6, 2, 3, 9, 1, 4, 8, 3, 7]),
            ([1, 1, 0, 6], [1, 0, 1, 6]),
            ([1, 1, 0, 6, 5], [1, 0, 1, 5, 6]),
            ([0], [0]),
            ([100000], [100000]),
            ([1, 2], [1, 2]),
            ([1, 2, 3], [1, 3, 2]),
            ([4, 4, 4, 4, 4, 4], [4, 4, 4, 4, 4, 4]),
            ([1, 2, 3, 4], [1, 3, 2, 4]),
            ([1, 2, 3, 4, 5], [1, 3, 2, 5, 4]),
            ([1, 2, 3, 4, 5, 6], [1, 3, 2, 4, 5, 6]),
            ([1, 2, 3, 4, 5, 6, 7, 8], [1, 3, 2, 4, 5, 6, 8, 7]),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 3, 2, 4, 5, 6, 10, 9, 8, 7]),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], [1, 3, 2, 4, 5, 6, 10, 9, 8, 7, 11]),
            (
                [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
                [1, 3, 2, 4, 5, 6, 10, 9, 8, 7, 11, 12, 13, 14, 15],
            ),
            (
                [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21],
                [1, 3, 2, 4, 5, 6, 10, 9, 8, 7, 11, 12, 13, 14, 15, 21, 20, 19, 18, 17, 16],
            ),
            (
                [85914, 34823, 32029, 68768, 28947, 5889, 89329],
                [85914, 32029, 34823, 68768, 28947, 5889, 89329],
            ),
            (
                [83744, 77759, 45684, 3094, 16545, 28376, 80162, 2784, 59417],
                [83744, 45684, 77759, 3094, 16545, 28376, 80162, 2784, 59417],
            ),
            (
                [
                    78078,
                    11935,
                    40746,
                    71067,
                    36343,
                    10245,
                    81887,
                    70925,
                    28306,
                    20379,
                    6541,
                    46289,
                    15685,
                    85010,
                ],
                [
                    78078,
                    40746,
                    11935,
                    71067,
                    36343,
                    10245,
                    20379,
                    28306,
                    70925,
                    81887,
                    85010,
                    15685,
                    46289,
                    6541,
                ],
            ),
            (
                [
                    54854,
                    16300,
                    39679,
                    68825,
                    68529,
                    44186,
                    64136,
                    76893,
                    24542,
                    43923,
                    25503,
                    233,
                    32020,
                    35060,
                    35148,
                    76892,
                    67342,
                    35248,
                    37084,
                    24723,
                    86829,
                    88426,
                    80727,
                    10560,
                    42889,
                    21477,
                    59943,
                    42650,
                    70388,
                    31984,
                ],
                [
                    54854,
                    39679,
                    16300,
                    68825,
                    68529,
                    44186,
                    43923,
                    24542,
                    76893,
                    64136,
                    25503,
                    233,
                    32020,
                    35060,
                    35148,
                    86829,
                    24723,
                    37084,
                    35248,
                    67342,
                    76892,
                    88426,
                    80727,
                    10560,
                    42889,
                    21477,
                    59943,
                    42650,
                    31984,
                    70388,
                ],
            ),
        ],
    )
    def test_reverse_even_length_groups(self, head_vals: list[int], expected_vals: list[int]):
        result = run_reverse_even_length_groups(Solution, head_vals)
        assert_reverse_even_length_groups(result, expected_vals)

    @pytest.mark.parametrize(
        "head_vals, expected_vals",
        [
            ([0] * 99681 + list(range(318)), [0] * 99681 + list(range(317, -1, -1))),
            ([0] * 99681 + list(range(319)), [0] * 99681 + list(range(319))),
            ([100000] * 100000, [100000] * 100000),
        ],
    )
    def test_reverse_even_length_groups_near_limits(
        self, head_vals: list[int], expected_vals: list[int]
    ):
        result = run_reverse_even_length_groups(Solution, head_vals)
        assert_reverse_even_length_groups(result, expected_vals)
