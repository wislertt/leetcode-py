import pytest

from leetcode_py import logged_test

from .helpers import assert_sort_items, run_sort_items
from .solution import Solution


class TestSortItemsByGroupsRespectingDependencies:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, m, group, before_items, expected",
        [
            (
                8,
                2,
                [-1, -1, 1, 0, 0, 1, 0, -1],
                [[], [6], [5], [6], [3, 6], [], [], []],
                [6, 3, 4, 1, 5, 2, 0, 7],
            ),
            (8, 2, [-1, -1, 1, 0, 0, 1, 0, -1], [[], [6], [5], [6], [3], [], [4], []], []),
            (1, 1, [-1], [[]], [0]),
            (1, 1, [0], [[]], [0]),
            (2, 1, [0, 0], [[1], []], [1, 0]),
            (2, 1, [-1, -1], [[1], [0]], []),
            (2, 2, [1, 1], [[1], [0]], []),
            (3, 1, [0, -1, 0], [[], [0], [1]], []),
            (3, 1, [0, -1, 0], [[], [0], [0]], [0, 2, 1]),
            (4, 2, [0, 1, 0, 1], [[], [0], [], [2]], [0, 2, 1, 3]),
            (4, 2, [0, 1, 0, 1], [[], [0], [3], []], []),
            (5, 5, [4, 4, -1, 2, 2], [[3], [], [0, 1], [], [3]], [3, 4, 0, 1, 2]),
            (6, 3, [0, 0, 1, 1, 2, 2], [[4], [], [0], [], [], [3]], []),
            (6, 3, [0, 1, 1, 2, 2, 1], [[], [0, 2], [3], [], [0], [0]], [0, 3, 4, 2, 1, 5]),
            (7, 3, [2, 1, 1, 1, 0, 1, -1], [[5], [], [5], [4], [], [], [1]], [4, 1, 3, 5, 2, 0, 6]),
            (
                7,
                3,
                [2, 1, 0, 2, 0, 0, 0],
                [[], [3], [3, 4], [], [], [3, 4], [4]],
                [0, 3, 1, 4, 2, 5, 6],
            ),
            (8, 3, [1, 2, 1, 2, 1, 0, 2, 1], [[4, 6], [], [0], [2, 4], [], [], [], [0, 2, 6]], []),
            (
                8,
                2,
                [0, -1, -1, -1, -1, 1, -1, 0],
                [[1, 6, 7], [], [], [], [1, 7], [3], [7], [1, 3]],
                [],
            ),
            (
                7,
                3,
                [1, 0, -1, 2, 1, 2, 1],
                [[2, 6], [0], [], [], [], [], [5]],
                [2, 3, 5, 4, 6, 0, 1],
            ),
            (
                7,
                3,
                [-1, -1, 0, 2, 2, 1, 1],
                [[2, 5], [], [], [], [], [2, 4], []],
                [1, 2, 3, 4, 5, 6, 0],
            ),
            (
                8,
                4,
                [0, 1, 3, 1, 2, 3, 1, -1],
                [[1, 5, 7], [], [], [1], [], [], [5], []],
                [2, 5, 1, 3, 6, 4, 7, 0],
            ),
            (8, 4, [0, 2, 0, -1, 3, 0, 3, 0], [[6], [0, 2], [], [2], [6, 7], [6], [], [2]], []),
        ],
    )
    def test_sort_items(
        self, n: int, m: int, group: list[int], before_items: list[list[int]], expected: list[int]
    ):
        result = run_sort_items(Solution, n, m, group, before_items)
        assert_sort_items(result, expected, group, before_items)

    @pytest.mark.parametrize(
        "n, m, group, before_items, expected",
        [
            (
                30000,
                1,
                [0] * 30000,
                [[i + 1] for i in range(29999)] + [[]],
                list(range(29999, -1, -1)),
            ),
            (
                30000,
                1,
                [-1] * 30000,
                [[i - 1] if i else [] for i in range(30000)],
                list(range(30000)),
            ),
            (
                30000,
                30000,
                list(range(30000)),
                [[i - 1] if i else [] for i in range(30000)],
                list(range(30000)),
            ),
            (
                30000,
                15000,
                [i // 2 for i in range(30000)],
                [[i - 1] if i else [] for i in range(30000)],
                list(range(30000)),
            ),
            (30000, 1, [0] * 30000, [[(i + 1) % 30000] for i in range(30000)], []),
            (
                30000,
                2,
                [i % 2 for i in range(30000)],
                [[i - 1] if i else [] for i in range(30000)],
                [],
            ),
            (
                600,
                6,
                [i // 100 for i in range(600)],
                [list(range(i)) for i in range(600)],
                list(range(600)),
            ),
        ],
    )
    def test_sort_items_near_limits(
        self, n: int, m: int, group: list[int], before_items: list[list[int]], expected: list[int]
    ):
        result = run_sort_items(Solution, n, m, group, before_items)
        assert_sort_items(result, expected, group, before_items)
