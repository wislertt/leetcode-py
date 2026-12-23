import pytest

from leetcode_py import logged_test

from .helpers import assert_friend_requests, run_friend_requests
from .solution import Solution


class TestProcessRestrictedFriendRequests:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, restrictions, requests, expected",
        [
            (3, [[0, 1]], [[0, 2], [2, 1]], [True, False]),
            (3, [[0, 1]], [[1, 2], [0, 2]], [True, False]),
            (
                5,
                [[0, 1], [1, 2], [2, 3]],
                [[0, 4], [1, 2], [3, 1], [3, 4]],
                [True, False, True, False],
            ),
            (2, [], [[0, 1]], [True]),
            (2, [[0, 1]], [[1, 0]], [False]),
            (2, [[1, 0]], [[0, 1], [0, 1]], [False, False]),
            (4, [], [[0, 1], [1, 0], [2, 3], [1, 2], [0, 3]], [True, True, True, True, True]),
            (4, [[0, 3], [3, 0]], [[0, 1], [2, 3], [1, 2], [0, 1]], [True, True, False, True]),
            (
                6,
                [[0, 5]],
                [[0, 1], [4, 5], [2, 3], [1, 2], [3, 4], [2, 4]],
                [True, True, True, True, False, False],
            ),
            (
                5,
                [[4, 2]],
                [[4, 1], [3, 0], [0, 4], [3, 1], [4, 2], [4, 0], [2, 4]],
                [True, True, True, True, False, True, False],
            ),
            (
                8,
                [[7, 5], [3, 7]],
                [[3, 4], [1, 7], [4, 7], [6, 7], [5, 1], [2, 4], [2, 3]],
                [True, True, False, True, False, True, True],
            ),
            (
                5,
                [[2, 4], [2, 0], [4, 3]],
                [[2, 1], [2, 0], [1, 2], [1, 0], [1, 2], [0, 4], [1, 3]],
                [True, False, True, False, True, True, True],
            ),
            (
                5,
                [[0, 4]],
                [[2, 3], [0, 2], [4, 3], [2, 1], [4, 1], [3, 2], [4, 3]],
                [True, True, False, True, False, True, False],
            ),
            (
                7,
                [[4, 1], [0, 6], [2, 3]],
                [[3, 1], [3, 6], [0, 1], [3, 4], [3, 2]],
                [True, True, False, False, False],
            ),
            (
                7,
                [[0, 4], [5, 2], [4, 1]],
                [[0, 2], [5, 6], [2, 4], [2, 3], [5, 2], [5, 2], [5, 6]],
                [True, True, False, True, False, False, True],
            ),
            (
                6,
                [[2, 4]],
                [[2, 4], [2, 3], [1, 0], [5, 0], [1, 0], [4, 5], [1, 2], [1, 5], [5, 3]],
                [False, True, True, True, True, True, False, True, False],
            ),
        ],
    )
    def test_friend_requests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]], expected: list[bool]
    ):
        result = run_friend_requests(Solution, n, restrictions, requests)
        assert_friend_requests(result, expected)

    @pytest.mark.parametrize(
        "n, restrictions, requests, expected",
        [
            (1000, [[0, 999]], [[i, i + 1] for i in range(999)], [True] * 998 + [False]),
            (1000, [], [[0, i] for i in range(1, 1000)], [True] * 999),
            (
                1000,
                [[i, i + 1] for i in range(999)],
                [[i, i + 1] for i in range(999)],
                [False] * 999,
            ),
            (
                1000,
                [[0, i] for i in range(1, 1000)],
                [[i, i + 1] for i in range(999)],
                [False] + [True] * 998,
            ),
        ],
    )
    def test_friend_requests_near_limits(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]], expected: list[bool]
    ):
        result = run_friend_requests(Solution, n, restrictions, requests)
        assert_friend_requests(result, expected)
