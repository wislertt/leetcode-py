import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_cost, run_minimum_cost
from .solution import Solution


class TestMinimumCostToSeparateSentenceIntoRows:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "sentence, k, expected",
        [
            ("i love leetcode", 12, 36),
            ("apples and bananas taste great", 7, 21),
            ("a", 5, 0),
            ("a", 1, 0),
            ("a b", 1, 0),
            ("a b c d", 2, 3),
            ("a b c", 5, 0),
            ("aaa bb cc ddddd", 6, 10),
            ("abc abc abc abc", 7, 0),
            ("hello world", 10, 25),
            ("hello world", 11, 0),
            ("a bb ccc dddd eeeee", 5, 6),
            ("eeeee dddd ccc bb a", 5, 5),
            ("the quick brown fox jumps over the lazy dog", 11, 18),
            ("to be or not to be that is the question", 13, 1),
            ("aaaaaaaaaa b c d e f g h i j", 10, 1),
        ],
    )
    def test_minimum_cost(self, sentence: str, k: int, expected: int):
        result = run_minimum_cost(Solution, sentence, k)
        assert_minimum_cost(result, expected)

    @pytest.mark.parametrize(
        "sentence, k, expected",
        [
            pytest.param(" ".join(["a"] * 2500), 1, 0, id="all-a-k-1"),
            pytest.param(" ".join(["a"] * 2500), 2, 2499, id="all-a-k-2"),
            pytest.param(" ".join(["a"] * 2500), 100, 49, id="all-a-k-100"),
            pytest.param(" ".join(["a"] * 2500), 4998, 1, id="all-a-k-4998"),
            pytest.param(" ".join(["a"] * 2500), 5000, 0, id="all-a-fits"),
            pytest.param(" ".join(["abcdefg"] * 625), 1000, 4, id="625-words-k-1000"),
            pytest.param("z" * 5000, 5000, 0, id="single-long-word"),
            pytest.param("z" * 2499 + " " + "y" * 2500, 2500, 1, id="two-long-words"),
        ],
    )
    def test_minimum_cost_near_limits(self, sentence: str, k: int, expected: int):
        result = run_minimum_cost(Solution, sentence, k)
        assert_minimum_cost(result, expected)
