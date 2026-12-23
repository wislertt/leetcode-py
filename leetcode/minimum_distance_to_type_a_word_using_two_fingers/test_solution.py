import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_distance, run_minimum_distance
from .solution import Solution


class TestMinimumDistanceToTypeAWordUsingTwoFingers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "word, expected",
        [
            ("CAKE", 3),
            ("HAPPY", 6),
            ("AB", 0),
            ("AA", 0),
            ("AZ", 0),
            ("ZAZAZA", 0),
            ("ABCDEF", 4),
            ("NEW", 3),
            ("YEAR", 7),
            ("LEETCODE", 8),
            ("KEYBOARD", 15),
            ("MOUSE", 5),
            ("FYFYFY", 0),
            ("AFYZAFYZ", 15),
            ("DOUSA", 6),
            ("FABJNBUFE", 14),
            ("BTKPKKGKJRBJXAEFA", 29),
            ("QLUMTWCTZEFKHRWJBOFXKNMTDAUTZBULLGMSZBMM", 76),
        ],
    )
    def test_minimum_distance(self, word: str, expected: int):
        result = run_minimum_distance(Solution, word)
        assert_minimum_distance(result, expected)

    @pytest.mark.parametrize(
        "word, expected",
        [
            pytest.param("A" * 300, 0, id="all-a"),
            pytest.param("AZ" * 150, 0, id="alternating-az"),
            pytest.param("AFY" * 100, 796, id="three-corners"),
            pytest.param(
                "ABCDEFGHIJKLMNOPQRSTUVWXYZ" * 11 + "ABCDEFGHIJKLMN", 544, id="alphabet-cycle"
            ),
        ],
    )
    def test_minimum_distance_near_limits(self, word: str, expected: int):
        result = run_minimum_distance(Solution, word)
        assert_minimum_distance(result, expected)
