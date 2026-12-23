import pytest

from leetcode_py import logged_test

from .helpers import assert_rank_teams, run_rank_teams
from .solution import Solution


class TestRankTeamsByVotes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "votes, expected",
        [
            (["ABC", "ACB", "ABC", "ACB", "ACB"], "ACB"),
            (["WXYZ", "XYZW"], "XWYZ"),
            (["ZMNAGUEDSJYLBOPHRQICWFXTVK"], "ZMNAGUEDSJYLBOPHRQICWFXTVK"),
            (["A"], "A"),
            (["B", "B", "B"], "B"),
            (["AB", "BA"], "AB"),
            (["BA", "BA", "AB"], "BA"),
            (["BCA", "CAB", "ABC"], "ABC"),
            (["ABC", "ABC", "ABC"], "ABC"),
            (["CBA", "CBA"], "CBA"),
            (["ABCD", "ACBD", "DBCA"], "ADBC"),
            (["M", "M"], "M"),
            (["QVHNI", "NHVQI"], "NQHVI"),
            (["EAUK", "KAEU", "UEKA", "AEKU", "AUEK", "AUKE"], "AEUK"),
            (["DJMA", "MADJ", "MDAJ"], "MDAJ"),
            (["RJTYG", "TJRYG", "GTRYJ", "YRGTJ", "GYTRJ"], "GRTYJ"),
            (["UANMX", "UMANX", "NXUAM", "MNAXU", "AXMNU", "XNAMU"], "UNXAM"),
        ],
    )
    def test_rank_teams(self, votes: list[str], expected: str):
        result = run_rank_teams(Solution, votes)
        assert_rank_teams(result, expected)

    @pytest.mark.parametrize(
        "votes, expected",
        [
            pytest.param(
                ["ABCDEFGHIJKLMNOPQRSTUVWXYZ"] * 1000, "ABCDEFGHIJKLMNOPQRSTUVWXYZ", id="all-same"
            ),
            pytest.param(
                ["ZYXWVUTSRQPONMLKJIHGFEDCBA"] * 1000,
                "ZYXWVUTSRQPONMLKJIHGFEDCBA",
                id="all-reversed",
            ),
            pytest.param(
                ["ABCDEFGHIJKLMNOPQRSTUVWXYZ"] * 500 + ["ZYXWVUTSRQPONMLKJIHGFEDCBA"] * 500,
                "AZBYCXDWEVFUGTHSIRJQKPLOMN",
                id="split-tie",
            ),
        ],
    )
    def test_rank_teams_near_limits(self, votes: list[str], expected: str):
        result = run_rank_teams(Solution, votes)
        assert_rank_teams(result, expected)
