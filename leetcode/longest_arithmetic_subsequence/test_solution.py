import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_arith_seq_length, run_longest_arith_seq_length
from .solution import Solution


class TestLongestArithmeticSubsequence:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([3, 6, 9, 12], 4),
            ([9, 4, 7, 2, 10], 3),
            ([20, 1, 15, 3, 10, 5, 8], 4),
            ([0, 500], 2),
            ([500, 0], 2),
            ([7, 7], 2),
            ([5, 5, 5, 5, 5], 5),
            ([1, 2, 4], 2),
            ([1, 2, 4, 8, 16, 32], 2),
            ([10, 8, 6, 4, 2, 0], 6),
            ([0, 250, 500], 3),
            ([500, 250, 0], 3),
            ([1, 5, 1, 5, 1, 5], 3),
            ([1, 1, 2, 2, 3, 3], 3),
            ([3, 1, 2, 3, 3, 4, 5], 5),
            ([83, 20, 17, 43, 52, 78, 68, 45], 2),
            ([0, 1, 1, 8, 7, 3, 0, 9, 12, 11], 3),
            ([13, 20, 16, 1, 16, 16, 1, 18, 18, 8, 11, 8], 3),
            ([28, 15, 21, 1, 12, 28, 22, 2, 19, 3, 25, 19, 2, 30, 16], 3),
            ([17, 37, 36, 19, 0, 28, 33, 23, 25, 31, 12, 26, 29, 36, 2, 58, 47, 6, 33, 9], 3),
            (
                [
                    435,
                    389,
                    79,
                    350,
                    495,
                    151,
                    496,
                    146,
                    277,
                    5,
                    79,
                    198,
                    234,
                    490,
                    229,
                    162,
                    394,
                    405,
                    376,
                    192,
                    52,
                    449,
                    67,
                    321,
                    304,
                ],
                2,
            ),
        ],
    )
    def test_longest_arith_seq_length(self, nums: list[int], expected: int):
        result = run_longest_arith_seq_length(Solution, nums)
        assert_longest_arith_seq_length(result, expected)
