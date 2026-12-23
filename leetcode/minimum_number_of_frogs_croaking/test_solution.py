import pytest

from leetcode_py import logged_test

from .helpers import assert_min_number_of_frogs, run_min_number_of_frogs
from .solution import Solution


class TestMinimumNumberOfFrogsCroaking:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "croak_of_frogs, expected",
        [
            ("croakcroak", 1),
            ("crcoakroak", 2),
            ("croakcrook", -1),
            ("c", -1),
            ("k", -1),
            ("croak", 1),
            ("croa", -1),
            ("kaorc", -1),
            ("croakk", -1),
            ("ccrrooaakk", 2),
            ("cccccrrrrrooooaoaaakkkkk", -1),
            ("crocakcroraoakk", 2),
            ("croakcroakcroak", 1),
            ("crocroakak", 2),
            ("ccroakroak", 2),
            ("aoocrrackk", -1),
        ],
    )
    def test_min_number_of_frogs(self, croak_of_frogs: str, expected: int):
        result = run_min_number_of_frogs(Solution, croak_of_frogs)
        assert_min_number_of_frogs(result, expected)

    @pytest.mark.parametrize(
        "croak_of_frogs, expected",
        [
            ("croak" * 20000, 1),
            ("c" * 20000 + "r" * 20000 + "o" * 20000 + "a" * 20000 + "k" * 20000, 20000),
            ("c" * 100000, -1),
        ],
    )
    def test_min_number_of_frogs_near_limits(self, croak_of_frogs: str, expected: int):
        result = run_min_number_of_frogs(Solution, croak_of_frogs)
        assert_min_number_of_frogs(result, expected)
