"""LeetCode GraphQL API scraper to fetch problem information."""

from typing import Any

import requests

from .parser import HTMLParser

GRAPHQL_URL = "https://leetcode.com/graphql"
USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
REQUEST_TIMEOUT_SECONDS = 30
SEARCH_LIMIT = 50
UNEXPECTED_RESPONSE = "LeetCode sent an unexpected response"


class LeetCodeScraper:
    def __init__(self):
        self.base_url = GRAPHQL_URL
        self.headers = {
            "Content-Type": "application/json",
            "User-Agent": USER_AGENT,
        }

    def get_problem_by_slug(self, problem_slug: str) -> dict[str, Any] | None:
        query = """
        query questionData($titleSlug: String!) {
            question(titleSlug: $titleSlug) {
                questionId
                questionFrontendId
                title
                titleSlug
                content
                isPaidOnly
                difficulty
                topicTags {
                    name
                }
                codeSnippets {
                    lang
                    langSlug
                    code
                }
                exampleTestcases
            }
        }
        """

        return self._query(query, {"titleSlug": problem_slug}, field="question")

    def get_problem_by_number(self, problem_number: int) -> dict[str, Any] | None:
        slug = self._get_slug_by_number(problem_number)
        return self.get_problem_by_slug(slug) if slug else None

    def _get_slug_by_number(self, problem_number: int) -> str | None:
        query = """
        query searchQuestions($keywords: String!, $limit: Int!) {
            questionList(
                categorySlug: ""
                limit: $limit
                skip: 0
                filters: {searchKeywords: $keywords}
            ) {
                data {
                    questionFrontendId
                    titleSlug
                }
            }
        }
        """

        variables = {"keywords": str(problem_number), "limit": SEARCH_LIMIT}
        search = self._query(query, variables, field="questionList")
        try:
            slugs = {hit["questionFrontendId"]: hit["titleSlug"] for hit in search["data"]}
        except (KeyError, TypeError) as e:
            raise requests.RequestException(UNEXPECTED_RESPONSE) from e
        return slugs.get(str(problem_number))

    def _query(self, query: str, variables: dict[str, Any], field: str) -> Any:
        response = requests.post(
            self.base_url,
            json={"query": query, "variables": variables},
            headers=self.headers,
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
        response.raise_for_status()

        body = response.json()
        if not isinstance(body, dict) or body.get("errors"):
            raise requests.RequestException(UNEXPECTED_RESPONSE)
        data = body.get("data")
        if not isinstance(data, dict) or field not in data:
            raise requests.RequestException(UNEXPECTED_RESPONSE)
        return data[field]

    def get_python_code(self, problem_info: dict[str, Any]) -> str | None:
        if not problem_info or "codeSnippets" not in problem_info:
            return None

        for snippet in problem_info["codeSnippets"]:
            if snippet.get("langSlug") == "python3":
                return snippet.get("code")
        return None

    def format_problem_info(self, problem_info: dict[str, Any]) -> dict[str, Any]:
        if not problem_info:
            return {}

        topics = [tag["name"] for tag in problem_info.get("topicTags", [])]
        python_code = self.get_python_code(problem_info)

        # Parse content for description, examples, and constraints
        content = problem_info.get("content", "")
        parsed_content = HTMLParser.parse_content(content)

        # Parse test cases
        test_cases = HTMLParser.parse_test_cases(problem_info.get("exampleTestcases", ""))

        return {
            "number": problem_info.get("questionFrontendId"),
            "title": problem_info.get("title"),
            "slug": problem_info.get("titleSlug"),
            "difficulty": problem_info.get("difficulty"),
            "topics": topics,
            "description": parsed_content["description"],
            "examples": parsed_content["examples"],
            "constraints": parsed_content["constraints"],
            "python_code": python_code,
            "test_cases": test_cases,
            "raw_content": content,
        }
