import pytest

from leetcode_py import logged_test

from .helpers import assert_count_routes, run_count_routes
from .solution import Solution


class TestCountAllPossibleRoutes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "locations, start, finish, fuel, expected",
        [
            ([2, 3, 6, 8, 4], 1, 3, 5, 4),
            ([4, 3, 1], 1, 0, 6, 5),
            ([5, 2, 1], 0, 2, 3, 0),
            ([1, 2], 0, 1, 1, 1),
            ([1, 2], 0, 0, 1, 1),
            ([1, 2], 0, 0, 200, 101),
            ([1, 1000000000], 0, 1, 200, 0),
            ([1, 1000000000], 1, 1, 200, 1),
            ([1, 2, 3], 0, 2, 40, 615088286),
            ([10, 20, 30, 40], 3, 0, 29, 0),
            ([10, 20, 30, 40], 3, 0, 30, 4),
            ([9, 7, 5, 3, 1], 2, 2, 12, 91),
            ([4, 6, 21, 11, 14], 3, 1, 37, 1552),
            ([22, 11, 27, 1, 20, 8, 9], 4, 5, 25, 592),
            ([7, 27, 15, 13, 5, 18], 4, 2, 37, 4276),
            ([22, 21, 19, 8, 25, 23, 9], 1, 3, 10, 0),
        ],
    )
    def test_count_routes(
        self, locations: list[int], start: int, finish: int, fuel: int, expected: int
    ):
        result = run_count_routes(Solution, locations, start, finish, fuel)
        assert_count_routes(result, expected)

    @pytest.mark.parametrize(
        "locations, start, finish, fuel, expected",
        [
            (list(range(1, 101)), 0, 99, 200, 709861113),
            (list(range(100, 0, -1)), 50, 50, 200, 228073236),
            (list(range(1, 200, 2)), 0, 0, 200, 333828534),
            ([10**9 - i for i in range(100)], 99, 0, 200, 709861113),
        ],
    )
    def test_count_routes_near_limits(
        self, locations: list[int], start: int, finish: int, fuel: int, expected: int
    ):
        result = run_count_routes(Solution, locations, start, finish, fuel)
        assert_count_routes(result, expected)
