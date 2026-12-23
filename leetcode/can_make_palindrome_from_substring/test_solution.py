import pytest

from leetcode_py import logged_test

from .helpers import assert_can_make_pali_queries, run_can_make_pali_queries
from .solution import Solution


class TestCanMakePalindromeFromSubstring:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, queries, expected",
        [
            (
                "abcda",
                [[3, 3, 0], [1, 2, 0], [0, 3, 1], [0, 3, 2], [0, 4, 1]],
                [True, False, False, True, True],
            ),
            ("lyb", [[0, 1, 0], [2, 2, 1]], [False, True]),
            ("a", [[0, 0, 0], [0, 0, 1]], [True, True]),
            ("aa", [[0, 1, 0], [0, 0, 0], [1, 1, 2]], [True, True, True]),
            ("ab", [[0, 1, 0], [0, 1, 1], [0, 1, 2]], [False, True, True]),
            ("aaa", [[0, 2, 2], [0, 2, 0], [1, 2, 0]], [True, True, True]),
            ("abab", [[0, 3, 0], [0, 2, 0], [1, 2, 0], [0, 3, 4]], [True, True, False, True]),
            ("racecar", [[0, 6, 0], [0, 3, 0], [0, 3, 1], [2, 4, 0]], [True, False, False, True]),
            (
                "hunu",
                [[1, 1, 1], [2, 3, 0], [3, 3, 1], [0, 3, 2], [1, 3, 3]],
                [True, False, True, True, True],
            ),
            (
                "abcdefghijklmnopqrstuvwxyz",
                [[0, 25, 12], [0, 25, 13], [0, 24, 12], [0, 24, 11], [25, 25, 0]],
                [False, True, True, False, True],
            ),
            ("zzyyxx", [[0, 5, 0], [1, 4, 0], [1, 4, 1], [0, 5, 0]], [True, False, True, True]),
            (
                "bbccbaac",
                [[6, 6, 1], [0, 3, 1], [0, 7, 0], [0, 5, 5], [0, 7, 3]],
                [True, True, False, True, True],
            ),
            (
                "bbcefcabfbdd",
                [[1, 11, 5], [1, 7, 2], [10, 11, 2], [4, 8, 3], [1, 11, 1], [1, 7, 0]],
                [True, True, True, True, True, False],
            ),
            (
                "dbnzgnicdlwsxlruuqbe",
                [[5, 17, 2], [8, 11, 5], [3, 9, 4], [17, 19, 2], [1, 5, 1], [2, 15, 4]],
                [False, True, True, True, True, False],
            ),
            (
                "tlhrtrzzthicgclxefdzkctqyepuis",
                [
                    [7, 8, 3],
                    [15, 23, 2],
                    [9, 14, 3],
                    [15, 21, 2],
                    [12, 23, 5],
                    [2, 15, 1],
                    [29, 29, 2],
                ],
                [True, False, True, False, True, False, True],
            ),
        ],
    )
    def test_can_make_pali_queries(self, s: str, queries: list[list[int]], expected: list[bool]):
        result = run_can_make_pali_queries(Solution, s, queries)
        assert_can_make_pali_queries(result, expected)

    @pytest.mark.parametrize(
        "s, queries, expected",
        [
            pytest.param(
                "abcdefghijklmnopqrstuvwxyz" * 3845,
                [[0, 99969, 13], [0, 99969, 12]] * 50000,
                [True, False] * 50000,
                id="alphabet-repeated",
            ),
            pytest.param(
                "a" * 1000, [[0, 999, 0], [0, 998, 0]] * 50000, [True] * 100000, id="all-a"
            ),
        ],
    )
    def test_can_make_pali_queries_near_limits(
        self, s: str, queries: list[list[int]], expected: list[bool]
    ):
        result = run_can_make_pali_queries(Solution, s, queries)
        assert_can_make_pali_queries(result, expected)
