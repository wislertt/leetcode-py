import pytest

from leetcode_py import logged_test

from .helpers import assert_max_candies, run_max_candies
from .solution import Solution


class TestMaximumCandiesYouCanGetFromBoxes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "status, candies, keys, contained_boxes, initial_boxes, expected",
        [
            ([1, 0, 1, 0], [7, 5, 4, 100], [[], [], [1], []], [[1, 2], [3], [], []], [0], 16),
            (
                [1, 0, 0, 0, 0, 0],
                [1, 1, 1, 1, 1, 1],
                [[1, 2, 3, 4, 5], [], [], [], [], []],
                [[1, 2, 3, 4, 5], [], [], [], [], []],
                [0],
                6,
            ),
            ([1], [5], [[]], [[]], [], 0),
            ([0], [5], [[]], [[]], [0], 0),
            ([1], [1000], [[0]], [[]], [0], 1000),
            ([0], [5], [[0]], [[]], [0], 0),
            ([1, 1, 1], [2, 3, 4], [[], [], []], [[], [], []], [2, 0, 1], 9),
            ([0, 1], [10, 20], [[], [0]], [[], []], [0, 1], 30),
            ([1, 0], [10, 20], [[1], []], [[], []], [0], 10),
            ([1, 0, 0], [1, 2, 3], [[], [2], [1]], [[1, 2], [], []], [0], 1),
            ([1, 0, 1], [4, 8, 16], [[], [], [1]], [[], [], []], [1, 2], 24),
            ([1, 1, 0], [37, 21, 26], [[0, 1], [], []], [[2], [], []], [0, 1], 58),
            ([1, 0, 0, 1], [46, 49, 6, 15], [[], [], [], [2]], [[1, 2], [3], [], []], [0], 46),
            (
                [1, 0, 0, 0, 0],
                [3, 20, 6, 25, 33],
                [[2, 3], [2], [], [], [4]],
                [[1, 2], [4], [], [], []],
                [0, 3],
                34,
            ),
            (
                [1, 1, 1, 0, 0, 0],
                [39, 49, 41, 8, 49, 23],
                [[2], [1], [4, 5], [2], [], [2]],
                [[1, 4], [2, 3], [5], [], [], []],
                [0],
                201,
            ),
            (
                [1, 1, 0, 0, 1, 0, 1, 1],
                [37, 50, 34, 39, 45, 5, 23, 28],
                [[2, 6], [0, 4], [], [0, 2], [], [2, 7], [5], []],
                [[2, 5], [3], [], [4, 6], [7], [], [], []],
                [0, 1],
                121,
            ),
        ],
    )
    def test_max_candies(
        self,
        status: list[int],
        candies: list[int],
        keys: list[list[int]],
        contained_boxes: list[list[int]],
        initial_boxes: list[int],
        expected: int,
    ):
        result = run_max_candies(Solution, status, candies, keys, contained_boxes, initial_boxes)
        assert_max_candies(result, expected)

    @pytest.mark.parametrize(
        "status, candies, keys, contained_boxes, initial_boxes, expected",
        [
            (
                [1] * 1000,
                [1000] * 1000,
                [[] for _ in range(1000)],
                [[] for _ in range(1000)],
                list(range(1000)),
                1000000,
            ),
            (
                [1] + [0] * 999,
                [1000] * 1000,
                [[i + 1] for i in range(999)] + [[]],
                [[i + 1] for i in range(999)] + [[]],
                [0],
                1000000,
            ),
            (
                [0] * 1000,
                [1000] * 1000,
                [list(range(1000)) for _ in range(1000)],
                [[] for _ in range(1000)],
                list(range(1000)),
                0,
            ),
        ],
    )
    def test_max_candies_near_limits(
        self,
        status: list[int],
        candies: list[int],
        keys: list[list[int]],
        contained_boxes: list[list[int]],
        initial_boxes: list[int],
        expected: int,
    ):
        result = run_max_candies(Solution, status, candies, keys, contained_boxes, initial_boxes)
        assert_max_candies(result, expected)
