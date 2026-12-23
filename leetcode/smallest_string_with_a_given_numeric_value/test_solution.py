import pytest

from leetcode_py import logged_test

from .helpers import assert_get_smallest_string, run_get_smallest_string
from .solution import Solution


class TestSmallestStringWithAGivenNumericValue:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, k, expected",
        [
            (3, 27, "aay"),
            (5, 73, "aaszz"),
            (1, 1, "a"),
            (1, 26, "z"),
            (2, 2, "aa"),
            (2, 27, "az"),
            (2, 28, "bz"),
            (2, 52, "zz"),
            (3, 28, "aaz"),
            (3, 29, "abz"),
            (4, 4, "aaaa"),
            (4, 104, "zzzz"),
            (5, 30, "aaaaz"),
            (6, 100, "aatzzz"),
        ],
    )
    def test_get_smallest_string(self, n: int, k: int, expected: str):
        result = run_get_smallest_string(Solution, n, k)
        assert_get_smallest_string(result, expected)

    @pytest.mark.parametrize(
        "n, k, expected",
        [
            pytest.param(100000, 100000, "a" * 100000, id="all-a"),
            pytest.param(100000, 2600000, "z" * 100000, id="all-z"),
            pytest.param(100000, 100001, "a" * 99999 + "b", id="one-b"),
            pytest.param(100000, 2599999, "y" + "z" * 99999, id="one-y"),
            pytest.param(100000, 1350000, "a" * 50000 + "z" * 50000, id="half-half"),
        ],
    )
    def test_get_smallest_string_near_limits(self, n: int, k: int, expected: str):
        result = run_get_smallest_string(Solution, n, k)
        assert_get_smallest_string(result, expected)
