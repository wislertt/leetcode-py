#!/usr/bin/env python3
"""Fail when a problem's README text would break its docs page or show markup as text.

The text is Markdown, with code in single backticks or a ``` fence. The only HTML
it may hold is what gen_problems.py passes through to the docs site: <sup>, <sub>
and <u>, and a <code> around them, each pair inside one line, table cell, link
text and emphasis. Code holds no tag, comment or entity.
"""

import argparse
import html
import json
import re
import sys
from collections.abc import Iterator

from gen_problems import FENCE, INLINE_CODE, PASSED_TAG, PROBLEMS_DIR

from leetcode_py.cli.utils.output import replace_unencodable_output

ATTRIBUTE = r"""\s+[A-Za-z_:][\w.:-]*(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s"'=<>`]+))?"""
TAG = rf"</?[A-Za-z][A-Za-z0-9-]*(?:{ATTRIBUTE})*\s*/?>"
COMMENT = r"<!(?:--.*?-->)?"
AUTOLINK = r"<[^\s<>]+[:@][^\s<>]+>"
ENTITY = re.compile(r"&#?\w+;")
CODE_MARKUP = re.compile(rf"{TAG}|{COMMENT}", re.DOTALL)
PROSE_MARKUP = re.compile(rf"{TAG}|{COMMENT}|{AUTOLINK}|<\?", re.DOTALL)

TYPE_NAME = "bool|byte|char|double|float|int|integer|long|number|short|str|string"
TYPE_OR_PLACEHOLDER = rf"<(?:[A-Z][a-z]\w*|[TKVE]|{TYPE_NAME}|key)>"
COMPARISON = r"<\w+ (?:and|or) [\w ]+>"
ACCEPTED_IN_CODE = re.compile(rf"{TYPE_OR_PLACEHOLDER}|{COMPARISON}")

NOT_PASSED_TAG = rf"(?!{PASSED_TAG.pattern})"
URL_MARKUP = rf"https?://(?:{NOT_PASSED_TAG}\S)*?(?:[{{}}]|{NOT_PASSED_TAG}<|{ENTITY.pattern})"
UNREADABLE = re.compile(rf"\\[`&<{{}}]|`+|~~~+|{URL_MARKUP}")
JAVASCRIPT = re.compile(r"^(?:import|export)(?=\s)", re.MULTILINE)

BLANK_LINE = re.compile(r"\n\s*\n")
TABLE = re.compile(r"^[\s>]*\||^[\s>]*:?-+:?\s*\|[\s|:-]*$", re.MULTILINE)
CELL_END = re.compile(r"(?<!\\)\|")
LINK = re.compile(r"\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\(((?:[^()]|\([^()]*\))*)\)")
PLAIN_CODE = re.compile(rf"<code>(?:{NOT_PASSED_TAG}.)*</code>")

LITERAL_EMPHASIS_MARK = re.compile(r"\\[*_~]|(?<=\s)[*_~]+(?=\s)|(?<=\w)_+(?=\w)")
WHOLE_EMPHASIS = re.compile(r"(?<!\w)([*_~]+)(?=\w)[^*_~]*(?<=\S)\1(?!\w)")
EMPHASIS_MARK = re.compile(r"[*_~]")

PROBLEMS_ABOUT_MARKUP = {
    "add_bold_tag_in_string",
    "bold_words_in_string",
    "html_entity_parser",
    "tag_validator",
}

USE_MARKDOWN = "write it in Markdown, or put it in backticks if it is code"
USE_CODE_TAG = (
    "backticks show it as written, use <code>x<sub>i</sub></code>, or plain text in a fence. "
    "For a type or placeholder this check does not know, reword it or name it in your report, "
    "and leave this script as it is"
)
USE_CHARACTER = "code shows an entity as written, type the character"
SHOWN_ENTITY = "the page would show this entity as written, type the character"
USE_BACKTICKS = "use backticks, <code> is only for code that holds <sup>, <sub> or <u>"
UNPAIRED = "it has no matching tag in the same line, table cell or part of a link"
CROSSED = (
    "the text up to its closing tag holds half of an emphasis, use a whole one, or \\* for a *"
)
UNREADABLE_MARK = (
    "put code in single backticks on one line, or a ``` fence whose lines keep its indent; "
    "in a table, write | inside code as \\|; "
    "write &, <, { and } with no backslash or URL before them"
)
STARTS_JAVASCRIPT = "the docs site runs a line that starts with this word as code, reword it"


