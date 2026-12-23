import pytest

from leetcode_py import logged_test

from .helpers import assert_sub_str_hash, run_sub_str_hash
from .solution import Solution


class TestFindSubstringWithGivenHashValue:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, power, modulo, k, hash_value, expected",
        [
            ("leetcode", 7, 20, 2, 0, "ee"),
            ("fbxzaad", 31, 100, 3, 32, "fbx"),
            ("a", 1, 1, 1, 0, "a"),
            ("z", 1000000000, 1000000000, 1, 26, "z"),
            ("abc", 1, 1000000000, 3, 6, "abc"),
            ("abab", 31, 999999937, 2, 63, "ab"),
            ("abcde", 31, 999999937, 2, 159, "de"),
            ("xyzxyz", 1000000000, 999999937, 3, 100763, "zxy"),
            ("abcd", 10, 10, 2, 3, "cd"),
            ("xbxzyabzaxxzbz", 45, 48, 10, 1, "yabzaxxzbz"),
            ("ycyaczaa", 46, 48, 2, 1, "cy"),
            ("ayaacxcz", 10, 16, 8, 7, "ayaacxcz"),
            ("yxxbzxbzyz", 44, 9, 10, 0, "yxxbzxbzyz"),
            ("baccxyy", 45, 5, 2, 3, "cc"),
            ("yczxxcyczy", 11, 43, 9, 12, "yczxxcycz"),
            ("xaybayxczaz", 31, 24, 7, 4, "bayxcza"),
            ("byyzbazxaybcx", 35, 7, 1, 1, "a"),
            ("yzabcxbcbzzaab", 6, 33, 7, 13, "yzabcxb"),
        ],
    )
    def test_sub_str_hash(
        self, s: str, power: int, modulo: int, k: int, hash_value: int, expected: str
    ):
        result = run_sub_str_hash(Solution, s, power, modulo, k, hash_value)
        assert_sub_str_hash(result, expected)

    @pytest.mark.parametrize(
        "s, power, modulo, k, hash_value, expected",
        [
            pytest.param(
                "a" * 19999 + "b", 1, 1000000000, 100, 101, "a" * 99 + "b", id="answer-at-end"
            ),
            pytest.param("z" * 20000, 1000000000, 1, 20000, 0, "z" * 20000, id="whole-string"),
            pytest.param("b" + "a" * 19999, 999999999, 1000000000, 1, 2, "b", id="answer-at-start"),
        ],
    )
    def test_sub_str_hash_near_limits(
        self, s: str, power: int, modulo: int, k: int, hash_value: int, expected: str
    ):
        result = run_sub_str_hash(Solution, s, power, modulo, k, hash_value)
        assert_sub_str_hash(result, expected)
