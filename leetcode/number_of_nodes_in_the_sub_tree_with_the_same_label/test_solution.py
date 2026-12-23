import pytest

from leetcode_py import logged_test

from .helpers import assert_count_sub_trees, run_count_sub_trees
from .solution import Solution


class TestNumberOfNodesInTheSubTreeWithTheSameLabel:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, edges, labels, expected",
        [
            (7, [[0, 1], [0, 2], [1, 4], [1, 5], [2, 3], [2, 6]], "abaedcd", [2, 1, 1, 1, 1, 1, 1]),
            (4, [[0, 1], [1, 2], [0, 3]], "bbbb", [4, 2, 1, 1]),
            (5, [[0, 1], [0, 2], [1, 3], [0, 4]], "aabab", [3, 2, 1, 1, 1]),
            (1, [], "z", [1]),
            (2, [[0, 1]], "aa", [2, 1]),
            (2, [[1, 0]], "ab", [1, 1]),
            (4, [[3, 2], [2, 1], [1, 0]], "aaaa", [4, 3, 2, 1]),
            (5, [[0, 1], [0, 2], [0, 3], [0, 4]], "abcde", [1, 1, 1, 1, 1]),
            (6, [[5, 0], [4, 0], [3, 5], [2, 3], [1, 2]], "ababab", [3, 1, 1, 2, 1, 3]),
            (6, [[2, 3], [3, 4], [1, 2], [3, 5], [0, 1]], "bbcaba", [3, 2, 1, 2, 1, 1]),
            (
                8,
                [[1, 6], [1, 4], [0, 1], [0, 2], [0, 5], [2, 3], [2, 7]],
                "acbcbbcc",
                [1, 2, 1, 1, 1, 1, 1, 1],
            ),
            (
                10,
                [[3, 8], [0, 2], [3, 6], [3, 4], [2, 3], [0, 1], [0, 5], [4, 7], [6, 9]],
                "bacbbaaaba",
                [4, 1, 1, 3, 1, 1, 2, 1, 1, 1],
            ),
            (
                12,
                [
                    [2, 4],
                    [0, 11],
                    [0, 3],
                    [0, 6],
                    [0, 1],
                    [4, 8],
                    [2, 5],
                    [0, 9],
                    [0, 2],
                    [3, 7],
                    [0, 10],
                ],
                "bbbbccbabbab",
                [8, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            ),
            (
                15,
                [
                    [0, 2],
                    [5, 7],
                    [0, 1],
                    [1, 3],
                    [2, 6],
                    [12, 13],
                    [0, 4],
                    [2, 8],
                    [4, 11],
                    [7, 12],
                    [2, 10],
                    [0, 5],
                    [0, 9],
                    [4, 14],
                ],
                "cacabbbaaabcbca",
                [4, 2, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            ),
        ],
    )
    def test_count_sub_trees(
        self, n: int, edges: list[list[int]], labels: str, expected: list[int]
    ):
        result = run_count_sub_trees(Solution, n, edges, labels)
        assert_count_sub_trees(result, expected)

    @pytest.mark.parametrize(
        "n, edges, labels, expected",
        [
            (100000, [[i, i + 1] for i in range(99999)], "a" * 100000, list(range(100000, 0, -1))),
            (100000, [[0, i] for i in range(1, 100000)], "b" * 100000, [100000] + [1] * 99999),
            (
                100000,
                [[i + 1, i] for i in range(99999)],
                "ab" * 50000,
                [(100001 - i) // 2 for i in range(100000)],
            ),
        ],
    )
    def test_count_sub_trees_near_limits(
        self, n: int, edges: list[list[int]], labels: str, expected: list[int]
    ):
        result = run_count_sub_trees(Solution, n, edges, labels)
        assert_count_sub_trees(result, expected)
