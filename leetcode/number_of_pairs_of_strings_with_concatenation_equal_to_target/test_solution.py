import pytest

from leetcode_py import logged_test

from .helpers import assert_num_of_pairs, run_num_of_pairs
from .solution import Solution


class TestNumberOfPairsOfStringsWithConcatenationEqualToTarget:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, target, expected",
        [
            (["777", "7", "77", "77"], "7777", 4),
            (["123", "4", "12", "34"], "1234", 2),
            (["1", "1", "1"], "11", 6),
            (["1", "2"], "12", 1),
            (["1", "2"], "21", 1),
            (["1", "2"], "34", 0),
            (["12", "3"], "12", 0),
            (["1212", "5"], "1212", 0),
            (["10", "1", "100", "1"], "1001", 2),
            (["12", "12"], "1212", 2),
            (["1", "11", "111"], "1111", 2),
            (["5", "55", "5", "55"], "555", 8),
            (["9", "8", "7", "98", "87"], "987", 2),
            (["21", "22", "22", "1", "22", "2", "1"], "221", 7),
            (["2", "12", "1", "11", "22"], "122", 2),
            (["12", "21", "1", "12"], "1212", 2),
            (["11", "22", "12", "12"], "2212", 2),
        ],
    )
    def test_num_of_pairs(self, nums: list[str], target: str, expected: int):
        result = run_num_of_pairs(Solution, nums, target)
        assert_num_of_pairs(result, expected)

    @pytest.mark.parametrize(
        "nums, target, expected",
        [
            (["1"] * 100, "11", 9900),
            (["1" * 50] * 100, "1" * 100, 9900),
            (["1" * 100] * 100, "1" * 100, 0),
            (["1"] * 50 + ["2"] * 50, "12", 2500),
            (["1" * 99, "1"] * 50, "1" * 100, 5000),
        ],
    )
    def test_num_of_pairs_near_limits(self, nums: list[str], target: str, expected: int):
        result = run_num_of_pairs(Solution, nums, target)
        assert_num_of_pairs(result, expected)
