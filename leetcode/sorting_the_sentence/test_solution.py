import pytest

from leetcode_py import logged_test

from .helpers import assert_sort_sentence, run_sort_sentence
from .solution import Solution


class TestSortingTheSentence:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("is2 sentence4 This1 a3", "This is a sentence"),
            ("Myself2 Me1 I4 and3", "Me Myself and I"),
            ("a1", "a"),
            ("Z1", "Z"),
            ("b2 a1", "a b"),
            ("a1 b2 c3", "a b c"),
            ("c3 b2 a1", "a b c"),
            ("dog2 dog1 dog3", "dog dog dog"),
            ("World2 Hello1", "Hello World"),
            ("i9 h8 g7 f6 e5 d4 c3 b2 a1", "a b c d e f g h i"),
            ("fox4 The1 brown3 quick2", "The quick brown fox"),
            ("AbC2 aBc1", "aBc AbC"),
            ("TWOO5 rmBkL3 R2 C7 AjODc4 n6 ynDhk1", "ynDhk R rmBkL AjODc TWOO n C"),
            ("yj4 k3 XH2 urzti1 SywA5 Ck6", "urzti XH k yj SywA Ck"),
            ("zxrG2 s1 ma6 O5 l3 o4", "s zxrG l o O ma"),
            ("q2 xvw8 uHix3 GttVU1 hdEqC6 P7 kniyx4 ig5", "GttVU q uHix kniyx ig hdEqC P xvw"),
            ("aTuR1 fji6 j2 wV4 Ra3 BhfUN5", "aTuR j Ra wV BhfUN fji"),
        ],
    )
    def test_sort_sentence(self, s: str, expected: str):
        result = run_sort_sentence(Solution, s)
        assert_sort_sentence(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param(
                "z" * 175 + "9 a1 b2 c3 d4 e5 f6 g7 h8",
                "a b c d e f g h " + "z" * 175,
                id="long-last-word",
            ),
            pytest.param(
                " ".join("q" * 20 + str(i) for i in range(9, 0, -1)),
                " ".join(["q" * 20] * 9),
                id="nine-long-words",
            ),
        ],
    )
    def test_sort_sentence_near_limits(self, s: str, expected: str):
        result = run_sort_sentence(Solution, s)
        assert_sort_sentence(result, expected)
