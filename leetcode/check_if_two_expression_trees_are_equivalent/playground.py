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
from helpers import assert_check_equivalence, run_check_equivalence
from solution import Solution

# %%
# Example test case
root1_list: list[str | None] = ["+", "a", "+", None, None, "b", "c"]
root2_list: list[str | None] = ["+", "+", "a", "b", "c"]
expected = True

# %%
result = run_check_equivalence(Solution, root1_list, root2_list)
result

# %%
assert_check_equivalence(result, expected)