def mask(found: re.Match[str]) -> str:
    return "." * len(found[0])


def code_errors(code: str) -> Iterator[str]:
    for markup in CODE_MARKUP.findall(code):
        if not ACCEPTED_IN_CODE.fullmatch(markup):
            yield f"{markup}: {USE_CODE_TAG}"
    for entity in ENTITY.findall(code):
        if html.unescape(entity) != entity:
            yield f"{entity}: {USE_CHARACTER}"


def prose_errors(prose: str) -> Iterator[str]:
    for markup in PROSE_MARKUP.findall(prose):
        if not PASSED_TAG.fullmatch(markup):
            yield f"{markup}: {USE_MARKDOWN}"
    for entity in ENTITY.findall(html.unescape(prose)):
        yield f"{entity}: {SHOWN_ENTITY}"
    for word in JAVASCRIPT.findall(prose):
        yield f"{word}: {STARTS_JAVASCRIPT}"


def tag_scopes(text: str) -> Iterator[str]:
    """Yield each stretch of text that a tag pair may not leave, with its code masked."""
    for paragraph in BLANK_LINE.split(text):
        is_table = TABLE.search(paragraph)
        for line in paragraph.split("\n"):
            for cell in CELL_END.split(line) if is_table else [line]:
                scope = INLINE_CODE.sub(mask, cell)
                for link in LINK.findall(scope):
                    yield from link
                yield LINK.sub(mask, scope)


def splits_emphasis(text: str) -> bool:
    unmarked = WHOLE_EMPHASIS.sub(mask, LITERAL_EMPHASIS_MARK.sub(mask, text))
    return EMPHASIS_MARK.search(unmarked) is not None


def scope_errors(scope: str) -> Iterator[str]:
    yield from (f"{mark}: {UNREADABLE_MARK}" for mark in UNREADABLE.findall(scope))
    open_tags: list[re.Match[str]] = []
    for tag in PASSED_TAG.finditer(scope):
        if not tag[0].startswith("</"):
            open_tags.append(tag)
        elif open_tags and open_tags[-1][0] == tag[0].replace("/", ""):
            opening = open_tags.pop()
            if splits_emphasis(scope[opening.end() : tag.start()]):
                yield f"{opening[0]}: {CROSSED}"
        else:
            yield f"{tag[0]}: {UNPAIRED}"
    yield from (f"{tag[0]}: {UNPAIRED}" for tag in open_tags)
    yield from (f"{code}: {USE_BACKTICKS}" for code in PLAIN_CODE.findall(scope))


def find_errors(text: str, about_markup: bool = False) -> list[str]:
    unfenced = FENCE.sub(mask, text)
    errors: list[str] = []
    if not about_markup:
        for code in (*FENCE.finditer(text), *INLINE_CODE.finditer(unfenced)):
            errors += code_errors(code[0])
    errors += prose_errors(INLINE_CODE.sub(mask, unfenced))
    for scope in tag_scopes(unfenced):
        errors += scope_errors(scope)
    return errors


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
            found = find_errors(text, about_markup=name in PROBLEMS_ABOUT_MARKUP)
            errors += [f"{name}: {field}: {error}" for error in found]

    if errors:
        print("❌ Found README text that would break its docs page or show markup as text:")
        print("\n".join(f"  {error}" for error in errors))
        sys.exit(1)
    print(f"✅ {len(names)} problem description(s) use the README text format")


if __name__ == "__main__":
    main()
