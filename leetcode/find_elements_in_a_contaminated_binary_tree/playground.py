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
from helpers import assert_find_elements, run_find_elements
from solution import FindElements

# %%
# Example test case
root_list: list[int | None] = [-1, -1, -1, -1, -1]
targets = [1, 3, 5]
expected = [True, True, False]

# %%
result, finder = run_find_elements(FindElements, root_list, targets)
print(result)
finder

# %%
assert_find_elements(result, expected)
