import pytest

from leetcode_py import logged_test

from .helpers import assert_max_consecutive_answers, run_max_consecutive_answers
from .solution import Solution


class TestMaximizeTheConfusionOfAnExam:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "answer_key, k, expected",
        [
            ("TTFF", 2, 4),
            ("TFFT", 1, 3),
            ("TTFTTFTT", 1, 5),
            ("T", 1, 1),
            ("F", 1, 1),
            ("TF", 1, 2),
            ("TTTTT", 2, 5),
            ("FFFFTTTT", 1, 5),
            ("TFTFTFTF", 1, 3),
            ("TFTFTFTF", 3, 7),
            ("TFTFTFTF", 8, 8),
            ("TTTFFFFFTT", 2, 7),
            ("FFTFFTFFTTTT", 2, 8),
            ("FTFTFFTFFFTF", 2, 8),
            ("FTTFTTFTFFFTTFFFFTFF", 3, 12),
            ("FFTFTTTTTFFFTFTTFFTTFFTFFFFFTTFTTTT", 4, 13),
            ("TTFTFTTTFTFFFFFTTFFFTFTFTTFTTFFTFTTTTTTTTTFTTTTTTTTFTTFTTTTT", 5, 30),
        ],
    )
    def test_max_consecutive_answers(self, answer_key: str, k: int, expected: int):
        result = run_max_consecutive_answers(Solution, answer_key, k)
        assert_max_consecutive_answers(result, expected)

    @pytest.mark.parametrize(
        "answer_key, k, expected",
        [
            pytest.param("T" * 50000, 1, 50000, id="all-true"),
            pytest.param("TF" * 25000, 1, 3, id="alternating-small-k"),
            pytest.param("TF" * 25000, 25000, 50000, id="alternating-large-k"),
            pytest.param("T" * 25000 + "F" * 25000, 100, 25100, id="two-blocks"),
        ],
    )
    def test_max_consecutive_answers_near_limits(self, answer_key: str, k: int, expected: int):
        result = run_max_consecutive_answers(Solution, answer_key, k)
        assert_max_consecutive_answers(result, expected)
