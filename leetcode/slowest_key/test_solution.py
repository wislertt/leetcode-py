import pytest

from leetcode_py import logged_test

from .helpers import assert_slowest_key, run_slowest_key
from .solution import Solution


class TestSlowestKey:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "release_times, keys_pressed, expected",
        [
            ([9, 29, 49, 50], "cbcd", "c"),
            ([12, 23, 36, 46, 62], "spuda", "a"),
            ([1, 2], "ab", "b"),
            ([1, 2], "ba", "b"),
            ([5, 6], "az", "a"),
            ([1, 10], "za", "a"),
            ([10, 20, 30, 40], "abzc", "z"),
            ([100, 101, 102, 103], "abcd", "a"),
            ([1, 2, 3, 1000000000], "zzzq", "q"),
            ([999999999, 1000000000], "mn", "m"),
            ([3, 6, 9, 14, 19], "aaaaa", "a"),
            ([2, 4, 9, 11, 16], "xyxzy", "y"),
            ([2, 4, 11, 29, 39, 41, 46], "dhkpxdb", "p"),
            ([9, 21, 24, 28, 54], "uwrnx", "x"),
            ([15, 30, 36], "nqm", "q"),
            ([10, 14, 23, 26], "mqzg", "m"),
        ],
    )
    def test_slowest_key(self, release_times: list[int], keys_pressed: str, expected: str):
        result = run_slowest_key(Solution, release_times, keys_pressed)
        assert_slowest_key(result, expected)

    @pytest.mark.parametrize(
        "release_times, keys_pressed, expected",
        [
            pytest.param(list(range(1, 1001)), "a" * 999 + "b", "b", id="all-ties"),
            pytest.param([*range(1, 1000), 10**9], "a" * 999 + "z", "z", id="last-longest"),
            pytest.param(
                [10**9 - 999 + i for i in range(1000)], "q" + "z" * 999, "q", id="first-longest"
            ),
        ],
    )
    def test_slowest_key_near_limits(
        self, release_times: list[int], keys_pressed: str, expected: str
    ):
        result = run_slowest_key(Solution, release_times, keys_pressed)
        assert_slowest_key(result, expected)
