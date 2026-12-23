import pytest

from leetcode_py import logged_test

from .helpers import assert_get_distances, run_get_distances
from .solution import Solution


class TestIntervalsBetweenIdenticalElements:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([2, 1, 3, 1, 2, 3, 3], [4, 2, 7, 2, 4, 4, 5]),
            ([10, 5, 10, 10], [5, 0, 3, 4]),
            ([1], [0]),
            ([100000], [0]),
            ([7, 7], [1, 1]),
            ([1, 2], [0, 0]),
            ([5, 5, 5, 5, 5], [10, 7, 6, 7, 10]),
            ([1, 2, 3, 4, 5], [0, 0, 0, 0, 0]),
            ([1, 2, 1, 2, 1, 2], [6, 6, 4, 4, 6, 6]),
            ([1, 1, 2, 2, 3, 3], [1, 1, 1, 1, 1, 1]),
            ([3, 2, 1, 1, 2, 3], [5, 3, 1, 1, 3, 5]),
            ([100000, 1, 1, 1, 100000], [4, 3, 2, 3, 4]),
            ([1, 1, 2, 2, 1, 2, 1, 2], [11, 9, 9, 7, 9, 7, 13, 11]),
            ([3, 1, 1, 1, 3, 1, 3, 2, 1, 1], [10, 22, 18, 16, 6, 16, 8, 0, 22, 26]),
            ([1, 4, 3, 3, 2, 1, 1, 3, 1, 3, 4, 2], [19, 9, 13, 11, 7, 9, 9, 11, 13, 15, 9, 7]),
            (
                [1, 5, 3, 2, 5, 3, 1, 1, 3, 1, 3, 4, 5, 2, 5],
                [22, 27, 17, 10, 21, 11, 10, 10, 11, 14, 15, 0, 21, 10, 25],
            ),
        ],
    )
    def test_get_distances(self, arr: list[int], expected: list[int]):
        result = run_get_distances(Solution, arr)
        assert_get_distances(result, expected)

    @pytest.mark.parametrize(
        "arr, expected",
        [
            pytest.param(
                [100000] * 100000,
                [i * (i + 1) // 2 + (99999 - i) * (100000 - i) // 2 for i in range(100000)],
                id="all-equal",
            ),
            pytest.param(list(range(1, 100001)), [0] * 100000, id="all-distinct"),
            pytest.param(
                [1, 2] * 50000,
                [x for i in range(50000) for x in [i * (i + 1) + (49999 - i) * (50000 - i)] * 2],
                id="two-alternating",
            ),
        ],
    )
    def test_get_distances_near_limits(self, arr: list[int], expected: list[int]):
        result = run_get_distances(Solution, arr)
        assert_get_distances(result, expected)
