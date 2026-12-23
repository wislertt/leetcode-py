import pytest

from leetcode_py import logged_test

from .helpers import assert_smallest_string_with_swaps, run_smallest_string_with_swaps
from .solution import Solution


class TestSmallestStringWithSwaps:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, pairs, expected",
        [
            ("dcab", [[0, 3], [1, 2]], "bacd"),
            ("dcab", [[0, 3], [1, 2], [0, 2]], "abcd"),
            ("cba", [[0, 1], [1, 2]], "abc"),
            ("a", [], "a"),
            ("z", [[0, 0]], "z"),
            ("ba", [], "ba"),
            ("ba", [[1, 0]], "ab"),
            ("ab", [[0, 1]], "ab"),
            ("cba", [[1, 1], [0, 2]], "abc"),
            ("dcba", [[0, 1], [0, 1], [1, 0], [2, 3]], "cdab"),
            ("aaaa", [[0, 1], [2, 3], [1, 2]], "aaaa"),
            ("abcdef", [[0, 5], [1, 4], [2, 3]], "abcdef"),
            ("fedcba", [[0, 2], [2, 4], [1, 3], [3, 5]], "badcfe"),
            ("zyxwvu", [[5, 4], [4, 3], [3, 2], [2, 1], [1, 0]], "uvwxyz"),
            ("hgfedcba", [[0, 1], [2, 3], [4, 5], [6, 7], [1, 6]], "abefcdgh"),
            ("bbaabbaa", [[0, 7], [3, 4], [7, 3]], "abaabbab"),
            ("wzyday", [[2, 2], [2, 0], [5, 4]], "wzyday"),
            ("czzzczc", [[0, 2], [2, 0], [1, 1], [5, 5]], "czzzczc"),
            ("ddabbycc", [[6, 2], [7, 5], [6, 2], [4, 1]], "dbabdccy"),
            ("xaawxxcy", [[0, 2], [2, 4], [5, 2], [0, 1], [6, 2]], "aacwxxxy"),
        ],
    )
    def test_smallest_string_with_swaps(self, s: str, pairs: list[list[int]], expected: str):
        result = run_smallest_string_with_swaps(Solution, s, pairs)
        assert_smallest_string_with_swaps(result, expected)

    @pytest.mark.parametrize(
        "s, pairs, expected",
        [
            pytest.param(
                "z" * 50000 + "a" * 50000,
                [[i, i + 1] for i in range(99999)],
                "a" * 50000 + "z" * 50000,
                id="chain",
            ),
            pytest.param(
                "z" * 50000 + "a" * 50000,
                [[i + 1, i] for i in range(99998, -1, -1)],
                "a" * 50000 + "z" * 50000,
                id="reversed-chain",
            ),
            pytest.param(
                "dcba" * 25000,
                [[i, i + 2] for i in range(99998)],
                "ba" * 25000 + "dc" * 25000,
                id="two-interleaved-chains",
            ),
            pytest.param(
                "b" * 99999 + "a", [[0, i] for i in range(1, 100000)], "a" + "b" * 99999, id="star"
            ),
            pytest.param("ba" * 50000, [], "ba" * 50000, id="no-pairs"),
        ],
    )
    def test_smallest_string_with_swaps_near_limits(
        self, s: str, pairs: list[list[int]], expected: str
    ):
        result = run_smallest_string_with_swaps(Solution, s, pairs)
        assert_smallest_string_with_swaps(result, expected)
