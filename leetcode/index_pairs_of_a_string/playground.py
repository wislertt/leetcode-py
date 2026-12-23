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
from helpers import assert_index_pairs, run_index_pairs
from solution import Solution

# %%
# Example test case
text = "thestoryofleetcodeandme"
words = ["story", "fleet", "leetcode"]
expected = [[3, 7], [9, 13], [10, 17]]

# %%
result = run_index_pairs(Solution, text, words)
result

# %%
assert_index_pairs(result, expected)
