# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.8
#   kernelspec:
#     display_name: leetcode-py-py3.13
#     language: python
#     name: python3
# ---

# %%
from helpers import assert_entity_parser, run_entity_parser
from solution import Solution

# %%
# Example test case
text = "and I quote: &quot;...&quot;"
expected = 'and I quote: "..."'

# %%
result = run_entity_parser(Solution, text)
result

# %%
assert_entity_parser(result, expected)
