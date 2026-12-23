import pytest

from leetcode_py import logged_test

from .helpers import assert_finding_users_active_minutes, run_finding_users_active_minutes
from .solution import Solution


class TestFindingTheUsersActiveMinutes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "logs, k, expected",
        [
            ([[0, 5], [1, 2], [0, 2], [0, 5], [1, 3]], 5, [0, 2, 0, 0, 0]),
            ([[1, 1], [2, 2], [2, 3]], 4, [1, 1, 0, 0]),
            ([[0, 1]], 1, [1]),
            ([[1000000000, 100000]], 3, [1, 0, 0]),
            ([[5, 7], [5, 7], [5, 7]], 2, [1, 0]),
            ([[1, 1], [1, 2], [1, 3], [1, 4]], 4, [0, 0, 0, 1]),
            ([[1, 4], [2, 4], [3, 4]], 3, [3, 0, 0]),
            ([[1, 1], [2, 1], [2, 2], [3, 1], [3, 2], [3, 3]], 3, [1, 1, 1]),
            ([[3, 9], [3, 8], [3, 7], [3, 9]], 6, [0, 0, 1, 0, 0, 0]),
            ([[0, 100000], [1000000000, 1], [0, 1]], 2, [1, 1]),
            ([[3, 5], [2, 1], [3, 5], [2, 5], [0, 3], [1, 4]], 5, [3, 1, 0, 0, 0]),
            ([[2, 5], [3, 1], [1, 5], [3, 4], [3, 1], [2, 5], [3, 3], [0, 2]], 5, [3, 0, 1, 0, 0]),
            (
                [[2, 3], [0, 1], [1, 2], [3, 5], [1, 3], [1, 4], [3, 2], [3, 4], [3, 5], [2, 4]],
                5,
                [1, 1, 2, 0, 0],
            ),
            (
                [
                    [0, 5],
                    [2, 4],
                    [2, 5],
                    [2, 2],
                    [1, 5],
                    [2, 3],
                    [0, 2],
                    [1, 5],
                    [0, 1],
                    [2, 3],
                    [3, 4],
                    [3, 3],
                ],
                5,
                [1, 1, 1, 1, 0],
            ),
        ],
    )
    def test_finding_users_active_minutes(self, logs: list[list[int]], k: int, expected: list[int]):
        result = run_finding_users_active_minutes(Solution, logs, k)
        assert_finding_users_active_minutes(result, expected)

    @pytest.mark.parametrize(
        "logs, k, expected",
        [
            pytest.param(
                *([[i, 1] for i in range(10000)], 100000, [10000] + [0] * 99999),
                id="distinct-users",
            ),
            pytest.param(
                *([[7, i] for i in range(1, 10001)], 10000, [0] * 9999 + [1]), id="one-user"
            ),
            pytest.param(
                *([[10**9, 10**5]] * 10000, 100000, [1] + [0] * 99999), id="all-duplicates"
            ),
        ],
    )
    def test_finding_users_active_minutes_near_limits(
        self, logs: list[list[int]], k: int, expected: list[int]
    ):
        result = run_finding_users_active_minutes(Solution, logs, k)
        assert_finding_users_active_minutes(result, expected)
