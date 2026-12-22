import json
from unittest.mock import Mock, patch

import pytest
import requests

from leetcode_py.tools.scraper import LeetCodeScraper, PremiumProblemError


class TestLeetCodeScraper:
    def setup_method(self):
        """Set up test fixtures."""
        self.scraper = LeetCodeScraper()

    def test_init(self):
        """Test scraper initialization."""
        assert self.scraper.base_url == "https://leetcode.com/graphql"
        assert "Content-Type" in self.scraper.headers

    def test_get_python_code(self):
        """Test Python code extraction."""
        problem_info = {
            "codeSnippets": [
                {"langSlug": "java", "code": "class Solution {}"},
                {"langSlug": "python3", "code": "class Solution:\n    def test(self):"},
                {"langSlug": "cpp", "code": "class Solution {};"},
            ]
        }

        result = self.scraper.get_python_code(problem_info)
        assert result == "class Solution:\n    def test(self):"

    def test_get_python_code_not_found(self):
        """Test Python code extraction when not available."""
        problem_info = {"codeSnippets": [{"langSlug": "java", "code": "class Solution {}"}]}

        result = self.scraper.get_python_code(problem_info)
        assert result is None

    @pytest.mark.usefixtures("saved_leetcode")
    def test_get_problem_by_slug_success(self):
        """Test successful problem retrieval by slug."""
        result = self.scraper.get_problem_by_slug("two-sum")

        assert result is not None
        assert result["title"] == "Two Sum"
        assert result["difficulty"] == "Easy"
        assert result["questionFrontendId"] == "1"

    @pytest.mark.usefixtures("saved_leetcode")
    def test_get_problem_by_slug_failure(self):
        """Test failed problem retrieval by slug."""
        result = self.scraper.get_problem_by_slug("nonexistent-problem")
        assert result is None

    @pytest.mark.usefixtures("saved_leetcode")
    def test_get_problem_by_number_success(self):
        """Test successful problem retrieval by number."""
        result = self.scraper.get_problem_by_number(4)

        assert result is not None
        assert result["title"] == "Median of Two Sorted Arrays"
        assert result["questionFrontendId"] == "4"

    @pytest.mark.usefixtures("saved_leetcode")
    def test_format_problem_info(self):
        """Test problem info formatting with a saved response."""
        problem_info = self.scraper.get_problem_by_slug("two-sum")
        assert problem_info is not None

        # Format it
        result = self.scraper.format_problem_info(problem_info)

        assert result["number"] == "1"
        assert result["title"] == "Two Sum"
        assert result["difficulty"] == "Easy"
        assert "Array" in result["topics"]
        assert "Hash Table" in result["topics"]
        assert result["python_code"] is not None
        assert "class Solution:" in result["python_code"]
        assert len(result["examples"]) > 0
        assert len(result["constraints"]) > 0


def fake_response(payload, status=200):
    response = requests.Response()
    response.status_code = status
    response.url = "https://leetcode.com/graphql"
    response._content = payload.encode()
    return response


def search_hits(*hits):
    rows = ", ".join(
        f'{{"questionFrontendId": "{number}", "titleSlug": "{slug}"}}' for number, slug in hits
    )
    return fake_response(f'{{"data": {{"questionList": {{"data": [{rows}]}}}}}}')


QUESTION = {
    "questionFrontendId": "1",
    "title": "Two Sum",
    "titleSlug": "two-sum",
    "content": "<p>Add two numbers.</p>",
    "isPaidOnly": False,
    "difficulty": "Easy",
    "topicTags": [{"name": "Array"}],
    "codeSnippets": [{"langSlug": "python3", "code": "class Solution:"}],
    "exampleTestcases": "[2,7]\n9",
}


def question_response(question):
    return fake_response(json.dumps({"data": {"question": question}}))


