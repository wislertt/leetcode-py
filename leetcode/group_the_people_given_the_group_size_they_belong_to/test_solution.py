import pytest

from leetcode_py import logged_test

from .helpers import assert_group_the_people, run_group_the_people
from .solution import Solution


class TestGroupThePeopleGivenTheGroupSizeTheyBelongTo:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "group_sizes, expected",
        [
            ([3, 3, 3, 3, 3, 1, 3], [[5], [0, 1, 2], [3, 4, 6]]),
            ([2, 1, 3, 3, 3, 2], [[1], [0, 5], [2, 3, 4]]),
            ([1], [[0]]),
            ([2, 2], [[0, 1]]),
            ([1, 1], [[0], [1]]),
            ([1, 1, 1, 1, 1], [[0], [1], [2], [3], [4]]),
            ([5, 5, 5, 5, 5], [[0, 1, 2, 3, 4]]),
            ([2, 2, 2, 2], [[0, 1], [2, 3]]),
            ([1, 2, 2], [[0], [1, 2]]),
            ([2, 1, 2], [[1], [0, 2]]),
            ([1, 2, 2, 3, 3, 3], [[0], [1, 2], [3, 4, 5]]),
            ([3, 2, 3, 2, 3, 1], [[1, 3], [0, 2, 4], [5]]),
            ([4, 4, 2, 4, 2, 4], [[2, 4], [0, 1, 3, 5]]),
            ([2, 2, 2, 2, 2, 1, 1, 2], [[0, 1], [2, 3], [5], [6], [4, 7]]),
            ([4, 2, 4, 3, 1, 1, 4, 3, 2, 3, 4], [[4], [5], [1, 8], [3, 7, 9], [0, 2, 6, 10]]),
            (
                [4, 2, 2, 4, 3, 3, 3, 4, 3, 3, 3, 2, 4, 2],
                [[1, 2], [4, 5, 6], [8, 9, 10], [0, 3, 7, 12], [11, 13]],
            ),
            (
                [2, 4, 4, 3, 3, 3, 3, 2, 3, 4, 4, 2, 3, 4, 2, 4, 4, 4],
                [[3, 4, 5], [0, 7], [1, 2, 9, 10], [6, 8, 12], [11, 14], [13, 15, 16, 17]],
            ),
        ],
    )
    def test_group_the_people(self, group_sizes: list[int], expected: list[list[int]]):
        result = run_group_the_people(Solution, group_sizes)
        assert_group_the_people(result, group_sizes, expected)

    @pytest.mark.parametrize(
        "group_sizes, expected",
        [
            pytest.param([1] * 500, [[i] for i in range(500)], id="all-singletons"),
            pytest.param([500] * 500, [list(range(500))], id="one-group"),
            pytest.param([2] * 500, [[i, i + 1] for i in range(0, 500, 2)], id="all-pairs"),
        ],
    )
    def test_group_the_people_near_limits(self, group_sizes: list[int], expected: list[list[int]]):
        result = run_group_the_people(Solution, group_sizes)
        assert_group_the_people(result, group_sizes, expected)
