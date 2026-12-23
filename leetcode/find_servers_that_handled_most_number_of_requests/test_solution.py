import pytest

from leetcode_py import logged_test

from .helpers import assert_busiest_servers, run_busiest_servers
from .solution import Solution


class TestFindServersThatHandledMostNumberOfRequests:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "k, arrival, load, expected",
        [
            (3, [1, 2, 3, 4, 5], [5, 2, 3, 3, 3], [1]),
            (3, [1, 2, 3, 4], [1, 2, 1, 2], [0]),
            (3, [1, 2, 3], [10, 12, 11], [0, 1, 2]),
            (1, [1], [1], [0]),
            (5, [7], [3], [0]),
            (1, [1, 2, 3, 4], [10, 1, 1, 1], [0]),
            (2, [1, 2, 3], [2, 10, 1], [0]),
            (2, [1, 2, 3, 4], [100, 100, 1, 1], [0, 1]),
            (3, [1, 2, 3, 4, 8], [20, 1, 20, 1, 1], [1]),
            (3, [1, 2, 3, 4, 5, 6], [1, 1, 1, 1, 1, 1], [0, 1, 2]),
            (4, [1, 2, 3, 4, 5], [1, 100, 100, 100, 1], [0]),
            (2, [999999998, 999999999, 1000000000], [1000000000, 1, 1], [1]),
            (3, [3, 7, 15, 17, 18, 25, 27, 31], [4, 1, 8, 6, 9, 6, 4, 8], [0, 1]),
            (
                4,
                [6, 9, 10, 12, 18, 20, 21, 23, 26, 30, 39, 47],
                [11, 11, 9, 7, 5, 1, 9, 3, 3, 5, 9, 5],
                [0, 1, 2, 3],
            ),
            (
                5,
                [7, 11, 21, 25, 27, 30, 32, 36, 37, 39, 41, 48, 49, 51, 54, 58],
                [10, 1, 13, 5, 15, 13, 1, 3, 1, 13, 1, 6, 7, 5, 15, 14],
                [1, 2],
            ),
            (
                7,
                [
                    1,
                    2,
                    3,
                    5,
                    8,
                    9,
                    13,
                    14,
                    18,
                    33,
                    34,
                    40,
                    48,
                    49,
                    51,
                    54,
                    55,
                    61,
                    69,
                    70,
                    80,
                    84,
                    87,
                    94,
                ],
                [
                    13,
                    18,
                    17,
                    16,
                    1,
                    1,
                    1,
                    19,
                    6,
                    3,
                    3,
                    3,
                    17,
                    19,
                    10,
                    12,
                    18,
                    18,
                    17,
                    7,
                    2,
                    9,
                    1,
                    10,
                ],
                [0, 2, 4],
            ),
        ],
    )
    def test_busiest_servers(
        self, k: int, arrival: list[int], load: list[int], expected: list[int]
    ):
        result = run_busiest_servers(Solution, k, arrival, load)
        assert_busiest_servers(result, expected)

    @pytest.mark.parametrize(
        "k, arrival, load, expected",
        [
            (100000, list(range(1, 100001)), [10**9] * 100000, list(range(100000))),
            (1, list(range(1, 100001)), [10**9] * 100000, [0]),
            (3, list(range(1, 100001)), [1] * 100000, [0]),
            (100000, list(range(999900001, 1000000001)), [1] * 100000, list(range(100000))),
            (2, list(range(1, 100001)), [10**9, 1] * 50000, [1]),
        ],
    )
    def test_busiest_servers_near_limits(
        self, k: int, arrival: list[int], load: list[int], expected: list[int]
    ):
        result = run_busiest_servers(Solution, k, arrival, load)
        assert_busiest_servers(result, expected)
