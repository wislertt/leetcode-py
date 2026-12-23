import pytest

from leetcode_py import logged_test

from .helpers import assert_get_last_moment, run_get_last_moment
from .solution import Solution


class TestLastMomentBeforeAllAntsFallOutOfAPlank:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, left, right, expected",
        [
            (4, [4, 3], [0, 1], 4),
            (7, [], [0, 1, 2, 3, 4, 5, 6, 7], 7),
            (7, [0, 1, 2, 3, 4, 5, 6, 7], [], 7),
            (1, [0], [], 0),
            (1, [], [1], 0),
            (1, [1], [0], 1),
            (9, [5], [4], 5),
            (6, [6], [0], 6),
            (10, [2, 8], [], 8),
            (10, [], [2, 8], 8),
            (8, [1, 3, 5], [2, 4, 6], 6),
            (19, [5, 18], [3], 18),
            (28, [18], [6, 16, 22], 22),
            (9, [1, 2, 4], [5, 9], 4),
            (29, [7, 26], [3, 20], 26),
            (6, [5], [1], 5),
            (29, [13], [3, 7, 9, 11, 21, 24, 25], 26),
        ],
    )
    def test_get_last_moment(self, n: int, left: list[int], right: list[int], expected: int):
        result = run_get_last_moment(Solution, n, left, right)
        assert_get_last_moment(result, expected)

    @pytest.mark.parametrize(
        "n, left, right, expected",
        [
            (10000, list(range(0, 10001, 2)), list(range(1, 10001, 2)), 10000),
            (10000, [], list(range(10001)), 10000),
            (10000, list(range(10001)), [], 10000),
        ],
    )
    def test_get_last_moment_near_limits(
        self, n: int, left: list[int], right: list[int], expected: int
    ):
        result = run_get_last_moment(Solution, n, left, right)
        assert_get_last_moment(result, expected)