class TestLookupWithoutNetwork:
    def setup_method(self):
        self.scraper = LeetCodeScraper()

    def test_number_ignores_hits_that_only_mention_it(self):
        with patch("requests.post", return_value=search_hits((651, "4-keys-keyboard"))):
            assert self.scraper.get_problem_by_number(4) is None

    def test_number_without_hits_is_none(self):
        with patch("requests.post", return_value=search_hits()):
            assert self.scraper.get_problem_by_number(999999) is None

    @pytest.mark.parametrize(
        "response",
        [
            fake_response("<html>Just a moment...</html>", status=403),
            fake_response("<html>Just a moment...</html>"),
            fake_response("[]"),
            fake_response('{"data": null}'),
            fake_response('{"data": {"questionList": null, "question": null}, "errors": [{}]}'),
            fake_response('{"data": {"other": 1}}'),
            fake_response('{"data": [1]}'),
        ],
        ids=[
            "403",
            "not-json",
            "not-an-object",
            "no-data",
            "graphql-errors",
            "missing-field",
            "data-not-an-object",
        ],
    )
    def test_failed_lookup_raises(self, response):
        with patch("requests.post", return_value=response):
            with pytest.raises(requests.RequestException):
                self.scraper.get_problem_by_number(4)
            with pytest.raises(requests.RequestException):
                self.scraper.get_problem_by_slug("two-sum")

    @pytest.mark.parametrize(
        "search",
        [
            "null",
            "{}",
            '{"data": null}',
            '{"data": [{"titleSlug": "two-sum"}]}',
            '{"data": [{"questionFrontendId": "4"}]}',
            '{"data": [{"questionFrontendId": "4", "titleSlug": null}]}',
            '{"data": [{"questionFrontendId": 4, "titleSlug": "two-sum"}]}',
        ],
        ids=[
            "null",
            "no-rows",
            "null-rows",
            "row-without-number",
            "row-without-slug",
            "row-with-null-slug",
            "row-with-integer-number",
        ],
    )
    def test_number_raises_when_the_search_result_is_incomplete(self, search):
        response = fake_response(f'{{"data": {{"questionList": {search}}}}}')
        with (
            patch("requests.post", return_value=response),
            pytest.raises(requests.RequestException),
        ):
            self.scraper.get_problem_by_number(4)

    @pytest.mark.parametrize("field", QUESTION)
    @pytest.mark.parametrize("break_field", ["absent", None, 1])
    def test_slug_raises_when_a_question_field_is_unusable(self, field, break_field):
        question = {k: v for k, v in QUESTION.items() if k != field}
        if break_field != "absent":
            question[field] = break_field
        with (
            patch("requests.post", return_value=question_response(question)),
            pytest.raises(requests.RequestException),
        ):
            self.scraper.get_problem_by_slug("two-sum")

    @pytest.mark.parametrize(
        "question",
        [
            {},
            [],
            QUESTION | {"topicTags": [{}]},
            QUESTION | {"topicTags": [None]},
            QUESTION | {"codeSnippets": [None]},
            QUESTION | {"codeSnippets": [{"code": "class Solution:"}]},
            QUESTION | {"codeSnippets": [{"langSlug": "python3", "code": None}]},
        ],
        ids=[
            "empty",
            "not-an-object",
            "tag-without-name",
            "null-tag",
            "null-snippet",
            "snippet-without-language",
            "snippet-with-null-code",
        ],
    )
    def test_slug_raises_when_the_question_is_malformed(self, question):
        with (
            patch("requests.post", return_value=question_response(question)),
            pytest.raises(requests.RequestException),
        ):
            self.scraper.get_problem_by_slug("two-sum")

    def test_premium_question_is_returned_but_not_formatted(self):
        withheld = {"content": None, "codeSnippets": None, "exampleTestcases": None}
        question = QUESTION | {"isPaidOnly": True} | withheld
        with patch("requests.post", return_value=question_response(question)):
            result = self.scraper.get_problem_by_slug("two-sum")

        assert result == question
        with pytest.raises(PremiumProblemError):
            self.scraper.format_problem_info(result)
        with pytest.raises(PremiumProblemError):
            self.scraper.get_python_code(result)

    def test_number_raises_when_the_problem_request_fails(self):
        responses = [search_hits((205, "isomorphic-strings")), fake_response("", status=403)]
        with patch("requests.post", side_effect=responses), pytest.raises(requests.HTTPError):
            self.scraper.get_problem_by_number(205)

    def test_timeout_raises_and_every_request_sets_one(self):
        post = Mock(side_effect=requests.Timeout("timed out"))
        with patch("requests.post", post):
            with pytest.raises(requests.Timeout):
                self.scraper.get_problem_by_number(4)
            with pytest.raises(requests.Timeout):
                self.scraper.get_problem_by_slug("two-sum")
        assert all(call.kwargs["timeout"] > 0 for call in post.call_args_list)
