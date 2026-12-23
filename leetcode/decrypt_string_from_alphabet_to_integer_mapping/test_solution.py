import pytest

from leetcode_py import logged_test

from .helpers import assert_freq_alphabets, run_freq_alphabets
from .solution import Solution


class TestDecryptStringFromAlphabetToIntegerMapping:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("10#11#12", "jkab"),
            ("1326#", "acz"),
            ("1", "a"),
            ("9", "i"),
            ("10#", "j"),
            ("26#", "z"),
            ("123456789", "abcdefghi"),
            ("12", "ab"),
            ("12#", "l"),
            ("110#", "aj"),
            ("2110#", "baj"),
            ("10#10#10#", "jjj"),
            ("20#5", "te"),
            (
                "12345678910#11#12#13#14#15#16#17#18#19#20#21#22#23#24#25#26#",
                "abcdefghijklmnopqrstuvwxyz",
            ),
            ("12#5520#315#45", "leetcode"),
            ("16#16#24#11#8", "ppxkh"),
            ("17#118#25#18#16#623#12#22#18#24#", "qaryrpfwlvrx"),
            (
                "14#25#15#16#11#610#22#16#823#19#19#12#26#2918#12#21226#26#24#",
                "nyopkfjvphwsslzbirlbabzzx",
            ),
        ],
    )
    def test_freq_alphabets(self, s: str, expected: str):
        result = run_freq_alphabets(Solution, s)
        assert_freq_alphabets(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("1" * 1000, "a" * 1000, id="all-a"),
            pytest.param("26#" * 333 + "1", "z" * 333 + "a", id="many-z"),
        ],
    )
    def test_freq_alphabets_near_limits(self, s: str, expected: str):
        result = run_freq_alphabets(Solution, s)
        assert_freq_alphabets(result, expected)
