import pytest

from leetcode_py import logged_test

from .helpers import assert_min_distance, run_min_distance
from .solution import Solution


class TestAllocateMailboxes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "houses, k, expected",
        [
            ([1, 4, 8, 10, 20], 3, 5),
            ([2, 3, 5, 12, 18], 2, 9),
            ([7], 1, 0),
            ([1, 10000], 1, 9999),
            ([1, 10000], 2, 0),
            ([20, 8, 1, 10, 4], 3, 5),
            ([18, 3, 12, 2, 5], 1, 25),
            ([1, 2, 3], 1, 2),
            ([1, 2, 3, 4], 2, 2),
            ([7, 4, 6, 1], 1, 8),
            ([1, 2, 3, 100, 101, 102], 2, 4),
            ([1, 50, 100, 150, 200], 5, 0),
            ([1, 2, 3, 50, 51, 52, 1000, 1001, 1002], 3, 6),
            ([15, 1, 27, 9, 33, 4, 21, 40, 12, 6], 4, 23),
            ([100, 7, 56, 3, 89, 41, 2, 77, 65, 30, 18, 95], 5, 48),
        ],
    )
    def test_min_distance(self, houses: list[int], k: int, expected: int):
        result = run_min_distance(Solution, houses, k)
        assert_min_distance(result, expected)

    @pytest.mark.parametrize(
        "houses, k, expected",
        [
            (list(range(1, 101)), 1, 2500),
            (list(range(1, 101)), 50, 50),
            (list(range(1, 101)), 100, 0),
            (list(range(10000, 0, -101)), 1, 252500),
            (list(range(1, 10001, 101)), 50, 5050),
        ],
    )
    def test_min_distance_near_limits(self, houses: list[int], k: int, expected: int):
        result = run_min_distance(Solution, houses, k)
        assert_min_distance(result, expected)
