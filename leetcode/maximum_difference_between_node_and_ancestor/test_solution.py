import pytest

from leetcode_py import logged_test

from .helpers import assert_max_ancestor_diff, run_max_ancestor_diff
from .solution import Solution


class TestMaximumDifferenceBetweenNodeAndAncestor:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, expected",
        [
            ([8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13], 7),
            ([1, None, 2, None, 0, 3], 3),
            ([1, 2], 1),
            ([2, None, 1], 1),
            ([5, 5], 0),
            ([0, 100000], 100000),
            ([100000, None, 0], 100000),
            ([7, 7, 7, 7, 7, 7, 7], 0),
            ([50, 0, 100], 50),
            ([5, 1, 9, 0, 2, 8, 10], 5),
            ([50, 40, 60, 0, None, None, 100, 90], 90),
            ([1, 2, None, 3, None, 4, None, 5], 4),
            ([5, None, 4, None, 3, None, 2, None, 1], 4),
            ([10, 20, None, 0, None, 30, None, 5], 30),
            ([0, 3, 8, None, None, None, 7, None, 17, 8], 17),
            ([46, 42, 0, 24, 9, 25, 38, None, None, 31, None, None, None, None, 17], 46),
            (
                [
                    190,
                    674,
                    365,
                    160,
                    586,
                    24,
                    403,
                    None,
                    613,
                    584,
                    None,
                    952,
                    None,
                    733,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    233,
                ],
                928,
            ),
            (
                [
                    97055,
                    33685,
                    92674,
                    43660,
                    64334,
                    34860,
                    48100,
                    None,
                    53626,
                    37650,
                    4116,
                    None,
                    64366,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    23510,
                    74844,
                    37828,
                    69816,
                ],
                92939,
            ),
        ],
    )
    def test_max_ancestor_diff(self, root_list: list[int | None], expected: int):
        result = run_max_ancestor_diff(Solution, root_list)
        assert_max_ancestor_diff(result, expected)
