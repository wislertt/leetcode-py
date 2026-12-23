import pytest

from leetcode_py import logged_test

from .helpers import assert_largest_merge, run_largest_merge
from .solution import Solution


class TestLargestMergeOfTwoStrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "word1, word2, expected",
        [
            ("cabaa", "bcaaa", "cbcabaaaaa"),
            ("abcabc", "abdcaba", "abdcabcabcaba"),
            ("a", "a", "aa"),
            ("a", "b", "ba"),
            ("z", "a", "za"),
            ("aaaa", "aaa", "aaaaaaa"),
            ("ab", "aba", "ababa"),
            ("aba", "ab", "ababa"),
            ("abcde", "vwxyz", "vwxyzabcde"),
            ("zzzz", "aaaa", "zzzzaaaa"),
            ("bbab", "bbba", "bbbbbaba"),
            (
                "guguuuuuuuuuuuuuguguuuuguug",
                "gggggggguuuuuuuggguguugggu",
                "guguuuuuuuuuuuuuguguuuuguugggggggguuuuuuuggguguugggug",
            ),
            ("aabaa", "bbbacbb", "bbbacbbaabaa"),
            ("bbcccabbac", "bbaccbbbba", "bbcccbbaccbbbbabbaca"),
            ("ccabaabcacbbcacaccab", "baacbabbbbccbaa", "ccbabaacbabbbbccbaabcacbbcacaccabaa"),
            (
                "accbaccbbbabababccbabaacccaaac",
                "aaccbacaaabbabaacaaacbcbcaaccb",
                "accbaccbbbabababccbabaacccaaccbacaaacaaabbabaacaaacbcbcaaccb",
            ),
        ],
    )
    def test_largest_merge(self, word1: str, word2: str, expected: str):
        result = run_largest_merge(Solution, word1, word2)
        assert_largest_merge(result, expected)

    @pytest.mark.parametrize(
        "word1, word2, expected",
        [
            pytest.param("a" * 3000, "a" * 3000, "a" * 6000, id="all-a"),
            pytest.param("z" * 3000, "a" * 3000, "z" * 3000 + "a" * 3000, id="z-then-a"),
            pytest.param("ab" * 1500, "b" * 3000, "b" * 3000 + "ab" * 1500, id="b-first"),
        ],
    )
    def test_largest_merge_near_limits(self, word1: str, word2: str, expected: str):
        result = run_largest_merge(Solution, word1, word2)
        assert_largest_merge(result, expected)
