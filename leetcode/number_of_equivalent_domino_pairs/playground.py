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
from helpers import assert_num_equiv_domino_pairs, run_num_equiv_domino_pairs
from solution import Solution

# %%
# Example test case
dominoes = [[1, 2], [2, 1], [3, 4], [5, 6]]
expected = 1

# %%
result = run_num_equiv_domino_pairs(Solution, dominoes)
result

# %%
assert_num_equiv_domino_pairs(result, expected)
