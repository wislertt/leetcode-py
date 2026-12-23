import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_teachings, run_minimum_teachings
from .solution import Solution


class TestMinimumNumberOfPeopleToTeach:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, languages, friendships, expected",
        [
            (2, [[1], [2], [1, 2]], [[1, 2], [1, 3], [2, 3]], 1),
            (3, [[2], [1, 3], [1, 2], [3]], [[1, 4], [1, 2], [3, 4], [2, 3]], 2),
            (2, [[1], [2]], [[1, 2]], 1),
            (2, [[1], [1]], [[1, 2]], 0),
            (2, [[1, 2], [1, 2], [1, 2]], [[1, 2], [2, 3]], 0),
            (3, [[1], [2], [3]], [[1, 2], [1, 3], [2, 3]], 2),
            (4, [[1], [2], [2], [2]], [[1, 2], [1, 3], [1, 4]], 1),
            (3, [[1], [1], [2], [3]], [[1, 2], [3, 4]], 1),
            (5, [[1], [2], [3], [4], [5]], [[1, 2], [3, 4]], 3),
            (3, [[1], [2], [1], [2], [3]], [[1, 2], [3, 4], [1, 3], [2, 4]], 2),
            (4, [[1], [2], [2, 1], [3], [3, 4]], [[1, 3], [4, 5], [3, 5], [2, 4], [1, 2]], 3),
            (
                3,
                [[3], [3, 2], [2, 3], [2, 1], [2, 1], [1], [2]],
                [[2, 3], [4, 6], [1, 3], [6, 7], [1, 2], [5, 6], [2, 7]],
                1,
            ),
            (
                4,
                [[3, 1], [3, 2], [4, 2], [2, 3], [1, 2], [1], [1, 2], [1, 2], [4]],
                [[1, 5], [1, 9], [7, 8], [6, 9], [3, 9], [3, 5], [7, 9], [4, 8], [4, 9]],
                2,
            ),
            (
                3,
                [
                    [2, 3],
                    [3, 1],
                    [1],
                    [3, 1],
                    [1, 2],
                    [3, 1],
                    [3, 1],
                    [2],
                    [3, 1],
                    [1],
                    [2, 1],
                    [3, 1],
                ],
                [
                    [1, 2],
                    [1, 12],
                    [3, 9],
                    [4, 9],
                    [3, 5],
                    [7, 10],
                    [5, 6],
                    [7, 9],
                    [3, 10],
                    [8, 12],
                    [3, 8],
                    [1, 5],
                ],
                1,
            ),
        ],
    )
    def test_minimum_teachings(
        self, n: int, languages: list[list[int]], friendships: list[list[int]], expected: int
    ):
        result = run_minimum_teachings(Solution, n, languages, friendships)
        assert_minimum_teachings(result, expected)

    @pytest.mark.parametrize(
        "n, languages, friendships, expected",
        [
            (
                500,
                [[i] for i in range(1, 501)],
                [[i, i + 1] for i in range(1, 500)] + [[1, 500]],
                499,
            ),
            (
                500,
                [list(range(1, 501)) for _ in range(500)],
                [[i, i + 1] for i in range(1, 500)] + [[1, 500]],
                0,
            ),
            (
                2,
                [[1 + i % 2] for i in range(500)],
                [[i, i + 1] for i in range(1, 500)] + [[1, 500]],
                250,
            ),
        ],
    )
    def test_minimum_teachings_near_limits(
        self, n: int, languages: list[list[int]], friendships: list[list[int]], expected: int
    ):
        result = run_minimum_teachings(Solution, n, languages, friendships)
        assert_minimum_teachings(result, expected)
