import pytest

from leetcode_py import logged_test

from .helpers import assert_wonderful_substrings, run_wonderful_substrings
from .solution import Solution


class TestNumberOfWonderfulSubstrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "word, expected",
        [
            ("aba", 4),
            ("aabb", 9),
            ("he", 2),
            ("a", 1),
            ("j", 1),
            ("ab", 2),
            ("aa", 3),
            ("abab", 7),
            ("ccjjc", 13),
            ("abcdefghij", 10),
            ("jihgfedcbaabcdefghij", 48),
            ("aaaaaaaaaa", 55),
            ("abcabcabc", 21),
            ("aabbccddee", 45),
            ("iafagej", 8),
            ("cbaabbbacbacaac", 67),
            ("dhaehajchiegbgabdahegdijbfjbba", 39),
            ("ccbbbccccacccbcabcccbbbbbbaabbbcbabccacbbbcbbcacabbbaacacbac", 998),
        ],
    )
    def test_wonderful_substrings(self, word: str, expected: int):
        result = run_wonderful_substrings(Solution, word)
        assert_wonderful_substrings(result, expected)

    @pytest.mark.parametrize(
        "word, expected",
        [
            pytest.param("a" * 100000, 5000050000, id="all-a"),
            pytest.param("ab" * 50000, 3750025000, id="alternating-ab"),
            pytest.param("abcdefghij" * 10000, 749965000, id="cycle-a-to-j"),
            pytest.param("a" * 50000 + "j" * 50000, 4375050000, id="half-a-half-j"),
        ],
    )
    def test_wonderful_substrings_near_limits(self, word: str, expected: int):
        result = run_wonderful_substrings(Solution, word)
        assert_wonderful_substrings(result, expected)
