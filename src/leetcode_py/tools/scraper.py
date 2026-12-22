"""LeetCode GraphQL API scraper to fetch problem information."""

from typing import Any, TypeGuard

import requests

from .parser import HTMLParser

GRAPHQL_URL = "https://leetcode.com/graphql"
USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
REQUEST_TIMEOUT_SECONDS = 30
SEARCH_LIMIT = 50
UNEXPECTED_RESPONSE = "LeetCode sent an unexpected response"


class PremiumProblemError(requests.RequestException):
    pass


def _has_text(row: Any, *fields: str) -> bool:
    return isinstance(row, dict) and all(
        isinstance(row.get(field), str) and row[field] for field in fields
    )


def _are_rows_with_text(rows: Any, *fields: str) -> TypeGuard[list[dict[str, Any]]]:
    return isinstance(rows, list) and all(_has_text(row, *fields) for row in rows)


def _is_missing_content(question: dict[str, Any]) -> bool:
    return not question.get("content") or not question.get("codeSnippets")


def _label(question: dict[str, Any]) -> str:
    return f"{question.get('questionFrontendId')} ({question.get('titleSlug')})"


def _check_question(question: Any) -> None:
    if not (
        _has_text(question, "questionFrontendId", "title", "titleSlug", "difficulty")
        and isinstance(question.get("isPaidOnly"), bool)
        and _are_rows_with_text(question.get("topicTags"), "name")
    ):
        raise requests.RequestException(UNEXPECTED_RESPONSE)

    if _is_missing_content(question):
        if question["isPaidOnly"]:
            return
        raise requests.RequestException(
            "LeetCode's response was incomplete: "
            f"no statement or no code list for free problem {_label(question)}"
        )

    if not (
        isinstance(question["content"], str)
        and _are_rows_with_text(question["codeSnippets"], "langSlug", "code")
        and isinstance(question.get("exampleTestcases"), str)
    ):
        raise requests.RequestException(UNEXPECTED_RESPONSE)


def _refuse_withheld(question: dict[str, Any]) -> None:
    if question.get("isPaidOnly") and _is_missing_content(question):
        raise PremiumProblemError(
            f"Problem {_label(question)} is premium: LeetCode gives no statement"
        )


class LeetCodeScraper:
    def __init__(self):
        self.base_url = GRAPHQL_URL
        self.headers = {
            "Content-Type": "application/json",
            "User-Agent": USER_AGENT,
        }

    def get_problem_by_slug(self, problem_slug: str) -> dict[str, Any] | None:
        """Return the problem, or None when no problem has this slug.

        A premium problem comes back without its content, and raises nothing here:
        `format_problem_info` and `get_python_code` raise PremiumProblemError for it.
        """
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

        question = self._query(query, {"titleSlug": problem_slug}, field="question")
        if question is not None:
            _check_question(question)
        return question

    def get_problem_by_number(self, problem_number: int) -> dict[str, Any] | None:
        """Return the problem, or None when no problem has this number.

        A premium problem comes back without its content, as in `get_problem_by_slug`.
        """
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
        hits = search.get("data") if isinstance(search, dict) else None
        if not _are_rows_with_text(hits, "questionFrontendId", "titleSlug"):
            raise requests.RequestException(UNEXPECTED_RESPONSE)
        slugs = {hit["questionFrontendId"]: hit["titleSlug"] for hit in hits}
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
        _refuse_withheld(problem_info)

        for snippet in problem_info["codeSnippets"]:
            if snippet.get("langSlug") == "python3":
                return snippet.get("code")
        return None

    def format_problem_info(self, problem_info: dict[str, Any]) -> dict[str, Any]:
        if not problem_info:
            return {}
        _refuse_withheld(problem_info)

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
