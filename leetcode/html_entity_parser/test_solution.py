import pytest

from leetcode_py import logged_test

from .helpers import assert_entity_parser, run_entity_parser
from .solution import Solution


class TestHTMLEntityParser:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "text, expected",
        [
            (
                "&amp; is an HTML entity but &ambassador; is not.",
                "& is an HTML entity but &ambassador; is not.",
            ),
            ("and I quote: &quot;...&quot;", 'and I quote: "..."'),
            ("Stay home! Practice on Leetcode :)", "Stay home! Practice on Leetcode :)"),
            ("x &gt; y &amp;&amp; x &lt; y is always false", "x > y && x < y is always false"),
            ("leetcode.com&frasl;problemset&frasl;all", "leetcode.com/problemset/all"),
            ("&apos;hello&apos;", "'hello'"),
            ("&amp;gt;", "&gt;"),
            ("&amp;amp;amp;", "&amp;amp;"),
            ("&&gt;", "&>"),
            ("&quot&quot;", '&quot"'),
            ("a", "a"),
            ("&", "&"),
            ("&;", "&;"),
            ("&AMP; &Lt;", "&AMP; &Lt;"),
            ("&amp &lt &gt", "&amp &lt &gt"),
            ("&quot;&apos;&amp;&gt;&lt;&frasl;", "\"'&></"),
        ],
    )
    def test_entity_parser(self, text: str, expected: str):
        result = run_entity_parser(Solution, text)
        assert_entity_parser(result, expected)

    @pytest.mark.parametrize(
        "text, expected",
        [
            pytest.param("a" * 100000, "a" * 100000, id="all-letters"),
            pytest.param("&" * 100000, "&" * 100000, id="all-ampersands"),
            pytest.param("&gt;" * 25000, ">" * 25000, id="all-entities"),
            pytest.param("&amp;" * 20000, "&" * 20000, id="all-amp"),
        ],
    )
    def test_entity_parser_near_limits(self, text: str, expected: str):
        result = run_entity_parser(Solution, text)
        assert_entity_parser(result, expected)
