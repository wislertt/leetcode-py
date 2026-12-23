import pytest

from leetcode_py import logged_test

from .helpers import assert_chalk_replacer, run_chalk_replacer
from .solution import Solution


class TestFindTheStudentThatWillReplaceTheChalk:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "chalk, k, expected",
        [
            ([5, 1, 5], 22, 0),
            ([3, 4, 1, 2], 25, 1),
            ([1], 1, 0),
            ([5], 3, 0),
            ([2, 3], 1, 0),
            ([2, 3], 2, 1),
            ([2, 3], 4, 1),
            ([2, 3], 5, 0),
            ([1, 2, 3, 4, 5], 14, 4),
            ([1, 2, 3, 4, 5], 15, 0),
            ([7, 7, 7], 20, 2),
            ([5, 4, 3, 2, 1], 100, 2),
            ([2, 13, 5, 8, 6, 10, 1], 231, 1),
            ([3, 2, 8, 16, 17, 19, 3, 10], 55, 5),
            ([14, 19, 9, 11, 3, 5], 23, 1),
            ([3, 14, 16, 12, 11, 9, 7, 4], 83, 1),
        ],
    )
    def test_chalk_replacer(self, chalk: list[int], k: int, expected: int):
        result = run_chalk_replacer(Solution, chalk, k)
        assert_chalk_replacer(result, expected)

    @pytest.mark.parametrize(
        "chalk, k, expected",
        [
            ([100000] * 100000, 10**9, 10000),
            ([1] * 100000, 10**9, 0),
            ([1] * 99999 + [100000], 99999, 99999),
        ],
    )
    def test_chalk_replacer_near_limits(self, chalk: list[int], k: int, expected: int):
        result = run_chalk_replacer(Solution, chalk, k)
        assert_chalk_replacer(result, expected)
