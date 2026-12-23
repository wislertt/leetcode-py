#!/usr/bin/env python3
"""Fail when a problem's README text would show a literal HTML tag or entity.

The text is Markdown. The only HTML it may hold is what gen_problems.py passes
through to the docs site: <sup>, <sub> and <u>, and a <code> around them.
"""

import argparse
import html
import json
import re
import sys
from collections.abc import Iterator

from gen_problems import CODE, PASSED_TAG, PROBLEMS_DIR

from leetcode_py.cli.utils.output import replace_unencodable_output

ATTRIBUTE = r"""\s+[A-Za-z_:][\w.:-]*(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s"'=<>`]+))?"""
TAG = re.compile(rf"</?([A-Za-z][A-Za-z0-9-]*)(?:{ATTRIBUTE})*\s*/?>")
BLOCK_END = re.compile(r"\n(?=\s*\n|\s*(?:[-*+]|\d+\.)\s)")
PLAIN_CODE = re.compile(r"<code>(?:(?!</?(?:sup|sub|u|code)>).)*</code>", re.DOTALL)
ENTITY = re.compile(r"&#?\w+;")
HTML_TAG = re.compile("a|b|br|code|div|em|i|img|li|ol|p|pre|span|strong|sub|sup|u|ul")

# Their statements are about markup, so a tag or entity in code is the text itself.
LITERAL_MARKUP_PROBLEMS = {
    "add_bold_tag_in_string",
    "bold_words_in_string",
    "html_entity_parser",
    "tag_validator",
}

USE_MARKDOWN = "write it in Markdown, or put it in backticks if it is code"
USE_CODE_TAG = (
    "backticks show it as written, use <code>x<sub>i</sub></code>, or plain text in a fence"
)
USE_CHARACTER = "code shows an entity as written, type the character"
USE_BACKTICKS = "use backticks, <code> is only for code that holds <sup>, <sub> or <u>"
UNPAIRED = "it has no matching tag in the same paragraph or list item"


def code_errors(code: str) -> Iterator[str]:
    for tag in TAG.finditer(code):
        if HTML_TAG.fullmatch(tag[1]):
            yield f"{tag[0]}: {USE_CODE_TAG}"
    for entity in ENTITY.findall(code):
        if html.unescape(entity) != entity:
            yield f"{entity}: {USE_CHARACTER}"


def prose_errors(prose: str) -> Iterator[str]:
    for block in BLOCK_END.split(prose):
        open_tags: list[str] = []
        for tag in TAG.finditer(block):
            if not PASSED_TAG.fullmatch(tag[0]):
                yield f"{tag[0]}: {USE_MARKDOWN}"
            elif not tag[0].startswith("</"):
                open_tags.append(tag[1])
            elif open_tags and open_tags[-1] == tag[1]:
                open_tags.pop()
            else:
                yield f"{tag[0]}: {UNPAIRED}"
        yield from (f"<{name}>: {UNPAIRED}" for name in open_tags)
        yield from (f"{code}: {USE_BACKTICKS}" for code in PLAIN_CODE.findall(block))


def find_errors(text: str, literal_markup: bool = False) -> list[str]:
    errors: list[str] = []
    if not literal_markup:
        for code in CODE.findall(text):
            errors += code_errors(code)
    return errors + list(prose_errors(CODE.sub(lambda code: "x" * len(code[0]), text)))


def readme_texts(data: dict) -> Iterator[tuple[str, str]]:
    for field in ("readme_description", "readme_constraints", "readme_additional"):
        yield field, data.get(field, "")
    for number, example in enumerate(data["_readme_examples"]["list"], start=1):
        yield f"example {number}", example["content"]


def main(argv: list[str] | None = None) -> None:
    replace_unencodable_output()

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("problems", nargs="*", metavar="PROBLEM_NAME", help="Default: all problems")
    names = parser.parse_args(argv).problems or sorted(p.stem for p in PROBLEMS_DIR.glob("*.json"))

    errors: list[str] = []
    for name in names:
        data = json.loads((PROBLEMS_DIR / f"{name}.json").read_text(encoding="utf-8"))
        for field, text in readme_texts(data):
            found = find_errors(text, literal_markup=name in LITERAL_MARKUP_PROBLEMS)
            errors += [f"{name}: {field}: {error}" for error in found]

    if errors:
        print("❌ Found README text that would show a literal HTML tag or entity:")
        print("\n".join(f"  {error}" for error in errors))
        sys.exit(1)
    print(f"✅ {len(names)} problem description(s) use the README text format")


if __name__ == "__main__":
    main()
