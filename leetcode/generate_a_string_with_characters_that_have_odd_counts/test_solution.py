import pytest

from leetcode_py import logged_test

from .helpers import assert_generate_the_string, run_generate_the_string
from .solution import Solution


class TestGenerateAStringWithCharactersThatHaveOddCounts:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (4, "pppz"),
            (2, "xy"),
            (7, "holasss"),
            (1, "a"),
            (3, "aaa"),
            (5, "aaaaa"),
            (6, "aaaaab"),
            (8, "aaaaaaab"),
            (9, "aaaaaaaaa"),
            (10, "aaaaaaaaab"),
            (15, "aaaaaaaaaaaaaaa"),
            (26, "aaaaaaaaaaaaaaaaaaaaaaaaab"),
            (27, "aaaaaaaaaaaaaaaaaaaaaaaaaaa"),
        ],
    )
    def test_generate_the_string(self, n: int, expected: str):
        result = run_generate_the_string(Solution, n)
        assert_generate_the_string(result, expected)

    @pytest.mark.parametrize(
        "n, expected",
        [pytest.param(499, "a" * 499, id="n-499"), pytest.param(500, "a" * 499 + "b", id="n-500")],
    )
    def test_generate_the_string_near_limits(self, n: int, expected: str):
        result = run_generate_the_string(Solution, n)
        assert_generate_the_string(result, expected)
